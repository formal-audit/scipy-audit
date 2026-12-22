# `scipy.stats.dlaplace`

[All topics](../README.md) · [`scipy.stats.dlaplace`](../reference/stats.md#stats-dlaplace) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.dlaplace(a, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-dlaplace-rvs"></a>[`scipy.stats.dlaplace.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-dlaplace-pmf"></a>[`scipy.stats.dlaplace.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-dlaplace-logpmf"></a>[`scipy.stats.dlaplace.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-dlaplace-cdf"></a>[`scipy.stats.dlaplace.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-dlaplace-logcdf"></a>[`scipy.stats.dlaplace.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-dlaplace-sf"></a>[`scipy.stats.dlaplace.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-dlaplace-logsf"></a>[`scipy.stats.dlaplace.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-dlaplace-ppf"></a>[`scipy.stats.dlaplace.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-dlaplace-isf"></a>[`scipy.stats.dlaplace.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-dlaplace-stats"></a>[`scipy.stats.dlaplace.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-dlaplace-entropy"></a>[`scipy.stats.dlaplace.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-dlaplace-expect"></a>[`scipy.stats.dlaplace.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-dlaplace-median"></a>[`scipy.stats.dlaplace.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-dlaplace-mean"></a>[`scipy.stats.dlaplace.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-dlaplace-var"></a>[`scipy.stats.dlaplace.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-dlaplace-std"></a>[`scipy.stats.dlaplace.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-dlaplace-interval"></a>[`scipy.stats.dlaplace.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dlaplace.html#scipy.stats.dlaplace) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-dlaplace-freeze"></a>[`scipy.stats.dlaplace.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-dlaplace-generic-moment"></a>[`scipy.stats.dlaplace.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-dlaplace-moment"></a>[`scipy.stats.dlaplace.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-dlaplace-nnlf"></a>[`scipy.stats.dlaplace.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-dlaplace-support"></a>[`scipy.stats.dlaplace.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-dlaplace-vecentropy"></a>[`scipy.stats.dlaplace.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-dlaplace-a"></a>[`scipy.stats.dlaplace.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-dlaplace-b"></a>[`scipy.stats.dlaplace.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-dlaplace-badvalue"></a>[`scipy.stats.dlaplace.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-dlaplace-inc"></a>[`scipy.stats.dlaplace.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-dlaplace-moment-tol"></a>[`scipy.stats.dlaplace.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-dlaplace-name"></a>[`scipy.stats.dlaplace.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-dlaplace-numargs"></a>[`scipy.stats.dlaplace.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-dlaplace-random-state"></a>[`scipy.stats.dlaplace.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-dlaplace-shapes"></a>[`scipy.stats.dlaplace.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-dlaplace-call"></a>[`scipy.stats.dlaplace.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-dlaplace-getstate"></a>[`scipy.stats.dlaplace.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-dlaplace-init"></a>[`scipy.stats.dlaplace.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-dlaplace-new"></a>[`scipy.stats.dlaplace.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-dlaplace-setstate"></a>[`scipy.stats.dlaplace.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-dlaplace-result"></a>`scipy.stats.dlaplace()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-dlaplace-result-cdf"></a>[`scipy.stats.dlaplace().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-dlaplace-result-entropy"></a>[`scipy.stats.dlaplace().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-dlaplace-result-expect"></a>[`scipy.stats.dlaplace().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-dlaplace-result-interval"></a>[`scipy.stats.dlaplace().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-dlaplace-result-isf"></a>[`scipy.stats.dlaplace().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-dlaplace-result-logcdf"></a>[`scipy.stats.dlaplace().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-dlaplace-result-logpmf"></a>[`scipy.stats.dlaplace().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-dlaplace-result-logsf"></a>[`scipy.stats.dlaplace().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-dlaplace-result-mean"></a>[`scipy.stats.dlaplace().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-dlaplace-result-median"></a>[`scipy.stats.dlaplace().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-dlaplace-result-moment"></a>[`scipy.stats.dlaplace().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-dlaplace-result-pmf"></a>[`scipy.stats.dlaplace().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-dlaplace-result-ppf"></a>[`scipy.stats.dlaplace().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-dlaplace-result-rvs"></a>[`scipy.stats.dlaplace().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-dlaplace-result-sf"></a>[`scipy.stats.dlaplace().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-dlaplace-result-stats"></a>[`scipy.stats.dlaplace().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-dlaplace-result-std"></a>[`scipy.stats.dlaplace().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-dlaplace-result-support"></a>[`scipy.stats.dlaplace().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-dlaplace-result-var"></a>[`scipy.stats.dlaplace().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-dlaplace-result-a"></a>`scipy.stats.dlaplace().a`
- [ ] <a id="stats-dlaplace-result-args"></a>[`scipy.stats.dlaplace().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-dlaplace-result-b"></a>`scipy.stats.dlaplace().b`
- [ ] <a id="stats-dlaplace-result-dist"></a>[`scipy.stats.dlaplace().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-dlaplace-result-kwds"></a>[`scipy.stats.dlaplace().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-dlaplace-result-random-state"></a>[`scipy.stats.dlaplace().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-dlaplace-result-class-getitem"></a>[`scipy.stats.dlaplace().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-dlaplace-result-init"></a>[`scipy.stats.dlaplace().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
