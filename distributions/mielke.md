# `scipy.stats.mielke`

[All topics](../README.md) · [`scipy.stats.mielke`](../reference/stats.md#stats-mielke) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.mielke(k, s, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-mielke-rvs"></a>[`scipy.stats.mielke.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-mielke-pdf"></a>[`scipy.stats.mielke.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-mielke-logpdf"></a>[`scipy.stats.mielke.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-mielke-cdf"></a>[`scipy.stats.mielke.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-mielke-logcdf"></a>[`scipy.stats.mielke.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-mielke-sf"></a>[`scipy.stats.mielke.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-mielke-logsf"></a>[`scipy.stats.mielke.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-mielke-ppf"></a>[`scipy.stats.mielke.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-mielke-isf"></a>[`scipy.stats.mielke.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-mielke-moment"></a>[`scipy.stats.mielke.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-mielke-stats"></a>[`scipy.stats.mielke.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-mielke-entropy"></a>[`scipy.stats.mielke.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-mielke-fit"></a>[`scipy.stats.mielke.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-mielke-expect"></a>[`scipy.stats.mielke.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-mielke-median"></a>[`scipy.stats.mielke.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-mielke-mean"></a>[`scipy.stats.mielke.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-mielke-var"></a>[`scipy.stats.mielke.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-mielke-std"></a>[`scipy.stats.mielke.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-mielke-interval"></a>[`scipy.stats.mielke.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mielke.html#scipy.stats.mielke) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-mielke-fit-loc-scale"></a>[`scipy.stats.mielke.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-mielke-freeze"></a>[`scipy.stats.mielke.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-mielke-generic-moment"></a>[`scipy.stats.mielke.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-mielke-nnlf"></a>[`scipy.stats.mielke.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-mielke-support"></a>[`scipy.stats.mielke.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-mielke-vecentropy"></a>[`scipy.stats.mielke.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-mielke-a"></a>[`scipy.stats.mielke.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-mielke-b"></a>[`scipy.stats.mielke.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-mielke-badvalue"></a>[`scipy.stats.mielke.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-mielke-moment-type"></a>[`scipy.stats.mielke.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-mielke-name"></a>[`scipy.stats.mielke.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-mielke-numargs"></a>[`scipy.stats.mielke.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-mielke-random-state"></a>[`scipy.stats.mielke.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-mielke-shapes"></a>[`scipy.stats.mielke.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-mielke-xtol"></a>[`scipy.stats.mielke.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-mielke-call"></a>[`scipy.stats.mielke.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-mielke-getstate"></a>[`scipy.stats.mielke.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-mielke-init"></a>[`scipy.stats.mielke.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-mielke-setstate"></a>[`scipy.stats.mielke.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-mielke-result"></a>`scipy.stats.mielke()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-mielke-result-cdf"></a>[`scipy.stats.mielke().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-mielke-result-entropy"></a>[`scipy.stats.mielke().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-mielke-result-expect"></a>[`scipy.stats.mielke().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-mielke-result-interval"></a>[`scipy.stats.mielke().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-mielke-result-isf"></a>[`scipy.stats.mielke().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-mielke-result-logcdf"></a>[`scipy.stats.mielke().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-mielke-result-logpdf"></a>[`scipy.stats.mielke().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-mielke-result-logsf"></a>[`scipy.stats.mielke().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-mielke-result-mean"></a>[`scipy.stats.mielke().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-mielke-result-median"></a>[`scipy.stats.mielke().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-mielke-result-moment"></a>[`scipy.stats.mielke().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-mielke-result-pdf"></a>[`scipy.stats.mielke().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-mielke-result-ppf"></a>[`scipy.stats.mielke().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-mielke-result-rvs"></a>[`scipy.stats.mielke().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-mielke-result-sf"></a>[`scipy.stats.mielke().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-mielke-result-stats"></a>[`scipy.stats.mielke().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-mielke-result-std"></a>[`scipy.stats.mielke().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-mielke-result-support"></a>[`scipy.stats.mielke().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-mielke-result-var"></a>[`scipy.stats.mielke().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-mielke-result-a"></a>`scipy.stats.mielke().a`
- [ ] <a id="stats-mielke-result-args"></a>[`scipy.stats.mielke().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-mielke-result-b"></a>`scipy.stats.mielke().b`
- [ ] <a id="stats-mielke-result-dist"></a>[`scipy.stats.mielke().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-mielke-result-kwds"></a>[`scipy.stats.mielke().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-mielke-result-random-state"></a>[`scipy.stats.mielke().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-mielke-result-class-getitem"></a>[`scipy.stats.mielke().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-mielke-result-init"></a>[`scipy.stats.mielke().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
