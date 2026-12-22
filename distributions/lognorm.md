# `scipy.stats.lognorm`

[All topics](../README.md) · [`scipy.stats.lognorm`](../reference/stats.md#stats-lognorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.lognorm(s, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-lognorm-rvs"></a>[`scipy.stats.lognorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-lognorm-pdf"></a>[`scipy.stats.lognorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-lognorm-logpdf"></a>[`scipy.stats.lognorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-lognorm-cdf"></a>[`scipy.stats.lognorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-lognorm-logcdf"></a>[`scipy.stats.lognorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-lognorm-sf"></a>[`scipy.stats.lognorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-lognorm-logsf"></a>[`scipy.stats.lognorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-lognorm-ppf"></a>[`scipy.stats.lognorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-lognorm-isf"></a>[`scipy.stats.lognorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-lognorm-moment"></a>[`scipy.stats.lognorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-lognorm-stats"></a>[`scipy.stats.lognorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-lognorm-entropy"></a>[`scipy.stats.lognorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-lognorm-fit"></a>[`scipy.stats.lognorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-lognorm-expect"></a>[`scipy.stats.lognorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-lognorm-median"></a>[`scipy.stats.lognorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-lognorm-mean"></a>[`scipy.stats.lognorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-lognorm-var"></a>[`scipy.stats.lognorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-lognorm-std"></a>[`scipy.stats.lognorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-lognorm-interval"></a>[`scipy.stats.lognorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.lognorm.html#scipy.stats.lognorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-lognorm-fit-loc-scale"></a>[`scipy.stats.lognorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-lognorm-freeze"></a>[`scipy.stats.lognorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-lognorm-generic-moment"></a>[`scipy.stats.lognorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-lognorm-nnlf"></a>[`scipy.stats.lognorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-lognorm-support"></a>[`scipy.stats.lognorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-lognorm-vecentropy"></a>[`scipy.stats.lognorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-lognorm-a"></a>[`scipy.stats.lognorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-lognorm-b"></a>[`scipy.stats.lognorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-lognorm-badvalue"></a>[`scipy.stats.lognorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-lognorm-moment-type"></a>[`scipy.stats.lognorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-lognorm-name"></a>[`scipy.stats.lognorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-lognorm-numargs"></a>[`scipy.stats.lognorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-lognorm-random-state"></a>[`scipy.stats.lognorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-lognorm-shapes"></a>[`scipy.stats.lognorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-lognorm-xtol"></a>[`scipy.stats.lognorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-lognorm-call"></a>[`scipy.stats.lognorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-lognorm-getstate"></a>[`scipy.stats.lognorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-lognorm-init"></a>[`scipy.stats.lognorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-lognorm-setstate"></a>[`scipy.stats.lognorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-lognorm-result"></a>`scipy.stats.lognorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-lognorm-result-cdf"></a>[`scipy.stats.lognorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-lognorm-result-entropy"></a>[`scipy.stats.lognorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-lognorm-result-expect"></a>[`scipy.stats.lognorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-lognorm-result-interval"></a>[`scipy.stats.lognorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-lognorm-result-isf"></a>[`scipy.stats.lognorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-lognorm-result-logcdf"></a>[`scipy.stats.lognorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-lognorm-result-logpdf"></a>[`scipy.stats.lognorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-lognorm-result-logsf"></a>[`scipy.stats.lognorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-lognorm-result-mean"></a>[`scipy.stats.lognorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-lognorm-result-median"></a>[`scipy.stats.lognorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-lognorm-result-moment"></a>[`scipy.stats.lognorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-lognorm-result-pdf"></a>[`scipy.stats.lognorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-lognorm-result-ppf"></a>[`scipy.stats.lognorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-lognorm-result-rvs"></a>[`scipy.stats.lognorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-lognorm-result-sf"></a>[`scipy.stats.lognorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-lognorm-result-stats"></a>[`scipy.stats.lognorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-lognorm-result-std"></a>[`scipy.stats.lognorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-lognorm-result-support"></a>[`scipy.stats.lognorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-lognorm-result-var"></a>[`scipy.stats.lognorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-lognorm-result-a"></a>`scipy.stats.lognorm().a`
- [ ] <a id="stats-lognorm-result-args"></a>[`scipy.stats.lognorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-lognorm-result-b"></a>`scipy.stats.lognorm().b`
- [ ] <a id="stats-lognorm-result-dist"></a>[`scipy.stats.lognorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-lognorm-result-kwds"></a>[`scipy.stats.lognorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-lognorm-result-random-state"></a>[`scipy.stats.lognorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-lognorm-result-class-getitem"></a>[`scipy.stats.lognorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-lognorm-result-init"></a>[`scipy.stats.lognorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
