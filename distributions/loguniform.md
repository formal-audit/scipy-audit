# `scipy.stats.loguniform`

[All topics](../README.md) · [`scipy.stats.loguniform`](../reference/stats.md#stats-loguniform) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.loguniform(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-loguniform-rvs"></a>[`scipy.stats.loguniform.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-loguniform-pdf"></a>[`scipy.stats.loguniform.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-loguniform-logpdf"></a>[`scipy.stats.loguniform.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-loguniform-cdf"></a>[`scipy.stats.loguniform.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-loguniform-logcdf"></a>[`scipy.stats.loguniform.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-loguniform-sf"></a>[`scipy.stats.loguniform.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-loguniform-logsf"></a>[`scipy.stats.loguniform.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-loguniform-ppf"></a>[`scipy.stats.loguniform.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-loguniform-isf"></a>[`scipy.stats.loguniform.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-loguniform-moment"></a>[`scipy.stats.loguniform.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-loguniform-stats"></a>[`scipy.stats.loguniform.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-loguniform-entropy"></a>[`scipy.stats.loguniform.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-loguniform-fit"></a>[`scipy.stats.loguniform.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-loguniform-expect"></a>[`scipy.stats.loguniform.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-loguniform-median"></a>[`scipy.stats.loguniform.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-loguniform-mean"></a>[`scipy.stats.loguniform.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-loguniform-var"></a>[`scipy.stats.loguniform.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-loguniform-std"></a>[`scipy.stats.loguniform.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-loguniform-interval"></a>[`scipy.stats.loguniform.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loguniform.html#scipy.stats.loguniform) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-loguniform-fit-loc-scale"></a>[`scipy.stats.loguniform.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-loguniform-freeze"></a>[`scipy.stats.loguniform.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-loguniform-generic-moment"></a>[`scipy.stats.loguniform.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-loguniform-nnlf"></a>[`scipy.stats.loguniform.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-loguniform-support"></a>[`scipy.stats.loguniform.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-loguniform-vecentropy"></a>[`scipy.stats.loguniform.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-loguniform-a"></a>[`scipy.stats.loguniform.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-loguniform-b"></a>[`scipy.stats.loguniform.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-loguniform-badvalue"></a>[`scipy.stats.loguniform.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-loguniform-fit-note"></a>[`scipy.stats.loguniform.fit_note`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_continuous_distns.py#L9317)
- [ ] <a id="stats-loguniform-moment-type"></a>[`scipy.stats.loguniform.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-loguniform-name"></a>[`scipy.stats.loguniform.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-loguniform-numargs"></a>[`scipy.stats.loguniform.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-loguniform-random-state"></a>[`scipy.stats.loguniform.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-loguniform-shapes"></a>[`scipy.stats.loguniform.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-loguniform-xtol"></a>[`scipy.stats.loguniform.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-loguniform-call"></a>[`scipy.stats.loguniform.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-loguniform-getstate"></a>[`scipy.stats.loguniform.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-loguniform-init"></a>[`scipy.stats.loguniform.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-loguniform-setstate"></a>[`scipy.stats.loguniform.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-loguniform-result"></a>`scipy.stats.loguniform()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-loguniform-result-cdf"></a>[`scipy.stats.loguniform().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-loguniform-result-entropy"></a>[`scipy.stats.loguniform().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-loguniform-result-expect"></a>[`scipy.stats.loguniform().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-loguniform-result-interval"></a>[`scipy.stats.loguniform().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-loguniform-result-isf"></a>[`scipy.stats.loguniform().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-loguniform-result-logcdf"></a>[`scipy.stats.loguniform().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-loguniform-result-logpdf"></a>[`scipy.stats.loguniform().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-loguniform-result-logsf"></a>[`scipy.stats.loguniform().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-loguniform-result-mean"></a>[`scipy.stats.loguniform().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-loguniform-result-median"></a>[`scipy.stats.loguniform().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-loguniform-result-moment"></a>[`scipy.stats.loguniform().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-loguniform-result-pdf"></a>[`scipy.stats.loguniform().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-loguniform-result-ppf"></a>[`scipy.stats.loguniform().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-loguniform-result-rvs"></a>[`scipy.stats.loguniform().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-loguniform-result-sf"></a>[`scipy.stats.loguniform().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-loguniform-result-stats"></a>[`scipy.stats.loguniform().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-loguniform-result-std"></a>[`scipy.stats.loguniform().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-loguniform-result-support"></a>[`scipy.stats.loguniform().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-loguniform-result-var"></a>[`scipy.stats.loguniform().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-loguniform-result-a"></a>`scipy.stats.loguniform().a`
- [ ] <a id="stats-loguniform-result-args"></a>[`scipy.stats.loguniform().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-loguniform-result-b"></a>`scipy.stats.loguniform().b`
- [ ] <a id="stats-loguniform-result-dist"></a>[`scipy.stats.loguniform().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-loguniform-result-kwds"></a>[`scipy.stats.loguniform().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-loguniform-result-random-state"></a>[`scipy.stats.loguniform().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-loguniform-result-class-getitem"></a>[`scipy.stats.loguniform().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-loguniform-result-init"></a>[`scipy.stats.loguniform().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
