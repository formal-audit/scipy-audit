# `scipy.stats.f`

[All topics](../README.md) · [`scipy.stats.f`](../reference/stats.md#stats-f) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.f(dfn, dfd, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-f-rvs"></a>[`scipy.stats.f.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-f-pdf"></a>[`scipy.stats.f.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-f-logpdf"></a>[`scipy.stats.f.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-f-cdf"></a>[`scipy.stats.f.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-f-logcdf"></a>[`scipy.stats.f.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-f-sf"></a>[`scipy.stats.f.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-f-logsf"></a>[`scipy.stats.f.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-f-ppf"></a>[`scipy.stats.f.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-f-isf"></a>[`scipy.stats.f.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-f-moment"></a>[`scipy.stats.f.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-f-stats"></a>[`scipy.stats.f.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-f-entropy"></a>[`scipy.stats.f.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-f-fit"></a>[`scipy.stats.f.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-f-expect"></a>[`scipy.stats.f.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-f-median"></a>[`scipy.stats.f.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-f-mean"></a>[`scipy.stats.f.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-f-var"></a>[`scipy.stats.f.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-f-std"></a>[`scipy.stats.f.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-f-interval"></a>[`scipy.stats.f.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f.html#scipy.stats.f) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-f-fit-loc-scale"></a>[`scipy.stats.f.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-f-freeze"></a>[`scipy.stats.f.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-f-generic-moment"></a>[`scipy.stats.f.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-f-nnlf"></a>[`scipy.stats.f.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-f-support"></a>[`scipy.stats.f.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-f-vecentropy"></a>[`scipy.stats.f.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-f-a"></a>[`scipy.stats.f.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-f-b"></a>[`scipy.stats.f.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-f-badvalue"></a>[`scipy.stats.f.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-f-moment-type"></a>[`scipy.stats.f.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-f-name"></a>[`scipy.stats.f.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-f-numargs"></a>[`scipy.stats.f.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-f-random-state"></a>[`scipy.stats.f.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-f-shapes"></a>[`scipy.stats.f.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-f-xtol"></a>[`scipy.stats.f.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-f-call"></a>[`scipy.stats.f.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-f-getstate"></a>[`scipy.stats.f.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-f-init"></a>[`scipy.stats.f.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-f-setstate"></a>[`scipy.stats.f.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-f-result"></a>`scipy.stats.f()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-f-result-cdf"></a>[`scipy.stats.f().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-f-result-entropy"></a>[`scipy.stats.f().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-f-result-expect"></a>[`scipy.stats.f().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-f-result-interval"></a>[`scipy.stats.f().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-f-result-isf"></a>[`scipy.stats.f().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-f-result-logcdf"></a>[`scipy.stats.f().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-f-result-logpdf"></a>[`scipy.stats.f().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-f-result-logsf"></a>[`scipy.stats.f().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-f-result-mean"></a>[`scipy.stats.f().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-f-result-median"></a>[`scipy.stats.f().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-f-result-moment"></a>[`scipy.stats.f().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-f-result-pdf"></a>[`scipy.stats.f().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-f-result-ppf"></a>[`scipy.stats.f().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-f-result-rvs"></a>[`scipy.stats.f().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-f-result-sf"></a>[`scipy.stats.f().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-f-result-stats"></a>[`scipy.stats.f().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-f-result-std"></a>[`scipy.stats.f().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-f-result-support"></a>[`scipy.stats.f().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-f-result-var"></a>[`scipy.stats.f().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-f-result-a"></a>`scipy.stats.f().a`
- [ ] <a id="stats-f-result-args"></a>[`scipy.stats.f().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-f-result-b"></a>`scipy.stats.f().b`
- [ ] <a id="stats-f-result-dist"></a>[`scipy.stats.f().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-f-result-kwds"></a>[`scipy.stats.f().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-f-result-random-state"></a>[`scipy.stats.f().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-f-result-class-getitem"></a>[`scipy.stats.f().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-f-result-init"></a>[`scipy.stats.f().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
