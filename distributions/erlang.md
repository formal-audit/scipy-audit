# `scipy.stats.erlang`

[All topics](../README.md) · [`scipy.stats.erlang`](../reference/stats.md#stats-erlang) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.erlang(a, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-erlang-rvs"></a>[`scipy.stats.erlang.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-erlang-pdf"></a>[`scipy.stats.erlang.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-erlang-logpdf"></a>[`scipy.stats.erlang.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-erlang-cdf"></a>[`scipy.stats.erlang.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-erlang-logcdf"></a>[`scipy.stats.erlang.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-erlang-sf"></a>[`scipy.stats.erlang.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-erlang-logsf"></a>[`scipy.stats.erlang.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-erlang-ppf"></a>[`scipy.stats.erlang.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-erlang-isf"></a>[`scipy.stats.erlang.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-erlang-moment"></a>[`scipy.stats.erlang.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-erlang-stats"></a>[`scipy.stats.erlang.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-erlang-entropy"></a>[`scipy.stats.erlang.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-erlang-fit"></a>[`scipy.stats.erlang.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-erlang-expect"></a>[`scipy.stats.erlang.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-erlang-median"></a>[`scipy.stats.erlang.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-erlang-mean"></a>[`scipy.stats.erlang.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-erlang-var"></a>[`scipy.stats.erlang.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-erlang-std"></a>[`scipy.stats.erlang.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-erlang-interval"></a>[`scipy.stats.erlang.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.erlang.html#scipy.stats.erlang) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-erlang-fit-loc-scale"></a>[`scipy.stats.erlang.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-erlang-freeze"></a>[`scipy.stats.erlang.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-erlang-generic-moment"></a>[`scipy.stats.erlang.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-erlang-nnlf"></a>[`scipy.stats.erlang.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-erlang-support"></a>[`scipy.stats.erlang.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-erlang-vecentropy"></a>[`scipy.stats.erlang.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-erlang-a"></a>[`scipy.stats.erlang.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-erlang-b"></a>[`scipy.stats.erlang.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-erlang-badvalue"></a>[`scipy.stats.erlang.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-erlang-moment-type"></a>[`scipy.stats.erlang.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-erlang-name"></a>[`scipy.stats.erlang.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-erlang-numargs"></a>[`scipy.stats.erlang.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-erlang-random-state"></a>[`scipy.stats.erlang.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-erlang-shapes"></a>[`scipy.stats.erlang.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-erlang-xtol"></a>[`scipy.stats.erlang.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-erlang-call"></a>[`scipy.stats.erlang.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-erlang-getstate"></a>[`scipy.stats.erlang.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-erlang-init"></a>[`scipy.stats.erlang.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-erlang-setstate"></a>[`scipy.stats.erlang.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-erlang-result"></a>`scipy.stats.erlang()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-erlang-result-cdf"></a>[`scipy.stats.erlang().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-erlang-result-entropy"></a>[`scipy.stats.erlang().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-erlang-result-expect"></a>[`scipy.stats.erlang().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-erlang-result-interval"></a>[`scipy.stats.erlang().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-erlang-result-isf"></a>[`scipy.stats.erlang().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-erlang-result-logcdf"></a>[`scipy.stats.erlang().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-erlang-result-logpdf"></a>[`scipy.stats.erlang().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-erlang-result-logsf"></a>[`scipy.stats.erlang().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-erlang-result-mean"></a>[`scipy.stats.erlang().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-erlang-result-median"></a>[`scipy.stats.erlang().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-erlang-result-moment"></a>[`scipy.stats.erlang().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-erlang-result-pdf"></a>[`scipy.stats.erlang().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-erlang-result-ppf"></a>[`scipy.stats.erlang().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-erlang-result-rvs"></a>[`scipy.stats.erlang().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-erlang-result-sf"></a>[`scipy.stats.erlang().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-erlang-result-stats"></a>[`scipy.stats.erlang().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-erlang-result-std"></a>[`scipy.stats.erlang().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-erlang-result-support"></a>[`scipy.stats.erlang().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-erlang-result-var"></a>[`scipy.stats.erlang().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-erlang-result-a"></a>`scipy.stats.erlang().a`
- [ ] <a id="stats-erlang-result-args"></a>[`scipy.stats.erlang().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-erlang-result-b"></a>`scipy.stats.erlang().b`
- [ ] <a id="stats-erlang-result-dist"></a>[`scipy.stats.erlang().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-erlang-result-kwds"></a>[`scipy.stats.erlang().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-erlang-result-random-state"></a>[`scipy.stats.erlang().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-erlang-result-class-getitem"></a>[`scipy.stats.erlang().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-erlang-result-init"></a>[`scipy.stats.erlang().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
