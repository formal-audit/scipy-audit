# `scipy.stats.levy`

[All topics](../README.md) · [`scipy.stats.levy`](../reference/stats.md#stats-levy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.levy(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-levy-rvs"></a>[`scipy.stats.levy.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-levy-pdf"></a>[`scipy.stats.levy.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-levy-logpdf"></a>[`scipy.stats.levy.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-levy-cdf"></a>[`scipy.stats.levy.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-levy-logcdf"></a>[`scipy.stats.levy.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-levy-sf"></a>[`scipy.stats.levy.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-levy-logsf"></a>[`scipy.stats.levy.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-levy-ppf"></a>[`scipy.stats.levy.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-levy-isf"></a>[`scipy.stats.levy.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-levy-moment"></a>[`scipy.stats.levy.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-levy-stats"></a>[`scipy.stats.levy.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-levy-entropy"></a>[`scipy.stats.levy.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-levy-fit"></a>[`scipy.stats.levy.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-levy-expect"></a>[`scipy.stats.levy.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-levy-median"></a>[`scipy.stats.levy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-levy-mean"></a>[`scipy.stats.levy.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-levy-var"></a>[`scipy.stats.levy.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-levy-std"></a>[`scipy.stats.levy.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-levy-interval"></a>[`scipy.stats.levy.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy.html#scipy.stats.levy) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-levy-fit-loc-scale"></a>[`scipy.stats.levy.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-levy-freeze"></a>[`scipy.stats.levy.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-levy-generic-moment"></a>[`scipy.stats.levy.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-levy-nnlf"></a>[`scipy.stats.levy.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-levy-support"></a>[`scipy.stats.levy.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-levy-vecentropy"></a>[`scipy.stats.levy.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-levy-a"></a>[`scipy.stats.levy.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-levy-b"></a>[`scipy.stats.levy.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-levy-badvalue"></a>[`scipy.stats.levy.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-levy-moment-type"></a>[`scipy.stats.levy.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-levy-name"></a>[`scipy.stats.levy.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-levy-numargs"></a>[`scipy.stats.levy.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-levy-random-state"></a>[`scipy.stats.levy.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-levy-shapes"></a>[`scipy.stats.levy.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-levy-xtol"></a>[`scipy.stats.levy.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-levy-call"></a>[`scipy.stats.levy.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-levy-getstate"></a>[`scipy.stats.levy.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-levy-init"></a>[`scipy.stats.levy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-levy-setstate"></a>[`scipy.stats.levy.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-levy-result"></a>`scipy.stats.levy()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-levy-result-cdf"></a>[`scipy.stats.levy().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-levy-result-entropy"></a>[`scipy.stats.levy().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-levy-result-expect"></a>[`scipy.stats.levy().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-levy-result-interval"></a>[`scipy.stats.levy().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-levy-result-isf"></a>[`scipy.stats.levy().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-levy-result-logcdf"></a>[`scipy.stats.levy().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-levy-result-logpdf"></a>[`scipy.stats.levy().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-levy-result-logsf"></a>[`scipy.stats.levy().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-levy-result-mean"></a>[`scipy.stats.levy().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-levy-result-median"></a>[`scipy.stats.levy().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-levy-result-moment"></a>[`scipy.stats.levy().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-levy-result-pdf"></a>[`scipy.stats.levy().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-levy-result-ppf"></a>[`scipy.stats.levy().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-levy-result-rvs"></a>[`scipy.stats.levy().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-levy-result-sf"></a>[`scipy.stats.levy().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-levy-result-stats"></a>[`scipy.stats.levy().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-levy-result-std"></a>[`scipy.stats.levy().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-levy-result-support"></a>[`scipy.stats.levy().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-levy-result-var"></a>[`scipy.stats.levy().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-levy-result-a"></a>`scipy.stats.levy().a`
- [ ] <a id="stats-levy-result-args"></a>[`scipy.stats.levy().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-levy-result-b"></a>`scipy.stats.levy().b`
- [ ] <a id="stats-levy-result-dist"></a>[`scipy.stats.levy().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-levy-result-kwds"></a>[`scipy.stats.levy().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-levy-result-random-state"></a>[`scipy.stats.levy().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-levy-result-class-getitem"></a>[`scipy.stats.levy().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-levy-result-init"></a>[`scipy.stats.levy().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
