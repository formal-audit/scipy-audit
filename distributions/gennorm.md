# `scipy.stats.gennorm`

[All topics](../README.md) · [`scipy.stats.gennorm`](../reference/stats.md#stats-gennorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gennorm(beta, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gennorm-rvs"></a>[`scipy.stats.gennorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gennorm-pdf"></a>[`scipy.stats.gennorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gennorm-logpdf"></a>[`scipy.stats.gennorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gennorm-cdf"></a>[`scipy.stats.gennorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gennorm-logcdf"></a>[`scipy.stats.gennorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gennorm-sf"></a>[`scipy.stats.gennorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gennorm-logsf"></a>[`scipy.stats.gennorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gennorm-ppf"></a>[`scipy.stats.gennorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gennorm-isf"></a>[`scipy.stats.gennorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gennorm-moment"></a>[`scipy.stats.gennorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gennorm-stats"></a>[`scipy.stats.gennorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gennorm-entropy"></a>[`scipy.stats.gennorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gennorm-fit"></a>[`scipy.stats.gennorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gennorm-expect"></a>[`scipy.stats.gennorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gennorm-median"></a>[`scipy.stats.gennorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gennorm-mean"></a>[`scipy.stats.gennorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gennorm-var"></a>[`scipy.stats.gennorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gennorm-std"></a>[`scipy.stats.gennorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gennorm-interval"></a>[`scipy.stats.gennorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gennorm.html#scipy.stats.gennorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gennorm-fit-loc-scale"></a>[`scipy.stats.gennorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gennorm-freeze"></a>[`scipy.stats.gennorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gennorm-generic-moment"></a>[`scipy.stats.gennorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gennorm-nnlf"></a>[`scipy.stats.gennorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gennorm-support"></a>[`scipy.stats.gennorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gennorm-vecentropy"></a>[`scipy.stats.gennorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gennorm-a"></a>[`scipy.stats.gennorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gennorm-b"></a>[`scipy.stats.gennorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gennorm-badvalue"></a>[`scipy.stats.gennorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gennorm-moment-type"></a>[`scipy.stats.gennorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gennorm-name"></a>[`scipy.stats.gennorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gennorm-numargs"></a>[`scipy.stats.gennorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gennorm-random-state"></a>[`scipy.stats.gennorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gennorm-shapes"></a>[`scipy.stats.gennorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gennorm-xtol"></a>[`scipy.stats.gennorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gennorm-call"></a>[`scipy.stats.gennorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gennorm-getstate"></a>[`scipy.stats.gennorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gennorm-init"></a>[`scipy.stats.gennorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gennorm-setstate"></a>[`scipy.stats.gennorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gennorm-result"></a>`scipy.stats.gennorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gennorm-result-cdf"></a>[`scipy.stats.gennorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gennorm-result-entropy"></a>[`scipy.stats.gennorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gennorm-result-expect"></a>[`scipy.stats.gennorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gennorm-result-interval"></a>[`scipy.stats.gennorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gennorm-result-isf"></a>[`scipy.stats.gennorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gennorm-result-logcdf"></a>[`scipy.stats.gennorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gennorm-result-logpdf"></a>[`scipy.stats.gennorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gennorm-result-logsf"></a>[`scipy.stats.gennorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gennorm-result-mean"></a>[`scipy.stats.gennorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gennorm-result-median"></a>[`scipy.stats.gennorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gennorm-result-moment"></a>[`scipy.stats.gennorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gennorm-result-pdf"></a>[`scipy.stats.gennorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gennorm-result-ppf"></a>[`scipy.stats.gennorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gennorm-result-rvs"></a>[`scipy.stats.gennorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gennorm-result-sf"></a>[`scipy.stats.gennorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gennorm-result-stats"></a>[`scipy.stats.gennorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gennorm-result-std"></a>[`scipy.stats.gennorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gennorm-result-support"></a>[`scipy.stats.gennorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gennorm-result-var"></a>[`scipy.stats.gennorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gennorm-result-a"></a>`scipy.stats.gennorm().a`
- [ ] <a id="stats-gennorm-result-args"></a>[`scipy.stats.gennorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gennorm-result-b"></a>`scipy.stats.gennorm().b`
- [ ] <a id="stats-gennorm-result-dist"></a>[`scipy.stats.gennorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gennorm-result-kwds"></a>[`scipy.stats.gennorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gennorm-result-random-state"></a>[`scipy.stats.gennorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gennorm-result-class-getitem"></a>[`scipy.stats.gennorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gennorm-result-init"></a>[`scipy.stats.gennorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
