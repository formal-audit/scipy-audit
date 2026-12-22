"""Inspect return values without serializing caller data or invoking descriptors."""

from __future__ import annotations

import inspect
from collections import defaultdict

import numpy as np

from .registries import target
from .surface import qualified, quiet


def typename(value):
    if isinstance(value, type):
        return "type[" + qualified(value) + "]"
    cls = type(value)
    if cls is np.ndarray:
        return "numpy.ndarray"
    return qualified(cls).removeprefix("builtins.")


def fields(value):
    cls = value if inspect.isclass(value) else type(value)
    positions = getattr(cls, "_fields", ())
    positions = (
        positions
        if isinstance(positions, tuple) and all(isinstance(s, str) for s in positions)
        else ()
    )
    if isinstance(value, dict):
        for key, item in sorted(value.items(), key=lambda it: str(it[0])):
            if not isinstance(key, str):
                continue
            if cls is dict:
                yield "[" + repr(key) + "]", "key", "", item
            elif not key.startswith("_"):
                yield "." + key, "attribute", "", item
        if not cls.__module__.startswith("scipy"):
            return
    elif isinstance(value, tuple):
        for i, item in enumerate(value):
            if positions and i < len(positions):
                yield "." + positions[i], "field", str(i), item
            else:
                yield "[" + str(i) + "]", "position", str(i), item
    elif isinstance(value, list):
        if value:
            yield "[i]", "element", "", value[0]
        return
    if not cls.__module__.startswith("scipy."):
        return
    saved = set(positions)
    if not inspect.isclass(value):
        for key, item in sorted(getattr(value, "__dict__", {}).items()):
            if key.startswith("_") or key in saved:
                continue
            saved.add(key)
            yield "." + key, "attribute", "", item
    for base in cls.__mro__:
        if not base.__module__.startswith("scipy."):
            continue
        for key, obj in sorted(vars(base).items()):
            if key.startswith("_") or key in saved:
                continue
            saved.add(key)
            kind = (
                "method"
                if callable(obj) or isinstance(obj, (classmethod, staticmethod))
                else "property"
                if isinstance(obj, property)
                else "attribute"
            )
            yield "." + key, kind, "", obj


def cases():
    from examples import results

    for group in (
        results.statistics,
        results.optimization,
        results.calculus,
        results.matrices,
        results.geometry,
        results.objects,
    ):
        iterator = group()
        for name, case, value in iterator:
            yield (
                "scipy." + name,
                case,
                value,
                "examples/results.py#L" + str(iterator.gi_frame.f_lineno),
            )


def observations(c):
    rows = []
    trial = []
    objects = []
    receivers = defaultdict(set)
    by_owner = defaultdict(list)
    class_names = {
        e.obj: e.symbol
        for e in c.entries.values()
        if e.kind == "class"
        and e.public
        and not e.alias
        and not e.owner
        and inspect.isclass(e.obj)
    }
    legal_data = {"__header__", "__version__", "__globals__"}

    def object_route(owner, case, path, item, loc):
        cls = type(item)
        for base in cls.__mro__:
            if base in class_names:
                objects.append(
                    (
                        owner,
                        case,
                        path,
                        typename(item),
                        class_names[base],
                        "class" if cls is base else "subclass",
                        loc,
                    )
                )
                break

    def where(owner, cond):
        if cond.endswith("()"):
            return owner + "()." + cond
        return owner + "()"

    def children(owner, case, parent, obj, loc, depth=0):
        cls = type(obj)
        if depth > 3:
            return
        if isinstance(obj, np.ndarray) and depth:
            return
        for suffix, kind, position, item in fields(obj):
            path = parent + suffix
            ty = typename(item)
            declared = class_names.get(cls, "")
            destination = (
                declared + suffix if declared and declared + suffix in c.entries else ""
            )
            tag = "public"
            if (
                owner == "scipy.io.loadmat"
                and kind == "key"
                and suffix[2:-2] not in legal_data
            ):
                tag = "input"
            if kind in ("method", "property") and not destination and declared:
                tag = "observed"
            rows.append(
                (
                    owner,
                    case,
                    path,
                    kind,
                    position,
                    ty,
                    typename(obj),
                    destination,
                    tag,
                    loc,
                )
            )
            if tag != "input":
                by_owner[owner].append((path, kind, destination))
                if kind not in ("method", "property"):
                    object_route(owner, case, path, item, loc)
            if kind not in ("method", "property") and (
                isinstance(item, (tuple, dict))
                or isinstance(item, list)
                and item
                and type(item[0]).__module__.startswith("scipy")
                or type(item).__name__.endswith(
                    ("Result", "Results", "Function", "Interval", "Region", "Bunch")
                )
            ):
                children(owner, case, path, item, loc, depth + 1)

    with quiet():
        for owner, case, value, loc in cases():
            if owner not in c.entries or not c[owner].public:
                raise ValueError((owner, case))
            parent = where(owner, case)
            name = typename(value)
            trial.append((owner, case, parent, name, loc))
            object_route(owner, case, parent, value, loc)
            receivers[owner].add(name)
            children(owner, case, parent, value, loc)
    for owner, items in by_owner.items():
        seen = set()
        for path, kind, dest in items:
            if path in seen:
                continue
            seen.add(path)
            if dest and c[owner].kind == "class":
                continue
            target(
                c,
                path,
                owner,
                "result " + kind,
                "results",
                owner,
                "result",
                path[len(owner) :],
                dest,
            )
    c.info["trials"] = trial
    c.info["observations"] = rows
    c.info["result_objects"] = objects
    c.csv(
        "interfaces/result-objects.csv",
        "symbol example path type public_class relation location",
        objects,
    )
    declared_results(c, rows)
    from .instances import instance_paths

    instance_paths(c)
    c.csv(
        "interfaces/trials.csv", "symbol example receiver result_type location", trial
    )
    c.csv(
        "interfaces/observations.csv",
        "symbol example path kind position type container declaration evidence location",
        rows,
    )
    c.csv(
        "interfaces/result-types.csv",
        "symbol type",
        ((name, ty) for name in receivers for ty in receivers[name]),
    )
    covered = {(owner, case.lower()) for owner, case, *_ in trial}
    for owner, _, choice, _ in c.recipes.values():
        if (owner, choice.lower()) not in covered:
            c.alert("unsampled solver", (owner, choice))


def declared_results(c, observed):
    """Relate nested return fields in the manual to the examples that produce them."""
    by_owner = defaultdict(list)
    for owner, case, path, kind, _, _, _, _, tag, location in observed:
        if tag != "input":
            by_owner[owner].append((case, path, kind, location))
    links = []
    positions = defaultdict(dict)
    for name, group, parent, index, field, *_ in c.returns:
        if not parent:
            positions[name][field] = index
    for name, group, parent, index, field, _, _, url in c.returns:
        if not parent or not field:
            continue
        owner, _, selector, _ = c.recipes.get(name, (name, "", "", ""))
        base = owner + "()"
        if len(positions[name]) > 1:
            base += f"[{positions[name][parent]}]"
        prefixes = [base]
        block = c.info["return_blocks"][name, group, parent, index, field]
        if owner == "scipy.integrate.cubature" and block:
            prefixes = [base + ".regions[i]"]
        if owner == "scipy.stats.ecdf" and block:
            prefixes = [base + ".cdf", base + ".sf"]
        if owner == "scipy.stats.anderson":
            selector = "default" if block else "interpolate"
        possible = {
            item + tail
            for item in prefixes
            for tail in ("." + field, "[" + repr(field) + "]")
        }

        matches = [
            (case, path, loc)
            for case, path, kind, loc in by_owner[owner]
            if path in possible
            and (not selector or case.casefold() == selector.casefold())
        ]
        if not matches:
            c.alert("unobserved return field", (name, group, parent, field))
        for case, path, loc in matches:
            links.append((name, parent, index, field, owner, case, path, loc, url))
    c.csv(
        "interfaces/return-fields.csv",
        "symbol parent position field producer example path location reference",
        links,
    )
