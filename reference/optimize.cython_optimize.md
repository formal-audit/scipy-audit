# Cython optimize root finding API

[All topics](../README.md) · [`scipy.optimize`](optimize.md#optimize) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.cython_optimize.html) · [Audit guide](../guide.md)

[Cython declarations](../native/bindings.csv) · [Capsule signatures](../native/capsules.csv) · [Native index](../native/README.md)

Trace the callback, user data and result structure through the re-exported Cython entry point. Check iteration limits and error codes.

[Import paths](#section-import-paths) · [Types and callbacks](#section-types-and-callbacks) · [Root finders](#section-root-finders)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="optimize-cython-optimize"></a>[`scipy.optimize.cython_optimize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.cython_optimize.html#module-scipy.optimize.cython_optimize) [Command](../interfaces/commands.md#from-scipy-optimize-import-cython-optimize)

<a id="section-types-and-callbacks"></a>

## Types and callbacks

- [ ] <a id="optimize-cython-optimize-zeros-full-output"></a>[`scipy.optimize.cython_optimize.zeros_full_output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pxd#L13) `struct`
- [ ] <a id="optimize-cython-optimize-zeros-full-output-funcalls"></a>[`scipy.optimize.cython_optimize.zeros_full_output.funcalls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pxd#L14) `field`
- [ ] <a id="optimize-cython-optimize-zeros-full-output-iterations"></a>[`scipy.optimize.cython_optimize.zeros_full_output.iterations`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pxd#L15) `field`
- [ ] <a id="optimize-cython-optimize-zeros-full-output-error-num"></a>[`scipy.optimize.cython_optimize.zeros_full_output.error_num`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pxd#L16) `field`
- [ ] <a id="optimize-cython-optimize-zeros-full-output-root"></a>[`scipy.optimize.cython_optimize.zeros_full_output.root`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pxd#L17) `field`

<a id="section-root-finders"></a>

## Root finders

- [ ] <a id="optimize-cython-optimize-bisect"></a>[`scipy.optimize.cython_optimize.bisect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pyx.in#L20) `cdef`
- [ ] <a id="optimize-cython-optimize-ridder"></a>[`scipy.optimize.cython_optimize.ridder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pyx.in#L20) `cdef`
- [ ] <a id="optimize-cython-optimize-brenth"></a>[`scipy.optimize.cython_optimize.brenth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pyx.in#L20) `cdef`
- [ ] <a id="optimize-cython-optimize-brentq"></a>[`scipy.optimize.cython_optimize.brentq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/_zeros.pyx.in#L20) `cdef`
