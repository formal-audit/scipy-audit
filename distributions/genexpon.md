# `scipy.stats.genexpon`

[All topics](../README.md) · [`scipy.stats.genexpon`](../reference/stats.md#stats-genexpon) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.genexpon(a, b, c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-genexpon-rvs"></a>[`scipy.stats.genexpon.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genexpon-pdf"></a>[`scipy.stats.genexpon.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genexpon-logpdf"></a>[`scipy.stats.genexpon.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genexpon-cdf"></a>[`scipy.stats.genexpon.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genexpon-logcdf"></a>[`scipy.stats.genexpon.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genexpon-sf"></a>[`scipy.stats.genexpon.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genexpon-logsf"></a>[`scipy.stats.genexpon.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genexpon-ppf"></a>[`scipy.stats.genexpon.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genexpon-isf"></a>[`scipy.stats.genexpon.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genexpon-moment"></a>[`scipy.stats.genexpon.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genexpon-stats"></a>[`scipy.stats.genexpon.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genexpon-entropy"></a>[`scipy.stats.genexpon.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genexpon-fit"></a>[`scipy.stats.genexpon.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-genexpon-expect"></a>[`scipy.stats.genexpon.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genexpon-median"></a>[`scipy.stats.genexpon.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genexpon-mean"></a>[`scipy.stats.genexpon.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genexpon-var"></a>[`scipy.stats.genexpon.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-genexpon-std"></a>[`scipy.stats.genexpon.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genexpon-interval"></a>[`scipy.stats.genexpon.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genexpon.html#scipy.stats.genexpon) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-genexpon-fit-loc-scale"></a>[`scipy.stats.genexpon.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-genexpon-freeze"></a>[`scipy.stats.genexpon.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-genexpon-generic-moment"></a>[`scipy.stats.genexpon.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-genexpon-nnlf"></a>[`scipy.stats.genexpon.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-genexpon-support"></a>[`scipy.stats.genexpon.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genexpon-vecentropy"></a>[`scipy.stats.genexpon.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-genexpon-a"></a>[`scipy.stats.genexpon.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-genexpon-b"></a>[`scipy.stats.genexpon.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-genexpon-badvalue"></a>[`scipy.stats.genexpon.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-genexpon-moment-type"></a>[`scipy.stats.genexpon.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-genexpon-name"></a>[`scipy.stats.genexpon.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-genexpon-numargs"></a>[`scipy.stats.genexpon.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-genexpon-random-state"></a>[`scipy.stats.genexpon.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-genexpon-shapes"></a>[`scipy.stats.genexpon.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-genexpon-xtol"></a>[`scipy.stats.genexpon.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-genexpon-call"></a>[`scipy.stats.genexpon.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-genexpon-getstate"></a>[`scipy.stats.genexpon.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-genexpon-init"></a>[`scipy.stats.genexpon.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-genexpon-setstate"></a>[`scipy.stats.genexpon.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-genexpon-result"></a>`scipy.stats.genexpon()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-genexpon-result-cdf"></a>[`scipy.stats.genexpon().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genexpon-result-entropy"></a>[`scipy.stats.genexpon().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genexpon-result-expect"></a>[`scipy.stats.genexpon().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genexpon-result-interval"></a>[`scipy.stats.genexpon().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-genexpon-result-isf"></a>[`scipy.stats.genexpon().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genexpon-result-logcdf"></a>[`scipy.stats.genexpon().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genexpon-result-logpdf"></a>[`scipy.stats.genexpon().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genexpon-result-logsf"></a>[`scipy.stats.genexpon().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genexpon-result-mean"></a>[`scipy.stats.genexpon().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genexpon-result-median"></a>[`scipy.stats.genexpon().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genexpon-result-moment"></a>[`scipy.stats.genexpon().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genexpon-result-pdf"></a>[`scipy.stats.genexpon().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genexpon-result-ppf"></a>[`scipy.stats.genexpon().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genexpon-result-rvs"></a>[`scipy.stats.genexpon().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genexpon-result-sf"></a>[`scipy.stats.genexpon().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genexpon-result-stats"></a>[`scipy.stats.genexpon().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genexpon-result-std"></a>[`scipy.stats.genexpon().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genexpon-result-support"></a>[`scipy.stats.genexpon().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genexpon-result-var"></a>[`scipy.stats.genexpon().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-genexpon-result-a"></a>`scipy.stats.genexpon().a`
- [ ] <a id="stats-genexpon-result-args"></a>[`scipy.stats.genexpon().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-genexpon-result-b"></a>`scipy.stats.genexpon().b`
- [ ] <a id="stats-genexpon-result-dist"></a>[`scipy.stats.genexpon().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-genexpon-result-kwds"></a>[`scipy.stats.genexpon().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-genexpon-result-random-state"></a>[`scipy.stats.genexpon().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-genexpon-result-class-getitem"></a>[`scipy.stats.genexpon().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-genexpon-result-init"></a>[`scipy.stats.genexpon().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
