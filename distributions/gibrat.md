# `scipy.stats.gibrat`

[All topics](../README.md) · [`scipy.stats.gibrat`](../reference/stats.md#stats-gibrat) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gibrat(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gibrat-rvs"></a>[`scipy.stats.gibrat.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gibrat-pdf"></a>[`scipy.stats.gibrat.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gibrat-logpdf"></a>[`scipy.stats.gibrat.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gibrat-cdf"></a>[`scipy.stats.gibrat.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gibrat-logcdf"></a>[`scipy.stats.gibrat.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gibrat-sf"></a>[`scipy.stats.gibrat.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gibrat-logsf"></a>[`scipy.stats.gibrat.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gibrat-ppf"></a>[`scipy.stats.gibrat.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gibrat-isf"></a>[`scipy.stats.gibrat.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gibrat-moment"></a>[`scipy.stats.gibrat.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gibrat-stats"></a>[`scipy.stats.gibrat.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gibrat-entropy"></a>[`scipy.stats.gibrat.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gibrat-fit"></a>[`scipy.stats.gibrat.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gibrat-expect"></a>[`scipy.stats.gibrat.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gibrat-median"></a>[`scipy.stats.gibrat.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gibrat-mean"></a>[`scipy.stats.gibrat.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gibrat-var"></a>[`scipy.stats.gibrat.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gibrat-std"></a>[`scipy.stats.gibrat.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gibrat-interval"></a>[`scipy.stats.gibrat.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gibrat.html#scipy.stats.gibrat) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gibrat-fit-loc-scale"></a>[`scipy.stats.gibrat.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gibrat-freeze"></a>[`scipy.stats.gibrat.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gibrat-generic-moment"></a>[`scipy.stats.gibrat.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gibrat-nnlf"></a>[`scipy.stats.gibrat.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gibrat-support"></a>[`scipy.stats.gibrat.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gibrat-vecentropy"></a>[`scipy.stats.gibrat.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gibrat-a"></a>[`scipy.stats.gibrat.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gibrat-b"></a>[`scipy.stats.gibrat.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gibrat-badvalue"></a>[`scipy.stats.gibrat.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gibrat-moment-type"></a>[`scipy.stats.gibrat.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gibrat-name"></a>[`scipy.stats.gibrat.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gibrat-numargs"></a>[`scipy.stats.gibrat.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gibrat-random-state"></a>[`scipy.stats.gibrat.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gibrat-shapes"></a>[`scipy.stats.gibrat.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gibrat-xtol"></a>[`scipy.stats.gibrat.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gibrat-call"></a>[`scipy.stats.gibrat.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gibrat-getstate"></a>[`scipy.stats.gibrat.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gibrat-init"></a>[`scipy.stats.gibrat.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gibrat-setstate"></a>[`scipy.stats.gibrat.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gibrat-result"></a>`scipy.stats.gibrat()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gibrat-result-cdf"></a>[`scipy.stats.gibrat().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gibrat-result-entropy"></a>[`scipy.stats.gibrat().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gibrat-result-expect"></a>[`scipy.stats.gibrat().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gibrat-result-interval"></a>[`scipy.stats.gibrat().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gibrat-result-isf"></a>[`scipy.stats.gibrat().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gibrat-result-logcdf"></a>[`scipy.stats.gibrat().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gibrat-result-logpdf"></a>[`scipy.stats.gibrat().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gibrat-result-logsf"></a>[`scipy.stats.gibrat().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gibrat-result-mean"></a>[`scipy.stats.gibrat().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gibrat-result-median"></a>[`scipy.stats.gibrat().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gibrat-result-moment"></a>[`scipy.stats.gibrat().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gibrat-result-pdf"></a>[`scipy.stats.gibrat().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gibrat-result-ppf"></a>[`scipy.stats.gibrat().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gibrat-result-rvs"></a>[`scipy.stats.gibrat().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gibrat-result-sf"></a>[`scipy.stats.gibrat().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gibrat-result-stats"></a>[`scipy.stats.gibrat().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gibrat-result-std"></a>[`scipy.stats.gibrat().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gibrat-result-support"></a>[`scipy.stats.gibrat().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gibrat-result-var"></a>[`scipy.stats.gibrat().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gibrat-result-a"></a>`scipy.stats.gibrat().a`
- [ ] <a id="stats-gibrat-result-args"></a>[`scipy.stats.gibrat().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gibrat-result-b"></a>`scipy.stats.gibrat().b`
- [ ] <a id="stats-gibrat-result-dist"></a>[`scipy.stats.gibrat().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gibrat-result-kwds"></a>[`scipy.stats.gibrat().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gibrat-result-random-state"></a>[`scipy.stats.gibrat().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gibrat-result-class-getitem"></a>[`scipy.stats.gibrat().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gibrat-result-init"></a>[`scipy.stats.gibrat().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
