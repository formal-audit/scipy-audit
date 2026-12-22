# `scipy.stats.laplace_asymmetric`

[All topics](../README.md) · [`scipy.stats.laplace_asymmetric`](../reference/stats.md#stats-laplace-asymmetric) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.laplace_asymmetric(kappa, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-laplace-asymmetric-rvs"></a>[`scipy.stats.laplace_asymmetric.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-laplace-asymmetric-pdf"></a>[`scipy.stats.laplace_asymmetric.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-laplace-asymmetric-logpdf"></a>[`scipy.stats.laplace_asymmetric.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-laplace-asymmetric-cdf"></a>[`scipy.stats.laplace_asymmetric.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-laplace-asymmetric-logcdf"></a>[`scipy.stats.laplace_asymmetric.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-laplace-asymmetric-sf"></a>[`scipy.stats.laplace_asymmetric.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-laplace-asymmetric-logsf"></a>[`scipy.stats.laplace_asymmetric.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-laplace-asymmetric-ppf"></a>[`scipy.stats.laplace_asymmetric.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-laplace-asymmetric-isf"></a>[`scipy.stats.laplace_asymmetric.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-laplace-asymmetric-moment"></a>[`scipy.stats.laplace_asymmetric.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-laplace-asymmetric-stats"></a>[`scipy.stats.laplace_asymmetric.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-laplace-asymmetric-entropy"></a>[`scipy.stats.laplace_asymmetric.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-laplace-asymmetric-fit"></a>[`scipy.stats.laplace_asymmetric.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-laplace-asymmetric-expect"></a>[`scipy.stats.laplace_asymmetric.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-laplace-asymmetric-median"></a>[`scipy.stats.laplace_asymmetric.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-laplace-asymmetric-mean"></a>[`scipy.stats.laplace_asymmetric.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-laplace-asymmetric-var"></a>[`scipy.stats.laplace_asymmetric.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-laplace-asymmetric-std"></a>[`scipy.stats.laplace_asymmetric.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-laplace-asymmetric-interval"></a>[`scipy.stats.laplace_asymmetric.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.laplace_asymmetric.html#scipy.stats.laplace_asymmetric) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-laplace-asymmetric-fit-loc-scale"></a>[`scipy.stats.laplace_asymmetric.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-laplace-asymmetric-freeze"></a>[`scipy.stats.laplace_asymmetric.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-laplace-asymmetric-generic-moment"></a>[`scipy.stats.laplace_asymmetric.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-laplace-asymmetric-nnlf"></a>[`scipy.stats.laplace_asymmetric.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-laplace-asymmetric-support"></a>[`scipy.stats.laplace_asymmetric.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-laplace-asymmetric-vecentropy"></a>[`scipy.stats.laplace_asymmetric.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-laplace-asymmetric-a"></a>[`scipy.stats.laplace_asymmetric.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-laplace-asymmetric-b"></a>[`scipy.stats.laplace_asymmetric.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-laplace-asymmetric-badvalue"></a>[`scipy.stats.laplace_asymmetric.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-laplace-asymmetric-moment-type"></a>[`scipy.stats.laplace_asymmetric.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-laplace-asymmetric-name"></a>[`scipy.stats.laplace_asymmetric.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-laplace-asymmetric-numargs"></a>[`scipy.stats.laplace_asymmetric.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-laplace-asymmetric-random-state"></a>[`scipy.stats.laplace_asymmetric.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-laplace-asymmetric-shapes"></a>[`scipy.stats.laplace_asymmetric.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-laplace-asymmetric-xtol"></a>[`scipy.stats.laplace_asymmetric.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-laplace-asymmetric-call"></a>[`scipy.stats.laplace_asymmetric.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-laplace-asymmetric-getstate"></a>[`scipy.stats.laplace_asymmetric.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-laplace-asymmetric-init"></a>[`scipy.stats.laplace_asymmetric.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-laplace-asymmetric-setstate"></a>[`scipy.stats.laplace_asymmetric.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-laplace-asymmetric-result"></a>`scipy.stats.laplace_asymmetric()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-laplace-asymmetric-result-cdf"></a>[`scipy.stats.laplace_asymmetric().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-laplace-asymmetric-result-entropy"></a>[`scipy.stats.laplace_asymmetric().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-laplace-asymmetric-result-expect"></a>[`scipy.stats.laplace_asymmetric().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-laplace-asymmetric-result-interval"></a>[`scipy.stats.laplace_asymmetric().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-laplace-asymmetric-result-isf"></a>[`scipy.stats.laplace_asymmetric().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-laplace-asymmetric-result-logcdf"></a>[`scipy.stats.laplace_asymmetric().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-laplace-asymmetric-result-logpdf"></a>[`scipy.stats.laplace_asymmetric().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-laplace-asymmetric-result-logsf"></a>[`scipy.stats.laplace_asymmetric().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-laplace-asymmetric-result-mean"></a>[`scipy.stats.laplace_asymmetric().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-laplace-asymmetric-result-median"></a>[`scipy.stats.laplace_asymmetric().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-laplace-asymmetric-result-moment"></a>[`scipy.stats.laplace_asymmetric().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-laplace-asymmetric-result-pdf"></a>[`scipy.stats.laplace_asymmetric().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-laplace-asymmetric-result-ppf"></a>[`scipy.stats.laplace_asymmetric().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-laplace-asymmetric-result-rvs"></a>[`scipy.stats.laplace_asymmetric().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-laplace-asymmetric-result-sf"></a>[`scipy.stats.laplace_asymmetric().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-laplace-asymmetric-result-stats"></a>[`scipy.stats.laplace_asymmetric().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-laplace-asymmetric-result-std"></a>[`scipy.stats.laplace_asymmetric().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-laplace-asymmetric-result-support"></a>[`scipy.stats.laplace_asymmetric().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-laplace-asymmetric-result-var"></a>[`scipy.stats.laplace_asymmetric().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-laplace-asymmetric-result-a"></a>`scipy.stats.laplace_asymmetric().a`
- [ ] <a id="stats-laplace-asymmetric-result-args"></a>[`scipy.stats.laplace_asymmetric().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-laplace-asymmetric-result-b"></a>`scipy.stats.laplace_asymmetric().b`
- [ ] <a id="stats-laplace-asymmetric-result-dist"></a>[`scipy.stats.laplace_asymmetric().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-laplace-asymmetric-result-kwds"></a>[`scipy.stats.laplace_asymmetric().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-laplace-asymmetric-result-random-state"></a>[`scipy.stats.laplace_asymmetric().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-laplace-asymmetric-result-class-getitem"></a>[`scipy.stats.laplace_asymmetric().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-laplace-asymmetric-result-init"></a>[`scipy.stats.laplace_asymmetric().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
