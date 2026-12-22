# `scipy.stats.skewcauchy`

[All topics](../README.md) · [`scipy.stats.skewcauchy`](../reference/stats.md#stats-skewcauchy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.skewcauchy(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-skewcauchy-rvs"></a>[`scipy.stats.skewcauchy.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-skewcauchy-pdf"></a>[`scipy.stats.skewcauchy.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-skewcauchy-logpdf"></a>[`scipy.stats.skewcauchy.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-skewcauchy-cdf"></a>[`scipy.stats.skewcauchy.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-skewcauchy-logcdf"></a>[`scipy.stats.skewcauchy.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-skewcauchy-sf"></a>[`scipy.stats.skewcauchy.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-skewcauchy-logsf"></a>[`scipy.stats.skewcauchy.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-skewcauchy-ppf"></a>[`scipy.stats.skewcauchy.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-skewcauchy-isf"></a>[`scipy.stats.skewcauchy.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-skewcauchy-moment"></a>[`scipy.stats.skewcauchy.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-skewcauchy-stats"></a>[`scipy.stats.skewcauchy.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-skewcauchy-entropy"></a>[`scipy.stats.skewcauchy.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-skewcauchy-fit"></a>[`scipy.stats.skewcauchy.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-skewcauchy-expect"></a>[`scipy.stats.skewcauchy.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-skewcauchy-median"></a>[`scipy.stats.skewcauchy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-skewcauchy-mean"></a>[`scipy.stats.skewcauchy.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-skewcauchy-var"></a>[`scipy.stats.skewcauchy.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-skewcauchy-std"></a>[`scipy.stats.skewcauchy.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-skewcauchy-interval"></a>[`scipy.stats.skewcauchy.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.skewcauchy.html#scipy.stats.skewcauchy) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-skewcauchy-fit-loc-scale"></a>[`scipy.stats.skewcauchy.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-skewcauchy-freeze"></a>[`scipy.stats.skewcauchy.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-skewcauchy-generic-moment"></a>[`scipy.stats.skewcauchy.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-skewcauchy-nnlf"></a>[`scipy.stats.skewcauchy.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-skewcauchy-support"></a>[`scipy.stats.skewcauchy.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-skewcauchy-vecentropy"></a>[`scipy.stats.skewcauchy.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-skewcauchy-a"></a>[`scipy.stats.skewcauchy.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-skewcauchy-b"></a>[`scipy.stats.skewcauchy.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-skewcauchy-badvalue"></a>[`scipy.stats.skewcauchy.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-skewcauchy-moment-type"></a>[`scipy.stats.skewcauchy.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-skewcauchy-name"></a>[`scipy.stats.skewcauchy.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-skewcauchy-numargs"></a>[`scipy.stats.skewcauchy.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-skewcauchy-random-state"></a>[`scipy.stats.skewcauchy.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-skewcauchy-shapes"></a>[`scipy.stats.skewcauchy.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-skewcauchy-xtol"></a>[`scipy.stats.skewcauchy.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-skewcauchy-call"></a>[`scipy.stats.skewcauchy.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-skewcauchy-getstate"></a>[`scipy.stats.skewcauchy.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-skewcauchy-init"></a>[`scipy.stats.skewcauchy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-skewcauchy-setstate"></a>[`scipy.stats.skewcauchy.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-skewcauchy-result"></a>`scipy.stats.skewcauchy()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-skewcauchy-result-cdf"></a>[`scipy.stats.skewcauchy().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-skewcauchy-result-entropy"></a>[`scipy.stats.skewcauchy().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-skewcauchy-result-expect"></a>[`scipy.stats.skewcauchy().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-skewcauchy-result-interval"></a>[`scipy.stats.skewcauchy().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-skewcauchy-result-isf"></a>[`scipy.stats.skewcauchy().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-skewcauchy-result-logcdf"></a>[`scipy.stats.skewcauchy().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-skewcauchy-result-logpdf"></a>[`scipy.stats.skewcauchy().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-skewcauchy-result-logsf"></a>[`scipy.stats.skewcauchy().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-skewcauchy-result-mean"></a>[`scipy.stats.skewcauchy().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-skewcauchy-result-median"></a>[`scipy.stats.skewcauchy().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-skewcauchy-result-moment"></a>[`scipy.stats.skewcauchy().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-skewcauchy-result-pdf"></a>[`scipy.stats.skewcauchy().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-skewcauchy-result-ppf"></a>[`scipy.stats.skewcauchy().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-skewcauchy-result-rvs"></a>[`scipy.stats.skewcauchy().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-skewcauchy-result-sf"></a>[`scipy.stats.skewcauchy().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-skewcauchy-result-stats"></a>[`scipy.stats.skewcauchy().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-skewcauchy-result-std"></a>[`scipy.stats.skewcauchy().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-skewcauchy-result-support"></a>[`scipy.stats.skewcauchy().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-skewcauchy-result-var"></a>[`scipy.stats.skewcauchy().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-skewcauchy-result-a"></a>`scipy.stats.skewcauchy().a`
- [ ] <a id="stats-skewcauchy-result-args"></a>[`scipy.stats.skewcauchy().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-skewcauchy-result-b"></a>`scipy.stats.skewcauchy().b`
- [ ] <a id="stats-skewcauchy-result-dist"></a>[`scipy.stats.skewcauchy().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-skewcauchy-result-kwds"></a>[`scipy.stats.skewcauchy().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-skewcauchy-result-random-state"></a>[`scipy.stats.skewcauchy().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-skewcauchy-result-class-getitem"></a>[`scipy.stats.skewcauchy().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-skewcauchy-result-init"></a>[`scipy.stats.skewcauchy().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
