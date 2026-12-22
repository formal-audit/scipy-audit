# `scipy.stats.halfnorm`

[All topics](../README.md) · [`scipy.stats.halfnorm`](../reference/stats.md#stats-halfnorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.halfnorm(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-halfnorm-rvs"></a>[`scipy.stats.halfnorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halfnorm-pdf"></a>[`scipy.stats.halfnorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halfnorm-logpdf"></a>[`scipy.stats.halfnorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halfnorm-cdf"></a>[`scipy.stats.halfnorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halfnorm-logcdf"></a>[`scipy.stats.halfnorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halfnorm-sf"></a>[`scipy.stats.halfnorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halfnorm-logsf"></a>[`scipy.stats.halfnorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halfnorm-ppf"></a>[`scipy.stats.halfnorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halfnorm-isf"></a>[`scipy.stats.halfnorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halfnorm-moment"></a>[`scipy.stats.halfnorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halfnorm-stats"></a>[`scipy.stats.halfnorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halfnorm-entropy"></a>[`scipy.stats.halfnorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halfnorm-fit"></a>[`scipy.stats.halfnorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-halfnorm-expect"></a>[`scipy.stats.halfnorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halfnorm-median"></a>[`scipy.stats.halfnorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halfnorm-mean"></a>[`scipy.stats.halfnorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halfnorm-var"></a>[`scipy.stats.halfnorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-halfnorm-std"></a>[`scipy.stats.halfnorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halfnorm-interval"></a>[`scipy.stats.halfnorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfnorm.html#scipy.stats.halfnorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-halfnorm-fit-loc-scale"></a>[`scipy.stats.halfnorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-halfnorm-freeze"></a>[`scipy.stats.halfnorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-halfnorm-generic-moment"></a>[`scipy.stats.halfnorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-halfnorm-nnlf"></a>[`scipy.stats.halfnorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-halfnorm-support"></a>[`scipy.stats.halfnorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halfnorm-vecentropy"></a>[`scipy.stats.halfnorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-halfnorm-a"></a>[`scipy.stats.halfnorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-halfnorm-b"></a>[`scipy.stats.halfnorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-halfnorm-badvalue"></a>[`scipy.stats.halfnorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-halfnorm-moment-type"></a>[`scipy.stats.halfnorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-halfnorm-name"></a>[`scipy.stats.halfnorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-halfnorm-numargs"></a>[`scipy.stats.halfnorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-halfnorm-random-state"></a>[`scipy.stats.halfnorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-halfnorm-shapes"></a>[`scipy.stats.halfnorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-halfnorm-xtol"></a>[`scipy.stats.halfnorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-halfnorm-call"></a>[`scipy.stats.halfnorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-halfnorm-getstate"></a>[`scipy.stats.halfnorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-halfnorm-init"></a>[`scipy.stats.halfnorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-halfnorm-setstate"></a>[`scipy.stats.halfnorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-halfnorm-result"></a>`scipy.stats.halfnorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-halfnorm-result-cdf"></a>[`scipy.stats.halfnorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halfnorm-result-entropy"></a>[`scipy.stats.halfnorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halfnorm-result-expect"></a>[`scipy.stats.halfnorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halfnorm-result-interval"></a>[`scipy.stats.halfnorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-halfnorm-result-isf"></a>[`scipy.stats.halfnorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halfnorm-result-logcdf"></a>[`scipy.stats.halfnorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halfnorm-result-logpdf"></a>[`scipy.stats.halfnorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halfnorm-result-logsf"></a>[`scipy.stats.halfnorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halfnorm-result-mean"></a>[`scipy.stats.halfnorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halfnorm-result-median"></a>[`scipy.stats.halfnorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halfnorm-result-moment"></a>[`scipy.stats.halfnorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halfnorm-result-pdf"></a>[`scipy.stats.halfnorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halfnorm-result-ppf"></a>[`scipy.stats.halfnorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halfnorm-result-rvs"></a>[`scipy.stats.halfnorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halfnorm-result-sf"></a>[`scipy.stats.halfnorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halfnorm-result-stats"></a>[`scipy.stats.halfnorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halfnorm-result-std"></a>[`scipy.stats.halfnorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halfnorm-result-support"></a>[`scipy.stats.halfnorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halfnorm-result-var"></a>[`scipy.stats.halfnorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-halfnorm-result-a"></a>`scipy.stats.halfnorm().a`
- [ ] <a id="stats-halfnorm-result-args"></a>[`scipy.stats.halfnorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-halfnorm-result-b"></a>`scipy.stats.halfnorm().b`
- [ ] <a id="stats-halfnorm-result-dist"></a>[`scipy.stats.halfnorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-halfnorm-result-kwds"></a>[`scipy.stats.halfnorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-halfnorm-result-random-state"></a>[`scipy.stats.halfnorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-halfnorm-result-class-getitem"></a>[`scipy.stats.halfnorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-halfnorm-result-init"></a>[`scipy.stats.halfnorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
