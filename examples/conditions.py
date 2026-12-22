"""Probe method spellings that control the presence of statistical result fields."""

from __future__ import annotations

import math

from scipy import stats


def trials():
    x = [0.7, 3.0, 2.1, 4.3, 6.2, 7.1, 5.2, 3.8, 9.1, 2.8, 6.4, 5.9]
    y = [3.0, 5.3, 2.0, 7.2, 3.1, 5.1, 1.8, 4.7, 1.0, 8.0, 3.3, 6.1]
    for fn, args, mentioned, accepted, field in (
        (stats.anderson, (x,), "interpolated", "interpolate", "pvalue"),
        (stats.mannwhitneyu, (x, y), "approx", "asymptotic", "zstatistic"),
    ):
        name = "scipy.stats." + fn.__name__
        try:
            fn(*args, method=mentioned)
        except ValueError as exc:
            if "method" not in str(exc) or accepted not in str(exc):
                raise
        else:
            raise AssertionError((name, mentioned))
        yield name, mentioned, field, "ValueError"
        result = fn(*args, method=accepted)
        if not math.isfinite(getattr(result, field)):
            raise AssertionError((name, accepted, result))
        yield name, accepted, field, "present"


if __name__ == "__main__":
    for row in trials():
        print(*row)
