# `scipy.stats.rv_histogram`

[All topics](../../README.md) · [`scipy.stats.rv_histogram`](../../reference/stats.md#stats-rv-histogram) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.html#scipy.stats.rv_histogram) · [Audit guide](../../guide.md)

[Object index](../README.md)

Compare direct and frozen calls. Check support, location and scale rules, subclass hooks, sampling and normalization.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="stats-rv-histogram-random-state"></a>[`scipy.stats.rv_histogram.random_state`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.random_state.html#scipy.stats.rv_histogram.random_state) Check ownership of a supplied generator and state advancement across calls.

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rv-histogram-call"></a>[`scipy.stats.rv_histogram.__call__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.__call__.html#scipy.stats.rv_histogram.__call__)
- [ ] <a id="stats-rv-histogram-cdf"></a>[`scipy.stats.rv_histogram.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.cdf.html#scipy.stats.rv_histogram.cdf) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rv-histogram-entropy"></a>[`scipy.stats.rv_histogram.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.entropy.html#scipy.stats.rv_histogram.entropy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rv-histogram-expect"></a>[`scipy.stats.rv_histogram.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.expect.html#scipy.stats.rv_histogram.expect) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization. [Forms](../../interfaces/variants.md#stats-rv-histogram-expect-func-callback)
- [ ] <a id="stats-rv-histogram-fit"></a>[`scipy.stats.rv_histogram.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.fit.html#scipy.stats.rv_histogram.fit) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-rv-histogram-fit-loc-scale"></a>[`scipy.stats.rv_histogram.fit_loc_scale`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.fit_loc_scale.html#scipy.stats.rv_histogram.fit_loc_scale) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-rv-histogram-freeze"></a>[`scipy.stats.rv_histogram.freeze`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.freeze.html#scipy.stats.rv_histogram.freeze) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rv-histogram-interval"></a>[`scipy.stats.rv_histogram.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.interval.html#scipy.stats.rv_histogram.interval) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rv-histogram-isf"></a>[`scipy.stats.rv_histogram.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.isf.html#scipy.stats.rv_histogram.isf) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rv-histogram-logcdf"></a>[`scipy.stats.rv_histogram.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.logcdf.html#scipy.stats.rv_histogram.logcdf) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rv-histogram-logpdf"></a>[`scipy.stats.rv_histogram.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.logpdf.html#scipy.stats.rv_histogram.logpdf) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rv-histogram-logsf"></a>[`scipy.stats.rv_histogram.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.logsf.html#scipy.stats.rv_histogram.logsf) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rv-histogram-mean"></a>[`scipy.stats.rv_histogram.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.mean.html#scipy.stats.rv_histogram.mean) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rv-histogram-median"></a>[`scipy.stats.rv_histogram.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.median.html#scipy.stats.rv_histogram.median) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rv-histogram-moment"></a>[`scipy.stats.rv_histogram.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.moment.html#scipy.stats.rv_histogram.moment) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rv-histogram-nnlf"></a>[`scipy.stats.rv_histogram.nnlf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.nnlf.html#scipy.stats.rv_histogram.nnlf)
- [ ] <a id="stats-rv-histogram-pdf"></a>[`scipy.stats.rv_histogram.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.pdf.html#scipy.stats.rv_histogram.pdf) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rv-histogram-ppf"></a>[`scipy.stats.rv_histogram.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.ppf.html#scipy.stats.rv_histogram.ppf) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rv-histogram-rvs"></a>[`scipy.stats.rv_histogram.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.rvs.html#scipy.stats.rv_histogram.rvs) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rv-histogram-sf"></a>[`scipy.stats.rv_histogram.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.sf.html#scipy.stats.rv_histogram.sf) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rv-histogram-stats"></a>[`scipy.stats.rv_histogram.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.stats.html#scipy.stats.rv_histogram.stats) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rv-histogram-std"></a>[`scipy.stats.rv_histogram.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.std.html#scipy.stats.rv_histogram.std) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rv-histogram-support"></a>[`scipy.stats.rv_histogram.support`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.support.html#scipy.stats.rv_histogram.support) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rv-histogram-var"></a>[`scipy.stats.rv_histogram.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_histogram.var.html#scipy.stats.rv_histogram.var) Compare with the second centered moment and check divergence at the existence boundary.

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rv-histogram-a"></a>[`scipy.stats.rv_histogram.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_continuous_distns.py#L12231)
- [ ] <a id="stats-rv-histogram-b"></a>[`scipy.stats.rv_histogram.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_continuous_distns.py#L12232)
- [ ] <a id="stats-rv-histogram-badvalue"></a>[`scipy.stats.rv_histogram.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-rv-histogram-generic-moment"></a>[`scipy.stats.rv_histogram.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-rv-histogram-moment-type"></a>[`scipy.stats.rv_histogram.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-rv-histogram-name"></a>[`scipy.stats.rv_histogram.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-rv-histogram-numargs"></a>[`scipy.stats.rv_histogram.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rv-histogram-shapes"></a>[`scipy.stats.rv_histogram.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-rv-histogram-vecentropy"></a>[`scipy.stats.rv_histogram.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)
- [ ] <a id="stats-rv-histogram-xtol"></a>[`scipy.stats.rv_histogram.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rv-histogram-getstate"></a>[`scipy.stats.rv_histogram.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-rv-histogram-init"></a>[`scipy.stats.rv_histogram.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_continuous_distns.py#L12187)
- [ ] <a id="stats-rv-histogram-setstate"></a>[`scipy.stats.rv_histogram.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)
