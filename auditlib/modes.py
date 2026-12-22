"""Map parameter alternatives, callback conventions and source comparison sites."""

from __future__ import annotations

import ast
import re
from collections import defaultdict

from .contracts import INPUTS, ascii_punctuation, identifiers
from .model import GITHUB
from .native import at
from .registries import target

LISTS = {
    "alternative",
    "bc_type",
    "boundary",
    "callback_type",
    "convention",
    "count_sort",
    "criterion",
    "deriv",
    "distance_sort",
    "distribution",
    "ext",
    "factorization_method",
    "form",
    "ftype",
    "hypersphere",
    "init",
    "interpolation",
    "interpolation_method",
    "kernel",
    "kind",
    "lambda_",
    "loss",
    "lsq_solver",
    "method",
    "mode",
    "nan_policy",
    "norm",
    "optimization",
    "orientation",
    "output",
    "permc_spec",
    "permutation_type",
    "plot_type",
    "reduction_method",
    "return_singular_vectors",
    "rtype",
    "select",
    "sort",
    "statistic",
    "strategy",
    "tr_solver",
    "trans",
    "truncate_mode",
    "type",
    "var_calc",
    "verbose",
    "which",
    "zero_method",
}


def listed_choices(key, item):
    if key not in LISTS and not (key == "scale" and "str" in item.dtype):
        return
    for bullet in item.bullets:
        text = ascii_punctuation(bullet)
        if key in ("ftype", "output") and ":" in text:
            text = text.partition(":")[2].strip()
        if key == "ext":
            text = text.removeprefix("if ext=").replace(" of '", " or '")
        delim = r"(?:\s+(?:or|and)\s+|,\s*)"
        atom = r"""(?:'([^']{1,48})'|"([^"]{1,48})"|([A-Za-z0-9][\w.-]*)(?=$|\s*(?:[:,]|[(]default[)]|->|\bor\b)))"""
        while hit := re.match(atom, text):
            val = next(z for z in hit.groups() if z)
            if val not in (
                "array_like",
                "callable",
                "ndarray",
                "NoneType",
                "object",
                "str",
                "or",
                "deriv_value",
                "order",
            ) and (key == "form" or val not in ("array", "function")):
                yield val
            rest = text[hit.end() :]
            sep = re.match(delim, rest)
            if not sep:
                break
            text = rest[sep.end() :]


FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
CASE = {"lower", "upper", "casefold", "strip", "capitalize"}
SCALARS = {"True", "False", "None"}


def nested_value(node):
    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and 0 < len(node.value) <= 60
        and "\n" not in node.value
    ):
        yield node.value
    if isinstance(node, (ast.Tuple, ast.List, ast.Set, ast.Dict)):
        items = node.keys if isinstance(node, ast.Dict) else node.elts
        for item in items:
            if isinstance(item, ast.Constant):
                yield from nested_value(item)


def direct_children(tree):
    for node in ast.iter_child_nodes(tree):
        if isinstance(node, (*FUNCTIONS, ast.ClassDef, ast.Lambda)):
            continue
        yield node
        yield from direct_children(node)


def comparisons(fn, params):
    def origin(expr):
        if isinstance(expr, ast.Name):
            return parameters.get(expr.id, "")
        if (
            isinstance(expr, ast.Call)
            and isinstance(expr.func, ast.Attribute)
            and expr.func.attr in CASE
        ):
            return origin(expr.func.value)
        return ""

    parameters = {p: p for p in params}
    groups = {}
    for node in direct_children(fn):
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for name in targets:
                if not isinstance(name, ast.Name):
                    continue
                if base := origin(node.value):
                    parameters[name.id] = base
                if isinstance(node.value, (ast.List, ast.Set, ast.Tuple, ast.Dict)):
                    groups[name.id] = list(nested_value(node.value))
        if isinstance(node, ast.Compare):
            left = node.left
            for op, right in zip(node.ops, node.comparators):
                if isinstance(op, (ast.In, ast.NotIn, ast.Eq, ast.NotEq)):
                    key = origin(left)
                    if key:
                        items = (
                            groups.get(right.id, ())
                            if isinstance(right, ast.Name)
                            else nested_value(right)
                        )
                        for value in items:
                            yield key, value, node.lineno, "comparison"
                    if (key := origin(right)) and isinstance(op, (ast.Eq, ast.NotEq)):
                        for value in nested_value(left):
                            yield key, value, node.lineno, "comparison"
                left = right
        elif isinstance(node, ast.Match):
            if key := origin(node.subject):
                for case in node.cases:
                    for expr in ast.walk(case.pattern):
                        if isinstance(expr, ast.MatchValue):
                            for value in nested_value(expr.value):
                                yield key, value, expr.lineno, "pattern"
        elif isinstance(node, ast.arg):
            if node.arg not in params:
                continue
            for sub in ast.walk(node.annotation) if node.annotation else ():
                if (
                    isinstance(sub, ast.Subscript)
                    and ast.unparse(sub.value).split(".")[-1] == "Literal"
                ):
                    for value in nested_value(sub.slice):
                        yield node.arg, value, sub.lineno, "typing"


def inspect_modes(c):
    paths = defaultdict(list)
    for e in c.entries.values():
        if (
            e.public
            and not e.alias
            and e.kind in ("function", "method", "class", "multimethod", "runner")
        ):
            path, _, lineno = e.source.partition("#L")
            if path.endswith(".py") and lineno:
                paths[path].append((e, int(lineno)))
    result = set()
    for path, entries in paths.items():
        text = (c.src / path).read_text(encoding="utf-8")
        tree = ast.parse(text)
        nodes = {}
        for node in ast.walk(tree):
            if not isinstance(node, (*FUNCTIONS, ast.ClassDef)):
                continue
            start = min([node.lineno] + [d.lineno for d in node.decorator_list])
            for idx in range(start, node.lineno + 1):
                nodes[idx] = node
        cache = {}
        for e, n in entries:
            node = nodes.get(n)
            if not node:
                continue
            if isinstance(node, ast.ClassDef):
                if e.kind not in ("class", "runner"):
                    continue
                method = "__init__" if e.kind == "class" else "__call__"
                node = next(
                    (
                        v
                        for v in node.body
                        if isinstance(v, FUNCTIONS) and v.name == method
                    ),
                    None,
                )
                if not node:
                    continue
            params = frozenset(c.info["parameter_names"][e.symbol])
            if not params:
                continue
            if (node, params) not in cache:
                cache[node, params] = list(comparisons(node, params))
            for param, value, line, how in cache[node, params]:
                result.add((e.symbol, param, value, how, at(path, line)))
    for name, param, val, how, source in sorted(result):
        c.choices.append((name, param, how, val, GITHUB + source))
    c.csv(
        "interfaces/comparisons.csv", "symbol parameter value evidence source", result
    )


def owner_of(c, name):
    if name in c.entries:
        return name
    if name in c.info["targets"]:
        return c.info["targets"][name].owner
    raise ValueError(("Unknown owner", name))


def display_value(value):
    if value in SCALARS or re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", value):
        return value
    return repr(value)


def nested_inputs(c):
    """Classify nested manual entries by how callers supply or receive them."""
    tasks = c.info["targets"]
    solver = {
        (t.section, t.parameter): t
        for t in tasks.values()
        if t.group == "solver-options"
    }
    rows = []
    for name, parent, key, dtype, url in c.info["options"]:
        owner = owner_of(c, name)
        primary = c[owner].alias or owner
        if (name, key) in solver:
            t = solver[name, key]
        elif parent in (
            "boundary",
            "count_sort",
            "distance_sort",
            "method",
            "mode",
            "norm",
            "truncate_mode",
        ):
            t = tasks[f"{primary}({parent}={display_value(key)})"]
        elif parent in ("dist", "events"):
            t = tasks[f"{primary}({parent}.{key})"]
        else:
            if parent in ("kw", "kwargs") or primary == "scipy.integrate.solve_ivp":
                path = f"{primary}({key}=...)"
                kind = "keyword"
            elif parent in ("options", "minimizer_kwargs", "constraints"):
                path = f"{primary}.{parent}[{key!r}]"
                kind = "mapping key"
            elif parent in ("callback", "res"):
                path = f"{primary}({parent}.{key})"
                kind = "callback field"
            elif parent == "optimizer":
                path = f"{primary}({parent}({key}=...))"
                kind = "optimizer argument"
            else:
                raise ValueError(("Unclassified nested field", name, parent, key))
            if path not in tasks:
                target(
                    c,
                    path,
                    primary,
                    kind,
                    "inputs",
                    primary,
                    key,
                    dtype,
                    reference=c[primary].reference,
                    scope="documented",
                )
            t = tasks[path]
        rows.append((name, parent, key, t.kind, dtype, t.contract, url))
    c.csv(
        "interfaces/inputs.csv",
        "symbol container name kind type contract reference",
        rows,
    )


CONDITION = re.compile(
    r"""(?<![\w.])([A-Za-z]\w*)\s*(?:={1,2}|!=|\bis(?:\s+not)?\s+|\bset to\s+|\bof\s+|\bmust be\s+|\bcan be\s+)\s*['"]([a-zA-Z0-9_./+*?!<>=:() -]{1,48})['"]"""
)


def conditional_arguments(c):
    """Index quoted spellings in parameter descriptions and return conditions."""
    from examples.conditions import trials

    quoted = set()
    rows = []
    for name, blocks in c.fields.items():
        owner = owner_of(c, name)
        url = (
            c[name].reference
            if name in c.entries
            else c.info["targets"][name].reference
        )
        for item in blocks:
            for raw in (item.info, *item.bullets):
                for hit in CONDITION.finditer(ascii_punctuation(raw)):
                    param, val = hit.groups()
                    if param not in c.info["parameter_names"][name]:
                        continue
                    if name in c.recipes and c.recipes[name][1] == param:
                        name_for_param = owner
                    else:
                        name_for_param = name
                    quoted.add((name_for_param, param, val))
                    rows.append(
                        (
                            name_for_param,
                            param,
                            val,
                            item.group,
                            ascii_punctuation(item.name),
                            url,
                        )
                    )
                    c.choices.append((name_for_param, param, "condition", val, url))
    c.csv(
        "interfaces/conditions.csv",
        "symbol parameter value group label reference",
        rows,
    )
    locations = {
        "scipy.stats.anderson": ("scipy/stats/_morestats.py", 2390, 2609),
        "scipy.stats.mannwhitneyu": ("scipy/stats/_mannwhitneyu.py", 309, 207),
    }
    observations = []
    for name, value, field, outcome in trials():
        source, mention, implementation = locations[name]
        rejected = outcome == "ValueError"
        loc = at(source, mention if rejected else implementation)
        if (
            value
            not in (c.src / source)
            .read_text(encoding="utf-8")
            .splitlines()[(mention if rejected else implementation) - 1]
        ):
            raise ValueError(("Selector source", loc))
        if rejected and (name, "method", value) not in quoted:
            raise ValueError((name, value))
        c.choices.append((name, "method", "trial", value, GITHUB + loc))
        contract = f"{name}(method={value!r})"
        observations.append(
            (contract, name, "method", value, field, outcome, loc, c[name].reference)
        )
    c.csv(
        "interfaces/method-trials.csv",
        "contract symbol parameter value field outcome source reference",
        observations,
    )
    c.info["method_trials"] = {row[0]: row[5] for row in observations}


def modes(c):
    conditional_arguments(c)
    for symbol, blocks in c.fields.items():
        if symbol not in c.entries and symbol not in c.info["targets"]:
            raise ValueError(symbol)
        url = (
            c[symbol].reference
            if symbol in c.entries
            else c.info["targets"][symbol].reference
        )
        for field in blocks:
            if field.parent or field.group not in INPUTS:
                continue
            for key in identifiers(field.name):
                for val in listed_choices(key, field):
                    c.choices.append((symbol, key, "list", val, url))
    inspect_modes(c)
    groups = defaultdict(dict)
    for name, param, evidence, value, url in c.choices:
        groups[name, param, value][evidence] = url
    rows = []
    for (name, param, value), items in sorted(groups.items()):
        owner = owner_of(c, name)
        if c[owner].alias:
            continue
        field = name + "(" + param + "=" + display_value(value) + ")"
        annotation = " · ".join(sorted(items))
        if field in c.info["method_trials"]:
            outcome = c.info["method_trials"][field]
            annotation += " · " + (
                "raises " + outcome if outcome != "present" else "field observed"
            )
        if field not in c.info["targets"]:
            kind = next(
                k
                for k in (
                    "declaration",
                    "description",
                    "condition",
                    "list",
                    "registry",
                    "method",
                    "dispatch",
                    "typing",
                    "trial",
                    "comparison",
                    "pattern",
                )
                if k in items
            )
            url = items[kind]
            source = url.removeprefix(GITHUB) if url.startswith(GITHUB) else ""
            manual = "" if source else url
            scope = (
                "exposed"
                if kind in ("comparison", "pattern")
                else "documented"
                if kind in ("declaration", "description", "condition", "list")
                else "public"
            )
            target(
                c,
                field,
                owner,
                "parameter choice",
                "modes",
                name,
                param,
                value,
                annotation,
                source,
                manual,
                scope,
            )
        rows.append(
            (
                field,
                name,
                param,
                value,
                " ".join(sorted(items)),
                c.info["targets"][field].scope,
            )
        )
    c.csv(
        "interfaces/modes.csv", "contract symbol parameter value evidence scope", rows
    )
    nested_inputs(c)
    callbacks = defaultdict(list)
    for name, param, form, dtype, url in c.callbacks:
        callbacks[name, param].append((form, dtype, url))
    for (name, param), values in sorted(callbacks.items()):
        owner = owner_of(c, name)
        if c[owner].alias:
            continue
        key = f"{name}({param}=callback)"
        examples = sorted({"`" + v[0].replace("`", "'") + "`" for v in values if v[0]})
        detail = " · ".join(examples)
        target(
            c,
            key,
            owner,
            "callback parameter",
            "variants",
            name,
            param,
            "callback",
            detail,
            reference=values[0][2],
            scope="documented",
        )
