"""Resolve module access from a clean process for each parent and direct import."""

from __future__ import annotations

import argparse
import importlib
import json
import os
import subprocess
import sys
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .model import NUMPY, ROOT, VERSION, read, table

FIELDS = "module parent preloaded listed exported attribute from_import direct identical warnings"


def probe(name):
    with warnings.catch_warnings(record=True) as log:
        warnings.simplefilter("always")
        parent, _, child = name.rpartition(".")
        module = importlib.import_module(parent) if parent else None
        initial = name in sys.modules
        listed = child in dir(module) if parent else False
        exported = child in getattr(module, "__all__", ())
        if parent:
            try:
                attr = getattr(module, child)
            except AttributeError:
                attr = None
            found = (
                "eager"
                if initial and attr is not None
                else "lazy"
                if attr is not None
                else "absent"
            )
            pkg = __import__(parent, fromlist=(child,))
            bound = getattr(pkg, child)
        else:
            found = "root"
        direct = importlib.import_module(name)
        match = not parent or (bound is direct and (attr is None or attr is direct))

        def yes(flag):
            return "yes" if flag else "no"

        return (
            name,
            parent,
            yes(initial),
            yes(listed),
            yes(exported),
            found,
            yes(bool(parent) and bound is direct),
            direct.__name__,
            yes(match),
            " ".join(sorted({w.category.__name__ for w in log})),
        )


def collect(modules, workers=4):
    def child(name):
        code = (
            "from auditlib.imports import probe; import json; print(json.dumps(probe("
            + repr(name)
            + ")))"
        )
        out = subprocess.check_output(
            [sys.executable, "-B", "-c", code],
            encoding="utf-8",
            cwd=ROOT,
            env={**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"},
        )
        result = json.loads(out)
        if result[-2] != "yes" or result[-3] != name:
            raise ValueError(result)
        return result

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return table(FIELDS, pool.map(child, modules))


def main():
    import numpy
    import scipy

    if (scipy.__version__, numpy.__version__) != (VERSION, NUMPY):
        raise SystemExit("Use the pinned SciPy and NumPy releases.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--index", type=Path, default=ROOT / "interfaces/modules.csv")
    args = parser.parse_args()
    names = [
        r["module"] for r in read(args.index) if r["scope"] in {"public", "documented"}
    ]
    result = collect(names, args.workers)
    if args.output:
        with args.output.open("x", encoding="utf-8", newline="") as f:
            f.write(result)
    elif result != (ROOT / "release/imports.csv").read_text(encoding="utf-8"):
        raise SystemExit("Fresh imports differ.")
    else:
        print("Fresh imports agree with the release records.")


if __name__ == "__main__":
    main()
