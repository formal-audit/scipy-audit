# Build options

[All topics](../README.md) · [Audit guide](../guide.md)

<a id="section-build-options"></a>

## SciPy build options

- [ ] <a id="dblas"></a>[`-Dblas`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L1) · BLAS provider · string · default `'openblas'`
- [ ] <a id="dlapack"></a>[`-Dlapack`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L3) · LAPACK provider · string · default `'openblas'`
- [ ] <a id="duse-ilp64"></a>[`-Duse-ilp64`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L8) · BLAS and LAPACK integer width · boolean · default `false` · `true`, `false`
- [ ] <a id="dcython-blas-abi"></a>[`-Dcython-blas-abi`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L10) · Cython and low-level linear algebra ABI · combo · default `'auto'` · `auto`, `lp64`, `ilp64`
- [ ] <a id="dblas-symbol-suffix"></a>[`-Dblas-symbol-suffix`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L16) · BLAS and LAPACK symbol names · string · default `'auto'`
- [ ] <a id="dmkl-threading"></a>[`-Dmkl-threading`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L18) · MKL threading library · string · default `'auto'`
- [ ] <a id="duse-g77-abi"></a>[`-Duse-g77-abi`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L20) · Fortran compatibility wrappers · boolean · default `false` · `true`, `false`
- [ ] <a id="duse-pythran"></a>[`-Duse-pythran`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L24) · Pythran compilation or fallback · boolean · default `true` · `true`, `false`
- [ ] <a id="duse-system-libraries"></a>[`-Duse-system-libraries`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L28) · System dependencies for subprojects · array · default `['none']` · `none`, `all`, `auto`, `boost.math`, `qhull`
- [ ] <a id="d-without-fortran"></a>[`-D_without-fortran`](https://github.com/scipy/scipy/blob/v1.18.1/meson.options#L32) · Build without the Fortran compiler or ODR · boolean · default `false` · `true`, `false` · Implementation spelling
