# Random Number Generators (scipy.stats.sampling)

[All topics](../README.md) · [`scipy.stats`](stats.md#stats) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.sampling.html) · [Audit guide](../guide.md)

Check distribution callbacks, setup costs, support, stream ownership and the relation between a generator and the target law.

[Import paths](#section-import-paths) · [Generators Wrapped](#section-generators-wrapped) · [Generators for pre-defined distributions](#section-generators-for-pre-defined-distributions)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="stats-sampling"></a>[`scipy.stats.sampling`](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.sampling.html#module-scipy.stats.sampling) [Command](../interfaces/commands.md#from-scipy-stats-import-sampling)

<a id="section-generators-wrapped"></a>

## Generators Wrapped

### For continuous distributions

- [ ] <a id="stats-sampling-numericalinversehermite"></a>[`scipy.stats.sampling.NumericalInverseHermite`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.NumericalInverseHermite.html#scipy.stats.sampling.NumericalInverseHermite) Compose approximate quantiles with the target CDF. Check domain truncation, tail error and stream control. [Members](../objects/stats.sampling/NumericalInverseHermite.md) · [Protocols](../interfaces/protocols.md#stats-sampling-numericalinversehermite-dist-cdf)
- [ ] <a id="stats-sampling-numericalinversepolynomial"></a>[`scipy.stats.sampling.NumericalInversePolynomial`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.NumericalInversePolynomial.html#scipy.stats.sampling.NumericalInversePolynomial) Compose approximate quantiles with the target CDF. Check domain truncation, tail error and stream control. [Members](../objects/stats.sampling/NumericalInversePolynomial.md) · [Protocols](../interfaces/protocols.md#stats-sampling-numericalinversepolynomial-dist-pdf)
- [ ] <a id="stats-sampling-transformeddensityrejection"></a>[`scipy.stats.sampling.TransformedDensityRejection`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.TransformedDensityRejection.html#scipy.stats.sampling.TransformedDensityRejection) Verify the proposal envelope or bounding region and check draws against the target support and quantiles. [Members](../objects/stats.sampling/TransformedDensityRejection.md) · [Options](../interfaces/modes/stats.md#stats-sampling-transformeddensityrejection-c-0-5) · [Protocols](../interfaces/protocols.md#stats-sampling-transformeddensityrejection-dist-pdf)
- [ ] <a id="stats-sampling-simpleratiouniforms"></a>[`scipy.stats.sampling.SimpleRatioUniforms`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.SimpleRatioUniforms.html#scipy.stats.sampling.SimpleRatioUniforms) Verify the proposal envelope or bounding region and check draws against the target support and quantiles. [Members](../objects/stats.sampling/SimpleRatioUniforms.md) · [Protocols](../interfaces/protocols.md#stats-sampling-simpleratiouniforms-dist-pdf)
- [ ] <a id="stats-sampling-ratiouniforms"></a>[`scipy.stats.sampling.RatioUniforms`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.RatioUniforms.html#scipy.stats.sampling.RatioUniforms) Verify the proposal envelope or bounding region and check draws against the target support and quantiles. [Members](../objects/stats.sampling/RatioUniforms.md) · [Forms](../interfaces/variants.md#stats-sampling-ratiouniforms-pdf-callback)

### For discrete distributions

- [ ] <a id="stats-sampling-discretealiasurn"></a>[`scipy.stats.sampling.DiscreteAliasUrn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.DiscreteAliasUrn.html#scipy.stats.sampling.DiscreteAliasUrn) Reconstruct the discrete probabilities and verify support offsets, zero weights and normalization. [Members](../objects/stats.sampling/DiscreteAliasUrn.md) · [Protocols](../interfaces/protocols.md#stats-sampling-discretealiasurn-dist-pmf)
- [ ] <a id="stats-sampling-discreteguidetable"></a>[`scipy.stats.sampling.DiscreteGuideTable`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.DiscreteGuideTable.html#scipy.stats.sampling.DiscreteGuideTable) Reconstruct the discrete probabilities and verify support offsets, zero weights and normalization. [Members](../objects/stats.sampling/DiscreteGuideTable.md) · [Protocols](../interfaces/protocols.md#stats-sampling-discreteguidetable-dist-pmf)

### Warnings / Errors used in scipy.stats.sampling

- [ ] <a id="stats-sampling-unuranerror"></a>[`scipy.stats.sampling.UNURANError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.UNURANError.html#scipy.stats.sampling.UNURANError) Check the diagnostic raised for invalid distribution data and its interaction with Python callback exceptions. [Members](../objects/stats.sampling/UNURANError.md)

<a id="section-generators-for-pre-defined-distributions"></a>

## Generators for pre-defined distributions

- [ ] <a id="stats-sampling-fastgeneratorinversion"></a>[`scipy.stats.sampling.FastGeneratorInversion`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.sampling.FastGeneratorInversion.html#scipy.stats.sampling.FastGeneratorInversion) Compose approximate quantiles with the target CDF. Check domain truncation, tail error and stream control. [Members](../objects/stats.sampling/FastGeneratorInversion.md)
