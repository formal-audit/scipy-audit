"""Reconcile SciPy policy, documentation, exports and discoverable Python attributes."""

from __future__ import annotations

import ast
import importlib
import inspect
import json
import warnings
from collections import defaultdict
from contextlib import contextmanager

import numpy as np

from .model import SCOPES, UNKNOWN
from .profile import members, names, special_method


def qualified(x):
    return ".".join(
        s for s in (getattr(x, "__module__", ""), getattr(x, "__qualname__", "")) if s
    )


def category(x, attribute=False):
    if inspect.ismodule(x):
        return "module"
    if inspect.isclass(x):
        return "exception" if issubclass(x, BaseException) else "class"
    if isinstance(x, np.ufunc):
        return "ufunc"
    if isinstance(x, property):
        return "property"
    if isinstance(x, (classmethod, staticmethod)):
        return "method"
    if inspect.isdatadescriptor(x):
        return "attribute"
    name = type(x).__name__
    if name == "fortran":
        return "fortran"
    if name == "MultiUFunc":
        return "multiufunc"
    if name == "_Function":
        return "multimethod"
    if name.endswith("_gen") and type(x).__module__.startswith("scipy.stats"):
        return "distribution"
    if name.endswith("Model") and type(x).__module__.startswith("scipy.odr"):
        return "model"
    if callable(x):
        if attribute:
            return "method"
        if name == "PytestTester":
            return "runner"
        return "function"
    return "attribute" if attribute else "data"


def skip_lists(src):
    path = "scipy/_lib/tests/test_public_api.py"
    rows = {}
    for st in ast.parse((src / path).read_text(encoding="utf-8")).body:
        if (
            isinstance(st, ast.Assign)
            and isinstance(st.targets[0], ast.Name)
            and st.targets[0].id
            in ("PRIVATE_BUT_PRESENT_MODULES", "SKIP_LIST", "SKIP_LIST_2")
        ):
            for n in st.value.elts:
                rows[n.value] = (st.targets[0].id, path + "#L" + str(n.lineno))
    return rows


@contextmanager
def quiet():
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("always")
        yield messages


def namespaces(c):
    omitted = skip_lists(c.src)
    c.compat = sorted(
        n
        for n, (bucket, _) in omitted.items()
        if n not in c.modules
        and (
            bucket == "PRIVATE_BUT_PRESENT_MODULES"
            or n in ("scipy.integrate.lsoda", "scipy.version")
        )
    )
    rows = []
    for name, (group, location) in sorted(omitted.items()):
        scope = (
            "documented"
            if name in c.modules
            else "compatibility"
            if name in c.compat and name != "scipy.version"
            else "exposed"
        )
        rows.append((name, group, scope, location))
    c.csv("interfaces/exclusions.csv", "symbol upstream_list scope source", rows)
    problems = []
    modules = {}
    for key in c.modules + c.compat:
        with quiet() as log:
            m = modules[key] = importlib.import_module(key)
        if key in c.compat:
            c.add(
                key,
                "import",
                scope="exposed" if key == "scipy.version" else "compatibility",
                module=key,
                kind="module",
                obj=m,
            )
        c[key].obj = m
        if log:
            problems.append(
                (key, "import", " ".join(sorted({w.category.__name__ for w in log})))
            )
    for name, m in modules.items():
        if name not in c.modules:
            continue
        for leaf in set(getattr(m, "__all__", ())) | set(vars(m)):
            if leaf.startswith("_"):
                continue
            obj = vars(m).get(leaf)
            if (
                inspect.ismodule(obj)
                and obj.__name__ == name + "." + leaf
                and obj.__name__ not in modules
            ):
                raise ValueError("Unclassified import " + obj.__name__)
    records = []
    for name, m in modules.items():
        declared, visible, defined = names(m)
        has_all = hasattr(m, "__all__")
        keys = declared | visible | defined
        keys.update(
            e.leaf for e in c.entries.values() if e.symbol.rpartition(".")[0] == name
        )
        for key in sorted(keys):
            full = name + "." + key
            sources = {
                label
                for label, bucket in (
                    ("export", declared),
                    ("dir", visible),
                    ("attribute", defined),
                )
                if key in bucket
            }
            if full in c.entries and c[full].role:
                sources.add("reference")
            with quiet() as log:
                try:
                    obj = getattr(m, key)
                except AttributeError:
                    obj = UNKNOWN
            warns = " ".join(sorted({w.category.__name__ for w in log}))
            if warns:
                problems.append((full, "access", warns))
            if full in modules:
                scope = c[full].scope
            elif name in c.compat or (
                "reference" in sources
                or key in declared
                or not has_all
                and not key.startswith("_")
            ):
                scope = c[name].scope
            else:
                scope = "exposed"
            if obj is UNKNOWN:
                problems.append((full, "access", "AttributeError"))
                if full not in c.entries:
                    c.alert("unresolved export", full)
                    continue
            e = c.add(
                full,
                " ".join(sources - {"attribute"}),
                obj=obj,
                scope=scope,
                module=name,
                parent=m,
            )
            if sources == {"attribute"}:
                e.origins.add("attribute")
            if obj is not UNKNOWN:
                e.kind = category(obj)
            records.append(
                (
                    name,
                    key,
                    e.scope,
                    e.kind,
                    "yes" if has_all else "no",
                    " ".join(sorted(sources)),
                    warns,
                )
            )
    c.csv(
        "interfaces/namespaces.csv",
        "module name scope kind has_all evidence warning",
        records,
    )
    c.csv("interfaces/warnings.csv", "symbol operation warning", problems)
    c.info["namespaces"] = modules


def simple_aliases(c):
    by_obj = defaultdict(list)
    for e in c.entries.values():
        if e.obj is UNKNOWN or e.kind in ("module", "data", "attribute", "property"):
            continue
        by_obj[id(e.obj)].append(e)
    for group in by_obj.values():
        if len(group) < 2:
            continue

        def score(e):
            return (
                SCOPES.index(e.scope),
                "reference" not in e.origins,
                "export" not in e.origins,
                e.symbol.count("."),
                getattr(e.obj, "__name__", "") != e.leaf,
                len(e.symbol),
                e.symbol,
            )

        primary = min(group, key=score)
        for e in group:
            if e is not primary:
                e.alias = primary.symbol
                if not e.reference and primary.reference:
                    e.reference = primary.reference


def declaring(cls, leaf):
    return next((base for base in cls.__mro__ if leaf in vars(base)), None)


def member_obj(obj, key):
    try:
        raw = inspect.getattr_static(obj, key)
    except AttributeError:
        return UNKNOWN
    if isinstance(raw, (staticmethod, classmethod)) or (
        not inspect.isclass(obj) and inspect.isroutine(raw)
    ):
        try:
            return getattr(obj, key)
        except AttributeError:
            return raw
    return raw


def possible_member(text):
    import re

    if re.fullmatch(r"[A-Za-z_]\w*(?:\([^()]*\))?", text):
        return text.partition("(")[0]
    return ""


def owner_members(c, e):
    owner = e.symbol
    obj = e.obj
    cls = obj if inspect.isclass(obj) else type(obj)
    keys = defaultdict(set)
    for other in c.info["children"].get(owner, ()):
        keys[other].add("reference")
    for attr, _, _ in c.methods.get(owner, ()):
        keys[attr].add("table")
    for field in c.fields.get(owner, ()):
        if field.group == "Attributes" and not field.parent:
            if field.name.startswith("All parameters are available"):
                continue
            for k in field.name.partition(":")[0].split(","):
                if key := possible_member(k.strip()):
                    keys[key].add("attribute-list")
                elif k.strip():
                    c.alert("attribute notation", (owner, k.strip()))
    if e.kind in (
        "class",
        "exception",
        "distribution",
        "model",
        "ufunc",
        "multiufunc",
        "runner",
        "result",
        "instance",
    ):
        for attr in members(obj):
            keys[attr].add("member")
        for base in cls.__mro__:
            if base.__module__.startswith("scipy."):
                for k in vars(base).get("__static_attributes__", ()):
                    if not k.startswith("_"):
                        keys[k].add("source-field")
            for k in getattr(base, "__annotations__", {}):
                if not k.startswith("_"):
                    keys[k].add("annotation")
    for attr, extra in c.info.get("instance_keys", {}).get(owner, {}).items():
        keys[attr].update(extra)
    for key, sources in sorted(keys.items()):
        if (
            key.startswith("_")
            and not special_method(key)
            and not "reference" in sources
        ):
            continue
        symbol = owner + "." + key
        val = member_obj(obj, key)
        base = declaring(cls, key)
        base_name = qualified(base) if base else ""
        scope = e.scope
        if (
            e.public
            and special_method(key)
            and sources.isdisjoint({"reference", "table"})
        ):
            scope = "protocol"
        if key in ("__pyx_vtable__", "__reduce_cython__", "__setstate_cython__"):
            scope = "exposed"
        m = c.add(
            symbol,
            " ".join(sources),
            obj=val,
            parent=obj,
            scope=scope,
            owner=owner,
            module=e.module,
            base_class=base_name,
        )
        if val is not UNKNOWN:
            m.kind = category(val, True)
        elif m.role:
            m.kind = m.role.removeprefix("py:")
        elif "table" in sources:
            m.kind = "method"
        else:
            m.kind = "attribute"
        if e.alias and e.alias + "." + key in c.entries:
            m.alias = e.alias + "." + key
        if not m.reference and e.reference:
            m.reference = e.reference
        if val is UNKNOWN and sources.isdisjoint(
            {"attribute-list", "instance", "annotation", "source-field"}
        ):
            if symbol != "scipy.stats.sampling.FastGeneratorInversion.cdf":
                c.alert("unbound member", (symbol, sorted(sources)))
            else:
                m.scope = "documented"
                m.origins.add("unresolved")
        c.info["members"].append(
            (
                owner,
                key,
                m.kind,
                m.scope,
                " ".join(sorted(sources)),
                base_name,
                "class"
                if inspect.isclass(obj) and val is not UNKNOWN
                else "instance"
                if val is not UNKNOWN
                else "declaration",
            )
        )


def add_members(c):
    initial = list(c.entries.values())
    children = defaultdict(list)
    for e in initial:
        parent = e.symbol.rpartition(".")[0]
        if parent not in c.modules + c.compat and parent in c.entries:
            children[parent].append(e.leaf)
    c.info["children"] = children
    c.info["members"] = []
    owners = []
    for e in sorted(initial, key=lambda e: (bool(e.alias), e.symbol)):
        if e.obj is UNKNOWN or e.kind == "module" or not e.public:
            continue
        if (
            e.kind
            not in (
                "class",
                "exception",
                "distribution",
                "model",
                "ufunc",
                "multiufunc",
                "runner",
                "instance",
                "result",
            )
            and e.symbol not in children
            and e.symbol not in c.methods
        ):
            continue
        owners.append(e.symbol)
        owner_members(c, e)
    c.info["owners"] = owners
    from .wheels import platform_members

    platform_members(c)
    from .stubs import stubs

    stubs(c)
    c.csv(
        "interfaces/members.csv",
        "owner name kind scope origin declaring_class resolution",
        c.info["members"],
    )
    for e in c.entries.values():
        if not e.scope or not e.kind or not e.module:
            c.alert("unclassified", e.symbol)
        if not e.reference and e.module != e.symbol:
            e.reference = c[e.module].reference
    spec = {
        "namespaces": c.modules + c.compat + ["scipy.optimize.cython_optimize._zeros"],
        "references": sorted(
            e.symbol
            for e in initial
            if "reference" in e.origins and e.symbol.rpartition(".")[0] in c.modules
        ),
        "members": sorted(n for n in owners if "(" not in n),
    }
    c.put("interfaces/probe.json", json.dumps(spec, indent=2, sort_keys=True))


def survey(c):
    from .distributions import distributions
    from .instances import discover

    namespaces(c)
    simple_aliases(c)
    distributions(c)
    discover(c)
    add_members(c)
