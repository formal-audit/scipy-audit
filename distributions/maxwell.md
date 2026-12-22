# `scipy.stats.maxwell`

[All topics](../README.md) · [`scipy.stats.maxwell`](../reference/stats.md#stats-maxwell) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.maxwell(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-maxwell-rvs"></a>[`scipy.stats.maxwell.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-maxwell-pdf"></a>[`scipy.stats.maxwell.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-maxwell-logpdf"></a>[`scipy.stats.maxwell.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-maxwell-cdf"></a>[`scipy.stats.maxwell.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-maxwell-logcdf"></a>[`scipy.stats.maxwell.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-maxwell-sf"></a>[`scipy.stats.maxwell.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-maxwell-logsf"></a>[`scipy.stats.maxwell.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-maxwell-ppf"></a>[`scipy.stats.maxwell.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-maxwell-isf"></a>[`scipy.stats.maxwell.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-maxwell-moment"></a>[`scipy.stats.maxwell.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-maxwell-stats"></a>[`scipy.stats.maxwell.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-maxwell-entropy"></a>[`scipy.stats.maxwell.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-maxwell-fit"></a>[`scipy.stats.maxwell.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-maxwell-expect"></a>[`scipy.stats.maxwell.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-maxwell-median"></a>[`scipy.stats.maxwell.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-maxwell-mean"></a>[`scipy.stats.maxwell.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-maxwell-var"></a>[`scipy.stats.maxwell.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-maxwell-std"></a>[`scipy.stats.maxwell.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-maxwell-interval"></a>[`scipy.stats.maxwell.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.maxwell.html#scipy.stats.maxwell) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-maxwell-fit-loc-scale"></a>[`scipy.stats.maxwell.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-maxwell-freeze"></a>[`scipy.stats.maxwell.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-maxwell-generic-moment"></a>[`scipy.stats.maxwell.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-maxwell-nnlf"></a>[`scipy.stats.maxwell.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-maxwell-support"></a>[`scipy.stats.maxwell.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-maxwell-vecentropy"></a>[`scipy.stats.maxwell.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-maxwell-a"></a>[`scipy.stats.maxwell.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-maxwell-b"></a>[`scipy.stats.maxwell.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-maxwell-badvalue"></a>[`scipy.stats.maxwell.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-maxwell-moment-type"></a>[`scipy.stats.maxwell.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-maxwell-name"></a>[`scipy.stats.maxwell.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-maxwell-numargs"></a>[`scipy.stats.maxwell.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-maxwell-random-state"></a>[`scipy.stats.maxwell.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-maxwell-shapes"></a>[`scipy.stats.maxwell.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-maxwell-xtol"></a>[`scipy.stats.maxwell.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-maxwell-call"></a>[`scipy.stats.maxwell.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-maxwell-getstate"></a>[`scipy.stats.maxwell.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-maxwell-init"></a>[`scipy.stats.maxwell.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-maxwell-setstate"></a>[`scipy.stats.maxwell.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-maxwell-result"></a>`scipy.stats.maxwell()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-maxwell-result-cdf"></a>[`scipy.stats.maxwell().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-maxwell-result-entropy"></a>[`scipy.stats.maxwell().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-maxwell-result-expect"></a>[`scipy.stats.maxwell().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-maxwell-result-interval"></a>[`scipy.stats.maxwell().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-maxwell-result-isf"></a>[`scipy.stats.maxwell().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-maxwell-result-logcdf"></a>[`scipy.stats.maxwell().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-maxwell-result-logpdf"></a>[`scipy.stats.maxwell().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-maxwell-result-logsf"></a>[`scipy.stats.maxwell().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-maxwell-result-mean"></a>[`scipy.stats.maxwell().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-maxwell-result-median"></a>[`scipy.stats.maxwell().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-maxwell-result-moment"></a>[`scipy.stats.maxwell().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-maxwell-result-pdf"></a>[`scipy.stats.maxwell().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-maxwell-result-ppf"></a>[`scipy.stats.maxwell().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-maxwell-result-rvs"></a>[`scipy.stats.maxwell().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-maxwell-result-sf"></a>[`scipy.stats.maxwell().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-maxwell-result-stats"></a>[`scipy.stats.maxwell().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-maxwell-result-std"></a>[`scipy.stats.maxwell().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-maxwell-result-support"></a>[`scipy.stats.maxwell().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-maxwell-result-var"></a>[`scipy.stats.maxwell().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-maxwell-result-a"></a>`scipy.stats.maxwell().a`
- [ ] <a id="stats-maxwell-result-args"></a>[`scipy.stats.maxwell().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-maxwell-result-b"></a>`scipy.stats.maxwell().b`
- [ ] <a id="stats-maxwell-result-dist"></a>[`scipy.stats.maxwell().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-maxwell-result-kwds"></a>[`scipy.stats.maxwell().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-maxwell-result-random-state"></a>[`scipy.stats.maxwell().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-maxwell-result-class-getitem"></a>[`scipy.stats.maxwell().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-maxwell-result-init"></a>[`scipy.stats.maxwell().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
