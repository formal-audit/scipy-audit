# `scipy.stats.genlogistic`

[All topics](../README.md) · [`scipy.stats.genlogistic`](../reference/stats.md#stats-genlogistic) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.genlogistic(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-genlogistic-rvs"></a>[`scipy.stats.genlogistic.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genlogistic-pdf"></a>[`scipy.stats.genlogistic.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genlogistic-logpdf"></a>[`scipy.stats.genlogistic.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genlogistic-cdf"></a>[`scipy.stats.genlogistic.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genlogistic-logcdf"></a>[`scipy.stats.genlogistic.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genlogistic-sf"></a>[`scipy.stats.genlogistic.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genlogistic-logsf"></a>[`scipy.stats.genlogistic.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genlogistic-ppf"></a>[`scipy.stats.genlogistic.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genlogistic-isf"></a>[`scipy.stats.genlogistic.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genlogistic-moment"></a>[`scipy.stats.genlogistic.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genlogistic-stats"></a>[`scipy.stats.genlogistic.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genlogistic-entropy"></a>[`scipy.stats.genlogistic.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genlogistic-fit"></a>[`scipy.stats.genlogistic.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-genlogistic-expect"></a>[`scipy.stats.genlogistic.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genlogistic-median"></a>[`scipy.stats.genlogistic.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genlogistic-mean"></a>[`scipy.stats.genlogistic.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genlogistic-var"></a>[`scipy.stats.genlogistic.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-genlogistic-std"></a>[`scipy.stats.genlogistic.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genlogistic-interval"></a>[`scipy.stats.genlogistic.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genlogistic.html#scipy.stats.genlogistic) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-genlogistic-fit-loc-scale"></a>[`scipy.stats.genlogistic.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-genlogistic-freeze"></a>[`scipy.stats.genlogistic.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-genlogistic-generic-moment"></a>[`scipy.stats.genlogistic.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-genlogistic-nnlf"></a>[`scipy.stats.genlogistic.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-genlogistic-support"></a>[`scipy.stats.genlogistic.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genlogistic-vecentropy"></a>[`scipy.stats.genlogistic.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-genlogistic-a"></a>[`scipy.stats.genlogistic.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-genlogistic-b"></a>[`scipy.stats.genlogistic.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-genlogistic-badvalue"></a>[`scipy.stats.genlogistic.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-genlogistic-moment-type"></a>[`scipy.stats.genlogistic.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-genlogistic-name"></a>[`scipy.stats.genlogistic.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-genlogistic-numargs"></a>[`scipy.stats.genlogistic.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-genlogistic-random-state"></a>[`scipy.stats.genlogistic.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-genlogistic-shapes"></a>[`scipy.stats.genlogistic.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-genlogistic-xtol"></a>[`scipy.stats.genlogistic.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-genlogistic-call"></a>[`scipy.stats.genlogistic.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-genlogistic-getstate"></a>[`scipy.stats.genlogistic.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-genlogistic-init"></a>[`scipy.stats.genlogistic.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-genlogistic-setstate"></a>[`scipy.stats.genlogistic.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-genlogistic-result"></a>`scipy.stats.genlogistic()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-genlogistic-result-cdf"></a>[`scipy.stats.genlogistic().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genlogistic-result-entropy"></a>[`scipy.stats.genlogistic().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genlogistic-result-expect"></a>[`scipy.stats.genlogistic().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genlogistic-result-interval"></a>[`scipy.stats.genlogistic().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-genlogistic-result-isf"></a>[`scipy.stats.genlogistic().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genlogistic-result-logcdf"></a>[`scipy.stats.genlogistic().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genlogistic-result-logpdf"></a>[`scipy.stats.genlogistic().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genlogistic-result-logsf"></a>[`scipy.stats.genlogistic().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genlogistic-result-mean"></a>[`scipy.stats.genlogistic().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genlogistic-result-median"></a>[`scipy.stats.genlogistic().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genlogistic-result-moment"></a>[`scipy.stats.genlogistic().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genlogistic-result-pdf"></a>[`scipy.stats.genlogistic().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genlogistic-result-ppf"></a>[`scipy.stats.genlogistic().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genlogistic-result-rvs"></a>[`scipy.stats.genlogistic().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genlogistic-result-sf"></a>[`scipy.stats.genlogistic().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genlogistic-result-stats"></a>[`scipy.stats.genlogistic().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genlogistic-result-std"></a>[`scipy.stats.genlogistic().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genlogistic-result-support"></a>[`scipy.stats.genlogistic().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genlogistic-result-var"></a>[`scipy.stats.genlogistic().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-genlogistic-result-a"></a>`scipy.stats.genlogistic().a`
- [ ] <a id="stats-genlogistic-result-args"></a>[`scipy.stats.genlogistic().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-genlogistic-result-b"></a>`scipy.stats.genlogistic().b`
- [ ] <a id="stats-genlogistic-result-dist"></a>[`scipy.stats.genlogistic().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-genlogistic-result-kwds"></a>[`scipy.stats.genlogistic().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-genlogistic-result-random-state"></a>[`scipy.stats.genlogistic().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-genlogistic-result-class-getitem"></a>[`scipy.stats.genlogistic().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-genlogistic-result-init"></a>[`scipy.stats.genlogistic().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
