"""Check BLAS and LAPACK name selection and index types in the active build."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
import scipy as sp
from scipy.linalg import blas, lapack

ROOT = Path(__file__).resolve().parents[1]


def profile():
    if blas.HAS_ILP64 != lapack.HAS_ILP64 or blas.HAS_LP64 != lapack.HAS_LP64:
        raise ValueError("Mixed flags")
    return (
        "mixed"
        if blas.HAS_ILP64 and blas.HAS_LP64
        else "ilp64"
        if blas.HAS_ILP64
        else "lp64"
    )


def selectors(lib):
    key = lib.__name__.rpartition(".")[2]
    query = getattr(lib, "get_" + key + "_funcs")
    direct = {
        name
        for name in vars(lib)
        if type(getattr(lib, name)).__name__ == "fortran"
        and name != "routine"
        and not name.startswith("_")
    }
    aliases = getattr(lib, "_" + key + "_alias")
    rows = []
    for spelling in sorted(direct | aliases.keys()):
        if spelling[0] not in "sdcz":
            if spelling in direct:
                rows.append((lib.__name__ + "." + spelling, "", "", "", "direct"))
            continue
        ty = {"s": "float32", "d": "float64", "c": "complex64", "z": "complex128"}[
            spelling[0]
        ]
        actual = aliases.get(spelling, spelling)
        expected = getattr(lib, actual)
        for mode in ("preferred", True, False):
            try:
                func = query(spelling[1:], dtype=ty, ilp64=mode)
            except (RuntimeError, ValueError):
                if (
                    mode is False
                    and not lib.HAS_LP64
                    or mode is True
                    and not lib.HAS_ILP64
                ):
                    continue
                raise
            if not func.__name__.endswith(" " + actual):
                raise ValueError((spelling, func.__name__))
            if mode is False and func is not expected:
                raise ValueError((spelling, "LP64"))
            if func.typecode != spelling[0] or str(func.dtype) != ty:
                raise ValueError((spelling, ty))
            rows.append(
                (
                    lib.__name__ + "." + actual,
                    spelling[1:],
                    ty,
                    str(mode),
                    str(func.int_dtype),
                )
            )
    return rows


def smoke():
    for mode in ("preferred", True, False):
        if (mode is True and not lapack.HAS_ILP64) or (
            mode is False and not lapack.HAS_LP64
        ):
            continue
        for code in ("f", "d", "F", "D"):
            a = np.asarray([[3, 1], [1, 2]], dtype=code)
            b = np.asarray([[7], [4]], dtype=code)
            solve = lapack.get_lapack_funcs("gesv", (a, b), ilp64=mode)
            multiply = blas.get_blas_funcs("gemm", (a,), ilp64=mode)
            _lu, piv, x, info = solve(a, b)
            if (
                info != 0
                or piv.dtype != solve.int_dtype
                or solve.int_dtype != multiply.int_dtype
            ):
                raise ValueError(mode)
            np.testing.assert_allclose(multiply(1, a, x), b, rtol=2e-6)
            np.testing.assert_allclose(x, [[2], [1]], rtol=2e-6)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    key = profile()
    rows = sorted(selectors(blas) + selectors(lapack))
    smoke()
    file = ROOT / "native" / (key + ".csv")
    if args.write:
        with args.write.open("x", encoding="utf-8", newline="") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(("symbol", "request", "dtype", "ilp64", "index_dtype"))
            writer.writerows(rows)
    else:
        with file.open(encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            if rows != [tuple(x) for x in reader]:
                raise ValueError("Selector drift")
    print(f"SciPy {sp.__version__} {key} routing and solve checks passed.")


if __name__ == "__main__":
    main()
