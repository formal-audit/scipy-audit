# `scipy.stats.nakagami`

[All topics](../README.md) · [`scipy.stats.nakagami`](../reference/stats.md#stats-nakagami) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.nakagami(nu, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-nakagami-rvs"></a>[`scipy.stats.nakagami.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nakagami-pdf"></a>[`scipy.stats.nakagami.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-nakagami-logpdf"></a>[`scipy.stats.nakagami.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-nakagami-cdf"></a>[`scipy.stats.nakagami.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nakagami-logcdf"></a>[`scipy.stats.nakagami.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nakagami-sf"></a>[`scipy.stats.nakagami.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nakagami-logsf"></a>[`scipy.stats.nakagami.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nakagami-ppf"></a>[`scipy.stats.nakagami.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nakagami-isf"></a>[`scipy.stats.nakagami.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nakagami-moment"></a>[`scipy.stats.nakagami.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nakagami-stats"></a>[`scipy.stats.nakagami.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nakagami-entropy"></a>[`scipy.stats.nakagami.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nakagami-fit"></a>[`scipy.stats.nakagami.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-nakagami-expect"></a>[`scipy.stats.nakagami.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nakagami-median"></a>[`scipy.stats.nakagami.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nakagami-mean"></a>[`scipy.stats.nakagami.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nakagami-var"></a>[`scipy.stats.nakagami.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-nakagami-std"></a>[`scipy.stats.nakagami.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nakagami-interval"></a>[`scipy.stats.nakagami.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nakagami.html#scipy.stats.nakagami) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-nakagami-fit-loc-scale"></a>[`scipy.stats.nakagami.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-nakagami-freeze"></a>[`scipy.stats.nakagami.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-nakagami-generic-moment"></a>[`scipy.stats.nakagami.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-nakagami-nnlf"></a>[`scipy.stats.nakagami.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-nakagami-support"></a>[`scipy.stats.nakagami.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nakagami-vecentropy"></a>[`scipy.stats.nakagami.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-nakagami-a"></a>[`scipy.stats.nakagami.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-nakagami-b"></a>[`scipy.stats.nakagami.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-nakagami-badvalue"></a>[`scipy.stats.nakagami.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-nakagami-moment-type"></a>[`scipy.stats.nakagami.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-nakagami-name"></a>[`scipy.stats.nakagami.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-nakagami-numargs"></a>[`scipy.stats.nakagami.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-nakagami-random-state"></a>[`scipy.stats.nakagami.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-nakagami-shapes"></a>[`scipy.stats.nakagami.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-nakagami-xtol"></a>[`scipy.stats.nakagami.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-nakagami-call"></a>[`scipy.stats.nakagami.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-nakagami-getstate"></a>[`scipy.stats.nakagami.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-nakagami-init"></a>[`scipy.stats.nakagami.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-nakagami-setstate"></a>[`scipy.stats.nakagami.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-nakagami-result"></a>`scipy.stats.nakagami()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-nakagami-result-cdf"></a>[`scipy.stats.nakagami().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nakagami-result-entropy"></a>[`scipy.stats.nakagami().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nakagami-result-expect"></a>[`scipy.stats.nakagami().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nakagami-result-interval"></a>[`scipy.stats.nakagami().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-nakagami-result-isf"></a>[`scipy.stats.nakagami().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nakagami-result-logcdf"></a>[`scipy.stats.nakagami().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nakagami-result-logpdf"></a>[`scipy.stats.nakagami().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-nakagami-result-logsf"></a>[`scipy.stats.nakagami().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nakagami-result-mean"></a>[`scipy.stats.nakagami().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nakagami-result-median"></a>[`scipy.stats.nakagami().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nakagami-result-moment"></a>[`scipy.stats.nakagami().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nakagami-result-pdf"></a>[`scipy.stats.nakagami().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-nakagami-result-ppf"></a>[`scipy.stats.nakagami().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nakagami-result-rvs"></a>[`scipy.stats.nakagami().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nakagami-result-sf"></a>[`scipy.stats.nakagami().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nakagami-result-stats"></a>[`scipy.stats.nakagami().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nakagami-result-std"></a>[`scipy.stats.nakagami().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nakagami-result-support"></a>[`scipy.stats.nakagami().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nakagami-result-var"></a>[`scipy.stats.nakagami().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-nakagami-result-a"></a>`scipy.stats.nakagami().a`
- [ ] <a id="stats-nakagami-result-args"></a>[`scipy.stats.nakagami().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-nakagami-result-b"></a>`scipy.stats.nakagami().b`
- [ ] <a id="stats-nakagami-result-dist"></a>[`scipy.stats.nakagami().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-nakagami-result-kwds"></a>[`scipy.stats.nakagami().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-nakagami-result-random-state"></a>[`scipy.stats.nakagami().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-nakagami-result-class-getitem"></a>[`scipy.stats.nakagami().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-nakagami-result-init"></a>[`scipy.stats.nakagami().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
