# `scipy.stats.vonmises`

[All topics](../README.md) · [`scipy.stats.vonmises`](../reference/stats.md#stats-vonmises) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.vonmises(kappa, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-vonmises-rvs"></a>[`scipy.stats.vonmises.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-vonmises-pdf"></a>[`scipy.stats.vonmises.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-vonmises-logpdf"></a>[`scipy.stats.vonmises.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-vonmises-cdf"></a>[`scipy.stats.vonmises.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-vonmises-logcdf"></a>[`scipy.stats.vonmises.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-vonmises-sf"></a>[`scipy.stats.vonmises.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-vonmises-logsf"></a>[`scipy.stats.vonmises.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-vonmises-ppf"></a>[`scipy.stats.vonmises.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-vonmises-isf"></a>[`scipy.stats.vonmises.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-vonmises-moment"></a>[`scipy.stats.vonmises.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-vonmises-stats"></a>[`scipy.stats.vonmises.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-vonmises-entropy"></a>[`scipy.stats.vonmises.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-vonmises-fit"></a>[`scipy.stats.vonmises.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-vonmises-expect"></a>[`scipy.stats.vonmises.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-vonmises-median"></a>[`scipy.stats.vonmises.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-vonmises-mean"></a>[`scipy.stats.vonmises.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-vonmises-var"></a>[`scipy.stats.vonmises.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-vonmises-std"></a>[`scipy.stats.vonmises.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-vonmises-interval"></a>[`scipy.stats.vonmises.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises.html#scipy.stats.vonmises) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-vonmises-fit-loc-scale"></a>[`scipy.stats.vonmises.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-vonmises-freeze"></a>[`scipy.stats.vonmises.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-vonmises-generic-moment"></a>[`scipy.stats.vonmises.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-vonmises-nnlf"></a>[`scipy.stats.vonmises.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-vonmises-support"></a>[`scipy.stats.vonmises.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-vonmises-vecentropy"></a>[`scipy.stats.vonmises.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-vonmises-a"></a>[`scipy.stats.vonmises.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-vonmises-b"></a>[`scipy.stats.vonmises.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-vonmises-badvalue"></a>[`scipy.stats.vonmises.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-vonmises-moment-type"></a>[`scipy.stats.vonmises.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-vonmises-name"></a>[`scipy.stats.vonmises.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-vonmises-numargs"></a>[`scipy.stats.vonmises.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-vonmises-random-state"></a>[`scipy.stats.vonmises.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-vonmises-shapes"></a>[`scipy.stats.vonmises.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-vonmises-xtol"></a>[`scipy.stats.vonmises.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-vonmises-call"></a>[`scipy.stats.vonmises.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-vonmises-getstate"></a>[`scipy.stats.vonmises.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-vonmises-init"></a>[`scipy.stats.vonmises.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-vonmises-setstate"></a>[`scipy.stats.vonmises.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-vonmises-result"></a>`scipy.stats.vonmises()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-vonmises-result-cdf"></a>[`scipy.stats.vonmises().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-vonmises-result-entropy"></a>[`scipy.stats.vonmises().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-vonmises-result-expect"></a>[`scipy.stats.vonmises().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-vonmises-result-interval"></a>[`scipy.stats.vonmises().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-vonmises-result-isf"></a>[`scipy.stats.vonmises().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-vonmises-result-logcdf"></a>[`scipy.stats.vonmises().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-vonmises-result-logpdf"></a>[`scipy.stats.vonmises().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-vonmises-result-logsf"></a>[`scipy.stats.vonmises().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-vonmises-result-mean"></a>[`scipy.stats.vonmises().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-vonmises-result-median"></a>[`scipy.stats.vonmises().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-vonmises-result-moment"></a>[`scipy.stats.vonmises().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-vonmises-result-pdf"></a>[`scipy.stats.vonmises().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-vonmises-result-ppf"></a>[`scipy.stats.vonmises().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-vonmises-result-rvs"></a>[`scipy.stats.vonmises().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-vonmises-result-sf"></a>[`scipy.stats.vonmises().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-vonmises-result-stats"></a>[`scipy.stats.vonmises().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-vonmises-result-std"></a>[`scipy.stats.vonmises().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-vonmises-result-support"></a>[`scipy.stats.vonmises().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-vonmises-result-var"></a>[`scipy.stats.vonmises().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-vonmises-result-a"></a>`scipy.stats.vonmises().a`
- [ ] <a id="stats-vonmises-result-args"></a>[`scipy.stats.vonmises().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-vonmises-result-b"></a>`scipy.stats.vonmises().b`
- [ ] <a id="stats-vonmises-result-dist"></a>[`scipy.stats.vonmises().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-vonmises-result-kwds"></a>[`scipy.stats.vonmises().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-vonmises-result-random-state"></a>[`scipy.stats.vonmises().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-vonmises-result-class-getitem"></a>[`scipy.stats.vonmises().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-vonmises-result-init"></a>[`scipy.stats.vonmises().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
