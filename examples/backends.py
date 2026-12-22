"""Compare deterministic CPU or GPU examples under SciPy Array API dispatch."""

from __future__ import annotations

import argparse
import csv
import io
import os
import warnings
from importlib import import_module, metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARIES = {
    "numpy": "numpy",
    "array_api_strict": "array-api-strict",
    "torch": "torch",
    "jax.numpy": "jax",
    "dask.array": "dask",
}
GPU = {"numpy": "numpy", "cupy": "cupy-cuda13x", "torch": "torch", "jax.numpy": "jax"}
HEADER = "symbol example library version input_device output_device output dtype comparison warnings"


def arguments(name, n, xp, np):
    x = [0.2, 0.65]
    a = [1.25, 1.75]
    k = [1, 2]
    ntrials = [5, 6]
    values = [x] * n
    integers = set()
    scalar = set()
    if name.startswith(("bdtr", "nbdtr")):
        values = [k, ntrials, x]
        integers = {1} if name.startswith("bdtr") else {0, 1}
    if name in ("pdtr", "pdtrc", "pdtri", "expn", "yn", "polygamma", "binom"):
        values = [k, x]
        if name == "binom":
            values = [ntrials, k]
        if name in ("pdtri", "expn", "yn", "polygamma"):
            integers = {0}
        if name == "polygamma":
            scalar = {0}
    if name in (
        "zeta",
        "gammaincc",
        "gammainc",
        "gammaincinv",
        "gammainccinv",
        "stdtr",
        "stdtrit",
        "chdtr",
        "chdtrc",
        "chdtri",
    ):
        values = [a, x]
    if name == "lpmv":
        values = [[0.0, 1.0], [2.0, 3.0], x]
    if name == "multigammaln":
        values = [a, [2]]
        scalar = {1}
    if name == "radian":
        values = [[30.0, 45.0], [15.0, 30.0], x]
    if name == "hyp1f1":
        values = [a, [2.5, 3.5], x]
    if name in (
        "rel_entr",
        "xlogy",
        "kl_div",
        "xlog1py",
        "huber",
        "pseudo_huber",
        "poch",
        "betaln",
    ):
        values = [a, x]
    if name in (
        "betainc",
        "betaincc",
        "betaincinv",
        "gdtr",
        "gdtrc",
        "fdtr",
        "fdtrc",
        "fdtri",
    ):
        values = [a, [2.0, 3.0], x]
    if len(values) != n:
        raise ValueError(name)
    return [
        v[0]
        if idx in scalar
        else xp.asarray(
            np.asarray(v, dtype=np.int64 if idx in integers else np.float64)
        )
        for idx, v in enumerate(values)
    ]


def cases(xp, np):
    from scipy import cluster, fft, ndimage, signal, special, stats
    from scipy.special._support_alternative_backends import _special_funcs

    for record in sorted(_special_funcs, key=lambda r: r.func.__name__):
        name = record.func.__name__
        args = arguments(name, record.n_args, xp, np)
        yield (
            "scipy.special." + name,
            lambda name=name, args=args: getattr(special, name)(*args),
        )
    x = xp.asarray(np.array([0.2, 0.65]))
    values = xp.asarray(np.array([1.25, 1.75]))
    yield (
        "scipy.special.polygamma|array order",
        lambda: special.polygamma(xp.asarray(np.array([1, 2], dtype=np.int64)), x),
    )
    yield "scipy.special.yn|scalar order", lambda: special.yn(1, x)
    yield (
        "scipy.special.multigammaln|array dimension",
        lambda: special.multigammaln(values, xp.asarray(2)),
    )
    a = xp.asarray(np.array([1.0, 2.0, 4.0, 3.0, 5.0]))
    b = xp.asarray(np.array([1.0, -2.0]))
    yield "scipy.fft.fft", lambda: fft.fft(a)
    yield (
        "scipy.cluster.hierarchy.linkage",
        lambda: cluster.hierarchy.linkage(xp.asarray(np.array([1.0, 2.0, 3.0]))),
    )
    yield "scipy.signal.convolve", lambda: signal.convolve(a, b)
    yield "scipy.signal.windows.hann", lambda: signal.windows.hann(8, xp=xp)
    yield "scipy.ndimage.gaussian_filter", lambda: ndimage.gaussian_filter(a, 1.0)
    yield "scipy.stats.zscore", lambda: stats.zscore(a)
    yield "scipy.stats.ttest_1samp", lambda: stats.ttest_1samp(a, 2.0).statistic


def device(arr):
    if type(arr).__module__.startswith("cupy"):
        return "GPU"
    ident = str(getattr(arr, "device", "")).lower()
    return "GPU" if "gpu" in ident or "cuda" in ident else "CPU"


def run(gpu):
    import numpy as np
    from scipy._lib._array_api import SCIPY_ARRAY_API

    if not SCIPY_ARRAY_API:
        raise ValueError("Enable SCIPY_ARRAY_API before importing SciPy.")
    baseline = {}
    rows = []
    for key, dist in (GPU if gpu else LIBRARIES).items():
        lib = import_module(key)
        if key == "torch":
            lib.set_default_dtype(lib.float64)
            if gpu:
                if not lib.cuda.is_available():
                    raise RuntimeError("CUDA required for PyTorch")
                lib.set_default_device("cuda")
        input_device = device(lib.asarray(np.array([0.25])))
        if (input_device == "GPU") != (gpu and key != "numpy"):
            raise RuntimeError((key, input_device))
        version = metadata.version(dist)
        for case, function in cases(lib, np):
            symbol, _, variant = case.partition("|")
            with warnings.catch_warnings(record=True) as reported:
                warnings.simplefilter("always")
                try:
                    output = function()
                    name = (
                        type(output).__module__.split(".")[0]
                        + "."
                        + type(output).__name__
                    )
                    output_device = device(output)
                    if key == "cupy":
                        output = lib.asnumpy(output)
                    if key == "torch" and hasattr(output, "cpu"):
                        output = output.cpu()
                    if hasattr(output, "compute"):
                        output = output.compute()
                    arr = np.asarray(output)
                except (
                    AttributeError,
                    ValueError,
                    TypeError,
                    NotImplementedError,
                    RuntimeError,
                ) as issue:
                    if key == "numpy":
                        raise
                    result = "raised " + type(issue).__name__
                    name = dtype = output_device = ""
                else:
                    dtype = str(arr.dtype)
                    if key == "numpy":
                        if not np.all(np.isfinite(arr)):
                            raise ValueError((symbol, arr))
                        baseline[case] = arr
                        result = "reference"
                    elif arr.shape != baseline[case].shape:
                        result = "shape differs"
                    elif np.allclose(arr, baseline[case], rtol=1e-7, atol=1e-12):
                        result = "agrees"
                    else:
                        result = "outside tolerance"
            alerts = " ".join(sorted({w.category.__name__ for w in reported}))
            if not gpu or key != "numpy":
                rows.append(
                    (
                        symbol,
                        variant or "standard",
                        key,
                        version,
                        input_device,
                        output_device,
                        name,
                        dtype,
                        result,
                        alerts,
                    )
                )
    return sorted(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--gpu", action="store_true")
    args = parser.parse_args()
    if not args.gpu:
        os.environ.setdefault("JAX_PLATFORMS", "cpu")
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(HEADER.split())
    writer.writerows(run(args.gpu))
    path = ROOT / "release" / ("gpu.csv" if args.gpu else "backends.csv")
    if args.output:
        with args.output.open("x", encoding="utf-8", newline="") as handle:
            handle.write(stream.getvalue())
    elif path.read_text(encoding="utf-8") != stream.getvalue():
        raise ValueError("Backend observations differ from the recorded examples.")
    else:
        print("Backend examples agree with the release records.")


if __name__ == "__main__":
    os.environ.setdefault("SCIPY_ARRAY_API", "1")
    os.environ.setdefault("JAX_ENABLE_X64", "True")
    os.environ.setdefault("XLA_PYTHON_CLIENT_PREALLOCATE", "false")
    main()
