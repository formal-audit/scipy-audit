# `scipy.stats.fisk`

[All topics](../README.md) · [`scipy.stats.fisk`](../reference/stats.md#stats-fisk) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.fisk(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-fisk-rvs"></a>[`scipy.stats.fisk.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-fisk-pdf"></a>[`scipy.stats.fisk.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-fisk-logpdf"></a>[`scipy.stats.fisk.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-fisk-cdf"></a>[`scipy.stats.fisk.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-fisk-logcdf"></a>[`scipy.stats.fisk.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-fisk-sf"></a>[`scipy.stats.fisk.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-fisk-logsf"></a>[`scipy.stats.fisk.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-fisk-ppf"></a>[`scipy.stats.fisk.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-fisk-isf"></a>[`scipy.stats.fisk.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-fisk-moment"></a>[`scipy.stats.fisk.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-fisk-stats"></a>[`scipy.stats.fisk.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-fisk-entropy"></a>[`scipy.stats.fisk.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-fisk-fit"></a>[`scipy.stats.fisk.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-fisk-expect"></a>[`scipy.stats.fisk.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-fisk-median"></a>[`scipy.stats.fisk.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-fisk-mean"></a>[`scipy.stats.fisk.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-fisk-var"></a>[`scipy.stats.fisk.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-fisk-std"></a>[`scipy.stats.fisk.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-fisk-interval"></a>[`scipy.stats.fisk.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisk.html#scipy.stats.fisk) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-fisk-fit-loc-scale"></a>[`scipy.stats.fisk.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-fisk-freeze"></a>[`scipy.stats.fisk.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-fisk-generic-moment"></a>[`scipy.stats.fisk.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-fisk-nnlf"></a>[`scipy.stats.fisk.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-fisk-support"></a>[`scipy.stats.fisk.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-fisk-vecentropy"></a>[`scipy.stats.fisk.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-fisk-a"></a>[`scipy.stats.fisk.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-fisk-b"></a>[`scipy.stats.fisk.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-fisk-badvalue"></a>[`scipy.stats.fisk.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-fisk-moment-type"></a>[`scipy.stats.fisk.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-fisk-name"></a>[`scipy.stats.fisk.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-fisk-numargs"></a>[`scipy.stats.fisk.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-fisk-random-state"></a>[`scipy.stats.fisk.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-fisk-shapes"></a>[`scipy.stats.fisk.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-fisk-xtol"></a>[`scipy.stats.fisk.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-fisk-call"></a>[`scipy.stats.fisk.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-fisk-getstate"></a>[`scipy.stats.fisk.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-fisk-init"></a>[`scipy.stats.fisk.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-fisk-setstate"></a>[`scipy.stats.fisk.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-fisk-result"></a>`scipy.stats.fisk()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-fisk-result-cdf"></a>[`scipy.stats.fisk().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-fisk-result-entropy"></a>[`scipy.stats.fisk().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-fisk-result-expect"></a>[`scipy.stats.fisk().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-fisk-result-interval"></a>[`scipy.stats.fisk().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-fisk-result-isf"></a>[`scipy.stats.fisk().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-fisk-result-logcdf"></a>[`scipy.stats.fisk().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-fisk-result-logpdf"></a>[`scipy.stats.fisk().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-fisk-result-logsf"></a>[`scipy.stats.fisk().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-fisk-result-mean"></a>[`scipy.stats.fisk().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-fisk-result-median"></a>[`scipy.stats.fisk().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-fisk-result-moment"></a>[`scipy.stats.fisk().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-fisk-result-pdf"></a>[`scipy.stats.fisk().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-fisk-result-ppf"></a>[`scipy.stats.fisk().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-fisk-result-rvs"></a>[`scipy.stats.fisk().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-fisk-result-sf"></a>[`scipy.stats.fisk().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-fisk-result-stats"></a>[`scipy.stats.fisk().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-fisk-result-std"></a>[`scipy.stats.fisk().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-fisk-result-support"></a>[`scipy.stats.fisk().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-fisk-result-var"></a>[`scipy.stats.fisk().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-fisk-result-a"></a>`scipy.stats.fisk().a`
- [ ] <a id="stats-fisk-result-args"></a>[`scipy.stats.fisk().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-fisk-result-b"></a>`scipy.stats.fisk().b`
- [ ] <a id="stats-fisk-result-dist"></a>[`scipy.stats.fisk().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-fisk-result-kwds"></a>[`scipy.stats.fisk().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-fisk-result-random-state"></a>[`scipy.stats.fisk().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-fisk-result-class-getitem"></a>[`scipy.stats.fisk().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-fisk-result-init"></a>[`scipy.stats.fisk().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
