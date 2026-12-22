# cython: language_level=3
"""A client of the public SciPy Cython interfaces."""

from libc.stdint cimport intptr_t
from scipy.linalg.cython_blas cimport ddot, blas_int as b_int
from scipy.linalg.cython_lapack cimport dgesv, blas_int as l_int
from scipy.optimize.cython_optimize cimport brentq, zeros_full_output
from scipy.special.cython_special cimport airy, erf


cdef double objective(double x, void *params) noexcept nogil:
    return x * x - (<double *>params)[0]


def evaluate():
    cdef b_int n = 2
    cdef b_int stride = 1
    cdef l_int size = 2
    cdef l_int nrhs = 1
    cdef l_int info = 0
    cdef l_int piv[2]
    cdef double x[2]
    cdef double y[2]
    cdef double a[4]
    cdef double b[2]
    cdef double out[4]
    cdef double radicand = 2.0
    cdef double dot, root, e
    cdef zeros_full_output report

    x[:] = [1., 2.]
    y[:] = [4., 5.]
    a[:] = [3., 1., 1., 2.]
    b[:] = [4., 3.]
    with nogil:
        dot = ddot(&n, x, &stride, y, &stride)
        dgesv(&size, &nrhs, a, &size, piv, b, &size, &info)
        root = brentq(objective, 0., 2., &radicand, 1e-13, 1e-12, 100, &report)
        e = erf(1.0)
        airy(0.5, &out[0], &out[1], &out[2], &out[3])
    return {
        "dot": dot,
        "solve": list(b),
        "info": info,
        "root": root,
        "code": report.error_num,
        "iterations": report.iterations,
        "calls": report.funcalls,
        "reported": report.root,
        "erf": e,
        "airy": list(out),
    }


cdef api double square(double x) noexcept nogil:
    return x * x


cdef api double scaled(double x, void *scale) noexcept nogil:
    return (<double *>scale)[0] * x


cdef api double product(int n, double *x) noexcept nogil:
    cdef double p = 1.
    cdef int k
    for k in range(n):
        p *= x[k]
    return p


cdef api double scale_product(int n, double *x, void *scale) noexcept nogil:
    return product(n, x) * (<double *>scale)[0]


cdef api int total(double *values, intptr_t length, double *answer,
                   void *context) noexcept nogil:
    cdef intptr_t i
    answer[0] = 0.
    for i in range(length):
        answer[0] += values[i]
    return 1


cdef api int center(double *x, intptr_t n, double *out, intptr_t m,
                    void *context) noexcept nogil:
    cdef intptr_t i
    for i in range(m):
        out[i] = x[i + (n - m) // 2]
    return 1


cdef api int coordinates(intptr_t *point, double *mapped, int n, int m,
                         void *context) noexcept nogil:
    cdef int i
    if n != m:
        return 0
    for i in range(n):
        mapped[i] = point[i]
    return 1
