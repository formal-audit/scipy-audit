# `scipy.stats.rv_continuous`

[All topics](../../README.md) · [`scipy.stats.rv_continuous`](../../reference/stats.md#stats-rv-continuous) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.html#scipy.stats.rv_continuous) · [Audit guide](../../guide.md)

[Object index](../README.md)

Compare direct and frozen calls. Check support, location and scale rules, subclass hooks, sampling and normalization.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="stats-rv-continuous-a"></a>[`scipy.stats.rv_continuous.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-rv-continuous-b"></a>[`scipy.stats.rv_continuous.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rv-continuous-rvs"></a>[`scipy.stats.rv_continuous.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.rvs.html#scipy.stats.rv_continuous.rvs) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rv-continuous-pdf"></a>[`scipy.stats.rv_continuous.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.pdf.html#scipy.stats.rv_continuous.pdf) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rv-continuous-logpdf"></a>[`scipy.stats.rv_continuous.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.logpdf.html#scipy.stats.rv_continuous.logpdf) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rv-continuous-cdf"></a>[`scipy.stats.rv_continuous.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.cdf.html#scipy.stats.rv_continuous.cdf) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rv-continuous-logcdf"></a>[`scipy.stats.rv_continuous.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.logcdf.html#scipy.stats.rv_continuous.logcdf) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rv-continuous-sf"></a>[`scipy.stats.rv_continuous.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.sf.html#scipy.stats.rv_continuous.sf) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rv-continuous-logsf"></a>[`scipy.stats.rv_continuous.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.logsf.html#scipy.stats.rv_continuous.logsf) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rv-continuous-ppf"></a>[`scipy.stats.rv_continuous.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.ppf.html#scipy.stats.rv_continuous.ppf) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rv-continuous-isf"></a>[`scipy.stats.rv_continuous.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.isf.html#scipy.stats.rv_continuous.isf) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rv-continuous-moment"></a>[`scipy.stats.rv_continuous.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.moment.html#scipy.stats.rv_continuous.moment) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rv-continuous-stats"></a>[`scipy.stats.rv_continuous.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.stats.html#scipy.stats.rv_continuous.stats) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rv-continuous-entropy"></a>[`scipy.stats.rv_continuous.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.entropy.html#scipy.stats.rv_continuous.entropy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rv-continuous-expect"></a>[`scipy.stats.rv_continuous.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.expect.html#scipy.stats.rv_continuous.expect) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization. [Forms](../../interfaces/variants.md#stats-rv-continuous-expect-func-callback)
- [ ] <a id="stats-rv-continuous-median"></a>[`scipy.stats.rv_continuous.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.median.html#scipy.stats.rv_continuous.median) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rv-continuous-mean"></a>[`scipy.stats.rv_continuous.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.mean.html#scipy.stats.rv_continuous.mean) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rv-continuous-std"></a>[`scipy.stats.rv_continuous.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.std.html#scipy.stats.rv_continuous.std) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rv-continuous-var"></a>[`scipy.stats.rv_continuous.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.var.html#scipy.stats.rv_continuous.var) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-rv-continuous-interval"></a>[`scipy.stats.rv_continuous.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.interval.html#scipy.stats.rv_continuous.interval) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rv-continuous-call"></a>[`scipy.stats.rv_continuous.__call__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.__call__.html#scipy.stats.rv_continuous.__call__)
- [ ] <a id="stats-rv-continuous-fit"></a>[`scipy.stats.rv_continuous.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.fit.html#scipy.stats.rv_continuous.fit) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-rv-continuous-fit-loc-scale"></a>[`scipy.stats.rv_continuous.fit_loc_scale`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.fit_loc_scale.html#scipy.stats.rv_continuous.fit_loc_scale) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-rv-continuous-nnlf"></a>[`scipy.stats.rv_continuous.nnlf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.nnlf.html#scipy.stats.rv_continuous.nnlf)
- [ ] <a id="stats-rv-continuous-support"></a>[`scipy.stats.rv_continuous.support`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.support.html#scipy.stats.rv_continuous.support) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rv-continuous-freeze"></a>[`scipy.stats.rv_continuous.freeze`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.freeze.html#scipy.stats.rv_continuous.freeze) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rv-continuous-random-state"></a>[`scipy.stats.rv_continuous.random_state`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rv_continuous.random_state.html#scipy.stats.rv_continuous.random_state) Check ownership of a supplied generator and state advancement across calls.

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rv-continuous-badvalue"></a>[`scipy.stats.rv_continuous.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-rv-continuous-generic-moment"></a>[`scipy.stats.rv_continuous.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-rv-continuous-moment-type"></a>[`scipy.stats.rv_continuous.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-rv-continuous-name"></a>[`scipy.stats.rv_continuous.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-rv-continuous-numargs"></a>[`scipy.stats.rv_continuous.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rv-continuous-shapes"></a>[`scipy.stats.rv_continuous.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-rv-continuous-vecentropy"></a>[`scipy.stats.rv_continuous.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)
- [ ] <a id="stats-rv-continuous-xtol"></a>[`scipy.stats.rv_continuous.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rv-continuous-getstate"></a>[`scipy.stats.rv_continuous.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-rv-continuous-init"></a>[`scipy.stats.rv_continuous.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-rv-continuous-setstate"></a>[`scipy.stats.rv_continuous.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)
