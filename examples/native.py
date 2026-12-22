"""Compile a Cython client on Linux and check public imports and callbacks."""

from __future__ import annotations

import argparse
import csv
import ctypes
import importlib.util
import itertools
import math
import re
import shlex
import subprocess
import sys
import sysconfig
import tempfile
from pathlib import Path

import numpy as np
from scipy import LowLevelCallable, integrate, ndimage, special

ROOT = Path(__file__).resolve().parents[1]


def bindings():
    """Force Cython to import each public type and each callable specialization."""
    with (ROOT / "native/bindings.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    with (ROOT / "native/capsules.csv").open(encoding="utf-8", newline="") as f:
        expected = {row["capsule"] + "@" + row["module"] for row in csv.DictReader(f)}
    fused = {
        r["symbol"].split(".")[-1]: r["members"].split(" | ")
        for r in rows
        if r["kind"] == "fused"
    }
    names = {"double complex": "_complex128", "long double": "_extended"}
    lines = ["ctypedef double complex _complex128", "ctypedef long double _extended"]
    body = ["def verify_bindings():"]
    probes = []
    for idx, row in enumerate(rows):
        module, _, name = row["symbol"].rpartition(".")
        dest = f"binding_{idx}"
        lines.append(f"from {module} cimport {name} as {dest}")
        if row["kind"] not in ("cpdef", "cdef"):
            continue
        signature = row["declaration"].partition("(")[2]
        params = list(
            dict.fromkeys(s for s in re.findall(r"\b\w+\b", signature) if s in fused)
        )
        for variant in itertools.product(*(fused[k] for k in params)):
            types = ",".join(names.get(k, k) for k in variant)
            ref = dest + (f"[{types}]" if types else "")
            probes.append((row["symbol"], types))
            body.append(
                f"    if <void *>({ref}) == NULL: raise ValueError({row['symbol']!r})"
            )
    if len(probes) != len(expected) or len(set(probes)) != len(probes):
        raise ValueError("Specialization coverage differs from the capsule catalog")
    body.append("    return True")
    return "\n".join(lines + body) + "\n"


def compile_client(build):
    if not sys.platform.startswith("linux"):
        raise SystemExit("The sample compiler command targets Linux.")
    src = build / "native_client.pyx"
    example = ROOT / "examples/native_client.pyx"
    with src.open("x", encoding="utf-8") as f:
        f.write(example.read_text(encoding="utf-8") + "\n" + bindings())
    subprocess.run(
        [sys.executable, "-m", "cython", "-3", str(src)], cwd=build, check=True
    )
    so = src.with_suffix(sysconfig.get_config_var("EXT_SUFFIX"))
    compiler = shlex.split(sysconfig.get_config_var("CC"))
    subprocess.run(
        [
            *compiler,
            "-O0",
            "-fPIC",
            "-shared",
            "-I" + sysconfig.get_path("include"),
            str(src.with_suffix(".c")),
            "-o",
            str(so),
        ],
        cwd=build,
        check=True,
    )
    spec = importlib.util.spec_from_file_location("native_client", so)
    client = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(client)
    return client


def native(client):
    if not client.verify_bindings():
        raise ValueError("Cython import failed")
    result = client.evaluate()
    check = np.testing.assert_allclose
    check(result["dot"], 14.0)
    check(result["info"], 0)
    check(result["solve"], [1.0, 1.0])
    check(result["root"], math.sqrt(2.0), rtol=1e-11)
    check(result["code"], 0)
    check(result["reported"], result["root"])
    if result["calls"] < 1 or result["iterations"] < 1:
        raise ValueError(result)
    check(result["erf"], math.erf(1.0))
    check(result["airy"], special.airy(0.5))


def callbacks(client):
    scale = ctypes.c_double(4.0)
    ptr = ctypes.cast(ctypes.pointer(scale), ctypes.c_void_p)
    check = np.testing.assert_allclose

    def low(name, pointer=None):
        return LowLevelCallable.from_cython(client, name, user_data=pointer)

    for func, expected in [
        (low("square"), 1 / 3),
        (low("scaled", ptr), 2.0),
        (low("product"), 0.5),
        (low("scale_product", ptr), 2.0),
    ]:
        check(integrate.quad(func, 0.0, 1.0)[0], expected, rtol=1e-12)
    check(integrate.nquad(low("product"), [[0.0, 1.0], [0.0, 1.0]])[0], 0.25)
    check(integrate.nquad(low("scale_product", ptr), [[0.0, 1.0], [0.0, 1.0]])[0], 1.0)
    image = np.arange(12, dtype=float).reshape((3, 4))
    check(
        ndimage.generic_filter(image, low("total"), size=3),
        ndimage.generic_filter(image, np.sum, size=3),
    )
    check(ndimage.generic_filter1d(image, low("center"), 3), image)
    check(ndimage.geometric_transform(image, low("coordinates"), order=0), image)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--build-dir", type=Path, help="Fresh output directory outside the repository"
    )
    args = parser.parse_args()
    if args.build_dir:
        build = args.build_dir.resolve()
        build.mkdir(parents=True, exist_ok=False)
    else:
        parent = Path.home() / ".local/state/agent-scratch/scipy-audit"
        parent.mkdir(parents=True, exist_ok=True)
        build = Path(tempfile.mkdtemp(dir=parent, prefix="cython-"))
    client = compile_client(build)
    native(client)
    callbacks(client)
    print("Cython imports, native calls and callbacks passed.")
    print(build)


if __name__ == "__main__":
    main()
