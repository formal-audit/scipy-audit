# `scipy.stats.rv_discrete`

[All topics](../../README.md) · [`scipy.stats.rv_discrete`](../../reference/stats.md#stats-rv-discrete) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.html#scipy.stats.rv_discrete) · [Audit guide](../../guide.md)

[Object index](../README.md)

Compare direct and frozen calls. Check support, location and scale rules, subclass hooks, sampling and normalization.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="stats-rv-discrete-a"></a>[`scipy.stats.rv_discrete.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-rv-discrete-b"></a>[`scipy.stats.rv_discrete.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rv-discrete-rvs"></a>[`scipy.stats.rv_discrete.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.rvs.html#scipy.stats.rv_discrete.rvs) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rv-discrete-pmf"></a>[`scipy.stats.rv_discrete.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.pmf.html#scipy.stats.rv_discrete.pmf) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-rv-discrete-logpmf"></a>[`scipy.stats.rv_discrete.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.logpmf.html#scipy.stats.rv_discrete.logpmf) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-rv-discrete-cdf"></a>[`scipy.stats.rv_discrete.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.cdf.html#scipy.stats.rv_discrete.cdf) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rv-discrete-logcdf"></a>[`scipy.stats.rv_discrete.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.logcdf.html#scipy.stats.rv_discrete.logcdf) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rv-discrete-sf"></a>[`scipy.stats.rv_discrete.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.sf.html#scipy.stats.rv_discrete.sf) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rv-discrete-logsf"></a>[`scipy.stats.rv_discrete.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.logsf.html#scipy.stats.rv_discrete.logsf) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rv-discrete-ppf"></a>[`scipy.stats.rv_discrete.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.ppf.html#scipy.stats.rv_discrete.ppf) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rv-discrete-isf"></a>[`scipy.stats.rv_discrete.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.isf.html#scipy.stats.rv_discrete.isf) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rv-discrete-moment"></a>[`scipy.stats.rv_discrete.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.moment.html#scipy.stats.rv_discrete.moment) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rv-discrete-stats"></a>[`scipy.stats.rv_discrete.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.stats.html#scipy.stats.rv_discrete.stats) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rv-discrete-entropy"></a>[`scipy.stats.rv_discrete.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.entropy.html#scipy.stats.rv_discrete.entropy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rv-discrete-expect"></a>[`scipy.stats.rv_discrete.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.expect.html#scipy.stats.rv_discrete.expect) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization. [Forms](../../interfaces/variants.md#stats-rv-discrete-expect-func-callback)
- [ ] <a id="stats-rv-discrete-median"></a>[`scipy.stats.rv_discrete.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.median.html#scipy.stats.rv_discrete.median) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rv-discrete-mean"></a>[`scipy.stats.rv_discrete.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.mean.html#scipy.stats.rv_discrete.mean) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rv-discrete-std"></a>[`scipy.stats.rv_discrete.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.std.html#scipy.stats.rv_discrete.std) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rv-discrete-var"></a>[`scipy.stats.rv_discrete.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.var.html#scipy.stats.rv_discrete.var) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-rv-discrete-interval"></a>[`scipy.stats.rv_discrete.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.interval.html#scipy.stats.rv_discrete.interval) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rv-discrete-call"></a>[`scipy.stats.rv_discrete.__call__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.__call__.html#scipy.stats.rv_discrete.__call__)
- [ ] <a id="stats-rv-discrete-support"></a>[`scipy.stats.rv_discrete.support`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.support.html#scipy.stats.rv_discrete.support) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rv-discrete-freeze"></a>[`scipy.stats.rv_discrete.freeze`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.freeze.html#scipy.stats.rv_discrete.freeze) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rv-discrete-nnlf"></a>[`scipy.stats.rv_discrete.nnlf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.nnlf.html#scipy.stats.rv_discrete.nnlf)
- [ ] <a id="stats-rv-discrete-random-state"></a>[`scipy.stats.rv_discrete.random_state`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_discrete.random_state.html#scipy.stats.rv_discrete.random_state) Check ownership of a supplied generator and state advancement across calls.

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rv-discrete-badvalue"></a>[`scipy.stats.rv_discrete.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-rv-discrete-generic-moment"></a>[`scipy.stats.rv_discrete.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-rv-discrete-inc"></a>[`scipy.stats.rv_discrete.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-rv-discrete-moment-tol"></a>[`scipy.stats.rv_discrete.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-rv-discrete-name"></a>[`scipy.stats.rv_discrete.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-rv-discrete-numargs"></a>[`scipy.stats.rv_discrete.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rv-discrete-shapes"></a>[`scipy.stats.rv_discrete.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)
- [ ] <a id="stats-rv-discrete-vecentropy"></a>[`scipy.stats.rv_discrete.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rv-discrete-getstate"></a>[`scipy.stats.rv_discrete.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-rv-discrete-init"></a>[`scipy.stats.rv_discrete.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-rv-discrete-new"></a>[`scipy.stats.rv_discrete.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-rv-discrete-setstate"></a>[`scipy.stats.rv_discrete.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)
