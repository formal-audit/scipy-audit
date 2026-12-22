# `scipy.stats.lomax`

[All topics](../README.md) · [`scipy.stats.lomax`](../reference/stats.md#stats-lomax) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.lomax(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-lomax-rvs"></a>[`scipy.stats.lomax.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-lomax-pdf"></a>[`scipy.stats.lomax.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-lomax-logpdf"></a>[`scipy.stats.lomax.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-lomax-cdf"></a>[`scipy.stats.lomax.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-lomax-logcdf"></a>[`scipy.stats.lomax.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-lomax-sf"></a>[`scipy.stats.lomax.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-lomax-logsf"></a>[`scipy.stats.lomax.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-lomax-ppf"></a>[`scipy.stats.lomax.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-lomax-isf"></a>[`scipy.stats.lomax.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-lomax-moment"></a>[`scipy.stats.lomax.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-lomax-stats"></a>[`scipy.stats.lomax.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-lomax-entropy"></a>[`scipy.stats.lomax.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-lomax-fit"></a>[`scipy.stats.lomax.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-lomax-expect"></a>[`scipy.stats.lomax.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-lomax-median"></a>[`scipy.stats.lomax.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-lomax-mean"></a>[`scipy.stats.lomax.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-lomax-var"></a>[`scipy.stats.lomax.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-lomax-std"></a>[`scipy.stats.lomax.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-lomax-interval"></a>[`scipy.stats.lomax.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lomax.html#scipy.stats.lomax) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-lomax-fit-loc-scale"></a>[`scipy.stats.lomax.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-lomax-freeze"></a>[`scipy.stats.lomax.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-lomax-generic-moment"></a>[`scipy.stats.lomax.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-lomax-nnlf"></a>[`scipy.stats.lomax.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-lomax-support"></a>[`scipy.stats.lomax.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-lomax-vecentropy"></a>[`scipy.stats.lomax.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-lomax-a"></a>[`scipy.stats.lomax.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-lomax-b"></a>[`scipy.stats.lomax.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-lomax-badvalue"></a>[`scipy.stats.lomax.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-lomax-moment-type"></a>[`scipy.stats.lomax.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-lomax-name"></a>[`scipy.stats.lomax.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-lomax-numargs"></a>[`scipy.stats.lomax.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-lomax-random-state"></a>[`scipy.stats.lomax.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-lomax-shapes"></a>[`scipy.stats.lomax.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-lomax-xtol"></a>[`scipy.stats.lomax.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-lomax-call"></a>[`scipy.stats.lomax.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-lomax-getstate"></a>[`scipy.stats.lomax.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-lomax-init"></a>[`scipy.stats.lomax.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-lomax-setstate"></a>[`scipy.stats.lomax.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-lomax-result"></a>`scipy.stats.lomax()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-lomax-result-cdf"></a>[`scipy.stats.lomax().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-lomax-result-entropy"></a>[`scipy.stats.lomax().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-lomax-result-expect"></a>[`scipy.stats.lomax().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-lomax-result-interval"></a>[`scipy.stats.lomax().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-lomax-result-isf"></a>[`scipy.stats.lomax().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-lomax-result-logcdf"></a>[`scipy.stats.lomax().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-lomax-result-logpdf"></a>[`scipy.stats.lomax().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-lomax-result-logsf"></a>[`scipy.stats.lomax().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-lomax-result-mean"></a>[`scipy.stats.lomax().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-lomax-result-median"></a>[`scipy.stats.lomax().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-lomax-result-moment"></a>[`scipy.stats.lomax().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-lomax-result-pdf"></a>[`scipy.stats.lomax().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-lomax-result-ppf"></a>[`scipy.stats.lomax().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-lomax-result-rvs"></a>[`scipy.stats.lomax().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-lomax-result-sf"></a>[`scipy.stats.lomax().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-lomax-result-stats"></a>[`scipy.stats.lomax().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-lomax-result-std"></a>[`scipy.stats.lomax().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-lomax-result-support"></a>[`scipy.stats.lomax().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-lomax-result-var"></a>[`scipy.stats.lomax().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-lomax-result-a"></a>`scipy.stats.lomax().a`
- [ ] <a id="stats-lomax-result-args"></a>[`scipy.stats.lomax().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-lomax-result-b"></a>`scipy.stats.lomax().b`
- [ ] <a id="stats-lomax-result-dist"></a>[`scipy.stats.lomax().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-lomax-result-kwds"></a>[`scipy.stats.lomax().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-lomax-result-random-state"></a>[`scipy.stats.lomax().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-lomax-result-class-getitem"></a>[`scipy.stats.lomax().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-lomax-result-init"></a>[`scipy.stats.lomax().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
