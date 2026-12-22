# `scipy.stats.beta`

[All topics](../README.md) · [`scipy.stats.beta`](../reference/stats.md#stats-beta) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.beta(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-beta-rvs"></a>[`scipy.stats.beta.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-beta-pdf"></a>[`scipy.stats.beta.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-beta-logpdf"></a>[`scipy.stats.beta.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-beta-cdf"></a>[`scipy.stats.beta.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-beta-logcdf"></a>[`scipy.stats.beta.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-beta-sf"></a>[`scipy.stats.beta.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-beta-logsf"></a>[`scipy.stats.beta.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-beta-ppf"></a>[`scipy.stats.beta.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-beta-isf"></a>[`scipy.stats.beta.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-beta-moment"></a>[`scipy.stats.beta.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-beta-stats"></a>[`scipy.stats.beta.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-beta-entropy"></a>[`scipy.stats.beta.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-beta-fit"></a>[`scipy.stats.beta.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-beta-expect"></a>[`scipy.stats.beta.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-beta-median"></a>[`scipy.stats.beta.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-beta-mean"></a>[`scipy.stats.beta.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-beta-var"></a>[`scipy.stats.beta.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-beta-std"></a>[`scipy.stats.beta.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-beta-interval"></a>[`scipy.stats.beta.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.beta.html#scipy.stats.beta) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-beta-fit-loc-scale"></a>[`scipy.stats.beta.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-beta-freeze"></a>[`scipy.stats.beta.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-beta-generic-moment"></a>[`scipy.stats.beta.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-beta-nnlf"></a>[`scipy.stats.beta.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-beta-support"></a>[`scipy.stats.beta.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-beta-vecentropy"></a>[`scipy.stats.beta.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-beta-a"></a>[`scipy.stats.beta.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-beta-b"></a>[`scipy.stats.beta.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-beta-badvalue"></a>[`scipy.stats.beta.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-beta-moment-type"></a>[`scipy.stats.beta.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-beta-name"></a>[`scipy.stats.beta.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-beta-numargs"></a>[`scipy.stats.beta.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-beta-random-state"></a>[`scipy.stats.beta.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-beta-shapes"></a>[`scipy.stats.beta.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-beta-xtol"></a>[`scipy.stats.beta.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-beta-call"></a>[`scipy.stats.beta.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-beta-getstate"></a>[`scipy.stats.beta.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-beta-init"></a>[`scipy.stats.beta.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-beta-setstate"></a>[`scipy.stats.beta.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-beta-result"></a>`scipy.stats.beta()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-beta-result-cdf"></a>[`scipy.stats.beta().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-beta-result-entropy"></a>[`scipy.stats.beta().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-beta-result-expect"></a>[`scipy.stats.beta().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-beta-result-interval"></a>[`scipy.stats.beta().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-beta-result-isf"></a>[`scipy.stats.beta().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-beta-result-logcdf"></a>[`scipy.stats.beta().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-beta-result-logpdf"></a>[`scipy.stats.beta().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-beta-result-logsf"></a>[`scipy.stats.beta().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-beta-result-mean"></a>[`scipy.stats.beta().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-beta-result-median"></a>[`scipy.stats.beta().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-beta-result-moment"></a>[`scipy.stats.beta().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-beta-result-pdf"></a>[`scipy.stats.beta().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-beta-result-ppf"></a>[`scipy.stats.beta().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-beta-result-rvs"></a>[`scipy.stats.beta().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-beta-result-sf"></a>[`scipy.stats.beta().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-beta-result-stats"></a>[`scipy.stats.beta().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-beta-result-std"></a>[`scipy.stats.beta().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-beta-result-support"></a>[`scipy.stats.beta().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-beta-result-var"></a>[`scipy.stats.beta().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-beta-result-a"></a>`scipy.stats.beta().a`
- [ ] <a id="stats-beta-result-args"></a>[`scipy.stats.beta().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-beta-result-b"></a>`scipy.stats.beta().b`
- [ ] <a id="stats-beta-result-dist"></a>[`scipy.stats.beta().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-beta-result-kwds"></a>[`scipy.stats.beta().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-beta-result-random-state"></a>[`scipy.stats.beta().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-beta-result-class-getitem"></a>[`scipy.stats.beta().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-beta-result-init"></a>[`scipy.stats.beta().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
