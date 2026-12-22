# `scipy.stats.ncf`

[All topics](../README.md) · [`scipy.stats.ncf`](../reference/stats.md#stats-ncf) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.ncf(dfn, dfd, nc, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-ncf-rvs"></a>[`scipy.stats.ncf.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-ncf-pdf"></a>[`scipy.stats.ncf.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-ncf-logpdf"></a>[`scipy.stats.ncf.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-ncf-cdf"></a>[`scipy.stats.ncf.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-ncf-logcdf"></a>[`scipy.stats.ncf.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-ncf-sf"></a>[`scipy.stats.ncf.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-ncf-logsf"></a>[`scipy.stats.ncf.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-ncf-ppf"></a>[`scipy.stats.ncf.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-ncf-isf"></a>[`scipy.stats.ncf.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-ncf-moment"></a>[`scipy.stats.ncf.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-ncf-stats"></a>[`scipy.stats.ncf.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-ncf-entropy"></a>[`scipy.stats.ncf.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-ncf-fit"></a>[`scipy.stats.ncf.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-ncf-expect"></a>[`scipy.stats.ncf.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-ncf-median"></a>[`scipy.stats.ncf.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-ncf-mean"></a>[`scipy.stats.ncf.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-ncf-var"></a>[`scipy.stats.ncf.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-ncf-std"></a>[`scipy.stats.ncf.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-ncf-interval"></a>[`scipy.stats.ncf.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ncf.html#scipy.stats.ncf) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-ncf-fit-loc-scale"></a>[`scipy.stats.ncf.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-ncf-freeze"></a>[`scipy.stats.ncf.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-ncf-generic-moment"></a>[`scipy.stats.ncf.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-ncf-nnlf"></a>[`scipy.stats.ncf.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-ncf-support"></a>[`scipy.stats.ncf.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-ncf-vecentropy"></a>[`scipy.stats.ncf.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-ncf-a"></a>[`scipy.stats.ncf.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-ncf-b"></a>[`scipy.stats.ncf.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-ncf-badvalue"></a>[`scipy.stats.ncf.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-ncf-moment-type"></a>[`scipy.stats.ncf.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-ncf-name"></a>[`scipy.stats.ncf.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-ncf-numargs"></a>[`scipy.stats.ncf.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-ncf-random-state"></a>[`scipy.stats.ncf.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-ncf-shapes"></a>[`scipy.stats.ncf.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-ncf-xtol"></a>[`scipy.stats.ncf.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-ncf-call"></a>[`scipy.stats.ncf.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-ncf-getstate"></a>[`scipy.stats.ncf.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-ncf-init"></a>[`scipy.stats.ncf.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-ncf-setstate"></a>[`scipy.stats.ncf.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-ncf-result"></a>`scipy.stats.ncf()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-ncf-result-cdf"></a>[`scipy.stats.ncf().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-ncf-result-entropy"></a>[`scipy.stats.ncf().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-ncf-result-expect"></a>[`scipy.stats.ncf().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-ncf-result-interval"></a>[`scipy.stats.ncf().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-ncf-result-isf"></a>[`scipy.stats.ncf().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-ncf-result-logcdf"></a>[`scipy.stats.ncf().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-ncf-result-logpdf"></a>[`scipy.stats.ncf().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-ncf-result-logsf"></a>[`scipy.stats.ncf().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-ncf-result-mean"></a>[`scipy.stats.ncf().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-ncf-result-median"></a>[`scipy.stats.ncf().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-ncf-result-moment"></a>[`scipy.stats.ncf().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-ncf-result-pdf"></a>[`scipy.stats.ncf().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-ncf-result-ppf"></a>[`scipy.stats.ncf().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-ncf-result-rvs"></a>[`scipy.stats.ncf().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-ncf-result-sf"></a>[`scipy.stats.ncf().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-ncf-result-stats"></a>[`scipy.stats.ncf().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-ncf-result-std"></a>[`scipy.stats.ncf().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-ncf-result-support"></a>[`scipy.stats.ncf().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-ncf-result-var"></a>[`scipy.stats.ncf().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-ncf-result-a"></a>`scipy.stats.ncf().a`
- [ ] <a id="stats-ncf-result-args"></a>[`scipy.stats.ncf().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-ncf-result-b"></a>`scipy.stats.ncf().b`
- [ ] <a id="stats-ncf-result-dist"></a>[`scipy.stats.ncf().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-ncf-result-kwds"></a>[`scipy.stats.ncf().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-ncf-result-random-state"></a>[`scipy.stats.ncf().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-ncf-result-class-getitem"></a>[`scipy.stats.ncf().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-ncf-result-init"></a>[`scipy.stats.ncf().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
