# `scipy.stats.gengamma`

[All topics](../README.md) · [`scipy.stats.gengamma`](../reference/stats.md#stats-gengamma) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gengamma(a, c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gengamma-rvs"></a>[`scipy.stats.gengamma.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gengamma-pdf"></a>[`scipy.stats.gengamma.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gengamma-logpdf"></a>[`scipy.stats.gengamma.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gengamma-cdf"></a>[`scipy.stats.gengamma.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gengamma-logcdf"></a>[`scipy.stats.gengamma.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gengamma-sf"></a>[`scipy.stats.gengamma.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gengamma-logsf"></a>[`scipy.stats.gengamma.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gengamma-ppf"></a>[`scipy.stats.gengamma.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gengamma-isf"></a>[`scipy.stats.gengamma.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gengamma-moment"></a>[`scipy.stats.gengamma.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gengamma-stats"></a>[`scipy.stats.gengamma.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gengamma-entropy"></a>[`scipy.stats.gengamma.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gengamma-fit"></a>[`scipy.stats.gengamma.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gengamma-expect"></a>[`scipy.stats.gengamma.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gengamma-median"></a>[`scipy.stats.gengamma.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gengamma-mean"></a>[`scipy.stats.gengamma.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gengamma-var"></a>[`scipy.stats.gengamma.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gengamma-std"></a>[`scipy.stats.gengamma.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gengamma-interval"></a>[`scipy.stats.gengamma.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gengamma.html#scipy.stats.gengamma) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gengamma-fit-loc-scale"></a>[`scipy.stats.gengamma.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gengamma-freeze"></a>[`scipy.stats.gengamma.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gengamma-generic-moment"></a>[`scipy.stats.gengamma.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gengamma-nnlf"></a>[`scipy.stats.gengamma.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gengamma-support"></a>[`scipy.stats.gengamma.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gengamma-vecentropy"></a>[`scipy.stats.gengamma.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gengamma-a"></a>[`scipy.stats.gengamma.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gengamma-b"></a>[`scipy.stats.gengamma.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gengamma-badvalue"></a>[`scipy.stats.gengamma.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gengamma-moment-type"></a>[`scipy.stats.gengamma.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gengamma-name"></a>[`scipy.stats.gengamma.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gengamma-numargs"></a>[`scipy.stats.gengamma.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gengamma-random-state"></a>[`scipy.stats.gengamma.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gengamma-shapes"></a>[`scipy.stats.gengamma.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gengamma-xtol"></a>[`scipy.stats.gengamma.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gengamma-call"></a>[`scipy.stats.gengamma.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gengamma-getstate"></a>[`scipy.stats.gengamma.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gengamma-init"></a>[`scipy.stats.gengamma.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gengamma-setstate"></a>[`scipy.stats.gengamma.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gengamma-result"></a>`scipy.stats.gengamma()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gengamma-result-cdf"></a>[`scipy.stats.gengamma().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gengamma-result-entropy"></a>[`scipy.stats.gengamma().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gengamma-result-expect"></a>[`scipy.stats.gengamma().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gengamma-result-interval"></a>[`scipy.stats.gengamma().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gengamma-result-isf"></a>[`scipy.stats.gengamma().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gengamma-result-logcdf"></a>[`scipy.stats.gengamma().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gengamma-result-logpdf"></a>[`scipy.stats.gengamma().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gengamma-result-logsf"></a>[`scipy.stats.gengamma().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gengamma-result-mean"></a>[`scipy.stats.gengamma().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gengamma-result-median"></a>[`scipy.stats.gengamma().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gengamma-result-moment"></a>[`scipy.stats.gengamma().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gengamma-result-pdf"></a>[`scipy.stats.gengamma().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gengamma-result-ppf"></a>[`scipy.stats.gengamma().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gengamma-result-rvs"></a>[`scipy.stats.gengamma().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gengamma-result-sf"></a>[`scipy.stats.gengamma().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gengamma-result-stats"></a>[`scipy.stats.gengamma().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gengamma-result-std"></a>[`scipy.stats.gengamma().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gengamma-result-support"></a>[`scipy.stats.gengamma().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gengamma-result-var"></a>[`scipy.stats.gengamma().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gengamma-result-a"></a>`scipy.stats.gengamma().a`
- [ ] <a id="stats-gengamma-result-args"></a>[`scipy.stats.gengamma().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gengamma-result-b"></a>`scipy.stats.gengamma().b`
- [ ] <a id="stats-gengamma-result-dist"></a>[`scipy.stats.gengamma().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gengamma-result-kwds"></a>[`scipy.stats.gengamma().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gengamma-result-random-state"></a>[`scipy.stats.gengamma().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gengamma-result-class-getitem"></a>[`scipy.stats.gengamma().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gengamma-result-init"></a>[`scipy.stats.gengamma().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
