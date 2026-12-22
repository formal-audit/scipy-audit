# `scipy.stats.nhypergeom`

[All topics](../README.md) · [`scipy.stats.nhypergeom`](../reference/stats.md#stats-nhypergeom) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.nhypergeom(M, n, r, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-nhypergeom-rvs"></a>[`scipy.stats.nhypergeom.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nhypergeom-pmf"></a>[`scipy.stats.nhypergeom.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nhypergeom-logpmf"></a>[`scipy.stats.nhypergeom.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nhypergeom-cdf"></a>[`scipy.stats.nhypergeom.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nhypergeom-logcdf"></a>[`scipy.stats.nhypergeom.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nhypergeom-sf"></a>[`scipy.stats.nhypergeom.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nhypergeom-logsf"></a>[`scipy.stats.nhypergeom.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nhypergeom-ppf"></a>[`scipy.stats.nhypergeom.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nhypergeom-isf"></a>[`scipy.stats.nhypergeom.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nhypergeom-stats"></a>[`scipy.stats.nhypergeom.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nhypergeom-entropy"></a>[`scipy.stats.nhypergeom.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nhypergeom-expect"></a>[`scipy.stats.nhypergeom.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nhypergeom-median"></a>[`scipy.stats.nhypergeom.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nhypergeom-mean"></a>[`scipy.stats.nhypergeom.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nhypergeom-var"></a>[`scipy.stats.nhypergeom.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-nhypergeom-std"></a>[`scipy.stats.nhypergeom.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nhypergeom-interval"></a>[`scipy.stats.nhypergeom.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nhypergeom.html#scipy.stats.nhypergeom) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-nhypergeom-freeze"></a>[`scipy.stats.nhypergeom.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-nhypergeom-generic-moment"></a>[`scipy.stats.nhypergeom.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-nhypergeom-moment"></a>[`scipy.stats.nhypergeom.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nhypergeom-nnlf"></a>[`scipy.stats.nhypergeom.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-nhypergeom-support"></a>[`scipy.stats.nhypergeom.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nhypergeom-vecentropy"></a>[`scipy.stats.nhypergeom.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-nhypergeom-a"></a>[`scipy.stats.nhypergeom.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-nhypergeom-b"></a>[`scipy.stats.nhypergeom.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-nhypergeom-badvalue"></a>[`scipy.stats.nhypergeom.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-nhypergeom-inc"></a>[`scipy.stats.nhypergeom.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-nhypergeom-moment-tol"></a>[`scipy.stats.nhypergeom.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-nhypergeom-name"></a>[`scipy.stats.nhypergeom.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-nhypergeom-numargs"></a>[`scipy.stats.nhypergeom.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-nhypergeom-random-state"></a>[`scipy.stats.nhypergeom.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-nhypergeom-shapes"></a>[`scipy.stats.nhypergeom.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-nhypergeom-call"></a>[`scipy.stats.nhypergeom.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-nhypergeom-getstate"></a>[`scipy.stats.nhypergeom.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-nhypergeom-init"></a>[`scipy.stats.nhypergeom.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-nhypergeom-new"></a>[`scipy.stats.nhypergeom.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-nhypergeom-setstate"></a>[`scipy.stats.nhypergeom.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-nhypergeom-result"></a>`scipy.stats.nhypergeom()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-nhypergeom-result-cdf"></a>[`scipy.stats.nhypergeom().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nhypergeom-result-entropy"></a>[`scipy.stats.nhypergeom().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nhypergeom-result-expect"></a>[`scipy.stats.nhypergeom().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nhypergeom-result-interval"></a>[`scipy.stats.nhypergeom().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-nhypergeom-result-isf"></a>[`scipy.stats.nhypergeom().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nhypergeom-result-logcdf"></a>[`scipy.stats.nhypergeom().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nhypergeom-result-logpmf"></a>[`scipy.stats.nhypergeom().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nhypergeom-result-logsf"></a>[`scipy.stats.nhypergeom().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nhypergeom-result-mean"></a>[`scipy.stats.nhypergeom().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nhypergeom-result-median"></a>[`scipy.stats.nhypergeom().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nhypergeom-result-moment"></a>[`scipy.stats.nhypergeom().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nhypergeom-result-pmf"></a>[`scipy.stats.nhypergeom().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nhypergeom-result-ppf"></a>[`scipy.stats.nhypergeom().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nhypergeom-result-rvs"></a>[`scipy.stats.nhypergeom().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nhypergeom-result-sf"></a>[`scipy.stats.nhypergeom().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nhypergeom-result-stats"></a>[`scipy.stats.nhypergeom().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nhypergeom-result-std"></a>[`scipy.stats.nhypergeom().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nhypergeom-result-support"></a>[`scipy.stats.nhypergeom().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nhypergeom-result-var"></a>[`scipy.stats.nhypergeom().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-nhypergeom-result-a"></a>`scipy.stats.nhypergeom().a`
- [ ] <a id="stats-nhypergeom-result-args"></a>[`scipy.stats.nhypergeom().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-nhypergeom-result-b"></a>`scipy.stats.nhypergeom().b`
- [ ] <a id="stats-nhypergeom-result-dist"></a>[`scipy.stats.nhypergeom().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-nhypergeom-result-kwds"></a>[`scipy.stats.nhypergeom().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-nhypergeom-result-random-state"></a>[`scipy.stats.nhypergeom().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-nhypergeom-result-class-getitem"></a>[`scipy.stats.nhypergeom().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-nhypergeom-result-init"></a>[`scipy.stats.nhypergeom().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
