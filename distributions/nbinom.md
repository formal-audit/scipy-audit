# `scipy.stats.nbinom`

[All topics](../README.md) · [`scipy.stats.nbinom`](../reference/stats.md#stats-nbinom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.nbinom(n, p, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-nbinom-rvs"></a>[`scipy.stats.nbinom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nbinom-pmf"></a>[`scipy.stats.nbinom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nbinom-logpmf"></a>[`scipy.stats.nbinom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nbinom-cdf"></a>[`scipy.stats.nbinom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nbinom-logcdf"></a>[`scipy.stats.nbinom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nbinom-sf"></a>[`scipy.stats.nbinom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nbinom-logsf"></a>[`scipy.stats.nbinom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nbinom-ppf"></a>[`scipy.stats.nbinom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nbinom-isf"></a>[`scipy.stats.nbinom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nbinom-stats"></a>[`scipy.stats.nbinom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nbinom-entropy"></a>[`scipy.stats.nbinom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nbinom-expect"></a>[`scipy.stats.nbinom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nbinom-median"></a>[`scipy.stats.nbinom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nbinom-mean"></a>[`scipy.stats.nbinom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nbinom-var"></a>[`scipy.stats.nbinom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-nbinom-std"></a>[`scipy.stats.nbinom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nbinom-interval"></a>[`scipy.stats.nbinom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nbinom.html#scipy.stats.nbinom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-nbinom-freeze"></a>[`scipy.stats.nbinom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-nbinom-generic-moment"></a>[`scipy.stats.nbinom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-nbinom-moment"></a>[`scipy.stats.nbinom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nbinom-nnlf"></a>[`scipy.stats.nbinom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-nbinom-support"></a>[`scipy.stats.nbinom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nbinom-vecentropy"></a>[`scipy.stats.nbinom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-nbinom-a"></a>[`scipy.stats.nbinom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-nbinom-b"></a>[`scipy.stats.nbinom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-nbinom-badvalue"></a>[`scipy.stats.nbinom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-nbinom-inc"></a>[`scipy.stats.nbinom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-nbinom-moment-tol"></a>[`scipy.stats.nbinom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-nbinom-name"></a>[`scipy.stats.nbinom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-nbinom-numargs"></a>[`scipy.stats.nbinom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-nbinom-random-state"></a>[`scipy.stats.nbinom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-nbinom-shapes"></a>[`scipy.stats.nbinom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-nbinom-call"></a>[`scipy.stats.nbinom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-nbinom-getstate"></a>[`scipy.stats.nbinom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-nbinom-init"></a>[`scipy.stats.nbinom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-nbinom-new"></a>[`scipy.stats.nbinom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-nbinom-setstate"></a>[`scipy.stats.nbinom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-nbinom-result"></a>`scipy.stats.nbinom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-nbinom-result-cdf"></a>[`scipy.stats.nbinom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nbinom-result-entropy"></a>[`scipy.stats.nbinom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nbinom-result-expect"></a>[`scipy.stats.nbinom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nbinom-result-interval"></a>[`scipy.stats.nbinom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-nbinom-result-isf"></a>[`scipy.stats.nbinom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nbinom-result-logcdf"></a>[`scipy.stats.nbinom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nbinom-result-logpmf"></a>[`scipy.stats.nbinom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nbinom-result-logsf"></a>[`scipy.stats.nbinom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nbinom-result-mean"></a>[`scipy.stats.nbinom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nbinom-result-median"></a>[`scipy.stats.nbinom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nbinom-result-moment"></a>[`scipy.stats.nbinom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nbinom-result-pmf"></a>[`scipy.stats.nbinom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nbinom-result-ppf"></a>[`scipy.stats.nbinom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nbinom-result-rvs"></a>[`scipy.stats.nbinom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nbinom-result-sf"></a>[`scipy.stats.nbinom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nbinom-result-stats"></a>[`scipy.stats.nbinom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nbinom-result-std"></a>[`scipy.stats.nbinom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nbinom-result-support"></a>[`scipy.stats.nbinom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nbinom-result-var"></a>[`scipy.stats.nbinom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-nbinom-result-a"></a>`scipy.stats.nbinom().a`
- [ ] <a id="stats-nbinom-result-args"></a>[`scipy.stats.nbinom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-nbinom-result-b"></a>`scipy.stats.nbinom().b`
- [ ] <a id="stats-nbinom-result-dist"></a>[`scipy.stats.nbinom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-nbinom-result-kwds"></a>[`scipy.stats.nbinom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-nbinom-result-random-state"></a>[`scipy.stats.nbinom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-nbinom-result-class-getitem"></a>[`scipy.stats.nbinom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-nbinom-result-init"></a>[`scipy.stats.nbinom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
