# `scipy.stats.jf_skew_t`

[All topics](../README.md) · [`scipy.stats.jf_skew_t`](../reference/stats.md#stats-jf-skew-t) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.jf_skew_t(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-jf-skew-t-rvs"></a>[`scipy.stats.jf_skew_t.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-jf-skew-t-pdf"></a>[`scipy.stats.jf_skew_t.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-jf-skew-t-logpdf"></a>[`scipy.stats.jf_skew_t.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-jf-skew-t-cdf"></a>[`scipy.stats.jf_skew_t.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-jf-skew-t-logcdf"></a>[`scipy.stats.jf_skew_t.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-jf-skew-t-sf"></a>[`scipy.stats.jf_skew_t.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-jf-skew-t-logsf"></a>[`scipy.stats.jf_skew_t.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-jf-skew-t-ppf"></a>[`scipy.stats.jf_skew_t.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-jf-skew-t-isf"></a>[`scipy.stats.jf_skew_t.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-jf-skew-t-moment"></a>[`scipy.stats.jf_skew_t.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-jf-skew-t-stats"></a>[`scipy.stats.jf_skew_t.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-jf-skew-t-entropy"></a>[`scipy.stats.jf_skew_t.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-jf-skew-t-fit"></a>[`scipy.stats.jf_skew_t.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-jf-skew-t-expect"></a>[`scipy.stats.jf_skew_t.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-jf-skew-t-median"></a>[`scipy.stats.jf_skew_t.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-jf-skew-t-mean"></a>[`scipy.stats.jf_skew_t.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-jf-skew-t-var"></a>[`scipy.stats.jf_skew_t.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-jf-skew-t-std"></a>[`scipy.stats.jf_skew_t.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-jf-skew-t-interval"></a>[`scipy.stats.jf_skew_t.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.jf_skew_t.html#scipy.stats.jf_skew_t) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-jf-skew-t-fit-loc-scale"></a>[`scipy.stats.jf_skew_t.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-jf-skew-t-freeze"></a>[`scipy.stats.jf_skew_t.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-jf-skew-t-generic-moment"></a>[`scipy.stats.jf_skew_t.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-jf-skew-t-nnlf"></a>[`scipy.stats.jf_skew_t.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-jf-skew-t-support"></a>[`scipy.stats.jf_skew_t.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-jf-skew-t-vecentropy"></a>[`scipy.stats.jf_skew_t.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-jf-skew-t-a"></a>[`scipy.stats.jf_skew_t.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-jf-skew-t-b"></a>[`scipy.stats.jf_skew_t.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-jf-skew-t-badvalue"></a>[`scipy.stats.jf_skew_t.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-jf-skew-t-moment-type"></a>[`scipy.stats.jf_skew_t.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-jf-skew-t-name"></a>[`scipy.stats.jf_skew_t.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-jf-skew-t-numargs"></a>[`scipy.stats.jf_skew_t.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-jf-skew-t-random-state"></a>[`scipy.stats.jf_skew_t.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-jf-skew-t-shapes"></a>[`scipy.stats.jf_skew_t.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-jf-skew-t-xtol"></a>[`scipy.stats.jf_skew_t.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-jf-skew-t-call"></a>[`scipy.stats.jf_skew_t.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-jf-skew-t-getstate"></a>[`scipy.stats.jf_skew_t.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-jf-skew-t-init"></a>[`scipy.stats.jf_skew_t.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-jf-skew-t-setstate"></a>[`scipy.stats.jf_skew_t.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-jf-skew-t-result"></a>`scipy.stats.jf_skew_t()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-jf-skew-t-result-cdf"></a>[`scipy.stats.jf_skew_t().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-jf-skew-t-result-entropy"></a>[`scipy.stats.jf_skew_t().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-jf-skew-t-result-expect"></a>[`scipy.stats.jf_skew_t().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-jf-skew-t-result-interval"></a>[`scipy.stats.jf_skew_t().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-jf-skew-t-result-isf"></a>[`scipy.stats.jf_skew_t().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-jf-skew-t-result-logcdf"></a>[`scipy.stats.jf_skew_t().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-jf-skew-t-result-logpdf"></a>[`scipy.stats.jf_skew_t().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-jf-skew-t-result-logsf"></a>[`scipy.stats.jf_skew_t().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-jf-skew-t-result-mean"></a>[`scipy.stats.jf_skew_t().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-jf-skew-t-result-median"></a>[`scipy.stats.jf_skew_t().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-jf-skew-t-result-moment"></a>[`scipy.stats.jf_skew_t().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-jf-skew-t-result-pdf"></a>[`scipy.stats.jf_skew_t().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-jf-skew-t-result-ppf"></a>[`scipy.stats.jf_skew_t().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-jf-skew-t-result-rvs"></a>[`scipy.stats.jf_skew_t().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-jf-skew-t-result-sf"></a>[`scipy.stats.jf_skew_t().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-jf-skew-t-result-stats"></a>[`scipy.stats.jf_skew_t().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-jf-skew-t-result-std"></a>[`scipy.stats.jf_skew_t().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-jf-skew-t-result-support"></a>[`scipy.stats.jf_skew_t().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-jf-skew-t-result-var"></a>[`scipy.stats.jf_skew_t().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-jf-skew-t-result-a"></a>`scipy.stats.jf_skew_t().a`
- [ ] <a id="stats-jf-skew-t-result-args"></a>[`scipy.stats.jf_skew_t().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-jf-skew-t-result-b"></a>`scipy.stats.jf_skew_t().b`
- [ ] <a id="stats-jf-skew-t-result-dist"></a>[`scipy.stats.jf_skew_t().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-jf-skew-t-result-kwds"></a>[`scipy.stats.jf_skew_t().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-jf-skew-t-result-random-state"></a>[`scipy.stats.jf_skew_t().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-jf-skew-t-result-class-getitem"></a>[`scipy.stats.jf_skew_t().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-jf-skew-t-result-init"></a>[`scipy.stats.jf_skew_t().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
