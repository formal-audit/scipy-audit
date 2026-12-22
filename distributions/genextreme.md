# `scipy.stats.genextreme`

[All topics](../README.md) · [`scipy.stats.genextreme`](../reference/stats.md#stats-genextreme) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.genextreme(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-genextreme-rvs"></a>[`scipy.stats.genextreme.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genextreme-pdf"></a>[`scipy.stats.genextreme.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genextreme-logpdf"></a>[`scipy.stats.genextreme.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genextreme-cdf"></a>[`scipy.stats.genextreme.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genextreme-logcdf"></a>[`scipy.stats.genextreme.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genextreme-sf"></a>[`scipy.stats.genextreme.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genextreme-logsf"></a>[`scipy.stats.genextreme.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genextreme-ppf"></a>[`scipy.stats.genextreme.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genextreme-isf"></a>[`scipy.stats.genextreme.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genextreme-moment"></a>[`scipy.stats.genextreme.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genextreme-stats"></a>[`scipy.stats.genextreme.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genextreme-entropy"></a>[`scipy.stats.genextreme.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genextreme-fit"></a>[`scipy.stats.genextreme.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-genextreme-expect"></a>[`scipy.stats.genextreme.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genextreme-median"></a>[`scipy.stats.genextreme.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genextreme-mean"></a>[`scipy.stats.genextreme.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genextreme-var"></a>[`scipy.stats.genextreme.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-genextreme-std"></a>[`scipy.stats.genextreme.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genextreme-interval"></a>[`scipy.stats.genextreme.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genextreme.html#scipy.stats.genextreme) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-genextreme-fit-loc-scale"></a>[`scipy.stats.genextreme.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-genextreme-freeze"></a>[`scipy.stats.genextreme.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-genextreme-generic-moment"></a>[`scipy.stats.genextreme.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-genextreme-nnlf"></a>[`scipy.stats.genextreme.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-genextreme-support"></a>[`scipy.stats.genextreme.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genextreme-vecentropy"></a>[`scipy.stats.genextreme.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-genextreme-a"></a>[`scipy.stats.genextreme.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-genextreme-b"></a>[`scipy.stats.genextreme.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-genextreme-badvalue"></a>[`scipy.stats.genextreme.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-genextreme-moment-type"></a>[`scipy.stats.genextreme.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-genextreme-name"></a>[`scipy.stats.genextreme.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-genextreme-numargs"></a>[`scipy.stats.genextreme.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-genextreme-random-state"></a>[`scipy.stats.genextreme.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-genextreme-shapes"></a>[`scipy.stats.genextreme.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-genextreme-xtol"></a>[`scipy.stats.genextreme.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-genextreme-call"></a>[`scipy.stats.genextreme.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-genextreme-getstate"></a>[`scipy.stats.genextreme.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-genextreme-init"></a>[`scipy.stats.genextreme.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-genextreme-setstate"></a>[`scipy.stats.genextreme.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-genextreme-result"></a>`scipy.stats.genextreme()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-genextreme-result-cdf"></a>[`scipy.stats.genextreme().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genextreme-result-entropy"></a>[`scipy.stats.genextreme().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genextreme-result-expect"></a>[`scipy.stats.genextreme().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genextreme-result-interval"></a>[`scipy.stats.genextreme().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-genextreme-result-isf"></a>[`scipy.stats.genextreme().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genextreme-result-logcdf"></a>[`scipy.stats.genextreme().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genextreme-result-logpdf"></a>[`scipy.stats.genextreme().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genextreme-result-logsf"></a>[`scipy.stats.genextreme().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genextreme-result-mean"></a>[`scipy.stats.genextreme().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genextreme-result-median"></a>[`scipy.stats.genextreme().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genextreme-result-moment"></a>[`scipy.stats.genextreme().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genextreme-result-pdf"></a>[`scipy.stats.genextreme().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genextreme-result-ppf"></a>[`scipy.stats.genextreme().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genextreme-result-rvs"></a>[`scipy.stats.genextreme().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genextreme-result-sf"></a>[`scipy.stats.genextreme().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genextreme-result-stats"></a>[`scipy.stats.genextreme().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genextreme-result-std"></a>[`scipy.stats.genextreme().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genextreme-result-support"></a>[`scipy.stats.genextreme().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genextreme-result-var"></a>[`scipy.stats.genextreme().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-genextreme-result-a"></a>`scipy.stats.genextreme().a`
- [ ] <a id="stats-genextreme-result-args"></a>[`scipy.stats.genextreme().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-genextreme-result-b"></a>`scipy.stats.genextreme().b`
- [ ] <a id="stats-genextreme-result-dist"></a>[`scipy.stats.genextreme().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-genextreme-result-kwds"></a>[`scipy.stats.genextreme().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-genextreme-result-random-state"></a>[`scipy.stats.genextreme().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-genextreme-result-class-getitem"></a>[`scipy.stats.genextreme().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-genextreme-result-init"></a>[`scipy.stats.genextreme().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
