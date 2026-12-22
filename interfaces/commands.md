# Installed package interfaces

[All topics](../README.md) · [Audit guide](../guide.md)

[Dataset downloads](#section-dataset-downloads) · [Package test runner](#section-package-test-runner) · [Explicit module imports](#section-explicit-module-imports)

<a id="section-dataset-downloads"></a>

## Dataset downloads

- [ ] <a id="python-m-scipy-datasets-download-all-path"></a>[`python -m scipy.datasets._download_all [path]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_download_all.py#L64) · Uses the dataset cache if the path is omitted · Implementation spelling

<a id="section-package-test-runner"></a>

## Package test runner

- [ ] <a id="test-label"></a>[`scipy.test(label=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `'fast'`
- [ ] <a id="test-verbose"></a>[`scipy.test(verbose=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `1`
- [ ] <a id="test-extra-argv"></a>[`scipy.test(extra_argv=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `None`
- [ ] <a id="test-doctests"></a>[`scipy.test(doctests=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `False`
- [ ] <a id="test-coverage"></a>[`scipy.test(coverage=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `False`
- [ ] <a id="test-tests"></a>[`scipy.test(tests=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `None`
- [ ] <a id="test-parallel"></a>[`scipy.test(parallel=...)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/__init__.py#L92) · default `None`

<a id="section-explicit-module-imports"></a>

## Explicit module imports

- [ ] <a id="from-scipy-linalg-import-interpolative"></a>[`from scipy.linalg import interpolative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L1) · Check explicit import before attribute access
- [ ] <a id="from-scipy-import-odr"></a>[`from scipy import odr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/odr/__init__.py#L1) · Check explicit import before attribute access
- [ ] <a id="from-scipy-optimize-import-cython-optimize"></a>[`from scipy.optimize import cython_optimize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize/__init__.py#L1) · Check explicit import before attribute access
- [ ] <a id="from-scipy-optimize-import-elementwise"></a>[`from scipy.optimize import elementwise`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/elementwise.py#L1) · Check explicit import before attribute access
- [ ] <a id="from-scipy-stats-import-sampling"></a>[`from scipy.stats import sampling`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/sampling.py#L1) · Check explicit import before attribute access
- [ ] <a id="from-scipy-special-import-cython-special"></a>[`from scipy.special import cython_special`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/cython_special.pyx#L1) · Check explicit import before attribute access
- [ ] <a id="from-scipy-stats-import-result-classes"></a>[`from scipy.stats import _result_classes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_result_classes.py#L1) · Check explicit import before attribute access
