# `scipy.stats.irwinhall`

[All topics](../README.md) · [`scipy.stats.irwinhall`](../reference/stats.md#stats-irwinhall) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.irwinhall(n, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-irwinhall-rvs"></a>[`scipy.stats.irwinhall.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-irwinhall-pdf"></a>[`scipy.stats.irwinhall.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-irwinhall-logpdf"></a>[`scipy.stats.irwinhall.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-irwinhall-cdf"></a>[`scipy.stats.irwinhall.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-irwinhall-logcdf"></a>[`scipy.stats.irwinhall.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-irwinhall-sf"></a>[`scipy.stats.irwinhall.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-irwinhall-logsf"></a>[`scipy.stats.irwinhall.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-irwinhall-ppf"></a>[`scipy.stats.irwinhall.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-irwinhall-isf"></a>[`scipy.stats.irwinhall.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-irwinhall-moment"></a>[`scipy.stats.irwinhall.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-irwinhall-stats"></a>[`scipy.stats.irwinhall.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-irwinhall-entropy"></a>[`scipy.stats.irwinhall.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-irwinhall-fit"></a>[`scipy.stats.irwinhall.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-irwinhall-expect"></a>[`scipy.stats.irwinhall.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-irwinhall-median"></a>[`scipy.stats.irwinhall.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-irwinhall-mean"></a>[`scipy.stats.irwinhall.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-irwinhall-var"></a>[`scipy.stats.irwinhall.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-irwinhall-std"></a>[`scipy.stats.irwinhall.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-irwinhall-interval"></a>[`scipy.stats.irwinhall.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.irwinhall.html#scipy.stats.irwinhall) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-irwinhall-fit-loc-scale"></a>[`scipy.stats.irwinhall.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-irwinhall-freeze"></a>[`scipy.stats.irwinhall.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-irwinhall-generic-moment"></a>[`scipy.stats.irwinhall.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-irwinhall-nnlf"></a>[`scipy.stats.irwinhall.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-irwinhall-support"></a>[`scipy.stats.irwinhall.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-irwinhall-vecentropy"></a>[`scipy.stats.irwinhall.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-irwinhall-a"></a>[`scipy.stats.irwinhall.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-irwinhall-b"></a>[`scipy.stats.irwinhall.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-irwinhall-badvalue"></a>[`scipy.stats.irwinhall.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-irwinhall-moment-type"></a>[`scipy.stats.irwinhall.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-irwinhall-name"></a>[`scipy.stats.irwinhall.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-irwinhall-numargs"></a>[`scipy.stats.irwinhall.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-irwinhall-random-state"></a>[`scipy.stats.irwinhall.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-irwinhall-shapes"></a>[`scipy.stats.irwinhall.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-irwinhall-xtol"></a>[`scipy.stats.irwinhall.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-irwinhall-call"></a>[`scipy.stats.irwinhall.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-irwinhall-getstate"></a>[`scipy.stats.irwinhall.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-irwinhall-init"></a>[`scipy.stats.irwinhall.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-irwinhall-setstate"></a>[`scipy.stats.irwinhall.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-irwinhall-result"></a>`scipy.stats.irwinhall()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-irwinhall-result-cdf"></a>[`scipy.stats.irwinhall().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-irwinhall-result-entropy"></a>[`scipy.stats.irwinhall().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-irwinhall-result-expect"></a>[`scipy.stats.irwinhall().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-irwinhall-result-interval"></a>[`scipy.stats.irwinhall().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-irwinhall-result-isf"></a>[`scipy.stats.irwinhall().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-irwinhall-result-logcdf"></a>[`scipy.stats.irwinhall().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-irwinhall-result-logpdf"></a>[`scipy.stats.irwinhall().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-irwinhall-result-logsf"></a>[`scipy.stats.irwinhall().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-irwinhall-result-mean"></a>[`scipy.stats.irwinhall().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-irwinhall-result-median"></a>[`scipy.stats.irwinhall().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-irwinhall-result-moment"></a>[`scipy.stats.irwinhall().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-irwinhall-result-pdf"></a>[`scipy.stats.irwinhall().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-irwinhall-result-ppf"></a>[`scipy.stats.irwinhall().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-irwinhall-result-rvs"></a>[`scipy.stats.irwinhall().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-irwinhall-result-sf"></a>[`scipy.stats.irwinhall().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-irwinhall-result-stats"></a>[`scipy.stats.irwinhall().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-irwinhall-result-std"></a>[`scipy.stats.irwinhall().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-irwinhall-result-support"></a>[`scipy.stats.irwinhall().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-irwinhall-result-var"></a>[`scipy.stats.irwinhall().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-irwinhall-result-a"></a>`scipy.stats.irwinhall().a`
- [ ] <a id="stats-irwinhall-result-args"></a>[`scipy.stats.irwinhall().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-irwinhall-result-b"></a>`scipy.stats.irwinhall().b`
- [ ] <a id="stats-irwinhall-result-dist"></a>[`scipy.stats.irwinhall().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-irwinhall-result-kwds"></a>[`scipy.stats.irwinhall().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-irwinhall-result-random-state"></a>[`scipy.stats.irwinhall().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-irwinhall-result-class-getitem"></a>[`scipy.stats.irwinhall().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-irwinhall-result-init"></a>[`scipy.stats.irwinhall().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
