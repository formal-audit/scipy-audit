"""A small analytic check of the finite, real, unweighted quad interface."""

import math

from scipy.integrate import quad


def integrate(a, b):
    points = []

    def square(x):
        points.append(x)
        return x * x

    result, error, info = quad(square, a, b, full_output=1, epsabs=1e-12, epsrel=1e-12)
    exact = (b**3 - a**3) / 3
    assert math.isclose(result, exact, rel_tol=0, abs_tol=1e-12)
    assert math.isfinite(error) and error >= 0
    assert info["neval"] == len(points) > 0
    assert all(min(a, b) <= x <= max(a, b) for x in points)
    active = info["last"]
    estimates = info["rlist"][:active]
    assert 0 < active <= len(info["rlist"])
    sign = 1 if b >= a else -1
    assert math.isclose(sign * sum(estimates), result, rel_tol=0, abs_tol=1e-12)
    return result


if __name__ == "__main__":
    forward = integrate(0.0, 1.0)
    backward = integrate(1.0, 0.0)
    assert math.isclose(forward, -backward, rel_tol=0, abs_tol=1e-12)
    print("Finite quadrature and evaluation diagnostics agree for x squared.")
