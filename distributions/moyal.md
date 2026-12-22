# `scipy.stats.moyal`

[All topics](../README.md) · [`scipy.stats.moyal`](../reference/stats.md#stats-moyal) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.moyal(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-moyal-rvs"></a>[`scipy.stats.moyal.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-moyal-pdf"></a>[`scipy.stats.moyal.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-moyal-logpdf"></a>[`scipy.stats.moyal.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-moyal-cdf"></a>[`scipy.stats.moyal.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-moyal-logcdf"></a>[`scipy.stats.moyal.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-moyal-sf"></a>[`scipy.stats.moyal.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-moyal-logsf"></a>[`scipy.stats.moyal.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-moyal-ppf"></a>[`scipy.stats.moyal.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-moyal-isf"></a>[`scipy.stats.moyal.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-moyal-moment"></a>[`scipy.stats.moyal.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-moyal-stats"></a>[`scipy.stats.moyal.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-moyal-entropy"></a>[`scipy.stats.moyal.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-moyal-fit"></a>[`scipy.stats.moyal.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-moyal-expect"></a>[`scipy.stats.moyal.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-moyal-median"></a>[`scipy.stats.moyal.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-moyal-mean"></a>[`scipy.stats.moyal.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-moyal-var"></a>[`scipy.stats.moyal.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-moyal-std"></a>[`scipy.stats.moyal.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-moyal-interval"></a>[`scipy.stats.moyal.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.moyal.html#scipy.stats.moyal) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-moyal-fit-loc-scale"></a>[`scipy.stats.moyal.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-moyal-freeze"></a>[`scipy.stats.moyal.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-moyal-generic-moment"></a>[`scipy.stats.moyal.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-moyal-nnlf"></a>[`scipy.stats.moyal.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-moyal-support"></a>[`scipy.stats.moyal.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-moyal-vecentropy"></a>[`scipy.stats.moyal.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-moyal-a"></a>[`scipy.stats.moyal.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-moyal-b"></a>[`scipy.stats.moyal.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-moyal-badvalue"></a>[`scipy.stats.moyal.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-moyal-moment-type"></a>[`scipy.stats.moyal.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-moyal-name"></a>[`scipy.stats.moyal.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-moyal-numargs"></a>[`scipy.stats.moyal.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-moyal-random-state"></a>[`scipy.stats.moyal.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-moyal-shapes"></a>[`scipy.stats.moyal.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-moyal-xtol"></a>[`scipy.stats.moyal.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-moyal-call"></a>[`scipy.stats.moyal.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-moyal-getstate"></a>[`scipy.stats.moyal.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-moyal-init"></a>[`scipy.stats.moyal.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-moyal-setstate"></a>[`scipy.stats.moyal.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-moyal-result"></a>`scipy.stats.moyal()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-moyal-result-cdf"></a>[`scipy.stats.moyal().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-moyal-result-entropy"></a>[`scipy.stats.moyal().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-moyal-result-expect"></a>[`scipy.stats.moyal().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-moyal-result-interval"></a>[`scipy.stats.moyal().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-moyal-result-isf"></a>[`scipy.stats.moyal().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-moyal-result-logcdf"></a>[`scipy.stats.moyal().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-moyal-result-logpdf"></a>[`scipy.stats.moyal().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-moyal-result-logsf"></a>[`scipy.stats.moyal().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-moyal-result-mean"></a>[`scipy.stats.moyal().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-moyal-result-median"></a>[`scipy.stats.moyal().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-moyal-result-moment"></a>[`scipy.stats.moyal().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-moyal-result-pdf"></a>[`scipy.stats.moyal().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-moyal-result-ppf"></a>[`scipy.stats.moyal().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-moyal-result-rvs"></a>[`scipy.stats.moyal().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-moyal-result-sf"></a>[`scipy.stats.moyal().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-moyal-result-stats"></a>[`scipy.stats.moyal().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-moyal-result-std"></a>[`scipy.stats.moyal().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-moyal-result-support"></a>[`scipy.stats.moyal().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-moyal-result-var"></a>[`scipy.stats.moyal().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-moyal-result-a"></a>`scipy.stats.moyal().a`
- [ ] <a id="stats-moyal-result-args"></a>[`scipy.stats.moyal().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-moyal-result-b"></a>`scipy.stats.moyal().b`
- [ ] <a id="stats-moyal-result-dist"></a>[`scipy.stats.moyal().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-moyal-result-kwds"></a>[`scipy.stats.moyal().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-moyal-result-random-state"></a>[`scipy.stats.moyal().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-moyal-result-class-getitem"></a>[`scipy.stats.moyal().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-moyal-result-init"></a>[`scipy.stats.moyal().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
