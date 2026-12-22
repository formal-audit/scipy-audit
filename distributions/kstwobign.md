# `scipy.stats.kstwobign`

[All topics](../README.md) · [`scipy.stats.kstwobign`](../reference/stats.md#stats-kstwobign) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.kstwobign(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-kstwobign-rvs"></a>[`scipy.stats.kstwobign.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-kstwobign-pdf"></a>[`scipy.stats.kstwobign.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-kstwobign-logpdf"></a>[`scipy.stats.kstwobign.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-kstwobign-cdf"></a>[`scipy.stats.kstwobign.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-kstwobign-logcdf"></a>[`scipy.stats.kstwobign.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-kstwobign-sf"></a>[`scipy.stats.kstwobign.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-kstwobign-logsf"></a>[`scipy.stats.kstwobign.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-kstwobign-ppf"></a>[`scipy.stats.kstwobign.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-kstwobign-isf"></a>[`scipy.stats.kstwobign.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-kstwobign-moment"></a>[`scipy.stats.kstwobign.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-kstwobign-stats"></a>[`scipy.stats.kstwobign.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-kstwobign-entropy"></a>[`scipy.stats.kstwobign.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-kstwobign-fit"></a>[`scipy.stats.kstwobign.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-kstwobign-expect"></a>[`scipy.stats.kstwobign.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-kstwobign-median"></a>[`scipy.stats.kstwobign.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-kstwobign-mean"></a>[`scipy.stats.kstwobign.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-kstwobign-var"></a>[`scipy.stats.kstwobign.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-kstwobign-std"></a>[`scipy.stats.kstwobign.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-kstwobign-interval"></a>[`scipy.stats.kstwobign.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kstwobign.html#scipy.stats.kstwobign) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-kstwobign-fit-loc-scale"></a>[`scipy.stats.kstwobign.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-kstwobign-freeze"></a>[`scipy.stats.kstwobign.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-kstwobign-generic-moment"></a>[`scipy.stats.kstwobign.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-kstwobign-nnlf"></a>[`scipy.stats.kstwobign.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-kstwobign-support"></a>[`scipy.stats.kstwobign.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-kstwobign-vecentropy"></a>[`scipy.stats.kstwobign.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-kstwobign-a"></a>[`scipy.stats.kstwobign.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-kstwobign-b"></a>[`scipy.stats.kstwobign.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-kstwobign-badvalue"></a>[`scipy.stats.kstwobign.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-kstwobign-moment-type"></a>[`scipy.stats.kstwobign.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-kstwobign-name"></a>[`scipy.stats.kstwobign.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-kstwobign-numargs"></a>[`scipy.stats.kstwobign.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-kstwobign-random-state"></a>[`scipy.stats.kstwobign.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-kstwobign-shapes"></a>[`scipy.stats.kstwobign.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-kstwobign-xtol"></a>[`scipy.stats.kstwobign.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-kstwobign-call"></a>[`scipy.stats.kstwobign.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-kstwobign-getstate"></a>[`scipy.stats.kstwobign.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-kstwobign-init"></a>[`scipy.stats.kstwobign.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-kstwobign-setstate"></a>[`scipy.stats.kstwobign.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-kstwobign-result"></a>`scipy.stats.kstwobign()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-kstwobign-result-cdf"></a>[`scipy.stats.kstwobign().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-kstwobign-result-entropy"></a>[`scipy.stats.kstwobign().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-kstwobign-result-expect"></a>[`scipy.stats.kstwobign().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-kstwobign-result-interval"></a>[`scipy.stats.kstwobign().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-kstwobign-result-isf"></a>[`scipy.stats.kstwobign().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-kstwobign-result-logcdf"></a>[`scipy.stats.kstwobign().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-kstwobign-result-logpdf"></a>[`scipy.stats.kstwobign().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-kstwobign-result-logsf"></a>[`scipy.stats.kstwobign().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-kstwobign-result-mean"></a>[`scipy.stats.kstwobign().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-kstwobign-result-median"></a>[`scipy.stats.kstwobign().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-kstwobign-result-moment"></a>[`scipy.stats.kstwobign().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-kstwobign-result-pdf"></a>[`scipy.stats.kstwobign().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-kstwobign-result-ppf"></a>[`scipy.stats.kstwobign().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-kstwobign-result-rvs"></a>[`scipy.stats.kstwobign().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-kstwobign-result-sf"></a>[`scipy.stats.kstwobign().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-kstwobign-result-stats"></a>[`scipy.stats.kstwobign().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-kstwobign-result-std"></a>[`scipy.stats.kstwobign().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-kstwobign-result-support"></a>[`scipy.stats.kstwobign().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-kstwobign-result-var"></a>[`scipy.stats.kstwobign().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-kstwobign-result-a"></a>`scipy.stats.kstwobign().a`
- [ ] <a id="stats-kstwobign-result-args"></a>[`scipy.stats.kstwobign().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-kstwobign-result-b"></a>`scipy.stats.kstwobign().b`
- [ ] <a id="stats-kstwobign-result-dist"></a>[`scipy.stats.kstwobign().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-kstwobign-result-kwds"></a>[`scipy.stats.kstwobign().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-kstwobign-result-random-state"></a>[`scipy.stats.kstwobign().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-kstwobign-result-class-getitem"></a>[`scipy.stats.kstwobign().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-kstwobign-result-init"></a>[`scipy.stats.kstwobign().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
