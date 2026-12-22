# `scipy.stats.gamma`

[All topics](../README.md) · [`scipy.stats.gamma`](../reference/stats.md#stats-gamma) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gamma(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gamma-rvs"></a>[`scipy.stats.gamma.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gamma-pdf"></a>[`scipy.stats.gamma.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gamma-logpdf"></a>[`scipy.stats.gamma.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gamma-cdf"></a>[`scipy.stats.gamma.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gamma-logcdf"></a>[`scipy.stats.gamma.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gamma-sf"></a>[`scipy.stats.gamma.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gamma-logsf"></a>[`scipy.stats.gamma.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gamma-ppf"></a>[`scipy.stats.gamma.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gamma-isf"></a>[`scipy.stats.gamma.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gamma-moment"></a>[`scipy.stats.gamma.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gamma-stats"></a>[`scipy.stats.gamma.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gamma-entropy"></a>[`scipy.stats.gamma.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gamma-fit"></a>[`scipy.stats.gamma.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gamma-expect"></a>[`scipy.stats.gamma.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gamma-median"></a>[`scipy.stats.gamma.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gamma-mean"></a>[`scipy.stats.gamma.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gamma-var"></a>[`scipy.stats.gamma.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gamma-std"></a>[`scipy.stats.gamma.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gamma-interval"></a>[`scipy.stats.gamma.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gamma.html#scipy.stats.gamma) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gamma-fit-loc-scale"></a>[`scipy.stats.gamma.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gamma-freeze"></a>[`scipy.stats.gamma.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gamma-generic-moment"></a>[`scipy.stats.gamma.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gamma-nnlf"></a>[`scipy.stats.gamma.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gamma-support"></a>[`scipy.stats.gamma.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gamma-vecentropy"></a>[`scipy.stats.gamma.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gamma-a"></a>[`scipy.stats.gamma.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gamma-b"></a>[`scipy.stats.gamma.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gamma-badvalue"></a>[`scipy.stats.gamma.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gamma-moment-type"></a>[`scipy.stats.gamma.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gamma-name"></a>[`scipy.stats.gamma.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gamma-numargs"></a>[`scipy.stats.gamma.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gamma-random-state"></a>[`scipy.stats.gamma.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gamma-shapes"></a>[`scipy.stats.gamma.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gamma-xtol"></a>[`scipy.stats.gamma.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gamma-call"></a>[`scipy.stats.gamma.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gamma-getstate"></a>[`scipy.stats.gamma.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gamma-init"></a>[`scipy.stats.gamma.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gamma-setstate"></a>[`scipy.stats.gamma.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gamma-result"></a>`scipy.stats.gamma()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gamma-result-cdf"></a>[`scipy.stats.gamma().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gamma-result-entropy"></a>[`scipy.stats.gamma().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gamma-result-expect"></a>[`scipy.stats.gamma().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gamma-result-interval"></a>[`scipy.stats.gamma().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gamma-result-isf"></a>[`scipy.stats.gamma().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gamma-result-logcdf"></a>[`scipy.stats.gamma().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gamma-result-logpdf"></a>[`scipy.stats.gamma().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gamma-result-logsf"></a>[`scipy.stats.gamma().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gamma-result-mean"></a>[`scipy.stats.gamma().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gamma-result-median"></a>[`scipy.stats.gamma().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gamma-result-moment"></a>[`scipy.stats.gamma().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gamma-result-pdf"></a>[`scipy.stats.gamma().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gamma-result-ppf"></a>[`scipy.stats.gamma().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gamma-result-rvs"></a>[`scipy.stats.gamma().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gamma-result-sf"></a>[`scipy.stats.gamma().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gamma-result-stats"></a>[`scipy.stats.gamma().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gamma-result-std"></a>[`scipy.stats.gamma().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gamma-result-support"></a>[`scipy.stats.gamma().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gamma-result-var"></a>[`scipy.stats.gamma().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gamma-result-a"></a>`scipy.stats.gamma().a`
- [ ] <a id="stats-gamma-result-args"></a>[`scipy.stats.gamma().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gamma-result-b"></a>`scipy.stats.gamma().b`
- [ ] <a id="stats-gamma-result-dist"></a>[`scipy.stats.gamma().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gamma-result-kwds"></a>[`scipy.stats.gamma().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gamma-result-random-state"></a>[`scipy.stats.gamma().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gamma-result-class-getitem"></a>[`scipy.stats.gamma().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gamma-result-init"></a>[`scipy.stats.gamma().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
