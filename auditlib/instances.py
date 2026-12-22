"""Cross-check class pages against real instances, retaining subclass distinctions."""

from __future__ import annotations

import inspect
from collections import defaultdict

from .registries import target
from .surface import qualified, quiet

BASE_SAMPLES = {
    "scipy.integrate.OdeSolver",
    "scipy.integrate.DenseOutput",
    "scipy.interpolate.BivariateSpline",
    "scipy.optimize.HessianUpdateStrategy",
    "scipy.sparse.sparray",
    "scipy.sparse.spmatrix",
    "scipy.stats.qmc.QMCEngine",
}


def discover(c):
    from examples.instances import samples

    classes = {
        e.obj: e.symbol
        for e in c.entries.values()
        if e.public and e.kind == "class" and not e.alias and not e.owner
    }
    instances = defaultdict(lambda: defaultdict(set))
    rows = []
    results = []
    seen = set()
    with quiet():
        for cls, obj, loc in samples():
            owner = classes[cls]
            seen.add(owner)
            if obj is None:
                if owner != "scipy.interpolate.interp2d":
                    raise ValueError(owner)
                results.append((owner, "", "NotImplementedError", loc))
                continue
            typ = type(obj)
            label = qualified(typ)
            mode = (
                "direct"
                if typ is cls
                else "subclass example"
                if owner in BASE_SAMPLES
                else "factory"
            )
            results.append((owner, label, mode, loc))
            for key in sorted(set(dir(obj)) | set(getattr(obj, "__dict__", {}))):
                if key.startswith("_"):
                    continue
                on_base = inspect.getattr_static(cls, key, None) is not None
                if mode == "direct" or on_base:
                    instances[owner][key].add("instance")
                descriptor = inspect.getattr_static(obj, key, None)
                kind = (
                    "method"
                    if callable(descriptor)
                    or isinstance(descriptor, (classmethod, staticmethod))
                    else "attribute"
                )
                rows.append((owner, label, key, kind, mode, classes.get(typ, ""), loc))
    if missing := set(classes.values()) - seen:
        raise ValueError(("Missing class example", sorted(missing)))
    for e in c.entries.values():
        if e.alias in instances and not e.owner:
            instances[e.symbol] = instances[e.alias]
    c.info["instance_keys"] = instances
    c.info["instance_names"] = rows
    c.csv(
        "interfaces/instances.csv",
        "symbol returned_class construction example",
        results,
    )


def instance_paths(c):
    data = []
    checks = defaultdict(list)
    for owner, label, key, kind, mode, returned, example in c.info["instance_names"]:
        symbol = owner + "." + key
        if symbol in c.entries:
            relation = "class interface"
        elif (
            mode == "subclass example"
            and returned
            and returned + "." + key in c.entries
        ):
            relation = "example subclass"
            symbol = returned + "." + key
        elif mode != "direct":
            relation = "concrete instance"
            stem = (
                "scipy.integrate.RK45.dense_output"
                if owner == "scipy.integrate.DenseOutput"
                else owner
            )
            symbol = stem + "()." + key
            checks[symbol].append((owner, label, key, kind, returned))
        else:
            raise ValueError(("Missing direct instance member", symbol))
        data.append((owner, label, key, kind, relation, symbol, example))
    for symbol, values in sorted(checks.items()):
        if symbol in c.info["targets"]:
            if c.info["targets"][symbol].group != "results":
                raise ValueError(symbol)
            continue
        owner, label, key, kind, returned = values[0]
        types = ", ".join(sorted({v[1].split(".")[-1] for v in values}))
        target(
            c,
            symbol,
            owner,
            "instance " + kind,
            "instances",
            owner,
            key,
            types,
            types,
            scope="exposed",
        )
    c.csv(
        "interfaces/instance-members.csv",
        "owner returned_class member kind relation contract example",
        data,
    )
