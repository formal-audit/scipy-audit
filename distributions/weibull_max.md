# `scipy.stats.weibull_max`

[All topics](../README.md) · [`scipy.stats.weibull_max`](../reference/stats.md#stats-weibull-max) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.weibull_max(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-weibull-max-rvs"></a>[`scipy.stats.weibull_max.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-weibull-max-pdf"></a>[`scipy.stats.weibull_max.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-weibull-max-logpdf"></a>[`scipy.stats.weibull_max.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-weibull-max-cdf"></a>[`scipy.stats.weibull_max.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-weibull-max-logcdf"></a>[`scipy.stats.weibull_max.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-weibull-max-sf"></a>[`scipy.stats.weibull_max.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-weibull-max-logsf"></a>[`scipy.stats.weibull_max.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-weibull-max-ppf"></a>[`scipy.stats.weibull_max.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-weibull-max-isf"></a>[`scipy.stats.weibull_max.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-weibull-max-moment"></a>[`scipy.stats.weibull_max.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-weibull-max-stats"></a>[`scipy.stats.weibull_max.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-weibull-max-entropy"></a>[`scipy.stats.weibull_max.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-weibull-max-fit"></a>[`scipy.stats.weibull_max.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-weibull-max-expect"></a>[`scipy.stats.weibull_max.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-weibull-max-median"></a>[`scipy.stats.weibull_max.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-weibull-max-mean"></a>[`scipy.stats.weibull_max.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-weibull-max-var"></a>[`scipy.stats.weibull_max.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-weibull-max-std"></a>[`scipy.stats.weibull_max.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-weibull-max-interval"></a>[`scipy.stats.weibull_max.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.weibull_max.html#scipy.stats.weibull_max) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-weibull-max-fit-loc-scale"></a>[`scipy.stats.weibull_max.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-weibull-max-freeze"></a>[`scipy.stats.weibull_max.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-weibull-max-generic-moment"></a>[`scipy.stats.weibull_max.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-weibull-max-nnlf"></a>[`scipy.stats.weibull_max.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-weibull-max-support"></a>[`scipy.stats.weibull_max.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-weibull-max-vecentropy"></a>[`scipy.stats.weibull_max.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-weibull-max-a"></a>[`scipy.stats.weibull_max.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-weibull-max-b"></a>[`scipy.stats.weibull_max.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-weibull-max-badvalue"></a>[`scipy.stats.weibull_max.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-weibull-max-moment-type"></a>[`scipy.stats.weibull_max.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-weibull-max-name"></a>[`scipy.stats.weibull_max.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-weibull-max-numargs"></a>[`scipy.stats.weibull_max.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-weibull-max-random-state"></a>[`scipy.stats.weibull_max.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-weibull-max-shapes"></a>[`scipy.stats.weibull_max.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-weibull-max-xtol"></a>[`scipy.stats.weibull_max.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-weibull-max-call"></a>[`scipy.stats.weibull_max.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-weibull-max-getstate"></a>[`scipy.stats.weibull_max.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-weibull-max-init"></a>[`scipy.stats.weibull_max.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-weibull-max-setstate"></a>[`scipy.stats.weibull_max.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-weibull-max-result"></a>`scipy.stats.weibull_max()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-weibull-max-result-cdf"></a>[`scipy.stats.weibull_max().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-weibull-max-result-entropy"></a>[`scipy.stats.weibull_max().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-weibull-max-result-expect"></a>[`scipy.stats.weibull_max().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-weibull-max-result-interval"></a>[`scipy.stats.weibull_max().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-weibull-max-result-isf"></a>[`scipy.stats.weibull_max().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-weibull-max-result-logcdf"></a>[`scipy.stats.weibull_max().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-weibull-max-result-logpdf"></a>[`scipy.stats.weibull_max().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-weibull-max-result-logsf"></a>[`scipy.stats.weibull_max().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-weibull-max-result-mean"></a>[`scipy.stats.weibull_max().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-weibull-max-result-median"></a>[`scipy.stats.weibull_max().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-weibull-max-result-moment"></a>[`scipy.stats.weibull_max().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-weibull-max-result-pdf"></a>[`scipy.stats.weibull_max().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-weibull-max-result-ppf"></a>[`scipy.stats.weibull_max().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-weibull-max-result-rvs"></a>[`scipy.stats.weibull_max().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-weibull-max-result-sf"></a>[`scipy.stats.weibull_max().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-weibull-max-result-stats"></a>[`scipy.stats.weibull_max().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-weibull-max-result-std"></a>[`scipy.stats.weibull_max().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-weibull-max-result-support"></a>[`scipy.stats.weibull_max().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-weibull-max-result-var"></a>[`scipy.stats.weibull_max().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-weibull-max-result-a"></a>`scipy.stats.weibull_max().a`
- [ ] <a id="stats-weibull-max-result-args"></a>[`scipy.stats.weibull_max().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-weibull-max-result-b"></a>`scipy.stats.weibull_max().b`
- [ ] <a id="stats-weibull-max-result-dist"></a>[`scipy.stats.weibull_max().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-weibull-max-result-kwds"></a>[`scipy.stats.weibull_max().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-weibull-max-result-random-state"></a>[`scipy.stats.weibull_max().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-weibull-max-result-class-getitem"></a>[`scipy.stats.weibull_max().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-weibull-max-result-init"></a>[`scipy.stats.weibull_max().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
