# `scipy.stats.genhalflogistic`

[All topics](../README.md) · [`scipy.stats.genhalflogistic`](../reference/stats.md#stats-genhalflogistic) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.genhalflogistic(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-genhalflogistic-rvs"></a>[`scipy.stats.genhalflogistic.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genhalflogistic-pdf"></a>[`scipy.stats.genhalflogistic.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genhalflogistic-logpdf"></a>[`scipy.stats.genhalflogistic.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genhalflogistic-cdf"></a>[`scipy.stats.genhalflogistic.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genhalflogistic-logcdf"></a>[`scipy.stats.genhalflogistic.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genhalflogistic-sf"></a>[`scipy.stats.genhalflogistic.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genhalflogistic-logsf"></a>[`scipy.stats.genhalflogistic.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genhalflogistic-ppf"></a>[`scipy.stats.genhalflogistic.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genhalflogistic-isf"></a>[`scipy.stats.genhalflogistic.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genhalflogistic-moment"></a>[`scipy.stats.genhalflogistic.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genhalflogistic-stats"></a>[`scipy.stats.genhalflogistic.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genhalflogistic-entropy"></a>[`scipy.stats.genhalflogistic.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genhalflogistic-fit"></a>[`scipy.stats.genhalflogistic.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-genhalflogistic-expect"></a>[`scipy.stats.genhalflogistic.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genhalflogistic-median"></a>[`scipy.stats.genhalflogistic.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genhalflogistic-mean"></a>[`scipy.stats.genhalflogistic.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genhalflogistic-var"></a>[`scipy.stats.genhalflogistic.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-genhalflogistic-std"></a>[`scipy.stats.genhalflogistic.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genhalflogistic-interval"></a>[`scipy.stats.genhalflogistic.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhalflogistic.html#scipy.stats.genhalflogistic) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-genhalflogistic-fit-loc-scale"></a>[`scipy.stats.genhalflogistic.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-genhalflogistic-freeze"></a>[`scipy.stats.genhalflogistic.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-genhalflogistic-generic-moment"></a>[`scipy.stats.genhalflogistic.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-genhalflogistic-nnlf"></a>[`scipy.stats.genhalflogistic.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-genhalflogistic-support"></a>[`scipy.stats.genhalflogistic.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genhalflogistic-vecentropy"></a>[`scipy.stats.genhalflogistic.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-genhalflogistic-a"></a>[`scipy.stats.genhalflogistic.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-genhalflogistic-b"></a>[`scipy.stats.genhalflogistic.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-genhalflogistic-badvalue"></a>[`scipy.stats.genhalflogistic.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-genhalflogistic-moment-type"></a>[`scipy.stats.genhalflogistic.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-genhalflogistic-name"></a>[`scipy.stats.genhalflogistic.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-genhalflogistic-numargs"></a>[`scipy.stats.genhalflogistic.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-genhalflogistic-random-state"></a>[`scipy.stats.genhalflogistic.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-genhalflogistic-shapes"></a>[`scipy.stats.genhalflogistic.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-genhalflogistic-xtol"></a>[`scipy.stats.genhalflogistic.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-genhalflogistic-call"></a>[`scipy.stats.genhalflogistic.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-genhalflogistic-getstate"></a>[`scipy.stats.genhalflogistic.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-genhalflogistic-init"></a>[`scipy.stats.genhalflogistic.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-genhalflogistic-setstate"></a>[`scipy.stats.genhalflogistic.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-genhalflogistic-result"></a>`scipy.stats.genhalflogistic()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-genhalflogistic-result-cdf"></a>[`scipy.stats.genhalflogistic().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genhalflogistic-result-entropy"></a>[`scipy.stats.genhalflogistic().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genhalflogistic-result-expect"></a>[`scipy.stats.genhalflogistic().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genhalflogistic-result-interval"></a>[`scipy.stats.genhalflogistic().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-genhalflogistic-result-isf"></a>[`scipy.stats.genhalflogistic().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genhalflogistic-result-logcdf"></a>[`scipy.stats.genhalflogistic().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genhalflogistic-result-logpdf"></a>[`scipy.stats.genhalflogistic().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genhalflogistic-result-logsf"></a>[`scipy.stats.genhalflogistic().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genhalflogistic-result-mean"></a>[`scipy.stats.genhalflogistic().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genhalflogistic-result-median"></a>[`scipy.stats.genhalflogistic().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genhalflogistic-result-moment"></a>[`scipy.stats.genhalflogistic().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genhalflogistic-result-pdf"></a>[`scipy.stats.genhalflogistic().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genhalflogistic-result-ppf"></a>[`scipy.stats.genhalflogistic().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genhalflogistic-result-rvs"></a>[`scipy.stats.genhalflogistic().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genhalflogistic-result-sf"></a>[`scipy.stats.genhalflogistic().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genhalflogistic-result-stats"></a>[`scipy.stats.genhalflogistic().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genhalflogistic-result-std"></a>[`scipy.stats.genhalflogistic().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genhalflogistic-result-support"></a>[`scipy.stats.genhalflogistic().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genhalflogistic-result-var"></a>[`scipy.stats.genhalflogistic().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-genhalflogistic-result-a"></a>`scipy.stats.genhalflogistic().a`
- [ ] <a id="stats-genhalflogistic-result-args"></a>[`scipy.stats.genhalflogistic().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-genhalflogistic-result-b"></a>`scipy.stats.genhalflogistic().b`
- [ ] <a id="stats-genhalflogistic-result-dist"></a>[`scipy.stats.genhalflogistic().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-genhalflogistic-result-kwds"></a>[`scipy.stats.genhalflogistic().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-genhalflogistic-result-random-state"></a>[`scipy.stats.genhalflogistic().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-genhalflogistic-result-class-getitem"></a>[`scipy.stats.genhalflogistic().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-genhalflogistic-result-init"></a>[`scipy.stats.genhalflogistic().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
