# `scipy.stats.studentized_range`

[All topics](../README.md) · [`scipy.stats.studentized_range`](../reference/stats.md#stats-studentized-range) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.studentized_range(k, df, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-studentized-range-rvs"></a>[`scipy.stats.studentized_range.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-studentized-range-pdf"></a>[`scipy.stats.studentized_range.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-studentized-range-logpdf"></a>[`scipy.stats.studentized_range.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-studentized-range-cdf"></a>[`scipy.stats.studentized_range.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-studentized-range-logcdf"></a>[`scipy.stats.studentized_range.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-studentized-range-sf"></a>[`scipy.stats.studentized_range.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-studentized-range-logsf"></a>[`scipy.stats.studentized_range.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-studentized-range-ppf"></a>[`scipy.stats.studentized_range.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-studentized-range-isf"></a>[`scipy.stats.studentized_range.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-studentized-range-moment"></a>[`scipy.stats.studentized_range.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-studentized-range-stats"></a>[`scipy.stats.studentized_range.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-studentized-range-entropy"></a>[`scipy.stats.studentized_range.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-studentized-range-fit"></a>[`scipy.stats.studentized_range.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-studentized-range-expect"></a>[`scipy.stats.studentized_range.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-studentized-range-median"></a>[`scipy.stats.studentized_range.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-studentized-range-mean"></a>[`scipy.stats.studentized_range.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-studentized-range-var"></a>[`scipy.stats.studentized_range.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-studentized-range-std"></a>[`scipy.stats.studentized_range.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-studentized-range-interval"></a>[`scipy.stats.studentized_range.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.studentized_range.html#scipy.stats.studentized_range) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-studentized-range-fit-loc-scale"></a>[`scipy.stats.studentized_range.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-studentized-range-freeze"></a>[`scipy.stats.studentized_range.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-studentized-range-generic-moment"></a>[`scipy.stats.studentized_range.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-studentized-range-nnlf"></a>[`scipy.stats.studentized_range.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-studentized-range-support"></a>[`scipy.stats.studentized_range.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-studentized-range-vecentropy"></a>[`scipy.stats.studentized_range.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-studentized-range-a"></a>[`scipy.stats.studentized_range.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-studentized-range-b"></a>[`scipy.stats.studentized_range.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-studentized-range-badvalue"></a>[`scipy.stats.studentized_range.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-studentized-range-moment-type"></a>[`scipy.stats.studentized_range.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-studentized-range-name"></a>[`scipy.stats.studentized_range.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-studentized-range-numargs"></a>[`scipy.stats.studentized_range.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-studentized-range-random-state"></a>[`scipy.stats.studentized_range.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-studentized-range-shapes"></a>[`scipy.stats.studentized_range.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-studentized-range-xtol"></a>[`scipy.stats.studentized_range.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-studentized-range-call"></a>[`scipy.stats.studentized_range.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-studentized-range-getstate"></a>[`scipy.stats.studentized_range.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-studentized-range-init"></a>[`scipy.stats.studentized_range.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-studentized-range-setstate"></a>[`scipy.stats.studentized_range.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-studentized-range-result"></a>`scipy.stats.studentized_range()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-studentized-range-result-cdf"></a>[`scipy.stats.studentized_range().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-studentized-range-result-entropy"></a>[`scipy.stats.studentized_range().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-studentized-range-result-expect"></a>[`scipy.stats.studentized_range().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-studentized-range-result-interval"></a>[`scipy.stats.studentized_range().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-studentized-range-result-isf"></a>[`scipy.stats.studentized_range().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-studentized-range-result-logcdf"></a>[`scipy.stats.studentized_range().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-studentized-range-result-logpdf"></a>[`scipy.stats.studentized_range().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-studentized-range-result-logsf"></a>[`scipy.stats.studentized_range().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-studentized-range-result-mean"></a>[`scipy.stats.studentized_range().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-studentized-range-result-median"></a>[`scipy.stats.studentized_range().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-studentized-range-result-moment"></a>[`scipy.stats.studentized_range().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-studentized-range-result-pdf"></a>[`scipy.stats.studentized_range().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-studentized-range-result-ppf"></a>[`scipy.stats.studentized_range().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-studentized-range-result-rvs"></a>[`scipy.stats.studentized_range().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-studentized-range-result-sf"></a>[`scipy.stats.studentized_range().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-studentized-range-result-stats"></a>[`scipy.stats.studentized_range().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-studentized-range-result-std"></a>[`scipy.stats.studentized_range().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-studentized-range-result-support"></a>[`scipy.stats.studentized_range().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-studentized-range-result-var"></a>[`scipy.stats.studentized_range().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-studentized-range-result-a"></a>`scipy.stats.studentized_range().a`
- [ ] <a id="stats-studentized-range-result-args"></a>[`scipy.stats.studentized_range().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-studentized-range-result-b"></a>`scipy.stats.studentized_range().b`
- [ ] <a id="stats-studentized-range-result-dist"></a>[`scipy.stats.studentized_range().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-studentized-range-result-kwds"></a>[`scipy.stats.studentized_range().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-studentized-range-result-random-state"></a>[`scipy.stats.studentized_range().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-studentized-range-result-class-getitem"></a>[`scipy.stats.studentized_range().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-studentized-range-result-init"></a>[`scipy.stats.studentized_range().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
