# `scipy.stats.logser`

[All topics](../README.md) · [`scipy.stats.logser`](../reference/stats.md#stats-logser) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.logser(p, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-logser-rvs"></a>[`scipy.stats.logser.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-logser-pmf"></a>[`scipy.stats.logser.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-logser-logpmf"></a>[`scipy.stats.logser.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-logser-cdf"></a>[`scipy.stats.logser.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-logser-logcdf"></a>[`scipy.stats.logser.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-logser-sf"></a>[`scipy.stats.logser.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-logser-logsf"></a>[`scipy.stats.logser.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-logser-ppf"></a>[`scipy.stats.logser.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-logser-isf"></a>[`scipy.stats.logser.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-logser-stats"></a>[`scipy.stats.logser.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-logser-entropy"></a>[`scipy.stats.logser.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-logser-expect"></a>[`scipy.stats.logser.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-logser-median"></a>[`scipy.stats.logser.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-logser-mean"></a>[`scipy.stats.logser.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-logser-var"></a>[`scipy.stats.logser.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-logser-std"></a>[`scipy.stats.logser.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-logser-interval"></a>[`scipy.stats.logser.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logser.html#scipy.stats.logser) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-logser-freeze"></a>[`scipy.stats.logser.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-logser-generic-moment"></a>[`scipy.stats.logser.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-logser-moment"></a>[`scipy.stats.logser.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-logser-nnlf"></a>[`scipy.stats.logser.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-logser-support"></a>[`scipy.stats.logser.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-logser-vecentropy"></a>[`scipy.stats.logser.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-logser-a"></a>[`scipy.stats.logser.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-logser-b"></a>[`scipy.stats.logser.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-logser-badvalue"></a>[`scipy.stats.logser.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-logser-inc"></a>[`scipy.stats.logser.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-logser-moment-tol"></a>[`scipy.stats.logser.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-logser-name"></a>[`scipy.stats.logser.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-logser-numargs"></a>[`scipy.stats.logser.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-logser-random-state"></a>[`scipy.stats.logser.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-logser-shapes"></a>[`scipy.stats.logser.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-logser-call"></a>[`scipy.stats.logser.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-logser-getstate"></a>[`scipy.stats.logser.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-logser-init"></a>[`scipy.stats.logser.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-logser-new"></a>[`scipy.stats.logser.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-logser-setstate"></a>[`scipy.stats.logser.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-logser-result"></a>`scipy.stats.logser()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-logser-result-cdf"></a>[`scipy.stats.logser().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-logser-result-entropy"></a>[`scipy.stats.logser().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-logser-result-expect"></a>[`scipy.stats.logser().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-logser-result-interval"></a>[`scipy.stats.logser().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-logser-result-isf"></a>[`scipy.stats.logser().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-logser-result-logcdf"></a>[`scipy.stats.logser().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-logser-result-logpmf"></a>[`scipy.stats.logser().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-logser-result-logsf"></a>[`scipy.stats.logser().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-logser-result-mean"></a>[`scipy.stats.logser().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-logser-result-median"></a>[`scipy.stats.logser().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-logser-result-moment"></a>[`scipy.stats.logser().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-logser-result-pmf"></a>[`scipy.stats.logser().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-logser-result-ppf"></a>[`scipy.stats.logser().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-logser-result-rvs"></a>[`scipy.stats.logser().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-logser-result-sf"></a>[`scipy.stats.logser().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-logser-result-stats"></a>[`scipy.stats.logser().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-logser-result-std"></a>[`scipy.stats.logser().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-logser-result-support"></a>[`scipy.stats.logser().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-logser-result-var"></a>[`scipy.stats.logser().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-logser-result-a"></a>`scipy.stats.logser().a`
- [ ] <a id="stats-logser-result-args"></a>[`scipy.stats.logser().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-logser-result-b"></a>`scipy.stats.logser().b`
- [ ] <a id="stats-logser-result-dist"></a>[`scipy.stats.logser().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-logser-result-kwds"></a>[`scipy.stats.logser().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-logser-result-random-state"></a>[`scipy.stats.logser().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-logser-result-class-getitem"></a>[`scipy.stats.logser().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-logser-result-init"></a>[`scipy.stats.logser().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
