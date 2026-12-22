# `scipy.stats.wald`

[All topics](../README.md) · [`scipy.stats.wald`](../reference/stats.md#stats-wald) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.wald(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-wald-rvs"></a>[`scipy.stats.wald.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-wald-pdf"></a>[`scipy.stats.wald.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-wald-logpdf"></a>[`scipy.stats.wald.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-wald-cdf"></a>[`scipy.stats.wald.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-wald-logcdf"></a>[`scipy.stats.wald.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-wald-sf"></a>[`scipy.stats.wald.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-wald-logsf"></a>[`scipy.stats.wald.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-wald-ppf"></a>[`scipy.stats.wald.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-wald-isf"></a>[`scipy.stats.wald.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-wald-moment"></a>[`scipy.stats.wald.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-wald-stats"></a>[`scipy.stats.wald.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-wald-entropy"></a>[`scipy.stats.wald.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-wald-fit"></a>[`scipy.stats.wald.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-wald-expect"></a>[`scipy.stats.wald.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-wald-median"></a>[`scipy.stats.wald.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-wald-mean"></a>[`scipy.stats.wald.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-wald-var"></a>[`scipy.stats.wald.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-wald-std"></a>[`scipy.stats.wald.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-wald-interval"></a>[`scipy.stats.wald.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wald.html#scipy.stats.wald) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-wald-fit-loc-scale"></a>[`scipy.stats.wald.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-wald-freeze"></a>[`scipy.stats.wald.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-wald-generic-moment"></a>[`scipy.stats.wald.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-wald-nnlf"></a>[`scipy.stats.wald.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-wald-support"></a>[`scipy.stats.wald.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-wald-vecentropy"></a>[`scipy.stats.wald.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-wald-a"></a>[`scipy.stats.wald.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-wald-b"></a>[`scipy.stats.wald.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-wald-badvalue"></a>[`scipy.stats.wald.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-wald-moment-type"></a>[`scipy.stats.wald.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-wald-name"></a>[`scipy.stats.wald.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-wald-numargs"></a>[`scipy.stats.wald.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-wald-random-state"></a>[`scipy.stats.wald.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-wald-shapes"></a>[`scipy.stats.wald.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-wald-xtol"></a>[`scipy.stats.wald.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-wald-call"></a>[`scipy.stats.wald.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-wald-getstate"></a>[`scipy.stats.wald.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-wald-init"></a>[`scipy.stats.wald.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-wald-setstate"></a>[`scipy.stats.wald.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-wald-result"></a>`scipy.stats.wald()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-wald-result-cdf"></a>[`scipy.stats.wald().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-wald-result-entropy"></a>[`scipy.stats.wald().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-wald-result-expect"></a>[`scipy.stats.wald().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-wald-result-interval"></a>[`scipy.stats.wald().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-wald-result-isf"></a>[`scipy.stats.wald().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-wald-result-logcdf"></a>[`scipy.stats.wald().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-wald-result-logpdf"></a>[`scipy.stats.wald().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-wald-result-logsf"></a>[`scipy.stats.wald().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-wald-result-mean"></a>[`scipy.stats.wald().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-wald-result-median"></a>[`scipy.stats.wald().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-wald-result-moment"></a>[`scipy.stats.wald().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-wald-result-pdf"></a>[`scipy.stats.wald().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-wald-result-ppf"></a>[`scipy.stats.wald().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-wald-result-rvs"></a>[`scipy.stats.wald().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-wald-result-sf"></a>[`scipy.stats.wald().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-wald-result-stats"></a>[`scipy.stats.wald().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-wald-result-std"></a>[`scipy.stats.wald().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-wald-result-support"></a>[`scipy.stats.wald().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-wald-result-var"></a>[`scipy.stats.wald().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-wald-result-a"></a>`scipy.stats.wald().a`
- [ ] <a id="stats-wald-result-args"></a>[`scipy.stats.wald().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-wald-result-b"></a>`scipy.stats.wald().b`
- [ ] <a id="stats-wald-result-dist"></a>[`scipy.stats.wald().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-wald-result-kwds"></a>[`scipy.stats.wald().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-wald-result-random-state"></a>[`scipy.stats.wald().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-wald-result-class-getitem"></a>[`scipy.stats.wald().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-wald-result-init"></a>[`scipy.stats.wald().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
