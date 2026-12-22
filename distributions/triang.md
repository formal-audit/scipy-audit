# `scipy.stats.triang`

[All topics](../README.md) · [`scipy.stats.triang`](../reference/stats.md#stats-triang) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.triang(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-triang-rvs"></a>[`scipy.stats.triang.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-triang-pdf"></a>[`scipy.stats.triang.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-triang-logpdf"></a>[`scipy.stats.triang.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-triang-cdf"></a>[`scipy.stats.triang.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-triang-logcdf"></a>[`scipy.stats.triang.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-triang-sf"></a>[`scipy.stats.triang.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-triang-logsf"></a>[`scipy.stats.triang.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-triang-ppf"></a>[`scipy.stats.triang.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-triang-isf"></a>[`scipy.stats.triang.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-triang-moment"></a>[`scipy.stats.triang.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-triang-stats"></a>[`scipy.stats.triang.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-triang-entropy"></a>[`scipy.stats.triang.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-triang-fit"></a>[`scipy.stats.triang.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-triang-expect"></a>[`scipy.stats.triang.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-triang-median"></a>[`scipy.stats.triang.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-triang-mean"></a>[`scipy.stats.triang.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-triang-var"></a>[`scipy.stats.triang.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-triang-std"></a>[`scipy.stats.triang.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-triang-interval"></a>[`scipy.stats.triang.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.triang.html#scipy.stats.triang) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-triang-fit-loc-scale"></a>[`scipy.stats.triang.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-triang-freeze"></a>[`scipy.stats.triang.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-triang-generic-moment"></a>[`scipy.stats.triang.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-triang-nnlf"></a>[`scipy.stats.triang.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-triang-support"></a>[`scipy.stats.triang.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-triang-vecentropy"></a>[`scipy.stats.triang.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-triang-a"></a>[`scipy.stats.triang.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-triang-b"></a>[`scipy.stats.triang.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-triang-badvalue"></a>[`scipy.stats.triang.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-triang-moment-type"></a>[`scipy.stats.triang.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-triang-name"></a>[`scipy.stats.triang.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-triang-numargs"></a>[`scipy.stats.triang.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-triang-random-state"></a>[`scipy.stats.triang.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-triang-shapes"></a>[`scipy.stats.triang.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-triang-xtol"></a>[`scipy.stats.triang.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-triang-call"></a>[`scipy.stats.triang.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-triang-getstate"></a>[`scipy.stats.triang.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-triang-init"></a>[`scipy.stats.triang.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-triang-setstate"></a>[`scipy.stats.triang.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-triang-result"></a>`scipy.stats.triang()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-triang-result-cdf"></a>[`scipy.stats.triang().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-triang-result-entropy"></a>[`scipy.stats.triang().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-triang-result-expect"></a>[`scipy.stats.triang().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-triang-result-interval"></a>[`scipy.stats.triang().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-triang-result-isf"></a>[`scipy.stats.triang().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-triang-result-logcdf"></a>[`scipy.stats.triang().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-triang-result-logpdf"></a>[`scipy.stats.triang().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-triang-result-logsf"></a>[`scipy.stats.triang().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-triang-result-mean"></a>[`scipy.stats.triang().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-triang-result-median"></a>[`scipy.stats.triang().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-triang-result-moment"></a>[`scipy.stats.triang().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-triang-result-pdf"></a>[`scipy.stats.triang().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-triang-result-ppf"></a>[`scipy.stats.triang().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-triang-result-rvs"></a>[`scipy.stats.triang().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-triang-result-sf"></a>[`scipy.stats.triang().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-triang-result-stats"></a>[`scipy.stats.triang().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-triang-result-std"></a>[`scipy.stats.triang().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-triang-result-support"></a>[`scipy.stats.triang().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-triang-result-var"></a>[`scipy.stats.triang().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-triang-result-a"></a>`scipy.stats.triang().a`
- [ ] <a id="stats-triang-result-args"></a>[`scipy.stats.triang().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-triang-result-b"></a>`scipy.stats.triang().b`
- [ ] <a id="stats-triang-result-dist"></a>[`scipy.stats.triang().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-triang-result-kwds"></a>[`scipy.stats.triang().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-triang-result-random-state"></a>[`scipy.stats.triang().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-triang-result-class-getitem"></a>[`scipy.stats.triang().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-triang-result-init"></a>[`scipy.stats.triang().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
