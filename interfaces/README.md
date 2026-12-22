# Public interfaces

[Reference chapters](../README.md#topics-in-reference-order) · [Audit guide](../guide.md) · [Module map](../modules/README.md) · [Release evidence](../release/README.md)

For a named object, start with [`api.csv`](../api.csv). For a specific behavior such as a solver option, format conversion, distribution method result or dtype loop, use [`targets.csv`](targets.csv). Look up an entry with `python3 audit.py` from the repository root. Follow `page#anchor` to mark its review.

## Names and objects

| Question | Checklist and supporting records |
| --- | --- |
| Is the spelling public? | [Imports and discovery](../modules/README.md), [policy and other modules](modules.csv), [namespaces](namespaces.csv), [upstream exceptions](exclusions.csv), [warnings](warnings.csv) |
| Where does SciPy document it? | [Reference placements](manual.csv), [Python inventory](inventory.csv), [fragment mapping](inventory-links.csv), [manual examples](examples.csv) |
| Does the symbol resolve? | [Aliases and progress owners](aliases.csv), [declarations absent at runtime](unresolved.csv), [data values](values.csv), [definitions and re-exports](locations.csv) |
| Which class supplies the behavior? | [Object checklists](../objects/README.md), [members and providers](members.csv), [declared attributes](attributes.csv), [construction examples](instances.csv), [instance observations](instance-members.csv), [concrete subclasses](instances.md) |
| Does a distribution bind its arguments before evaluation? | [Distribution checklists](../distributions/README.md), [bindings](distributions.csv), [shape domains](shape-domains.csv), [frozen members](frozen.csv) |
| Which Python operations reach it? | [Special method notation](protocols.csv), [provider contracts](protocols.md), [extension hooks](providers.csv) |

## Calling conventions

| Question | Checklist and supporting records |
| --- | --- |
| What arguments are accepted? | [Call forms](calls.csv), [runtime positions, defaults and annotations](positions.csv), [manual parameter groups](parameters.csv), [missing signatures](opaque.csv) |
| What does the type declaration specify? | [Shipped type stubs and overloads](stubs.csv), [literal values](literals.csv), [declaration discrepancies](unresolved.csv) |
| How are optional arguments passed? | [Keywords and nested fields](inputs.md), [input paths](inputs.csv), [nested manual labels](options.csv) |
| Which string, numeric or boolean selectors matter? | [Choices by chapter](modes/README.md), [choice evidence](choices.csv), [contract paths](modes.csv), [quoted conditions](conditions.csv), [method trials](method-trials.csv), [source comparisons](comparisons.csv) |
| What should a supplied function accept? | [Callback checklists](variants.md), [parameter declarations](callbacks.csv), [native signatures](native-calls.md), [native bindings](../native/README.md) |
| What comes back? | [Result checklists](results/README.md), [documented fields](returns.csv), [field examples](return-fields.csv), [returned types](result-types.csv), [object and class links](result-objects.csv), [producer functions](producers.csv), [sample calls](trials.csv), [observations](observations.csv) |
| What fails or issues a warning? | [Declared errors and warnings](exceptions.csv), [import and lookup warnings](warnings.csv), [special function policies](errors.md) |

Read `form` alongside each signature. An extension can report a generic runtime signature and a precise declaration elsewhere. A parameter listed under a method page can be a direct keyword, a dictionary entry or a callback field. Use `inputs.csv` for its route. A source comparison can reject a spelling, normalize it or test an internal sentinel. Treat comparison-only choices as leads. An observed return path describes a concrete example. Optional fields can depend on convergence, flags, data and backend.

## Domain-specific choices

| Topic | Checklists | Records |
| --- | --- | --- |
| Constants | [CODATA keys, aliases and obsolete names](constants.md) | [Value, unit, uncertainty and edition](constants.csv) |
| Integration | [ODE methods and weights](integrators.md) | [Declarations](integrators.csv) |
| Optimization | [Methods](solvers.md), [arguments and options by method](solver-options.md) | [Providers](solvers.csv), [option paths](solver-options.csv) |
| Signal | [Window names and symmetry](windows.md), [filter families](filters.md) | [Window spellings](windows.csv), [selector evidence](choices.csv) |
| Sparse | [Storage conversions](sparse-formats.md) | [Input and output types](conversions.csv) |
| Spatial | [Metrics and spellings](distance.md) | [Wrappers, kernels and validators](distances.csv) |
| Special functions | [Error modes](errors.md), [dtype loops](../kernels/loops.md) | [Kernel index](../kernels/README.md) |
| Files and datasets | [Format and access paths](files.md) | [File examples](formats.csv), [dataset registry and hashes](datasets.csv) |

## Dispatch, configuration and evidence

| Question | Checklist and supporting records |
| --- | --- |
| Which array namespace runs the call? | [Dispatch checklist](dispatch.md), [operation index](dispatch.csv), [registry flags](array-api.csv), [support tables](backends.csv), [CPU and GPU examples](backend-cases.md), [observed devices and outcomes](backend-cases.csv) |
| Which settings affect users? | [Package interfaces](commands.md), [entry routes](commands.csv), [environment variables](environment.md), [read sites](environment.csv), [build options](build.md), [Meson declarations](build.csv) |
| Where can I inspect the implementation? | [Source checklists](../implementation/README.md), [public source links](../implementation/public.csv), [line provenance](../release/locations.csv) |
| Where should I look for tests? | [Nearest test and relationship](test-links.csv), [release references and benchmarks](references.csv), [local uses](local.csv), [runnable examples](../examples/README.md) |
| What varies across installations? | [Probe inputs](probe.json), [wheel and build comparisons](../release/README.md), [native selectors](../native/README.md) |

## Use the tables together

The `symbol` key is the qualified path. Some method-specific tables use a solver expression as `symbol`. Look up that expression in `targets.csv`. Its `owner` points back to the public function. In `aliases.csv`, `target` identifies the shared object and `progress` identifies the checkbox. In `observations.csv`, match a `symbol` and `example` to `trials.csv` before interpreting a list of fields. Use `declaration` for the corresponding member when available. Source paths refer to [the release tree](https://github.com/scipy/scipy/tree/v1.18.1) unless the evidence identifies an installed file, a local example or another input in [line provenance](../release/locations.csv).
