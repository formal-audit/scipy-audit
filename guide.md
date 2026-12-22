# Audit guide

[Topics](README.md) · [Interface index](interfaces/README.md) · [Source definitions](implementation/README.md) · [Reproduction](release/README.md)

## Choose a contract

Start with a [reference chapter](README.md#topics-in-reference-order) or look up a name from the repository root. The lookup works offline with Python’s standard library. It reads Python expressions as syntax without executing them. Use the full path when a short name is ambiguous. Both `scipy.` and `sp.` work.

```sh
python3 audit.py
python3 audit.py --public --topic scipy.spatial
python3 audit.py --kind distribution --topic scipy.stats --names --status open
python3 audit.py --next scipy.stats.norm
python3 audit.py --origin cimport --names --limit 8
python3 audit.py --scope compatibility --search interpolate --names
python3 audit.py --scope exposed --topic linalg --names
python3 audit.py --group solvers --names
python3 audit.py --parameter axis --topic stats --names --limit 8
python3 audit.py --definitions _quadpack
```

With no filters, the lookup selects the next unchecked callable. `--public` includes the other public names, documented declarations, protocols and behavior checklists. `--all` includes compatibility and incidental names. Use `--names` for a list, `--limit` to shorten it and `--json` for records you can process in a script. A named lookup includes checked entries. `--next` starts after the named entry and skips shared checkboxes. Source definitions have a separate queue under `--definitions`.

A public name can appear in several manual tables. The `page` and `anchor` in [api.csv](api.csv) identify its checklist. Follow [aliases](interfaces/aliases.csv) to the underlying object. A re-export with its own checkbox needs a binding check, including import path, availability and warnings. Where a method links to a shared checkbox, the `progress` column identifies the spelling that owns the review. [Targets](interfaces/targets.csv) separate choices and outcomes that can fail independently.

## Trace a call

```sh
python3 audit.py --signature integrate.quad
python3 audit.py --choices integrate.quad --parameter weight
python3 audit.py --protocols integrate.quad
python3 audit.py --returns integrate.quad
python3 audit.py "sp.integrate.quad()[2]['neval']"
python3 audit.py --tests integrate.quad
python3 audit.py --source integrate.quad
```

Start with the [public signature](reference/integrate.md#integrate-quad) and its documentation. Follow the [wrapper](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadpack_py.py#L23) to the implementation for your combination of bounds, [weight](interfaces/integrators.md#section-quadrature-weights) and callback. Inspect the [output fields](interfaces/results/integrate.md#integrate-quad-result-2) for the selected flags. For a native callback, check the [accepted signatures](interfaces/native-calls.md), pointer lifetimes and error propagation.

A test link can refer to the named operation, an alias, a producer, its owning class or a module. Read the relation and the assertion in the test. A benchmark or a successful import alone does not establish a numerical property. A method selector written as `minimize(method='BFGS')` identifies a branch. A path such as `minimize(method='BFGS').options['gtol']` identifies an option in the input dictionary. Supply actual arguments when writing a test.

## Audit record

Use the following fields to make a decision reproducible. Keep the record separate from generated checklists.

| Field | What to record |
| --- | --- |
| Identity | Fully qualified name, selector or field, checklist path, release and build |
| Obligation | Exact behavior, accepted inputs, domain, shape, axes, dtype, units, ownership and error conditions |
| Evidence | Manual section, implementation lines, test assertions and any discrepancies |
| Method | Independent oracle or invariant, tolerance rationale, seeds, environment and runnable input |
| Observation | Expected and observed values, warnings, exceptions and any smaller reproducer |
| Decision | What the evidence supports, exceptions to the claim and which branches remain open |

Change the relevant `[ ]` to `[x]` when the review supports a decision for that checkbox. A completed review can identify a defect. Keep the finding and its reproducer with the decision. Leave unexamined branches open. Use `python3 audit.py --check` to verify the map and `python3 audit.py --public --status done --names` to read progress. The release check ignores checkbox state and checks the surrounding generated text.

## Example record

**Identity.** [`scipy.integrate.quad`](reference/integrate.md#integrate-quad) on [the reference build](release/README.md), with finite endpoints, a real Python callback, no weight and `full_output=1`.

**Obligation.** The integral of `x²` from zero to one is `1/3`. Reversing the endpoints changes the sign. The diagnostic `neval` should match actual callback invocations. Only the active prefix of `rlist` describes subintervals.

**Method.** Run `python3 examples/quadrature.py` in the [reference environment](release/README.md#reproduce-the-map). The [example](examples/quadrature.py) uses an antiderivative and a callback log. For these well-scaled polynomial inputs it uses the requested absolute tolerance of `1e-12` and checks the orientation of the active subinterval sum. Compare with the [upstream tests](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/tests/test_quadpack.py#L62).

**Observation and decision.** These inputs agree with the analytic integral in both directions. The estimated absolute error is finite and nonnegative and the evaluation log agrees with `neval`. This check does not establish that the estimate bounds the true error in general. Infinite limits, breakpoints, weights, complex callbacks, convergence failures and native call paths need separate evidence. Leave the general function open.
