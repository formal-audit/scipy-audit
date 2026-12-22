# `scipy.stats.yulesimon`

[All topics](../README.md) · [`scipy.stats.yulesimon`](../reference/stats.md#stats-yulesimon) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.yulesimon(alpha, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-yulesimon-rvs"></a>[`scipy.stats.yulesimon.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-yulesimon-pmf"></a>[`scipy.stats.yulesimon.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-yulesimon-logpmf"></a>[`scipy.stats.yulesimon.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-yulesimon-cdf"></a>[`scipy.stats.yulesimon.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-yulesimon-logcdf"></a>[`scipy.stats.yulesimon.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-yulesimon-sf"></a>[`scipy.stats.yulesimon.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-yulesimon-logsf"></a>[`scipy.stats.yulesimon.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-yulesimon-ppf"></a>[`scipy.stats.yulesimon.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-yulesimon-isf"></a>[`scipy.stats.yulesimon.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-yulesimon-stats"></a>[`scipy.stats.yulesimon.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-yulesimon-entropy"></a>[`scipy.stats.yulesimon.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-yulesimon-expect"></a>[`scipy.stats.yulesimon.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-yulesimon-median"></a>[`scipy.stats.yulesimon.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-yulesimon-mean"></a>[`scipy.stats.yulesimon.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-yulesimon-var"></a>[`scipy.stats.yulesimon.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-yulesimon-std"></a>[`scipy.stats.yulesimon.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-yulesimon-interval"></a>[`scipy.stats.yulesimon.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.yulesimon.html#scipy.stats.yulesimon) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-yulesimon-freeze"></a>[`scipy.stats.yulesimon.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-yulesimon-generic-moment"></a>[`scipy.stats.yulesimon.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-yulesimon-moment"></a>[`scipy.stats.yulesimon.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-yulesimon-nnlf"></a>[`scipy.stats.yulesimon.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-yulesimon-support"></a>[`scipy.stats.yulesimon.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-yulesimon-vecentropy"></a>[`scipy.stats.yulesimon.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-yulesimon-a"></a>[`scipy.stats.yulesimon.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-yulesimon-b"></a>[`scipy.stats.yulesimon.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-yulesimon-badvalue"></a>[`scipy.stats.yulesimon.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-yulesimon-inc"></a>[`scipy.stats.yulesimon.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-yulesimon-moment-tol"></a>[`scipy.stats.yulesimon.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-yulesimon-name"></a>[`scipy.stats.yulesimon.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-yulesimon-numargs"></a>[`scipy.stats.yulesimon.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-yulesimon-random-state"></a>[`scipy.stats.yulesimon.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-yulesimon-shapes"></a>[`scipy.stats.yulesimon.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-yulesimon-call"></a>[`scipy.stats.yulesimon.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-yulesimon-getstate"></a>[`scipy.stats.yulesimon.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-yulesimon-init"></a>[`scipy.stats.yulesimon.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-yulesimon-new"></a>[`scipy.stats.yulesimon.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-yulesimon-setstate"></a>[`scipy.stats.yulesimon.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-yulesimon-result"></a>`scipy.stats.yulesimon()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-yulesimon-result-cdf"></a>[`scipy.stats.yulesimon().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-yulesimon-result-entropy"></a>[`scipy.stats.yulesimon().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-yulesimon-result-expect"></a>[`scipy.stats.yulesimon().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-yulesimon-result-interval"></a>[`scipy.stats.yulesimon().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-yulesimon-result-isf"></a>[`scipy.stats.yulesimon().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-yulesimon-result-logcdf"></a>[`scipy.stats.yulesimon().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-yulesimon-result-logpmf"></a>[`scipy.stats.yulesimon().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-yulesimon-result-logsf"></a>[`scipy.stats.yulesimon().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-yulesimon-result-mean"></a>[`scipy.stats.yulesimon().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-yulesimon-result-median"></a>[`scipy.stats.yulesimon().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-yulesimon-result-moment"></a>[`scipy.stats.yulesimon().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-yulesimon-result-pmf"></a>[`scipy.stats.yulesimon().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-yulesimon-result-ppf"></a>[`scipy.stats.yulesimon().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-yulesimon-result-rvs"></a>[`scipy.stats.yulesimon().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-yulesimon-result-sf"></a>[`scipy.stats.yulesimon().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-yulesimon-result-stats"></a>[`scipy.stats.yulesimon().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-yulesimon-result-std"></a>[`scipy.stats.yulesimon().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-yulesimon-result-support"></a>[`scipy.stats.yulesimon().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-yulesimon-result-var"></a>[`scipy.stats.yulesimon().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-yulesimon-result-a"></a>`scipy.stats.yulesimon().a`
- [ ] <a id="stats-yulesimon-result-args"></a>[`scipy.stats.yulesimon().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-yulesimon-result-b"></a>`scipy.stats.yulesimon().b`
- [ ] <a id="stats-yulesimon-result-dist"></a>[`scipy.stats.yulesimon().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-yulesimon-result-kwds"></a>[`scipy.stats.yulesimon().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-yulesimon-result-random-state"></a>[`scipy.stats.yulesimon().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-yulesimon-result-class-getitem"></a>[`scipy.stats.yulesimon().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-yulesimon-result-init"></a>[`scipy.stats.yulesimon().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
