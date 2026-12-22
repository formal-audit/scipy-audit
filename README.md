# SciPy 1.18.1 audit

[Audit guide](guide.md) · [Interface index](interfaces/README.md) · [Objects](objects/README.md) · [Distributions](distributions/README.md) · [Native APIs](native/README.md) · [Release evidence](release/README.md)

Choose a topic below, then work through its checkboxes in order. Each name links to the reference or source. Follow the links on the same line to inspect methods, parameter choices, return fields or numerical loops. Use [`scipy.integrate.quad`](reference/integrate.md#integrate-quad) for a [worked example](guide.md#example-record).

The baseline is [SciPy 1.18.1](https://pypi.org/project/scipy/1.18.1/). The chapters follow the [SciPy 1.18 reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/index.html). The [release guide](release/README.md) explains how the manual, installed package and release source fit together. A checkbox records a review decision. Presence in this index says nothing about numerical correctness.

## Topics in reference order

| Topic | Sections and related checklists |
| --- | --- |
| [Main namespace](reference/main_namespace.md) | Imports, configuration, testing and [low-level callbacks](interfaces/native-calls.md) |
| [Clustering](reference/cluster.md) | [Vector quantization](reference/cluster.vq.md), [hierarchical clustering](reference/cluster.hierarchy.md) |
| [Constants](reference/constants.md) | Units, conversion and [physical constants by database key](interfaces/constants.md) |
| [Datasets](reference/datasets.md) | Example data, cache management and [dataset registry](interfaces/datasets.csv) |
| [Numerical differentiation](reference/differentiate.md) | Derivatives, Jacobians, Hessians and [result fields](interfaces/results/differentiate.md) |
| [Discrete Fourier transforms](reference/fft.md) | Real, complex and Hermitian transforms, frequency grids, workers and [backend protocols](interfaces/protocols.md) |
| [FFTpack](reference/fftpack.md) | FFTPACK transforms, pseudo-differential operators and [convolution](reference/fftpack.md#fftpack-convolve) |
| [Integration and ODEs](reference/integrate.md) | Quadrature, initial and boundary value problems, [integrators and weights](interfaces/integrators.md) |
| [Interpolation](reference/interpolate.md) | Splines, scattered data, grids, polynomials and [parameter choices](interfaces/modes/interpolate.md) |
| [Input and output](reference/io.md) | [MATLAB](reference/io.matlab.md), WAV, ARFF, IDL, NetCDF, Fortran records and [file formats](interfaces/files.md) |
| [Linear algebra](reference/linalg.md) | [BLAS](reference/linalg.blas.md), [LAPACK](reference/linalg.lapack.md), [Cython BLAS](reference/linalg.cython_blas.md), [Cython LAPACK](reference/linalg.cython_lapack.md), [interpolative decomposition](reference/linalg.interpolative.md) |
| [Multidimensional image processing](reference/ndimage.md) | Filtering, interpolation, morphology, measurements and [boundary choices](interfaces/modes/ndimage.md) |
| [Orthogonal distance regression](reference/odr.md) | Data, models and [fit results](interfaces/results/odr.md) on builds with Fortran |
| [Optimization and root finding](reference/optimize.md) | [Elementwise routines](reference/optimize.elementwise.md), [Cython solvers](reference/optimize.cython_optimize.md), [methods](interfaces/solvers.md) and [method options](interfaces/solver-options.md) |
| [Signal processing](reference/signal.md) | Systems, transforms, spectra, [windows](reference/signal.windows.md) and [filter selectors](interfaces/filters.md) |
| [Sparse arrays](reference/sparse.md) | [Matrix interface](reference/sparse.spmatrix_api.md), [linear algebra](reference/sparse.linalg.md), [graph algorithms](reference/sparse.csgraph.md) and [format conversions](interfaces/sparse-formats.md) |
| [Spatial algorithms](reference/spatial.md) | Trees, geometry, [distances](reference/spatial.distance.md), [metric names](interfaces/distance.md) and [transformations](reference/spatial.transform.md) |
| [Special functions](reference/special.md) | [Cython functions](reference/special.cython_special.md), [error modes](interfaces/errors.md) and [ufunc loops](kernels/loops.md) |
| [Statistics](reference/stats.md) | [Distribution families](distributions/README.md), [re-exports](reference/stats.distributions.md), [contingency tables](reference/stats.contingency.md), [masked statistics](reference/stats.mstats.md), [quasi-Monte Carlo](reference/stats.qmc.md), [sampling](reference/stats.sampling.md), [result classes](reference/stats.result_classes.md) and [return fields](interfaces/results/stats.md) |

## Find the next item

The lookup reads the repository with Python’s standard library. Run `python3 audit.py` to open the next callable or `python3 audit.py --public` to include modules, data and related contracts. Use `--names` to list matching items and `--next` to continue after a name.

```sh
python3 audit.py --topic scipy.optimize --kind function
python3 audit.py --next scipy.integrate.quad
python3 audit.py --public --parameter nan_policy --names --limit 12
python3 audit.py --signature 'stats.gamma(a=2).pdf(x)'
python3 audit.py --choices 'optimize.minimize(method="BFGS")'
python3 audit.py 'stats.ttest_ind(x, y).confidence_interval().low'
python3 audit.py --members sparse.csr_array
python3 audit.py --tests spatial.Delaunay
python3 audit.py --loops special.gamma
python3 audit.py --abi linalg.cython_blas.dgemm
python3 audit.py --check
```

Use [`api.csv`](api.csv) for qualified names and [`interfaces/targets.csv`](interfaces/targets.csv) for individual behaviors and call forms. Both point to the Markdown task through `page` and `anchor`. For code review, see the [module map](modules/README.md), [kernel index](kernels/README.md) and [source definitions](implementation/README.md).

## Evidence to check first

The [method trials](interfaces/method-trials.csv) test spellings that affect result fields. On the reference build, [`anderson`](interfaces/modes/stats.md#stats-anderson-method-interpolated) accepts `"interpolate"` and rejects `"interpolated"`. [`mannwhitneyu`](interfaces/modes/stats.md#stats-mannwhitneyu-method-approx) exposes `zstatistic` with `"asymptotic"` and rejects `"approx"`. See the [reproducer](examples/conditions.py) and [source evidence](release/README.md#conditional-returns).

The [discrepancy register](interfaces/unresolved.csv) distinguishes a declaration from an accessible member. See [`Delaunay.vertices`](objects/spatial/Delaunay.md#spatial-delaunay-vertices) and [`FastGeneratorInversion.cdf`](objects/stats.sampling/FastGeneratorInversion.md#stats-sampling-fastgeneratorinversion-cdf). The [examples](examples/README.md) cover runtime paths, result shapes, storage formats and dispatch. Mark `[x]` only when the [audit record](guide.md#audit-record) supports a conclusion for the selected scope.
