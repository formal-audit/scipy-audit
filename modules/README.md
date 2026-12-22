# Modules and import paths

[Topics](../README.md) · [Interface index](../interfaces/README.md) · [Modules](../interfaces/modules.csv) · [Namespace evidence](../interfaces/namespaces.csv) · [Fresh imports](../release/imports.csv)

Follow a module to its import checkbox. Compare the [reference policy](https://docs.scipy.org/doc/scipy-1.18.0/reference/index.html#api-definition) with [SciPy’s module list](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_public_api.py) and its [public API tests](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/tests/test_public_api.py). The `api` and `module-list` tags distinguish these sources. A `reference` tag identifies an entry in the Sphinx inventory.

| Import | Scope | Evidence |
| --- | --- | --- |
| [`scipy`](../reference/main_namespace.md#scipy) | public | `api module reference` |
| [`scipy.cluster`](../reference/cluster.md#cluster) | public | `api dir export module module-list reference` |
| [`scipy.cluster.vq`](../reference/cluster.vq.md#cluster-vq) | public | `api dir export module module-list reference` |
| [`scipy.cluster.hierarchy`](../reference/cluster.hierarchy.md#cluster-hierarchy) | public | `api dir export module module-list reference` |
| [`scipy.constants`](../reference/constants.md#constants) | public | `api dir export module module-list reference` |
| [`scipy.datasets`](../reference/datasets.md#datasets) | public | `api dir export module module-list reference` |
| [`scipy.differentiate`](../reference/differentiate.md#differentiate) | public | `api dir export module module-list reference` |
| [`scipy.fft`](../reference/fft.md#fft) | public | `api dir export module module-list reference` |
| [`scipy.fftpack`](../reference/fftpack.md#fftpack) | public | `api dir export module module-list reference` |
| [`scipy.integrate`](../reference/integrate.md#integrate) | public | `api dir export module module-list reference` |
| [`scipy.interpolate`](../reference/interpolate.md#interpolate) | public | `api dir export module module-list reference` |
| [`scipy.io`](../reference/io.md#io) | public | `api dir export module module-list reference` |
| [`scipy.io.arff`](../reference/io.md#io-arff) | public | `api dir export module module-list reference` |
| [`scipy.io.matlab`](../reference/io.matlab.md#io-matlab) | public | `api dir export module module-list reference` |
| [`scipy.io.wavfile`](../reference/io.md#io-wavfile) | public | `api dir export module module-list reference` |
| [`scipy.linalg`](../reference/linalg.md#linalg) | public | `api dir export module module-list reference` |
| [`scipy.linalg.blas`](../reference/linalg.blas.md#linalg-blas) | public | `api dir export module module-list reference` |
| [`scipy.linalg.cython_blas`](../reference/linalg.cython_blas.md#linalg-cython-blas) | public | `api dir export module module-list reference` |
| [`scipy.linalg.lapack`](../reference/linalg.lapack.md#linalg-lapack) | public | `api dir export module module-list reference` |
| [`scipy.linalg.cython_lapack`](../reference/linalg.cython_lapack.md#linalg-cython-lapack) | public | `api dir export module module-list reference` |
| [`scipy.linalg.interpolative`](../reference/linalg.interpolative.md#linalg-interpolative) | public | `api dir module module-list reference` |
| [`scipy.ndimage`](../reference/ndimage.md#ndimage) | public | `api dir export module module-list reference` |
| [`scipy.odr`](../reference/odr.md#odr) | public | `api module module-list reference` |
| [`scipy.optimize`](../reference/optimize.md#optimize) | public | `api dir export module module-list reference` |
| [`scipy.optimize.cython_optimize`](../reference/optimize.cython_optimize.md#optimize-cython-optimize) | public | `api dir module reference` |
| [`scipy.optimize.elementwise`](../reference/optimize.elementwise.md#optimize-elementwise) | public | `api dir module module-list reference` |
| [`scipy.signal`](../reference/signal.md#signal) | public | `api dir export module module-list reference` |
| [`scipy.signal.windows`](../reference/signal.windows.md#signal-windows) | public | `api dir export module module-list reference` |
| [`scipy.sparse`](../reference/sparse.md#sparse) | public | `api dir export module module-list reference` |
| [`scipy.sparse.linalg`](../reference/sparse.linalg.md#sparse-linalg) | public | `api dir export module module-list reference` |
| [`scipy.sparse.csgraph`](../reference/sparse.csgraph.md#sparse-csgraph) | public | `api dir export module module-list reference` |
| [`scipy.spatial`](../reference/spatial.md#spatial) | public | `api dir export module module-list reference` |
| [`scipy.spatial.distance`](../reference/spatial.distance.md#spatial-distance) | public | `api dir export module module-list reference` |
| [`scipy.spatial.transform`](../reference/spatial.transform.md#spatial-transform) | public | `api dir export module module-list reference` |
| [`scipy.special`](../reference/special.md#special) | public | `api dir export module module-list reference` |
| [`scipy.stats`](../reference/stats.md#stats) | public | `api dir export module module-list reference` |
| [`scipy.stats.contingency`](../reference/stats.contingency.md#stats-contingency) | public | `api dir export module module-list reference` |
| [`scipy.stats.mstats`](../reference/stats.mstats.md#stats-mstats) | public | `api dir export module module-list reference` |
| [`scipy.stats.qmc`](../reference/stats.qmc.md#stats-qmc) | public | `api dir export module module-list reference` |
| [`scipy.stats.sampling`](../reference/stats.sampling.md#stats-sampling) | public | `api dir module module-list reference` |
| [`scipy.stats.distributions`](../reference/stats.distributions.md#stats-distributions) | public | `dir export module module-list` |
| [`scipy.fftpack.convolve`](../reference/fftpack.md#fftpack-convolve) | documented | `dir module reference` |
| [`scipy.special.cython_special`](../reference/special.cython_special.md#special-cython-special) | documented | `dir module reference` |
| [`scipy.stats._result_classes`](../reference/stats.result_classes.md#stats-result-classes) | documented | `module reference` |

## Interpreting scope

The primary queue covers `public` names under the release policy and export rules, `documented` interfaces supported by the manual or declarations, and `protocol` operations reached through Python syntax or extension hooks. An unresolved declaration stays in the [discrepancy register](../interfaces/unresolved.csv).

[Compatibility imports](compatibility.md) track forwarding and deprecated namespaces. [Other visible names](exposed.md) include incidental bindings, helpers and names outside the public export lists. See [upstream exclusions](../interfaces/exclusions.csv), [warnings](../interfaces/warnings.csv) and [alias targets](../interfaces/aliases.csv). A name visible through `dir` or the module dictionary alone can have narrower support than an explicit export.

## Import behavior

The [import observations](../release/imports.csv) distinguish eager imports, lazy attribute lookup, `from` imports and direct module imports. Compare the object identity and warning columns. The main namespace and each public or documented module are probed in fresh interpreters. Run `python3 -m auditlib.imports` in the [reference environment](../release/README.md#reproduce-the-map) to repeat the comparison.

Use `python3 audit.py --kind module --names` for the primary queue and `python3 audit.py --scope compatibility --kind module --names` for compatibility imports.
