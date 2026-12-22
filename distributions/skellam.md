# `scipy.stats.skellam`

[All topics](../README.md) · [`scipy.stats.skellam`](../reference/stats.md#stats-skellam) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.skellam(mu1, mu2, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-skellam-rvs"></a>[`scipy.stats.skellam.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-skellam-pmf"></a>[`scipy.stats.skellam.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-skellam-logpmf"></a>[`scipy.stats.skellam.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-skellam-cdf"></a>[`scipy.stats.skellam.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-skellam-logcdf"></a>[`scipy.stats.skellam.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-skellam-sf"></a>[`scipy.stats.skellam.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-skellam-logsf"></a>[`scipy.stats.skellam.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-skellam-ppf"></a>[`scipy.stats.skellam.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-skellam-isf"></a>[`scipy.stats.skellam.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-skellam-stats"></a>[`scipy.stats.skellam.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-skellam-entropy"></a>[`scipy.stats.skellam.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-skellam-expect"></a>[`scipy.stats.skellam.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-skellam-median"></a>[`scipy.stats.skellam.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-skellam-mean"></a>[`scipy.stats.skellam.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-skellam-var"></a>[`scipy.stats.skellam.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-skellam-std"></a>[`scipy.stats.skellam.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-skellam-interval"></a>[`scipy.stats.skellam.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skellam.html#scipy.stats.skellam) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-skellam-freeze"></a>[`scipy.stats.skellam.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-skellam-generic-moment"></a>[`scipy.stats.skellam.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-skellam-moment"></a>[`scipy.stats.skellam.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-skellam-nnlf"></a>[`scipy.stats.skellam.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-skellam-support"></a>[`scipy.stats.skellam.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-skellam-vecentropy"></a>[`scipy.stats.skellam.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-skellam-a"></a>[`scipy.stats.skellam.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-skellam-b"></a>[`scipy.stats.skellam.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-skellam-badvalue"></a>[`scipy.stats.skellam.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-skellam-inc"></a>[`scipy.stats.skellam.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-skellam-moment-tol"></a>[`scipy.stats.skellam.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-skellam-name"></a>[`scipy.stats.skellam.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-skellam-numargs"></a>[`scipy.stats.skellam.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-skellam-random-state"></a>[`scipy.stats.skellam.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-skellam-shapes"></a>[`scipy.stats.skellam.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-skellam-call"></a>[`scipy.stats.skellam.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-skellam-getstate"></a>[`scipy.stats.skellam.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-skellam-init"></a>[`scipy.stats.skellam.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-skellam-new"></a>[`scipy.stats.skellam.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-skellam-setstate"></a>[`scipy.stats.skellam.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-skellam-result"></a>`scipy.stats.skellam()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-skellam-result-cdf"></a>[`scipy.stats.skellam().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-skellam-result-entropy"></a>[`scipy.stats.skellam().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-skellam-result-expect"></a>[`scipy.stats.skellam().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-skellam-result-interval"></a>[`scipy.stats.skellam().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-skellam-result-isf"></a>[`scipy.stats.skellam().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-skellam-result-logcdf"></a>[`scipy.stats.skellam().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-skellam-result-logpmf"></a>[`scipy.stats.skellam().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-skellam-result-logsf"></a>[`scipy.stats.skellam().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-skellam-result-mean"></a>[`scipy.stats.skellam().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-skellam-result-median"></a>[`scipy.stats.skellam().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-skellam-result-moment"></a>[`scipy.stats.skellam().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-skellam-result-pmf"></a>[`scipy.stats.skellam().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-skellam-result-ppf"></a>[`scipy.stats.skellam().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-skellam-result-rvs"></a>[`scipy.stats.skellam().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-skellam-result-sf"></a>[`scipy.stats.skellam().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-skellam-result-stats"></a>[`scipy.stats.skellam().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-skellam-result-std"></a>[`scipy.stats.skellam().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-skellam-result-support"></a>[`scipy.stats.skellam().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-skellam-result-var"></a>[`scipy.stats.skellam().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-skellam-result-a"></a>`scipy.stats.skellam().a`
- [ ] <a id="stats-skellam-result-args"></a>[`scipy.stats.skellam().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-skellam-result-b"></a>`scipy.stats.skellam().b`
- [ ] <a id="stats-skellam-result-dist"></a>[`scipy.stats.skellam().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-skellam-result-kwds"></a>[`scipy.stats.skellam().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-skellam-result-random-state"></a>[`scipy.stats.skellam().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-skellam-result-class-getitem"></a>[`scipy.stats.skellam().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-skellam-result-init"></a>[`scipy.stats.skellam().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
