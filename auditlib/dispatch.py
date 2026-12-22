"""Join declared backend capabilities to dispatch examples and interface changes."""

from __future__ import annotations

from collections import defaultdict

from .model import ROOT, read
from .registries import target

LIBRARIES = {
    "torch": "PyTorch",
    "numpy": "NumPy",
    "cupy": "CuPy",
    "dask.array": "Dask",
    "jax.numpy": "JAX",
    "array_api_strict": "Array API Strict",
}


def dispatch(c):
    reported = {}
    cards = defaultdict(set)
    for name, library, device, cell, url in c.routes:
        reported[name, library, device] = cell
        cards[name].add(library)
    active = {
        name: flags
        for name, level, scope, flags, *_ in c.info["caps"]
        if scope == "public"
    }
    changes = {
        r["item"]: r["baseline"].split()[0] + " to " + r["observed"].split()[0]
        for r in read(ROOT / "release/configuration-differences.csv")
        if r["profile"] == "array-api"
        and r["kind"] == "name"
        and r["change"] == "different"
    }
    rows = []
    for name in sorted(cards.keys() | active.keys() | changes.keys()):
        if name not in c.entries:
            raise ValueError(name)
        e = c[name]
        detail = []
        if name in cards:
            detail.append("Capability table")
        if name in active:
            detail.append("Runtime registration")
        if name in changes:
            detail.append("`" + changes[name] + "`")
        key = name + " [Array API]"
        target(
            c,
            key,
            name,
            "array dispatch",
            "dispatch",
            e.module,
            "namespace",
            "array API",
            " · ".join(detail),
            scope=e.scope,
        )
        rows.append(
            (
                key,
                name,
                "yes" if name in cards else "",
                "yes" if name in active else "",
                active.get(name, ""),
                changes.get(name, ""),
            )
        )
    c.csv(
        "interfaces/dispatch.csv",
        "contract symbol manual registered flags wrapper",
        rows,
    )
    cases = []
    lookup = set()
    for filename in ("backends", "gpu"):
        for row in read(ROOT / "release" / (filename + ".csv")):
            name = row["symbol"]
            library = LIBRARIES[row["library"]]
            device = row["input_device"]
            example = row["example"]
            lookup.add(name)
            key = f"{name} [{library} {device}, {example}]"
            manual = reported.get((name, library, device), "")
            result = row["comparison"]
            detail = " · ".join(
                filter(
                    None,
                    (
                        "Table " + manual if manual else "",
                        result,
                        row["output_device"],
                        row["dtype"],
                    ),
                )
            )
            target(
                c,
                key,
                name,
                "backend example",
                "backend-cases",
                name,
                library,
                example,
                detail,
                scope="documented" if manual and manual != "⛔" else "exposed",
            )
            cases.append(
                (
                    key,
                    name,
                    example,
                    library,
                    device,
                    row["output_device"],
                    row["output"],
                    row["dtype"],
                    manual,
                    result,
                    row["warnings"],
                )
            )
    if missing := {v[0] for v in c.info["special_dispatch"]} - lookup:
        raise ValueError(("Missing dispatch example", sorted(missing)))
    c.csv(
        "interfaces/backend-cases.csv",
        "contract symbol example library input_device output_device output dtype manual comparison warnings",
        cases,
    )
