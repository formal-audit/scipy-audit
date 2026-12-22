# `scipy.stats.genhyperbolic`

[All topics](../README.md) · [`scipy.stats.genhyperbolic`](../reference/stats.md#stats-genhyperbolic) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.genhyperbolic(p, a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-genhyperbolic-rvs"></a>[`scipy.stats.genhyperbolic.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genhyperbolic-pdf"></a>[`scipy.stats.genhyperbolic.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genhyperbolic-logpdf"></a>[`scipy.stats.genhyperbolic.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genhyperbolic-cdf"></a>[`scipy.stats.genhyperbolic.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genhyperbolic-logcdf"></a>[`scipy.stats.genhyperbolic.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genhyperbolic-sf"></a>[`scipy.stats.genhyperbolic.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genhyperbolic-logsf"></a>[`scipy.stats.genhyperbolic.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genhyperbolic-ppf"></a>[`scipy.stats.genhyperbolic.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genhyperbolic-isf"></a>[`scipy.stats.genhyperbolic.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genhyperbolic-moment"></a>[`scipy.stats.genhyperbolic.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genhyperbolic-stats"></a>[`scipy.stats.genhyperbolic.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genhyperbolic-entropy"></a>[`scipy.stats.genhyperbolic.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genhyperbolic-fit"></a>[`scipy.stats.genhyperbolic.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-genhyperbolic-expect"></a>[`scipy.stats.genhyperbolic.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genhyperbolic-median"></a>[`scipy.stats.genhyperbolic.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genhyperbolic-mean"></a>[`scipy.stats.genhyperbolic.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genhyperbolic-var"></a>[`scipy.stats.genhyperbolic.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-genhyperbolic-std"></a>[`scipy.stats.genhyperbolic.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genhyperbolic-interval"></a>[`scipy.stats.genhyperbolic.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genhyperbolic.html#scipy.stats.genhyperbolic) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-genhyperbolic-fit-loc-scale"></a>[`scipy.stats.genhyperbolic.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-genhyperbolic-freeze"></a>[`scipy.stats.genhyperbolic.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-genhyperbolic-generic-moment"></a>[`scipy.stats.genhyperbolic.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-genhyperbolic-nnlf"></a>[`scipy.stats.genhyperbolic.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-genhyperbolic-support"></a>[`scipy.stats.genhyperbolic.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genhyperbolic-vecentropy"></a>[`scipy.stats.genhyperbolic.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-genhyperbolic-a"></a>[`scipy.stats.genhyperbolic.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-genhyperbolic-b"></a>[`scipy.stats.genhyperbolic.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-genhyperbolic-badvalue"></a>[`scipy.stats.genhyperbolic.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-genhyperbolic-moment-type"></a>[`scipy.stats.genhyperbolic.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-genhyperbolic-name"></a>[`scipy.stats.genhyperbolic.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-genhyperbolic-numargs"></a>[`scipy.stats.genhyperbolic.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-genhyperbolic-random-state"></a>[`scipy.stats.genhyperbolic.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-genhyperbolic-shapes"></a>[`scipy.stats.genhyperbolic.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-genhyperbolic-xtol"></a>[`scipy.stats.genhyperbolic.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-genhyperbolic-call"></a>[`scipy.stats.genhyperbolic.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-genhyperbolic-getstate"></a>[`scipy.stats.genhyperbolic.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-genhyperbolic-init"></a>[`scipy.stats.genhyperbolic.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-genhyperbolic-setstate"></a>[`scipy.stats.genhyperbolic.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-genhyperbolic-result"></a>`scipy.stats.genhyperbolic()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-genhyperbolic-result-cdf"></a>[`scipy.stats.genhyperbolic().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genhyperbolic-result-entropy"></a>[`scipy.stats.genhyperbolic().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genhyperbolic-result-expect"></a>[`scipy.stats.genhyperbolic().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genhyperbolic-result-interval"></a>[`scipy.stats.genhyperbolic().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-genhyperbolic-result-isf"></a>[`scipy.stats.genhyperbolic().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genhyperbolic-result-logcdf"></a>[`scipy.stats.genhyperbolic().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genhyperbolic-result-logpdf"></a>[`scipy.stats.genhyperbolic().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genhyperbolic-result-logsf"></a>[`scipy.stats.genhyperbolic().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genhyperbolic-result-mean"></a>[`scipy.stats.genhyperbolic().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genhyperbolic-result-median"></a>[`scipy.stats.genhyperbolic().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genhyperbolic-result-moment"></a>[`scipy.stats.genhyperbolic().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genhyperbolic-result-pdf"></a>[`scipy.stats.genhyperbolic().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genhyperbolic-result-ppf"></a>[`scipy.stats.genhyperbolic().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genhyperbolic-result-rvs"></a>[`scipy.stats.genhyperbolic().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genhyperbolic-result-sf"></a>[`scipy.stats.genhyperbolic().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genhyperbolic-result-stats"></a>[`scipy.stats.genhyperbolic().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genhyperbolic-result-std"></a>[`scipy.stats.genhyperbolic().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genhyperbolic-result-support"></a>[`scipy.stats.genhyperbolic().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genhyperbolic-result-var"></a>[`scipy.stats.genhyperbolic().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-genhyperbolic-result-a"></a>`scipy.stats.genhyperbolic().a`
- [ ] <a id="stats-genhyperbolic-result-args"></a>[`scipy.stats.genhyperbolic().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-genhyperbolic-result-b"></a>`scipy.stats.genhyperbolic().b`
- [ ] <a id="stats-genhyperbolic-result-dist"></a>[`scipy.stats.genhyperbolic().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-genhyperbolic-result-kwds"></a>[`scipy.stats.genhyperbolic().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-genhyperbolic-result-random-state"></a>[`scipy.stats.genhyperbolic().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-genhyperbolic-result-class-getitem"></a>[`scipy.stats.genhyperbolic().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-genhyperbolic-result-init"></a>[`scipy.stats.genhyperbolic().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
