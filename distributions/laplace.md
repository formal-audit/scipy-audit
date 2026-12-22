# `scipy.stats.laplace`

[All topics](../README.md) · [`scipy.stats.laplace`](../reference/stats.md#stats-laplace) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.laplace(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-laplace-rvs"></a>[`scipy.stats.laplace.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-laplace-pdf"></a>[`scipy.stats.laplace.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-laplace-logpdf"></a>[`scipy.stats.laplace.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-laplace-cdf"></a>[`scipy.stats.laplace.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-laplace-logcdf"></a>[`scipy.stats.laplace.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-laplace-sf"></a>[`scipy.stats.laplace.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-laplace-logsf"></a>[`scipy.stats.laplace.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-laplace-ppf"></a>[`scipy.stats.laplace.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-laplace-isf"></a>[`scipy.stats.laplace.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-laplace-moment"></a>[`scipy.stats.laplace.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-laplace-stats"></a>[`scipy.stats.laplace.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-laplace-entropy"></a>[`scipy.stats.laplace.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-laplace-fit"></a>[`scipy.stats.laplace.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-laplace-expect"></a>[`scipy.stats.laplace.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-laplace-median"></a>[`scipy.stats.laplace.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-laplace-mean"></a>[`scipy.stats.laplace.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-laplace-var"></a>[`scipy.stats.laplace.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-laplace-std"></a>[`scipy.stats.laplace.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-laplace-interval"></a>[`scipy.stats.laplace.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace.html#scipy.stats.laplace) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-laplace-fit-loc-scale"></a>[`scipy.stats.laplace.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-laplace-freeze"></a>[`scipy.stats.laplace.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-laplace-generic-moment"></a>[`scipy.stats.laplace.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-laplace-nnlf"></a>[`scipy.stats.laplace.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-laplace-support"></a>[`scipy.stats.laplace.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-laplace-vecentropy"></a>[`scipy.stats.laplace.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-laplace-a"></a>[`scipy.stats.laplace.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-laplace-b"></a>[`scipy.stats.laplace.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-laplace-badvalue"></a>[`scipy.stats.laplace.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-laplace-moment-type"></a>[`scipy.stats.laplace.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-laplace-name"></a>[`scipy.stats.laplace.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-laplace-numargs"></a>[`scipy.stats.laplace.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-laplace-random-state"></a>[`scipy.stats.laplace.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-laplace-shapes"></a>[`scipy.stats.laplace.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-laplace-xtol"></a>[`scipy.stats.laplace.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-laplace-call"></a>[`scipy.stats.laplace.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-laplace-getstate"></a>[`scipy.stats.laplace.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-laplace-init"></a>[`scipy.stats.laplace.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-laplace-setstate"></a>[`scipy.stats.laplace.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-laplace-result"></a>`scipy.stats.laplace()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-laplace-result-cdf"></a>[`scipy.stats.laplace().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-laplace-result-entropy"></a>[`scipy.stats.laplace().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-laplace-result-expect"></a>[`scipy.stats.laplace().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-laplace-result-interval"></a>[`scipy.stats.laplace().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-laplace-result-isf"></a>[`scipy.stats.laplace().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-laplace-result-logcdf"></a>[`scipy.stats.laplace().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-laplace-result-logpdf"></a>[`scipy.stats.laplace().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-laplace-result-logsf"></a>[`scipy.stats.laplace().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-laplace-result-mean"></a>[`scipy.stats.laplace().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-laplace-result-median"></a>[`scipy.stats.laplace().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-laplace-result-moment"></a>[`scipy.stats.laplace().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-laplace-result-pdf"></a>[`scipy.stats.laplace().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-laplace-result-ppf"></a>[`scipy.stats.laplace().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-laplace-result-rvs"></a>[`scipy.stats.laplace().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-laplace-result-sf"></a>[`scipy.stats.laplace().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-laplace-result-stats"></a>[`scipy.stats.laplace().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-laplace-result-std"></a>[`scipy.stats.laplace().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-laplace-result-support"></a>[`scipy.stats.laplace().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-laplace-result-var"></a>[`scipy.stats.laplace().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-laplace-result-a"></a>`scipy.stats.laplace().a`
- [ ] <a id="stats-laplace-result-args"></a>[`scipy.stats.laplace().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-laplace-result-b"></a>`scipy.stats.laplace().b`
- [ ] <a id="stats-laplace-result-dist"></a>[`scipy.stats.laplace().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-laplace-result-kwds"></a>[`scipy.stats.laplace().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-laplace-result-random-state"></a>[`scipy.stats.laplace().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-laplace-result-class-getitem"></a>[`scipy.stats.laplace().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-laplace-result-init"></a>[`scipy.stats.laplace().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
