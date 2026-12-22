# `scipy.stats.powerlaw`

[All topics](../README.md) · [`scipy.stats.powerlaw`](../reference/stats.md#stats-powerlaw) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.powerlaw(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-powerlaw-rvs"></a>[`scipy.stats.powerlaw.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-powerlaw-pdf"></a>[`scipy.stats.powerlaw.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-powerlaw-logpdf"></a>[`scipy.stats.powerlaw.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-powerlaw-cdf"></a>[`scipy.stats.powerlaw.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-powerlaw-logcdf"></a>[`scipy.stats.powerlaw.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-powerlaw-sf"></a>[`scipy.stats.powerlaw.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-powerlaw-logsf"></a>[`scipy.stats.powerlaw.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-powerlaw-ppf"></a>[`scipy.stats.powerlaw.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-powerlaw-isf"></a>[`scipy.stats.powerlaw.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-powerlaw-moment"></a>[`scipy.stats.powerlaw.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-powerlaw-stats"></a>[`scipy.stats.powerlaw.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-powerlaw-entropy"></a>[`scipy.stats.powerlaw.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-powerlaw-fit"></a>[`scipy.stats.powerlaw.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-powerlaw-expect"></a>[`scipy.stats.powerlaw.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-powerlaw-median"></a>[`scipy.stats.powerlaw.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-powerlaw-mean"></a>[`scipy.stats.powerlaw.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-powerlaw-var"></a>[`scipy.stats.powerlaw.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-powerlaw-std"></a>[`scipy.stats.powerlaw.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-powerlaw-interval"></a>[`scipy.stats.powerlaw.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.powerlaw.html#scipy.stats.powerlaw) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-powerlaw-fit-loc-scale"></a>[`scipy.stats.powerlaw.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-powerlaw-freeze"></a>[`scipy.stats.powerlaw.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-powerlaw-generic-moment"></a>[`scipy.stats.powerlaw.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-powerlaw-nnlf"></a>[`scipy.stats.powerlaw.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-powerlaw-support"></a>[`scipy.stats.powerlaw.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-powerlaw-vecentropy"></a>[`scipy.stats.powerlaw.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-powerlaw-a"></a>[`scipy.stats.powerlaw.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-powerlaw-b"></a>[`scipy.stats.powerlaw.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-powerlaw-badvalue"></a>[`scipy.stats.powerlaw.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-powerlaw-moment-type"></a>[`scipy.stats.powerlaw.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-powerlaw-name"></a>[`scipy.stats.powerlaw.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-powerlaw-numargs"></a>[`scipy.stats.powerlaw.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-powerlaw-random-state"></a>[`scipy.stats.powerlaw.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-powerlaw-shapes"></a>[`scipy.stats.powerlaw.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-powerlaw-xtol"></a>[`scipy.stats.powerlaw.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-powerlaw-call"></a>[`scipy.stats.powerlaw.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-powerlaw-getstate"></a>[`scipy.stats.powerlaw.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-powerlaw-init"></a>[`scipy.stats.powerlaw.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-powerlaw-setstate"></a>[`scipy.stats.powerlaw.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-powerlaw-result"></a>`scipy.stats.powerlaw()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-powerlaw-result-cdf"></a>[`scipy.stats.powerlaw().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-powerlaw-result-entropy"></a>[`scipy.stats.powerlaw().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-powerlaw-result-expect"></a>[`scipy.stats.powerlaw().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-powerlaw-result-interval"></a>[`scipy.stats.powerlaw().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-powerlaw-result-isf"></a>[`scipy.stats.powerlaw().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-powerlaw-result-logcdf"></a>[`scipy.stats.powerlaw().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-powerlaw-result-logpdf"></a>[`scipy.stats.powerlaw().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-powerlaw-result-logsf"></a>[`scipy.stats.powerlaw().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-powerlaw-result-mean"></a>[`scipy.stats.powerlaw().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-powerlaw-result-median"></a>[`scipy.stats.powerlaw().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-powerlaw-result-moment"></a>[`scipy.stats.powerlaw().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-powerlaw-result-pdf"></a>[`scipy.stats.powerlaw().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-powerlaw-result-ppf"></a>[`scipy.stats.powerlaw().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-powerlaw-result-rvs"></a>[`scipy.stats.powerlaw().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-powerlaw-result-sf"></a>[`scipy.stats.powerlaw().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-powerlaw-result-stats"></a>[`scipy.stats.powerlaw().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-powerlaw-result-std"></a>[`scipy.stats.powerlaw().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-powerlaw-result-support"></a>[`scipy.stats.powerlaw().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-powerlaw-result-var"></a>[`scipy.stats.powerlaw().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-powerlaw-result-a"></a>`scipy.stats.powerlaw().a`
- [ ] <a id="stats-powerlaw-result-args"></a>[`scipy.stats.powerlaw().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-powerlaw-result-b"></a>`scipy.stats.powerlaw().b`
- [ ] <a id="stats-powerlaw-result-dist"></a>[`scipy.stats.powerlaw().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-powerlaw-result-kwds"></a>[`scipy.stats.powerlaw().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-powerlaw-result-random-state"></a>[`scipy.stats.powerlaw().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-powerlaw-result-class-getitem"></a>[`scipy.stats.powerlaw().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-powerlaw-result-init"></a>[`scipy.stats.powerlaw().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
