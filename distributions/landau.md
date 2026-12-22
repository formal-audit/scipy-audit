# `scipy.stats.landau`

[All topics](../README.md) · [`scipy.stats.landau`](../reference/stats.md#stats-landau) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.landau(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-landau-rvs"></a>[`scipy.stats.landau.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-landau-pdf"></a>[`scipy.stats.landau.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-landau-logpdf"></a>[`scipy.stats.landau.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-landau-cdf"></a>[`scipy.stats.landau.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-landau-logcdf"></a>[`scipy.stats.landau.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-landau-sf"></a>[`scipy.stats.landau.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-landau-logsf"></a>[`scipy.stats.landau.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-landau-ppf"></a>[`scipy.stats.landau.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-landau-isf"></a>[`scipy.stats.landau.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-landau-moment"></a>[`scipy.stats.landau.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-landau-stats"></a>[`scipy.stats.landau.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-landau-entropy"></a>[`scipy.stats.landau.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-landau-fit"></a>[`scipy.stats.landau.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-landau-expect"></a>[`scipy.stats.landau.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-landau-median"></a>[`scipy.stats.landau.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-landau-mean"></a>[`scipy.stats.landau.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-landau-var"></a>[`scipy.stats.landau.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-landau-std"></a>[`scipy.stats.landau.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-landau-interval"></a>[`scipy.stats.landau.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.landau.html#scipy.stats.landau) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-landau-fit-loc-scale"></a>[`scipy.stats.landau.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-landau-freeze"></a>[`scipy.stats.landau.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-landau-generic-moment"></a>[`scipy.stats.landau.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-landau-nnlf"></a>[`scipy.stats.landau.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-landau-support"></a>[`scipy.stats.landau.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-landau-vecentropy"></a>[`scipy.stats.landau.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-landau-a"></a>[`scipy.stats.landau.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-landau-b"></a>[`scipy.stats.landau.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-landau-badvalue"></a>[`scipy.stats.landau.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-landau-moment-type"></a>[`scipy.stats.landau.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-landau-name"></a>[`scipy.stats.landau.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-landau-numargs"></a>[`scipy.stats.landau.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-landau-random-state"></a>[`scipy.stats.landau.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-landau-shapes"></a>[`scipy.stats.landau.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-landau-xtol"></a>[`scipy.stats.landau.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-landau-call"></a>[`scipy.stats.landau.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-landau-getstate"></a>[`scipy.stats.landau.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-landau-init"></a>[`scipy.stats.landau.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-landau-setstate"></a>[`scipy.stats.landau.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-landau-result"></a>`scipy.stats.landau()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-landau-result-cdf"></a>[`scipy.stats.landau().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-landau-result-entropy"></a>[`scipy.stats.landau().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-landau-result-expect"></a>[`scipy.stats.landau().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-landau-result-interval"></a>[`scipy.stats.landau().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-landau-result-isf"></a>[`scipy.stats.landau().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-landau-result-logcdf"></a>[`scipy.stats.landau().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-landau-result-logpdf"></a>[`scipy.stats.landau().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-landau-result-logsf"></a>[`scipy.stats.landau().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-landau-result-mean"></a>[`scipy.stats.landau().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-landau-result-median"></a>[`scipy.stats.landau().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-landau-result-moment"></a>[`scipy.stats.landau().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-landau-result-pdf"></a>[`scipy.stats.landau().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-landau-result-ppf"></a>[`scipy.stats.landau().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-landau-result-rvs"></a>[`scipy.stats.landau().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-landau-result-sf"></a>[`scipy.stats.landau().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-landau-result-stats"></a>[`scipy.stats.landau().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-landau-result-std"></a>[`scipy.stats.landau().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-landau-result-support"></a>[`scipy.stats.landau().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-landau-result-var"></a>[`scipy.stats.landau().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-landau-result-a"></a>`scipy.stats.landau().a`
- [ ] <a id="stats-landau-result-args"></a>[`scipy.stats.landau().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-landau-result-b"></a>`scipy.stats.landau().b`
- [ ] <a id="stats-landau-result-dist"></a>[`scipy.stats.landau().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-landau-result-kwds"></a>[`scipy.stats.landau().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-landau-result-random-state"></a>[`scipy.stats.landau().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-landau-result-class-getitem"></a>[`scipy.stats.landau().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-landau-result-init"></a>[`scipy.stats.landau().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
