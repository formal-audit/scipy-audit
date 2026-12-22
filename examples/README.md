# Runnable examples

[Audit guide](../guide.md) · [Reference environment](../release/README.md#reproduce-the-map) · [Example references](../interfaces/local.csv) · [Result checklists](../interfaces/results/README.md)

Run these commands from the repository root with assertions enabled. Use the [pinned packages](../requirements.txt) for the reference build. The programs use small local inputs. A class construction or returned field demonstrates reachability under the given inputs. Inspect the assertions to see which numerical or structural properties the example tests.

| Program | What to inspect |
| --- | --- |
| [`python3 examples/instances.py`](instances.py) | Construction, factories, concrete subclasses and unavailable constructors in the [class records](../interfaces/instances.csv) |
| [`python3 examples/results.py`](results.py) | Return shapes, named fields, optional diagnostics, method-specific results and nested objects in the [example table](../interfaces/trials.csv) |
| [`python3 examples/conditions.py`](conditions.py) | Accepted and rejected spellings in the [method trials](../interfaces/method-trials.csv) and conditional return fields |
| [`python3 examples/quadrature.py`](quadrature.py) | Finite integrals, orientation and callback diagnostics in the [worked example](../guide.md#example-record) |
| [`python3 examples/protocols.py`](protocols.py) | Import paths, frequency multipliers, operator action, FFT backend hooks and result types |
| [`python3 examples/file_formats.py`](file_formats.py) | Streams, shapes, record markers, matrix storage and sparse array round trips in the [format records](../interfaces/formats.csv) |
| [`python3 examples/linear_algebra.py`](linear_algebra.py) | BLAS and LAPACK selector aliases, integer widths, pivot dtype and solve residuals |

## Compiled client

On Linux, install a C compiler, the Python development headers matching the interpreter and the Cython version in [requirements.txt](../requirements.txt). Run `python3 examples/native.py`. The [builder](native.py) combines the [client](native_client.pyx) and imports derived from [the installed declarations](../native/bindings.csv). It uses a fresh directory under `~/.local/state/agent-scratch/scipy-audit/`. To specify an unused location, pass `--build-dir` followed by a new directory name.

## Array API examples

Use a separate environment for each device family. The [probe](backends.py) enables `SCIPY_ARRAY_API` before importing SciPy and enables JAX 64-bit values. It compares example values against the NumPy path at `rtol=1e-7` and `atol=1e-12`. This comparison checks agreement on shared inputs. Use an independent numerical reference for an accuracy claim.

| Profile | Packages in addition to the pinned SciPy and NumPy | Evidence |
| --- | --- | --- |
| CPU | Array API Strict 2.6.1, Dask 2026.11.0 with array support, JAX 0.12.2, PyTorch 2.16.0+cpu | [CPU observations](../release/backends.csv) |
| CUDA | CuPy 14.3.0 for CUDA 13, JAX 0.12.2 with CUDA 13 support and PyTorch 2.16.0 | [GPU observations](../release/gpu.csv) |

```sh
JAX_PLATFORMS=cpu python3 examples/backends.py
CUPY_ACCELERATORS='' JAX_PLATFORMS=cuda,cpu python3 examples/backends.py --gpu
```

Use `--output` with a new file path to capture an observation on a different system. The default comparison checks the recorded outcomes, including raised exceptions. An exception can be the expected outcome for an unsupported case. Read the [manual support table](../interfaces/backends.csv), [backend checklist](../interfaces/backend-cases.md) and [registry flags](../interfaces/array-api.csv) together. A value returned to the CPU can agree numerically while differing in device placement.
