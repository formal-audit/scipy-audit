# `scipy.stats.Mixture`

[All topics](../../README.md) · [`scipy.stats.Mixture`](../../reference/stats.md#stats-mixture) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.html#scipy.stats.Mixture) · [Audit guide](../../guide.md)

[Object index](../README.md)

Compare density or mass and cumulative probabilities with the weighted component sum. Check support gaps and invalid weights.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="stats-mixture-components"></a>[`scipy.stats.Mixture.components`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.components.html#scipy.stats.Mixture.components)
- [ ] <a id="stats-mixture-weights"></a>[`scipy.stats.Mixture.weights`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.weights.html#scipy.stats.Mixture.weights)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-mixture-support"></a>[`scipy.stats.Mixture.support`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.support.html#scipy.stats.Mixture.support) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-mixture-sample"></a>[`scipy.stats.Mixture.sample`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.sample.html#scipy.stats.Mixture.sample) [Options](../../interfaces/modes/stats.md#stats-mixture-sample-method-none)
- [ ] <a id="stats-mixture-moment"></a>[`scipy.stats.Mixture.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.moment.html#scipy.stats.Mixture.moment) Compare low orders against direct expectations and check the centering convention. [Options](../../interfaces/modes/stats.md#stats-mixture-moment-kind-central)
- [ ] <a id="stats-mixture-mean"></a>[`scipy.stats.Mixture.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.mean.html#scipy.stats.Mixture.mean) Compare with a direct expectation and test parameters near moment boundaries. [Options](../../interfaces/modes/stats.md#stats-mixture-mean-method-none)
- [ ] <a id="stats-mixture-median"></a>[`scipy.stats.Mixture.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.median.html#scipy.stats.Mixture.median) Check the quantile convention at half probability, including ties or plateaus. [Options](../../interfaces/modes/stats.md#stats-mixture-median-method-none)
- [ ] <a id="stats-mixture-mode"></a>[`scipy.stats.Mixture.mode`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.mode.html#scipy.stats.Mixture.mode) [Options](../../interfaces/modes/stats.md#stats-mixture-mode-method-none)
- [ ] <a id="stats-mixture-variance"></a>[`scipy.stats.Mixture.variance`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.variance.html#scipy.stats.Mixture.variance) [Options](../../interfaces/modes/stats.md#stats-mixture-variance-method-none)
- [ ] <a id="stats-mixture-standard-deviation"></a>[`scipy.stats.Mixture.standard_deviation`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.standard_deviation.html#scipy.stats.Mixture.standard_deviation) [Options](../../interfaces/modes/stats.md#stats-mixture-standard-deviation-method-none)
- [ ] <a id="stats-mixture-skewness"></a>[`scipy.stats.Mixture.skewness`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.skewness.html#scipy.stats.Mixture.skewness) [Options](../../interfaces/modes/stats.md#stats-mixture-skewness-method-none)
- [ ] <a id="stats-mixture-kurtosis"></a>[`scipy.stats.Mixture.kurtosis`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.kurtosis.html#scipy.stats.Mixture.kurtosis) [Options](../../interfaces/modes/stats.md#stats-mixture-kurtosis-convention-excess)
- [ ] <a id="stats-mixture-pdf"></a>[`scipy.stats.Mixture.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.pdf.html#scipy.stats.Mixture.pdf) Check density normalization, scaling and values on and beyond the support. [Options](../../interfaces/modes/stats.md#stats-mixture-pdf-method-none)
- [ ] <a id="stats-mixture-logpdf"></a>[`scipy.stats.Mixture.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.logpdf.html#scipy.stats.Mixture.logpdf) Compare with the density on the overlap and a direct log expression in the tails. [Options](../../interfaces/modes/stats.md#stats-mixture-logpdf-method-none)
- [ ] <a id="stats-mixture-cdf"></a>[`scipy.stats.Mixture.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.cdf.html#scipy.stats.Mixture.cdf) Check monotonicity, support endpoints and inclusion of mass at the evaluation point. [Options](../../interfaces/modes/stats.md#stats-mixture-cdf-method-none)
- [ ] <a id="stats-mixture-icdf"></a>[`scipy.stats.Mixture.icdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.icdf.html#scipy.stats.Mixture.icdf) [Options](../../interfaces/modes/stats.md#stats-mixture-icdf-method-none)
- [ ] <a id="stats-mixture-ccdf"></a>[`scipy.stats.Mixture.ccdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.ccdf.html#scipy.stats.Mixture.ccdf) [Options](../../interfaces/modes/stats.md#stats-mixture-ccdf-method-none)
- [ ] <a id="stats-mixture-iccdf"></a>[`scipy.stats.Mixture.iccdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.iccdf.html#scipy.stats.Mixture.iccdf) [Options](../../interfaces/modes/stats.md#stats-mixture-iccdf-method-none)
- [ ] <a id="stats-mixture-logcdf"></a>[`scipy.stats.Mixture.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.logcdf.html#scipy.stats.Mixture.logcdf) Compare in log space near the lower tail, including zero probability. [Options](../../interfaces/modes/stats.md#stats-mixture-logcdf-method-none)
- [ ] <a id="stats-mixture-ilogcdf"></a>[`scipy.stats.Mixture.ilogcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.ilogcdf.html#scipy.stats.Mixture.ilogcdf) [Options](../../interfaces/modes/stats.md#stats-mixture-ilogcdf-method-none)
- [ ] <a id="stats-mixture-logccdf"></a>[`scipy.stats.Mixture.logccdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.logccdf.html#scipy.stats.Mixture.logccdf) [Options](../../interfaces/modes/stats.md#stats-mixture-logccdf-method-none)
- [ ] <a id="stats-mixture-ilogccdf"></a>[`scipy.stats.Mixture.ilogccdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.ilogccdf.html#scipy.stats.Mixture.ilogccdf) [Options](../../interfaces/modes/stats.md#stats-mixture-ilogccdf-method-none)
- [ ] <a id="stats-mixture-entropy"></a>[`scipy.stats.Mixture.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.entropy.html#scipy.stats.Mixture.entropy) Evaluate the expected negative log density or mass with the correct reference measure. [Options](../../interfaces/modes/stats.md#stats-mixture-entropy-method-none)
- [ ] <a id="stats-mixture-lmoment"></a>[`scipy.stats.Mixture.lmoment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.lmoment.html#scipy.stats.Mixture.lmoment) [Options](../../interfaces/modes/stats.md#stats-mixture-lmoment-method-none)
- [ ] <a id="stats-mixture-logentropy"></a>[`scipy.stats.Mixture.logentropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.logentropy.html#scipy.stats.Mixture.logentropy) [Options](../../interfaces/modes/stats.md#stats-mixture-logentropy-method-none)
- [ ] <a id="stats-mixture-logpmf"></a>[`scipy.stats.Mixture.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.logpmf.html#scipy.stats.Mixture.logpmf) Check impossible outcomes and compare with a direct log probability. [Options](../../interfaces/modes/stats.md#stats-mixture-logpmf-method-none)
- [ ] <a id="stats-mixture-pmf"></a>[`scipy.stats.Mixture.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.Mixture.pmf.html#scipy.stats.Mixture.pmf) Sum over the support and probe points outside the admissible lattice. [Options](../../interfaces/modes/stats.md#stats-mixture-pmf-method-none)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-mixture-validation-policy"></a>[`scipy.stats.Mixture.validation_policy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5177)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-mixture-class-getitem"></a>[`scipy.stats.Mixture.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_probability_distribution.py#L9)
- [ ] <a id="stats-mixture-init"></a>[`scipy.stats.Mixture.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5170)
- [ ] <a id="stats-mixture-repr"></a>[`scipy.stats.Mixture.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5370)
- [ ] <a id="stats-mixture-str"></a>[`scipy.stats.Mixture.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5381)
