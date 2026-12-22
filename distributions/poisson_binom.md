# `scipy.stats.poisson_binom`

[All topics](../README.md) · [`scipy.stats.poisson_binom`](../reference/stats.md#stats-poisson-binom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.poisson_binom(p, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-poisson-binom-rvs"></a>[`scipy.stats.poisson_binom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-poisson-binom-pmf"></a>[`scipy.stats.poisson_binom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-poisson-binom-logpmf"></a>[`scipy.stats.poisson_binom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-poisson-binom-cdf"></a>[`scipy.stats.poisson_binom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-poisson-binom-logcdf"></a>[`scipy.stats.poisson_binom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-poisson-binom-sf"></a>[`scipy.stats.poisson_binom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-poisson-binom-logsf"></a>[`scipy.stats.poisson_binom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-poisson-binom-ppf"></a>[`scipy.stats.poisson_binom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-poisson-binom-isf"></a>[`scipy.stats.poisson_binom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-poisson-binom-stats"></a>[`scipy.stats.poisson_binom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-poisson-binom-entropy"></a>[`scipy.stats.poisson_binom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-poisson-binom-expect"></a>[`scipy.stats.poisson_binom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-poisson-binom-median"></a>[`scipy.stats.poisson_binom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-poisson-binom-mean"></a>[`scipy.stats.poisson_binom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-poisson-binom-var"></a>[`scipy.stats.poisson_binom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-poisson-binom-std"></a>[`scipy.stats.poisson_binom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-poisson-binom-interval"></a>[`scipy.stats.poisson_binom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson_binom.html#scipy.stats.poisson_binom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-poisson-binom-freeze"></a>[`scipy.stats.poisson_binom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-poisson-binom-generic-moment"></a>[`scipy.stats.poisson_binom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-poisson-binom-moment"></a>[`scipy.stats.poisson_binom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-poisson-binom-nnlf"></a>[`scipy.stats.poisson_binom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-poisson-binom-support"></a>[`scipy.stats.poisson_binom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-poisson-binom-vecentropy"></a>[`scipy.stats.poisson_binom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-poisson-binom-a"></a>[`scipy.stats.poisson_binom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-poisson-binom-b"></a>[`scipy.stats.poisson_binom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-poisson-binom-badvalue"></a>[`scipy.stats.poisson_binom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-poisson-binom-inc"></a>[`scipy.stats.poisson_binom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-poisson-binom-moment-tol"></a>[`scipy.stats.poisson_binom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-poisson-binom-name"></a>[`scipy.stats.poisson_binom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-poisson-binom-numargs"></a>[`scipy.stats.poisson_binom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-poisson-binom-random-state"></a>[`scipy.stats.poisson_binom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-poisson-binom-shapes"></a>[`scipy.stats.poisson_binom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-poisson-binom-call"></a>[`scipy.stats.poisson_binom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L1649)
- [ ] <a id="stats-poisson-binom-getstate"></a>[`scipy.stats.poisson_binom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-poisson-binom-init"></a>[`scipy.stats.poisson_binom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-poisson-binom-new"></a>[`scipy.stats.poisson_binom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-poisson-binom-setstate"></a>[`scipy.stats.poisson_binom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-poisson-binom-result"></a>`scipy.stats.poisson_binom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-poisson-binom-result-cdf"></a>[`scipy.stats.poisson_binom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-poisson-binom-result-entropy"></a>[`scipy.stats.poisson_binom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-poisson-binom-result-expect"></a>[`scipy.stats.poisson_binom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L1694) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-poisson-binom-result-interval"></a>[`scipy.stats.poisson_binom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-poisson-binom-result-isf"></a>[`scipy.stats.poisson_binom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-poisson-binom-result-logcdf"></a>[`scipy.stats.poisson_binom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-poisson-binom-result-logpmf"></a>[`scipy.stats.poisson_binom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-poisson-binom-result-logsf"></a>[`scipy.stats.poisson_binom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-poisson-binom-result-mean"></a>[`scipy.stats.poisson_binom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-poisson-binom-result-median"></a>[`scipy.stats.poisson_binom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-poisson-binom-result-moment"></a>[`scipy.stats.poisson_binom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-poisson-binom-result-pmf"></a>[`scipy.stats.poisson_binom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-poisson-binom-result-ppf"></a>[`scipy.stats.poisson_binom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-poisson-binom-result-rvs"></a>[`scipy.stats.poisson_binom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-poisson-binom-result-sf"></a>[`scipy.stats.poisson_binom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-poisson-binom-result-stats"></a>[`scipy.stats.poisson_binom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-poisson-binom-result-std"></a>[`scipy.stats.poisson_binom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-poisson-binom-result-support"></a>[`scipy.stats.poisson_binom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-poisson-binom-result-var"></a>[`scipy.stats.poisson_binom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-poisson-binom-result-a"></a>`scipy.stats.poisson_binom().a`
- [ ] <a id="stats-poisson-binom-result-args"></a>[`scipy.stats.poisson_binom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L1680)
- [ ] <a id="stats-poisson-binom-result-b"></a>`scipy.stats.poisson_binom().b`
- [ ] <a id="stats-poisson-binom-result-dist"></a>[`scipy.stats.poisson_binom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L1684)
- [ ] <a id="stats-poisson-binom-result-kwds"></a>[`scipy.stats.poisson_binom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L1681)
- [ ] <a id="stats-poisson-binom-result-random-state"></a>[`scipy.stats.poisson_binom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-poisson-binom-result-class-getitem"></a>[`scipy.stats.poisson_binom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-poisson-binom-result-init"></a>[`scipy.stats.poisson_binom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L1679)
