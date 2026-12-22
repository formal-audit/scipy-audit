# Release evidence

[Topics](../README.md) · [Audit guide](../guide.md) · [Interfaces](../interfaces/README.md) · [Example environments](../examples/README.md) · [Manifest](index.csv)

## Scope

The Python baseline is [SciPy 1.18.1](https://pypi.org/project/scipy/1.18.1/) on CPython 3.14.10, NumPy 2.5.5, Linux x86_64 with glibc. Source links use [tag v1.18.1](https://github.com/scipy/scipy/tree/v1.18.1) at [`e4e854e`](https://github.com/scipy/scipy/commit/e4e854eaa8f18d807cd3496028e257e36caa93cc). The [documentation archive](https://docs.scipy.org/doc/) lists the [1.18.0 manual](https://docs.scipy.org/doc/scipy-1.18.0/reference/index.html) for the 1.18 series. Use it for chapter order, headings, signatures, examples and declared behavior. Check the patch release against its own source and wheel.

| Input | Where to check |
| --- | --- |
| Distribution archives | [PyPI artifact names, URLs, sizes and SHA-256 hashes](artifacts.csv), including `scipy-1.18.1.tar.gz` |
| Manual | [HTML archive](https://docs.scipy.org/doc/scipy-1.18.0/scipy-html-1.18.0.zip) with SHA-256 `104a6fb25067eb7c75f26ba931cb36b9bb9f05b3624b575e2d8496a0783c4400` |
| Sphinx inventory | [`objects.inv`](https://docs.scipy.org/doc/scipy-1.18.0/objects.inv), [Python records](../interfaces/inventory.csv), [HTML fragment resolution](../interfaces/inventory-links.csv) |
| Import and attribute policy | [API definition](https://docs.scipy.org/doc/scipy-1.18.0/reference/index.html#api-definition), [module list](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_public_api.py), [public API tests](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/tests/test_public_api.py) and [fresh imports](imports.csv) |
| Source references | [File hashes and line ranges](locations.csv), [source map](../implementation/README.md) and [installed Cython declarations](../native/bindings.csv) |

The [discrepancy register](../interfaces/unresolved.csv) holds declared members absent on both the inspected class and the sample instance. [`Delaunay.vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L96) comes from a shipped typing declaration. [`FastGeneratorInversion.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.FastGeneratorInversion.html) comes from the method table. A private helper cannot establish the public spelling. Review these as declaration issues before relying on either path.

## Conditional returns

| Manual text to inspect | Reproduction on the reference wheel |
| --- | --- |
| [`anderson` parameter description](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anderson.html) and [docstring](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L2390) | `method="interpolated"` raises `ValueError`. The [implementation](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L2609) accepts `method="interpolate"` and returns `pvalue`. |
| [`mannwhitneyu` return description](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mannwhitneyu.html) and [docstring](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_mannwhitneyu.py#L309) | `method="approx"` raises `ValueError`. The [method check](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_mannwhitneyu.py#L197) accepts `method="asymptotic"` and enables `zstatistic`. |

Run `python3 examples/conditions.py` to reproduce these cases. The [field table](../interfaces/return-fields.csv) relates each extracted nested return declaration to a producing example. [Object routes](../interfaces/result-objects.csv) associate returned objects with a public class or base class, including solver-dependent fields.

## Reproduce the map

Run from the repository root. The lookup, integrity checks and unit tests use the standard library.

```sh
python3 audit.py --check
python3 -m unittest discover
```

For regeneration, use a fresh environment with the reference Python on Linux. Keep `SCIPY_ARRAY_API` unset. The scripts place release downloads and source extraction under `~/.local/state/agent-scratch/scipy-audit/` by default.

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify_release.py --download
.venv/bin/python verify_profiles.py cp314
.venv/bin/python -m auditlib.imports
```

`verify_release.py` checks the pinned inputs before extraction. It reads the manual, expands release generators, imports SciPy and runs the construction, result and storage examples. It checks source line ranges and Sphinx fragments, then compares the generated data with the repository. Use `--emit` with an unused directory to inspect generated files separately. It leaves existing reviews in place. The [manifest](index.csv) identifies generated outputs, examples and captured observations. It normalizes the checkboxes for review progress.

For offline regeneration, put `scipy-1.18.1.tar.gz` and the HTML archive named `manual.zip` in the same directory. Pass `--artifacts` with that directory. To check the Python inventory separately, use the `objects.inv` member of the ZIP with `python3 audit.py --verify path/to/objects.inv`.

```sh
.venv/bin/python verify_release.py --artifacts path/to/archives
.venv/bin/python verify_release.py --download --wheels
```

The wheel option checks every [release archive](artifacts.csv) and compares the [package contents](wheel-files.csv). It inspects installed files under `scipy/` and checks for console entry points and packaged scripts. Native filenames are normalized across ABIs. A native entry records the presence of a library. Compare ABI metadata separately. Text hashes normalize line endings. The complete wheel download requires substantially more disk space than the source and manual alone.

## Runtime profiles

[Profile metadata](profiles.csv) records the interpreter, ABI, architecture and mode of execution. [Reference facts](baseline.csv) plus [per-profile differences](differences.csv) describe names, members, ufunc loops and native capsules. The [probe specification](../interfaces/probe.json) identifies the namespaces and objects inspected. The probe checks availability and descriptors without calling every method.

Linux x86_64 profiles include CPython 3.12 through 3.15 and free-threaded interpreters. The matching musl build runs through a musl loader. Linux AArch64 observations use QEMU with glibc and musl. Windows x86_64 observations use Wine. macOS and Windows ARM64 have package inspection only. Emulation and file inspection leave native platform behavior open. In particular, a Windows exception member or [platform loop](../kernels/platform-loops.csv) can differ from the Linux baseline.

Use the standalone [worker](../auditlib/profile.py) with the recorded SciPy and NumPy versions on the target platform. Choose a new output path. Bring the JSON file to the reference environment for comparison with its profile label.

```sh
python3 auditlib/profile.py interfaces/probe.json cp314.json
python3 verify_profiles.py cp314 --input cp314.json
SCIPY_ARRAY_API=1 python3 verify_profiles.py array-api
```

## Build profiles

The [configuration records](configurations.csv), [differences](configuration-differences.csv) and [import failures](import-failures.csv) compare Array API mode and source builds to the reference wheel. The [selector examples](../examples/linear_algebra.py) and [external client](../examples/native.py) exercise the [native interfaces](../native/README.md).

| Profile | Build or setting |
| --- | --- |
| `cp314` | PyPI wheel with LP64 BLAS and LAPACK |
| `array-api` | Reference wheel with `SCIPY_ARRAY_API=1` before import |
| `ilp64` | Source build with `-Duse-ilp64=true -D_without-fortran=true -Duse-pythran=false`. ODR is absent in this configuration. |
| `mixed` | Source build with Fortran and `-Duse-ilp64=true -Dcython-blas-abi=lp64 -Dblas-symbol-suffix=64_`. Both OpenBLAS libraries are on the link line. |

The source builds use Meson 1.13.0, Cython 3.2.9, pybind11 3.0.4 and SciPy OpenBLAS packages 0.3.34.481.7. The mixed build uses Pythran 0.19.0. Configure pkg-config to supply the corresponding libraries and suffixes before setup. Run `python3 verify_profiles.py ilp64` or `python3 verify_profiles.py mixed` using the selected installation. Use `python3 scan_compiled.py path/to/scipy-1.18.1 path/to/meson-build` with the compiler database, matching Clang and Python bindings to check [compiler-expanded definitions](../implementation/compiled.csv).

To compare a full set of captures, name the wheel JSON files by the profile labels and keep the configuration captures outside that directory.

```sh
python3 verify_profiles.py --wheels path/to/wheel-captures \
  --array-api path/to/array-api.json --ilp64 path/to/ilp64.json --mixed path/to/mixed.json
```

The [CPU](backends.csv) and [CUDA](gpu.csv) examples exercise selected dispatch routes. See [the example environments](../examples/README.md#array-api-examples) for versions and tolerances. These profiles and the [file format trials](../interfaces/formats.csv) are finite observations. Dynamic subclasses, user-defined protocols, optional dependencies, other build flags and input-dependent return paths can yield different behavior.
