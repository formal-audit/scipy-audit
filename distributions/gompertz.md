# `scipy.stats.gompertz`

[All topics](../README.md) · [`scipy.stats.gompertz`](../reference/stats.md#stats-gompertz) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gompertz(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gompertz-rvs"></a>[`scipy.stats.gompertz.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gompertz-pdf"></a>[`scipy.stats.gompertz.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gompertz-logpdf"></a>[`scipy.stats.gompertz.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gompertz-cdf"></a>[`scipy.stats.gompertz.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gompertz-logcdf"></a>[`scipy.stats.gompertz.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gompertz-sf"></a>[`scipy.stats.gompertz.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gompertz-logsf"></a>[`scipy.stats.gompertz.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gompertz-ppf"></a>[`scipy.stats.gompertz.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gompertz-isf"></a>[`scipy.stats.gompertz.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gompertz-moment"></a>[`scipy.stats.gompertz.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gompertz-stats"></a>[`scipy.stats.gompertz.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gompertz-entropy"></a>[`scipy.stats.gompertz.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gompertz-fit"></a>[`scipy.stats.gompertz.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gompertz-expect"></a>[`scipy.stats.gompertz.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gompertz-median"></a>[`scipy.stats.gompertz.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gompertz-mean"></a>[`scipy.stats.gompertz.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gompertz-var"></a>[`scipy.stats.gompertz.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gompertz-std"></a>[`scipy.stats.gompertz.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gompertz-interval"></a>[`scipy.stats.gompertz.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gompertz.html#scipy.stats.gompertz) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gompertz-fit-loc-scale"></a>[`scipy.stats.gompertz.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gompertz-freeze"></a>[`scipy.stats.gompertz.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gompertz-generic-moment"></a>[`scipy.stats.gompertz.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gompertz-nnlf"></a>[`scipy.stats.gompertz.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gompertz-support"></a>[`scipy.stats.gompertz.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gompertz-vecentropy"></a>[`scipy.stats.gompertz.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gompertz-a"></a>[`scipy.stats.gompertz.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gompertz-b"></a>[`scipy.stats.gompertz.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gompertz-badvalue"></a>[`scipy.stats.gompertz.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gompertz-moment-type"></a>[`scipy.stats.gompertz.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gompertz-name"></a>[`scipy.stats.gompertz.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gompertz-numargs"></a>[`scipy.stats.gompertz.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gompertz-random-state"></a>[`scipy.stats.gompertz.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gompertz-shapes"></a>[`scipy.stats.gompertz.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gompertz-xtol"></a>[`scipy.stats.gompertz.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gompertz-call"></a>[`scipy.stats.gompertz.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gompertz-getstate"></a>[`scipy.stats.gompertz.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gompertz-init"></a>[`scipy.stats.gompertz.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gompertz-setstate"></a>[`scipy.stats.gompertz.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gompertz-result"></a>`scipy.stats.gompertz()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gompertz-result-cdf"></a>[`scipy.stats.gompertz().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gompertz-result-entropy"></a>[`scipy.stats.gompertz().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gompertz-result-expect"></a>[`scipy.stats.gompertz().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gompertz-result-interval"></a>[`scipy.stats.gompertz().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gompertz-result-isf"></a>[`scipy.stats.gompertz().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gompertz-result-logcdf"></a>[`scipy.stats.gompertz().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gompertz-result-logpdf"></a>[`scipy.stats.gompertz().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gompertz-result-logsf"></a>[`scipy.stats.gompertz().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gompertz-result-mean"></a>[`scipy.stats.gompertz().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gompertz-result-median"></a>[`scipy.stats.gompertz().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gompertz-result-moment"></a>[`scipy.stats.gompertz().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gompertz-result-pdf"></a>[`scipy.stats.gompertz().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gompertz-result-ppf"></a>[`scipy.stats.gompertz().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gompertz-result-rvs"></a>[`scipy.stats.gompertz().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gompertz-result-sf"></a>[`scipy.stats.gompertz().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gompertz-result-stats"></a>[`scipy.stats.gompertz().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gompertz-result-std"></a>[`scipy.stats.gompertz().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gompertz-result-support"></a>[`scipy.stats.gompertz().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gompertz-result-var"></a>[`scipy.stats.gompertz().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gompertz-result-a"></a>`scipy.stats.gompertz().a`
- [ ] <a id="stats-gompertz-result-args"></a>[`scipy.stats.gompertz().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gompertz-result-b"></a>`scipy.stats.gompertz().b`
- [ ] <a id="stats-gompertz-result-dist"></a>[`scipy.stats.gompertz().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gompertz-result-kwds"></a>[`scipy.stats.gompertz().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gompertz-result-random-state"></a>[`scipy.stats.gompertz().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gompertz-result-class-getitem"></a>[`scipy.stats.gompertz().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gompertz-result-init"></a>[`scipy.stats.gompertz().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
