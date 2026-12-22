# `scipy.stats.powerlognorm`

[All topics](../README.md) · [`scipy.stats.powerlognorm`](../reference/stats.md#stats-powerlognorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.powerlognorm(c, s, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-powerlognorm-rvs"></a>[`scipy.stats.powerlognorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-powerlognorm-pdf"></a>[`scipy.stats.powerlognorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-powerlognorm-logpdf"></a>[`scipy.stats.powerlognorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-powerlognorm-cdf"></a>[`scipy.stats.powerlognorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-powerlognorm-logcdf"></a>[`scipy.stats.powerlognorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-powerlognorm-sf"></a>[`scipy.stats.powerlognorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-powerlognorm-logsf"></a>[`scipy.stats.powerlognorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-powerlognorm-ppf"></a>[`scipy.stats.powerlognorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-powerlognorm-isf"></a>[`scipy.stats.powerlognorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-powerlognorm-moment"></a>[`scipy.stats.powerlognorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-powerlognorm-stats"></a>[`scipy.stats.powerlognorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-powerlognorm-entropy"></a>[`scipy.stats.powerlognorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-powerlognorm-fit"></a>[`scipy.stats.powerlognorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-powerlognorm-expect"></a>[`scipy.stats.powerlognorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-powerlognorm-median"></a>[`scipy.stats.powerlognorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-powerlognorm-mean"></a>[`scipy.stats.powerlognorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-powerlognorm-var"></a>[`scipy.stats.powerlognorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-powerlognorm-std"></a>[`scipy.stats.powerlognorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-powerlognorm-interval"></a>[`scipy.stats.powerlognorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlognorm.html#scipy.stats.powerlognorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-powerlognorm-fit-loc-scale"></a>[`scipy.stats.powerlognorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-powerlognorm-freeze"></a>[`scipy.stats.powerlognorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-powerlognorm-generic-moment"></a>[`scipy.stats.powerlognorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-powerlognorm-nnlf"></a>[`scipy.stats.powerlognorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-powerlognorm-support"></a>[`scipy.stats.powerlognorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-powerlognorm-vecentropy"></a>[`scipy.stats.powerlognorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-powerlognorm-a"></a>[`scipy.stats.powerlognorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-powerlognorm-b"></a>[`scipy.stats.powerlognorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-powerlognorm-badvalue"></a>[`scipy.stats.powerlognorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-powerlognorm-moment-type"></a>[`scipy.stats.powerlognorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-powerlognorm-name"></a>[`scipy.stats.powerlognorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-powerlognorm-numargs"></a>[`scipy.stats.powerlognorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-powerlognorm-random-state"></a>[`scipy.stats.powerlognorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-powerlognorm-shapes"></a>[`scipy.stats.powerlognorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-powerlognorm-xtol"></a>[`scipy.stats.powerlognorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-powerlognorm-call"></a>[`scipy.stats.powerlognorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-powerlognorm-getstate"></a>[`scipy.stats.powerlognorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-powerlognorm-init"></a>[`scipy.stats.powerlognorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-powerlognorm-setstate"></a>[`scipy.stats.powerlognorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-powerlognorm-result"></a>`scipy.stats.powerlognorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-powerlognorm-result-cdf"></a>[`scipy.stats.powerlognorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-powerlognorm-result-entropy"></a>[`scipy.stats.powerlognorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-powerlognorm-result-expect"></a>[`scipy.stats.powerlognorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-powerlognorm-result-interval"></a>[`scipy.stats.powerlognorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-powerlognorm-result-isf"></a>[`scipy.stats.powerlognorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-powerlognorm-result-logcdf"></a>[`scipy.stats.powerlognorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-powerlognorm-result-logpdf"></a>[`scipy.stats.powerlognorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-powerlognorm-result-logsf"></a>[`scipy.stats.powerlognorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-powerlognorm-result-mean"></a>[`scipy.stats.powerlognorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-powerlognorm-result-median"></a>[`scipy.stats.powerlognorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-powerlognorm-result-moment"></a>[`scipy.stats.powerlognorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-powerlognorm-result-pdf"></a>[`scipy.stats.powerlognorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-powerlognorm-result-ppf"></a>[`scipy.stats.powerlognorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-powerlognorm-result-rvs"></a>[`scipy.stats.powerlognorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-powerlognorm-result-sf"></a>[`scipy.stats.powerlognorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-powerlognorm-result-stats"></a>[`scipy.stats.powerlognorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-powerlognorm-result-std"></a>[`scipy.stats.powerlognorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-powerlognorm-result-support"></a>[`scipy.stats.powerlognorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-powerlognorm-result-var"></a>[`scipy.stats.powerlognorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-powerlognorm-result-a"></a>`scipy.stats.powerlognorm().a`
- [ ] <a id="stats-powerlognorm-result-args"></a>[`scipy.stats.powerlognorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-powerlognorm-result-b"></a>`scipy.stats.powerlognorm().b`
- [ ] <a id="stats-powerlognorm-result-dist"></a>[`scipy.stats.powerlognorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-powerlognorm-result-kwds"></a>[`scipy.stats.powerlognorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-powerlognorm-result-random-state"></a>[`scipy.stats.powerlognorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-powerlognorm-result-class-getitem"></a>[`scipy.stats.powerlognorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-powerlognorm-result-init"></a>[`scipy.stats.powerlognorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
