"""Describe the forms accepted by a call and the fields on its public result."""

from __future__ import annotations

import ast
import inspect
import re
from collections import defaultdict

from .model import UNKNOWN, clean
from .surface import quiet

INPUTS = {"Parameters", "Other Parameters", "Options", "Keyword Arguments"}
CALL_KINDS = {
    "function",
    "class",
    "exception",
    "method",
    "fortran",
    "ufunc",
    "multiufunc",
    "multimethod",
    "distribution",
    "runner",
}


def ascii_punctuation(s):
    return clean(
        s.translate(
            str.maketrans(
                {
                    "‘": "'",
                    "’": "'",
                    "“": '"',
                    "”": '"',
                    "−": "-",
                    "\u00a0": " ",
                    "…": "...",
                    "\u2014": ", ",
                    "\u2013": ",",
                }
            )
        )
    )


def doc_type(s):
    s = ascii_punctuation(s)
    s = re.sub(r"\s+-+\s+", ", ", s)
    if len(s) > 180 or (s.endswith(".") and " " in s and not s.endswith("...")):
        return ""
    return s


def identifiers(s):
    s = ascii_punctuation(s)
    s = s.split(":", 1)[0].strip().removesuffix(",").removesuffix(".")
    if "..." in s or s.endswith(".."):
        s = re.sub(r"\.{2,}", "", s).rstrip(", ")
    if not s or len(s) > 140:
        return ()
    if re.fullmatch(r"[\w*]+(?:\s*,\s*[\w*]+)*", s):
        return tuple(
            v.strip().lstrip("*")
            for v in s.split(",")
            if v.strip().lstrip("*").isidentifier()
        )
    if re.fullmatch(r"\w+\(.*\)", s):
        return (s.split("(", 1)[0],)
    return ()


def complete_sig(s):
    if "(" not in s:
        return ""
    text = ascii_punctuation(s[s.index("(") :])
    text = re.sub(r"\s*=\s*<(?:fortran function|ufunc |scipy\.).*$", "", text)
    return text.strip()


def sig_names(s):
    try:
        t = ast.parse("def f" + s + ": pass").body[0].args
        return [
            x.arg
            for x in t.posonlyargs
            + t.args
            + ([t.vararg] if t.vararg else [])
            + t.kwonlyargs
            + ([t.kwarg] if t.kwarg else [])
        ]
    except (SyntaxError, ValueError):
        items = re.findall(r"(?:[,(]|\[)\s*\**([A-Za-z_]\w*)\s*(?=[,=:)\[\]])", s)
        return [n for n in items if n not in ("None", "True", "False")]


def safe_repr(obj):
    if obj is inspect.Signature.empty:
        return ""
    return clean(repr(obj))


def signature(obj):
    try:
        return inspect.signature(obj, eval_str=False)
    except (TypeError, ValueError, AttributeError, NameError):
        return None


def role_for_param(p):
    return p.kind.name.lower().replace("_", " ")


def actual_calls(c):
    rows = []
    args = []
    gaps = []
    by_name = defaultdict(dict)
    params = defaultdict(set)

    def put(e, form, sig, keys=None):
        if not sig:
            return
        keys = sig_names(sig) if keys is None else keys
        keys = [k for k in keys if k not in ("self", "cls", "$self")]
        if form in by_name[e.symbol] and by_name[e.symbol][form] != sig:
            form += " alternate"
        if sig in by_name[e.symbol].values():
            return
        by_name[e.symbol][form] = sig
        params[e.symbol].update(keys)
        rows.append((e.symbol, form, sig, " ".join(dict.fromkeys(keys)), e.source))

    with quiet():
        for e in c.entries.values():
            if not e.public or e.kind not in CALL_KINDS:
                continue
            obj = e.obj
            sig = signature(obj) if obj is not UNKNOWN else None
            if sig is not None:
                put(e, "runtime", clean(sig), list(sig.parameters))
                for idx, (name, p) in enumerate(sig.parameters.items()):
                    args.append(
                        (
                            e.symbol,
                            idx,
                            name,
                            role_for_param(p),
                            safe_repr(p.default),
                            safe_repr(p.annotation),
                        )
                    )
            if e.kind == "fortran":
                text = clean(obj.__doc__.splitlines()[0])
                put(e, "f2py", complete_sig(text))
            for form in c.sigs.get(e.symbol, ()):
                put(e, "manual", complete_sig(form))
            if e.owner:
                for name, form, _ in c.methods.get(e.owner, ()):
                    if e.leaf == name and form:
                        put(e, "method table", ascii_punctuation(form))
            if e.kind == "distribution" and hasattr(obj, "_parse_args"):
                put(e, "shape binding", str(inspect.signature(obj._parse_args)))
            if e.kind == "exception" and not by_name.get(e.symbol):
                put(e, "exception base", clean(inspect.signature(obj.__init__)))
            if e.symbol == "scipy.optimize.OptimizeResult" and not by_name.get(
                e.symbol
            ):
                put(e, "mapping base", clean(inspect.signature(dict.__init__)))
            if (
                e.kind == "class"
                and e.obj is not UNKNOWN
                and getattr(e.obj, "__module__", "") == "scipy.stats._biasedurn"
            ):
                path = c.src / "scipy/stats/_biasedurn.pyx"
                text = path.read_text(encoding="utf-8").split(
                    "cdef class " + e.obj.__name__ + ":"
                )[1]
                init = re.search(r"def __cinit__\(self, (.+?)\):", text)[1]
                put(
                    e,
                    "Cython constructor",
                    "(" + ", ".join(t.split()[-1] for t in init.split(",")) + ")",
                )
            if not by_name.get(e.symbol):
                reason = (
                    "manual only"
                    if "unresolved" in e.origins
                    else "opaque extension type"
                    if e.kind == "class"
                    else "no inspectable signature"
                )
                gaps.append((e.symbol, reason, e.source))
    c.info["call_forms"] = by_name
    c.info["parameter_names"] = params
    c.csv("interfaces/calls.csv", "symbol form signature parameters source", rows)
    c.csv(
        "interfaces/positions.csv",
        "symbol position parameter kind default annotation",
        args,
    )
    c.csv("interfaces/opaque.csv", "symbol reason source", gaps)


def alternatives(dtype):
    """Only brace-delimited declarations and explicit literal lists indicate alternatives."""
    vals = []
    for group in re.findall(r"\{([^{}]+)\}", dtype):
        if "," not in group and " or " not in group:
            continue
        if re.fullmatch(r"[\w ]+,\s*\w+\s*", group) and any(
            x in group for x in ("shape", "ndim")
        ):
            continue
        for match in re.finditer(
            r"""'([^']*)'|"([^"]*)"|(?:^|,)\s*(-?\d+(?:\.\d+)?|True|False|None)(?=\s*,|$)""",
            group,
        ):
            item = next(x for x in match.groups() if x is not None)
            vals.append(item)
    if not vals and not ("{" in dtype or "array(" in dtype):
        names = re.findall(r"""(?:'([^']+)'|"([^"]+)")""", dtype)
        if len(names) > 1 and (" or " in dtype or "," in dtype):
            vals.extend(a or b for a, b in names)
    return tuple(dict.fromkeys(vals))


def literal_description(info):
    info = ascii_punctuation(info)
    start = re.search(
        r"(?:one of|allowed values are|available options are|following strings|must be either|can be either|valid values are)[:, ]+",
        info,
        re.IGNORECASE,
    )
    if not start:
        return ()
    segment = info[start.end() :].split(". ", 1)[0]
    choices = re.findall(r"""['"]([\w /.+=-]{1,40})['"]""", segment)
    return tuple(dict.fromkeys(choices)) if len(choices) >= 2 else ()


def callback_forms(field, key):
    dtype = ascii_punctuation(field.dtype)
    things = [
        dtype,
        ascii_punctuation(field.info),
        *map(ascii_punctuation, field.code),
        *field.literals,
    ]
    names = {
        key,
        "func",
        "fun",
        "f",
        "g",
        "jac",
        "hess",
        "hessp",
        "callback",
        "event",
        "filter",
        "weight",
        "cost_func",
        "map",
        "workers",
        "method",
        "matvec",
        "rmatvec",
        "matmat",
        "rmatmat",
        "fprime",
        "operator",
        "op",
        "kernel",
        "solver",
        "cdist",
        "pdist",
    }
    forms = []
    for text in things:
        for m in re.finditer(r"(?<![\w.])([a-zA-Z]\w*)\s*(\([^()\n]{0,100}\))", text):
            if m[1] not in names:
                continue
            if re.search(r"\b(?:lambda|if|import)\b|https?:", m[2]):
                continue
            forms.append(m[1] + m[2])
    return tuple(dict.fromkeys(forms))


def doc_contracts(c):
    fields = []
    params = []
    raises = []
    options = []
    for name, blocks in c.fields.items():
        recipe = c.recipes.get(name)
        base = c[recipe[0] if recipe else name]
        url = recipe[3] if recipe else base.reference
        indices = defaultdict(int)
        for item in blocks:
            group = item.group
            keys = identifiers(item.name)
            fieldtype = doc_type(item.dtype)
            parent = " ".join(identifiers(item.parent))
            pos = indices[group, parent]
            indices[group, parent] += 1
            if group in INPUTS:
                if not keys:
                    if (
                        not item.parent
                        and item.name
                        and not item.name.startswith("Additional keyword arguments")
                    ):
                        c.alert("compound parameter", (name, item.name))
                    continue
                if item.parent and not parent:
                    continue
                for key in keys:
                    if key == "or":
                        continue
                    if item.parent:
                        options.append((name, parent, key, fieldtype, url))
                        continue
                    params.append((name, group, pos, key, fieldtype, url))
                    if (
                        recipe
                        and group == "Parameters"
                        and recipe[1] == "method"
                        and recipe[2] in ("SLSQP", "trust-constr")
                    ):
                        options.append((name, "options", key, fieldtype, url))
                    c.info["parameter_names"][name].add(key)
                    if group == "Options":
                        options.append((name, "options", key, fieldtype, url))
                    for form, vals in (
                        ("declaration", alternatives(fieldtype)),
                        ("description", literal_description(item.info)),
                    ):
                        for val in vals:
                            c.choices.append((name, key, form, val, url))
                    if re.search(
                        r"callable|function|LowLevelCallable|callback|map-like|operator\b",
                        fieldtype,
                        re.IGNORECASE,
                    ):
                        patterns = callback_forms(item, key)
                        for val in patterns or ("",):
                            c.callbacks.append((name, key, val, fieldtype, url))
            elif group in ("Returns", "Yields", "Attributes"):
                if item.parent and not (parent and keys):
                    continue
                if not keys and not fieldtype:
                    fieldtype = doc_type(item.name)
                    if not fieldtype:
                        continue
                for key in keys or ("",):
                    value = (
                        name,
                        group,
                        parent,
                        pos,
                        key,
                        fieldtype,
                        " ".join(item.linked),
                        url,
                    )
                    if group == "Attributes":
                        fields.append(value)
                    else:
                        c.returns.append(value)
                        c.info.setdefault("return_blocks", {})[
                            name, group, parent, pos, key
                        ] = item.block
            elif group in ("Raises", "Warns"):
                label = ascii_punctuation(item.name or item.dtype)
                if len(label) <= 100:
                    raises.append((name, group, label, url))
    result_fields = "symbol group parent position field type linked reference"
    c.csv(
        "interfaces/parameters.csv",
        "symbol group position parameter type reference",
        params,
    )
    c.csv("interfaces/options.csv", "symbol container option type reference", options)
    c.csv("interfaces/attributes.csv", result_fields, fields)
    c.csv("interfaces/returns.csv", result_fields, c.returns)
    c.csv("interfaces/exceptions.csv", "symbol action exception reference", raises)
    c.info["options"] = options
    c.info["parameters"] = params
