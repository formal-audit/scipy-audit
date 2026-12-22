# Source definitions

[Topics](../README.md) · [Audit guide](../guide.md) · [Definitions](definitions.csv) · [Files](files.csv) · [Public paths](public.csv) · [Compiler observations](compiled.csv)

Follow a name to its line in [SciPy 1.18.1](https://github.com/scipy/scipy/tree/v1.18.1). Each checkbox belongs to a source location. Public checkboxes cover observable behavior. A driver can use several implementations, and many interfaces can share a helper.

Use `python3 audit.py --definitions _quad` to search by name or path. The [public path table](public.csv) records exact line matches to the API index, including shared registrations and aliases. It does not infer a call graph.

## Directories

### `scipy/_build_utils`

- [`_build_utils`](_build_utils.md)
- [`_build_utils.src`](_build_utils.src.md)
- [`_build_utils.tempita`](_build_utils.tempita.md)

### `scipy/_external`

- [`_external`](_external.md)
- [`_external.packaging-version`](_external.packaging-version.md)

### `scipy/_lib`

- [`_lib`](_lib.md)
- [`_lib.src`](_lib.src.md)
- [`_lib.uarray`](_lib.uarray.md)

### `scipy/cluster`

- [`cluster`](cluster.md)
- [`cluster.hierarchy`](cluster.hierarchy.md)
- [`cluster.vq`](cluster.vq.md)

### `scipy/constants`

- [`constants`](constants.md)

### `scipy/datasets`

- [`datasets`](datasets.md)

### `scipy/differentiate`

- [`differentiate`](differentiate.md)

### `scipy/fft`

- [`fft`](fft.md)
- [`fft.duccfft`](fft.duccfft.md)

### `scipy/fftpack`

- [`fftpack`](fftpack.md)

### `scipy/integrate`

- [`integrate`](integrate.md)
- [`integrate.ivp`](integrate.ivp.md)
- [`integrate.rules`](integrate.rules.md)
- [`integrate.src`](integrate.src.md)

### `scipy/interpolate`

- [`interpolate`](interpolate.md)
- [`interpolate.src`](interpolate.src.md)

### `scipy/io`

- [`io`](io.md)
- [`io.arff`](io.arff.md)
- [`io.fast-matrix-market`](io.fast-matrix-market.md)
- [`io.harwell-boeing`](io.harwell-boeing.md)
- [`io.matlab`](io.matlab.md)

### `scipy/linalg`

- [`linalg`](linalg.md)
- [`linalg.cython-lapack-signatures-txt`](linalg.cython-lapack-signatures-txt.md)
- [`linalg.src`](linalg.src.md)

### `scipy/misc`

- [`misc`](misc.md)

### `scipy/ndimage`

- [`ndimage`](ndimage.md)
- [`ndimage.src`](ndimage.src.md)
- [`ndimage.utils`](ndimage.utils.md)

### `scipy/odr`

- [`odr`](odr.md)
- [`odr.odrpack`](odr.odrpack.md)

### `scipy/optimize`

- [`optimize`](optimize.md)
- [`optimize.cython-optimize`](optimize.cython-optimize.md)
- [`optimize.direct`](optimize.direct.md)
- [`optimize.highspy`](optimize.highspy.md)
- [`optimize.lsq`](optimize.lsq.md)
- [`optimize.pava`](optimize.pava.md)
- [`optimize.rectangular-lsap`](optimize.rectangular-lsap.md)
- [`optimize.shgo-lib`](optimize.shgo-lib.md)
- [`optimize.src`](optimize.src.md)
- [`optimize.tnc`](optimize.tnc.md)
- [`optimize.trlib`](optimize.trlib.md)
- [`optimize.trustregion-constr`](optimize.trustregion-constr.md)
- [`optimize.zeros`](optimize.zeros.md)

### `scipy`

- [`package`](package.md)

### `scipy/signal`

- [`signal`](signal.md)
- [`signal.windows`](signal.windows.md)

### `scipy/sparse`

- [`sparse`](sparse.md)
- [`sparse.csgraph`](sparse.csgraph.md)
- [`sparse.linalg`](sparse.linalg.md)
- [`sparse.sparsetools`](sparse.sparsetools.md)

### `scipy/spatial`

- [`spatial`](spatial.md)
- [`spatial.ckdtree`](spatial.ckdtree.md)
- [`spatial.src`](spatial.src.md)
- [`spatial.transform`](spatial.transform.md)

### `scipy/special`

- [`special`](special.md)
- [`special.ellint-carlson-cpp-lite`](special.ellint-carlson-cpp-lite.md)
- [`special.precompute`](special.precompute.md)
- [`special.utils`](special.utils.md)

### `scipy/stats`

- [`stats`](stats.md)
- [`stats.biasedurn`](stats.biasedurn.md)
- [`stats.continuous-distns-py`](stats.continuous-distns-py.md)
- [`stats.levy-stable`](stats.levy-stable.md)
- [`stats.libnpyrandom`](stats.libnpyrandom.md)
- [`stats.rcont`](stats.rcont.md)
- [`stats.unuran`](stats.unuran.md)

## Scope

The input is the release source distribution under `scipy/`. The file list includes Python, stubs, Cython, C and C++ sources and headers, fixed-form Fortran, interface templates, wrapper signatures and ufunc registrations. It excludes test directories, test harnesses, generated version metadata and external subprojects. Vendors inside the package tree are included.

Python syntax trees cover nested definitions and lambdas. Cython parsing includes expanded templates. C and C++ syntax trees cover definitions and function-like macros. [Compiler observations](compiled.csv) supplement macro expansions in the sampled builds. The Fortran index uses procedure headers. For generated interfaces a row identifies a declaration or registration site. The end line equals the first line when only the header is known.

Conditional compilation, generated sources, imported implementations and third-party libraries can introduce additional code at build time. To follow dispatch, combine this index with [native bindings](../native/README.md), [kernel loops](../kernels/README.md) and [source references](../interfaces/references.csv). The [release guide](../release/README.md) describes the inputs and validation.
