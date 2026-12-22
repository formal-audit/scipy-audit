# `scipy.stats.betabinom`

[All topics](../README.md) · [`scipy.stats.betabinom`](../reference/stats.md#stats-betabinom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.betabinom(n, a, b, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-betabinom-rvs"></a>[`scipy.stats.betabinom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-betabinom-pmf"></a>[`scipy.stats.betabinom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-betabinom-logpmf"></a>[`scipy.stats.betabinom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-betabinom-cdf"></a>[`scipy.stats.betabinom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-betabinom-logcdf"></a>[`scipy.stats.betabinom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-betabinom-sf"></a>[`scipy.stats.betabinom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-betabinom-logsf"></a>[`scipy.stats.betabinom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-betabinom-ppf"></a>[`scipy.stats.betabinom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-betabinom-isf"></a>[`scipy.stats.betabinom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-betabinom-stats"></a>[`scipy.stats.betabinom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-betabinom-entropy"></a>[`scipy.stats.betabinom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-betabinom-expect"></a>[`scipy.stats.betabinom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-betabinom-median"></a>[`scipy.stats.betabinom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-betabinom-mean"></a>[`scipy.stats.betabinom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-betabinom-var"></a>[`scipy.stats.betabinom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-betabinom-std"></a>[`scipy.stats.betabinom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-betabinom-interval"></a>[`scipy.stats.betabinom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betabinom.html#scipy.stats.betabinom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-betabinom-freeze"></a>[`scipy.stats.betabinom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-betabinom-generic-moment"></a>[`scipy.stats.betabinom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-betabinom-moment"></a>[`scipy.stats.betabinom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-betabinom-nnlf"></a>[`scipy.stats.betabinom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-betabinom-support"></a>[`scipy.stats.betabinom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-betabinom-vecentropy"></a>[`scipy.stats.betabinom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-betabinom-a"></a>[`scipy.stats.betabinom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-betabinom-b"></a>[`scipy.stats.betabinom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-betabinom-badvalue"></a>[`scipy.stats.betabinom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-betabinom-inc"></a>[`scipy.stats.betabinom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-betabinom-moment-tol"></a>[`scipy.stats.betabinom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-betabinom-name"></a>[`scipy.stats.betabinom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-betabinom-numargs"></a>[`scipy.stats.betabinom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-betabinom-random-state"></a>[`scipy.stats.betabinom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-betabinom-shapes"></a>[`scipy.stats.betabinom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-betabinom-call"></a>[`scipy.stats.betabinom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-betabinom-getstate"></a>[`scipy.stats.betabinom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-betabinom-init"></a>[`scipy.stats.betabinom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-betabinom-new"></a>[`scipy.stats.betabinom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-betabinom-setstate"></a>[`scipy.stats.betabinom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-betabinom-result"></a>`scipy.stats.betabinom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-betabinom-result-cdf"></a>[`scipy.stats.betabinom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-betabinom-result-entropy"></a>[`scipy.stats.betabinom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-betabinom-result-expect"></a>[`scipy.stats.betabinom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-betabinom-result-interval"></a>[`scipy.stats.betabinom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-betabinom-result-isf"></a>[`scipy.stats.betabinom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-betabinom-result-logcdf"></a>[`scipy.stats.betabinom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-betabinom-result-logpmf"></a>[`scipy.stats.betabinom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-betabinom-result-logsf"></a>[`scipy.stats.betabinom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-betabinom-result-mean"></a>[`scipy.stats.betabinom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-betabinom-result-median"></a>[`scipy.stats.betabinom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-betabinom-result-moment"></a>[`scipy.stats.betabinom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-betabinom-result-pmf"></a>[`scipy.stats.betabinom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-betabinom-result-ppf"></a>[`scipy.stats.betabinom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-betabinom-result-rvs"></a>[`scipy.stats.betabinom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-betabinom-result-sf"></a>[`scipy.stats.betabinom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-betabinom-result-stats"></a>[`scipy.stats.betabinom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-betabinom-result-std"></a>[`scipy.stats.betabinom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-betabinom-result-support"></a>[`scipy.stats.betabinom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-betabinom-result-var"></a>[`scipy.stats.betabinom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-betabinom-result-a"></a>`scipy.stats.betabinom().a`
- [ ] <a id="stats-betabinom-result-args"></a>[`scipy.stats.betabinom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-betabinom-result-b"></a>`scipy.stats.betabinom().b`
- [ ] <a id="stats-betabinom-result-dist"></a>[`scipy.stats.betabinom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-betabinom-result-kwds"></a>[`scipy.stats.betabinom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-betabinom-result-random-state"></a>[`scipy.stats.betabinom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-betabinom-result-class-getitem"></a>[`scipy.stats.betabinom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-betabinom-result-init"></a>[`scipy.stats.betabinom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
