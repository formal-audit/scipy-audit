# `scipy.stats.powernorm`

[All topics](../README.md) · [`scipy.stats.powernorm`](../reference/stats.md#stats-powernorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.powernorm(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-powernorm-rvs"></a>[`scipy.stats.powernorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-powernorm-pdf"></a>[`scipy.stats.powernorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-powernorm-logpdf"></a>[`scipy.stats.powernorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-powernorm-cdf"></a>[`scipy.stats.powernorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-powernorm-logcdf"></a>[`scipy.stats.powernorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-powernorm-sf"></a>[`scipy.stats.powernorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-powernorm-logsf"></a>[`scipy.stats.powernorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-powernorm-ppf"></a>[`scipy.stats.powernorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-powernorm-isf"></a>[`scipy.stats.powernorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-powernorm-moment"></a>[`scipy.stats.powernorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-powernorm-stats"></a>[`scipy.stats.powernorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-powernorm-entropy"></a>[`scipy.stats.powernorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-powernorm-fit"></a>[`scipy.stats.powernorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-powernorm-expect"></a>[`scipy.stats.powernorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-powernorm-median"></a>[`scipy.stats.powernorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-powernorm-mean"></a>[`scipy.stats.powernorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-powernorm-var"></a>[`scipy.stats.powernorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-powernorm-std"></a>[`scipy.stats.powernorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-powernorm-interval"></a>[`scipy.stats.powernorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powernorm.html#scipy.stats.powernorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-powernorm-fit-loc-scale"></a>[`scipy.stats.powernorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-powernorm-freeze"></a>[`scipy.stats.powernorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-powernorm-generic-moment"></a>[`scipy.stats.powernorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-powernorm-nnlf"></a>[`scipy.stats.powernorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-powernorm-support"></a>[`scipy.stats.powernorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-powernorm-vecentropy"></a>[`scipy.stats.powernorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-powernorm-a"></a>[`scipy.stats.powernorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-powernorm-b"></a>[`scipy.stats.powernorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-powernorm-badvalue"></a>[`scipy.stats.powernorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-powernorm-moment-type"></a>[`scipy.stats.powernorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-powernorm-name"></a>[`scipy.stats.powernorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-powernorm-numargs"></a>[`scipy.stats.powernorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-powernorm-random-state"></a>[`scipy.stats.powernorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-powernorm-shapes"></a>[`scipy.stats.powernorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-powernorm-xtol"></a>[`scipy.stats.powernorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-powernorm-call"></a>[`scipy.stats.powernorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-powernorm-getstate"></a>[`scipy.stats.powernorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-powernorm-init"></a>[`scipy.stats.powernorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-powernorm-setstate"></a>[`scipy.stats.powernorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-powernorm-result"></a>`scipy.stats.powernorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-powernorm-result-cdf"></a>[`scipy.stats.powernorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-powernorm-result-entropy"></a>[`scipy.stats.powernorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-powernorm-result-expect"></a>[`scipy.stats.powernorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-powernorm-result-interval"></a>[`scipy.stats.powernorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-powernorm-result-isf"></a>[`scipy.stats.powernorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-powernorm-result-logcdf"></a>[`scipy.stats.powernorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-powernorm-result-logpdf"></a>[`scipy.stats.powernorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-powernorm-result-logsf"></a>[`scipy.stats.powernorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-powernorm-result-mean"></a>[`scipy.stats.powernorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-powernorm-result-median"></a>[`scipy.stats.powernorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-powernorm-result-moment"></a>[`scipy.stats.powernorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-powernorm-result-pdf"></a>[`scipy.stats.powernorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-powernorm-result-ppf"></a>[`scipy.stats.powernorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-powernorm-result-rvs"></a>[`scipy.stats.powernorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-powernorm-result-sf"></a>[`scipy.stats.powernorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-powernorm-result-stats"></a>[`scipy.stats.powernorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-powernorm-result-std"></a>[`scipy.stats.powernorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-powernorm-result-support"></a>[`scipy.stats.powernorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-powernorm-result-var"></a>[`scipy.stats.powernorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-powernorm-result-a"></a>`scipy.stats.powernorm().a`
- [ ] <a id="stats-powernorm-result-args"></a>[`scipy.stats.powernorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-powernorm-result-b"></a>`scipy.stats.powernorm().b`
- [ ] <a id="stats-powernorm-result-dist"></a>[`scipy.stats.powernorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-powernorm-result-kwds"></a>[`scipy.stats.powernorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-powernorm-result-random-state"></a>[`scipy.stats.powernorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-powernorm-result-class-getitem"></a>[`scipy.stats.powernorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-powernorm-result-init"></a>[`scipy.stats.powernorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
