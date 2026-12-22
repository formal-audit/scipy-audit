# `scipy.stats.burr12`

[All topics](../README.md) · [`scipy.stats.burr12`](../reference/stats.md#stats-burr12) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.burr12(c, d, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-burr12-rvs"></a>[`scipy.stats.burr12.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-burr12-pdf"></a>[`scipy.stats.burr12.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-burr12-logpdf"></a>[`scipy.stats.burr12.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-burr12-cdf"></a>[`scipy.stats.burr12.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-burr12-logcdf"></a>[`scipy.stats.burr12.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-burr12-sf"></a>[`scipy.stats.burr12.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-burr12-logsf"></a>[`scipy.stats.burr12.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-burr12-ppf"></a>[`scipy.stats.burr12.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-burr12-isf"></a>[`scipy.stats.burr12.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-burr12-moment"></a>[`scipy.stats.burr12.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-burr12-stats"></a>[`scipy.stats.burr12.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-burr12-entropy"></a>[`scipy.stats.burr12.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-burr12-fit"></a>[`scipy.stats.burr12.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-burr12-expect"></a>[`scipy.stats.burr12.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-burr12-median"></a>[`scipy.stats.burr12.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-burr12-mean"></a>[`scipy.stats.burr12.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-burr12-var"></a>[`scipy.stats.burr12.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-burr12-std"></a>[`scipy.stats.burr12.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-burr12-interval"></a>[`scipy.stats.burr12.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.burr12.html#scipy.stats.burr12) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-burr12-fit-loc-scale"></a>[`scipy.stats.burr12.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-burr12-freeze"></a>[`scipy.stats.burr12.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-burr12-generic-moment"></a>[`scipy.stats.burr12.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-burr12-nnlf"></a>[`scipy.stats.burr12.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-burr12-support"></a>[`scipy.stats.burr12.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-burr12-vecentropy"></a>[`scipy.stats.burr12.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-burr12-a"></a>[`scipy.stats.burr12.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-burr12-b"></a>[`scipy.stats.burr12.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-burr12-badvalue"></a>[`scipy.stats.burr12.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-burr12-moment-type"></a>[`scipy.stats.burr12.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-burr12-name"></a>[`scipy.stats.burr12.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-burr12-numargs"></a>[`scipy.stats.burr12.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-burr12-random-state"></a>[`scipy.stats.burr12.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-burr12-shapes"></a>[`scipy.stats.burr12.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-burr12-xtol"></a>[`scipy.stats.burr12.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-burr12-call"></a>[`scipy.stats.burr12.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-burr12-getstate"></a>[`scipy.stats.burr12.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-burr12-init"></a>[`scipy.stats.burr12.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-burr12-setstate"></a>[`scipy.stats.burr12.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-burr12-result"></a>`scipy.stats.burr12()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-burr12-result-cdf"></a>[`scipy.stats.burr12().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-burr12-result-entropy"></a>[`scipy.stats.burr12().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-burr12-result-expect"></a>[`scipy.stats.burr12().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-burr12-result-interval"></a>[`scipy.stats.burr12().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-burr12-result-isf"></a>[`scipy.stats.burr12().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-burr12-result-logcdf"></a>[`scipy.stats.burr12().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-burr12-result-logpdf"></a>[`scipy.stats.burr12().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-burr12-result-logsf"></a>[`scipy.stats.burr12().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-burr12-result-mean"></a>[`scipy.stats.burr12().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-burr12-result-median"></a>[`scipy.stats.burr12().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-burr12-result-moment"></a>[`scipy.stats.burr12().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-burr12-result-pdf"></a>[`scipy.stats.burr12().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-burr12-result-ppf"></a>[`scipy.stats.burr12().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-burr12-result-rvs"></a>[`scipy.stats.burr12().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-burr12-result-sf"></a>[`scipy.stats.burr12().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-burr12-result-stats"></a>[`scipy.stats.burr12().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-burr12-result-std"></a>[`scipy.stats.burr12().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-burr12-result-support"></a>[`scipy.stats.burr12().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-burr12-result-var"></a>[`scipy.stats.burr12().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-burr12-result-a"></a>`scipy.stats.burr12().a`
- [ ] <a id="stats-burr12-result-args"></a>[`scipy.stats.burr12().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-burr12-result-b"></a>`scipy.stats.burr12().b`
- [ ] <a id="stats-burr12-result-dist"></a>[`scipy.stats.burr12().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-burr12-result-kwds"></a>[`scipy.stats.burr12().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-burr12-result-random-state"></a>[`scipy.stats.burr12().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-burr12-result-class-getitem"></a>[`scipy.stats.burr12().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-burr12-result-init"></a>[`scipy.stats.burr12().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
