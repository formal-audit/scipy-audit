# `scipy.stats.anglit`

[All topics](../README.md) · [`scipy.stats.anglit`](../reference/stats.md#stats-anglit) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.anglit(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-anglit-rvs"></a>[`scipy.stats.anglit.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-anglit-pdf"></a>[`scipy.stats.anglit.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-anglit-logpdf"></a>[`scipy.stats.anglit.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-anglit-cdf"></a>[`scipy.stats.anglit.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-anglit-logcdf"></a>[`scipy.stats.anglit.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-anglit-sf"></a>[`scipy.stats.anglit.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-anglit-logsf"></a>[`scipy.stats.anglit.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-anglit-ppf"></a>[`scipy.stats.anglit.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-anglit-isf"></a>[`scipy.stats.anglit.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-anglit-moment"></a>[`scipy.stats.anglit.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-anglit-stats"></a>[`scipy.stats.anglit.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-anglit-entropy"></a>[`scipy.stats.anglit.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-anglit-fit"></a>[`scipy.stats.anglit.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-anglit-expect"></a>[`scipy.stats.anglit.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-anglit-median"></a>[`scipy.stats.anglit.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-anglit-mean"></a>[`scipy.stats.anglit.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-anglit-var"></a>[`scipy.stats.anglit.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-anglit-std"></a>[`scipy.stats.anglit.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-anglit-interval"></a>[`scipy.stats.anglit.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.anglit.html#scipy.stats.anglit) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-anglit-fit-loc-scale"></a>[`scipy.stats.anglit.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-anglit-freeze"></a>[`scipy.stats.anglit.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-anglit-generic-moment"></a>[`scipy.stats.anglit.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-anglit-nnlf"></a>[`scipy.stats.anglit.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-anglit-support"></a>[`scipy.stats.anglit.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-anglit-vecentropy"></a>[`scipy.stats.anglit.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-anglit-a"></a>[`scipy.stats.anglit.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-anglit-b"></a>[`scipy.stats.anglit.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-anglit-badvalue"></a>[`scipy.stats.anglit.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-anglit-moment-type"></a>[`scipy.stats.anglit.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-anglit-name"></a>[`scipy.stats.anglit.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-anglit-numargs"></a>[`scipy.stats.anglit.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-anglit-random-state"></a>[`scipy.stats.anglit.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-anglit-shapes"></a>[`scipy.stats.anglit.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-anglit-xtol"></a>[`scipy.stats.anglit.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-anglit-call"></a>[`scipy.stats.anglit.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-anglit-getstate"></a>[`scipy.stats.anglit.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-anglit-init"></a>[`scipy.stats.anglit.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-anglit-setstate"></a>[`scipy.stats.anglit.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-anglit-result"></a>`scipy.stats.anglit()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-anglit-result-cdf"></a>[`scipy.stats.anglit().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-anglit-result-entropy"></a>[`scipy.stats.anglit().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-anglit-result-expect"></a>[`scipy.stats.anglit().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-anglit-result-interval"></a>[`scipy.stats.anglit().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-anglit-result-isf"></a>[`scipy.stats.anglit().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-anglit-result-logcdf"></a>[`scipy.stats.anglit().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-anglit-result-logpdf"></a>[`scipy.stats.anglit().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-anglit-result-logsf"></a>[`scipy.stats.anglit().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-anglit-result-mean"></a>[`scipy.stats.anglit().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-anglit-result-median"></a>[`scipy.stats.anglit().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-anglit-result-moment"></a>[`scipy.stats.anglit().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-anglit-result-pdf"></a>[`scipy.stats.anglit().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-anglit-result-ppf"></a>[`scipy.stats.anglit().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-anglit-result-rvs"></a>[`scipy.stats.anglit().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-anglit-result-sf"></a>[`scipy.stats.anglit().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-anglit-result-stats"></a>[`scipy.stats.anglit().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-anglit-result-std"></a>[`scipy.stats.anglit().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-anglit-result-support"></a>[`scipy.stats.anglit().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-anglit-result-var"></a>[`scipy.stats.anglit().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-anglit-result-a"></a>`scipy.stats.anglit().a`
- [ ] <a id="stats-anglit-result-args"></a>[`scipy.stats.anglit().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-anglit-result-b"></a>`scipy.stats.anglit().b`
- [ ] <a id="stats-anglit-result-dist"></a>[`scipy.stats.anglit().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-anglit-result-kwds"></a>[`scipy.stats.anglit().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-anglit-result-random-state"></a>[`scipy.stats.anglit().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-anglit-result-class-getitem"></a>[`scipy.stats.anglit().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-anglit-result-init"></a>[`scipy.stats.anglit().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
