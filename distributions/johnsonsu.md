# `scipy.stats.johnsonsu`

[All topics](../README.md) · [`scipy.stats.johnsonsu`](../reference/stats.md#stats-johnsonsu) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.johnsonsu(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-johnsonsu-rvs"></a>[`scipy.stats.johnsonsu.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-johnsonsu-pdf"></a>[`scipy.stats.johnsonsu.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-johnsonsu-logpdf"></a>[`scipy.stats.johnsonsu.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-johnsonsu-cdf"></a>[`scipy.stats.johnsonsu.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-johnsonsu-logcdf"></a>[`scipy.stats.johnsonsu.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-johnsonsu-sf"></a>[`scipy.stats.johnsonsu.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-johnsonsu-logsf"></a>[`scipy.stats.johnsonsu.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-johnsonsu-ppf"></a>[`scipy.stats.johnsonsu.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-johnsonsu-isf"></a>[`scipy.stats.johnsonsu.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-johnsonsu-moment"></a>[`scipy.stats.johnsonsu.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-johnsonsu-stats"></a>[`scipy.stats.johnsonsu.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-johnsonsu-entropy"></a>[`scipy.stats.johnsonsu.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-johnsonsu-fit"></a>[`scipy.stats.johnsonsu.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-johnsonsu-expect"></a>[`scipy.stats.johnsonsu.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-johnsonsu-median"></a>[`scipy.stats.johnsonsu.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-johnsonsu-mean"></a>[`scipy.stats.johnsonsu.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-johnsonsu-var"></a>[`scipy.stats.johnsonsu.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-johnsonsu-std"></a>[`scipy.stats.johnsonsu.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-johnsonsu-interval"></a>[`scipy.stats.johnsonsu.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsu.html#scipy.stats.johnsonsu) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-johnsonsu-fit-loc-scale"></a>[`scipy.stats.johnsonsu.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-johnsonsu-freeze"></a>[`scipy.stats.johnsonsu.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-johnsonsu-generic-moment"></a>[`scipy.stats.johnsonsu.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-johnsonsu-nnlf"></a>[`scipy.stats.johnsonsu.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-johnsonsu-support"></a>[`scipy.stats.johnsonsu.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-johnsonsu-vecentropy"></a>[`scipy.stats.johnsonsu.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-johnsonsu-a"></a>[`scipy.stats.johnsonsu.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-johnsonsu-b"></a>[`scipy.stats.johnsonsu.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-johnsonsu-badvalue"></a>[`scipy.stats.johnsonsu.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-johnsonsu-moment-type"></a>[`scipy.stats.johnsonsu.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-johnsonsu-name"></a>[`scipy.stats.johnsonsu.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-johnsonsu-numargs"></a>[`scipy.stats.johnsonsu.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-johnsonsu-random-state"></a>[`scipy.stats.johnsonsu.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-johnsonsu-shapes"></a>[`scipy.stats.johnsonsu.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-johnsonsu-xtol"></a>[`scipy.stats.johnsonsu.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-johnsonsu-call"></a>[`scipy.stats.johnsonsu.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-johnsonsu-getstate"></a>[`scipy.stats.johnsonsu.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-johnsonsu-init"></a>[`scipy.stats.johnsonsu.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-johnsonsu-setstate"></a>[`scipy.stats.johnsonsu.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-johnsonsu-result"></a>`scipy.stats.johnsonsu()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-johnsonsu-result-cdf"></a>[`scipy.stats.johnsonsu().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-johnsonsu-result-entropy"></a>[`scipy.stats.johnsonsu().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-johnsonsu-result-expect"></a>[`scipy.stats.johnsonsu().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-johnsonsu-result-interval"></a>[`scipy.stats.johnsonsu().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-johnsonsu-result-isf"></a>[`scipy.stats.johnsonsu().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-johnsonsu-result-logcdf"></a>[`scipy.stats.johnsonsu().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-johnsonsu-result-logpdf"></a>[`scipy.stats.johnsonsu().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-johnsonsu-result-logsf"></a>[`scipy.stats.johnsonsu().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-johnsonsu-result-mean"></a>[`scipy.stats.johnsonsu().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-johnsonsu-result-median"></a>[`scipy.stats.johnsonsu().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-johnsonsu-result-moment"></a>[`scipy.stats.johnsonsu().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-johnsonsu-result-pdf"></a>[`scipy.stats.johnsonsu().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-johnsonsu-result-ppf"></a>[`scipy.stats.johnsonsu().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-johnsonsu-result-rvs"></a>[`scipy.stats.johnsonsu().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-johnsonsu-result-sf"></a>[`scipy.stats.johnsonsu().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-johnsonsu-result-stats"></a>[`scipy.stats.johnsonsu().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-johnsonsu-result-std"></a>[`scipy.stats.johnsonsu().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-johnsonsu-result-support"></a>[`scipy.stats.johnsonsu().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-johnsonsu-result-var"></a>[`scipy.stats.johnsonsu().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-johnsonsu-result-a"></a>`scipy.stats.johnsonsu().a`
- [ ] <a id="stats-johnsonsu-result-args"></a>[`scipy.stats.johnsonsu().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-johnsonsu-result-b"></a>`scipy.stats.johnsonsu().b`
- [ ] <a id="stats-johnsonsu-result-dist"></a>[`scipy.stats.johnsonsu().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-johnsonsu-result-kwds"></a>[`scipy.stats.johnsonsu().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-johnsonsu-result-random-state"></a>[`scipy.stats.johnsonsu().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-johnsonsu-result-class-getitem"></a>[`scipy.stats.johnsonsu().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-johnsonsu-result-init"></a>[`scipy.stats.johnsonsu().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
