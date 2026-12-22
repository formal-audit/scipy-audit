# `scipy.stats.loggamma`

[All topics](../README.md) · [`scipy.stats.loggamma`](../reference/stats.md#stats-loggamma) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.loggamma(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-loggamma-rvs"></a>[`scipy.stats.loggamma.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-loggamma-pdf"></a>[`scipy.stats.loggamma.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-loggamma-logpdf"></a>[`scipy.stats.loggamma.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-loggamma-cdf"></a>[`scipy.stats.loggamma.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-loggamma-logcdf"></a>[`scipy.stats.loggamma.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-loggamma-sf"></a>[`scipy.stats.loggamma.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-loggamma-logsf"></a>[`scipy.stats.loggamma.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-loggamma-ppf"></a>[`scipy.stats.loggamma.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-loggamma-isf"></a>[`scipy.stats.loggamma.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-loggamma-moment"></a>[`scipy.stats.loggamma.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-loggamma-stats"></a>[`scipy.stats.loggamma.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-loggamma-entropy"></a>[`scipy.stats.loggamma.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-loggamma-fit"></a>[`scipy.stats.loggamma.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-loggamma-expect"></a>[`scipy.stats.loggamma.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-loggamma-median"></a>[`scipy.stats.loggamma.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-loggamma-mean"></a>[`scipy.stats.loggamma.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-loggamma-var"></a>[`scipy.stats.loggamma.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-loggamma-std"></a>[`scipy.stats.loggamma.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-loggamma-interval"></a>[`scipy.stats.loggamma.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loggamma.html#scipy.stats.loggamma) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-loggamma-fit-loc-scale"></a>[`scipy.stats.loggamma.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-loggamma-freeze"></a>[`scipy.stats.loggamma.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-loggamma-generic-moment"></a>[`scipy.stats.loggamma.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-loggamma-nnlf"></a>[`scipy.stats.loggamma.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-loggamma-support"></a>[`scipy.stats.loggamma.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-loggamma-vecentropy"></a>[`scipy.stats.loggamma.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-loggamma-a"></a>[`scipy.stats.loggamma.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-loggamma-b"></a>[`scipy.stats.loggamma.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-loggamma-badvalue"></a>[`scipy.stats.loggamma.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-loggamma-moment-type"></a>[`scipy.stats.loggamma.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-loggamma-name"></a>[`scipy.stats.loggamma.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-loggamma-numargs"></a>[`scipy.stats.loggamma.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-loggamma-random-state"></a>[`scipy.stats.loggamma.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-loggamma-shapes"></a>[`scipy.stats.loggamma.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-loggamma-xtol"></a>[`scipy.stats.loggamma.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-loggamma-call"></a>[`scipy.stats.loggamma.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-loggamma-getstate"></a>[`scipy.stats.loggamma.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-loggamma-init"></a>[`scipy.stats.loggamma.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-loggamma-setstate"></a>[`scipy.stats.loggamma.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-loggamma-result"></a>`scipy.stats.loggamma()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-loggamma-result-cdf"></a>[`scipy.stats.loggamma().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-loggamma-result-entropy"></a>[`scipy.stats.loggamma().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-loggamma-result-expect"></a>[`scipy.stats.loggamma().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-loggamma-result-interval"></a>[`scipy.stats.loggamma().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-loggamma-result-isf"></a>[`scipy.stats.loggamma().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-loggamma-result-logcdf"></a>[`scipy.stats.loggamma().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-loggamma-result-logpdf"></a>[`scipy.stats.loggamma().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-loggamma-result-logsf"></a>[`scipy.stats.loggamma().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-loggamma-result-mean"></a>[`scipy.stats.loggamma().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-loggamma-result-median"></a>[`scipy.stats.loggamma().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-loggamma-result-moment"></a>[`scipy.stats.loggamma().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-loggamma-result-pdf"></a>[`scipy.stats.loggamma().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-loggamma-result-ppf"></a>[`scipy.stats.loggamma().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-loggamma-result-rvs"></a>[`scipy.stats.loggamma().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-loggamma-result-sf"></a>[`scipy.stats.loggamma().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-loggamma-result-stats"></a>[`scipy.stats.loggamma().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-loggamma-result-std"></a>[`scipy.stats.loggamma().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-loggamma-result-support"></a>[`scipy.stats.loggamma().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-loggamma-result-var"></a>[`scipy.stats.loggamma().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-loggamma-result-a"></a>`scipy.stats.loggamma().a`
- [ ] <a id="stats-loggamma-result-args"></a>[`scipy.stats.loggamma().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-loggamma-result-b"></a>`scipy.stats.loggamma().b`
- [ ] <a id="stats-loggamma-result-dist"></a>[`scipy.stats.loggamma().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-loggamma-result-kwds"></a>[`scipy.stats.loggamma().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-loggamma-result-random-state"></a>[`scipy.stats.loggamma().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-loggamma-result-class-getitem"></a>[`scipy.stats.loggamma().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-loggamma-result-init"></a>[`scipy.stats.loggamma().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
