"""Examples of submodules, protocols and providers with distinct import paths."""

from __future__ import annotations

import numpy as np
from scipy import fft, stats
from scipy.fftpack import convolve
from scipy.sparse.linalg import LinearOperator, aslinearoperator
from scipy.stats import _result_classes as types


def packed():
    """Check identity frequency multipliers for even and odd real signals."""
    for length in (5, 6):
        x = np.arange(length, dtype=float)
        w = convolve.init_convolution_kernel(length, lambda k: 1.0)
        np.testing.assert_allclose(w, 1 / length)
        np.testing.assert_allclose(convolve.convolve(x, w), x, atol=1e-13)
        np.testing.assert_allclose(
            convolve.convolve_z(x, w, np.zeros_like(w)), x, atol=1e-13
        )
    np.testing.assert_equal(convolve.destroy_convolve_cache(), None)


def result_classes():
    x = np.array([1.0, 3.0, 2.0])
    y = np.array([2.0, 4.0, 5.0])
    dist = stats.ecdf(x)
    pairs = (
        (stats.pearsonr(x, y), types.PearsonRResult),
        (stats.contingency.odds_ratio([[1, 2], [3, 4]]), types.OddsRatioResult),
        (stats.contingency.relative_risk(1, 3, 2, 4), types.RelativeRiskResult),
        (stats.binomtest(2, 4), types.BinomTestResult),
        (stats.ttest_ind(x, y), types.TtestResult),
        (stats.tukey_hsd(x, y), types.TukeyHSDResult),
        (stats.dunnett(y, control=x, rng=42), types.DunnettResult),
        (
            stats.fit(stats.norm, x, bounds={"loc": (0.0, 0.0), "scale": (1.0, 1.0)}),
            types.FitResult,
        ),
        (dist, types.ECDFResult),
        (dist.cdf, types.EmpiricalDistributionFunction),
    )
    for value, expected in pairs:
        if not isinstance(value, expected):
            raise TypeError(type(value))


def dispatch():
    class Backend:
        __ua_domain__ = "numpy.scipy.fft"

        @staticmethod
        def __ua_function__(method, args, kwargs):
            if method is fft.fft:
                return np.fft.fft(*args, **kwargs)
            return NotImplemented

    x = np.array([1.0, 2.0, 0.0, -1.0])
    baseline = fft.fft(x)
    with fft.set_backend(Backend, only=True):
        np.testing.assert_allclose(fft.fft(x), baseline)
    np.testing.assert_allclose(fft.fft(x), baseline)

    class Scaling(LinearOperator):
        def __init__(self):
            super().__init__(dtype=np.dtype(float), shape=(4, 4))

        def _matvec(self, values):
            return values * 3

        def _rmatvec(self, values):
            return values * 3

    op = aslinearoperator(Scaling())
    np.testing.assert_allclose(op @ x, x * 3)
    np.testing.assert_allclose(op.H @ x, x * 3)


if __name__ == "__main__":
    packed()
    result_classes()
    dispatch()
    print("Explicit imports, results and dispatch passed.")
