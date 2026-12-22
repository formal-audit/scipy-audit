"""Match NumPy ufunc dispatch, extension entry points and Array API capabilities."""

from __future__ import annotations

import importlib
import json
from collections import defaultdict

import numpy as np

from .model import GITHUB, ROOT, UNKNOWN, clean, read
from .registries import target
from .surface import qualified


def variants(obj):
    if isinstance(obj, np.ufunc):
        yield "", obj
    elif isinstance(obj, tuple):
        for k, v in enumerate(obj):
            if isinstance(v, np.ufunc):
                yield "diff_n=" + str(k), v
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, np.ufunc):
                if not isinstance(k, tuple) or len(k) != 2:
                    raise ValueError(k)
                yield f"norm={k[0]}, diff_n={k[1]}", v


def ufuncs(c):
    raw = defaultdict(list)
    rows = []
    routes = []
    covered = set()
    library = {}
    for ext in ("_special_ufuncs", "_gufuncs", "_ufuncs"):
        module = importlib.import_module("scipy.special." + ext)
        for key, obj in vars(module).items():
            if key.startswith("__"):
                continue
            for variant, func in variants(obj):
                raw[id(func)].append((ext, key, variant))
                library[id(func)] = func
    lookup = c.info["source_lookup"].index
    platform_changes = defaultdict(list)
    platform_loops = []
    for r in read(ROOT / "release/differences.csv"):
        if r["kind"] == "loop":
            name, loop = r["item"].split(" ", 1)
            platform_changes[name].append((r["profile"], loop, r["change"]))

    def record(name, variant, func, main, scope, source):
        if id(func) not in raw:
            raise ValueError("Unregistered ufunc " + name)
        ext, key, slot = raw[id(func)][0]
        if slot != variant:
            raise ValueError((name, slot, variant))
        covered.add(id(func))
        if not source:
            source = lookup.get("scipy.special." + key, "")
        if not source:
            c.alert("extension location", (name, variant, ext, key))
        providers = " ".join(f"scipy.special.{m}.{n}" for m, n, _ in raw[id(func)])
        rows.append(
            (
                name,
                variant,
                func.__name__,
                scope,
                func.nin,
                func.nout,
                func.signature or "",
                str(func.identity),
                providers,
                source,
            )
        )
        for i, loop in enumerate(func.types):
            if (
                len(loop.split("->")[0]) != func.nin
                or len(loop.split("->")[1]) != func.nout
            ):
                raise ValueError((name, loop))
            ins, outs = loop.split("->")
            if main and not c[name].alias:
                label = (
                    name + ("(" + variant + ")" if variant else "") + " [" + loop + "]"
                )
                target(
                    c,
                    label,
                    name,
                    "loop",
                    "dtype-loops",
                    c[name].leaf,
                    "dtype",
                    loop,
                    func.__name__,
                    source,
                )
            routes.append((name, variant, i, loop, ins, outs, scope, source))
        for profile, loop, change in platform_changes.pop(name, ()):
            if (
                not main
                or variant
                or c[name].alias
                or change not in ("added", "missing")
            ):
                raise ValueError(("Unexpected platform-specific loop", name, loop))
            available = change == "added"
            if available == (loop in func.types):
                raise ValueError(("Unexpected baseline loop", name, loop))
            label = f"{name} [{loop}]"
            if available:
                target(
                    c,
                    label,
                    name,
                    "loop",
                    "dtype-loops",
                    c[name].leaf,
                    "dtype",
                    loop,
                    func.__name__,
                    source,
                )
            platform_loops.append(
                (name, profile, loop, "present" if available else "absent", label)
            )

    for e in c.entries.values():
        if not e.public or e.owner or e.kind not in ("ufunc", "multiufunc"):
            continue
        if e.kind == "multiufunc":
            obj = e.obj._ufunc_or_ufuncs
            for variant, fn in variants(obj):
                settings = {n: v for n, v in e.obj._default_kwargs.items()}
                for field in variant.split(", "):
                    k, v = field.split("=")
                    settings[k] = int(v) if k == "diff_n" else v == "True"
                    c.choices.append((e.symbol, k, "dispatch", v, GITHUB + e.source))
                if fn is not e.obj._resolve_ufunc(**settings):
                    raise ValueError((e.symbol, settings))
                record(
                    e.symbol, variant, fn, True, e.scope, lookup.get(e.symbol, e.source)
                )
        else:
            record(e.symbol, "", e.obj, True, e.scope, e.source)
    for idx, func in library.items():
        if idx not in covered:
            ext, key, variant = raw[idx][0]
            record(f"scipy.special.{ext}.{key}", variant, func, False, "internal", "")
    if covered != raw.keys():
        raise ValueError("Missing special function provider")
    if platform_changes:
        raise ValueError(("Unmapped platform-specific loops", list(platform_changes)))
    c.info["platform_loops"] = platform_loops
    c.csv(
        "kernels/platform-loops.csv",
        "symbol profile signature availability contract",
        platform_loops,
    )
    c.csv(
        "kernels/ufuncs.csv",
        "symbol variant ufunc scope nin nout core_signature identity providers source",
        rows,
    )
    c.csv(
        "kernels/loops.csv",
        "symbol variant position signature input output scope source",
        routes,
    )
    c.info["ufuncs"] = rows
    c.info["loops"] = routes
    kernels = []
    path = "scipy/special/functions.json"
    text = (c.src / path).read_text(encoding="utf-8")
    for name, providers in json.loads(text).items():
        public = "scipy.special." + name
        source = lookup[public]
        for provider, signatures in providers.items():
            for fn, abstract in signatures.items():
                kernels.append(
                    (
                        public
                        if public in c.entries
                        else "scipy.special._ufuncs." + name,
                        provider,
                        fn,
                        abstract,
                        source,
                    )
                )
    c.csv("kernels/providers.csv", "symbol header function template source", kernels)


def sorted_tokens(obj):
    if obj is None or obj is False:
        return ""
    if isinstance(obj, (list, set, tuple)):
        return " ".join(
            str(val) for val in (sorted(obj) if isinstance(obj, set) else obj)
        )
    return clean(obj)


def conditions(info):
    def names(key):
        return sorted_tokens([name for name, _ in info.get(key, ())])

    flags = [
        key
        for key in ("cpu_only", "np_only", "out_of_scope", "jax_jit", "marray")
        if info.get(key)
    ]
    return (
        " ".join(flags),
        sorted_tokens(info.get("exceptions")),
        names("skip_backends"),
        names("xfail_backends"),
        names("warnings"),
        sorted_tokens(info.get("allow_dask_compute")),
    )


def array_api(c):
    from scipy._lib._array_api import xp_capabilities_table
    from scipy.special._support_alternative_backends import _special_funcs

    names = defaultdict(list)
    qualified_names = defaultdict(list)
    for e in c.entries.values():
        if (
            e.obj is not UNKNOWN
            and e.public
            and e.kind not in ("instance", "data", "module")
            and not e.owner
        ):
            names[id(e.obj)].append(e.symbol)
            name = qualified(e.obj)
            if name:
                qualified_names[name].append(e.symbol)
    rows = []
    for obj, info in xp_capabilities_table.items():
        src = qualified(obj)
        public = names.get(id(obj), []) or qualified_names.get(src, [])
        if not public:
            public = [src] if src else []
            scope = "internal"
        else:
            scope = "public"
        if not public:
            raise ValueError(("missing backend registration", obj))
        for name in public:
            rows.append((name, "function", scope, *conditions(info)))
            for key, inner in info["method_capabilities"].items():
                symbol = name + "." + key
                rows.append(
                    (
                        symbol,
                        "method",
                        scope if symbol in c.entries else "internal",
                        *conditions(inner),
                    )
                )
    c.csv(
        "interfaces/array-api.csv",
        "symbol level scope flags exceptions skipped xfail warnings dask_compute",
        rows,
    )
    details = []
    for spec in _special_funcs:
        fn = spec.func
        name = "scipy.special." + fn.__name__
        variants = spec.alt_names_map or {}
        details.append(
            (
                name,
                spec.n_args,
                sorted_tokens(spec.int_only),
                sorted_tokens(spec.positive_only),
                sorted_tokens(spec.scalar_or_0d_only),
                sorted_tokens(spec.python_int_only),
                sorted_tokens(spec.backends_with_func_in_xp),
                getattr(spec.generic_impl, "__name__", ""),
                json.dumps(variants, ensure_ascii=False, sort_keys=True),
                str(spec.torch_native),
            )
        )
    c.csv(
        "kernels/array-api.csv",
        "symbol arguments integer positive scalar python_int namespace_backends generic alternate_names torch_native",
        details,
    )
    c.info["caps"] = rows
    c.info["special_dispatch"] = details
