# `scipy.stats.dweibull`

[All topics](../README.md) · [`scipy.stats.dweibull`](../reference/stats.md#stats-dweibull) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.dweibull(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-dweibull-rvs"></a>[`scipy.stats.dweibull.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-dweibull-pdf"></a>[`scipy.stats.dweibull.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-dweibull-logpdf"></a>[`scipy.stats.dweibull.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-dweibull-cdf"></a>[`scipy.stats.dweibull.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-dweibull-logcdf"></a>[`scipy.stats.dweibull.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-dweibull-sf"></a>[`scipy.stats.dweibull.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-dweibull-logsf"></a>[`scipy.stats.dweibull.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-dweibull-ppf"></a>[`scipy.stats.dweibull.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-dweibull-isf"></a>[`scipy.stats.dweibull.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-dweibull-moment"></a>[`scipy.stats.dweibull.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-dweibull-stats"></a>[`scipy.stats.dweibull.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-dweibull-entropy"></a>[`scipy.stats.dweibull.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-dweibull-fit"></a>[`scipy.stats.dweibull.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-dweibull-expect"></a>[`scipy.stats.dweibull.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-dweibull-median"></a>[`scipy.stats.dweibull.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-dweibull-mean"></a>[`scipy.stats.dweibull.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-dweibull-var"></a>[`scipy.stats.dweibull.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-dweibull-std"></a>[`scipy.stats.dweibull.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-dweibull-interval"></a>[`scipy.stats.dweibull.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dweibull.html#scipy.stats.dweibull) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-dweibull-fit-loc-scale"></a>[`scipy.stats.dweibull.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-dweibull-freeze"></a>[`scipy.stats.dweibull.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-dweibull-generic-moment"></a>[`scipy.stats.dweibull.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-dweibull-nnlf"></a>[`scipy.stats.dweibull.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-dweibull-support"></a>[`scipy.stats.dweibull.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-dweibull-vecentropy"></a>[`scipy.stats.dweibull.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-dweibull-a"></a>[`scipy.stats.dweibull.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-dweibull-b"></a>[`scipy.stats.dweibull.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-dweibull-badvalue"></a>[`scipy.stats.dweibull.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-dweibull-moment-type"></a>[`scipy.stats.dweibull.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-dweibull-name"></a>[`scipy.stats.dweibull.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-dweibull-numargs"></a>[`scipy.stats.dweibull.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-dweibull-random-state"></a>[`scipy.stats.dweibull.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-dweibull-shapes"></a>[`scipy.stats.dweibull.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-dweibull-xtol"></a>[`scipy.stats.dweibull.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-dweibull-call"></a>[`scipy.stats.dweibull.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-dweibull-getstate"></a>[`scipy.stats.dweibull.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-dweibull-init"></a>[`scipy.stats.dweibull.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-dweibull-setstate"></a>[`scipy.stats.dweibull.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-dweibull-result"></a>`scipy.stats.dweibull()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-dweibull-result-cdf"></a>[`scipy.stats.dweibull().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-dweibull-result-entropy"></a>[`scipy.stats.dweibull().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-dweibull-result-expect"></a>[`scipy.stats.dweibull().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-dweibull-result-interval"></a>[`scipy.stats.dweibull().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-dweibull-result-isf"></a>[`scipy.stats.dweibull().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-dweibull-result-logcdf"></a>[`scipy.stats.dweibull().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-dweibull-result-logpdf"></a>[`scipy.stats.dweibull().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-dweibull-result-logsf"></a>[`scipy.stats.dweibull().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-dweibull-result-mean"></a>[`scipy.stats.dweibull().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-dweibull-result-median"></a>[`scipy.stats.dweibull().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-dweibull-result-moment"></a>[`scipy.stats.dweibull().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-dweibull-result-pdf"></a>[`scipy.stats.dweibull().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-dweibull-result-ppf"></a>[`scipy.stats.dweibull().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-dweibull-result-rvs"></a>[`scipy.stats.dweibull().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-dweibull-result-sf"></a>[`scipy.stats.dweibull().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-dweibull-result-stats"></a>[`scipy.stats.dweibull().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-dweibull-result-std"></a>[`scipy.stats.dweibull().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-dweibull-result-support"></a>[`scipy.stats.dweibull().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-dweibull-result-var"></a>[`scipy.stats.dweibull().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-dweibull-result-a"></a>`scipy.stats.dweibull().a`
- [ ] <a id="stats-dweibull-result-args"></a>[`scipy.stats.dweibull().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-dweibull-result-b"></a>`scipy.stats.dweibull().b`
- [ ] <a id="stats-dweibull-result-dist"></a>[`scipy.stats.dweibull().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-dweibull-result-kwds"></a>[`scipy.stats.dweibull().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-dweibull-result-random-state"></a>[`scipy.stats.dweibull().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-dweibull-result-class-getitem"></a>[`scipy.stats.dweibull().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-dweibull-result-init"></a>[`scipy.stats.dweibull().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
