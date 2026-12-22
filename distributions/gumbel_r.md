# `scipy.stats.gumbel_r`

[All topics](../README.md) · [`scipy.stats.gumbel_r`](../reference/stats.md#stats-gumbel-r) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gumbel_r(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gumbel-r-rvs"></a>[`scipy.stats.gumbel_r.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gumbel-r-pdf"></a>[`scipy.stats.gumbel_r.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gumbel-r-logpdf"></a>[`scipy.stats.gumbel_r.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gumbel-r-cdf"></a>[`scipy.stats.gumbel_r.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gumbel-r-logcdf"></a>[`scipy.stats.gumbel_r.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gumbel-r-sf"></a>[`scipy.stats.gumbel_r.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gumbel-r-logsf"></a>[`scipy.stats.gumbel_r.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gumbel-r-ppf"></a>[`scipy.stats.gumbel_r.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gumbel-r-isf"></a>[`scipy.stats.gumbel_r.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gumbel-r-moment"></a>[`scipy.stats.gumbel_r.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gumbel-r-stats"></a>[`scipy.stats.gumbel_r.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gumbel-r-entropy"></a>[`scipy.stats.gumbel_r.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gumbel-r-fit"></a>[`scipy.stats.gumbel_r.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gumbel-r-expect"></a>[`scipy.stats.gumbel_r.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gumbel-r-median"></a>[`scipy.stats.gumbel_r.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gumbel-r-mean"></a>[`scipy.stats.gumbel_r.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gumbel-r-var"></a>[`scipy.stats.gumbel_r.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gumbel-r-std"></a>[`scipy.stats.gumbel_r.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gumbel-r-interval"></a>[`scipy.stats.gumbel_r.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_r.html#scipy.stats.gumbel_r) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gumbel-r-fit-loc-scale"></a>[`scipy.stats.gumbel_r.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gumbel-r-freeze"></a>[`scipy.stats.gumbel_r.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gumbel-r-generic-moment"></a>[`scipy.stats.gumbel_r.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gumbel-r-nnlf"></a>[`scipy.stats.gumbel_r.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gumbel-r-support"></a>[`scipy.stats.gumbel_r.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gumbel-r-vecentropy"></a>[`scipy.stats.gumbel_r.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gumbel-r-a"></a>[`scipy.stats.gumbel_r.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gumbel-r-b"></a>[`scipy.stats.gumbel_r.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gumbel-r-badvalue"></a>[`scipy.stats.gumbel_r.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gumbel-r-moment-type"></a>[`scipy.stats.gumbel_r.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gumbel-r-name"></a>[`scipy.stats.gumbel_r.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gumbel-r-numargs"></a>[`scipy.stats.gumbel_r.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gumbel-r-random-state"></a>[`scipy.stats.gumbel_r.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gumbel-r-shapes"></a>[`scipy.stats.gumbel_r.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gumbel-r-xtol"></a>[`scipy.stats.gumbel_r.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gumbel-r-call"></a>[`scipy.stats.gumbel_r.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gumbel-r-getstate"></a>[`scipy.stats.gumbel_r.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gumbel-r-init"></a>[`scipy.stats.gumbel_r.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gumbel-r-setstate"></a>[`scipy.stats.gumbel_r.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gumbel-r-result"></a>`scipy.stats.gumbel_r()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gumbel-r-result-cdf"></a>[`scipy.stats.gumbel_r().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gumbel-r-result-entropy"></a>[`scipy.stats.gumbel_r().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gumbel-r-result-expect"></a>[`scipy.stats.gumbel_r().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gumbel-r-result-interval"></a>[`scipy.stats.gumbel_r().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gumbel-r-result-isf"></a>[`scipy.stats.gumbel_r().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gumbel-r-result-logcdf"></a>[`scipy.stats.gumbel_r().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gumbel-r-result-logpdf"></a>[`scipy.stats.gumbel_r().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gumbel-r-result-logsf"></a>[`scipy.stats.gumbel_r().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gumbel-r-result-mean"></a>[`scipy.stats.gumbel_r().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gumbel-r-result-median"></a>[`scipy.stats.gumbel_r().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gumbel-r-result-moment"></a>[`scipy.stats.gumbel_r().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gumbel-r-result-pdf"></a>[`scipy.stats.gumbel_r().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gumbel-r-result-ppf"></a>[`scipy.stats.gumbel_r().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gumbel-r-result-rvs"></a>[`scipy.stats.gumbel_r().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gumbel-r-result-sf"></a>[`scipy.stats.gumbel_r().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gumbel-r-result-stats"></a>[`scipy.stats.gumbel_r().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gumbel-r-result-std"></a>[`scipy.stats.gumbel_r().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gumbel-r-result-support"></a>[`scipy.stats.gumbel_r().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gumbel-r-result-var"></a>[`scipy.stats.gumbel_r().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gumbel-r-result-a"></a>`scipy.stats.gumbel_r().a`
- [ ] <a id="stats-gumbel-r-result-args"></a>[`scipy.stats.gumbel_r().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gumbel-r-result-b"></a>`scipy.stats.gumbel_r().b`
- [ ] <a id="stats-gumbel-r-result-dist"></a>[`scipy.stats.gumbel_r().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gumbel-r-result-kwds"></a>[`scipy.stats.gumbel_r().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gumbel-r-result-random-state"></a>[`scipy.stats.gumbel_r().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gumbel-r-result-class-getitem"></a>[`scipy.stats.gumbel_r().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gumbel-r-result-init"></a>[`scipy.stats.gumbel_r().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
