# `scipy.stats.skewnorm`

[All topics](../README.md) · [`scipy.stats.skewnorm`](../reference/stats.md#stats-skewnorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.skewnorm(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-skewnorm-rvs"></a>[`scipy.stats.skewnorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-skewnorm-pdf"></a>[`scipy.stats.skewnorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-skewnorm-logpdf"></a>[`scipy.stats.skewnorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-skewnorm-cdf"></a>[`scipy.stats.skewnorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-skewnorm-logcdf"></a>[`scipy.stats.skewnorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-skewnorm-sf"></a>[`scipy.stats.skewnorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-skewnorm-logsf"></a>[`scipy.stats.skewnorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-skewnorm-ppf"></a>[`scipy.stats.skewnorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-skewnorm-isf"></a>[`scipy.stats.skewnorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-skewnorm-moment"></a>[`scipy.stats.skewnorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-skewnorm-stats"></a>[`scipy.stats.skewnorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-skewnorm-entropy"></a>[`scipy.stats.skewnorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-skewnorm-fit"></a>[`scipy.stats.skewnorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-skewnorm-expect"></a>[`scipy.stats.skewnorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-skewnorm-median"></a>[`scipy.stats.skewnorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-skewnorm-mean"></a>[`scipy.stats.skewnorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-skewnorm-var"></a>[`scipy.stats.skewnorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-skewnorm-std"></a>[`scipy.stats.skewnorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-skewnorm-interval"></a>[`scipy.stats.skewnorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewnorm.html#scipy.stats.skewnorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-skewnorm-fit-loc-scale"></a>[`scipy.stats.skewnorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-skewnorm-freeze"></a>[`scipy.stats.skewnorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-skewnorm-generic-moment"></a>[`scipy.stats.skewnorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-skewnorm-nnlf"></a>[`scipy.stats.skewnorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-skewnorm-support"></a>[`scipy.stats.skewnorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-skewnorm-vecentropy"></a>[`scipy.stats.skewnorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-skewnorm-a"></a>[`scipy.stats.skewnorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-skewnorm-b"></a>[`scipy.stats.skewnorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-skewnorm-badvalue"></a>[`scipy.stats.skewnorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-skewnorm-moment-type"></a>[`scipy.stats.skewnorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-skewnorm-name"></a>[`scipy.stats.skewnorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-skewnorm-numargs"></a>[`scipy.stats.skewnorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-skewnorm-random-state"></a>[`scipy.stats.skewnorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-skewnorm-shapes"></a>[`scipy.stats.skewnorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-skewnorm-xtol"></a>[`scipy.stats.skewnorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-skewnorm-call"></a>[`scipy.stats.skewnorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-skewnorm-getstate"></a>[`scipy.stats.skewnorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-skewnorm-init"></a>[`scipy.stats.skewnorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-skewnorm-setstate"></a>[`scipy.stats.skewnorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-skewnorm-result"></a>`scipy.stats.skewnorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-skewnorm-result-cdf"></a>[`scipy.stats.skewnorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-skewnorm-result-entropy"></a>[`scipy.stats.skewnorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-skewnorm-result-expect"></a>[`scipy.stats.skewnorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-skewnorm-result-interval"></a>[`scipy.stats.skewnorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-skewnorm-result-isf"></a>[`scipy.stats.skewnorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-skewnorm-result-logcdf"></a>[`scipy.stats.skewnorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-skewnorm-result-logpdf"></a>[`scipy.stats.skewnorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-skewnorm-result-logsf"></a>[`scipy.stats.skewnorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-skewnorm-result-mean"></a>[`scipy.stats.skewnorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-skewnorm-result-median"></a>[`scipy.stats.skewnorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-skewnorm-result-moment"></a>[`scipy.stats.skewnorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-skewnorm-result-pdf"></a>[`scipy.stats.skewnorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-skewnorm-result-ppf"></a>[`scipy.stats.skewnorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-skewnorm-result-rvs"></a>[`scipy.stats.skewnorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-skewnorm-result-sf"></a>[`scipy.stats.skewnorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-skewnorm-result-stats"></a>[`scipy.stats.skewnorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-skewnorm-result-std"></a>[`scipy.stats.skewnorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-skewnorm-result-support"></a>[`scipy.stats.skewnorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-skewnorm-result-var"></a>[`scipy.stats.skewnorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-skewnorm-result-a"></a>`scipy.stats.skewnorm().a`
- [ ] <a id="stats-skewnorm-result-args"></a>[`scipy.stats.skewnorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-skewnorm-result-b"></a>`scipy.stats.skewnorm().b`
- [ ] <a id="stats-skewnorm-result-dist"></a>[`scipy.stats.skewnorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-skewnorm-result-kwds"></a>[`scipy.stats.skewnorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-skewnorm-result-random-state"></a>[`scipy.stats.skewnorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-skewnorm-result-class-getitem"></a>[`scipy.stats.skewnorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-skewnorm-result-init"></a>[`scipy.stats.skewnorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
