# `scipy.stats.fatiguelife`

[All topics](../README.md) · [`scipy.stats.fatiguelife`](../reference/stats.md#stats-fatiguelife) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.fatiguelife(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-fatiguelife-rvs"></a>[`scipy.stats.fatiguelife.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-fatiguelife-pdf"></a>[`scipy.stats.fatiguelife.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-fatiguelife-logpdf"></a>[`scipy.stats.fatiguelife.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-fatiguelife-cdf"></a>[`scipy.stats.fatiguelife.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-fatiguelife-logcdf"></a>[`scipy.stats.fatiguelife.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-fatiguelife-sf"></a>[`scipy.stats.fatiguelife.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-fatiguelife-logsf"></a>[`scipy.stats.fatiguelife.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-fatiguelife-ppf"></a>[`scipy.stats.fatiguelife.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-fatiguelife-isf"></a>[`scipy.stats.fatiguelife.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-fatiguelife-moment"></a>[`scipy.stats.fatiguelife.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-fatiguelife-stats"></a>[`scipy.stats.fatiguelife.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-fatiguelife-entropy"></a>[`scipy.stats.fatiguelife.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-fatiguelife-fit"></a>[`scipy.stats.fatiguelife.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-fatiguelife-expect"></a>[`scipy.stats.fatiguelife.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-fatiguelife-median"></a>[`scipy.stats.fatiguelife.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-fatiguelife-mean"></a>[`scipy.stats.fatiguelife.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-fatiguelife-var"></a>[`scipy.stats.fatiguelife.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-fatiguelife-std"></a>[`scipy.stats.fatiguelife.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-fatiguelife-interval"></a>[`scipy.stats.fatiguelife.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fatiguelife.html#scipy.stats.fatiguelife) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-fatiguelife-fit-loc-scale"></a>[`scipy.stats.fatiguelife.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-fatiguelife-freeze"></a>[`scipy.stats.fatiguelife.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-fatiguelife-generic-moment"></a>[`scipy.stats.fatiguelife.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-fatiguelife-nnlf"></a>[`scipy.stats.fatiguelife.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-fatiguelife-support"></a>[`scipy.stats.fatiguelife.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-fatiguelife-vecentropy"></a>[`scipy.stats.fatiguelife.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-fatiguelife-a"></a>[`scipy.stats.fatiguelife.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-fatiguelife-b"></a>[`scipy.stats.fatiguelife.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-fatiguelife-badvalue"></a>[`scipy.stats.fatiguelife.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-fatiguelife-moment-type"></a>[`scipy.stats.fatiguelife.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-fatiguelife-name"></a>[`scipy.stats.fatiguelife.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-fatiguelife-numargs"></a>[`scipy.stats.fatiguelife.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-fatiguelife-random-state"></a>[`scipy.stats.fatiguelife.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-fatiguelife-shapes"></a>[`scipy.stats.fatiguelife.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-fatiguelife-xtol"></a>[`scipy.stats.fatiguelife.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-fatiguelife-call"></a>[`scipy.stats.fatiguelife.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-fatiguelife-getstate"></a>[`scipy.stats.fatiguelife.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-fatiguelife-init"></a>[`scipy.stats.fatiguelife.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-fatiguelife-setstate"></a>[`scipy.stats.fatiguelife.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-fatiguelife-result"></a>`scipy.stats.fatiguelife()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-fatiguelife-result-cdf"></a>[`scipy.stats.fatiguelife().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-fatiguelife-result-entropy"></a>[`scipy.stats.fatiguelife().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-fatiguelife-result-expect"></a>[`scipy.stats.fatiguelife().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-fatiguelife-result-interval"></a>[`scipy.stats.fatiguelife().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-fatiguelife-result-isf"></a>[`scipy.stats.fatiguelife().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-fatiguelife-result-logcdf"></a>[`scipy.stats.fatiguelife().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-fatiguelife-result-logpdf"></a>[`scipy.stats.fatiguelife().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-fatiguelife-result-logsf"></a>[`scipy.stats.fatiguelife().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-fatiguelife-result-mean"></a>[`scipy.stats.fatiguelife().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-fatiguelife-result-median"></a>[`scipy.stats.fatiguelife().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-fatiguelife-result-moment"></a>[`scipy.stats.fatiguelife().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-fatiguelife-result-pdf"></a>[`scipy.stats.fatiguelife().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-fatiguelife-result-ppf"></a>[`scipy.stats.fatiguelife().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-fatiguelife-result-rvs"></a>[`scipy.stats.fatiguelife().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-fatiguelife-result-sf"></a>[`scipy.stats.fatiguelife().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-fatiguelife-result-stats"></a>[`scipy.stats.fatiguelife().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-fatiguelife-result-std"></a>[`scipy.stats.fatiguelife().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-fatiguelife-result-support"></a>[`scipy.stats.fatiguelife().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-fatiguelife-result-var"></a>[`scipy.stats.fatiguelife().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-fatiguelife-result-a"></a>`scipy.stats.fatiguelife().a`
- [ ] <a id="stats-fatiguelife-result-args"></a>[`scipy.stats.fatiguelife().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-fatiguelife-result-b"></a>`scipy.stats.fatiguelife().b`
- [ ] <a id="stats-fatiguelife-result-dist"></a>[`scipy.stats.fatiguelife().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-fatiguelife-result-kwds"></a>[`scipy.stats.fatiguelife().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-fatiguelife-result-random-state"></a>[`scipy.stats.fatiguelife().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-fatiguelife-result-class-getitem"></a>[`scipy.stats.fatiguelife().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-fatiguelife-result-init"></a>[`scipy.stats.fatiguelife().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
