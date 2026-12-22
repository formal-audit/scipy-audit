# `scipy.stats.burr`

[All topics](../README.md) · [`scipy.stats.burr`](../reference/stats.md#stats-burr) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.burr(c, d, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-burr-rvs"></a>[`scipy.stats.burr.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-burr-pdf"></a>[`scipy.stats.burr.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-burr-logpdf"></a>[`scipy.stats.burr.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-burr-cdf"></a>[`scipy.stats.burr.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-burr-logcdf"></a>[`scipy.stats.burr.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-burr-sf"></a>[`scipy.stats.burr.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-burr-logsf"></a>[`scipy.stats.burr.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-burr-ppf"></a>[`scipy.stats.burr.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-burr-isf"></a>[`scipy.stats.burr.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-burr-moment"></a>[`scipy.stats.burr.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-burr-stats"></a>[`scipy.stats.burr.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-burr-entropy"></a>[`scipy.stats.burr.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-burr-fit"></a>[`scipy.stats.burr.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-burr-expect"></a>[`scipy.stats.burr.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-burr-median"></a>[`scipy.stats.burr.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-burr-mean"></a>[`scipy.stats.burr.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-burr-var"></a>[`scipy.stats.burr.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-burr-std"></a>[`scipy.stats.burr.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-burr-interval"></a>[`scipy.stats.burr.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr.html#scipy.stats.burr) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-burr-fit-loc-scale"></a>[`scipy.stats.burr.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-burr-freeze"></a>[`scipy.stats.burr.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-burr-generic-moment"></a>[`scipy.stats.burr.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-burr-nnlf"></a>[`scipy.stats.burr.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-burr-support"></a>[`scipy.stats.burr.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-burr-vecentropy"></a>[`scipy.stats.burr.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-burr-a"></a>[`scipy.stats.burr.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-burr-b"></a>[`scipy.stats.burr.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-burr-badvalue"></a>[`scipy.stats.burr.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-burr-moment-type"></a>[`scipy.stats.burr.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-burr-name"></a>[`scipy.stats.burr.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-burr-numargs"></a>[`scipy.stats.burr.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-burr-random-state"></a>[`scipy.stats.burr.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-burr-shapes"></a>[`scipy.stats.burr.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-burr-xtol"></a>[`scipy.stats.burr.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-burr-call"></a>[`scipy.stats.burr.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-burr-getstate"></a>[`scipy.stats.burr.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-burr-init"></a>[`scipy.stats.burr.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-burr-setstate"></a>[`scipy.stats.burr.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-burr-result"></a>`scipy.stats.burr()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-burr-result-cdf"></a>[`scipy.stats.burr().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-burr-result-entropy"></a>[`scipy.stats.burr().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-burr-result-expect"></a>[`scipy.stats.burr().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-burr-result-interval"></a>[`scipy.stats.burr().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-burr-result-isf"></a>[`scipy.stats.burr().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-burr-result-logcdf"></a>[`scipy.stats.burr().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-burr-result-logpdf"></a>[`scipy.stats.burr().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-burr-result-logsf"></a>[`scipy.stats.burr().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-burr-result-mean"></a>[`scipy.stats.burr().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-burr-result-median"></a>[`scipy.stats.burr().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-burr-result-moment"></a>[`scipy.stats.burr().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-burr-result-pdf"></a>[`scipy.stats.burr().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-burr-result-ppf"></a>[`scipy.stats.burr().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-burr-result-rvs"></a>[`scipy.stats.burr().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-burr-result-sf"></a>[`scipy.stats.burr().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-burr-result-stats"></a>[`scipy.stats.burr().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-burr-result-std"></a>[`scipy.stats.burr().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-burr-result-support"></a>[`scipy.stats.burr().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-burr-result-var"></a>[`scipy.stats.burr().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-burr-result-a"></a>`scipy.stats.burr().a`
- [ ] <a id="stats-burr-result-args"></a>[`scipy.stats.burr().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-burr-result-b"></a>`scipy.stats.burr().b`
- [ ] <a id="stats-burr-result-dist"></a>[`scipy.stats.burr().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-burr-result-kwds"></a>[`scipy.stats.burr().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-burr-result-random-state"></a>[`scipy.stats.burr().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-burr-result-class-getitem"></a>[`scipy.stats.burr().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-burr-result-init"></a>[`scipy.stats.burr().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
