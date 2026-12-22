# Native interfaces

[Topics](../README.md) · [Low-level callbacks](../interfaces/native-calls.md) · [Kernel index](../kernels/README.md) · [Build profiles](../release/README.md#build-profiles)

| Caller | Checklists | Evidence |
| --- | --- | --- |
| Python | [BLAS](../reference/linalg.blas.md), [LAPACK](../reference/linalg.lapack.md), [interpolative routines](../reference/linalg.interpolative.md) | [F2PY templates by integer ABI](f2py.csv), [call signatures](../interfaces/calls.csv) |
| Cython | [BLAS](../reference/linalg.cython_blas.md), [LAPACK](../reference/linalg.cython_lapack.md), [root solvers](../reference/optimize.cython_optimize.md), [special functions](../reference/special.cython_special.md) | [Declarations](bindings.csv), [support types](support.csv), [capsules](capsules.csv), [ABI fixtures](abi-tests.csv) |
| Callback provider | [`LowLevelCallable`](../reference/main_namespace.md#lowlevelcallable), [accepted call signatures](../interfaces/native-calls.md) | [Adapter tables and compile conditions](callbacks.csv), [Python callback declarations](../interfaces/callbacks.csv) |
| Library selector | [Linear algebra](../reference/linalg.md) | [LP64](lp64.csv), [ILP64](ilp64.csv), [mixed build](mixed.csv) |

## Read a binding

Look up the public spelling first. In `bindings.csv`, `installed` identifies the declaration visible to an external Cython consumer. `source` identifies its definition or generator in the release tree. `python` records whether a Python object has the same spelling. The [support declarations](support.csv) supply private types used by public signatures. A `cimport` can work even when ordinary Python attribute access fails.

Match the capsule keys and signatures in [capsules.csv](capsules.csv) to the [upstream ABI fixtures](abi-tests.csv). A fused declaration can have distinct native functions for its specializations. Verify argument order, signedness, pointer ownership, error channels, lock requirements and return conventions for the selected call.

```sh
python3 audit.py --abi linalg.cython_blas.dgemm
python3 audit.py --abi linalg.lapack.dgesv
python3 audit.py --abi optimize.cython_optimize.brentq
python3 audit.py --abi special.cython_special.airy
python3 audit.py --abi ndimage.generic_filter
```

## Choose the integer ABI

Check the [selector program](../examples/linear_algebra.py) against the desired build. It compares direct routine names and selector aliases, requested dtype, integer policy and returned index dtype. The solve example checks pivots, the solution and a matrix product for real and complex data. LP64 uses 32-bit BLAS and LAPACK integers. ILP64 uses 64-bit integers. Check the Cython interface separately in a mixed build.

## Compile a client

```sh
python3 examples/linear_algebra.py
python3 examples/native.py
```

The [client builder](../examples/native.py) compiles [Cython code](../examples/native_client.pyx) against the installed package. It resolves function pointers and exercises representative calls, including a dot product, a linear solve, a root finder and special functions. The callback examples pass user data into quadrature and exercise multidimensional image filters and coordinate mappings. Compare each signature with the [native callback table](callbacks.csv). A spelling guarded by a platform condition needs a compatible build. See [example requirements](../examples/README.md#compiled-client) for tools and output paths.
