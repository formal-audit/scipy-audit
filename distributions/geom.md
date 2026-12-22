# `scipy.stats.geom`

[All topics](../README.md) · [`scipy.stats.geom`](../reference/stats.md#stats-geom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.geom(p, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-geom-rvs"></a>[`scipy.stats.geom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-geom-pmf"></a>[`scipy.stats.geom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-geom-logpmf"></a>[`scipy.stats.geom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-geom-cdf"></a>[`scipy.stats.geom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-geom-logcdf"></a>[`scipy.stats.geom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-geom-sf"></a>[`scipy.stats.geom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-geom-logsf"></a>[`scipy.stats.geom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-geom-ppf"></a>[`scipy.stats.geom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-geom-isf"></a>[`scipy.stats.geom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-geom-stats"></a>[`scipy.stats.geom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-geom-entropy"></a>[`scipy.stats.geom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-geom-expect"></a>[`scipy.stats.geom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-geom-median"></a>[`scipy.stats.geom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-geom-mean"></a>[`scipy.stats.geom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-geom-var"></a>[`scipy.stats.geom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-geom-std"></a>[`scipy.stats.geom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-geom-interval"></a>[`scipy.stats.geom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geom.html#scipy.stats.geom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-geom-freeze"></a>[`scipy.stats.geom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-geom-generic-moment"></a>[`scipy.stats.geom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-geom-moment"></a>[`scipy.stats.geom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-geom-nnlf"></a>[`scipy.stats.geom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-geom-support"></a>[`scipy.stats.geom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-geom-vecentropy"></a>[`scipy.stats.geom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-geom-a"></a>[`scipy.stats.geom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-geom-b"></a>[`scipy.stats.geom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-geom-badvalue"></a>[`scipy.stats.geom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-geom-inc"></a>[`scipy.stats.geom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-geom-moment-tol"></a>[`scipy.stats.geom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-geom-name"></a>[`scipy.stats.geom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-geom-numargs"></a>[`scipy.stats.geom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-geom-random-state"></a>[`scipy.stats.geom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-geom-shapes"></a>[`scipy.stats.geom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-geom-call"></a>[`scipy.stats.geom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-geom-getstate"></a>[`scipy.stats.geom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-geom-init"></a>[`scipy.stats.geom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-geom-new"></a>[`scipy.stats.geom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-geom-setstate"></a>[`scipy.stats.geom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-geom-result"></a>`scipy.stats.geom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-geom-result-cdf"></a>[`scipy.stats.geom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-geom-result-entropy"></a>[`scipy.stats.geom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-geom-result-expect"></a>[`scipy.stats.geom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-geom-result-interval"></a>[`scipy.stats.geom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-geom-result-isf"></a>[`scipy.stats.geom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-geom-result-logcdf"></a>[`scipy.stats.geom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-geom-result-logpmf"></a>[`scipy.stats.geom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-geom-result-logsf"></a>[`scipy.stats.geom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-geom-result-mean"></a>[`scipy.stats.geom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-geom-result-median"></a>[`scipy.stats.geom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-geom-result-moment"></a>[`scipy.stats.geom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-geom-result-pmf"></a>[`scipy.stats.geom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-geom-result-ppf"></a>[`scipy.stats.geom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-geom-result-rvs"></a>[`scipy.stats.geom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-geom-result-sf"></a>[`scipy.stats.geom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-geom-result-stats"></a>[`scipy.stats.geom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-geom-result-std"></a>[`scipy.stats.geom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-geom-result-support"></a>[`scipy.stats.geom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-geom-result-var"></a>[`scipy.stats.geom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-geom-result-a"></a>`scipy.stats.geom().a`
- [ ] <a id="stats-geom-result-args"></a>[`scipy.stats.geom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-geom-result-b"></a>`scipy.stats.geom().b`
- [ ] <a id="stats-geom-result-dist"></a>[`scipy.stats.geom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-geom-result-kwds"></a>[`scipy.stats.geom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-geom-result-random-state"></a>[`scipy.stats.geom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-geom-result-class-getitem"></a>[`scipy.stats.geom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-geom-result-init"></a>[`scipy.stats.geom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
