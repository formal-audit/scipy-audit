# `scipy.stats.loglaplace`

[All topics](../README.md) · [`scipy.stats.loglaplace`](../reference/stats.md#stats-loglaplace) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.loglaplace(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-loglaplace-rvs"></a>[`scipy.stats.loglaplace.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-loglaplace-pdf"></a>[`scipy.stats.loglaplace.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-loglaplace-logpdf"></a>[`scipy.stats.loglaplace.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-loglaplace-cdf"></a>[`scipy.stats.loglaplace.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-loglaplace-logcdf"></a>[`scipy.stats.loglaplace.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-loglaplace-sf"></a>[`scipy.stats.loglaplace.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-loglaplace-logsf"></a>[`scipy.stats.loglaplace.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-loglaplace-ppf"></a>[`scipy.stats.loglaplace.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-loglaplace-isf"></a>[`scipy.stats.loglaplace.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-loglaplace-moment"></a>[`scipy.stats.loglaplace.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-loglaplace-stats"></a>[`scipy.stats.loglaplace.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-loglaplace-entropy"></a>[`scipy.stats.loglaplace.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-loglaplace-fit"></a>[`scipy.stats.loglaplace.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-loglaplace-expect"></a>[`scipy.stats.loglaplace.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-loglaplace-median"></a>[`scipy.stats.loglaplace.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-loglaplace-mean"></a>[`scipy.stats.loglaplace.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-loglaplace-var"></a>[`scipy.stats.loglaplace.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-loglaplace-std"></a>[`scipy.stats.loglaplace.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-loglaplace-interval"></a>[`scipy.stats.loglaplace.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.loglaplace.html#scipy.stats.loglaplace) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-loglaplace-fit-loc-scale"></a>[`scipy.stats.loglaplace.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-loglaplace-freeze"></a>[`scipy.stats.loglaplace.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-loglaplace-generic-moment"></a>[`scipy.stats.loglaplace.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-loglaplace-nnlf"></a>[`scipy.stats.loglaplace.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-loglaplace-support"></a>[`scipy.stats.loglaplace.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-loglaplace-vecentropy"></a>[`scipy.stats.loglaplace.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-loglaplace-a"></a>[`scipy.stats.loglaplace.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-loglaplace-b"></a>[`scipy.stats.loglaplace.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-loglaplace-badvalue"></a>[`scipy.stats.loglaplace.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-loglaplace-moment-type"></a>[`scipy.stats.loglaplace.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-loglaplace-name"></a>[`scipy.stats.loglaplace.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-loglaplace-numargs"></a>[`scipy.stats.loglaplace.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-loglaplace-random-state"></a>[`scipy.stats.loglaplace.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-loglaplace-shapes"></a>[`scipy.stats.loglaplace.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-loglaplace-xtol"></a>[`scipy.stats.loglaplace.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-loglaplace-call"></a>[`scipy.stats.loglaplace.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-loglaplace-getstate"></a>[`scipy.stats.loglaplace.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-loglaplace-init"></a>[`scipy.stats.loglaplace.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-loglaplace-setstate"></a>[`scipy.stats.loglaplace.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-loglaplace-result"></a>`scipy.stats.loglaplace()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-loglaplace-result-cdf"></a>[`scipy.stats.loglaplace().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-loglaplace-result-entropy"></a>[`scipy.stats.loglaplace().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-loglaplace-result-expect"></a>[`scipy.stats.loglaplace().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-loglaplace-result-interval"></a>[`scipy.stats.loglaplace().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-loglaplace-result-isf"></a>[`scipy.stats.loglaplace().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-loglaplace-result-logcdf"></a>[`scipy.stats.loglaplace().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-loglaplace-result-logpdf"></a>[`scipy.stats.loglaplace().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-loglaplace-result-logsf"></a>[`scipy.stats.loglaplace().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-loglaplace-result-mean"></a>[`scipy.stats.loglaplace().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-loglaplace-result-median"></a>[`scipy.stats.loglaplace().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-loglaplace-result-moment"></a>[`scipy.stats.loglaplace().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-loglaplace-result-pdf"></a>[`scipy.stats.loglaplace().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-loglaplace-result-ppf"></a>[`scipy.stats.loglaplace().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-loglaplace-result-rvs"></a>[`scipy.stats.loglaplace().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-loglaplace-result-sf"></a>[`scipy.stats.loglaplace().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-loglaplace-result-stats"></a>[`scipy.stats.loglaplace().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-loglaplace-result-std"></a>[`scipy.stats.loglaplace().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-loglaplace-result-support"></a>[`scipy.stats.loglaplace().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-loglaplace-result-var"></a>[`scipy.stats.loglaplace().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-loglaplace-result-a"></a>`scipy.stats.loglaplace().a`
- [ ] <a id="stats-loglaplace-result-args"></a>[`scipy.stats.loglaplace().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-loglaplace-result-b"></a>`scipy.stats.loglaplace().b`
- [ ] <a id="stats-loglaplace-result-dist"></a>[`scipy.stats.loglaplace().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-loglaplace-result-kwds"></a>[`scipy.stats.loglaplace().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-loglaplace-result-random-state"></a>[`scipy.stats.loglaplace().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-loglaplace-result-class-getitem"></a>[`scipy.stats.loglaplace().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-loglaplace-result-init"></a>[`scipy.stats.loglaplace().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
