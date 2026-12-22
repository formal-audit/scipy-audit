# `scipy.stats.rayleigh`

[All topics](../README.md) · [`scipy.stats.rayleigh`](../reference/stats.md#stats-rayleigh) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.rayleigh(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rayleigh-rvs"></a>[`scipy.stats.rayleigh.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rayleigh-pdf"></a>[`scipy.stats.rayleigh.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rayleigh-logpdf"></a>[`scipy.stats.rayleigh.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rayleigh-cdf"></a>[`scipy.stats.rayleigh.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rayleigh-logcdf"></a>[`scipy.stats.rayleigh.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rayleigh-sf"></a>[`scipy.stats.rayleigh.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rayleigh-logsf"></a>[`scipy.stats.rayleigh.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rayleigh-ppf"></a>[`scipy.stats.rayleigh.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rayleigh-isf"></a>[`scipy.stats.rayleigh.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rayleigh-moment"></a>[`scipy.stats.rayleigh.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rayleigh-stats"></a>[`scipy.stats.rayleigh.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rayleigh-entropy"></a>[`scipy.stats.rayleigh.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rayleigh-fit"></a>[`scipy.stats.rayleigh.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-rayleigh-expect"></a>[`scipy.stats.rayleigh.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rayleigh-median"></a>[`scipy.stats.rayleigh.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rayleigh-mean"></a>[`scipy.stats.rayleigh.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rayleigh-var"></a>[`scipy.stats.rayleigh.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-rayleigh-std"></a>[`scipy.stats.rayleigh.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rayleigh-interval"></a>[`scipy.stats.rayleigh.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rayleigh.html#scipy.stats.rayleigh) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-rayleigh-fit-loc-scale"></a>[`scipy.stats.rayleigh.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-rayleigh-freeze"></a>[`scipy.stats.rayleigh.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rayleigh-generic-moment"></a>[`scipy.stats.rayleigh.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-rayleigh-nnlf"></a>[`scipy.stats.rayleigh.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-rayleigh-support"></a>[`scipy.stats.rayleigh.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rayleigh-vecentropy"></a>[`scipy.stats.rayleigh.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rayleigh-a"></a>[`scipy.stats.rayleigh.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-rayleigh-b"></a>[`scipy.stats.rayleigh.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-rayleigh-badvalue"></a>[`scipy.stats.rayleigh.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-rayleigh-moment-type"></a>[`scipy.stats.rayleigh.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-rayleigh-name"></a>[`scipy.stats.rayleigh.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-rayleigh-numargs"></a>[`scipy.stats.rayleigh.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rayleigh-random-state"></a>[`scipy.stats.rayleigh.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-rayleigh-shapes"></a>[`scipy.stats.rayleigh.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-rayleigh-xtol"></a>[`scipy.stats.rayleigh.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rayleigh-call"></a>[`scipy.stats.rayleigh.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-rayleigh-getstate"></a>[`scipy.stats.rayleigh.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-rayleigh-init"></a>[`scipy.stats.rayleigh.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-rayleigh-setstate"></a>[`scipy.stats.rayleigh.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-rayleigh-result"></a>`scipy.stats.rayleigh()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-rayleigh-result-cdf"></a>[`scipy.stats.rayleigh().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rayleigh-result-entropy"></a>[`scipy.stats.rayleigh().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rayleigh-result-expect"></a>[`scipy.stats.rayleigh().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rayleigh-result-interval"></a>[`scipy.stats.rayleigh().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rayleigh-result-isf"></a>[`scipy.stats.rayleigh().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rayleigh-result-logcdf"></a>[`scipy.stats.rayleigh().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rayleigh-result-logpdf"></a>[`scipy.stats.rayleigh().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rayleigh-result-logsf"></a>[`scipy.stats.rayleigh().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rayleigh-result-mean"></a>[`scipy.stats.rayleigh().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rayleigh-result-median"></a>[`scipy.stats.rayleigh().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rayleigh-result-moment"></a>[`scipy.stats.rayleigh().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rayleigh-result-pdf"></a>[`scipy.stats.rayleigh().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rayleigh-result-ppf"></a>[`scipy.stats.rayleigh().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rayleigh-result-rvs"></a>[`scipy.stats.rayleigh().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rayleigh-result-sf"></a>[`scipy.stats.rayleigh().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rayleigh-result-stats"></a>[`scipy.stats.rayleigh().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rayleigh-result-std"></a>[`scipy.stats.rayleigh().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rayleigh-result-support"></a>[`scipy.stats.rayleigh().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rayleigh-result-var"></a>[`scipy.stats.rayleigh().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-rayleigh-result-a"></a>`scipy.stats.rayleigh().a`
- [ ] <a id="stats-rayleigh-result-args"></a>[`scipy.stats.rayleigh().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-rayleigh-result-b"></a>`scipy.stats.rayleigh().b`
- [ ] <a id="stats-rayleigh-result-dist"></a>[`scipy.stats.rayleigh().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-rayleigh-result-kwds"></a>[`scipy.stats.rayleigh().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-rayleigh-result-random-state"></a>[`scipy.stats.rayleigh().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-rayleigh-result-class-getitem"></a>[`scipy.stats.rayleigh().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-rayleigh-result-init"></a>[`scipy.stats.rayleigh().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
