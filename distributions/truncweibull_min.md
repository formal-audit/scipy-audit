# `scipy.stats.truncweibull_min`

[All topics](../README.md) · [`scipy.stats.truncweibull_min`](../reference/stats.md#stats-truncweibull-min) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.truncweibull_min(c, a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-truncweibull-min-rvs"></a>[`scipy.stats.truncweibull_min.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncweibull-min-pdf"></a>[`scipy.stats.truncweibull_min.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncweibull-min-logpdf"></a>[`scipy.stats.truncweibull_min.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncweibull-min-cdf"></a>[`scipy.stats.truncweibull_min.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncweibull-min-logcdf"></a>[`scipy.stats.truncweibull_min.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncweibull-min-sf"></a>[`scipy.stats.truncweibull_min.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncweibull-min-logsf"></a>[`scipy.stats.truncweibull_min.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncweibull-min-ppf"></a>[`scipy.stats.truncweibull_min.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncweibull-min-isf"></a>[`scipy.stats.truncweibull_min.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncweibull-min-moment"></a>[`scipy.stats.truncweibull_min.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncweibull-min-stats"></a>[`scipy.stats.truncweibull_min.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncweibull-min-entropy"></a>[`scipy.stats.truncweibull_min.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncweibull-min-fit"></a>[`scipy.stats.truncweibull_min.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-truncweibull-min-expect"></a>[`scipy.stats.truncweibull_min.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncweibull-min-median"></a>[`scipy.stats.truncweibull_min.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncweibull-min-mean"></a>[`scipy.stats.truncweibull_min.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncweibull-min-var"></a>[`scipy.stats.truncweibull_min.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-truncweibull-min-std"></a>[`scipy.stats.truncweibull_min.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncweibull-min-interval"></a>[`scipy.stats.truncweibull_min.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncweibull_min.html#scipy.stats.truncweibull_min) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-truncweibull-min-fit-loc-scale"></a>[`scipy.stats.truncweibull_min.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-truncweibull-min-freeze"></a>[`scipy.stats.truncweibull_min.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-truncweibull-min-generic-moment"></a>[`scipy.stats.truncweibull_min.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-truncweibull-min-nnlf"></a>[`scipy.stats.truncweibull_min.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-truncweibull-min-support"></a>[`scipy.stats.truncweibull_min.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncweibull-min-vecentropy"></a>[`scipy.stats.truncweibull_min.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-truncweibull-min-a"></a>[`scipy.stats.truncweibull_min.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-truncweibull-min-b"></a>[`scipy.stats.truncweibull_min.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-truncweibull-min-badvalue"></a>[`scipy.stats.truncweibull_min.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-truncweibull-min-moment-type"></a>[`scipy.stats.truncweibull_min.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-truncweibull-min-name"></a>[`scipy.stats.truncweibull_min.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-truncweibull-min-numargs"></a>[`scipy.stats.truncweibull_min.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-truncweibull-min-random-state"></a>[`scipy.stats.truncweibull_min.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-truncweibull-min-shapes"></a>[`scipy.stats.truncweibull_min.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-truncweibull-min-xtol"></a>[`scipy.stats.truncweibull_min.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-truncweibull-min-call"></a>[`scipy.stats.truncweibull_min.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-truncweibull-min-getstate"></a>[`scipy.stats.truncweibull_min.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-truncweibull-min-init"></a>[`scipy.stats.truncweibull_min.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-truncweibull-min-setstate"></a>[`scipy.stats.truncweibull_min.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-truncweibull-min-result"></a>`scipy.stats.truncweibull_min()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-truncweibull-min-result-cdf"></a>[`scipy.stats.truncweibull_min().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncweibull-min-result-entropy"></a>[`scipy.stats.truncweibull_min().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncweibull-min-result-expect"></a>[`scipy.stats.truncweibull_min().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncweibull-min-result-interval"></a>[`scipy.stats.truncweibull_min().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-truncweibull-min-result-isf"></a>[`scipy.stats.truncweibull_min().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncweibull-min-result-logcdf"></a>[`scipy.stats.truncweibull_min().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncweibull-min-result-logpdf"></a>[`scipy.stats.truncweibull_min().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncweibull-min-result-logsf"></a>[`scipy.stats.truncweibull_min().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncweibull-min-result-mean"></a>[`scipy.stats.truncweibull_min().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncweibull-min-result-median"></a>[`scipy.stats.truncweibull_min().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncweibull-min-result-moment"></a>[`scipy.stats.truncweibull_min().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncweibull-min-result-pdf"></a>[`scipy.stats.truncweibull_min().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncweibull-min-result-ppf"></a>[`scipy.stats.truncweibull_min().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncweibull-min-result-rvs"></a>[`scipy.stats.truncweibull_min().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncweibull-min-result-sf"></a>[`scipy.stats.truncweibull_min().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncweibull-min-result-stats"></a>[`scipy.stats.truncweibull_min().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncweibull-min-result-std"></a>[`scipy.stats.truncweibull_min().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncweibull-min-result-support"></a>[`scipy.stats.truncweibull_min().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncweibull-min-result-var"></a>[`scipy.stats.truncweibull_min().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-truncweibull-min-result-a"></a>`scipy.stats.truncweibull_min().a`
- [ ] <a id="stats-truncweibull-min-result-args"></a>[`scipy.stats.truncweibull_min().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-truncweibull-min-result-b"></a>`scipy.stats.truncweibull_min().b`
- [ ] <a id="stats-truncweibull-min-result-dist"></a>[`scipy.stats.truncweibull_min().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-truncweibull-min-result-kwds"></a>[`scipy.stats.truncweibull_min().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-truncweibull-min-result-random-state"></a>[`scipy.stats.truncweibull_min().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-truncweibull-min-result-class-getitem"></a>[`scipy.stats.truncweibull_min().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-truncweibull-min-result-init"></a>[`scipy.stats.truncweibull_min().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
