# `scipy.stats.binom`

[All topics](../README.md) · [`scipy.stats.binom`](../reference/stats.md#stats-binom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.binom(n, p, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-binom-rvs"></a>[`scipy.stats.binom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-binom-pmf"></a>[`scipy.stats.binom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-binom-logpmf"></a>[`scipy.stats.binom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-binom-cdf"></a>[`scipy.stats.binom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-binom-logcdf"></a>[`scipy.stats.binom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-binom-sf"></a>[`scipy.stats.binom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-binom-logsf"></a>[`scipy.stats.binom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-binom-ppf"></a>[`scipy.stats.binom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-binom-isf"></a>[`scipy.stats.binom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-binom-stats"></a>[`scipy.stats.binom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-binom-entropy"></a>[`scipy.stats.binom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-binom-expect"></a>[`scipy.stats.binom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-binom-median"></a>[`scipy.stats.binom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-binom-mean"></a>[`scipy.stats.binom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-binom-var"></a>[`scipy.stats.binom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-binom-std"></a>[`scipy.stats.binom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-binom-interval"></a>[`scipy.stats.binom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.binom.html#scipy.stats.binom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-binom-freeze"></a>[`scipy.stats.binom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-binom-generic-moment"></a>[`scipy.stats.binom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-binom-moment"></a>[`scipy.stats.binom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-binom-nnlf"></a>[`scipy.stats.binom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-binom-support"></a>[`scipy.stats.binom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-binom-vecentropy"></a>[`scipy.stats.binom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-binom-a"></a>[`scipy.stats.binom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-binom-b"></a>[`scipy.stats.binom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-binom-badvalue"></a>[`scipy.stats.binom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-binom-inc"></a>[`scipy.stats.binom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-binom-moment-tol"></a>[`scipy.stats.binom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-binom-name"></a>[`scipy.stats.binom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-binom-numargs"></a>[`scipy.stats.binom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-binom-random-state"></a>[`scipy.stats.binom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-binom-shapes"></a>[`scipy.stats.binom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-binom-call"></a>[`scipy.stats.binom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-binom-getstate"></a>[`scipy.stats.binom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-binom-init"></a>[`scipy.stats.binom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-binom-new"></a>[`scipy.stats.binom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-binom-setstate"></a>[`scipy.stats.binom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-binom-result"></a>`scipy.stats.binom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-binom-result-cdf"></a>[`scipy.stats.binom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-binom-result-entropy"></a>[`scipy.stats.binom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-binom-result-expect"></a>[`scipy.stats.binom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-binom-result-interval"></a>[`scipy.stats.binom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-binom-result-isf"></a>[`scipy.stats.binom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-binom-result-logcdf"></a>[`scipy.stats.binom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-binom-result-logpmf"></a>[`scipy.stats.binom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-binom-result-logsf"></a>[`scipy.stats.binom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-binom-result-mean"></a>[`scipy.stats.binom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-binom-result-median"></a>[`scipy.stats.binom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-binom-result-moment"></a>[`scipy.stats.binom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-binom-result-pmf"></a>[`scipy.stats.binom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-binom-result-ppf"></a>[`scipy.stats.binom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-binom-result-rvs"></a>[`scipy.stats.binom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-binom-result-sf"></a>[`scipy.stats.binom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-binom-result-stats"></a>[`scipy.stats.binom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-binom-result-std"></a>[`scipy.stats.binom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-binom-result-support"></a>[`scipy.stats.binom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-binom-result-var"></a>[`scipy.stats.binom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-binom-result-a"></a>`scipy.stats.binom().a`
- [ ] <a id="stats-binom-result-args"></a>[`scipy.stats.binom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-binom-result-b"></a>`scipy.stats.binom().b`
- [ ] <a id="stats-binom-result-dist"></a>[`scipy.stats.binom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-binom-result-kwds"></a>[`scipy.stats.binom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-binom-result-random-state"></a>[`scipy.stats.binom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-binom-result-class-getitem"></a>[`scipy.stats.binom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-binom-result-init"></a>[`scipy.stats.binom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
