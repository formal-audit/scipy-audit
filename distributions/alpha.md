# `scipy.stats.alpha`

[All topics](../README.md) · [`scipy.stats.alpha`](../reference/stats.md#stats-alpha) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.alpha(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-alpha-rvs"></a>[`scipy.stats.alpha.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-alpha-pdf"></a>[`scipy.stats.alpha.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-alpha-logpdf"></a>[`scipy.stats.alpha.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-alpha-cdf"></a>[`scipy.stats.alpha.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-alpha-logcdf"></a>[`scipy.stats.alpha.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-alpha-sf"></a>[`scipy.stats.alpha.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-alpha-logsf"></a>[`scipy.stats.alpha.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-alpha-ppf"></a>[`scipy.stats.alpha.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-alpha-isf"></a>[`scipy.stats.alpha.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-alpha-moment"></a>[`scipy.stats.alpha.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-alpha-stats"></a>[`scipy.stats.alpha.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-alpha-entropy"></a>[`scipy.stats.alpha.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-alpha-fit"></a>[`scipy.stats.alpha.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-alpha-expect"></a>[`scipy.stats.alpha.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-alpha-median"></a>[`scipy.stats.alpha.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-alpha-mean"></a>[`scipy.stats.alpha.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-alpha-var"></a>[`scipy.stats.alpha.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-alpha-std"></a>[`scipy.stats.alpha.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-alpha-interval"></a>[`scipy.stats.alpha.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.alpha.html#scipy.stats.alpha) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-alpha-fit-loc-scale"></a>[`scipy.stats.alpha.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-alpha-freeze"></a>[`scipy.stats.alpha.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-alpha-generic-moment"></a>[`scipy.stats.alpha.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-alpha-nnlf"></a>[`scipy.stats.alpha.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-alpha-support"></a>[`scipy.stats.alpha.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-alpha-vecentropy"></a>[`scipy.stats.alpha.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-alpha-a"></a>[`scipy.stats.alpha.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-alpha-b"></a>[`scipy.stats.alpha.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-alpha-badvalue"></a>[`scipy.stats.alpha.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-alpha-moment-type"></a>[`scipy.stats.alpha.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-alpha-name"></a>[`scipy.stats.alpha.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-alpha-numargs"></a>[`scipy.stats.alpha.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-alpha-random-state"></a>[`scipy.stats.alpha.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-alpha-shapes"></a>[`scipy.stats.alpha.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-alpha-xtol"></a>[`scipy.stats.alpha.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-alpha-call"></a>[`scipy.stats.alpha.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-alpha-getstate"></a>[`scipy.stats.alpha.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-alpha-init"></a>[`scipy.stats.alpha.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-alpha-setstate"></a>[`scipy.stats.alpha.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-alpha-result"></a>`scipy.stats.alpha()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-alpha-result-cdf"></a>[`scipy.stats.alpha().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-alpha-result-entropy"></a>[`scipy.stats.alpha().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-alpha-result-expect"></a>[`scipy.stats.alpha().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-alpha-result-interval"></a>[`scipy.stats.alpha().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-alpha-result-isf"></a>[`scipy.stats.alpha().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-alpha-result-logcdf"></a>[`scipy.stats.alpha().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-alpha-result-logpdf"></a>[`scipy.stats.alpha().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-alpha-result-logsf"></a>[`scipy.stats.alpha().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-alpha-result-mean"></a>[`scipy.stats.alpha().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-alpha-result-median"></a>[`scipy.stats.alpha().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-alpha-result-moment"></a>[`scipy.stats.alpha().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-alpha-result-pdf"></a>[`scipy.stats.alpha().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-alpha-result-ppf"></a>[`scipy.stats.alpha().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-alpha-result-rvs"></a>[`scipy.stats.alpha().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-alpha-result-sf"></a>[`scipy.stats.alpha().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-alpha-result-stats"></a>[`scipy.stats.alpha().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-alpha-result-std"></a>[`scipy.stats.alpha().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-alpha-result-support"></a>[`scipy.stats.alpha().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-alpha-result-var"></a>[`scipy.stats.alpha().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-alpha-result-a"></a>`scipy.stats.alpha().a`
- [ ] <a id="stats-alpha-result-args"></a>[`scipy.stats.alpha().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-alpha-result-b"></a>`scipy.stats.alpha().b`
- [ ] <a id="stats-alpha-result-dist"></a>[`scipy.stats.alpha().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-alpha-result-kwds"></a>[`scipy.stats.alpha().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-alpha-result-random-state"></a>[`scipy.stats.alpha().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-alpha-result-class-getitem"></a>[`scipy.stats.alpha().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-alpha-result-init"></a>[`scipy.stats.alpha().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
