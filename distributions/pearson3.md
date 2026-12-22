# `scipy.stats.pearson3`

[All topics](../README.md) · [`scipy.stats.pearson3`](../reference/stats.md#stats-pearson3) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.pearson3(skew, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-pearson3-rvs"></a>[`scipy.stats.pearson3.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-pearson3-pdf"></a>[`scipy.stats.pearson3.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-pearson3-logpdf"></a>[`scipy.stats.pearson3.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-pearson3-cdf"></a>[`scipy.stats.pearson3.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-pearson3-logcdf"></a>[`scipy.stats.pearson3.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-pearson3-sf"></a>[`scipy.stats.pearson3.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-pearson3-logsf"></a>[`scipy.stats.pearson3.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-pearson3-ppf"></a>[`scipy.stats.pearson3.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-pearson3-isf"></a>[`scipy.stats.pearson3.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-pearson3-moment"></a>[`scipy.stats.pearson3.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-pearson3-stats"></a>[`scipy.stats.pearson3.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-pearson3-entropy"></a>[`scipy.stats.pearson3.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-pearson3-fit"></a>[`scipy.stats.pearson3.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-pearson3-expect"></a>[`scipy.stats.pearson3.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-pearson3-median"></a>[`scipy.stats.pearson3.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-pearson3-mean"></a>[`scipy.stats.pearson3.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-pearson3-var"></a>[`scipy.stats.pearson3.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-pearson3-std"></a>[`scipy.stats.pearson3.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-pearson3-interval"></a>[`scipy.stats.pearson3.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pearson3.html#scipy.stats.pearson3) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-pearson3-fit-loc-scale"></a>[`scipy.stats.pearson3.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-pearson3-freeze"></a>[`scipy.stats.pearson3.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-pearson3-generic-moment"></a>[`scipy.stats.pearson3.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-pearson3-nnlf"></a>[`scipy.stats.pearson3.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-pearson3-support"></a>[`scipy.stats.pearson3.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-pearson3-vecentropy"></a>[`scipy.stats.pearson3.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-pearson3-a"></a>[`scipy.stats.pearson3.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-pearson3-b"></a>[`scipy.stats.pearson3.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-pearson3-badvalue"></a>[`scipy.stats.pearson3.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-pearson3-moment-type"></a>[`scipy.stats.pearson3.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-pearson3-name"></a>[`scipy.stats.pearson3.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-pearson3-numargs"></a>[`scipy.stats.pearson3.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-pearson3-random-state"></a>[`scipy.stats.pearson3.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-pearson3-shapes"></a>[`scipy.stats.pearson3.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-pearson3-xtol"></a>[`scipy.stats.pearson3.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-pearson3-call"></a>[`scipy.stats.pearson3.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-pearson3-getstate"></a>[`scipy.stats.pearson3.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-pearson3-init"></a>[`scipy.stats.pearson3.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-pearson3-setstate"></a>[`scipy.stats.pearson3.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-pearson3-result"></a>`scipy.stats.pearson3()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-pearson3-result-cdf"></a>[`scipy.stats.pearson3().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-pearson3-result-entropy"></a>[`scipy.stats.pearson3().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-pearson3-result-expect"></a>[`scipy.stats.pearson3().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-pearson3-result-interval"></a>[`scipy.stats.pearson3().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-pearson3-result-isf"></a>[`scipy.stats.pearson3().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-pearson3-result-logcdf"></a>[`scipy.stats.pearson3().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-pearson3-result-logpdf"></a>[`scipy.stats.pearson3().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-pearson3-result-logsf"></a>[`scipy.stats.pearson3().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-pearson3-result-mean"></a>[`scipy.stats.pearson3().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-pearson3-result-median"></a>[`scipy.stats.pearson3().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-pearson3-result-moment"></a>[`scipy.stats.pearson3().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-pearson3-result-pdf"></a>[`scipy.stats.pearson3().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-pearson3-result-ppf"></a>[`scipy.stats.pearson3().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-pearson3-result-rvs"></a>[`scipy.stats.pearson3().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-pearson3-result-sf"></a>[`scipy.stats.pearson3().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-pearson3-result-stats"></a>[`scipy.stats.pearson3().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-pearson3-result-std"></a>[`scipy.stats.pearson3().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-pearson3-result-support"></a>[`scipy.stats.pearson3().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-pearson3-result-var"></a>[`scipy.stats.pearson3().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-pearson3-result-a"></a>`scipy.stats.pearson3().a`
- [ ] <a id="stats-pearson3-result-args"></a>[`scipy.stats.pearson3().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-pearson3-result-b"></a>`scipy.stats.pearson3().b`
- [ ] <a id="stats-pearson3-result-dist"></a>[`scipy.stats.pearson3().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-pearson3-result-kwds"></a>[`scipy.stats.pearson3().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-pearson3-result-random-state"></a>[`scipy.stats.pearson3().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-pearson3-result-class-getitem"></a>[`scipy.stats.pearson3().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-pearson3-result-init"></a>[`scipy.stats.pearson3().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
