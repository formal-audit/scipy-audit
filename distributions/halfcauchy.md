# `scipy.stats.halfcauchy`

[All topics](../README.md) · [`scipy.stats.halfcauchy`](../reference/stats.md#stats-halfcauchy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.halfcauchy(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-halfcauchy-rvs"></a>[`scipy.stats.halfcauchy.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halfcauchy-pdf"></a>[`scipy.stats.halfcauchy.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halfcauchy-logpdf"></a>[`scipy.stats.halfcauchy.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halfcauchy-cdf"></a>[`scipy.stats.halfcauchy.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halfcauchy-logcdf"></a>[`scipy.stats.halfcauchy.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halfcauchy-sf"></a>[`scipy.stats.halfcauchy.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halfcauchy-logsf"></a>[`scipy.stats.halfcauchy.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halfcauchy-ppf"></a>[`scipy.stats.halfcauchy.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halfcauchy-isf"></a>[`scipy.stats.halfcauchy.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halfcauchy-moment"></a>[`scipy.stats.halfcauchy.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halfcauchy-stats"></a>[`scipy.stats.halfcauchy.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halfcauchy-entropy"></a>[`scipy.stats.halfcauchy.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halfcauchy-fit"></a>[`scipy.stats.halfcauchy.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-halfcauchy-expect"></a>[`scipy.stats.halfcauchy.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halfcauchy-median"></a>[`scipy.stats.halfcauchy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halfcauchy-mean"></a>[`scipy.stats.halfcauchy.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halfcauchy-var"></a>[`scipy.stats.halfcauchy.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-halfcauchy-std"></a>[`scipy.stats.halfcauchy.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halfcauchy-interval"></a>[`scipy.stats.halfcauchy.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halfcauchy.html#scipy.stats.halfcauchy) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-halfcauchy-fit-loc-scale"></a>[`scipy.stats.halfcauchy.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-halfcauchy-freeze"></a>[`scipy.stats.halfcauchy.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-halfcauchy-generic-moment"></a>[`scipy.stats.halfcauchy.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-halfcauchy-nnlf"></a>[`scipy.stats.halfcauchy.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-halfcauchy-support"></a>[`scipy.stats.halfcauchy.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halfcauchy-vecentropy"></a>[`scipy.stats.halfcauchy.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-halfcauchy-a"></a>[`scipy.stats.halfcauchy.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-halfcauchy-b"></a>[`scipy.stats.halfcauchy.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-halfcauchy-badvalue"></a>[`scipy.stats.halfcauchy.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-halfcauchy-moment-type"></a>[`scipy.stats.halfcauchy.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-halfcauchy-name"></a>[`scipy.stats.halfcauchy.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-halfcauchy-numargs"></a>[`scipy.stats.halfcauchy.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-halfcauchy-random-state"></a>[`scipy.stats.halfcauchy.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-halfcauchy-shapes"></a>[`scipy.stats.halfcauchy.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-halfcauchy-xtol"></a>[`scipy.stats.halfcauchy.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-halfcauchy-call"></a>[`scipy.stats.halfcauchy.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-halfcauchy-getstate"></a>[`scipy.stats.halfcauchy.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-halfcauchy-init"></a>[`scipy.stats.halfcauchy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-halfcauchy-setstate"></a>[`scipy.stats.halfcauchy.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-halfcauchy-result"></a>`scipy.stats.halfcauchy()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-halfcauchy-result-cdf"></a>[`scipy.stats.halfcauchy().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halfcauchy-result-entropy"></a>[`scipy.stats.halfcauchy().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halfcauchy-result-expect"></a>[`scipy.stats.halfcauchy().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halfcauchy-result-interval"></a>[`scipy.stats.halfcauchy().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-halfcauchy-result-isf"></a>[`scipy.stats.halfcauchy().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halfcauchy-result-logcdf"></a>[`scipy.stats.halfcauchy().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halfcauchy-result-logpdf"></a>[`scipy.stats.halfcauchy().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halfcauchy-result-logsf"></a>[`scipy.stats.halfcauchy().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halfcauchy-result-mean"></a>[`scipy.stats.halfcauchy().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halfcauchy-result-median"></a>[`scipy.stats.halfcauchy().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halfcauchy-result-moment"></a>[`scipy.stats.halfcauchy().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halfcauchy-result-pdf"></a>[`scipy.stats.halfcauchy().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halfcauchy-result-ppf"></a>[`scipy.stats.halfcauchy().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halfcauchy-result-rvs"></a>[`scipy.stats.halfcauchy().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halfcauchy-result-sf"></a>[`scipy.stats.halfcauchy().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halfcauchy-result-stats"></a>[`scipy.stats.halfcauchy().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halfcauchy-result-std"></a>[`scipy.stats.halfcauchy().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halfcauchy-result-support"></a>[`scipy.stats.halfcauchy().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halfcauchy-result-var"></a>[`scipy.stats.halfcauchy().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-halfcauchy-result-a"></a>`scipy.stats.halfcauchy().a`
- [ ] <a id="stats-halfcauchy-result-args"></a>[`scipy.stats.halfcauchy().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-halfcauchy-result-b"></a>`scipy.stats.halfcauchy().b`
- [ ] <a id="stats-halfcauchy-result-dist"></a>[`scipy.stats.halfcauchy().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-halfcauchy-result-kwds"></a>[`scipy.stats.halfcauchy().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-halfcauchy-result-random-state"></a>[`scipy.stats.halfcauchy().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-halfcauchy-result-class-getitem"></a>[`scipy.stats.halfcauchy().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-halfcauchy-result-init"></a>[`scipy.stats.halfcauchy().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
