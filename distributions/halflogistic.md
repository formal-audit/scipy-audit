# `scipy.stats.halflogistic`

[All topics](../README.md) · [`scipy.stats.halflogistic`](../reference/stats.md#stats-halflogistic) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.halflogistic(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-halflogistic-rvs"></a>[`scipy.stats.halflogistic.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halflogistic-pdf"></a>[`scipy.stats.halflogistic.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halflogistic-logpdf"></a>[`scipy.stats.halflogistic.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halflogistic-cdf"></a>[`scipy.stats.halflogistic.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halflogistic-logcdf"></a>[`scipy.stats.halflogistic.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halflogistic-sf"></a>[`scipy.stats.halflogistic.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halflogistic-logsf"></a>[`scipy.stats.halflogistic.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halflogistic-ppf"></a>[`scipy.stats.halflogistic.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halflogistic-isf"></a>[`scipy.stats.halflogistic.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halflogistic-moment"></a>[`scipy.stats.halflogistic.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halflogistic-stats"></a>[`scipy.stats.halflogistic.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halflogistic-entropy"></a>[`scipy.stats.halflogistic.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halflogistic-fit"></a>[`scipy.stats.halflogistic.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-halflogistic-expect"></a>[`scipy.stats.halflogistic.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halflogistic-median"></a>[`scipy.stats.halflogistic.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halflogistic-mean"></a>[`scipy.stats.halflogistic.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halflogistic-var"></a>[`scipy.stats.halflogistic.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-halflogistic-std"></a>[`scipy.stats.halflogistic.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halflogistic-interval"></a>[`scipy.stats.halflogistic.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.halflogistic.html#scipy.stats.halflogistic) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-halflogistic-fit-loc-scale"></a>[`scipy.stats.halflogistic.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-halflogistic-freeze"></a>[`scipy.stats.halflogistic.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-halflogistic-generic-moment"></a>[`scipy.stats.halflogistic.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-halflogistic-nnlf"></a>[`scipy.stats.halflogistic.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-halflogistic-support"></a>[`scipy.stats.halflogistic.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halflogistic-vecentropy"></a>[`scipy.stats.halflogistic.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-halflogistic-a"></a>[`scipy.stats.halflogistic.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-halflogistic-b"></a>[`scipy.stats.halflogistic.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-halflogistic-badvalue"></a>[`scipy.stats.halflogistic.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-halflogistic-moment-type"></a>[`scipy.stats.halflogistic.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-halflogistic-name"></a>[`scipy.stats.halflogistic.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-halflogistic-numargs"></a>[`scipy.stats.halflogistic.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-halflogistic-random-state"></a>[`scipy.stats.halflogistic.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-halflogistic-shapes"></a>[`scipy.stats.halflogistic.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-halflogistic-xtol"></a>[`scipy.stats.halflogistic.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-halflogistic-call"></a>[`scipy.stats.halflogistic.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-halflogistic-getstate"></a>[`scipy.stats.halflogistic.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-halflogistic-init"></a>[`scipy.stats.halflogistic.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-halflogistic-setstate"></a>[`scipy.stats.halflogistic.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-halflogistic-result"></a>`scipy.stats.halflogistic()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-halflogistic-result-cdf"></a>[`scipy.stats.halflogistic().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-halflogistic-result-entropy"></a>[`scipy.stats.halflogistic().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-halflogistic-result-expect"></a>[`scipy.stats.halflogistic().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-halflogistic-result-interval"></a>[`scipy.stats.halflogistic().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-halflogistic-result-isf"></a>[`scipy.stats.halflogistic().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-halflogistic-result-logcdf"></a>[`scipy.stats.halflogistic().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-halflogistic-result-logpdf"></a>[`scipy.stats.halflogistic().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-halflogistic-result-logsf"></a>[`scipy.stats.halflogistic().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-halflogistic-result-mean"></a>[`scipy.stats.halflogistic().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-halflogistic-result-median"></a>[`scipy.stats.halflogistic().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-halflogistic-result-moment"></a>[`scipy.stats.halflogistic().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-halflogistic-result-pdf"></a>[`scipy.stats.halflogistic().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-halflogistic-result-ppf"></a>[`scipy.stats.halflogistic().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-halflogistic-result-rvs"></a>[`scipy.stats.halflogistic().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-halflogistic-result-sf"></a>[`scipy.stats.halflogistic().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-halflogistic-result-stats"></a>[`scipy.stats.halflogistic().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-halflogistic-result-std"></a>[`scipy.stats.halflogistic().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-halflogistic-result-support"></a>[`scipy.stats.halflogistic().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-halflogistic-result-var"></a>[`scipy.stats.halflogistic().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-halflogistic-result-a"></a>`scipy.stats.halflogistic().a`
- [ ] <a id="stats-halflogistic-result-args"></a>[`scipy.stats.halflogistic().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-halflogistic-result-b"></a>`scipy.stats.halflogistic().b`
- [ ] <a id="stats-halflogistic-result-dist"></a>[`scipy.stats.halflogistic().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-halflogistic-result-kwds"></a>[`scipy.stats.halflogistic().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-halflogistic-result-random-state"></a>[`scipy.stats.halflogistic().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-halflogistic-result-class-getitem"></a>[`scipy.stats.halflogistic().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-halflogistic-result-init"></a>[`scipy.stats.halflogistic().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
