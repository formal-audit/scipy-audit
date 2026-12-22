# `scipy.stats.truncexpon`

[All topics](../README.md) · [`scipy.stats.truncexpon`](../reference/stats.md#stats-truncexpon) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.truncexpon(b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-truncexpon-rvs"></a>[`scipy.stats.truncexpon.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncexpon-pdf"></a>[`scipy.stats.truncexpon.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncexpon-logpdf"></a>[`scipy.stats.truncexpon.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncexpon-cdf"></a>[`scipy.stats.truncexpon.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncexpon-logcdf"></a>[`scipy.stats.truncexpon.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncexpon-sf"></a>[`scipy.stats.truncexpon.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncexpon-logsf"></a>[`scipy.stats.truncexpon.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncexpon-ppf"></a>[`scipy.stats.truncexpon.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncexpon-isf"></a>[`scipy.stats.truncexpon.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncexpon-moment"></a>[`scipy.stats.truncexpon.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncexpon-stats"></a>[`scipy.stats.truncexpon.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncexpon-entropy"></a>[`scipy.stats.truncexpon.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncexpon-fit"></a>[`scipy.stats.truncexpon.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-truncexpon-expect"></a>[`scipy.stats.truncexpon.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncexpon-median"></a>[`scipy.stats.truncexpon.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncexpon-mean"></a>[`scipy.stats.truncexpon.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncexpon-var"></a>[`scipy.stats.truncexpon.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-truncexpon-std"></a>[`scipy.stats.truncexpon.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncexpon-interval"></a>[`scipy.stats.truncexpon.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncexpon.html#scipy.stats.truncexpon) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-truncexpon-fit-loc-scale"></a>[`scipy.stats.truncexpon.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-truncexpon-freeze"></a>[`scipy.stats.truncexpon.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-truncexpon-generic-moment"></a>[`scipy.stats.truncexpon.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-truncexpon-nnlf"></a>[`scipy.stats.truncexpon.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-truncexpon-support"></a>[`scipy.stats.truncexpon.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncexpon-vecentropy"></a>[`scipy.stats.truncexpon.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-truncexpon-a"></a>[`scipy.stats.truncexpon.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-truncexpon-b"></a>[`scipy.stats.truncexpon.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-truncexpon-badvalue"></a>[`scipy.stats.truncexpon.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-truncexpon-moment-type"></a>[`scipy.stats.truncexpon.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-truncexpon-name"></a>[`scipy.stats.truncexpon.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-truncexpon-numargs"></a>[`scipy.stats.truncexpon.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-truncexpon-random-state"></a>[`scipy.stats.truncexpon.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-truncexpon-shapes"></a>[`scipy.stats.truncexpon.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-truncexpon-xtol"></a>[`scipy.stats.truncexpon.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-truncexpon-call"></a>[`scipy.stats.truncexpon.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-truncexpon-getstate"></a>[`scipy.stats.truncexpon.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-truncexpon-init"></a>[`scipy.stats.truncexpon.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-truncexpon-setstate"></a>[`scipy.stats.truncexpon.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-truncexpon-result"></a>`scipy.stats.truncexpon()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-truncexpon-result-cdf"></a>[`scipy.stats.truncexpon().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncexpon-result-entropy"></a>[`scipy.stats.truncexpon().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncexpon-result-expect"></a>[`scipy.stats.truncexpon().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncexpon-result-interval"></a>[`scipy.stats.truncexpon().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-truncexpon-result-isf"></a>[`scipy.stats.truncexpon().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncexpon-result-logcdf"></a>[`scipy.stats.truncexpon().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncexpon-result-logpdf"></a>[`scipy.stats.truncexpon().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncexpon-result-logsf"></a>[`scipy.stats.truncexpon().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncexpon-result-mean"></a>[`scipy.stats.truncexpon().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncexpon-result-median"></a>[`scipy.stats.truncexpon().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncexpon-result-moment"></a>[`scipy.stats.truncexpon().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncexpon-result-pdf"></a>[`scipy.stats.truncexpon().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncexpon-result-ppf"></a>[`scipy.stats.truncexpon().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncexpon-result-rvs"></a>[`scipy.stats.truncexpon().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncexpon-result-sf"></a>[`scipy.stats.truncexpon().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncexpon-result-stats"></a>[`scipy.stats.truncexpon().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncexpon-result-std"></a>[`scipy.stats.truncexpon().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncexpon-result-support"></a>[`scipy.stats.truncexpon().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncexpon-result-var"></a>[`scipy.stats.truncexpon().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-truncexpon-result-a"></a>`scipy.stats.truncexpon().a`
- [ ] <a id="stats-truncexpon-result-args"></a>[`scipy.stats.truncexpon().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-truncexpon-result-b"></a>`scipy.stats.truncexpon().b`
- [ ] <a id="stats-truncexpon-result-dist"></a>[`scipy.stats.truncexpon().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-truncexpon-result-kwds"></a>[`scipy.stats.truncexpon().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-truncexpon-result-random-state"></a>[`scipy.stats.truncexpon().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-truncexpon-result-class-getitem"></a>[`scipy.stats.truncexpon().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-truncexpon-result-init"></a>[`scipy.stats.truncexpon().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
