"""Observe a wheel in a fresh interpreter. The worker depends only on SciPy and NumPy."""

import argparse
import importlib
import inspect
import json
import platform
import sysconfig
import warnings
from pathlib import Path


def special_method(name):
    return (
        name.startswith("__")
        and name.endswith("__")
        and name
        not in {
            "__dict__",
            "__class__",
            "__module__",
            "__weakref__",
            "__name__",
            "__doc__",
            "__qualname__",
            "__abstractmethods__",
            "__annotations__",
            "__annotate__",
            "__static_attributes__",
            "__firstlineno__",
            "__slots__",
            "__orig_bases__",
            "__parameters__",
            "__type_params__",
            "__match_args__",
            "__final__",
            "__dataclass_fields__",
            "__dataclass_params__",
            "__classcell__",
            "__annotations_cache__",
            "__annotate_func__",
            "__signature__",
            "__text_signature__",
            "__wrapped__",
            "__version__",
            "__file__",
        }
    )


def members(obj):
    """Resolve custom and inherited names without executing instance properties."""
    if inspect.isclass(obj):
        cls = obj
        instance = ()
    else:
        cls = type(obj)
        instance = getattr(obj, "__dict__", {})
    names = {key for key in instance if not key.startswith("_")}
    for base in cls.__mro__:
        if base is object:
            continue
        for key, descriptor in vars(base).items():
            if (
                not key.startswith("_")
                or special_method(key)
                and descriptor is not None
                and (
                    base.__module__ != "builtins"
                    or cls is base
                    or key
                    in {
                        "__iter__",
                        "__getitem__",
                        "__setitem__",
                        "__delitem__",
                        "__contains__",
                        "__len__",
                        "__reversed__",
                        "__add__",
                        "__mul__",
                        "__rmul__",
                        "__or__",
                        "__ror__",
                        "__ior__",
                        "__eq__",
                        "__ne__",
                        "__lt__",
                        "__le__",
                        "__gt__",
                        "__ge__",
                    }
                )
            ):
                names.add(key)
    return names


def names(module):
    declared = set(getattr(module, "__all__", ()))
    visible = {x for x in dir(module) if not x.startswith("_")}
    defined = {x for x in vars(module) if not x.startswith("_")}
    return declared, visible, defined


def observe(spec):
    import numpy
    import scipy

    modules = {}
    problems = {}
    for name in spec["namespaces"]:
        try:
            modules[name] = importlib.import_module(name)
        except (ImportError, AttributeError) as ex:
            problems[name] = type(ex).__name__
    facts = {}
    handles = {}
    for name, m in modules.items():
        declared, visible, defined = names(m)
        for key in sorted(declared | visible | defined):
            path = name + "." + key
            flags = sorted(
                label
                for label, bucket in (
                    ("export", declared),
                    ("dir", visible),
                    ("attribute", defined),
                )
                if key in bucket
            )
            try:
                obj = getattr(m, key)
            except (AttributeError, ImportError) as ex:
                problems[path] = type(ex).__name__
                continue
            handles[path] = obj
            facts["name", path] = type(obj).__name__ + " " + " ".join(flags)
            if isinstance(obj, numpy.ufunc):
                for loop in obj.types:
                    facts["loop", path + " " + loop] = obj.signature or ""
            if path in spec["members"]:
                for attr in members(obj):
                    facts["member", path + "." + attr] = ""
        for key in getattr(m, "__pyx_capi__", {}):
            facts["capsule", name + "." + key] = ""
    for name in spec["references"]:
        if name in handles or name in modules:
            continue
        parent, _, leaf = name.rpartition(".")
        if parent in modules:
            try:
                getattr(modules[parent], leaf)
            except (AttributeError, ImportError):
                problems[name] = "missing reference"
    descriptor = {
        "system": platform.system(),
        "machine": platform.machine(),
        "python": platform.python_version(),
        "abi": sysconfig.get_config_var("SOABI") or "",
        "free_threaded": bool(sysconfig.get_config_var("Py_GIL_DISABLED")),
        "scipy": scipy.__version__,
        "numpy": numpy.__version__,
    }
    return {
        "profile": descriptor,
        "problems": problems,
        "facts": sorted([k, n, v] for (k, n), v in facts.items()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    spec = json.loads(opts.spec.read_text(encoding="utf-8"))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        data = observe(spec)
    with opts.output.open("x", encoding="utf-8") as f:
        json.dump(data, f, sort_keys=True)


if __name__ == "__main__":
    main()
