# `scipy.stats.dpareto_lognorm`

[All topics](../README.md) · [`scipy.stats.dpareto_lognorm`](../reference/stats.md#stats-dpareto-lognorm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.dpareto_lognorm(u, s, a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-dpareto-lognorm-rvs"></a>[`scipy.stats.dpareto_lognorm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-dpareto-lognorm-pdf"></a>[`scipy.stats.dpareto_lognorm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-dpareto-lognorm-logpdf"></a>[`scipy.stats.dpareto_lognorm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-dpareto-lognorm-cdf"></a>[`scipy.stats.dpareto_lognorm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-dpareto-lognorm-logcdf"></a>[`scipy.stats.dpareto_lognorm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-dpareto-lognorm-sf"></a>[`scipy.stats.dpareto_lognorm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-dpareto-lognorm-logsf"></a>[`scipy.stats.dpareto_lognorm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-dpareto-lognorm-ppf"></a>[`scipy.stats.dpareto_lognorm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-dpareto-lognorm-isf"></a>[`scipy.stats.dpareto_lognorm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-dpareto-lognorm-moment"></a>[`scipy.stats.dpareto_lognorm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-dpareto-lognorm-stats"></a>[`scipy.stats.dpareto_lognorm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-dpareto-lognorm-entropy"></a>[`scipy.stats.dpareto_lognorm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-dpareto-lognorm-fit"></a>[`scipy.stats.dpareto_lognorm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-dpareto-lognorm-expect"></a>[`scipy.stats.dpareto_lognorm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-dpareto-lognorm-median"></a>[`scipy.stats.dpareto_lognorm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-dpareto-lognorm-mean"></a>[`scipy.stats.dpareto_lognorm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-dpareto-lognorm-var"></a>[`scipy.stats.dpareto_lognorm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-dpareto-lognorm-std"></a>[`scipy.stats.dpareto_lognorm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-dpareto-lognorm-interval"></a>[`scipy.stats.dpareto_lognorm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.dpareto_lognorm.html#scipy.stats.dpareto_lognorm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-dpareto-lognorm-fit-loc-scale"></a>[`scipy.stats.dpareto_lognorm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-dpareto-lognorm-freeze"></a>[`scipy.stats.dpareto_lognorm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-dpareto-lognorm-generic-moment"></a>[`scipy.stats.dpareto_lognorm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-dpareto-lognorm-nnlf"></a>[`scipy.stats.dpareto_lognorm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-dpareto-lognorm-support"></a>[`scipy.stats.dpareto_lognorm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-dpareto-lognorm-vecentropy"></a>[`scipy.stats.dpareto_lognorm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-dpareto-lognorm-a"></a>[`scipy.stats.dpareto_lognorm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-dpareto-lognorm-b"></a>[`scipy.stats.dpareto_lognorm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-dpareto-lognorm-badvalue"></a>[`scipy.stats.dpareto_lognorm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-dpareto-lognorm-moment-type"></a>[`scipy.stats.dpareto_lognorm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-dpareto-lognorm-name"></a>[`scipy.stats.dpareto_lognorm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-dpareto-lognorm-numargs"></a>[`scipy.stats.dpareto_lognorm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-dpareto-lognorm-random-state"></a>[`scipy.stats.dpareto_lognorm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-dpareto-lognorm-shapes"></a>[`scipy.stats.dpareto_lognorm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-dpareto-lognorm-xtol"></a>[`scipy.stats.dpareto_lognorm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-dpareto-lognorm-call"></a>[`scipy.stats.dpareto_lognorm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-dpareto-lognorm-getstate"></a>[`scipy.stats.dpareto_lognorm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-dpareto-lognorm-init"></a>[`scipy.stats.dpareto_lognorm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-dpareto-lognorm-setstate"></a>[`scipy.stats.dpareto_lognorm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-dpareto-lognorm-result"></a>`scipy.stats.dpareto_lognorm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-dpareto-lognorm-result-cdf"></a>[`scipy.stats.dpareto_lognorm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-dpareto-lognorm-result-entropy"></a>[`scipy.stats.dpareto_lognorm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-dpareto-lognorm-result-expect"></a>[`scipy.stats.dpareto_lognorm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-dpareto-lognorm-result-interval"></a>[`scipy.stats.dpareto_lognorm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-dpareto-lognorm-result-isf"></a>[`scipy.stats.dpareto_lognorm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-dpareto-lognorm-result-logcdf"></a>[`scipy.stats.dpareto_lognorm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-dpareto-lognorm-result-logpdf"></a>[`scipy.stats.dpareto_lognorm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-dpareto-lognorm-result-logsf"></a>[`scipy.stats.dpareto_lognorm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-dpareto-lognorm-result-mean"></a>[`scipy.stats.dpareto_lognorm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-dpareto-lognorm-result-median"></a>[`scipy.stats.dpareto_lognorm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-dpareto-lognorm-result-moment"></a>[`scipy.stats.dpareto_lognorm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-dpareto-lognorm-result-pdf"></a>[`scipy.stats.dpareto_lognorm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-dpareto-lognorm-result-ppf"></a>[`scipy.stats.dpareto_lognorm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-dpareto-lognorm-result-rvs"></a>[`scipy.stats.dpareto_lognorm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-dpareto-lognorm-result-sf"></a>[`scipy.stats.dpareto_lognorm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-dpareto-lognorm-result-stats"></a>[`scipy.stats.dpareto_lognorm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-dpareto-lognorm-result-std"></a>[`scipy.stats.dpareto_lognorm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-dpareto-lognorm-result-support"></a>[`scipy.stats.dpareto_lognorm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-dpareto-lognorm-result-var"></a>[`scipy.stats.dpareto_lognorm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-dpareto-lognorm-result-a"></a>`scipy.stats.dpareto_lognorm().a`
- [ ] <a id="stats-dpareto-lognorm-result-args"></a>[`scipy.stats.dpareto_lognorm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-dpareto-lognorm-result-b"></a>`scipy.stats.dpareto_lognorm().b`
- [ ] <a id="stats-dpareto-lognorm-result-dist"></a>[`scipy.stats.dpareto_lognorm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-dpareto-lognorm-result-kwds"></a>[`scipy.stats.dpareto_lognorm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-dpareto-lognorm-result-random-state"></a>[`scipy.stats.dpareto_lognorm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-dpareto-lognorm-result-class-getitem"></a>[`scipy.stats.dpareto_lognorm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-dpareto-lognorm-result-init"></a>[`scipy.stats.dpareto_lognorm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
