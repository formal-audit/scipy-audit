# Numerical kernels

[Topics](../README.md) · [Special functions](../reference/special.md) · [Native bindings](../native/README.md) · [Implementation](../implementation/README.md)

## Dtype loops

Use the [loop checklist](loops.md) to review each signature of a public ufunc or a ufunc selected by a wrapper. A spelling such as `ff->f` consumes floating inputs with type code `f` and produces an output of the same type. Check the actual selected dtype under promotion, mixed dtypes and `out`. Record the platform and the array library. A registered loop alone does not specify the path used by every call.

| Table | How to read it |
| --- | --- |
| [Ufuncs](ufuncs.csv) | Match `symbol` and `variant` to input and output arity, generalized core signature, identity and extension bindings. Internal providers carry their own scope. |
| [Reference loops](loops.csv) | `position` is the position in `ufunc.types` on the reference build. `input` and `output` contain the NumPy dtype codes. |
| [Platform differences](platform-loops.csv) | Each row links a difference relative to the reference build to a checklist. Check the [execution profile](../release/profiles.csv) before generalizing. |
| [Function providers](providers.csv) | Match a template signature to a header and entry point in [SciPy’s function registry](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json). Other special functions can be implemented directly in extension sources. |
| [Array API arguments](array-api.csv) | Read argument masks, scalar rules, namespace choices and fallback names from the special function dispatch registry. |

```sh
python3 audit.py --loops special.gamma
python3 audit.py --loops special.eval_legendre
python3 audit.py --contracts special.sph_harm_y
python3 audit.py --source special.expit
python3 audit.py --definitions _special_ufuncs
```

The Windows profile reports `qd->d` for `eval_legendre` where the Linux reference wheel reports `ld->d`. The long double loop `g->g` of `expit` is absent in the Windows observation. Check the code and width separately. Shared implementations and public aliases appear in the [alias index](../interfaces/aliases.csv).

## Backend dispatch

Start with the [dispatch checklist](../interfaces/dispatch.md). Compare [manual support tables](../interfaces/backends.csv) with [runtime registration](../interfaces/array-api.csv) and [changes when Array API support is enabled](../release/configuration-differences.csv). The [example checklist](../interfaces/backend-cases.md) links the operation to a library, input device and call form. The [observations](../interfaces/backend-cases.csv) give the output device, dtype, comparison and warnings.

For `polygamma`, compare a scalar order with an array order in the [GPU observations](../release/gpu.csv). The recorded CuPy case accepts the array order and raises `AttributeError` on the scalar example. The PyTorch case accepts the scalar and raises `TypeError` on the array. Consult the input requirements before drawing a conclusion about either backend. See [running the examples](../examples/README.md#array-api-examples) for the numerical comparison and environment.

```sh
python3 audit.py --backends special.polygamma
python3 audit.py --backends special.yn
python3 audit.py --protocols fft.register_backend
```
