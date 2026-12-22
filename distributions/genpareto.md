# `scipy.stats.genpareto`

[All topics](../README.md) · [`scipy.stats.genpareto`](../reference/stats.md#stats-genpareto) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.genpareto(c, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-genpareto-rvs"></a>[`scipy.stats.genpareto.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genpareto-pdf"></a>[`scipy.stats.genpareto.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genpareto-logpdf"></a>[`scipy.stats.genpareto.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genpareto-cdf"></a>[`scipy.stats.genpareto.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genpareto-logcdf"></a>[`scipy.stats.genpareto.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genpareto-sf"></a>[`scipy.stats.genpareto.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genpareto-logsf"></a>[`scipy.stats.genpareto.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genpareto-ppf"></a>[`scipy.stats.genpareto.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genpareto-isf"></a>[`scipy.stats.genpareto.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genpareto-moment"></a>[`scipy.stats.genpareto.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genpareto-stats"></a>[`scipy.stats.genpareto.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genpareto-entropy"></a>[`scipy.stats.genpareto.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genpareto-fit"></a>[`scipy.stats.genpareto.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-genpareto-expect"></a>[`scipy.stats.genpareto.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genpareto-median"></a>[`scipy.stats.genpareto.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genpareto-mean"></a>[`scipy.stats.genpareto.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genpareto-var"></a>[`scipy.stats.genpareto.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-genpareto-std"></a>[`scipy.stats.genpareto.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genpareto-interval"></a>[`scipy.stats.genpareto.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.genpareto.html#scipy.stats.genpareto) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-genpareto-fit-loc-scale"></a>[`scipy.stats.genpareto.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-genpareto-freeze"></a>[`scipy.stats.genpareto.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-genpareto-generic-moment"></a>[`scipy.stats.genpareto.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-genpareto-nnlf"></a>[`scipy.stats.genpareto.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-genpareto-support"></a>[`scipy.stats.genpareto.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genpareto-vecentropy"></a>[`scipy.stats.genpareto.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-genpareto-a"></a>[`scipy.stats.genpareto.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-genpareto-b"></a>[`scipy.stats.genpareto.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-genpareto-badvalue"></a>[`scipy.stats.genpareto.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-genpareto-moment-type"></a>[`scipy.stats.genpareto.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-genpareto-name"></a>[`scipy.stats.genpareto.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-genpareto-numargs"></a>[`scipy.stats.genpareto.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-genpareto-random-state"></a>[`scipy.stats.genpareto.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-genpareto-shapes"></a>[`scipy.stats.genpareto.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-genpareto-xtol"></a>[`scipy.stats.genpareto.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-genpareto-call"></a>[`scipy.stats.genpareto.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-genpareto-getstate"></a>[`scipy.stats.genpareto.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-genpareto-init"></a>[`scipy.stats.genpareto.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-genpareto-setstate"></a>[`scipy.stats.genpareto.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-genpareto-result"></a>`scipy.stats.genpareto()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-genpareto-result-cdf"></a>[`scipy.stats.genpareto().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-genpareto-result-entropy"></a>[`scipy.stats.genpareto().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-genpareto-result-expect"></a>[`scipy.stats.genpareto().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-genpareto-result-interval"></a>[`scipy.stats.genpareto().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-genpareto-result-isf"></a>[`scipy.stats.genpareto().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-genpareto-result-logcdf"></a>[`scipy.stats.genpareto().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-genpareto-result-logpdf"></a>[`scipy.stats.genpareto().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-genpareto-result-logsf"></a>[`scipy.stats.genpareto().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-genpareto-result-mean"></a>[`scipy.stats.genpareto().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-genpareto-result-median"></a>[`scipy.stats.genpareto().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-genpareto-result-moment"></a>[`scipy.stats.genpareto().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-genpareto-result-pdf"></a>[`scipy.stats.genpareto().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-genpareto-result-ppf"></a>[`scipy.stats.genpareto().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-genpareto-result-rvs"></a>[`scipy.stats.genpareto().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-genpareto-result-sf"></a>[`scipy.stats.genpareto().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-genpareto-result-stats"></a>[`scipy.stats.genpareto().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-genpareto-result-std"></a>[`scipy.stats.genpareto().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-genpareto-result-support"></a>[`scipy.stats.genpareto().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-genpareto-result-var"></a>[`scipy.stats.genpareto().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-genpareto-result-a"></a>`scipy.stats.genpareto().a`
- [ ] <a id="stats-genpareto-result-args"></a>[`scipy.stats.genpareto().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-genpareto-result-b"></a>`scipy.stats.genpareto().b`
- [ ] <a id="stats-genpareto-result-dist"></a>[`scipy.stats.genpareto().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-genpareto-result-kwds"></a>[`scipy.stats.genpareto().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-genpareto-result-random-state"></a>[`scipy.stats.genpareto().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-genpareto-result-class-getitem"></a>[`scipy.stats.genpareto().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-genpareto-result-init"></a>[`scipy.stats.genpareto().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
