# `scipy.stats.kstwo`

[All topics](../README.md) · [`scipy.stats.kstwo`](../reference/stats.md#stats-kstwo) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.kstwo(n, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-kstwo-rvs"></a>[`scipy.stats.kstwo.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-kstwo-pdf"></a>[`scipy.stats.kstwo.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-kstwo-logpdf"></a>[`scipy.stats.kstwo.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-kstwo-cdf"></a>[`scipy.stats.kstwo.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-kstwo-logcdf"></a>[`scipy.stats.kstwo.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-kstwo-sf"></a>[`scipy.stats.kstwo.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-kstwo-logsf"></a>[`scipy.stats.kstwo.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-kstwo-ppf"></a>[`scipy.stats.kstwo.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-kstwo-isf"></a>[`scipy.stats.kstwo.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-kstwo-moment"></a>[`scipy.stats.kstwo.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-kstwo-stats"></a>[`scipy.stats.kstwo.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-kstwo-entropy"></a>[`scipy.stats.kstwo.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-kstwo-fit"></a>[`scipy.stats.kstwo.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-kstwo-expect"></a>[`scipy.stats.kstwo.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-kstwo-median"></a>[`scipy.stats.kstwo.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-kstwo-mean"></a>[`scipy.stats.kstwo.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-kstwo-var"></a>[`scipy.stats.kstwo.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-kstwo-std"></a>[`scipy.stats.kstwo.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-kstwo-interval"></a>[`scipy.stats.kstwo.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwo.html#scipy.stats.kstwo) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-kstwo-fit-loc-scale"></a>[`scipy.stats.kstwo.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-kstwo-freeze"></a>[`scipy.stats.kstwo.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-kstwo-generic-moment"></a>[`scipy.stats.kstwo.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-kstwo-nnlf"></a>[`scipy.stats.kstwo.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-kstwo-support"></a>[`scipy.stats.kstwo.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-kstwo-vecentropy"></a>[`scipy.stats.kstwo.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-kstwo-a"></a>[`scipy.stats.kstwo.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-kstwo-b"></a>[`scipy.stats.kstwo.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-kstwo-badvalue"></a>[`scipy.stats.kstwo.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-kstwo-moment-type"></a>[`scipy.stats.kstwo.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-kstwo-name"></a>[`scipy.stats.kstwo.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-kstwo-numargs"></a>[`scipy.stats.kstwo.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-kstwo-random-state"></a>[`scipy.stats.kstwo.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-kstwo-shapes"></a>[`scipy.stats.kstwo.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-kstwo-xtol"></a>[`scipy.stats.kstwo.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-kstwo-call"></a>[`scipy.stats.kstwo.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-kstwo-getstate"></a>[`scipy.stats.kstwo.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-kstwo-init"></a>[`scipy.stats.kstwo.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-kstwo-setstate"></a>[`scipy.stats.kstwo.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-kstwo-result"></a>`scipy.stats.kstwo()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-kstwo-result-cdf"></a>[`scipy.stats.kstwo().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-kstwo-result-entropy"></a>[`scipy.stats.kstwo().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-kstwo-result-expect"></a>[`scipy.stats.kstwo().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-kstwo-result-interval"></a>[`scipy.stats.kstwo().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-kstwo-result-isf"></a>[`scipy.stats.kstwo().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-kstwo-result-logcdf"></a>[`scipy.stats.kstwo().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-kstwo-result-logpdf"></a>[`scipy.stats.kstwo().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-kstwo-result-logsf"></a>[`scipy.stats.kstwo().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-kstwo-result-mean"></a>[`scipy.stats.kstwo().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-kstwo-result-median"></a>[`scipy.stats.kstwo().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-kstwo-result-moment"></a>[`scipy.stats.kstwo().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-kstwo-result-pdf"></a>[`scipy.stats.kstwo().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-kstwo-result-ppf"></a>[`scipy.stats.kstwo().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-kstwo-result-rvs"></a>[`scipy.stats.kstwo().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-kstwo-result-sf"></a>[`scipy.stats.kstwo().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-kstwo-result-stats"></a>[`scipy.stats.kstwo().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-kstwo-result-std"></a>[`scipy.stats.kstwo().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-kstwo-result-support"></a>[`scipy.stats.kstwo().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-kstwo-result-var"></a>[`scipy.stats.kstwo().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-kstwo-result-a"></a>`scipy.stats.kstwo().a`
- [ ] <a id="stats-kstwo-result-args"></a>[`scipy.stats.kstwo().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-kstwo-result-b"></a>`scipy.stats.kstwo().b`
- [ ] <a id="stats-kstwo-result-dist"></a>[`scipy.stats.kstwo().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-kstwo-result-kwds"></a>[`scipy.stats.kstwo().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-kstwo-result-random-state"></a>[`scipy.stats.kstwo().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-kstwo-result-class-getitem"></a>[`scipy.stats.kstwo().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-kstwo-result-init"></a>[`scipy.stats.kstwo().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
