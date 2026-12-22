# `scipy.stats.invweibull`

[All topics](../README.md) · [`scipy.stats.invweibull`](../reference/stats.md#stats-invweibull) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.invweibull(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-invweibull-rvs"></a>[`scipy.stats.invweibull.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-invweibull-pdf"></a>[`scipy.stats.invweibull.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-invweibull-logpdf"></a>[`scipy.stats.invweibull.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-invweibull-cdf"></a>[`scipy.stats.invweibull.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-invweibull-logcdf"></a>[`scipy.stats.invweibull.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-invweibull-sf"></a>[`scipy.stats.invweibull.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-invweibull-logsf"></a>[`scipy.stats.invweibull.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-invweibull-ppf"></a>[`scipy.stats.invweibull.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-invweibull-isf"></a>[`scipy.stats.invweibull.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-invweibull-moment"></a>[`scipy.stats.invweibull.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-invweibull-stats"></a>[`scipy.stats.invweibull.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-invweibull-entropy"></a>[`scipy.stats.invweibull.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-invweibull-fit"></a>[`scipy.stats.invweibull.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-invweibull-expect"></a>[`scipy.stats.invweibull.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-invweibull-median"></a>[`scipy.stats.invweibull.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-invweibull-mean"></a>[`scipy.stats.invweibull.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-invweibull-var"></a>[`scipy.stats.invweibull.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-invweibull-std"></a>[`scipy.stats.invweibull.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-invweibull-interval"></a>[`scipy.stats.invweibull.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invweibull.html#scipy.stats.invweibull) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-invweibull-fit-loc-scale"></a>[`scipy.stats.invweibull.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-invweibull-freeze"></a>[`scipy.stats.invweibull.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-invweibull-generic-moment"></a>[`scipy.stats.invweibull.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-invweibull-nnlf"></a>[`scipy.stats.invweibull.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-invweibull-support"></a>[`scipy.stats.invweibull.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-invweibull-vecentropy"></a>[`scipy.stats.invweibull.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-invweibull-a"></a>[`scipy.stats.invweibull.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-invweibull-b"></a>[`scipy.stats.invweibull.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-invweibull-badvalue"></a>[`scipy.stats.invweibull.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-invweibull-moment-type"></a>[`scipy.stats.invweibull.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-invweibull-name"></a>[`scipy.stats.invweibull.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-invweibull-numargs"></a>[`scipy.stats.invweibull.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-invweibull-random-state"></a>[`scipy.stats.invweibull.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-invweibull-shapes"></a>[`scipy.stats.invweibull.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-invweibull-xtol"></a>[`scipy.stats.invweibull.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-invweibull-call"></a>[`scipy.stats.invweibull.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-invweibull-getstate"></a>[`scipy.stats.invweibull.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-invweibull-init"></a>[`scipy.stats.invweibull.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-invweibull-setstate"></a>[`scipy.stats.invweibull.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-invweibull-result"></a>`scipy.stats.invweibull()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-invweibull-result-cdf"></a>[`scipy.stats.invweibull().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-invweibull-result-entropy"></a>[`scipy.stats.invweibull().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-invweibull-result-expect"></a>[`scipy.stats.invweibull().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-invweibull-result-interval"></a>[`scipy.stats.invweibull().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-invweibull-result-isf"></a>[`scipy.stats.invweibull().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-invweibull-result-logcdf"></a>[`scipy.stats.invweibull().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-invweibull-result-logpdf"></a>[`scipy.stats.invweibull().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-invweibull-result-logsf"></a>[`scipy.stats.invweibull().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-invweibull-result-mean"></a>[`scipy.stats.invweibull().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-invweibull-result-median"></a>[`scipy.stats.invweibull().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-invweibull-result-moment"></a>[`scipy.stats.invweibull().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-invweibull-result-pdf"></a>[`scipy.stats.invweibull().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-invweibull-result-ppf"></a>[`scipy.stats.invweibull().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-invweibull-result-rvs"></a>[`scipy.stats.invweibull().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-invweibull-result-sf"></a>[`scipy.stats.invweibull().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-invweibull-result-stats"></a>[`scipy.stats.invweibull().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-invweibull-result-std"></a>[`scipy.stats.invweibull().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-invweibull-result-support"></a>[`scipy.stats.invweibull().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-invweibull-result-var"></a>[`scipy.stats.invweibull().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-invweibull-result-a"></a>`scipy.stats.invweibull().a`
- [ ] <a id="stats-invweibull-result-args"></a>[`scipy.stats.invweibull().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-invweibull-result-b"></a>`scipy.stats.invweibull().b`
- [ ] <a id="stats-invweibull-result-dist"></a>[`scipy.stats.invweibull().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-invweibull-result-kwds"></a>[`scipy.stats.invweibull().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-invweibull-result-random-state"></a>[`scipy.stats.invweibull().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-invweibull-result-class-getitem"></a>[`scipy.stats.invweibull().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-invweibull-result-init"></a>[`scipy.stats.invweibull().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
