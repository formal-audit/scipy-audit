# `scipy.stats.bernoulli`

[All topics](../README.md) · [`scipy.stats.bernoulli`](../reference/stats.md#stats-bernoulli) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.bernoulli(p, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-bernoulli-rvs"></a>[`scipy.stats.bernoulli.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-bernoulli-pmf"></a>[`scipy.stats.bernoulli.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-bernoulli-logpmf"></a>[`scipy.stats.bernoulli.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-bernoulli-cdf"></a>[`scipy.stats.bernoulli.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-bernoulli-logcdf"></a>[`scipy.stats.bernoulli.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-bernoulli-sf"></a>[`scipy.stats.bernoulli.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-bernoulli-logsf"></a>[`scipy.stats.bernoulli.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-bernoulli-ppf"></a>[`scipy.stats.bernoulli.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-bernoulli-isf"></a>[`scipy.stats.bernoulli.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-bernoulli-stats"></a>[`scipy.stats.bernoulli.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-bernoulli-entropy"></a>[`scipy.stats.bernoulli.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-bernoulli-expect"></a>[`scipy.stats.bernoulli.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-bernoulli-median"></a>[`scipy.stats.bernoulli.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-bernoulli-mean"></a>[`scipy.stats.bernoulli.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-bernoulli-var"></a>[`scipy.stats.bernoulli.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-bernoulli-std"></a>[`scipy.stats.bernoulli.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-bernoulli-interval"></a>[`scipy.stats.bernoulli.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bernoulli.html#scipy.stats.bernoulli) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-bernoulli-freeze"></a>[`scipy.stats.bernoulli.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-bernoulli-generic-moment"></a>[`scipy.stats.bernoulli.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-bernoulli-moment"></a>[`scipy.stats.bernoulli.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-bernoulli-nnlf"></a>[`scipy.stats.bernoulli.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-bernoulli-support"></a>[`scipy.stats.bernoulli.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-bernoulli-vecentropy"></a>[`scipy.stats.bernoulli.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-bernoulli-a"></a>[`scipy.stats.bernoulli.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-bernoulli-b"></a>[`scipy.stats.bernoulli.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-bernoulli-badvalue"></a>[`scipy.stats.bernoulli.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-bernoulli-inc"></a>[`scipy.stats.bernoulli.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-bernoulli-moment-tol"></a>[`scipy.stats.bernoulli.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-bernoulli-name"></a>[`scipy.stats.bernoulli.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-bernoulli-numargs"></a>[`scipy.stats.bernoulli.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-bernoulli-random-state"></a>[`scipy.stats.bernoulli.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-bernoulli-shapes"></a>[`scipy.stats.bernoulli.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-bernoulli-call"></a>[`scipy.stats.bernoulli.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-bernoulli-getstate"></a>[`scipy.stats.bernoulli.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-bernoulli-init"></a>[`scipy.stats.bernoulli.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-bernoulli-new"></a>[`scipy.stats.bernoulli.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-bernoulli-setstate"></a>[`scipy.stats.bernoulli.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-bernoulli-result"></a>`scipy.stats.bernoulli()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-bernoulli-result-cdf"></a>[`scipy.stats.bernoulli().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-bernoulli-result-entropy"></a>[`scipy.stats.bernoulli().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-bernoulli-result-expect"></a>[`scipy.stats.bernoulli().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-bernoulli-result-interval"></a>[`scipy.stats.bernoulli().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-bernoulli-result-isf"></a>[`scipy.stats.bernoulli().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-bernoulli-result-logcdf"></a>[`scipy.stats.bernoulli().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-bernoulli-result-logpmf"></a>[`scipy.stats.bernoulli().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-bernoulli-result-logsf"></a>[`scipy.stats.bernoulli().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-bernoulli-result-mean"></a>[`scipy.stats.bernoulli().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-bernoulli-result-median"></a>[`scipy.stats.bernoulli().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-bernoulli-result-moment"></a>[`scipy.stats.bernoulli().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-bernoulli-result-pmf"></a>[`scipy.stats.bernoulli().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-bernoulli-result-ppf"></a>[`scipy.stats.bernoulli().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-bernoulli-result-rvs"></a>[`scipy.stats.bernoulli().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-bernoulli-result-sf"></a>[`scipy.stats.bernoulli().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-bernoulli-result-stats"></a>[`scipy.stats.bernoulli().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-bernoulli-result-std"></a>[`scipy.stats.bernoulli().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-bernoulli-result-support"></a>[`scipy.stats.bernoulli().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-bernoulli-result-var"></a>[`scipy.stats.bernoulli().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-bernoulli-result-a"></a>`scipy.stats.bernoulli().a`
- [ ] <a id="stats-bernoulli-result-args"></a>[`scipy.stats.bernoulli().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-bernoulli-result-b"></a>`scipy.stats.bernoulli().b`
- [ ] <a id="stats-bernoulli-result-dist"></a>[`scipy.stats.bernoulli().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-bernoulli-result-kwds"></a>[`scipy.stats.bernoulli().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-bernoulli-result-random-state"></a>[`scipy.stats.bernoulli().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-bernoulli-result-class-getitem"></a>[`scipy.stats.bernoulli().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-bernoulli-result-init"></a>[`scipy.stats.bernoulli().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
