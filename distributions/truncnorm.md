# `scipy.stats.truncnorm`

[All topics](../README.md) · [`scipy.stats.truncnorm`](../reference/stats.md#stats-truncnorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.truncnorm(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-truncnorm-rvs"></a>[`scipy.stats.truncnorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncnorm-pdf"></a>[`scipy.stats.truncnorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncnorm-logpdf"></a>[`scipy.stats.truncnorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncnorm-cdf"></a>[`scipy.stats.truncnorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncnorm-logcdf"></a>[`scipy.stats.truncnorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncnorm-sf"></a>[`scipy.stats.truncnorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncnorm-logsf"></a>[`scipy.stats.truncnorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncnorm-ppf"></a>[`scipy.stats.truncnorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncnorm-isf"></a>[`scipy.stats.truncnorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncnorm-moment"></a>[`scipy.stats.truncnorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncnorm-stats"></a>[`scipy.stats.truncnorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncnorm-entropy"></a>[`scipy.stats.truncnorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncnorm-fit"></a>[`scipy.stats.truncnorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-truncnorm-expect"></a>[`scipy.stats.truncnorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncnorm-median"></a>[`scipy.stats.truncnorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncnorm-mean"></a>[`scipy.stats.truncnorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncnorm-var"></a>[`scipy.stats.truncnorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-truncnorm-std"></a>[`scipy.stats.truncnorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncnorm-interval"></a>[`scipy.stats.truncnorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncnorm.html#scipy.stats.truncnorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-truncnorm-fit-loc-scale"></a>[`scipy.stats.truncnorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-truncnorm-freeze"></a>[`scipy.stats.truncnorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-truncnorm-generic-moment"></a>[`scipy.stats.truncnorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-truncnorm-nnlf"></a>[`scipy.stats.truncnorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-truncnorm-support"></a>[`scipy.stats.truncnorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncnorm-vecentropy"></a>[`scipy.stats.truncnorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-truncnorm-a"></a>[`scipy.stats.truncnorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-truncnorm-b"></a>[`scipy.stats.truncnorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-truncnorm-badvalue"></a>[`scipy.stats.truncnorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-truncnorm-moment-type"></a>[`scipy.stats.truncnorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-truncnorm-name"></a>[`scipy.stats.truncnorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-truncnorm-numargs"></a>[`scipy.stats.truncnorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-truncnorm-random-state"></a>[`scipy.stats.truncnorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-truncnorm-shapes"></a>[`scipy.stats.truncnorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-truncnorm-xtol"></a>[`scipy.stats.truncnorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-truncnorm-call"></a>[`scipy.stats.truncnorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-truncnorm-getstate"></a>[`scipy.stats.truncnorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-truncnorm-init"></a>[`scipy.stats.truncnorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-truncnorm-setstate"></a>[`scipy.stats.truncnorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-truncnorm-result"></a>`scipy.stats.truncnorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-truncnorm-result-cdf"></a>[`scipy.stats.truncnorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncnorm-result-entropy"></a>[`scipy.stats.truncnorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncnorm-result-expect"></a>[`scipy.stats.truncnorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncnorm-result-interval"></a>[`scipy.stats.truncnorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-truncnorm-result-isf"></a>[`scipy.stats.truncnorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncnorm-result-logcdf"></a>[`scipy.stats.truncnorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncnorm-result-logpdf"></a>[`scipy.stats.truncnorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncnorm-result-logsf"></a>[`scipy.stats.truncnorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncnorm-result-mean"></a>[`scipy.stats.truncnorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncnorm-result-median"></a>[`scipy.stats.truncnorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncnorm-result-moment"></a>[`scipy.stats.truncnorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncnorm-result-pdf"></a>[`scipy.stats.truncnorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncnorm-result-ppf"></a>[`scipy.stats.truncnorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncnorm-result-rvs"></a>[`scipy.stats.truncnorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncnorm-result-sf"></a>[`scipy.stats.truncnorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncnorm-result-stats"></a>[`scipy.stats.truncnorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncnorm-result-std"></a>[`scipy.stats.truncnorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncnorm-result-support"></a>[`scipy.stats.truncnorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncnorm-result-var"></a>[`scipy.stats.truncnorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-truncnorm-result-a"></a>`scipy.stats.truncnorm().a`
- [ ] <a id="stats-truncnorm-result-args"></a>[`scipy.stats.truncnorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-truncnorm-result-b"></a>`scipy.stats.truncnorm().b`
- [ ] <a id="stats-truncnorm-result-dist"></a>[`scipy.stats.truncnorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-truncnorm-result-kwds"></a>[`scipy.stats.truncnorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-truncnorm-result-random-state"></a>[`scipy.stats.truncnorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-truncnorm-result-class-getitem"></a>[`scipy.stats.truncnorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-truncnorm-result-init"></a>[`scipy.stats.truncnorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
