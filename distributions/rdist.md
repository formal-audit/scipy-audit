# `scipy.stats.rdist`

[All topics](../README.md) · [`scipy.stats.rdist`](../reference/stats.md#stats-rdist) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.rdist(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rdist-rvs"></a>[`scipy.stats.rdist.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rdist-pdf"></a>[`scipy.stats.rdist.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rdist-logpdf"></a>[`scipy.stats.rdist.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rdist-cdf"></a>[`scipy.stats.rdist.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rdist-logcdf"></a>[`scipy.stats.rdist.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rdist-sf"></a>[`scipy.stats.rdist.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rdist-logsf"></a>[`scipy.stats.rdist.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rdist-ppf"></a>[`scipy.stats.rdist.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rdist-isf"></a>[`scipy.stats.rdist.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rdist-moment"></a>[`scipy.stats.rdist.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rdist-stats"></a>[`scipy.stats.rdist.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rdist-entropy"></a>[`scipy.stats.rdist.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rdist-fit"></a>[`scipy.stats.rdist.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-rdist-expect"></a>[`scipy.stats.rdist.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rdist-median"></a>[`scipy.stats.rdist.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rdist-mean"></a>[`scipy.stats.rdist.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rdist-var"></a>[`scipy.stats.rdist.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-rdist-std"></a>[`scipy.stats.rdist.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rdist-interval"></a>[`scipy.stats.rdist.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rdist.html#scipy.stats.rdist) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-rdist-fit-loc-scale"></a>[`scipy.stats.rdist.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-rdist-freeze"></a>[`scipy.stats.rdist.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rdist-generic-moment"></a>[`scipy.stats.rdist.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-rdist-nnlf"></a>[`scipy.stats.rdist.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-rdist-support"></a>[`scipy.stats.rdist.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rdist-vecentropy"></a>[`scipy.stats.rdist.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rdist-a"></a>[`scipy.stats.rdist.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-rdist-b"></a>[`scipy.stats.rdist.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-rdist-badvalue"></a>[`scipy.stats.rdist.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-rdist-moment-type"></a>[`scipy.stats.rdist.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-rdist-name"></a>[`scipy.stats.rdist.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-rdist-numargs"></a>[`scipy.stats.rdist.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rdist-random-state"></a>[`scipy.stats.rdist.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-rdist-shapes"></a>[`scipy.stats.rdist.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-rdist-xtol"></a>[`scipy.stats.rdist.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rdist-call"></a>[`scipy.stats.rdist.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-rdist-getstate"></a>[`scipy.stats.rdist.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-rdist-init"></a>[`scipy.stats.rdist.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-rdist-setstate"></a>[`scipy.stats.rdist.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-rdist-result"></a>`scipy.stats.rdist()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-rdist-result-cdf"></a>[`scipy.stats.rdist().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rdist-result-entropy"></a>[`scipy.stats.rdist().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rdist-result-expect"></a>[`scipy.stats.rdist().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rdist-result-interval"></a>[`scipy.stats.rdist().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rdist-result-isf"></a>[`scipy.stats.rdist().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rdist-result-logcdf"></a>[`scipy.stats.rdist().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rdist-result-logpdf"></a>[`scipy.stats.rdist().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rdist-result-logsf"></a>[`scipy.stats.rdist().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rdist-result-mean"></a>[`scipy.stats.rdist().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rdist-result-median"></a>[`scipy.stats.rdist().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rdist-result-moment"></a>[`scipy.stats.rdist().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rdist-result-pdf"></a>[`scipy.stats.rdist().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rdist-result-ppf"></a>[`scipy.stats.rdist().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rdist-result-rvs"></a>[`scipy.stats.rdist().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rdist-result-sf"></a>[`scipy.stats.rdist().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rdist-result-stats"></a>[`scipy.stats.rdist().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rdist-result-std"></a>[`scipy.stats.rdist().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rdist-result-support"></a>[`scipy.stats.rdist().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rdist-result-var"></a>[`scipy.stats.rdist().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-rdist-result-a"></a>`scipy.stats.rdist().a`
- [ ] <a id="stats-rdist-result-args"></a>[`scipy.stats.rdist().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-rdist-result-b"></a>`scipy.stats.rdist().b`
- [ ] <a id="stats-rdist-result-dist"></a>[`scipy.stats.rdist().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-rdist-result-kwds"></a>[`scipy.stats.rdist().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-rdist-result-random-state"></a>[`scipy.stats.rdist().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-rdist-result-class-getitem"></a>[`scipy.stats.rdist().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-rdist-result-init"></a>[`scipy.stats.rdist().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
