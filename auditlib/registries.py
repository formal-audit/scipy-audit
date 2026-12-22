"""Method registries and addressable values in the SciPy interface."""

from __future__ import annotations

import ast
import importlib
import inspect
import re
from dataclasses import dataclass

import numpy as np

from .model import GITHUB, clean
from .native import at, line
from .surface import qualified, quiet


@dataclass
class Target:
    contract: str
    owner: str
    kind: str
    group: str
    section: str
    parameter: str = ""
    value: str = ""
    target: str = ""
    source: str = ""
    reference: str = ""
    scope: str = "public"
    page: str = ""
    anchor: str = ""


def target(
    c,
    contract,
    owner,
    kind,
    group,
    section,
    parameter="",
    value="",
    dest="",
    source="",
    reference="",
    scope="public",
):
    t = Target(
        contract,
        owner,
        kind,
        group,
        section,
        parameter,
        value,
        dest,
        source or c[owner].source,
        reference or c[owner].reference,
        scope,
    )
    targets = c.info.setdefault("targets", {})
    if contract in targets and t != targets[contract]:
        raise ValueError(("Repeated contract", contract))
    targets[contract] = t
    return t


def key(
    c,
    owner,
    param,
    value,
    group,
    section,
    dest="",
    source="",
    scope="public",
    kind="selector",
):
    name = owner + "(" + param + "=" + repr(value) + ")"
    t = target(
        c,
        name,
        owner,
        kind,
        group,
        section,
        param,
        str(value),
        dest,
        source=source,
        scope=scope,
    )
    c.choices.append((owner, param, "registry", str(value), GITHUB + t.source))
    return t


def constants(c):
    from scipy import constants as con
    from scipy.constants import _codata as d

    if set(con.find()) != set(d._current_constants):
        raise ValueError("CODATA edition differs from find()")
    editions = {
        k.rpartition("_")[-1]: v
        for k, v in vars(d).items()
        if re.fullmatch("_physical_constants_[0-9]+", k)
    }
    source = "scipy/constants/_codata.py"
    text = (c.src / source).read_text(encoding="utf-8")
    locs = {}
    for idx, s in enumerate(text.splitlines(), 1):
        item = re.sub(r'^txt\d+\s*=\s*(?:r)?"{3}', "", s).strip()
        hit = re.split(r"  +", item, 1)[0]
        if hit in con.physical_constants:
            locs[hit] = at(source, idx)
    rows = []
    for name in sorted(con.physical_constants):
        value, unit, uncertainty = con.physical_constants[name]
        with quiet() as log:
            val = con.value(name)
            un = con.unit(name)
            precision = con.precision(name)
        if val != value or unit != un or precision != uncertainty / value:
            raise ValueError(name)
        alias = d._aliases.get(name, "")
        if (
            alias not in con.physical_constants
            or con.physical_constants[alias] != con.physical_constants[name]
        ):
            alias = ""
        flag = " ".join(sorted({m.category.__name__ for m in log}))
        scope = (
            "current"
            if name in d._current_constants
            else "alias"
            if alias
            else "historical"
        )
        loc = locs.get(alias or name, "")
        if not loc:
            matches = [i for i, s in enumerate(text.splitlines(), 1) if name in s]
            if matches:
                loc = at(source, matches[-1])
            else:
                loc = at(source, line(text, text.index("physical_constants: dict")))
        owner = "scipy.constants.physical_constants"
        t = target(
            c,
            owner + "[" + repr(name) + "]",
            owner,
            "constant key",
            "constants",
            scope.capitalize(),
            "key",
            name,
            alias,
            loc,
        )
        rows.append(
            (
                t.contract,
                name,
                scope,
                alias,
                " ".join(k for k, v in sorted(editions.items()) if name in v),
                str(value),
                unit,
                str(uncertainty),
                str(precision),
                flag,
                loc,
            )
        )
    c.csv(
        "interfaces/constants.csv",
        "contract key status alias editions value unit uncertainty precision warning source",
        rows,
    )
    values = []
    for e in c.entries.values():
        if (
            e.module == "scipy.constants"
            and e.kind == "data"
            and e.symbol != "scipy.constants.physical_constants"
            and e.public
        ):
            values.append((e.symbol, str(e.obj), type(e.obj).__name__, e.source))
    c.csv("interfaces/values.csv", "symbol value type source", values)


def show_options(c):
    from scipy.optimize import show_options as show

    path = "scipy/optimize/_optimize.py"
    tree = ast.parse((c.src / path).read_text(encoding="utf-8"))
    reg = next(
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.Assign)
        and isinstance(n.targets[0], ast.Name)
        and n.targets[0].id == "doc_routines"
    )
    routines = ast.literal_eval(reg.value)
    official = {
        (solver, method.lower()): fn
        for solver, actions in routines.items()
        for method, fn in actions
    }
    selects = []
    seen = set()
    table = []
    for recipe, (owner, param, value, url) in c.recipes.items():
        short = owner.rpartition(".")[2]
        want = short, value.lower()
        is_opt = owner.startswith("scipy.optimize.")
        helper = official.get(want, "")
        expected = ""
        if is_opt:
            if not helper:
                raise ValueError(("show_options", recipe))
            desc = show(short, value, disp=False)
            if not desc:
                raise ValueError(recipe)
            fn = getattr(
                importlib.import_module(helper.rpartition(".")[0]),
                helper.rpartition(".")[2],
            )
            expected = clean(inspect.getdoc(fn))
            if clean(desc) != expected:
                raise ValueError(("method documentation", recipe))
            seen.add(want)
        detail = c.info["source_lookup"].index.get(helper, c[owner].source)
        target(
            c,
            recipe,
            owner,
            "solver",
            "solvers",
            short,
            param,
            value,
            helper,
            detail,
            url,
        )
        c.choices.append((owner, param, "method", value, url))
        opts = [
            (container, n, ty)
            for k, container, n, ty, r in c.info["options"]
            if k == recipe
        ]
        selects.append(
            (
                owner,
                param,
                value,
                helper,
                recipe,
                " ".join(n for container, n, _ in opts if container == "options"),
                detail,
                url,
            )
        )
        for container, opt, ty in opts:
            if container == "jac_options":
                route = "Jacobian option"
                contract = f"{recipe}.options['jac_options'][{opt!r}]"
            elif container != "options":
                raise ValueError(("Unclassified solver input", recipe, container, opt))
            elif (
                short == "root_scalar"
                and opt in c.info["parameter_names"][owner]
                or (short, opt) == ("minimize", "bounds")
            ):
                route = "argument"
                contract = recipe + "." + opt
            elif short == "linprog" and opt == "unknown_options":
                route = "unrecognized keys"
                contract = recipe + ".unknown_options"
            else:
                route = "option"
                contract = f"{recipe}.options[{opt!r}]"
            target(
                c,
                contract,
                owner,
                route,
                "solver-options",
                recipe,
                opt,
                ty,
                recipe,
                detail,
                url,
            )
            table.append((contract, recipe, route, opt, ty, url))
        if is_opt:
            c.choices.extend(
                [
                    ("scipy.optimize.show_options", "solver", "registry", short, url),
                    ("scipy.optimize.show_options", "method", "registry", value, url),
                ]
            )
    for key in sorted(set(official) - seen):
        c.alert("unlisted solver", key)
    c.csv(
        "interfaces/solvers.csv",
        "symbol parameter method provider contract options source reference",
        selects,
    )
    c.csv(
        "interfaces/solver-options.csv",
        "contract solver kind name type reference",
        table,
    )


def windows(c):
    from scipy.signal import _filter_design as filters
    from scipy.signal.windows._windows import _WIN_FUNCS

    rows = []
    for spelling, (function, has_args) in _WIN_FUNCS.items():
        dest = "scipy.signal.windows." + function.__name__
        if dest not in c.entries:
            raise ValueError(dest)
        for suffix in ("", "_symmetric", "_periodic"):
            name = spelling + suffix
            owner = "scipy.signal.get_window"
            endpoint = key(
                c,
                owner,
                "window",
                name,
                "windows",
                function.__name__,
                dest,
                c[dest].source,
            )
            args = (
                "required" if has_args is True else "optional" if has_args else "none"
            )
            rows.append(
                (
                    endpoint.contract,
                    name,
                    dest,
                    suffix[1:] or "fftbins",
                    args,
                    c[dest].source,
                )
            )
    c.csv(
        "interfaces/windows.csv",
        "contract spelling target convention parameters source",
        rows,
    )
    for alias, funcs in filters.filter_dict.items():
        for ix, method in enumerate(("iirfilter", "iirdesign")):
            if len(funcs) <= ix:
                continue
            dest = "scipy.signal." + funcs[ix].__name__
            key(
                c,
                "scipy.signal." + method,
                "ftype",
                alias,
                "filters",
                method,
                dest,
                c[dest].source,
            )
    for alias, kind in filters.band_dict.items():
        key(c, "scipy.signal.iirfilter", "btype", alias, "filters", "Band type", kind)


def distances(c):
    from scipy.spatial import distance

    rows = []
    for entries, label in (
        (distance._METRIC_ALIAS, "metric"),
        (distance._TEST_METRICS, "test"),
    ):

        def metric_order(item):
            alias, provider = item
            canonical = provider.canonical_name
            return canonical, alias != canonical, alias

        for spelling, info in sorted(entries.items(), key=metric_order):
            name = info.canonical_name
            dest = "scipy.spatial.distance." + info.dist_func.__name__
            if dest not in c.entries:
                raise ValueError(dest)
            for method, attr in (
                ("cdist", info.cdist_func),
                ("pdist", info.pdist_func),
            ):
                owner = "scipy.spatial.distance." + method
                check = key(
                    c,
                    owner,
                    "metric",
                    spelling,
                    "distance",
                    name,
                    dest,
                    c[dest].source,
                    scope="exposed" if label == "test" else "public",
                )
                rows.append(
                    (
                        check.contract,
                        owner,
                        spelling,
                        name,
                        label,
                        dest,
                        getattr(attr, "__name__", type(attr).__name__),
                        " ".join(info.types),
                        getattr(info.validator, "__name__", ""),
                        c[dest].source,
                    )
                )
    c.csv(
        "interfaces/distances.csv",
        "contract symbol spelling metric kind function kernel dtypes validator source",
        rows,
    )


def integration(c):
    from scipy.integrate import _ode
    from scipy.integrate._ivp.ivp import METHODS

    rows = []
    for method, cls in METHODS.items():
        name = "scipy.integrate." + method
        if c[name].obj is not cls:
            raise ValueError(name)
        route = key(
            c,
            "scipy.integrate.solve_ivp",
            "method",
            method,
            "integrators",
            "solve_ivp",
            name,
            c[name].source,
        )
        for k, p in inspect.signature(cls).parameters.items():
            if k in ("fun", "t0", "y0", "t_bound", "vectorized", "extraneous"):
                continue
            rows.append((route.contract, k, str(p), c[name].source))
    for obj in _ode.IntegratorBase.integrator_classes:
        method = obj.__name__
        name = qualified(obj)
        source = c.info["source_lookup"].index[name]
        cls = _ode.vode if method == "zvode" else obj
        for short in ("ode",) if method == "zvode" else ("ode", "complex_ode"):
            owner = "scipy.integrate." + short + ".set_integrator"
            choice = key(c, owner, "name", method, "integrators", short, name, source)
            for k, p in inspect.signature(cls).parameters.items():
                rows.append((choice.contract, k, str(p), source))
    c.csv("interfaces/integrators.csv", "contract parameter declaration source", rows)
    for weight in ("cos", "sin", "alg", "alg-loga", "alg-logb", "alg-log", "cauchy"):
        key(
            c,
            "scipy.integrate.quad",
            "weight",
            weight,
            "integrators",
            "Quadrature weights",
        )


def special_errors(c):
    from scipy import special

    keys = ["all", *special.geterr()]
    saved = special.geterr()
    try:
        for name in keys:
            for action in ("ignore", "warn", "raise"):
                previous = special.seterr(**{name: action})
                states = special.geterr()
                if any(
                    value != action for k, value in states.items() if name in ("all", k)
                ):
                    raise ValueError((name, action))
                special.seterr(**previous)
                for owner in ("scipy.special.seterr", "scipy.special.errstate"):
                    key(c, owner, name, action, "errors", name)
    finally:
        special.seterr(**saved)


def sparse(c):

    rows = []
    for short in ("bsr", "coo", "csc", "csr", "dia", "dok", "lil"):
        for container in ("array", "matrix"):
            target_name = f"scipy.sparse.{short}_{container}"
            cls = c[target_name].obj
            block = cls(np.array([[1.0, 0.0], [0.0, 2.0]]))
            if block.format != short:
                raise ValueError(target_name)
            for kind in ("bsr", "coo", "csc", "csr", "dia", "dok", "lil"):
                out = block.asformat(kind)
                destination = f"scipy.sparse.{kind}_{container}"
                if not isinstance(out, c[destination].obj):
                    raise TypeError(destination)
                np.testing.assert_array_equal(block.toarray(), out.toarray())
                entry = key(
                    c,
                    target_name + ".asformat",
                    "format",
                    kind,
                    "sparse-formats",
                    short + "_" + container,
                    destination,
                )
                rows.append((entry.contract, target_name, short, kind, destination))
    c.csv("interfaces/conversions.csv", "contract owner input output result", rows)


def index_registries(c):
    for action in (
        constants,
        show_options,
        windows,
        distances,
        integration,
        special_errors,
        sparse,
    ):
        action(c)
