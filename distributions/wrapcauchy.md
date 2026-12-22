# `scipy.stats.wrapcauchy`

[All topics](../README.md) · [`scipy.stats.wrapcauchy`](../reference/stats.md#stats-wrapcauchy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.wrapcauchy(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-wrapcauchy-rvs"></a>[`scipy.stats.wrapcauchy.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-wrapcauchy-pdf"></a>[`scipy.stats.wrapcauchy.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-wrapcauchy-logpdf"></a>[`scipy.stats.wrapcauchy.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-wrapcauchy-cdf"></a>[`scipy.stats.wrapcauchy.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-wrapcauchy-logcdf"></a>[`scipy.stats.wrapcauchy.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-wrapcauchy-sf"></a>[`scipy.stats.wrapcauchy.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-wrapcauchy-logsf"></a>[`scipy.stats.wrapcauchy.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-wrapcauchy-ppf"></a>[`scipy.stats.wrapcauchy.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-wrapcauchy-isf"></a>[`scipy.stats.wrapcauchy.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-wrapcauchy-moment"></a>[`scipy.stats.wrapcauchy.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-wrapcauchy-stats"></a>[`scipy.stats.wrapcauchy.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-wrapcauchy-entropy"></a>[`scipy.stats.wrapcauchy.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-wrapcauchy-fit"></a>[`scipy.stats.wrapcauchy.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-wrapcauchy-expect"></a>[`scipy.stats.wrapcauchy.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-wrapcauchy-median"></a>[`scipy.stats.wrapcauchy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-wrapcauchy-mean"></a>[`scipy.stats.wrapcauchy.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-wrapcauchy-var"></a>[`scipy.stats.wrapcauchy.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-wrapcauchy-std"></a>[`scipy.stats.wrapcauchy.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-wrapcauchy-interval"></a>[`scipy.stats.wrapcauchy.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wrapcauchy.html#scipy.stats.wrapcauchy) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-wrapcauchy-fit-loc-scale"></a>[`scipy.stats.wrapcauchy.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-wrapcauchy-freeze"></a>[`scipy.stats.wrapcauchy.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-wrapcauchy-generic-moment"></a>[`scipy.stats.wrapcauchy.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-wrapcauchy-nnlf"></a>[`scipy.stats.wrapcauchy.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-wrapcauchy-support"></a>[`scipy.stats.wrapcauchy.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-wrapcauchy-vecentropy"></a>[`scipy.stats.wrapcauchy.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-wrapcauchy-a"></a>[`scipy.stats.wrapcauchy.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-wrapcauchy-b"></a>[`scipy.stats.wrapcauchy.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-wrapcauchy-badvalue"></a>[`scipy.stats.wrapcauchy.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-wrapcauchy-moment-type"></a>[`scipy.stats.wrapcauchy.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-wrapcauchy-name"></a>[`scipy.stats.wrapcauchy.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-wrapcauchy-numargs"></a>[`scipy.stats.wrapcauchy.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-wrapcauchy-random-state"></a>[`scipy.stats.wrapcauchy.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-wrapcauchy-shapes"></a>[`scipy.stats.wrapcauchy.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-wrapcauchy-xtol"></a>[`scipy.stats.wrapcauchy.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-wrapcauchy-call"></a>[`scipy.stats.wrapcauchy.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-wrapcauchy-getstate"></a>[`scipy.stats.wrapcauchy.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-wrapcauchy-init"></a>[`scipy.stats.wrapcauchy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-wrapcauchy-setstate"></a>[`scipy.stats.wrapcauchy.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-wrapcauchy-result"></a>`scipy.stats.wrapcauchy()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-wrapcauchy-result-cdf"></a>[`scipy.stats.wrapcauchy().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-wrapcauchy-result-entropy"></a>[`scipy.stats.wrapcauchy().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-wrapcauchy-result-expect"></a>[`scipy.stats.wrapcauchy().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-wrapcauchy-result-interval"></a>[`scipy.stats.wrapcauchy().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-wrapcauchy-result-isf"></a>[`scipy.stats.wrapcauchy().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-wrapcauchy-result-logcdf"></a>[`scipy.stats.wrapcauchy().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-wrapcauchy-result-logpdf"></a>[`scipy.stats.wrapcauchy().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-wrapcauchy-result-logsf"></a>[`scipy.stats.wrapcauchy().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-wrapcauchy-result-mean"></a>[`scipy.stats.wrapcauchy().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-wrapcauchy-result-median"></a>[`scipy.stats.wrapcauchy().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-wrapcauchy-result-moment"></a>[`scipy.stats.wrapcauchy().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-wrapcauchy-result-pdf"></a>[`scipy.stats.wrapcauchy().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-wrapcauchy-result-ppf"></a>[`scipy.stats.wrapcauchy().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-wrapcauchy-result-rvs"></a>[`scipy.stats.wrapcauchy().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-wrapcauchy-result-sf"></a>[`scipy.stats.wrapcauchy().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-wrapcauchy-result-stats"></a>[`scipy.stats.wrapcauchy().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-wrapcauchy-result-std"></a>[`scipy.stats.wrapcauchy().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-wrapcauchy-result-support"></a>[`scipy.stats.wrapcauchy().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-wrapcauchy-result-var"></a>[`scipy.stats.wrapcauchy().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-wrapcauchy-result-a"></a>`scipy.stats.wrapcauchy().a`
- [ ] <a id="stats-wrapcauchy-result-args"></a>[`scipy.stats.wrapcauchy().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-wrapcauchy-result-b"></a>`scipy.stats.wrapcauchy().b`
- [ ] <a id="stats-wrapcauchy-result-dist"></a>[`scipy.stats.wrapcauchy().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-wrapcauchy-result-kwds"></a>[`scipy.stats.wrapcauchy().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-wrapcauchy-result-random-state"></a>[`scipy.stats.wrapcauchy().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-wrapcauchy-result-class-getitem"></a>[`scipy.stats.wrapcauchy().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-wrapcauchy-result-init"></a>[`scipy.stats.wrapcauchy().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
