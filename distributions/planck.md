# `scipy.stats.planck`

[All topics](../README.md) · [`scipy.stats.planck`](../reference/stats.md#stats-planck) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.planck(lambda_, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-planck-rvs"></a>[`scipy.stats.planck.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-planck-pmf"></a>[`scipy.stats.planck.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-planck-logpmf"></a>[`scipy.stats.planck.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-planck-cdf"></a>[`scipy.stats.planck.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-planck-logcdf"></a>[`scipy.stats.planck.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-planck-sf"></a>[`scipy.stats.planck.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-planck-logsf"></a>[`scipy.stats.planck.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-planck-ppf"></a>[`scipy.stats.planck.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-planck-isf"></a>[`scipy.stats.planck.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-planck-stats"></a>[`scipy.stats.planck.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-planck-entropy"></a>[`scipy.stats.planck.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-planck-expect"></a>[`scipy.stats.planck.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-planck-median"></a>[`scipy.stats.planck.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-planck-mean"></a>[`scipy.stats.planck.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-planck-var"></a>[`scipy.stats.planck.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-planck-std"></a>[`scipy.stats.planck.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-planck-interval"></a>[`scipy.stats.planck.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.planck.html#scipy.stats.planck) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-planck-freeze"></a>[`scipy.stats.planck.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-planck-generic-moment"></a>[`scipy.stats.planck.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-planck-moment"></a>[`scipy.stats.planck.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-planck-nnlf"></a>[`scipy.stats.planck.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-planck-support"></a>[`scipy.stats.planck.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-planck-vecentropy"></a>[`scipy.stats.planck.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-planck-a"></a>[`scipy.stats.planck.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-planck-b"></a>[`scipy.stats.planck.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-planck-badvalue"></a>[`scipy.stats.planck.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-planck-inc"></a>[`scipy.stats.planck.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-planck-moment-tol"></a>[`scipy.stats.planck.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-planck-name"></a>[`scipy.stats.planck.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-planck-numargs"></a>[`scipy.stats.planck.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-planck-random-state"></a>[`scipy.stats.planck.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-planck-shapes"></a>[`scipy.stats.planck.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-planck-call"></a>[`scipy.stats.planck.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-planck-getstate"></a>[`scipy.stats.planck.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-planck-init"></a>[`scipy.stats.planck.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-planck-new"></a>[`scipy.stats.planck.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-planck-setstate"></a>[`scipy.stats.planck.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-planck-result"></a>`scipy.stats.planck()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-planck-result-cdf"></a>[`scipy.stats.planck().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-planck-result-entropy"></a>[`scipy.stats.planck().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-planck-result-expect"></a>[`scipy.stats.planck().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-planck-result-interval"></a>[`scipy.stats.planck().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-planck-result-isf"></a>[`scipy.stats.planck().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-planck-result-logcdf"></a>[`scipy.stats.planck().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-planck-result-logpmf"></a>[`scipy.stats.planck().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-planck-result-logsf"></a>[`scipy.stats.planck().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-planck-result-mean"></a>[`scipy.stats.planck().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-planck-result-median"></a>[`scipy.stats.planck().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-planck-result-moment"></a>[`scipy.stats.planck().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-planck-result-pmf"></a>[`scipy.stats.planck().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-planck-result-ppf"></a>[`scipy.stats.planck().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-planck-result-rvs"></a>[`scipy.stats.planck().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-planck-result-sf"></a>[`scipy.stats.planck().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-planck-result-stats"></a>[`scipy.stats.planck().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-planck-result-std"></a>[`scipy.stats.planck().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-planck-result-support"></a>[`scipy.stats.planck().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-planck-result-var"></a>[`scipy.stats.planck().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-planck-result-a"></a>`scipy.stats.planck().a`
- [ ] <a id="stats-planck-result-args"></a>[`scipy.stats.planck().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-planck-result-b"></a>`scipy.stats.planck().b`
- [ ] <a id="stats-planck-result-dist"></a>[`scipy.stats.planck().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-planck-result-kwds"></a>[`scipy.stats.planck().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-planck-result-random-state"></a>[`scipy.stats.planck().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-planck-result-class-getitem"></a>[`scipy.stats.planck().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-planck-result-init"></a>[`scipy.stats.planck().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
