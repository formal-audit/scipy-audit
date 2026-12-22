# `scipy.stats.truncpareto`

[All topics](../README.md) · [`scipy.stats.truncpareto`](../reference/stats.md#stats-truncpareto) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.truncpareto(b, c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-truncpareto-rvs"></a>[`scipy.stats.truncpareto.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncpareto-pdf"></a>[`scipy.stats.truncpareto.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncpareto-logpdf"></a>[`scipy.stats.truncpareto.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncpareto-cdf"></a>[`scipy.stats.truncpareto.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncpareto-logcdf"></a>[`scipy.stats.truncpareto.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncpareto-sf"></a>[`scipy.stats.truncpareto.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncpareto-logsf"></a>[`scipy.stats.truncpareto.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncpareto-ppf"></a>[`scipy.stats.truncpareto.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncpareto-isf"></a>[`scipy.stats.truncpareto.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncpareto-moment"></a>[`scipy.stats.truncpareto.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncpareto-stats"></a>[`scipy.stats.truncpareto.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncpareto-entropy"></a>[`scipy.stats.truncpareto.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncpareto-fit"></a>[`scipy.stats.truncpareto.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-truncpareto-expect"></a>[`scipy.stats.truncpareto.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncpareto-median"></a>[`scipy.stats.truncpareto.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncpareto-mean"></a>[`scipy.stats.truncpareto.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncpareto-var"></a>[`scipy.stats.truncpareto.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-truncpareto-std"></a>[`scipy.stats.truncpareto.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncpareto-interval"></a>[`scipy.stats.truncpareto.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.truncpareto.html#scipy.stats.truncpareto) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-truncpareto-fit-loc-scale"></a>[`scipy.stats.truncpareto.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-truncpareto-freeze"></a>[`scipy.stats.truncpareto.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-truncpareto-generic-moment"></a>[`scipy.stats.truncpareto.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-truncpareto-nnlf"></a>[`scipy.stats.truncpareto.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-truncpareto-support"></a>[`scipy.stats.truncpareto.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncpareto-vecentropy"></a>[`scipy.stats.truncpareto.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-truncpareto-a"></a>[`scipy.stats.truncpareto.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-truncpareto-b"></a>[`scipy.stats.truncpareto.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-truncpareto-badvalue"></a>[`scipy.stats.truncpareto.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-truncpareto-moment-type"></a>[`scipy.stats.truncpareto.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-truncpareto-name"></a>[`scipy.stats.truncpareto.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-truncpareto-numargs"></a>[`scipy.stats.truncpareto.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-truncpareto-random-state"></a>[`scipy.stats.truncpareto.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-truncpareto-shapes"></a>[`scipy.stats.truncpareto.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-truncpareto-xtol"></a>[`scipy.stats.truncpareto.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-truncpareto-call"></a>[`scipy.stats.truncpareto.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-truncpareto-getstate"></a>[`scipy.stats.truncpareto.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-truncpareto-init"></a>[`scipy.stats.truncpareto.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-truncpareto-setstate"></a>[`scipy.stats.truncpareto.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-truncpareto-result"></a>`scipy.stats.truncpareto()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-truncpareto-result-cdf"></a>[`scipy.stats.truncpareto().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-truncpareto-result-entropy"></a>[`scipy.stats.truncpareto().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-truncpareto-result-expect"></a>[`scipy.stats.truncpareto().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-truncpareto-result-interval"></a>[`scipy.stats.truncpareto().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-truncpareto-result-isf"></a>[`scipy.stats.truncpareto().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-truncpareto-result-logcdf"></a>[`scipy.stats.truncpareto().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-truncpareto-result-logpdf"></a>[`scipy.stats.truncpareto().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-truncpareto-result-logsf"></a>[`scipy.stats.truncpareto().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-truncpareto-result-mean"></a>[`scipy.stats.truncpareto().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-truncpareto-result-median"></a>[`scipy.stats.truncpareto().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-truncpareto-result-moment"></a>[`scipy.stats.truncpareto().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-truncpareto-result-pdf"></a>[`scipy.stats.truncpareto().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-truncpareto-result-ppf"></a>[`scipy.stats.truncpareto().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-truncpareto-result-rvs"></a>[`scipy.stats.truncpareto().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-truncpareto-result-sf"></a>[`scipy.stats.truncpareto().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-truncpareto-result-stats"></a>[`scipy.stats.truncpareto().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-truncpareto-result-std"></a>[`scipy.stats.truncpareto().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-truncpareto-result-support"></a>[`scipy.stats.truncpareto().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-truncpareto-result-var"></a>[`scipy.stats.truncpareto().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-truncpareto-result-a"></a>`scipy.stats.truncpareto().a`
- [ ] <a id="stats-truncpareto-result-args"></a>[`scipy.stats.truncpareto().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-truncpareto-result-b"></a>`scipy.stats.truncpareto().b`
- [ ] <a id="stats-truncpareto-result-dist"></a>[`scipy.stats.truncpareto().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-truncpareto-result-kwds"></a>[`scipy.stats.truncpareto().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-truncpareto-result-random-state"></a>[`scipy.stats.truncpareto().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-truncpareto-result-class-getitem"></a>[`scipy.stats.truncpareto().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-truncpareto-result-init"></a>[`scipy.stats.truncpareto().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
