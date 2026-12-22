# `scipy.stats.cosine`

[All topics](../README.md) · [`scipy.stats.cosine`](../reference/stats.md#stats-cosine) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.cosine(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-cosine-rvs"></a>[`scipy.stats.cosine.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-cosine-pdf"></a>[`scipy.stats.cosine.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-cosine-logpdf"></a>[`scipy.stats.cosine.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-cosine-cdf"></a>[`scipy.stats.cosine.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-cosine-logcdf"></a>[`scipy.stats.cosine.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-cosine-sf"></a>[`scipy.stats.cosine.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-cosine-logsf"></a>[`scipy.stats.cosine.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-cosine-ppf"></a>[`scipy.stats.cosine.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-cosine-isf"></a>[`scipy.stats.cosine.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-cosine-moment"></a>[`scipy.stats.cosine.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-cosine-stats"></a>[`scipy.stats.cosine.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-cosine-entropy"></a>[`scipy.stats.cosine.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-cosine-fit"></a>[`scipy.stats.cosine.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-cosine-expect"></a>[`scipy.stats.cosine.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-cosine-median"></a>[`scipy.stats.cosine.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-cosine-mean"></a>[`scipy.stats.cosine.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-cosine-var"></a>[`scipy.stats.cosine.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-cosine-std"></a>[`scipy.stats.cosine.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-cosine-interval"></a>[`scipy.stats.cosine.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.cosine.html#scipy.stats.cosine) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-cosine-fit-loc-scale"></a>[`scipy.stats.cosine.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-cosine-freeze"></a>[`scipy.stats.cosine.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-cosine-generic-moment"></a>[`scipy.stats.cosine.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-cosine-nnlf"></a>[`scipy.stats.cosine.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-cosine-support"></a>[`scipy.stats.cosine.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-cosine-vecentropy"></a>[`scipy.stats.cosine.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-cosine-a"></a>[`scipy.stats.cosine.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-cosine-b"></a>[`scipy.stats.cosine.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-cosine-badvalue"></a>[`scipy.stats.cosine.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-cosine-moment-type"></a>[`scipy.stats.cosine.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-cosine-name"></a>[`scipy.stats.cosine.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-cosine-numargs"></a>[`scipy.stats.cosine.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-cosine-random-state"></a>[`scipy.stats.cosine.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-cosine-shapes"></a>[`scipy.stats.cosine.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-cosine-xtol"></a>[`scipy.stats.cosine.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-cosine-call"></a>[`scipy.stats.cosine.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-cosine-getstate"></a>[`scipy.stats.cosine.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-cosine-init"></a>[`scipy.stats.cosine.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-cosine-setstate"></a>[`scipy.stats.cosine.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-cosine-result"></a>`scipy.stats.cosine()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-cosine-result-cdf"></a>[`scipy.stats.cosine().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-cosine-result-entropy"></a>[`scipy.stats.cosine().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-cosine-result-expect"></a>[`scipy.stats.cosine().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-cosine-result-interval"></a>[`scipy.stats.cosine().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-cosine-result-isf"></a>[`scipy.stats.cosine().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-cosine-result-logcdf"></a>[`scipy.stats.cosine().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-cosine-result-logpdf"></a>[`scipy.stats.cosine().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-cosine-result-logsf"></a>[`scipy.stats.cosine().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-cosine-result-mean"></a>[`scipy.stats.cosine().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-cosine-result-median"></a>[`scipy.stats.cosine().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-cosine-result-moment"></a>[`scipy.stats.cosine().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-cosine-result-pdf"></a>[`scipy.stats.cosine().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-cosine-result-ppf"></a>[`scipy.stats.cosine().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-cosine-result-rvs"></a>[`scipy.stats.cosine().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-cosine-result-sf"></a>[`scipy.stats.cosine().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-cosine-result-stats"></a>[`scipy.stats.cosine().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-cosine-result-std"></a>[`scipy.stats.cosine().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-cosine-result-support"></a>[`scipy.stats.cosine().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-cosine-result-var"></a>[`scipy.stats.cosine().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-cosine-result-a"></a>`scipy.stats.cosine().a`
- [ ] <a id="stats-cosine-result-args"></a>[`scipy.stats.cosine().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-cosine-result-b"></a>`scipy.stats.cosine().b`
- [ ] <a id="stats-cosine-result-dist"></a>[`scipy.stats.cosine().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-cosine-result-kwds"></a>[`scipy.stats.cosine().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-cosine-result-random-state"></a>[`scipy.stats.cosine().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-cosine-result-class-getitem"></a>[`scipy.stats.cosine().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-cosine-result-init"></a>[`scipy.stats.cosine().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
