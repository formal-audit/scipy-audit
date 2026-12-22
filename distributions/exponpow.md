# `scipy.stats.exponpow`

[All topics](../README.md) · [`scipy.stats.exponpow`](../reference/stats.md#stats-exponpow) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.exponpow(b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-exponpow-rvs"></a>[`scipy.stats.exponpow.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-exponpow-pdf"></a>[`scipy.stats.exponpow.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-exponpow-logpdf"></a>[`scipy.stats.exponpow.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-exponpow-cdf"></a>[`scipy.stats.exponpow.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-exponpow-logcdf"></a>[`scipy.stats.exponpow.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-exponpow-sf"></a>[`scipy.stats.exponpow.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-exponpow-logsf"></a>[`scipy.stats.exponpow.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-exponpow-ppf"></a>[`scipy.stats.exponpow.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-exponpow-isf"></a>[`scipy.stats.exponpow.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-exponpow-moment"></a>[`scipy.stats.exponpow.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-exponpow-stats"></a>[`scipy.stats.exponpow.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-exponpow-entropy"></a>[`scipy.stats.exponpow.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-exponpow-fit"></a>[`scipy.stats.exponpow.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-exponpow-expect"></a>[`scipy.stats.exponpow.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-exponpow-median"></a>[`scipy.stats.exponpow.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-exponpow-mean"></a>[`scipy.stats.exponpow.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-exponpow-var"></a>[`scipy.stats.exponpow.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-exponpow-std"></a>[`scipy.stats.exponpow.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-exponpow-interval"></a>[`scipy.stats.exponpow.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponpow.html#scipy.stats.exponpow) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-exponpow-fit-loc-scale"></a>[`scipy.stats.exponpow.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-exponpow-freeze"></a>[`scipy.stats.exponpow.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-exponpow-generic-moment"></a>[`scipy.stats.exponpow.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-exponpow-nnlf"></a>[`scipy.stats.exponpow.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-exponpow-support"></a>[`scipy.stats.exponpow.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-exponpow-vecentropy"></a>[`scipy.stats.exponpow.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-exponpow-a"></a>[`scipy.stats.exponpow.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-exponpow-b"></a>[`scipy.stats.exponpow.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-exponpow-badvalue"></a>[`scipy.stats.exponpow.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-exponpow-moment-type"></a>[`scipy.stats.exponpow.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-exponpow-name"></a>[`scipy.stats.exponpow.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-exponpow-numargs"></a>[`scipy.stats.exponpow.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-exponpow-random-state"></a>[`scipy.stats.exponpow.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-exponpow-shapes"></a>[`scipy.stats.exponpow.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-exponpow-xtol"></a>[`scipy.stats.exponpow.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-exponpow-call"></a>[`scipy.stats.exponpow.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-exponpow-getstate"></a>[`scipy.stats.exponpow.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-exponpow-init"></a>[`scipy.stats.exponpow.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-exponpow-setstate"></a>[`scipy.stats.exponpow.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-exponpow-result"></a>`scipy.stats.exponpow()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-exponpow-result-cdf"></a>[`scipy.stats.exponpow().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-exponpow-result-entropy"></a>[`scipy.stats.exponpow().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-exponpow-result-expect"></a>[`scipy.stats.exponpow().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-exponpow-result-interval"></a>[`scipy.stats.exponpow().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-exponpow-result-isf"></a>[`scipy.stats.exponpow().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-exponpow-result-logcdf"></a>[`scipy.stats.exponpow().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-exponpow-result-logpdf"></a>[`scipy.stats.exponpow().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-exponpow-result-logsf"></a>[`scipy.stats.exponpow().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-exponpow-result-mean"></a>[`scipy.stats.exponpow().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-exponpow-result-median"></a>[`scipy.stats.exponpow().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-exponpow-result-moment"></a>[`scipy.stats.exponpow().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-exponpow-result-pdf"></a>[`scipy.stats.exponpow().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-exponpow-result-ppf"></a>[`scipy.stats.exponpow().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-exponpow-result-rvs"></a>[`scipy.stats.exponpow().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-exponpow-result-sf"></a>[`scipy.stats.exponpow().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-exponpow-result-stats"></a>[`scipy.stats.exponpow().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-exponpow-result-std"></a>[`scipy.stats.exponpow().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-exponpow-result-support"></a>[`scipy.stats.exponpow().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-exponpow-result-var"></a>[`scipy.stats.exponpow().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-exponpow-result-a"></a>`scipy.stats.exponpow().a`
- [ ] <a id="stats-exponpow-result-args"></a>[`scipy.stats.exponpow().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-exponpow-result-b"></a>`scipy.stats.exponpow().b`
- [ ] <a id="stats-exponpow-result-dist"></a>[`scipy.stats.exponpow().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-exponpow-result-kwds"></a>[`scipy.stats.exponpow().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-exponpow-result-random-state"></a>[`scipy.stats.exponpow().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-exponpow-result-class-getitem"></a>[`scipy.stats.exponpow().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-exponpow-result-init"></a>[`scipy.stats.exponpow().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
