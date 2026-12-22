# `scipy.stats.zipf`

[All topics](../README.md) · [`scipy.stats.zipf`](../reference/stats.md#stats-zipf) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.zipf(a, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-zipf-rvs"></a>[`scipy.stats.zipf.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-zipf-pmf"></a>[`scipy.stats.zipf.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-zipf-logpmf"></a>[`scipy.stats.zipf.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-zipf-cdf"></a>[`scipy.stats.zipf.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-zipf-logcdf"></a>[`scipy.stats.zipf.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-zipf-sf"></a>[`scipy.stats.zipf.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-zipf-logsf"></a>[`scipy.stats.zipf.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-zipf-ppf"></a>[`scipy.stats.zipf.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-zipf-isf"></a>[`scipy.stats.zipf.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-zipf-stats"></a>[`scipy.stats.zipf.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-zipf-entropy"></a>[`scipy.stats.zipf.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-zipf-expect"></a>[`scipy.stats.zipf.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-zipf-median"></a>[`scipy.stats.zipf.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-zipf-mean"></a>[`scipy.stats.zipf.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-zipf-var"></a>[`scipy.stats.zipf.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-zipf-std"></a>[`scipy.stats.zipf.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-zipf-interval"></a>[`scipy.stats.zipf.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipf.html#scipy.stats.zipf) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-zipf-freeze"></a>[`scipy.stats.zipf.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-zipf-generic-moment"></a>[`scipy.stats.zipf.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-zipf-moment"></a>[`scipy.stats.zipf.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-zipf-nnlf"></a>[`scipy.stats.zipf.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-zipf-support"></a>[`scipy.stats.zipf.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-zipf-vecentropy"></a>[`scipy.stats.zipf.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-zipf-a"></a>[`scipy.stats.zipf.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-zipf-b"></a>[`scipy.stats.zipf.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-zipf-badvalue"></a>[`scipy.stats.zipf.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-zipf-inc"></a>[`scipy.stats.zipf.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-zipf-moment-tol"></a>[`scipy.stats.zipf.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-zipf-name"></a>[`scipy.stats.zipf.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-zipf-numargs"></a>[`scipy.stats.zipf.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-zipf-random-state"></a>[`scipy.stats.zipf.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-zipf-shapes"></a>[`scipy.stats.zipf.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-zipf-call"></a>[`scipy.stats.zipf.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-zipf-getstate"></a>[`scipy.stats.zipf.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-zipf-init"></a>[`scipy.stats.zipf.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-zipf-new"></a>[`scipy.stats.zipf.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-zipf-setstate"></a>[`scipy.stats.zipf.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-zipf-result"></a>`scipy.stats.zipf()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-zipf-result-cdf"></a>[`scipy.stats.zipf().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-zipf-result-entropy"></a>[`scipy.stats.zipf().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-zipf-result-expect"></a>[`scipy.stats.zipf().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-zipf-result-interval"></a>[`scipy.stats.zipf().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-zipf-result-isf"></a>[`scipy.stats.zipf().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-zipf-result-logcdf"></a>[`scipy.stats.zipf().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-zipf-result-logpmf"></a>[`scipy.stats.zipf().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-zipf-result-logsf"></a>[`scipy.stats.zipf().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-zipf-result-mean"></a>[`scipy.stats.zipf().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-zipf-result-median"></a>[`scipy.stats.zipf().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-zipf-result-moment"></a>[`scipy.stats.zipf().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-zipf-result-pmf"></a>[`scipy.stats.zipf().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-zipf-result-ppf"></a>[`scipy.stats.zipf().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-zipf-result-rvs"></a>[`scipy.stats.zipf().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-zipf-result-sf"></a>[`scipy.stats.zipf().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-zipf-result-stats"></a>[`scipy.stats.zipf().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-zipf-result-std"></a>[`scipy.stats.zipf().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-zipf-result-support"></a>[`scipy.stats.zipf().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-zipf-result-var"></a>[`scipy.stats.zipf().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-zipf-result-a"></a>`scipy.stats.zipf().a`
- [ ] <a id="stats-zipf-result-args"></a>[`scipy.stats.zipf().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-zipf-result-b"></a>`scipy.stats.zipf().b`
- [ ] <a id="stats-zipf-result-dist"></a>[`scipy.stats.zipf().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-zipf-result-kwds"></a>[`scipy.stats.zipf().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-zipf-result-random-state"></a>[`scipy.stats.zipf().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-zipf-result-class-getitem"></a>[`scipy.stats.zipf().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-zipf-result-init"></a>[`scipy.stats.zipf().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
