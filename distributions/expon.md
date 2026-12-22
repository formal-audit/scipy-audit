# `scipy.stats.expon`

[All topics](../README.md) · [`scipy.stats.expon`](../reference/stats.md#stats-expon) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.expon(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-expon-rvs"></a>[`scipy.stats.expon.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-expon-pdf"></a>[`scipy.stats.expon.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-expon-logpdf"></a>[`scipy.stats.expon.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-expon-cdf"></a>[`scipy.stats.expon.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-expon-logcdf"></a>[`scipy.stats.expon.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-expon-sf"></a>[`scipy.stats.expon.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-expon-logsf"></a>[`scipy.stats.expon.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-expon-ppf"></a>[`scipy.stats.expon.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-expon-isf"></a>[`scipy.stats.expon.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-expon-moment"></a>[`scipy.stats.expon.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-expon-stats"></a>[`scipy.stats.expon.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-expon-entropy"></a>[`scipy.stats.expon.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-expon-fit"></a>[`scipy.stats.expon.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-expon-expect"></a>[`scipy.stats.expon.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-expon-median"></a>[`scipy.stats.expon.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-expon-mean"></a>[`scipy.stats.expon.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-expon-var"></a>[`scipy.stats.expon.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-expon-std"></a>[`scipy.stats.expon.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-expon-interval"></a>[`scipy.stats.expon.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.expon.html#scipy.stats.expon) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-expon-fit-loc-scale"></a>[`scipy.stats.expon.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-expon-freeze"></a>[`scipy.stats.expon.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-expon-generic-moment"></a>[`scipy.stats.expon.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-expon-nnlf"></a>[`scipy.stats.expon.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-expon-support"></a>[`scipy.stats.expon.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-expon-vecentropy"></a>[`scipy.stats.expon.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-expon-a"></a>[`scipy.stats.expon.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-expon-b"></a>[`scipy.stats.expon.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-expon-badvalue"></a>[`scipy.stats.expon.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-expon-moment-type"></a>[`scipy.stats.expon.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-expon-name"></a>[`scipy.stats.expon.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-expon-numargs"></a>[`scipy.stats.expon.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-expon-random-state"></a>[`scipy.stats.expon.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-expon-shapes"></a>[`scipy.stats.expon.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-expon-xtol"></a>[`scipy.stats.expon.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-expon-call"></a>[`scipy.stats.expon.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-expon-getstate"></a>[`scipy.stats.expon.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-expon-init"></a>[`scipy.stats.expon.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-expon-setstate"></a>[`scipy.stats.expon.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-expon-result"></a>`scipy.stats.expon()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-expon-result-cdf"></a>[`scipy.stats.expon().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-expon-result-entropy"></a>[`scipy.stats.expon().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-expon-result-expect"></a>[`scipy.stats.expon().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-expon-result-interval"></a>[`scipy.stats.expon().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-expon-result-isf"></a>[`scipy.stats.expon().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-expon-result-logcdf"></a>[`scipy.stats.expon().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-expon-result-logpdf"></a>[`scipy.stats.expon().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-expon-result-logsf"></a>[`scipy.stats.expon().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-expon-result-mean"></a>[`scipy.stats.expon().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-expon-result-median"></a>[`scipy.stats.expon().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-expon-result-moment"></a>[`scipy.stats.expon().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-expon-result-pdf"></a>[`scipy.stats.expon().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-expon-result-ppf"></a>[`scipy.stats.expon().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-expon-result-rvs"></a>[`scipy.stats.expon().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-expon-result-sf"></a>[`scipy.stats.expon().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-expon-result-stats"></a>[`scipy.stats.expon().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-expon-result-std"></a>[`scipy.stats.expon().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-expon-result-support"></a>[`scipy.stats.expon().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-expon-result-var"></a>[`scipy.stats.expon().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-expon-result-a"></a>`scipy.stats.expon().a`
- [ ] <a id="stats-expon-result-args"></a>[`scipy.stats.expon().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-expon-result-b"></a>`scipy.stats.expon().b`
- [ ] <a id="stats-expon-result-dist"></a>[`scipy.stats.expon().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-expon-result-kwds"></a>[`scipy.stats.expon().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-expon-result-random-state"></a>[`scipy.stats.expon().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-expon-result-class-getitem"></a>[`scipy.stats.expon().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-expon-result-init"></a>[`scipy.stats.expon().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
