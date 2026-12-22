# `scipy.stats.t`

[All topics](../README.md) · [`scipy.stats.t`](../reference/stats.md#stats-t) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.t(df, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-t-rvs"></a>[`scipy.stats.t.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-t-pdf"></a>[`scipy.stats.t.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-t-logpdf"></a>[`scipy.stats.t.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-t-cdf"></a>[`scipy.stats.t.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-t-logcdf"></a>[`scipy.stats.t.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-t-sf"></a>[`scipy.stats.t.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-t-logsf"></a>[`scipy.stats.t.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-t-ppf"></a>[`scipy.stats.t.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-t-isf"></a>[`scipy.stats.t.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-t-moment"></a>[`scipy.stats.t.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-t-stats"></a>[`scipy.stats.t.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-t-entropy"></a>[`scipy.stats.t.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-t-fit"></a>[`scipy.stats.t.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-t-expect"></a>[`scipy.stats.t.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-t-median"></a>[`scipy.stats.t.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-t-mean"></a>[`scipy.stats.t.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-t-var"></a>[`scipy.stats.t.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-t-std"></a>[`scipy.stats.t.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-t-interval"></a>[`scipy.stats.t.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.t.html#scipy.stats.t) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-t-fit-loc-scale"></a>[`scipy.stats.t.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-t-freeze"></a>[`scipy.stats.t.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-t-generic-moment"></a>[`scipy.stats.t.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-t-nnlf"></a>[`scipy.stats.t.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-t-support"></a>[`scipy.stats.t.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-t-vecentropy"></a>[`scipy.stats.t.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-t-a"></a>[`scipy.stats.t.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-t-b"></a>[`scipy.stats.t.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-t-badvalue"></a>[`scipy.stats.t.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-t-moment-type"></a>[`scipy.stats.t.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-t-name"></a>[`scipy.stats.t.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-t-numargs"></a>[`scipy.stats.t.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-t-random-state"></a>[`scipy.stats.t.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-t-shapes"></a>[`scipy.stats.t.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-t-xtol"></a>[`scipy.stats.t.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-t-call"></a>[`scipy.stats.t.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-t-getstate"></a>[`scipy.stats.t.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-t-init"></a>[`scipy.stats.t.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-t-setstate"></a>[`scipy.stats.t.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-t-result"></a>`scipy.stats.t()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-t-result-cdf"></a>[`scipy.stats.t().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-t-result-entropy"></a>[`scipy.stats.t().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-t-result-expect"></a>[`scipy.stats.t().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-t-result-interval"></a>[`scipy.stats.t().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-t-result-isf"></a>[`scipy.stats.t().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-t-result-logcdf"></a>[`scipy.stats.t().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-t-result-logpdf"></a>[`scipy.stats.t().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-t-result-logsf"></a>[`scipy.stats.t().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-t-result-mean"></a>[`scipy.stats.t().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-t-result-median"></a>[`scipy.stats.t().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-t-result-moment"></a>[`scipy.stats.t().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-t-result-pdf"></a>[`scipy.stats.t().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-t-result-ppf"></a>[`scipy.stats.t().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-t-result-rvs"></a>[`scipy.stats.t().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-t-result-sf"></a>[`scipy.stats.t().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-t-result-stats"></a>[`scipy.stats.t().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-t-result-std"></a>[`scipy.stats.t().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-t-result-support"></a>[`scipy.stats.t().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-t-result-var"></a>[`scipy.stats.t().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-t-result-a"></a>`scipy.stats.t().a`
- [ ] <a id="stats-t-result-args"></a>[`scipy.stats.t().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-t-result-b"></a>`scipy.stats.t().b`
- [ ] <a id="stats-t-result-dist"></a>[`scipy.stats.t().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-t-result-kwds"></a>[`scipy.stats.t().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-t-result-random-state"></a>[`scipy.stats.t().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-t-result-class-getitem"></a>[`scipy.stats.t().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-t-result-init"></a>[`scipy.stats.t().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
