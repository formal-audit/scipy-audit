# `scipy.stats.logistic`

[All topics](../README.md) · [`scipy.stats.logistic`](../reference/stats.md#stats-logistic) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.logistic(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-logistic-rvs"></a>[`scipy.stats.logistic.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-logistic-pdf"></a>[`scipy.stats.logistic.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-logistic-logpdf"></a>[`scipy.stats.logistic.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-logistic-cdf"></a>[`scipy.stats.logistic.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-logistic-logcdf"></a>[`scipy.stats.logistic.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-logistic-sf"></a>[`scipy.stats.logistic.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-logistic-logsf"></a>[`scipy.stats.logistic.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-logistic-ppf"></a>[`scipy.stats.logistic.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-logistic-isf"></a>[`scipy.stats.logistic.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-logistic-moment"></a>[`scipy.stats.logistic.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-logistic-stats"></a>[`scipy.stats.logistic.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-logistic-entropy"></a>[`scipy.stats.logistic.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-logistic-fit"></a>[`scipy.stats.logistic.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-logistic-expect"></a>[`scipy.stats.logistic.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-logistic-median"></a>[`scipy.stats.logistic.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-logistic-mean"></a>[`scipy.stats.logistic.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-logistic-var"></a>[`scipy.stats.logistic.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-logistic-std"></a>[`scipy.stats.logistic.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-logistic-interval"></a>[`scipy.stats.logistic.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.logistic.html#scipy.stats.logistic) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-logistic-fit-loc-scale"></a>[`scipy.stats.logistic.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-logistic-freeze"></a>[`scipy.stats.logistic.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-logistic-generic-moment"></a>[`scipy.stats.logistic.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-logistic-nnlf"></a>[`scipy.stats.logistic.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-logistic-support"></a>[`scipy.stats.logistic.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-logistic-vecentropy"></a>[`scipy.stats.logistic.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-logistic-a"></a>[`scipy.stats.logistic.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-logistic-b"></a>[`scipy.stats.logistic.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-logistic-badvalue"></a>[`scipy.stats.logistic.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-logistic-moment-type"></a>[`scipy.stats.logistic.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-logistic-name"></a>[`scipy.stats.logistic.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-logistic-numargs"></a>[`scipy.stats.logistic.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-logistic-random-state"></a>[`scipy.stats.logistic.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-logistic-shapes"></a>[`scipy.stats.logistic.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-logistic-xtol"></a>[`scipy.stats.logistic.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-logistic-call"></a>[`scipy.stats.logistic.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-logistic-getstate"></a>[`scipy.stats.logistic.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-logistic-init"></a>[`scipy.stats.logistic.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-logistic-setstate"></a>[`scipy.stats.logistic.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-logistic-result"></a>`scipy.stats.logistic()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-logistic-result-cdf"></a>[`scipy.stats.logistic().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-logistic-result-entropy"></a>[`scipy.stats.logistic().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-logistic-result-expect"></a>[`scipy.stats.logistic().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-logistic-result-interval"></a>[`scipy.stats.logistic().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-logistic-result-isf"></a>[`scipy.stats.logistic().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-logistic-result-logcdf"></a>[`scipy.stats.logistic().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-logistic-result-logpdf"></a>[`scipy.stats.logistic().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-logistic-result-logsf"></a>[`scipy.stats.logistic().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-logistic-result-mean"></a>[`scipy.stats.logistic().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-logistic-result-median"></a>[`scipy.stats.logistic().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-logistic-result-moment"></a>[`scipy.stats.logistic().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-logistic-result-pdf"></a>[`scipy.stats.logistic().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-logistic-result-ppf"></a>[`scipy.stats.logistic().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-logistic-result-rvs"></a>[`scipy.stats.logistic().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-logistic-result-sf"></a>[`scipy.stats.logistic().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-logistic-result-stats"></a>[`scipy.stats.logistic().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-logistic-result-std"></a>[`scipy.stats.logistic().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-logistic-result-support"></a>[`scipy.stats.logistic().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-logistic-result-var"></a>[`scipy.stats.logistic().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-logistic-result-a"></a>`scipy.stats.logistic().a`
- [ ] <a id="stats-logistic-result-args"></a>[`scipy.stats.logistic().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-logistic-result-b"></a>`scipy.stats.logistic().b`
- [ ] <a id="stats-logistic-result-dist"></a>[`scipy.stats.logistic().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-logistic-result-kwds"></a>[`scipy.stats.logistic().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-logistic-result-random-state"></a>[`scipy.stats.logistic().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-logistic-result-class-getitem"></a>[`scipy.stats.logistic().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-logistic-result-init"></a>[`scipy.stats.logistic().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
