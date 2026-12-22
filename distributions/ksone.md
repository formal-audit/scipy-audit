# `scipy.stats.ksone`

[All topics](../README.md) · [`scipy.stats.ksone`](../reference/stats.md#stats-ksone) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.ksone(n, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-ksone-rvs"></a>[`scipy.stats.ksone.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-ksone-pdf"></a>[`scipy.stats.ksone.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-ksone-logpdf"></a>[`scipy.stats.ksone.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-ksone-cdf"></a>[`scipy.stats.ksone.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-ksone-logcdf"></a>[`scipy.stats.ksone.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-ksone-sf"></a>[`scipy.stats.ksone.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-ksone-logsf"></a>[`scipy.stats.ksone.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-ksone-ppf"></a>[`scipy.stats.ksone.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-ksone-isf"></a>[`scipy.stats.ksone.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-ksone-moment"></a>[`scipy.stats.ksone.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-ksone-stats"></a>[`scipy.stats.ksone.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-ksone-entropy"></a>[`scipy.stats.ksone.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-ksone-fit"></a>[`scipy.stats.ksone.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-ksone-expect"></a>[`scipy.stats.ksone.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-ksone-median"></a>[`scipy.stats.ksone.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-ksone-mean"></a>[`scipy.stats.ksone.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-ksone-var"></a>[`scipy.stats.ksone.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-ksone-std"></a>[`scipy.stats.ksone.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-ksone-interval"></a>[`scipy.stats.ksone.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ksone.html#scipy.stats.ksone) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-ksone-fit-loc-scale"></a>[`scipy.stats.ksone.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-ksone-freeze"></a>[`scipy.stats.ksone.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-ksone-generic-moment"></a>[`scipy.stats.ksone.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-ksone-nnlf"></a>[`scipy.stats.ksone.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-ksone-support"></a>[`scipy.stats.ksone.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-ksone-vecentropy"></a>[`scipy.stats.ksone.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-ksone-a"></a>[`scipy.stats.ksone.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-ksone-b"></a>[`scipy.stats.ksone.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-ksone-badvalue"></a>[`scipy.stats.ksone.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-ksone-moment-type"></a>[`scipy.stats.ksone.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-ksone-name"></a>[`scipy.stats.ksone.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-ksone-numargs"></a>[`scipy.stats.ksone.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-ksone-random-state"></a>[`scipy.stats.ksone.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-ksone-shapes"></a>[`scipy.stats.ksone.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-ksone-xtol"></a>[`scipy.stats.ksone.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-ksone-call"></a>[`scipy.stats.ksone.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-ksone-getstate"></a>[`scipy.stats.ksone.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-ksone-init"></a>[`scipy.stats.ksone.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-ksone-setstate"></a>[`scipy.stats.ksone.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-ksone-result"></a>`scipy.stats.ksone()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-ksone-result-cdf"></a>[`scipy.stats.ksone().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-ksone-result-entropy"></a>[`scipy.stats.ksone().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-ksone-result-expect"></a>[`scipy.stats.ksone().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-ksone-result-interval"></a>[`scipy.stats.ksone().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-ksone-result-isf"></a>[`scipy.stats.ksone().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-ksone-result-logcdf"></a>[`scipy.stats.ksone().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-ksone-result-logpdf"></a>[`scipy.stats.ksone().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-ksone-result-logsf"></a>[`scipy.stats.ksone().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-ksone-result-mean"></a>[`scipy.stats.ksone().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-ksone-result-median"></a>[`scipy.stats.ksone().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-ksone-result-moment"></a>[`scipy.stats.ksone().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-ksone-result-pdf"></a>[`scipy.stats.ksone().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-ksone-result-ppf"></a>[`scipy.stats.ksone().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-ksone-result-rvs"></a>[`scipy.stats.ksone().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-ksone-result-sf"></a>[`scipy.stats.ksone().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-ksone-result-stats"></a>[`scipy.stats.ksone().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-ksone-result-std"></a>[`scipy.stats.ksone().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-ksone-result-support"></a>[`scipy.stats.ksone().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-ksone-result-var"></a>[`scipy.stats.ksone().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-ksone-result-a"></a>`scipy.stats.ksone().a`
- [ ] <a id="stats-ksone-result-args"></a>[`scipy.stats.ksone().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-ksone-result-b"></a>`scipy.stats.ksone().b`
- [ ] <a id="stats-ksone-result-dist"></a>[`scipy.stats.ksone().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-ksone-result-kwds"></a>[`scipy.stats.ksone().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-ksone-result-random-state"></a>[`scipy.stats.ksone().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-ksone-result-class-getitem"></a>[`scipy.stats.ksone().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-ksone-result-init"></a>[`scipy.stats.ksone().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
