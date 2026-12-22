# `scipy.stats.tukeylambda`

[All topics](../README.md) · [`scipy.stats.tukeylambda`](../reference/stats.md#stats-tukeylambda) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.tukeylambda(lam, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-tukeylambda-rvs"></a>[`scipy.stats.tukeylambda.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-tukeylambda-pdf"></a>[`scipy.stats.tukeylambda.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-tukeylambda-logpdf"></a>[`scipy.stats.tukeylambda.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-tukeylambda-cdf"></a>[`scipy.stats.tukeylambda.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-tukeylambda-logcdf"></a>[`scipy.stats.tukeylambda.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-tukeylambda-sf"></a>[`scipy.stats.tukeylambda.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-tukeylambda-logsf"></a>[`scipy.stats.tukeylambda.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-tukeylambda-ppf"></a>[`scipy.stats.tukeylambda.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-tukeylambda-isf"></a>[`scipy.stats.tukeylambda.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-tukeylambda-moment"></a>[`scipy.stats.tukeylambda.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-tukeylambda-stats"></a>[`scipy.stats.tukeylambda.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-tukeylambda-entropy"></a>[`scipy.stats.tukeylambda.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-tukeylambda-fit"></a>[`scipy.stats.tukeylambda.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-tukeylambda-expect"></a>[`scipy.stats.tukeylambda.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-tukeylambda-median"></a>[`scipy.stats.tukeylambda.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-tukeylambda-mean"></a>[`scipy.stats.tukeylambda.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-tukeylambda-var"></a>[`scipy.stats.tukeylambda.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-tukeylambda-std"></a>[`scipy.stats.tukeylambda.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-tukeylambda-interval"></a>[`scipy.stats.tukeylambda.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.tukeylambda.html#scipy.stats.tukeylambda) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-tukeylambda-fit-loc-scale"></a>[`scipy.stats.tukeylambda.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-tukeylambda-freeze"></a>[`scipy.stats.tukeylambda.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-tukeylambda-generic-moment"></a>[`scipy.stats.tukeylambda.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-tukeylambda-nnlf"></a>[`scipy.stats.tukeylambda.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-tukeylambda-support"></a>[`scipy.stats.tukeylambda.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-tukeylambda-vecentropy"></a>[`scipy.stats.tukeylambda.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-tukeylambda-a"></a>[`scipy.stats.tukeylambda.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-tukeylambda-b"></a>[`scipy.stats.tukeylambda.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-tukeylambda-badvalue"></a>[`scipy.stats.tukeylambda.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-tukeylambda-moment-type"></a>[`scipy.stats.tukeylambda.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-tukeylambda-name"></a>[`scipy.stats.tukeylambda.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-tukeylambda-numargs"></a>[`scipy.stats.tukeylambda.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-tukeylambda-random-state"></a>[`scipy.stats.tukeylambda.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-tukeylambda-shapes"></a>[`scipy.stats.tukeylambda.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-tukeylambda-xtol"></a>[`scipy.stats.tukeylambda.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-tukeylambda-call"></a>[`scipy.stats.tukeylambda.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-tukeylambda-getstate"></a>[`scipy.stats.tukeylambda.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-tukeylambda-init"></a>[`scipy.stats.tukeylambda.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-tukeylambda-setstate"></a>[`scipy.stats.tukeylambda.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-tukeylambda-result"></a>`scipy.stats.tukeylambda()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-tukeylambda-result-cdf"></a>[`scipy.stats.tukeylambda().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-tukeylambda-result-entropy"></a>[`scipy.stats.tukeylambda().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-tukeylambda-result-expect"></a>[`scipy.stats.tukeylambda().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-tukeylambda-result-interval"></a>[`scipy.stats.tukeylambda().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-tukeylambda-result-isf"></a>[`scipy.stats.tukeylambda().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-tukeylambda-result-logcdf"></a>[`scipy.stats.tukeylambda().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-tukeylambda-result-logpdf"></a>[`scipy.stats.tukeylambda().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-tukeylambda-result-logsf"></a>[`scipy.stats.tukeylambda().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-tukeylambda-result-mean"></a>[`scipy.stats.tukeylambda().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-tukeylambda-result-median"></a>[`scipy.stats.tukeylambda().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-tukeylambda-result-moment"></a>[`scipy.stats.tukeylambda().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-tukeylambda-result-pdf"></a>[`scipy.stats.tukeylambda().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-tukeylambda-result-ppf"></a>[`scipy.stats.tukeylambda().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-tukeylambda-result-rvs"></a>[`scipy.stats.tukeylambda().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-tukeylambda-result-sf"></a>[`scipy.stats.tukeylambda().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-tukeylambda-result-stats"></a>[`scipy.stats.tukeylambda().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-tukeylambda-result-std"></a>[`scipy.stats.tukeylambda().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-tukeylambda-result-support"></a>[`scipy.stats.tukeylambda().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-tukeylambda-result-var"></a>[`scipy.stats.tukeylambda().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-tukeylambda-result-a"></a>`scipy.stats.tukeylambda().a`
- [ ] <a id="stats-tukeylambda-result-args"></a>[`scipy.stats.tukeylambda().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-tukeylambda-result-b"></a>`scipy.stats.tukeylambda().b`
- [ ] <a id="stats-tukeylambda-result-dist"></a>[`scipy.stats.tukeylambda().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-tukeylambda-result-kwds"></a>[`scipy.stats.tukeylambda().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-tukeylambda-result-random-state"></a>[`scipy.stats.tukeylambda().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-tukeylambda-result-class-getitem"></a>[`scipy.stats.tukeylambda().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-tukeylambda-result-init"></a>[`scipy.stats.tukeylambda().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
