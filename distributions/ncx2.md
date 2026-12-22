# `scipy.stats.ncx2`

[All topics](../README.md) · [`scipy.stats.ncx2`](../reference/stats.md#stats-ncx2) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.ncx2(df, nc, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-ncx2-rvs"></a>[`scipy.stats.ncx2.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-ncx2-pdf"></a>[`scipy.stats.ncx2.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-ncx2-logpdf"></a>[`scipy.stats.ncx2.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-ncx2-cdf"></a>[`scipy.stats.ncx2.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-ncx2-logcdf"></a>[`scipy.stats.ncx2.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-ncx2-sf"></a>[`scipy.stats.ncx2.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-ncx2-logsf"></a>[`scipy.stats.ncx2.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-ncx2-ppf"></a>[`scipy.stats.ncx2.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-ncx2-isf"></a>[`scipy.stats.ncx2.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-ncx2-moment"></a>[`scipy.stats.ncx2.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-ncx2-stats"></a>[`scipy.stats.ncx2.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-ncx2-entropy"></a>[`scipy.stats.ncx2.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-ncx2-fit"></a>[`scipy.stats.ncx2.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-ncx2-expect"></a>[`scipy.stats.ncx2.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-ncx2-median"></a>[`scipy.stats.ncx2.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-ncx2-mean"></a>[`scipy.stats.ncx2.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-ncx2-var"></a>[`scipy.stats.ncx2.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-ncx2-std"></a>[`scipy.stats.ncx2.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-ncx2-interval"></a>[`scipy.stats.ncx2.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncx2.html#scipy.stats.ncx2) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-ncx2-fit-loc-scale"></a>[`scipy.stats.ncx2.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-ncx2-freeze"></a>[`scipy.stats.ncx2.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-ncx2-generic-moment"></a>[`scipy.stats.ncx2.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-ncx2-nnlf"></a>[`scipy.stats.ncx2.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-ncx2-support"></a>[`scipy.stats.ncx2.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-ncx2-vecentropy"></a>[`scipy.stats.ncx2.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-ncx2-a"></a>[`scipy.stats.ncx2.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-ncx2-b"></a>[`scipy.stats.ncx2.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-ncx2-badvalue"></a>[`scipy.stats.ncx2.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-ncx2-moment-type"></a>[`scipy.stats.ncx2.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-ncx2-name"></a>[`scipy.stats.ncx2.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-ncx2-numargs"></a>[`scipy.stats.ncx2.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-ncx2-random-state"></a>[`scipy.stats.ncx2.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-ncx2-shapes"></a>[`scipy.stats.ncx2.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-ncx2-xtol"></a>[`scipy.stats.ncx2.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-ncx2-call"></a>[`scipy.stats.ncx2.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-ncx2-getstate"></a>[`scipy.stats.ncx2.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-ncx2-init"></a>[`scipy.stats.ncx2.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-ncx2-setstate"></a>[`scipy.stats.ncx2.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-ncx2-result"></a>`scipy.stats.ncx2()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-ncx2-result-cdf"></a>[`scipy.stats.ncx2().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-ncx2-result-entropy"></a>[`scipy.stats.ncx2().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-ncx2-result-expect"></a>[`scipy.stats.ncx2().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-ncx2-result-interval"></a>[`scipy.stats.ncx2().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-ncx2-result-isf"></a>[`scipy.stats.ncx2().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-ncx2-result-logcdf"></a>[`scipy.stats.ncx2().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-ncx2-result-logpdf"></a>[`scipy.stats.ncx2().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-ncx2-result-logsf"></a>[`scipy.stats.ncx2().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-ncx2-result-mean"></a>[`scipy.stats.ncx2().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-ncx2-result-median"></a>[`scipy.stats.ncx2().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-ncx2-result-moment"></a>[`scipy.stats.ncx2().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-ncx2-result-pdf"></a>[`scipy.stats.ncx2().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-ncx2-result-ppf"></a>[`scipy.stats.ncx2().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-ncx2-result-rvs"></a>[`scipy.stats.ncx2().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-ncx2-result-sf"></a>[`scipy.stats.ncx2().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-ncx2-result-stats"></a>[`scipy.stats.ncx2().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-ncx2-result-std"></a>[`scipy.stats.ncx2().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-ncx2-result-support"></a>[`scipy.stats.ncx2().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-ncx2-result-var"></a>[`scipy.stats.ncx2().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-ncx2-result-a"></a>`scipy.stats.ncx2().a`
- [ ] <a id="stats-ncx2-result-args"></a>[`scipy.stats.ncx2().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-ncx2-result-b"></a>`scipy.stats.ncx2().b`
- [ ] <a id="stats-ncx2-result-dist"></a>[`scipy.stats.ncx2().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-ncx2-result-kwds"></a>[`scipy.stats.ncx2().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-ncx2-result-random-state"></a>[`scipy.stats.ncx2().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-ncx2-result-class-getitem"></a>[`scipy.stats.ncx2().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-ncx2-result-init"></a>[`scipy.stats.ncx2().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
