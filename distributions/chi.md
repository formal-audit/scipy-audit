# `scipy.stats.chi`

[All topics](../README.md) · [`scipy.stats.chi`](../reference/stats.md#stats-chi) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.chi(df, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-chi-rvs"></a>[`scipy.stats.chi.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-chi-pdf"></a>[`scipy.stats.chi.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-chi-logpdf"></a>[`scipy.stats.chi.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-chi-cdf"></a>[`scipy.stats.chi.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-chi-logcdf"></a>[`scipy.stats.chi.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-chi-sf"></a>[`scipy.stats.chi.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-chi-logsf"></a>[`scipy.stats.chi.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-chi-ppf"></a>[`scipy.stats.chi.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-chi-isf"></a>[`scipy.stats.chi.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-chi-moment"></a>[`scipy.stats.chi.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-chi-stats"></a>[`scipy.stats.chi.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-chi-entropy"></a>[`scipy.stats.chi.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-chi-fit"></a>[`scipy.stats.chi.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-chi-expect"></a>[`scipy.stats.chi.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-chi-median"></a>[`scipy.stats.chi.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-chi-mean"></a>[`scipy.stats.chi.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-chi-var"></a>[`scipy.stats.chi.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-chi-std"></a>[`scipy.stats.chi.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-chi-interval"></a>[`scipy.stats.chi.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi.html#scipy.stats.chi) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-chi-fit-loc-scale"></a>[`scipy.stats.chi.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-chi-freeze"></a>[`scipy.stats.chi.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-chi-generic-moment"></a>[`scipy.stats.chi.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-chi-nnlf"></a>[`scipy.stats.chi.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-chi-support"></a>[`scipy.stats.chi.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-chi-vecentropy"></a>[`scipy.stats.chi.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-chi-a"></a>[`scipy.stats.chi.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-chi-b"></a>[`scipy.stats.chi.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-chi-badvalue"></a>[`scipy.stats.chi.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-chi-moment-type"></a>[`scipy.stats.chi.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-chi-name"></a>[`scipy.stats.chi.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-chi-numargs"></a>[`scipy.stats.chi.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-chi-random-state"></a>[`scipy.stats.chi.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-chi-shapes"></a>[`scipy.stats.chi.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-chi-xtol"></a>[`scipy.stats.chi.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-chi-call"></a>[`scipy.stats.chi.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-chi-getstate"></a>[`scipy.stats.chi.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-chi-init"></a>[`scipy.stats.chi.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-chi-setstate"></a>[`scipy.stats.chi.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-chi-result"></a>`scipy.stats.chi()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-chi-result-cdf"></a>[`scipy.stats.chi().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-chi-result-entropy"></a>[`scipy.stats.chi().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-chi-result-expect"></a>[`scipy.stats.chi().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-chi-result-interval"></a>[`scipy.stats.chi().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-chi-result-isf"></a>[`scipy.stats.chi().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-chi-result-logcdf"></a>[`scipy.stats.chi().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-chi-result-logpdf"></a>[`scipy.stats.chi().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-chi-result-logsf"></a>[`scipy.stats.chi().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-chi-result-mean"></a>[`scipy.stats.chi().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-chi-result-median"></a>[`scipy.stats.chi().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-chi-result-moment"></a>[`scipy.stats.chi().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-chi-result-pdf"></a>[`scipy.stats.chi().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-chi-result-ppf"></a>[`scipy.stats.chi().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-chi-result-rvs"></a>[`scipy.stats.chi().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-chi-result-sf"></a>[`scipy.stats.chi().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-chi-result-stats"></a>[`scipy.stats.chi().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-chi-result-std"></a>[`scipy.stats.chi().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-chi-result-support"></a>[`scipy.stats.chi().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-chi-result-var"></a>[`scipy.stats.chi().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-chi-result-a"></a>`scipy.stats.chi().a`
- [ ] <a id="stats-chi-result-args"></a>[`scipy.stats.chi().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-chi-result-b"></a>`scipy.stats.chi().b`
- [ ] <a id="stats-chi-result-dist"></a>[`scipy.stats.chi().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-chi-result-kwds"></a>[`scipy.stats.chi().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-chi-result-random-state"></a>[`scipy.stats.chi().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-chi-result-class-getitem"></a>[`scipy.stats.chi().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-chi-result-init"></a>[`scipy.stats.chi().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
