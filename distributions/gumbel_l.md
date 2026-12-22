# `scipy.stats.gumbel_l`

[All topics](../README.md) · [`scipy.stats.gumbel_l`](../reference/stats.md#stats-gumbel-l) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gumbel_l(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gumbel-l-rvs"></a>[`scipy.stats.gumbel_l.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gumbel-l-pdf"></a>[`scipy.stats.gumbel_l.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gumbel-l-logpdf"></a>[`scipy.stats.gumbel_l.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gumbel-l-cdf"></a>[`scipy.stats.gumbel_l.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gumbel-l-logcdf"></a>[`scipy.stats.gumbel_l.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gumbel-l-sf"></a>[`scipy.stats.gumbel_l.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gumbel-l-logsf"></a>[`scipy.stats.gumbel_l.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gumbel-l-ppf"></a>[`scipy.stats.gumbel_l.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gumbel-l-isf"></a>[`scipy.stats.gumbel_l.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gumbel-l-moment"></a>[`scipy.stats.gumbel_l.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gumbel-l-stats"></a>[`scipy.stats.gumbel_l.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gumbel-l-entropy"></a>[`scipy.stats.gumbel_l.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gumbel-l-fit"></a>[`scipy.stats.gumbel_l.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gumbel-l-expect"></a>[`scipy.stats.gumbel_l.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gumbel-l-median"></a>[`scipy.stats.gumbel_l.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gumbel-l-mean"></a>[`scipy.stats.gumbel_l.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gumbel-l-var"></a>[`scipy.stats.gumbel_l.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gumbel-l-std"></a>[`scipy.stats.gumbel_l.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gumbel-l-interval"></a>[`scipy.stats.gumbel_l.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gumbel_l.html#scipy.stats.gumbel_l) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gumbel-l-fit-loc-scale"></a>[`scipy.stats.gumbel_l.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gumbel-l-freeze"></a>[`scipy.stats.gumbel_l.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gumbel-l-generic-moment"></a>[`scipy.stats.gumbel_l.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gumbel-l-nnlf"></a>[`scipy.stats.gumbel_l.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gumbel-l-support"></a>[`scipy.stats.gumbel_l.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gumbel-l-vecentropy"></a>[`scipy.stats.gumbel_l.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gumbel-l-a"></a>[`scipy.stats.gumbel_l.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gumbel-l-b"></a>[`scipy.stats.gumbel_l.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gumbel-l-badvalue"></a>[`scipy.stats.gumbel_l.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gumbel-l-moment-type"></a>[`scipy.stats.gumbel_l.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gumbel-l-name"></a>[`scipy.stats.gumbel_l.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gumbel-l-numargs"></a>[`scipy.stats.gumbel_l.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gumbel-l-random-state"></a>[`scipy.stats.gumbel_l.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gumbel-l-shapes"></a>[`scipy.stats.gumbel_l.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gumbel-l-xtol"></a>[`scipy.stats.gumbel_l.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gumbel-l-call"></a>[`scipy.stats.gumbel_l.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gumbel-l-getstate"></a>[`scipy.stats.gumbel_l.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gumbel-l-init"></a>[`scipy.stats.gumbel_l.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gumbel-l-setstate"></a>[`scipy.stats.gumbel_l.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gumbel-l-result"></a>`scipy.stats.gumbel_l()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gumbel-l-result-cdf"></a>[`scipy.stats.gumbel_l().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gumbel-l-result-entropy"></a>[`scipy.stats.gumbel_l().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gumbel-l-result-expect"></a>[`scipy.stats.gumbel_l().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gumbel-l-result-interval"></a>[`scipy.stats.gumbel_l().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gumbel-l-result-isf"></a>[`scipy.stats.gumbel_l().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gumbel-l-result-logcdf"></a>[`scipy.stats.gumbel_l().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gumbel-l-result-logpdf"></a>[`scipy.stats.gumbel_l().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gumbel-l-result-logsf"></a>[`scipy.stats.gumbel_l().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gumbel-l-result-mean"></a>[`scipy.stats.gumbel_l().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gumbel-l-result-median"></a>[`scipy.stats.gumbel_l().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gumbel-l-result-moment"></a>[`scipy.stats.gumbel_l().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gumbel-l-result-pdf"></a>[`scipy.stats.gumbel_l().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gumbel-l-result-ppf"></a>[`scipy.stats.gumbel_l().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gumbel-l-result-rvs"></a>[`scipy.stats.gumbel_l().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gumbel-l-result-sf"></a>[`scipy.stats.gumbel_l().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gumbel-l-result-stats"></a>[`scipy.stats.gumbel_l().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gumbel-l-result-std"></a>[`scipy.stats.gumbel_l().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gumbel-l-result-support"></a>[`scipy.stats.gumbel_l().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gumbel-l-result-var"></a>[`scipy.stats.gumbel_l().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gumbel-l-result-a"></a>`scipy.stats.gumbel_l().a`
- [ ] <a id="stats-gumbel-l-result-args"></a>[`scipy.stats.gumbel_l().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gumbel-l-result-b"></a>`scipy.stats.gumbel_l().b`
- [ ] <a id="stats-gumbel-l-result-dist"></a>[`scipy.stats.gumbel_l().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gumbel-l-result-kwds"></a>[`scipy.stats.gumbel_l().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gumbel-l-result-random-state"></a>[`scipy.stats.gumbel_l().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gumbel-l-result-class-getitem"></a>[`scipy.stats.gumbel_l().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gumbel-l-result-init"></a>[`scipy.stats.gumbel_l().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
