# The main SciPy namespace

[All topics](../README.md) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/main_namespace.html) · [Audit guide](../guide.md)

[`scipy.cluster`](cluster.md) · [`scipy.constants`](constants.md) · [`scipy.datasets`](datasets.md) · [`scipy.differentiate`](differentiate.md) · [`scipy.fft`](fft.md) · [`scipy.fftpack`](fftpack.md) · [`scipy.integrate`](integrate.md) · [`scipy.interpolate`](interpolate.md) · [`scipy.io`](io.md) · [`scipy.linalg`](linalg.md) · [`scipy.ndimage`](ndimage.md) · [`scipy.odr`](odr.md) · [`scipy.optimize`](optimize.md) · [`scipy.signal`](signal.md) · [`scipy.sparse`](sparse.md) · [`scipy.spatial`](spatial.md) · [`scipy.special`](special.md) · [`scipy.stats`](stats.md)

Start with import behavior in a clean interpreter. Separate lazy submodules from objects supplied directly by the top-level package.

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="scipy"></a>[`scipy`](https://docs.scipy.org/doc/scipy-1.18.0/index.html#module-scipy) [Build](../interfaces/build.md#dblas) · [Environment](../interfaces/environment.md#scipy-array-api)

<a id="section-functions-and-objects"></a>

## Functions and objects

- [ ] <a id="lowlevelcallable"></a>[`scipy.LowLevelCallable`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.LowLevelCallable.html#scipy.LowLevelCallable) Match the callback signature and calling convention to the consumer. Check that user data survives for the full call. [Members](../objects/main/LowLevelCallable.md) · [Forms](../interfaces/variants.md#lowlevelcallable-function-callback)
- [ ] <a id="show-config"></a>[`scipy.show_config`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.show_config.html#scipy.show_config) Compare the display and dictionary forms against the linked BLAS, compiler and machine information. [Options](../interfaces/modes/show_config.md#show-config-mode-dicts) · [Results](../interfaces/results/show_config.md#show-config-result-build-dependencies)
- [ ] <a id="test"></a>[`scipy.test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.test.html#scipy.test) Check module selection, test labels, forwarded pytest arguments and the success flag. [Members](../objects/main/test.md) · [Command](../interfaces/commands.md#test-label) · [Environment](../interfaces/environment.md#omp-num-threads) · [Options](../interfaces/modes/test.md#test-label-fast)
- [ ] <a id="version"></a>[`scipy.__version__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/main_namespace.html#the-main-scipy-namespace) Compare the imported version with distribution metadata and the source tag.
