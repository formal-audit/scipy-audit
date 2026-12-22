# `scipy.stats.halfgennorm`

[All topics](../README.md) · [`scipy.stats.halfgennorm`](../reference/stats.md#stats-halfgennorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.halfgennorm(beta, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-halfgennorm-rvs"></a>[`scipy.stats.halfgennorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halfgennorm-pdf"></a>[`scipy.stats.halfgennorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halfgennorm-logpdf"></a>[`scipy.stats.halfgennorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halfgennorm-cdf"></a>[`scipy.stats.halfgennorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halfgennorm-logcdf"></a>[`scipy.stats.halfgennorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halfgennorm-sf"></a>[`scipy.stats.halfgennorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halfgennorm-logsf"></a>[`scipy.stats.halfgennorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halfgennorm-ppf"></a>[`scipy.stats.halfgennorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halfgennorm-isf"></a>[`scipy.stats.halfgennorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halfgennorm-moment"></a>[`scipy.stats.halfgennorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halfgennorm-stats"></a>[`scipy.stats.halfgennorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halfgennorm-entropy"></a>[`scipy.stats.halfgennorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halfgennorm-fit"></a>[`scipy.stats.halfgennorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-halfgennorm-expect"></a>[`scipy.stats.halfgennorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halfgennorm-median"></a>[`scipy.stats.halfgennorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halfgennorm-mean"></a>[`scipy.stats.halfgennorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halfgennorm-var"></a>[`scipy.stats.halfgennorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-halfgennorm-std"></a>[`scipy.stats.halfgennorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halfgennorm-interval"></a>[`scipy.stats.halfgennorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfgennorm.html#scipy.stats.halfgennorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-halfgennorm-fit-loc-scale"></a>[`scipy.stats.halfgennorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-halfgennorm-freeze"></a>[`scipy.stats.halfgennorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-halfgennorm-generic-moment"></a>[`scipy.stats.halfgennorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-halfgennorm-nnlf"></a>[`scipy.stats.halfgennorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-halfgennorm-support"></a>[`scipy.stats.halfgennorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halfgennorm-vecentropy"></a>[`scipy.stats.halfgennorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-halfgennorm-a"></a>[`scipy.stats.halfgennorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-halfgennorm-b"></a>[`scipy.stats.halfgennorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-halfgennorm-badvalue"></a>[`scipy.stats.halfgennorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-halfgennorm-moment-type"></a>[`scipy.stats.halfgennorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-halfgennorm-name"></a>[`scipy.stats.halfgennorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-halfgennorm-numargs"></a>[`scipy.stats.halfgennorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-halfgennorm-random-state"></a>[`scipy.stats.halfgennorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-halfgennorm-shapes"></a>[`scipy.stats.halfgennorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-halfgennorm-xtol"></a>[`scipy.stats.halfgennorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-halfgennorm-call"></a>[`scipy.stats.halfgennorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-halfgennorm-getstate"></a>[`scipy.stats.halfgennorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-halfgennorm-init"></a>[`scipy.stats.halfgennorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-halfgennorm-setstate"></a>[`scipy.stats.halfgennorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-halfgennorm-result"></a>`scipy.stats.halfgennorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-halfgennorm-result-cdf"></a>[`scipy.stats.halfgennorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halfgennorm-result-entropy"></a>[`scipy.stats.halfgennorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halfgennorm-result-expect"></a>[`scipy.stats.halfgennorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halfgennorm-result-interval"></a>[`scipy.stats.halfgennorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-halfgennorm-result-isf"></a>[`scipy.stats.halfgennorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halfgennorm-result-logcdf"></a>[`scipy.stats.halfgennorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halfgennorm-result-logpdf"></a>[`scipy.stats.halfgennorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halfgennorm-result-logsf"></a>[`scipy.stats.halfgennorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halfgennorm-result-mean"></a>[`scipy.stats.halfgennorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halfgennorm-result-median"></a>[`scipy.stats.halfgennorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halfgennorm-result-moment"></a>[`scipy.stats.halfgennorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halfgennorm-result-pdf"></a>[`scipy.stats.halfgennorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halfgennorm-result-ppf"></a>[`scipy.stats.halfgennorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halfgennorm-result-rvs"></a>[`scipy.stats.halfgennorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halfgennorm-result-sf"></a>[`scipy.stats.halfgennorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halfgennorm-result-stats"></a>[`scipy.stats.halfgennorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halfgennorm-result-std"></a>[`scipy.stats.halfgennorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halfgennorm-result-support"></a>[`scipy.stats.halfgennorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halfgennorm-result-var"></a>[`scipy.stats.halfgennorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-halfgennorm-result-a"></a>`scipy.stats.halfgennorm().a`
- [ ] <a id="stats-halfgennorm-result-args"></a>[`scipy.stats.halfgennorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-halfgennorm-result-b"></a>`scipy.stats.halfgennorm().b`
- [ ] <a id="stats-halfgennorm-result-dist"></a>[`scipy.stats.halfgennorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-halfgennorm-result-kwds"></a>[`scipy.stats.halfgennorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-halfgennorm-result-random-state"></a>[`scipy.stats.halfgennorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-halfgennorm-result-class-getitem"></a>[`scipy.stats.halfgennorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-halfgennorm-result-init"></a>[`scipy.stats.halfgennorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
