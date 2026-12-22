# `scipy.stats.cauchy`

[All topics](../README.md) · [`scipy.stats.cauchy`](../reference/stats.md#stats-cauchy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.cauchy(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-cauchy-rvs"></a>[`scipy.stats.cauchy.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-cauchy-pdf"></a>[`scipy.stats.cauchy.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-cauchy-logpdf"></a>[`scipy.stats.cauchy.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-cauchy-cdf"></a>[`scipy.stats.cauchy.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-cauchy-logcdf"></a>[`scipy.stats.cauchy.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-cauchy-sf"></a>[`scipy.stats.cauchy.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-cauchy-logsf"></a>[`scipy.stats.cauchy.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-cauchy-ppf"></a>[`scipy.stats.cauchy.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-cauchy-isf"></a>[`scipy.stats.cauchy.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-cauchy-moment"></a>[`scipy.stats.cauchy.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-cauchy-stats"></a>[`scipy.stats.cauchy.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-cauchy-entropy"></a>[`scipy.stats.cauchy.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-cauchy-fit"></a>[`scipy.stats.cauchy.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-cauchy-expect"></a>[`scipy.stats.cauchy.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-cauchy-median"></a>[`scipy.stats.cauchy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-cauchy-mean"></a>[`scipy.stats.cauchy.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-cauchy-var"></a>[`scipy.stats.cauchy.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-cauchy-std"></a>[`scipy.stats.cauchy.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-cauchy-interval"></a>[`scipy.stats.cauchy.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cauchy.html#scipy.stats.cauchy) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-cauchy-fit-loc-scale"></a>[`scipy.stats.cauchy.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-cauchy-freeze"></a>[`scipy.stats.cauchy.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-cauchy-generic-moment"></a>[`scipy.stats.cauchy.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-cauchy-nnlf"></a>[`scipy.stats.cauchy.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-cauchy-support"></a>[`scipy.stats.cauchy.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-cauchy-vecentropy"></a>[`scipy.stats.cauchy.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-cauchy-a"></a>[`scipy.stats.cauchy.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-cauchy-b"></a>[`scipy.stats.cauchy.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-cauchy-badvalue"></a>[`scipy.stats.cauchy.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-cauchy-moment-type"></a>[`scipy.stats.cauchy.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-cauchy-name"></a>[`scipy.stats.cauchy.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-cauchy-numargs"></a>[`scipy.stats.cauchy.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-cauchy-random-state"></a>[`scipy.stats.cauchy.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-cauchy-shapes"></a>[`scipy.stats.cauchy.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-cauchy-xtol"></a>[`scipy.stats.cauchy.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-cauchy-call"></a>[`scipy.stats.cauchy.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-cauchy-getstate"></a>[`scipy.stats.cauchy.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-cauchy-init"></a>[`scipy.stats.cauchy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-cauchy-setstate"></a>[`scipy.stats.cauchy.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-cauchy-result"></a>`scipy.stats.cauchy()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-cauchy-result-cdf"></a>[`scipy.stats.cauchy().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-cauchy-result-entropy"></a>[`scipy.stats.cauchy().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-cauchy-result-expect"></a>[`scipy.stats.cauchy().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-cauchy-result-interval"></a>[`scipy.stats.cauchy().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-cauchy-result-isf"></a>[`scipy.stats.cauchy().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-cauchy-result-logcdf"></a>[`scipy.stats.cauchy().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-cauchy-result-logpdf"></a>[`scipy.stats.cauchy().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-cauchy-result-logsf"></a>[`scipy.stats.cauchy().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-cauchy-result-mean"></a>[`scipy.stats.cauchy().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-cauchy-result-median"></a>[`scipy.stats.cauchy().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-cauchy-result-moment"></a>[`scipy.stats.cauchy().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-cauchy-result-pdf"></a>[`scipy.stats.cauchy().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-cauchy-result-ppf"></a>[`scipy.stats.cauchy().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-cauchy-result-rvs"></a>[`scipy.stats.cauchy().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-cauchy-result-sf"></a>[`scipy.stats.cauchy().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-cauchy-result-stats"></a>[`scipy.stats.cauchy().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-cauchy-result-std"></a>[`scipy.stats.cauchy().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-cauchy-result-support"></a>[`scipy.stats.cauchy().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-cauchy-result-var"></a>[`scipy.stats.cauchy().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-cauchy-result-a"></a>`scipy.stats.cauchy().a`
- [ ] <a id="stats-cauchy-result-args"></a>[`scipy.stats.cauchy().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-cauchy-result-b"></a>`scipy.stats.cauchy().b`
- [ ] <a id="stats-cauchy-result-dist"></a>[`scipy.stats.cauchy().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-cauchy-result-kwds"></a>[`scipy.stats.cauchy().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-cauchy-result-random-state"></a>[`scipy.stats.cauchy().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-cauchy-result-class-getitem"></a>[`scipy.stats.cauchy().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-cauchy-result-init"></a>[`scipy.stats.cauchy().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
