# `scipy.stats.poisson`

[All topics](../README.md) · [`scipy.stats.poisson`](../reference/stats.md#stats-poisson) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.poisson(mu, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-poisson-rvs"></a>[`scipy.stats.poisson.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-poisson-pmf"></a>[`scipy.stats.poisson.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-poisson-logpmf"></a>[`scipy.stats.poisson.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-poisson-cdf"></a>[`scipy.stats.poisson.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-poisson-logcdf"></a>[`scipy.stats.poisson.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-poisson-sf"></a>[`scipy.stats.poisson.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-poisson-logsf"></a>[`scipy.stats.poisson.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-poisson-ppf"></a>[`scipy.stats.poisson.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-poisson-isf"></a>[`scipy.stats.poisson.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-poisson-stats"></a>[`scipy.stats.poisson.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-poisson-entropy"></a>[`scipy.stats.poisson.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-poisson-expect"></a>[`scipy.stats.poisson.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-poisson-median"></a>[`scipy.stats.poisson.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-poisson-mean"></a>[`scipy.stats.poisson.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-poisson-var"></a>[`scipy.stats.poisson.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-poisson-std"></a>[`scipy.stats.poisson.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-poisson-interval"></a>[`scipy.stats.poisson.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.poisson.html#scipy.stats.poisson) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-poisson-freeze"></a>[`scipy.stats.poisson.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-poisson-generic-moment"></a>[`scipy.stats.poisson.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-poisson-moment"></a>[`scipy.stats.poisson.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-poisson-nnlf"></a>[`scipy.stats.poisson.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-poisson-support"></a>[`scipy.stats.poisson.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-poisson-vecentropy"></a>[`scipy.stats.poisson.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-poisson-a"></a>[`scipy.stats.poisson.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-poisson-b"></a>[`scipy.stats.poisson.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-poisson-badvalue"></a>[`scipy.stats.poisson.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-poisson-inc"></a>[`scipy.stats.poisson.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-poisson-moment-tol"></a>[`scipy.stats.poisson.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-poisson-name"></a>[`scipy.stats.poisson.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-poisson-numargs"></a>[`scipy.stats.poisson.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-poisson-random-state"></a>[`scipy.stats.poisson.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-poisson-shapes"></a>[`scipy.stats.poisson.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-poisson-call"></a>[`scipy.stats.poisson.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-poisson-getstate"></a>[`scipy.stats.poisson.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-poisson-init"></a>[`scipy.stats.poisson.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-poisson-new"></a>[`scipy.stats.poisson.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-poisson-setstate"></a>[`scipy.stats.poisson.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-poisson-result"></a>`scipy.stats.poisson()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-poisson-result-cdf"></a>[`scipy.stats.poisson().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-poisson-result-entropy"></a>[`scipy.stats.poisson().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-poisson-result-expect"></a>[`scipy.stats.poisson().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-poisson-result-interval"></a>[`scipy.stats.poisson().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-poisson-result-isf"></a>[`scipy.stats.poisson().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-poisson-result-logcdf"></a>[`scipy.stats.poisson().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-poisson-result-logpmf"></a>[`scipy.stats.poisson().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-poisson-result-logsf"></a>[`scipy.stats.poisson().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-poisson-result-mean"></a>[`scipy.stats.poisson().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-poisson-result-median"></a>[`scipy.stats.poisson().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-poisson-result-moment"></a>[`scipy.stats.poisson().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-poisson-result-pmf"></a>[`scipy.stats.poisson().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-poisson-result-ppf"></a>[`scipy.stats.poisson().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-poisson-result-rvs"></a>[`scipy.stats.poisson().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-poisson-result-sf"></a>[`scipy.stats.poisson().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-poisson-result-stats"></a>[`scipy.stats.poisson().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-poisson-result-std"></a>[`scipy.stats.poisson().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-poisson-result-support"></a>[`scipy.stats.poisson().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-poisson-result-var"></a>[`scipy.stats.poisson().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-poisson-result-a"></a>`scipy.stats.poisson().a`
- [ ] <a id="stats-poisson-result-args"></a>[`scipy.stats.poisson().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-poisson-result-b"></a>`scipy.stats.poisson().b`
- [ ] <a id="stats-poisson-result-dist"></a>[`scipy.stats.poisson().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-poisson-result-kwds"></a>[`scipy.stats.poisson().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-poisson-result-random-state"></a>[`scipy.stats.poisson().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-poisson-result-class-getitem"></a>[`scipy.stats.poisson().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-poisson-result-init"></a>[`scipy.stats.poisson().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
