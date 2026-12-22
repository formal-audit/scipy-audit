# `scipy.stats.arcsine`

[All topics](../README.md) · [`scipy.stats.arcsine`](../reference/stats.md#stats-arcsine) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.arcsine(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-arcsine-rvs"></a>[`scipy.stats.arcsine.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-arcsine-pdf"></a>[`scipy.stats.arcsine.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-arcsine-logpdf"></a>[`scipy.stats.arcsine.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-arcsine-cdf"></a>[`scipy.stats.arcsine.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-arcsine-logcdf"></a>[`scipy.stats.arcsine.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-arcsine-sf"></a>[`scipy.stats.arcsine.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-arcsine-logsf"></a>[`scipy.stats.arcsine.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-arcsine-ppf"></a>[`scipy.stats.arcsine.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-arcsine-isf"></a>[`scipy.stats.arcsine.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-arcsine-moment"></a>[`scipy.stats.arcsine.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-arcsine-stats"></a>[`scipy.stats.arcsine.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-arcsine-entropy"></a>[`scipy.stats.arcsine.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-arcsine-fit"></a>[`scipy.stats.arcsine.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-arcsine-expect"></a>[`scipy.stats.arcsine.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-arcsine-median"></a>[`scipy.stats.arcsine.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-arcsine-mean"></a>[`scipy.stats.arcsine.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-arcsine-var"></a>[`scipy.stats.arcsine.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-arcsine-std"></a>[`scipy.stats.arcsine.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-arcsine-interval"></a>[`scipy.stats.arcsine.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.arcsine.html#scipy.stats.arcsine) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-arcsine-fit-loc-scale"></a>[`scipy.stats.arcsine.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-arcsine-freeze"></a>[`scipy.stats.arcsine.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-arcsine-generic-moment"></a>[`scipy.stats.arcsine.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-arcsine-nnlf"></a>[`scipy.stats.arcsine.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-arcsine-support"></a>[`scipy.stats.arcsine.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-arcsine-vecentropy"></a>[`scipy.stats.arcsine.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-arcsine-a"></a>[`scipy.stats.arcsine.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-arcsine-b"></a>[`scipy.stats.arcsine.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-arcsine-badvalue"></a>[`scipy.stats.arcsine.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-arcsine-moment-type"></a>[`scipy.stats.arcsine.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-arcsine-name"></a>[`scipy.stats.arcsine.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-arcsine-numargs"></a>[`scipy.stats.arcsine.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-arcsine-random-state"></a>[`scipy.stats.arcsine.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-arcsine-shapes"></a>[`scipy.stats.arcsine.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-arcsine-xtol"></a>[`scipy.stats.arcsine.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-arcsine-call"></a>[`scipy.stats.arcsine.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-arcsine-getstate"></a>[`scipy.stats.arcsine.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-arcsine-init"></a>[`scipy.stats.arcsine.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-arcsine-setstate"></a>[`scipy.stats.arcsine.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-arcsine-result"></a>`scipy.stats.arcsine()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-arcsine-result-cdf"></a>[`scipy.stats.arcsine().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-arcsine-result-entropy"></a>[`scipy.stats.arcsine().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-arcsine-result-expect"></a>[`scipy.stats.arcsine().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-arcsine-result-interval"></a>[`scipy.stats.arcsine().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-arcsine-result-isf"></a>[`scipy.stats.arcsine().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-arcsine-result-logcdf"></a>[`scipy.stats.arcsine().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-arcsine-result-logpdf"></a>[`scipy.stats.arcsine().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-arcsine-result-logsf"></a>[`scipy.stats.arcsine().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-arcsine-result-mean"></a>[`scipy.stats.arcsine().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-arcsine-result-median"></a>[`scipy.stats.arcsine().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-arcsine-result-moment"></a>[`scipy.stats.arcsine().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-arcsine-result-pdf"></a>[`scipy.stats.arcsine().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-arcsine-result-ppf"></a>[`scipy.stats.arcsine().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-arcsine-result-rvs"></a>[`scipy.stats.arcsine().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-arcsine-result-sf"></a>[`scipy.stats.arcsine().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-arcsine-result-stats"></a>[`scipy.stats.arcsine().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-arcsine-result-std"></a>[`scipy.stats.arcsine().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-arcsine-result-support"></a>[`scipy.stats.arcsine().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-arcsine-result-var"></a>[`scipy.stats.arcsine().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-arcsine-result-a"></a>`scipy.stats.arcsine().a`
- [ ] <a id="stats-arcsine-result-args"></a>[`scipy.stats.arcsine().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-arcsine-result-b"></a>`scipy.stats.arcsine().b`
- [ ] <a id="stats-arcsine-result-dist"></a>[`scipy.stats.arcsine().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-arcsine-result-kwds"></a>[`scipy.stats.arcsine().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-arcsine-result-random-state"></a>[`scipy.stats.arcsine().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-arcsine-result-class-getitem"></a>[`scipy.stats.arcsine().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-arcsine-result-init"></a>[`scipy.stats.arcsine().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
