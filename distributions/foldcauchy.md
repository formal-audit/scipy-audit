# `scipy.stats.foldcauchy`

[All topics](../README.md) · [`scipy.stats.foldcauchy`](../reference/stats.md#stats-foldcauchy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.foldcauchy(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-foldcauchy-rvs"></a>[`scipy.stats.foldcauchy.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-foldcauchy-pdf"></a>[`scipy.stats.foldcauchy.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-foldcauchy-logpdf"></a>[`scipy.stats.foldcauchy.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-foldcauchy-cdf"></a>[`scipy.stats.foldcauchy.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-foldcauchy-logcdf"></a>[`scipy.stats.foldcauchy.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-foldcauchy-sf"></a>[`scipy.stats.foldcauchy.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-foldcauchy-logsf"></a>[`scipy.stats.foldcauchy.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-foldcauchy-ppf"></a>[`scipy.stats.foldcauchy.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-foldcauchy-isf"></a>[`scipy.stats.foldcauchy.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-foldcauchy-moment"></a>[`scipy.stats.foldcauchy.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-foldcauchy-stats"></a>[`scipy.stats.foldcauchy.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-foldcauchy-entropy"></a>[`scipy.stats.foldcauchy.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-foldcauchy-fit"></a>[`scipy.stats.foldcauchy.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-foldcauchy-expect"></a>[`scipy.stats.foldcauchy.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-foldcauchy-median"></a>[`scipy.stats.foldcauchy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-foldcauchy-mean"></a>[`scipy.stats.foldcauchy.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-foldcauchy-var"></a>[`scipy.stats.foldcauchy.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-foldcauchy-std"></a>[`scipy.stats.foldcauchy.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-foldcauchy-interval"></a>[`scipy.stats.foldcauchy.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.foldcauchy.html#scipy.stats.foldcauchy) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-foldcauchy-fit-loc-scale"></a>[`scipy.stats.foldcauchy.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-foldcauchy-freeze"></a>[`scipy.stats.foldcauchy.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-foldcauchy-generic-moment"></a>[`scipy.stats.foldcauchy.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-foldcauchy-nnlf"></a>[`scipy.stats.foldcauchy.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-foldcauchy-support"></a>[`scipy.stats.foldcauchy.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-foldcauchy-vecentropy"></a>[`scipy.stats.foldcauchy.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-foldcauchy-a"></a>[`scipy.stats.foldcauchy.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-foldcauchy-b"></a>[`scipy.stats.foldcauchy.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-foldcauchy-badvalue"></a>[`scipy.stats.foldcauchy.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-foldcauchy-moment-type"></a>[`scipy.stats.foldcauchy.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-foldcauchy-name"></a>[`scipy.stats.foldcauchy.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-foldcauchy-numargs"></a>[`scipy.stats.foldcauchy.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-foldcauchy-random-state"></a>[`scipy.stats.foldcauchy.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-foldcauchy-shapes"></a>[`scipy.stats.foldcauchy.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-foldcauchy-xtol"></a>[`scipy.stats.foldcauchy.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-foldcauchy-call"></a>[`scipy.stats.foldcauchy.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-foldcauchy-getstate"></a>[`scipy.stats.foldcauchy.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-foldcauchy-init"></a>[`scipy.stats.foldcauchy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-foldcauchy-setstate"></a>[`scipy.stats.foldcauchy.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-foldcauchy-result"></a>`scipy.stats.foldcauchy()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-foldcauchy-result-cdf"></a>[`scipy.stats.foldcauchy().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-foldcauchy-result-entropy"></a>[`scipy.stats.foldcauchy().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-foldcauchy-result-expect"></a>[`scipy.stats.foldcauchy().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-foldcauchy-result-interval"></a>[`scipy.stats.foldcauchy().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-foldcauchy-result-isf"></a>[`scipy.stats.foldcauchy().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-foldcauchy-result-logcdf"></a>[`scipy.stats.foldcauchy().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-foldcauchy-result-logpdf"></a>[`scipy.stats.foldcauchy().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-foldcauchy-result-logsf"></a>[`scipy.stats.foldcauchy().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-foldcauchy-result-mean"></a>[`scipy.stats.foldcauchy().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-foldcauchy-result-median"></a>[`scipy.stats.foldcauchy().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-foldcauchy-result-moment"></a>[`scipy.stats.foldcauchy().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-foldcauchy-result-pdf"></a>[`scipy.stats.foldcauchy().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-foldcauchy-result-ppf"></a>[`scipy.stats.foldcauchy().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-foldcauchy-result-rvs"></a>[`scipy.stats.foldcauchy().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-foldcauchy-result-sf"></a>[`scipy.stats.foldcauchy().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-foldcauchy-result-stats"></a>[`scipy.stats.foldcauchy().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-foldcauchy-result-std"></a>[`scipy.stats.foldcauchy().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-foldcauchy-result-support"></a>[`scipy.stats.foldcauchy().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-foldcauchy-result-var"></a>[`scipy.stats.foldcauchy().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-foldcauchy-result-a"></a>`scipy.stats.foldcauchy().a`
- [ ] <a id="stats-foldcauchy-result-args"></a>[`scipy.stats.foldcauchy().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-foldcauchy-result-b"></a>`scipy.stats.foldcauchy().b`
- [ ] <a id="stats-foldcauchy-result-dist"></a>[`scipy.stats.foldcauchy().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-foldcauchy-result-kwds"></a>[`scipy.stats.foldcauchy().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-foldcauchy-result-random-state"></a>[`scipy.stats.foldcauchy().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-foldcauchy-result-class-getitem"></a>[`scipy.stats.foldcauchy().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-foldcauchy-result-init"></a>[`scipy.stats.foldcauchy().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
