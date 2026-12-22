# `scipy.stats.kappa4`

[All topics](../README.md) · [`scipy.stats.kappa4`](../reference/stats.md#stats-kappa4) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.kappa4(h, k, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-kappa4-rvs"></a>[`scipy.stats.kappa4.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-kappa4-pdf"></a>[`scipy.stats.kappa4.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-kappa4-logpdf"></a>[`scipy.stats.kappa4.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-kappa4-cdf"></a>[`scipy.stats.kappa4.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-kappa4-logcdf"></a>[`scipy.stats.kappa4.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-kappa4-sf"></a>[`scipy.stats.kappa4.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-kappa4-logsf"></a>[`scipy.stats.kappa4.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-kappa4-ppf"></a>[`scipy.stats.kappa4.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-kappa4-isf"></a>[`scipy.stats.kappa4.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-kappa4-moment"></a>[`scipy.stats.kappa4.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-kappa4-stats"></a>[`scipy.stats.kappa4.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-kappa4-entropy"></a>[`scipy.stats.kappa4.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-kappa4-fit"></a>[`scipy.stats.kappa4.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-kappa4-expect"></a>[`scipy.stats.kappa4.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-kappa4-median"></a>[`scipy.stats.kappa4.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-kappa4-mean"></a>[`scipy.stats.kappa4.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-kappa4-var"></a>[`scipy.stats.kappa4.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-kappa4-std"></a>[`scipy.stats.kappa4.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-kappa4-interval"></a>[`scipy.stats.kappa4.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kappa4.html#scipy.stats.kappa4) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-kappa4-fit-loc-scale"></a>[`scipy.stats.kappa4.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-kappa4-freeze"></a>[`scipy.stats.kappa4.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-kappa4-generic-moment"></a>[`scipy.stats.kappa4.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-kappa4-nnlf"></a>[`scipy.stats.kappa4.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-kappa4-support"></a>[`scipy.stats.kappa4.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-kappa4-vecentropy"></a>[`scipy.stats.kappa4.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-kappa4-a"></a>[`scipy.stats.kappa4.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-kappa4-b"></a>[`scipy.stats.kappa4.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-kappa4-badvalue"></a>[`scipy.stats.kappa4.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-kappa4-moment-type"></a>[`scipy.stats.kappa4.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-kappa4-name"></a>[`scipy.stats.kappa4.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-kappa4-numargs"></a>[`scipy.stats.kappa4.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-kappa4-random-state"></a>[`scipy.stats.kappa4.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-kappa4-shapes"></a>[`scipy.stats.kappa4.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-kappa4-xtol"></a>[`scipy.stats.kappa4.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-kappa4-call"></a>[`scipy.stats.kappa4.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-kappa4-getstate"></a>[`scipy.stats.kappa4.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-kappa4-init"></a>[`scipy.stats.kappa4.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-kappa4-setstate"></a>[`scipy.stats.kappa4.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-kappa4-result"></a>`scipy.stats.kappa4()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-kappa4-result-cdf"></a>[`scipy.stats.kappa4().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-kappa4-result-entropy"></a>[`scipy.stats.kappa4().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-kappa4-result-expect"></a>[`scipy.stats.kappa4().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-kappa4-result-interval"></a>[`scipy.stats.kappa4().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-kappa4-result-isf"></a>[`scipy.stats.kappa4().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-kappa4-result-logcdf"></a>[`scipy.stats.kappa4().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-kappa4-result-logpdf"></a>[`scipy.stats.kappa4().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-kappa4-result-logsf"></a>[`scipy.stats.kappa4().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-kappa4-result-mean"></a>[`scipy.stats.kappa4().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-kappa4-result-median"></a>[`scipy.stats.kappa4().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-kappa4-result-moment"></a>[`scipy.stats.kappa4().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-kappa4-result-pdf"></a>[`scipy.stats.kappa4().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-kappa4-result-ppf"></a>[`scipy.stats.kappa4().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-kappa4-result-rvs"></a>[`scipy.stats.kappa4().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-kappa4-result-sf"></a>[`scipy.stats.kappa4().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-kappa4-result-stats"></a>[`scipy.stats.kappa4().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-kappa4-result-std"></a>[`scipy.stats.kappa4().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-kappa4-result-support"></a>[`scipy.stats.kappa4().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-kappa4-result-var"></a>[`scipy.stats.kappa4().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-kappa4-result-a"></a>`scipy.stats.kappa4().a`
- [ ] <a id="stats-kappa4-result-args"></a>[`scipy.stats.kappa4().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-kappa4-result-b"></a>`scipy.stats.kappa4().b`
- [ ] <a id="stats-kappa4-result-dist"></a>[`scipy.stats.kappa4().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-kappa4-result-kwds"></a>[`scipy.stats.kappa4().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-kappa4-result-random-state"></a>[`scipy.stats.kappa4().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-kappa4-result-class-getitem"></a>[`scipy.stats.kappa4().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-kappa4-result-init"></a>[`scipy.stats.kappa4().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
