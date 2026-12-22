# `scipy.stats.trapezoid`

[All topics](../README.md) · [`scipy.stats.trapezoid`](../reference/stats.md#stats-trapezoid) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.trapezoid(c, d, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-trapezoid-rvs"></a>[`scipy.stats.trapezoid.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-trapezoid-pdf"></a>[`scipy.stats.trapezoid.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-trapezoid-logpdf"></a>[`scipy.stats.trapezoid.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-trapezoid-cdf"></a>[`scipy.stats.trapezoid.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-trapezoid-logcdf"></a>[`scipy.stats.trapezoid.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-trapezoid-sf"></a>[`scipy.stats.trapezoid.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-trapezoid-logsf"></a>[`scipy.stats.trapezoid.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-trapezoid-ppf"></a>[`scipy.stats.trapezoid.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-trapezoid-isf"></a>[`scipy.stats.trapezoid.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-trapezoid-moment"></a>[`scipy.stats.trapezoid.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-trapezoid-stats"></a>[`scipy.stats.trapezoid.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-trapezoid-entropy"></a>[`scipy.stats.trapezoid.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-trapezoid-fit"></a>[`scipy.stats.trapezoid.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-trapezoid-expect"></a>[`scipy.stats.trapezoid.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-trapezoid-median"></a>[`scipy.stats.trapezoid.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-trapezoid-mean"></a>[`scipy.stats.trapezoid.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-trapezoid-var"></a>[`scipy.stats.trapezoid.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-trapezoid-std"></a>[`scipy.stats.trapezoid.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-trapezoid-interval"></a>[`scipy.stats.trapezoid.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.trapezoid.html#scipy.stats.trapezoid) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-trapezoid-fit-loc-scale"></a>[`scipy.stats.trapezoid.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-trapezoid-freeze"></a>[`scipy.stats.trapezoid.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-trapezoid-generic-moment"></a>[`scipy.stats.trapezoid.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-trapezoid-nnlf"></a>[`scipy.stats.trapezoid.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-trapezoid-support"></a>[`scipy.stats.trapezoid.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-trapezoid-vecentropy"></a>[`scipy.stats.trapezoid.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-trapezoid-a"></a>[`scipy.stats.trapezoid.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-trapezoid-b"></a>[`scipy.stats.trapezoid.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-trapezoid-badvalue"></a>[`scipy.stats.trapezoid.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-trapezoid-moment-type"></a>[`scipy.stats.trapezoid.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-trapezoid-name"></a>[`scipy.stats.trapezoid.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-trapezoid-numargs"></a>[`scipy.stats.trapezoid.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-trapezoid-random-state"></a>[`scipy.stats.trapezoid.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-trapezoid-shapes"></a>[`scipy.stats.trapezoid.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-trapezoid-xtol"></a>[`scipy.stats.trapezoid.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-trapezoid-call"></a>[`scipy.stats.trapezoid.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-trapezoid-getstate"></a>[`scipy.stats.trapezoid.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-trapezoid-init"></a>[`scipy.stats.trapezoid.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-trapezoid-setstate"></a>[`scipy.stats.trapezoid.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-trapezoid-result"></a>`scipy.stats.trapezoid()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-trapezoid-result-cdf"></a>[`scipy.stats.trapezoid().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-trapezoid-result-entropy"></a>[`scipy.stats.trapezoid().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-trapezoid-result-expect"></a>[`scipy.stats.trapezoid().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-trapezoid-result-interval"></a>[`scipy.stats.trapezoid().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-trapezoid-result-isf"></a>[`scipy.stats.trapezoid().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-trapezoid-result-logcdf"></a>[`scipy.stats.trapezoid().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-trapezoid-result-logpdf"></a>[`scipy.stats.trapezoid().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-trapezoid-result-logsf"></a>[`scipy.stats.trapezoid().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-trapezoid-result-mean"></a>[`scipy.stats.trapezoid().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-trapezoid-result-median"></a>[`scipy.stats.trapezoid().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-trapezoid-result-moment"></a>[`scipy.stats.trapezoid().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-trapezoid-result-pdf"></a>[`scipy.stats.trapezoid().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-trapezoid-result-ppf"></a>[`scipy.stats.trapezoid().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-trapezoid-result-rvs"></a>[`scipy.stats.trapezoid().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-trapezoid-result-sf"></a>[`scipy.stats.trapezoid().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-trapezoid-result-stats"></a>[`scipy.stats.trapezoid().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-trapezoid-result-std"></a>[`scipy.stats.trapezoid().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-trapezoid-result-support"></a>[`scipy.stats.trapezoid().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-trapezoid-result-var"></a>[`scipy.stats.trapezoid().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-trapezoid-result-a"></a>`scipy.stats.trapezoid().a`
- [ ] <a id="stats-trapezoid-result-args"></a>[`scipy.stats.trapezoid().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-trapezoid-result-b"></a>`scipy.stats.trapezoid().b`
- [ ] <a id="stats-trapezoid-result-dist"></a>[`scipy.stats.trapezoid().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-trapezoid-result-kwds"></a>[`scipy.stats.trapezoid().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-trapezoid-result-random-state"></a>[`scipy.stats.trapezoid().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-trapezoid-result-class-getitem"></a>[`scipy.stats.trapezoid().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-trapezoid-result-init"></a>[`scipy.stats.trapezoid().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
