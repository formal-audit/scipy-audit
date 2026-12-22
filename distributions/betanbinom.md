# `scipy.stats.betanbinom`

[All topics](../README.md) · [`scipy.stats.betanbinom`](../reference/stats.md#stats-betanbinom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.betanbinom(n, a, b, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-betanbinom-rvs"></a>[`scipy.stats.betanbinom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-betanbinom-pmf"></a>[`scipy.stats.betanbinom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-betanbinom-logpmf"></a>[`scipy.stats.betanbinom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-betanbinom-cdf"></a>[`scipy.stats.betanbinom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-betanbinom-logcdf"></a>[`scipy.stats.betanbinom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-betanbinom-sf"></a>[`scipy.stats.betanbinom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-betanbinom-logsf"></a>[`scipy.stats.betanbinom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-betanbinom-ppf"></a>[`scipy.stats.betanbinom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-betanbinom-isf"></a>[`scipy.stats.betanbinom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-betanbinom-stats"></a>[`scipy.stats.betanbinom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-betanbinom-entropy"></a>[`scipy.stats.betanbinom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-betanbinom-expect"></a>[`scipy.stats.betanbinom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-betanbinom-median"></a>[`scipy.stats.betanbinom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-betanbinom-mean"></a>[`scipy.stats.betanbinom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-betanbinom-var"></a>[`scipy.stats.betanbinom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-betanbinom-std"></a>[`scipy.stats.betanbinom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-betanbinom-interval"></a>[`scipy.stats.betanbinom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betanbinom.html#scipy.stats.betanbinom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-betanbinom-freeze"></a>[`scipy.stats.betanbinom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-betanbinom-generic-moment"></a>[`scipy.stats.betanbinom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-betanbinom-moment"></a>[`scipy.stats.betanbinom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-betanbinom-nnlf"></a>[`scipy.stats.betanbinom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-betanbinom-support"></a>[`scipy.stats.betanbinom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-betanbinom-vecentropy"></a>[`scipy.stats.betanbinom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-betanbinom-a"></a>[`scipy.stats.betanbinom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-betanbinom-b"></a>[`scipy.stats.betanbinom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-betanbinom-badvalue"></a>[`scipy.stats.betanbinom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-betanbinom-inc"></a>[`scipy.stats.betanbinom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-betanbinom-moment-tol"></a>[`scipy.stats.betanbinom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-betanbinom-name"></a>[`scipy.stats.betanbinom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-betanbinom-numargs"></a>[`scipy.stats.betanbinom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-betanbinom-random-state"></a>[`scipy.stats.betanbinom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-betanbinom-shapes"></a>[`scipy.stats.betanbinom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-betanbinom-call"></a>[`scipy.stats.betanbinom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-betanbinom-getstate"></a>[`scipy.stats.betanbinom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-betanbinom-init"></a>[`scipy.stats.betanbinom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-betanbinom-new"></a>[`scipy.stats.betanbinom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-betanbinom-setstate"></a>[`scipy.stats.betanbinom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-betanbinom-result"></a>`scipy.stats.betanbinom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-betanbinom-result-cdf"></a>[`scipy.stats.betanbinom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-betanbinom-result-entropy"></a>[`scipy.stats.betanbinom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-betanbinom-result-expect"></a>[`scipy.stats.betanbinom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-betanbinom-result-interval"></a>[`scipy.stats.betanbinom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-betanbinom-result-isf"></a>[`scipy.stats.betanbinom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-betanbinom-result-logcdf"></a>[`scipy.stats.betanbinom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-betanbinom-result-logpmf"></a>[`scipy.stats.betanbinom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-betanbinom-result-logsf"></a>[`scipy.stats.betanbinom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-betanbinom-result-mean"></a>[`scipy.stats.betanbinom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-betanbinom-result-median"></a>[`scipy.stats.betanbinom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-betanbinom-result-moment"></a>[`scipy.stats.betanbinom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-betanbinom-result-pmf"></a>[`scipy.stats.betanbinom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-betanbinom-result-ppf"></a>[`scipy.stats.betanbinom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-betanbinom-result-rvs"></a>[`scipy.stats.betanbinom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-betanbinom-result-sf"></a>[`scipy.stats.betanbinom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-betanbinom-result-stats"></a>[`scipy.stats.betanbinom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-betanbinom-result-std"></a>[`scipy.stats.betanbinom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-betanbinom-result-support"></a>[`scipy.stats.betanbinom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-betanbinom-result-var"></a>[`scipy.stats.betanbinom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-betanbinom-result-a"></a>`scipy.stats.betanbinom().a`
- [ ] <a id="stats-betanbinom-result-args"></a>[`scipy.stats.betanbinom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-betanbinom-result-b"></a>`scipy.stats.betanbinom().b`
- [ ] <a id="stats-betanbinom-result-dist"></a>[`scipy.stats.betanbinom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-betanbinom-result-kwds"></a>[`scipy.stats.betanbinom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-betanbinom-result-random-state"></a>[`scipy.stats.betanbinom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-betanbinom-result-class-getitem"></a>[`scipy.stats.betanbinom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-betanbinom-result-init"></a>[`scipy.stats.betanbinom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
