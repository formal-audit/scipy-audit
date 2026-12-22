# `scipy.stats.foldnorm`

[All topics](../README.md) · [`scipy.stats.foldnorm`](../reference/stats.md#stats-foldnorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.foldnorm(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-foldnorm-rvs"></a>[`scipy.stats.foldnorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-foldnorm-pdf"></a>[`scipy.stats.foldnorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-foldnorm-logpdf"></a>[`scipy.stats.foldnorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-foldnorm-cdf"></a>[`scipy.stats.foldnorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-foldnorm-logcdf"></a>[`scipy.stats.foldnorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-foldnorm-sf"></a>[`scipy.stats.foldnorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-foldnorm-logsf"></a>[`scipy.stats.foldnorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-foldnorm-ppf"></a>[`scipy.stats.foldnorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-foldnorm-isf"></a>[`scipy.stats.foldnorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-foldnorm-moment"></a>[`scipy.stats.foldnorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-foldnorm-stats"></a>[`scipy.stats.foldnorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-foldnorm-entropy"></a>[`scipy.stats.foldnorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-foldnorm-fit"></a>[`scipy.stats.foldnorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-foldnorm-expect"></a>[`scipy.stats.foldnorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-foldnorm-median"></a>[`scipy.stats.foldnorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-foldnorm-mean"></a>[`scipy.stats.foldnorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-foldnorm-var"></a>[`scipy.stats.foldnorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-foldnorm-std"></a>[`scipy.stats.foldnorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-foldnorm-interval"></a>[`scipy.stats.foldnorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldnorm.html#scipy.stats.foldnorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-foldnorm-fit-loc-scale"></a>[`scipy.stats.foldnorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-foldnorm-freeze"></a>[`scipy.stats.foldnorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-foldnorm-generic-moment"></a>[`scipy.stats.foldnorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-foldnorm-nnlf"></a>[`scipy.stats.foldnorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-foldnorm-support"></a>[`scipy.stats.foldnorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-foldnorm-vecentropy"></a>[`scipy.stats.foldnorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-foldnorm-a"></a>[`scipy.stats.foldnorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-foldnorm-b"></a>[`scipy.stats.foldnorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-foldnorm-badvalue"></a>[`scipy.stats.foldnorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-foldnorm-moment-type"></a>[`scipy.stats.foldnorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-foldnorm-name"></a>[`scipy.stats.foldnorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-foldnorm-numargs"></a>[`scipy.stats.foldnorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-foldnorm-random-state"></a>[`scipy.stats.foldnorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-foldnorm-shapes"></a>[`scipy.stats.foldnorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-foldnorm-xtol"></a>[`scipy.stats.foldnorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-foldnorm-call"></a>[`scipy.stats.foldnorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-foldnorm-getstate"></a>[`scipy.stats.foldnorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-foldnorm-init"></a>[`scipy.stats.foldnorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-foldnorm-setstate"></a>[`scipy.stats.foldnorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-foldnorm-result"></a>`scipy.stats.foldnorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-foldnorm-result-cdf"></a>[`scipy.stats.foldnorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-foldnorm-result-entropy"></a>[`scipy.stats.foldnorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-foldnorm-result-expect"></a>[`scipy.stats.foldnorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-foldnorm-result-interval"></a>[`scipy.stats.foldnorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-foldnorm-result-isf"></a>[`scipy.stats.foldnorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-foldnorm-result-logcdf"></a>[`scipy.stats.foldnorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-foldnorm-result-logpdf"></a>[`scipy.stats.foldnorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-foldnorm-result-logsf"></a>[`scipy.stats.foldnorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-foldnorm-result-mean"></a>[`scipy.stats.foldnorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-foldnorm-result-median"></a>[`scipy.stats.foldnorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-foldnorm-result-moment"></a>[`scipy.stats.foldnorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-foldnorm-result-pdf"></a>[`scipy.stats.foldnorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-foldnorm-result-ppf"></a>[`scipy.stats.foldnorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-foldnorm-result-rvs"></a>[`scipy.stats.foldnorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-foldnorm-result-sf"></a>[`scipy.stats.foldnorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-foldnorm-result-stats"></a>[`scipy.stats.foldnorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-foldnorm-result-std"></a>[`scipy.stats.foldnorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-foldnorm-result-support"></a>[`scipy.stats.foldnorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-foldnorm-result-var"></a>[`scipy.stats.foldnorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-foldnorm-result-a"></a>`scipy.stats.foldnorm().a`
- [ ] <a id="stats-foldnorm-result-args"></a>[`scipy.stats.foldnorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-foldnorm-result-b"></a>`scipy.stats.foldnorm().b`
- [ ] <a id="stats-foldnorm-result-dist"></a>[`scipy.stats.foldnorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-foldnorm-result-kwds"></a>[`scipy.stats.foldnorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-foldnorm-result-random-state"></a>[`scipy.stats.foldnorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-foldnorm-result-class-getitem"></a>[`scipy.stats.foldnorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-foldnorm-result-init"></a>[`scipy.stats.foldnorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
