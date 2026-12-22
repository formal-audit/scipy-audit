# `scipy.stats.argus`

[All topics](../README.md) · [`scipy.stats.argus`](../reference/stats.md#stats-argus) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.argus(chi, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-argus-rvs"></a>[`scipy.stats.argus.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-argus-pdf"></a>[`scipy.stats.argus.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-argus-logpdf"></a>[`scipy.stats.argus.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-argus-cdf"></a>[`scipy.stats.argus.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-argus-logcdf"></a>[`scipy.stats.argus.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-argus-sf"></a>[`scipy.stats.argus.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-argus-logsf"></a>[`scipy.stats.argus.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-argus-ppf"></a>[`scipy.stats.argus.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-argus-isf"></a>[`scipy.stats.argus.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-argus-moment"></a>[`scipy.stats.argus.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-argus-stats"></a>[`scipy.stats.argus.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-argus-entropy"></a>[`scipy.stats.argus.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-argus-fit"></a>[`scipy.stats.argus.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-argus-expect"></a>[`scipy.stats.argus.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-argus-median"></a>[`scipy.stats.argus.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-argus-mean"></a>[`scipy.stats.argus.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-argus-var"></a>[`scipy.stats.argus.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-argus-std"></a>[`scipy.stats.argus.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-argus-interval"></a>[`scipy.stats.argus.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.argus.html#scipy.stats.argus) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-argus-fit-loc-scale"></a>[`scipy.stats.argus.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-argus-freeze"></a>[`scipy.stats.argus.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-argus-generic-moment"></a>[`scipy.stats.argus.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-argus-nnlf"></a>[`scipy.stats.argus.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-argus-support"></a>[`scipy.stats.argus.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-argus-vecentropy"></a>[`scipy.stats.argus.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-argus-a"></a>[`scipy.stats.argus.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-argus-b"></a>[`scipy.stats.argus.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-argus-badvalue"></a>[`scipy.stats.argus.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-argus-moment-type"></a>[`scipy.stats.argus.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-argus-name"></a>[`scipy.stats.argus.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-argus-numargs"></a>[`scipy.stats.argus.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-argus-random-state"></a>[`scipy.stats.argus.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-argus-shapes"></a>[`scipy.stats.argus.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-argus-xtol"></a>[`scipy.stats.argus.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-argus-call"></a>[`scipy.stats.argus.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-argus-getstate"></a>[`scipy.stats.argus.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-argus-init"></a>[`scipy.stats.argus.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-argus-setstate"></a>[`scipy.stats.argus.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-argus-result"></a>`scipy.stats.argus()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-argus-result-cdf"></a>[`scipy.stats.argus().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-argus-result-entropy"></a>[`scipy.stats.argus().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-argus-result-expect"></a>[`scipy.stats.argus().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-argus-result-interval"></a>[`scipy.stats.argus().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-argus-result-isf"></a>[`scipy.stats.argus().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-argus-result-logcdf"></a>[`scipy.stats.argus().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-argus-result-logpdf"></a>[`scipy.stats.argus().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-argus-result-logsf"></a>[`scipy.stats.argus().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-argus-result-mean"></a>[`scipy.stats.argus().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-argus-result-median"></a>[`scipy.stats.argus().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-argus-result-moment"></a>[`scipy.stats.argus().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-argus-result-pdf"></a>[`scipy.stats.argus().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-argus-result-ppf"></a>[`scipy.stats.argus().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-argus-result-rvs"></a>[`scipy.stats.argus().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-argus-result-sf"></a>[`scipy.stats.argus().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-argus-result-stats"></a>[`scipy.stats.argus().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-argus-result-std"></a>[`scipy.stats.argus().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-argus-result-support"></a>[`scipy.stats.argus().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-argus-result-var"></a>[`scipy.stats.argus().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-argus-result-a"></a>`scipy.stats.argus().a`
- [ ] <a id="stats-argus-result-args"></a>[`scipy.stats.argus().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-argus-result-b"></a>`scipy.stats.argus().b`
- [ ] <a id="stats-argus-result-dist"></a>[`scipy.stats.argus().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-argus-result-kwds"></a>[`scipy.stats.argus().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-argus-result-random-state"></a>[`scipy.stats.argus().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-argus-result-class-getitem"></a>[`scipy.stats.argus().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-argus-result-init"></a>[`scipy.stats.argus().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
