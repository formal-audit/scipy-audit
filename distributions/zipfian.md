# `scipy.stats.zipfian`

[All topics](../README.md) · [`scipy.stats.zipfian`](../reference/stats.md#stats-zipfian) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.zipfian(a, n, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-zipfian-rvs"></a>[`scipy.stats.zipfian.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-zipfian-pmf"></a>[`scipy.stats.zipfian.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-zipfian-logpmf"></a>[`scipy.stats.zipfian.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-zipfian-cdf"></a>[`scipy.stats.zipfian.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-zipfian-logcdf"></a>[`scipy.stats.zipfian.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-zipfian-sf"></a>[`scipy.stats.zipfian.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-zipfian-logsf"></a>[`scipy.stats.zipfian.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-zipfian-ppf"></a>[`scipy.stats.zipfian.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-zipfian-isf"></a>[`scipy.stats.zipfian.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-zipfian-stats"></a>[`scipy.stats.zipfian.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-zipfian-entropy"></a>[`scipy.stats.zipfian.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-zipfian-expect"></a>[`scipy.stats.zipfian.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-zipfian-median"></a>[`scipy.stats.zipfian.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-zipfian-mean"></a>[`scipy.stats.zipfian.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-zipfian-var"></a>[`scipy.stats.zipfian.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-zipfian-std"></a>[`scipy.stats.zipfian.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-zipfian-interval"></a>[`scipy.stats.zipfian.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.zipfian.html#scipy.stats.zipfian) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-zipfian-freeze"></a>[`scipy.stats.zipfian.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-zipfian-generic-moment"></a>[`scipy.stats.zipfian.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-zipfian-moment"></a>[`scipy.stats.zipfian.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-zipfian-nnlf"></a>[`scipy.stats.zipfian.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-zipfian-support"></a>[`scipy.stats.zipfian.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-zipfian-vecentropy"></a>[`scipy.stats.zipfian.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-zipfian-a"></a>[`scipy.stats.zipfian.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-zipfian-b"></a>[`scipy.stats.zipfian.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-zipfian-badvalue"></a>[`scipy.stats.zipfian.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-zipfian-inc"></a>[`scipy.stats.zipfian.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-zipfian-moment-tol"></a>[`scipy.stats.zipfian.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-zipfian-name"></a>[`scipy.stats.zipfian.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-zipfian-numargs"></a>[`scipy.stats.zipfian.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-zipfian-random-state"></a>[`scipy.stats.zipfian.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-zipfian-shapes"></a>[`scipy.stats.zipfian.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-zipfian-call"></a>[`scipy.stats.zipfian.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-zipfian-getstate"></a>[`scipy.stats.zipfian.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-zipfian-init"></a>[`scipy.stats.zipfian.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-zipfian-new"></a>[`scipy.stats.zipfian.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-zipfian-setstate"></a>[`scipy.stats.zipfian.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-zipfian-result"></a>`scipy.stats.zipfian()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-zipfian-result-cdf"></a>[`scipy.stats.zipfian().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-zipfian-result-entropy"></a>[`scipy.stats.zipfian().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-zipfian-result-expect"></a>[`scipy.stats.zipfian().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-zipfian-result-interval"></a>[`scipy.stats.zipfian().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-zipfian-result-isf"></a>[`scipy.stats.zipfian().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-zipfian-result-logcdf"></a>[`scipy.stats.zipfian().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-zipfian-result-logpmf"></a>[`scipy.stats.zipfian().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-zipfian-result-logsf"></a>[`scipy.stats.zipfian().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-zipfian-result-mean"></a>[`scipy.stats.zipfian().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-zipfian-result-median"></a>[`scipy.stats.zipfian().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-zipfian-result-moment"></a>[`scipy.stats.zipfian().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-zipfian-result-pmf"></a>[`scipy.stats.zipfian().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-zipfian-result-ppf"></a>[`scipy.stats.zipfian().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-zipfian-result-rvs"></a>[`scipy.stats.zipfian().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-zipfian-result-sf"></a>[`scipy.stats.zipfian().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-zipfian-result-stats"></a>[`scipy.stats.zipfian().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-zipfian-result-std"></a>[`scipy.stats.zipfian().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-zipfian-result-support"></a>[`scipy.stats.zipfian().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-zipfian-result-var"></a>[`scipy.stats.zipfian().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-zipfian-result-a"></a>`scipy.stats.zipfian().a`
- [ ] <a id="stats-zipfian-result-args"></a>[`scipy.stats.zipfian().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-zipfian-result-b"></a>`scipy.stats.zipfian().b`
- [ ] <a id="stats-zipfian-result-dist"></a>[`scipy.stats.zipfian().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-zipfian-result-kwds"></a>[`scipy.stats.zipfian().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-zipfian-result-random-state"></a>[`scipy.stats.zipfian().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-zipfian-result-class-getitem"></a>[`scipy.stats.zipfian().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-zipfian-result-init"></a>[`scipy.stats.zipfian().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
