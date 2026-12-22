# `scipy.stats.rice`

[All topics](../README.md) · [`scipy.stats.rice`](../reference/stats.md#stats-rice) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.rice(b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rice-rvs"></a>[`scipy.stats.rice.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rice-pdf"></a>[`scipy.stats.rice.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rice-logpdf"></a>[`scipy.stats.rice.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rice-cdf"></a>[`scipy.stats.rice.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rice-logcdf"></a>[`scipy.stats.rice.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rice-sf"></a>[`scipy.stats.rice.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rice-logsf"></a>[`scipy.stats.rice.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rice-ppf"></a>[`scipy.stats.rice.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rice-isf"></a>[`scipy.stats.rice.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rice-moment"></a>[`scipy.stats.rice.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rice-stats"></a>[`scipy.stats.rice.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rice-entropy"></a>[`scipy.stats.rice.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rice-fit"></a>[`scipy.stats.rice.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-rice-expect"></a>[`scipy.stats.rice.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rice-median"></a>[`scipy.stats.rice.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rice-mean"></a>[`scipy.stats.rice.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rice-var"></a>[`scipy.stats.rice.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-rice-std"></a>[`scipy.stats.rice.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rice-interval"></a>[`scipy.stats.rice.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rice.html#scipy.stats.rice) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-rice-fit-loc-scale"></a>[`scipy.stats.rice.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-rice-freeze"></a>[`scipy.stats.rice.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rice-generic-moment"></a>[`scipy.stats.rice.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-rice-nnlf"></a>[`scipy.stats.rice.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-rice-support"></a>[`scipy.stats.rice.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rice-vecentropy"></a>[`scipy.stats.rice.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rice-a"></a>[`scipy.stats.rice.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-rice-b"></a>[`scipy.stats.rice.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-rice-badvalue"></a>[`scipy.stats.rice.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-rice-moment-type"></a>[`scipy.stats.rice.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-rice-name"></a>[`scipy.stats.rice.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-rice-numargs"></a>[`scipy.stats.rice.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rice-random-state"></a>[`scipy.stats.rice.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-rice-shapes"></a>[`scipy.stats.rice.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-rice-xtol"></a>[`scipy.stats.rice.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rice-call"></a>[`scipy.stats.rice.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-rice-getstate"></a>[`scipy.stats.rice.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-rice-init"></a>[`scipy.stats.rice.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-rice-setstate"></a>[`scipy.stats.rice.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-rice-result"></a>`scipy.stats.rice()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-rice-result-cdf"></a>[`scipy.stats.rice().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rice-result-entropy"></a>[`scipy.stats.rice().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rice-result-expect"></a>[`scipy.stats.rice().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rice-result-interval"></a>[`scipy.stats.rice().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rice-result-isf"></a>[`scipy.stats.rice().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rice-result-logcdf"></a>[`scipy.stats.rice().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rice-result-logpdf"></a>[`scipy.stats.rice().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rice-result-logsf"></a>[`scipy.stats.rice().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rice-result-mean"></a>[`scipy.stats.rice().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rice-result-median"></a>[`scipy.stats.rice().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rice-result-moment"></a>[`scipy.stats.rice().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rice-result-pdf"></a>[`scipy.stats.rice().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rice-result-ppf"></a>[`scipy.stats.rice().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rice-result-rvs"></a>[`scipy.stats.rice().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rice-result-sf"></a>[`scipy.stats.rice().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rice-result-stats"></a>[`scipy.stats.rice().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rice-result-std"></a>[`scipy.stats.rice().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rice-result-support"></a>[`scipy.stats.rice().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rice-result-var"></a>[`scipy.stats.rice().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-rice-result-a"></a>`scipy.stats.rice().a`
- [ ] <a id="stats-rice-result-args"></a>[`scipy.stats.rice().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-rice-result-b"></a>`scipy.stats.rice().b`
- [ ] <a id="stats-rice-result-dist"></a>[`scipy.stats.rice().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-rice-result-kwds"></a>[`scipy.stats.rice().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-rice-result-random-state"></a>[`scipy.stats.rice().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-rice-result-class-getitem"></a>[`scipy.stats.rice().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-rice-result-init"></a>[`scipy.stats.rice().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
