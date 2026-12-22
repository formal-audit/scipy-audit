# `scipy.stats.invgamma`

[All topics](../README.md) · [`scipy.stats.invgamma`](../reference/stats.md#stats-invgamma) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.invgamma(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-invgamma-rvs"></a>[`scipy.stats.invgamma.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-invgamma-pdf"></a>[`scipy.stats.invgamma.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-invgamma-logpdf"></a>[`scipy.stats.invgamma.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-invgamma-cdf"></a>[`scipy.stats.invgamma.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-invgamma-logcdf"></a>[`scipy.stats.invgamma.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-invgamma-sf"></a>[`scipy.stats.invgamma.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-invgamma-logsf"></a>[`scipy.stats.invgamma.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-invgamma-ppf"></a>[`scipy.stats.invgamma.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-invgamma-isf"></a>[`scipy.stats.invgamma.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-invgamma-moment"></a>[`scipy.stats.invgamma.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-invgamma-stats"></a>[`scipy.stats.invgamma.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-invgamma-entropy"></a>[`scipy.stats.invgamma.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-invgamma-fit"></a>[`scipy.stats.invgamma.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-invgamma-expect"></a>[`scipy.stats.invgamma.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-invgamma-median"></a>[`scipy.stats.invgamma.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-invgamma-mean"></a>[`scipy.stats.invgamma.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-invgamma-var"></a>[`scipy.stats.invgamma.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-invgamma-std"></a>[`scipy.stats.invgamma.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-invgamma-interval"></a>[`scipy.stats.invgamma.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgamma.html#scipy.stats.invgamma) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-invgamma-fit-loc-scale"></a>[`scipy.stats.invgamma.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-invgamma-freeze"></a>[`scipy.stats.invgamma.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-invgamma-generic-moment"></a>[`scipy.stats.invgamma.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-invgamma-nnlf"></a>[`scipy.stats.invgamma.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-invgamma-support"></a>[`scipy.stats.invgamma.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-invgamma-vecentropy"></a>[`scipy.stats.invgamma.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-invgamma-a"></a>[`scipy.stats.invgamma.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-invgamma-b"></a>[`scipy.stats.invgamma.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-invgamma-badvalue"></a>[`scipy.stats.invgamma.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-invgamma-moment-type"></a>[`scipy.stats.invgamma.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-invgamma-name"></a>[`scipy.stats.invgamma.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-invgamma-numargs"></a>[`scipy.stats.invgamma.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-invgamma-random-state"></a>[`scipy.stats.invgamma.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-invgamma-shapes"></a>[`scipy.stats.invgamma.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-invgamma-xtol"></a>[`scipy.stats.invgamma.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-invgamma-call"></a>[`scipy.stats.invgamma.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-invgamma-getstate"></a>[`scipy.stats.invgamma.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-invgamma-init"></a>[`scipy.stats.invgamma.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-invgamma-setstate"></a>[`scipy.stats.invgamma.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-invgamma-result"></a>`scipy.stats.invgamma()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-invgamma-result-cdf"></a>[`scipy.stats.invgamma().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-invgamma-result-entropy"></a>[`scipy.stats.invgamma().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-invgamma-result-expect"></a>[`scipy.stats.invgamma().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-invgamma-result-interval"></a>[`scipy.stats.invgamma().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-invgamma-result-isf"></a>[`scipy.stats.invgamma().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-invgamma-result-logcdf"></a>[`scipy.stats.invgamma().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-invgamma-result-logpdf"></a>[`scipy.stats.invgamma().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-invgamma-result-logsf"></a>[`scipy.stats.invgamma().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-invgamma-result-mean"></a>[`scipy.stats.invgamma().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-invgamma-result-median"></a>[`scipy.stats.invgamma().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-invgamma-result-moment"></a>[`scipy.stats.invgamma().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-invgamma-result-pdf"></a>[`scipy.stats.invgamma().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-invgamma-result-ppf"></a>[`scipy.stats.invgamma().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-invgamma-result-rvs"></a>[`scipy.stats.invgamma().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-invgamma-result-sf"></a>[`scipy.stats.invgamma().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-invgamma-result-stats"></a>[`scipy.stats.invgamma().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-invgamma-result-std"></a>[`scipy.stats.invgamma().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-invgamma-result-support"></a>[`scipy.stats.invgamma().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-invgamma-result-var"></a>[`scipy.stats.invgamma().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-invgamma-result-a"></a>`scipy.stats.invgamma().a`
- [ ] <a id="stats-invgamma-result-args"></a>[`scipy.stats.invgamma().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-invgamma-result-b"></a>`scipy.stats.invgamma().b`
- [ ] <a id="stats-invgamma-result-dist"></a>[`scipy.stats.invgamma().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-invgamma-result-kwds"></a>[`scipy.stats.invgamma().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-invgamma-result-random-state"></a>[`scipy.stats.invgamma().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-invgamma-result-class-getitem"></a>[`scipy.stats.invgamma().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-invgamma-result-init"></a>[`scipy.stats.invgamma().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
