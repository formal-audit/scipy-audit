"""Operator notation, external protocols and low-level callback signatures."""

from __future__ import annotations

import ast
import inspect
import re
from collections import defaultdict

from .model import clean
from .native import at, line
from .registries import target

BINARY = {
    "add": "+",
    "sub": "-",
    "mul": "*",
    "matmul": "@",
    "truediv": "/",
    "floordiv": "//",
    "mod": "%",
    "pow": "**",
    "lshift": "<<",
    "rshift": ">>",
    "and": "&",
    "xor": "^",
    "or": "|",
}
NOTATION = {
    "abs": "abs(x)",
    "invert": "~x",
    "pos": "+x",
    "neg": "-x",
    "divmod": "divmod(x, y)",
    "rdivmod": "divmod(y, x)",
    "lt": "x < y",
    "le": "x <= y",
    "eq": "x == y",
    "ge": "x >= y",
    "gt": "x > y",
    "ne": "x != y",
    "int": "int(x)",
    "bool": "bool(x)",
    "index": "operator.index(x)",
    "float": "float(x)",
    "complex": "complex(x)",
    "round": "round(x, n)",
    "getattr": "x.attr",
    "getattribute": "x.attr",
    "setattr": "x.attr = y",
    "delattr": "del x.attr",
    "dir": "dir(x)",
    "class_getitem": "T[key]",
    "new": "T(...)",
    "init": "T(...)",
    "call": "x(...)",
    "del": "finalization",
    "format": "format(x, spec)",
    "str": "str(x)",
    "repr": "repr(x)",
    "sizeof": "sys.getsizeof(x)",
    "getitem": "x[key]",
    "setitem": "x[key] = y",
    "delitem": "del x[key]",
    "contains": "item in x",
    "iter": "iter(x)",
    "len": "len(x)",
    "reversed": "reversed(x)",
    "buffer": "memoryview(x)",
    "enter": "with x as value",
    "exit": "with x as value",
    "copy": "copy.copy(x)",
    "deepcopy": "copy.deepcopy(x)",
    "replace": "copy.replace(x, **changes)",
    "getstate": "pickle state",
    "setstate": "restore state",
    "reduce": "pickle reduction",
    "reduce_ex": "pickle protocol",
    "getnewargs_ex": "reconstruction arguments",
    "array": "np.asarray(x)",
    "array_interface": "array interface",
    "array_struct": "array struct",
    "array_namespace": "x.__array_namespace__()",
    "array_priority": "mixed operand priority",
    "array_finalize": "ndarray view creation",
    "array_wrap": "output wrapping",
    "array_function": "NumPy function dispatch",
    "array_ufunc": "ufunc dispatch",
    "dlpack": "DLPack export",
    "dlpack_device": "DLPack device",
}


def notation(c):
    symbols = dict(NOTATION)
    for key, op in BINARY.items():
        for prefix, form in [
            ("", f"x {op} y"),
            ("r", f"y {op} x"),
            ("i", f"x {op}= y"),
        ]:
            symbols[prefix + key] = form
    rows = []
    for e in c.entries.values():
        if not e.public or not e.owner or not re.fullmatch(r"__\w+__", e.leaf):
            continue
        key = e.leaf[2:-2]
        form = (
            "reflected"
            if key.startswith("r") and key[1:] in BINARY | {"divmod": ""}
            else "in-place"
            if key.startswith("i") and key[1:] in BINARY
            else "operator"
            if key in BINARY
            else "array"
            if key.startswith(("array", "dlpack"))
            else "state"
            if key
            in (
                "getstate",
                "setstate",
                "copy",
                "deepcopy",
                "reduce",
                "reduce_ex",
                "getnewargs_ex",
                "replace",
            )
            else "special"
        )
        rows.append(
            (
                e.symbol,
                e.owner,
                e.leaf,
                form,
                symbols[key],
                e.base_class,
                e.alias,
                e.source,
            )
        )
    c.csv(
        "interfaces/protocols.csv",
        "symbol owner name kind notation provider alias source",
        rows,
    )


def signatures(c):
    paths = ("scipy/integrate/__quadpack.h", "scipy/ndimage/src/nd_image.c")
    names = {
        "scipy.integrate.quad": "func",
        "scipy.integrate.nquad": "func",
        "scipy.ndimage.generic_filter": "function",
        "scipy.ndimage.generic_filter1d": "function",
        "scipy.ndimage.geometric_transform": "mapping",
    }
    extracted = defaultdict(dict)
    rows = []
    for name, param in names.items():
        doc = inspect.getdoc(c[name].obj).partition("Examples\n---")[0]
        for hit in re.finditer(
            r"(double|int) (?:callback|func|function|mapping)\(((?:double|int|npy_intp|intptr_t)[^()]{0,218})\)",
            doc,
        ):
            types = []
            for arg in hit[2].split(","):
                value = re.sub(r"[a-zA-Z_]\w*$", "", arg).strip()
                types.append(value)
            key = hit[1] + " (" + ", ".join(types) + ")"
            extracted[name][key] = clean(hit[0])
        if not extracted[name]:
            raise ValueError(("Missing documented callback", name))
    seen = set()
    for path in paths:
        condition = ""
        mode = ""
        for n, text in enumerate(
            (c.src / path).read_text(encoding="utf-8").splitlines(), 1
        ):
            if "ccallback_signature_t" in text:
                mode = "ctypes" if "legacy" in text else "LowLevelCallable"
                condition = ""
            if text.startswith("#if NPY_SIZEOF_"):
                condition = text.partition(" ")[2].strip()
            if text.startswith("#endif"):
                condition = ""
            if not (hit := re.search(r'\{"((?:double|int) \([^"]+\))"', text)):
                continue
            signature = hit[1]
            if path == paths[0]:
                owners = ["scipy.integrate.quad"]
                if "double *" in signature:
                    owners.append("scipy.integrate.nquad")
            elif "*, double *, int, int" in signature:
                owners = ["scipy.ndimage.geometric_transform"]
            elif signature.count("double *") != 2:
                raise ValueError(signature)
            elif signature.count(",") == 4:
                owners = ["scipy.ndimage.generic_filter1d"]
            else:
                owners = ["scipy.ndimage.generic_filter"]
            for owner in owners:
                param = names[owner]
                form = (
                    extracted[owner].get(signature, "")
                    if mode == "LowLevelCallable"
                    else ""
                )
                scope = (
                    "public"
                    if form
                    else "compatibility"
                    if mode == "ctypes"
                    else "exposed"
                )
                source = at(path, n)
                key = f"{owner}({param}={mode}[{signature}])"
                info = "Conditional on `" + condition + "`" if condition else ""
                if mode == "ctypes":
                    info = "Compatibility spelling"
                target(
                    c,
                    key,
                    owner,
                    "native callback",
                    "native-calls",
                    owner,
                    param,
                    signature,
                    info,
                    source,
                    scope=scope,
                )
                rows.append(
                    (owner, param, mode, signature, condition, form, source, scope)
                )
                if form:
                    seen.add((owner, signature))
    required = {(owner, sig) for owner, forms in extracted.items() for sig in forms}
    if seen != required:
        raise ValueError(("Callback signatures", sorted(required - seen)))
    c.csv(
        "native/callbacks.csv",
        "symbol parameter adapter signature condition documented source scope",
        rows,
    )


HOOKS = {
    "integrate.OdeSolver": "_step_impl _dense_output_impl",
    "integrate.DenseOutput": "_call_impl",
    "sparse.linalg.LinearOperator": "_matvec _matmat _rmatvec _rmatmat _adjoint _transpose _init_dtype",
    "stats.qmc.QMCEngine": "_random",
    "stats.rv_continuous": "_argcheck _get_support _pdf _logpdf _cdf _logcdf _sf _logsf _ppf _isf _rvs _stats _munp _entropy",
    "stats.rv_discrete": "_argcheck _get_support _pmf _logpmf _cdf _logcdf _sf _logsf _ppf _isf _rvs _stats _munp _entropy",
}
PROVIDERS = {
    "fft.set_backend": ("backend", "__ua_domain__ __ua_function__ __ua_convert__"),
    "fft.register_backend": ("backend", "__ua_domain__ __ua_function__ __ua_convert__"),
    "fft.set_global_backend": (
        "backend",
        "__ua_domain__ __ua_function__ __ua_convert__",
    ),
    "fft.skip_backend": ("backend", "__ua_domain__"),
    "integrate.solve_ivp": ("events", "terminal direction"),
    "optimize.minimize": ("constraints", "type fun jac args"),
    "optimize.basinhopping": ("take_step", "stepsize"),
    "sparse.linalg.aslinearoperator": ("A", "shape matvec rmatvec rmatmat dtype"),
    "stats.sampling.NumericalInverseHermite": ("dist", "cdf pdf dpdf support"),
    "stats.sampling.NumericalInversePolynomial": ("dist", "pdf logpdf cdf support"),
    "stats.sampling.TransformedDensityRejection": ("dist", "pdf dpdf support"),
    "stats.sampling.SimpleRatioUniforms": ("dist", "pdf support"),
    "stats.sampling.DiscreteAliasUrn": ("dist", "pmf support"),
    "stats.sampling.DiscreteGuideTable": ("dist", "pmf support"),
    "stats.qmc.MultinomialQMC": ("engine", "random"),
    "stats.qmc.MultivariateNormalQMC": ("engine", "random"),
}


def protocols(c):
    notation(c)
    signatures(c)
    rows = []

    def record(owner, kind, param, attribute, form="", source="", scope="public"):
        key = owner + "." + attribute if not param else f"{owner}({param}.{attribute})"
        mode = "Subclass hooks" if not param else "Provider attributes"
        t = target(
            c,
            key,
            owner,
            kind,
            "protocols",
            mode + " in " + c[owner].module,
            param,
            attribute,
            "`" + form + "`" if form else "",
            source=source,
            scope=scope,
        )
        rows.append(
            (key, owner, kind, param, attribute, form, t.source, t.reference, t.scope)
        )

    for name, methods in HOOKS.items():
        owner = "scipy." + name
        cls = c[owner].obj
        for method in methods.split():
            obj = getattr(cls, method)
            path = "scipy/" + inspect.getfile(obj).rsplit("/scipy/", 1)[1]
            source = at(path, inspect.getsourcelines(obj)[1])
            doc = inspect.getdoc(cls) or ""
            record(
                owner,
                "override",
                "",
                method,
                method + str(inspect.signature(obj)),
                source,
                "documented" if method in doc else "exposed",
            )
    for name, (param, names) in PROVIDERS.items():
        owner = "scipy." + name
        doc = inspect.getdoc(c[owner].obj) or ""
        for member in names.split():
            form = ""
            if member == "__ua_domain__":
                form = "numpy.scipy.fft"
            if member == "__ua_function__":
                form = "(method, args, kwargs)"
            if member == "__ua_convert__":
                form = "(dispatchables, coerce)"
            if member == "support" and member not in doc:
                continue
            scope = (
                "documented"
                if member in doc or member.startswith("__ua_")
                else "exposed"
            )
            record(
                owner,
                "provider",
                "constraints[]" if param == "constraints" else param,
                member,
                form,
                scope=scope,
            )
    owner = "scipy.stats.make_distribution"
    file = "scipy/stats/_distribution_infrastructure.py"
    text = (c.src / file).read_text(encoding="utf-8")
    tree = ast.parse(text)
    node = next(
        a for a in tree.body if getattr(a, "name", "") == "_make_distribution_custom"
    )
    item = next(
        a
        for a in node.body
        if isinstance(a, ast.Assign) and ast.unparse(a.targets[0]) == "methods"
    )
    methods = ast.literal_eval(item.value)
    for field in (
        "__make_distribution_version__",
        "parameters",
        "support",
        "parameters.endpoints",
        "parameters.inclusive",
        "parameters.typical",
        "support.endpoints",
        "support.inclusive",
        "support.typical",
    ):
        record(owner, "provider", "dist", field, scope="documented")
    for method in sorted(methods | {"moment"}):
        record(
            owner,
            "provider",
            "dist",
            method,
            source=at(
                file,
                item.lineno
                if method != "moment"
                else line(
                    text,
                    text.index(
                        "if hasattr(dist, 'moment')",
                        text.index("def _make_distribution_custom"),
                    ),
                ),
            ),
            scope="exposed" if method.endswith("2") else "documented",
        )
    c.csv(
        "interfaces/providers.csv",
        "contract owner kind parameter attribute form source reference scope",
        rows,
    )
