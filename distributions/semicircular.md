# `scipy.stats.semicircular`

[All topics](../README.md) · [`scipy.stats.semicircular`](../reference/stats.md#stats-semicircular) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.semicircular(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-semicircular-rvs"></a>[`scipy.stats.semicircular.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-semicircular-pdf"></a>[`scipy.stats.semicircular.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-semicircular-logpdf"></a>[`scipy.stats.semicircular.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-semicircular-cdf"></a>[`scipy.stats.semicircular.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-semicircular-logcdf"></a>[`scipy.stats.semicircular.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-semicircular-sf"></a>[`scipy.stats.semicircular.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-semicircular-logsf"></a>[`scipy.stats.semicircular.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-semicircular-ppf"></a>[`scipy.stats.semicircular.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-semicircular-isf"></a>[`scipy.stats.semicircular.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-semicircular-moment"></a>[`scipy.stats.semicircular.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-semicircular-stats"></a>[`scipy.stats.semicircular.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-semicircular-entropy"></a>[`scipy.stats.semicircular.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-semicircular-fit"></a>[`scipy.stats.semicircular.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-semicircular-expect"></a>[`scipy.stats.semicircular.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-semicircular-median"></a>[`scipy.stats.semicircular.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-semicircular-mean"></a>[`scipy.stats.semicircular.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-semicircular-var"></a>[`scipy.stats.semicircular.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-semicircular-std"></a>[`scipy.stats.semicircular.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-semicircular-interval"></a>[`scipy.stats.semicircular.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.semicircular.html#scipy.stats.semicircular) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-semicircular-fit-loc-scale"></a>[`scipy.stats.semicircular.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-semicircular-freeze"></a>[`scipy.stats.semicircular.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-semicircular-generic-moment"></a>[`scipy.stats.semicircular.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-semicircular-nnlf"></a>[`scipy.stats.semicircular.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-semicircular-support"></a>[`scipy.stats.semicircular.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-semicircular-vecentropy"></a>[`scipy.stats.semicircular.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-semicircular-a"></a>[`scipy.stats.semicircular.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-semicircular-b"></a>[`scipy.stats.semicircular.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-semicircular-badvalue"></a>[`scipy.stats.semicircular.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-semicircular-moment-type"></a>[`scipy.stats.semicircular.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-semicircular-name"></a>[`scipy.stats.semicircular.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-semicircular-numargs"></a>[`scipy.stats.semicircular.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-semicircular-random-state"></a>[`scipy.stats.semicircular.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-semicircular-shapes"></a>[`scipy.stats.semicircular.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-semicircular-xtol"></a>[`scipy.stats.semicircular.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-semicircular-call"></a>[`scipy.stats.semicircular.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-semicircular-getstate"></a>[`scipy.stats.semicircular.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-semicircular-init"></a>[`scipy.stats.semicircular.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-semicircular-setstate"></a>[`scipy.stats.semicircular.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-semicircular-result"></a>`scipy.stats.semicircular()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-semicircular-result-cdf"></a>[`scipy.stats.semicircular().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-semicircular-result-entropy"></a>[`scipy.stats.semicircular().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-semicircular-result-expect"></a>[`scipy.stats.semicircular().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-semicircular-result-interval"></a>[`scipy.stats.semicircular().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-semicircular-result-isf"></a>[`scipy.stats.semicircular().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-semicircular-result-logcdf"></a>[`scipy.stats.semicircular().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-semicircular-result-logpdf"></a>[`scipy.stats.semicircular().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-semicircular-result-logsf"></a>[`scipy.stats.semicircular().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-semicircular-result-mean"></a>[`scipy.stats.semicircular().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-semicircular-result-median"></a>[`scipy.stats.semicircular().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-semicircular-result-moment"></a>[`scipy.stats.semicircular().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-semicircular-result-pdf"></a>[`scipy.stats.semicircular().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-semicircular-result-ppf"></a>[`scipy.stats.semicircular().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-semicircular-result-rvs"></a>[`scipy.stats.semicircular().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-semicircular-result-sf"></a>[`scipy.stats.semicircular().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-semicircular-result-stats"></a>[`scipy.stats.semicircular().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-semicircular-result-std"></a>[`scipy.stats.semicircular().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-semicircular-result-support"></a>[`scipy.stats.semicircular().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-semicircular-result-var"></a>[`scipy.stats.semicircular().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-semicircular-result-a"></a>`scipy.stats.semicircular().a`
- [ ] <a id="stats-semicircular-result-args"></a>[`scipy.stats.semicircular().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-semicircular-result-b"></a>`scipy.stats.semicircular().b`
- [ ] <a id="stats-semicircular-result-dist"></a>[`scipy.stats.semicircular().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-semicircular-result-kwds"></a>[`scipy.stats.semicircular().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-semicircular-result-random-state"></a>[`scipy.stats.semicircular().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-semicircular-result-class-getitem"></a>[`scipy.stats.semicircular().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-semicircular-result-init"></a>[`scipy.stats.semicircular().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
