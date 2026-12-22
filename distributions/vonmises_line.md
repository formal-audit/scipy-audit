# `scipy.stats.vonmises_line`

[All topics](../README.md) · [`scipy.stats.vonmises_line`](../reference/stats.md#stats-vonmises-line) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.vonmises_line(kappa, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-vonmises-line-rvs"></a>[`scipy.stats.vonmises_line.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-vonmises-line-pdf"></a>[`scipy.stats.vonmises_line.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-vonmises-line-logpdf"></a>[`scipy.stats.vonmises_line.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-vonmises-line-cdf"></a>[`scipy.stats.vonmises_line.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-vonmises-line-logcdf"></a>[`scipy.stats.vonmises_line.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-vonmises-line-sf"></a>[`scipy.stats.vonmises_line.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-vonmises-line-logsf"></a>[`scipy.stats.vonmises_line.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-vonmises-line-ppf"></a>[`scipy.stats.vonmises_line.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-vonmises-line-isf"></a>[`scipy.stats.vonmises_line.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-vonmises-line-moment"></a>[`scipy.stats.vonmises_line.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-vonmises-line-stats"></a>[`scipy.stats.vonmises_line.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-vonmises-line-entropy"></a>[`scipy.stats.vonmises_line.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-vonmises-line-fit"></a>[`scipy.stats.vonmises_line.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-vonmises-line-expect"></a>[`scipy.stats.vonmises_line.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-vonmises-line-median"></a>[`scipy.stats.vonmises_line.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-vonmises-line-mean"></a>[`scipy.stats.vonmises_line.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-vonmises-line-var"></a>[`scipy.stats.vonmises_line.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-vonmises-line-std"></a>[`scipy.stats.vonmises_line.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-vonmises-line-interval"></a>[`scipy.stats.vonmises_line.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.vonmises_line.html#scipy.stats.vonmises_line) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-vonmises-line-fit-loc-scale"></a>[`scipy.stats.vonmises_line.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-vonmises-line-freeze"></a>[`scipy.stats.vonmises_line.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-vonmises-line-generic-moment"></a>[`scipy.stats.vonmises_line.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-vonmises-line-nnlf"></a>[`scipy.stats.vonmises_line.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-vonmises-line-support"></a>[`scipy.stats.vonmises_line.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-vonmises-line-vecentropy"></a>[`scipy.stats.vonmises_line.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-vonmises-line-a"></a>[`scipy.stats.vonmises_line.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-vonmises-line-b"></a>[`scipy.stats.vonmises_line.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-vonmises-line-badvalue"></a>[`scipy.stats.vonmises_line.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-vonmises-line-moment-type"></a>[`scipy.stats.vonmises_line.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-vonmises-line-name"></a>[`scipy.stats.vonmises_line.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-vonmises-line-numargs"></a>[`scipy.stats.vonmises_line.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-vonmises-line-random-state"></a>[`scipy.stats.vonmises_line.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-vonmises-line-shapes"></a>[`scipy.stats.vonmises_line.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-vonmises-line-xtol"></a>[`scipy.stats.vonmises_line.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-vonmises-line-call"></a>[`scipy.stats.vonmises_line.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-vonmises-line-getstate"></a>[`scipy.stats.vonmises_line.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-vonmises-line-init"></a>[`scipy.stats.vonmises_line.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-vonmises-line-setstate"></a>[`scipy.stats.vonmises_line.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-vonmises-line-result"></a>`scipy.stats.vonmises_line()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-vonmises-line-result-cdf"></a>[`scipy.stats.vonmises_line().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-vonmises-line-result-entropy"></a>[`scipy.stats.vonmises_line().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-vonmises-line-result-expect"></a>[`scipy.stats.vonmises_line().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-vonmises-line-result-interval"></a>[`scipy.stats.vonmises_line().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-vonmises-line-result-isf"></a>[`scipy.stats.vonmises_line().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-vonmises-line-result-logcdf"></a>[`scipy.stats.vonmises_line().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-vonmises-line-result-logpdf"></a>[`scipy.stats.vonmises_line().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-vonmises-line-result-logsf"></a>[`scipy.stats.vonmises_line().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-vonmises-line-result-mean"></a>[`scipy.stats.vonmises_line().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-vonmises-line-result-median"></a>[`scipy.stats.vonmises_line().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-vonmises-line-result-moment"></a>[`scipy.stats.vonmises_line().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-vonmises-line-result-pdf"></a>[`scipy.stats.vonmises_line().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-vonmises-line-result-ppf"></a>[`scipy.stats.vonmises_line().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-vonmises-line-result-rvs"></a>[`scipy.stats.vonmises_line().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-vonmises-line-result-sf"></a>[`scipy.stats.vonmises_line().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-vonmises-line-result-stats"></a>[`scipy.stats.vonmises_line().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-vonmises-line-result-std"></a>[`scipy.stats.vonmises_line().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-vonmises-line-result-support"></a>[`scipy.stats.vonmises_line().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-vonmises-line-result-var"></a>[`scipy.stats.vonmises_line().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-vonmises-line-result-a"></a>`scipy.stats.vonmises_line().a`
- [ ] <a id="stats-vonmises-line-result-args"></a>[`scipy.stats.vonmises_line().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-vonmises-line-result-b"></a>`scipy.stats.vonmises_line().b`
- [ ] <a id="stats-vonmises-line-result-dist"></a>[`scipy.stats.vonmises_line().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-vonmises-line-result-kwds"></a>[`scipy.stats.vonmises_line().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-vonmises-line-result-random-state"></a>[`scipy.stats.vonmises_line().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-vonmises-line-result-class-getitem"></a>[`scipy.stats.vonmises_line().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-vonmises-line-result-init"></a>[`scipy.stats.vonmises_line().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
