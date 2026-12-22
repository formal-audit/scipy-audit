# `scipy.stats.randint`

[All topics](../README.md) · [`scipy.stats.randint`](../reference/stats.md#stats-randint) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.randint(low, high, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-randint-rvs"></a>[`scipy.stats.randint.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-randint-pmf"></a>[`scipy.stats.randint.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-randint-logpmf"></a>[`scipy.stats.randint.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-randint-cdf"></a>[`scipy.stats.randint.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-randint-logcdf"></a>[`scipy.stats.randint.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-randint-sf"></a>[`scipy.stats.randint.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-randint-logsf"></a>[`scipy.stats.randint.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-randint-ppf"></a>[`scipy.stats.randint.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-randint-isf"></a>[`scipy.stats.randint.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-randint-stats"></a>[`scipy.stats.randint.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-randint-entropy"></a>[`scipy.stats.randint.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-randint-expect"></a>[`scipy.stats.randint.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-randint-median"></a>[`scipy.stats.randint.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-randint-mean"></a>[`scipy.stats.randint.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-randint-var"></a>[`scipy.stats.randint.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-randint-std"></a>[`scipy.stats.randint.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-randint-interval"></a>[`scipy.stats.randint.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.randint.html#scipy.stats.randint) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-randint-freeze"></a>[`scipy.stats.randint.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-randint-generic-moment"></a>[`scipy.stats.randint.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-randint-moment"></a>[`scipy.stats.randint.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-randint-nnlf"></a>[`scipy.stats.randint.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-randint-support"></a>[`scipy.stats.randint.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-randint-vecentropy"></a>[`scipy.stats.randint.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-randint-a"></a>[`scipy.stats.randint.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-randint-b"></a>[`scipy.stats.randint.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-randint-badvalue"></a>[`scipy.stats.randint.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-randint-inc"></a>[`scipy.stats.randint.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-randint-moment-tol"></a>[`scipy.stats.randint.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-randint-name"></a>[`scipy.stats.randint.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-randint-numargs"></a>[`scipy.stats.randint.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-randint-random-state"></a>[`scipy.stats.randint.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-randint-shapes"></a>[`scipy.stats.randint.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-randint-call"></a>[`scipy.stats.randint.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-randint-getstate"></a>[`scipy.stats.randint.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-randint-init"></a>[`scipy.stats.randint.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-randint-new"></a>[`scipy.stats.randint.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-randint-setstate"></a>[`scipy.stats.randint.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-randint-result"></a>`scipy.stats.randint()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-randint-result-cdf"></a>[`scipy.stats.randint().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-randint-result-entropy"></a>[`scipy.stats.randint().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-randint-result-expect"></a>[`scipy.stats.randint().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-randint-result-interval"></a>[`scipy.stats.randint().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-randint-result-isf"></a>[`scipy.stats.randint().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-randint-result-logcdf"></a>[`scipy.stats.randint().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-randint-result-logpmf"></a>[`scipy.stats.randint().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-randint-result-logsf"></a>[`scipy.stats.randint().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-randint-result-mean"></a>[`scipy.stats.randint().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-randint-result-median"></a>[`scipy.stats.randint().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-randint-result-moment"></a>[`scipy.stats.randint().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-randint-result-pmf"></a>[`scipy.stats.randint().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-randint-result-ppf"></a>[`scipy.stats.randint().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-randint-result-rvs"></a>[`scipy.stats.randint().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-randint-result-sf"></a>[`scipy.stats.randint().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-randint-result-stats"></a>[`scipy.stats.randint().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-randint-result-std"></a>[`scipy.stats.randint().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-randint-result-support"></a>[`scipy.stats.randint().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-randint-result-var"></a>[`scipy.stats.randint().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-randint-result-a"></a>`scipy.stats.randint().a`
- [ ] <a id="stats-randint-result-args"></a>[`scipy.stats.randint().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-randint-result-b"></a>`scipy.stats.randint().b`
- [ ] <a id="stats-randint-result-dist"></a>[`scipy.stats.randint().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-randint-result-kwds"></a>[`scipy.stats.randint().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-randint-result-random-state"></a>[`scipy.stats.randint().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-randint-result-class-getitem"></a>[`scipy.stats.randint().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-randint-result-init"></a>[`scipy.stats.randint().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
