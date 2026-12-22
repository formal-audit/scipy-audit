# `scipy.stats.exponweib`

[All topics](../README.md) · [`scipy.stats.exponweib`](../reference/stats.md#stats-exponweib) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.exponweib(a, c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-exponweib-rvs"></a>[`scipy.stats.exponweib.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-exponweib-pdf"></a>[`scipy.stats.exponweib.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-exponweib-logpdf"></a>[`scipy.stats.exponweib.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-exponweib-cdf"></a>[`scipy.stats.exponweib.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-exponweib-logcdf"></a>[`scipy.stats.exponweib.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-exponweib-sf"></a>[`scipy.stats.exponweib.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-exponweib-logsf"></a>[`scipy.stats.exponweib.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-exponweib-ppf"></a>[`scipy.stats.exponweib.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-exponweib-isf"></a>[`scipy.stats.exponweib.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-exponweib-moment"></a>[`scipy.stats.exponweib.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-exponweib-stats"></a>[`scipy.stats.exponweib.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-exponweib-entropy"></a>[`scipy.stats.exponweib.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-exponweib-fit"></a>[`scipy.stats.exponweib.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-exponweib-expect"></a>[`scipy.stats.exponweib.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-exponweib-median"></a>[`scipy.stats.exponweib.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-exponweib-mean"></a>[`scipy.stats.exponweib.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-exponweib-var"></a>[`scipy.stats.exponweib.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-exponweib-std"></a>[`scipy.stats.exponweib.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-exponweib-interval"></a>[`scipy.stats.exponweib.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.exponweib.html#scipy.stats.exponweib) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-exponweib-fit-loc-scale"></a>[`scipy.stats.exponweib.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-exponweib-freeze"></a>[`scipy.stats.exponweib.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-exponweib-generic-moment"></a>[`scipy.stats.exponweib.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-exponweib-nnlf"></a>[`scipy.stats.exponweib.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-exponweib-support"></a>[`scipy.stats.exponweib.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-exponweib-vecentropy"></a>[`scipy.stats.exponweib.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-exponweib-a"></a>[`scipy.stats.exponweib.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-exponweib-b"></a>[`scipy.stats.exponweib.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-exponweib-badvalue"></a>[`scipy.stats.exponweib.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-exponweib-moment-type"></a>[`scipy.stats.exponweib.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-exponweib-name"></a>[`scipy.stats.exponweib.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-exponweib-numargs"></a>[`scipy.stats.exponweib.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-exponweib-random-state"></a>[`scipy.stats.exponweib.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-exponweib-shapes"></a>[`scipy.stats.exponweib.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-exponweib-xtol"></a>[`scipy.stats.exponweib.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-exponweib-call"></a>[`scipy.stats.exponweib.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-exponweib-getstate"></a>[`scipy.stats.exponweib.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-exponweib-init"></a>[`scipy.stats.exponweib.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-exponweib-setstate"></a>[`scipy.stats.exponweib.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-exponweib-result"></a>`scipy.stats.exponweib()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-exponweib-result-cdf"></a>[`scipy.stats.exponweib().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-exponweib-result-entropy"></a>[`scipy.stats.exponweib().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-exponweib-result-expect"></a>[`scipy.stats.exponweib().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-exponweib-result-interval"></a>[`scipy.stats.exponweib().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-exponweib-result-isf"></a>[`scipy.stats.exponweib().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-exponweib-result-logcdf"></a>[`scipy.stats.exponweib().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-exponweib-result-logpdf"></a>[`scipy.stats.exponweib().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-exponweib-result-logsf"></a>[`scipy.stats.exponweib().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-exponweib-result-mean"></a>[`scipy.stats.exponweib().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-exponweib-result-median"></a>[`scipy.stats.exponweib().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-exponweib-result-moment"></a>[`scipy.stats.exponweib().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-exponweib-result-pdf"></a>[`scipy.stats.exponweib().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-exponweib-result-ppf"></a>[`scipy.stats.exponweib().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-exponweib-result-rvs"></a>[`scipy.stats.exponweib().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-exponweib-result-sf"></a>[`scipy.stats.exponweib().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-exponweib-result-stats"></a>[`scipy.stats.exponweib().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-exponweib-result-std"></a>[`scipy.stats.exponweib().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-exponweib-result-support"></a>[`scipy.stats.exponweib().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-exponweib-result-var"></a>[`scipy.stats.exponweib().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-exponweib-result-a"></a>`scipy.stats.exponweib().a`
- [ ] <a id="stats-exponweib-result-args"></a>[`scipy.stats.exponweib().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-exponweib-result-b"></a>`scipy.stats.exponweib().b`
- [ ] <a id="stats-exponweib-result-dist"></a>[`scipy.stats.exponweib().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-exponweib-result-kwds"></a>[`scipy.stats.exponweib().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-exponweib-result-random-state"></a>[`scipy.stats.exponweib().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-exponweib-result-class-getitem"></a>[`scipy.stats.exponweib().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-exponweib-result-init"></a>[`scipy.stats.exponweib().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
