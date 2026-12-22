# `scipy.stats.boltzmann`

[All topics](../README.md) · [`scipy.stats.boltzmann`](../reference/stats.md#stats-boltzmann) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.boltzmann(lambda_, N, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-boltzmann-rvs"></a>[`scipy.stats.boltzmann.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-boltzmann-pmf"></a>[`scipy.stats.boltzmann.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-boltzmann-logpmf"></a>[`scipy.stats.boltzmann.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-boltzmann-cdf"></a>[`scipy.stats.boltzmann.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-boltzmann-logcdf"></a>[`scipy.stats.boltzmann.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-boltzmann-sf"></a>[`scipy.stats.boltzmann.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-boltzmann-logsf"></a>[`scipy.stats.boltzmann.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-boltzmann-ppf"></a>[`scipy.stats.boltzmann.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-boltzmann-isf"></a>[`scipy.stats.boltzmann.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-boltzmann-stats"></a>[`scipy.stats.boltzmann.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-boltzmann-entropy"></a>[`scipy.stats.boltzmann.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-boltzmann-expect"></a>[`scipy.stats.boltzmann.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-boltzmann-median"></a>[`scipy.stats.boltzmann.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-boltzmann-mean"></a>[`scipy.stats.boltzmann.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-boltzmann-var"></a>[`scipy.stats.boltzmann.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-boltzmann-std"></a>[`scipy.stats.boltzmann.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-boltzmann-interval"></a>[`scipy.stats.boltzmann.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boltzmann.html#scipy.stats.boltzmann) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-boltzmann-freeze"></a>[`scipy.stats.boltzmann.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-boltzmann-generic-moment"></a>[`scipy.stats.boltzmann.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-boltzmann-moment"></a>[`scipy.stats.boltzmann.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-boltzmann-nnlf"></a>[`scipy.stats.boltzmann.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-boltzmann-support"></a>[`scipy.stats.boltzmann.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-boltzmann-vecentropy"></a>[`scipy.stats.boltzmann.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-boltzmann-a"></a>[`scipy.stats.boltzmann.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-boltzmann-b"></a>[`scipy.stats.boltzmann.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-boltzmann-badvalue"></a>[`scipy.stats.boltzmann.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-boltzmann-inc"></a>[`scipy.stats.boltzmann.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-boltzmann-moment-tol"></a>[`scipy.stats.boltzmann.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-boltzmann-name"></a>[`scipy.stats.boltzmann.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-boltzmann-numargs"></a>[`scipy.stats.boltzmann.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-boltzmann-random-state"></a>[`scipy.stats.boltzmann.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-boltzmann-shapes"></a>[`scipy.stats.boltzmann.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-boltzmann-call"></a>[`scipy.stats.boltzmann.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-boltzmann-getstate"></a>[`scipy.stats.boltzmann.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-boltzmann-init"></a>[`scipy.stats.boltzmann.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-boltzmann-new"></a>[`scipy.stats.boltzmann.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-boltzmann-setstate"></a>[`scipy.stats.boltzmann.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-boltzmann-result"></a>`scipy.stats.boltzmann()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-boltzmann-result-cdf"></a>[`scipy.stats.boltzmann().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-boltzmann-result-entropy"></a>[`scipy.stats.boltzmann().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-boltzmann-result-expect"></a>[`scipy.stats.boltzmann().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-boltzmann-result-interval"></a>[`scipy.stats.boltzmann().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-boltzmann-result-isf"></a>[`scipy.stats.boltzmann().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-boltzmann-result-logcdf"></a>[`scipy.stats.boltzmann().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-boltzmann-result-logpmf"></a>[`scipy.stats.boltzmann().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-boltzmann-result-logsf"></a>[`scipy.stats.boltzmann().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-boltzmann-result-mean"></a>[`scipy.stats.boltzmann().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-boltzmann-result-median"></a>[`scipy.stats.boltzmann().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-boltzmann-result-moment"></a>[`scipy.stats.boltzmann().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-boltzmann-result-pmf"></a>[`scipy.stats.boltzmann().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-boltzmann-result-ppf"></a>[`scipy.stats.boltzmann().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-boltzmann-result-rvs"></a>[`scipy.stats.boltzmann().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-boltzmann-result-sf"></a>[`scipy.stats.boltzmann().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-boltzmann-result-stats"></a>[`scipy.stats.boltzmann().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-boltzmann-result-std"></a>[`scipy.stats.boltzmann().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-boltzmann-result-support"></a>[`scipy.stats.boltzmann().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-boltzmann-result-var"></a>[`scipy.stats.boltzmann().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-boltzmann-result-a"></a>`scipy.stats.boltzmann().a`
- [ ] <a id="stats-boltzmann-result-args"></a>[`scipy.stats.boltzmann().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-boltzmann-result-b"></a>`scipy.stats.boltzmann().b`
- [ ] <a id="stats-boltzmann-result-dist"></a>[`scipy.stats.boltzmann().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-boltzmann-result-kwds"></a>[`scipy.stats.boltzmann().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-boltzmann-result-random-state"></a>[`scipy.stats.boltzmann().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-boltzmann-result-class-getitem"></a>[`scipy.stats.boltzmann().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-boltzmann-result-init"></a>[`scipy.stats.boltzmann().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
