# `scipy.stats.nct`

[All topics](../README.md) · [`scipy.stats.nct`](../reference/stats.md#stats-nct) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.nct(df, nc, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-nct-rvs"></a>[`scipy.stats.nct.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nct-pdf"></a>[`scipy.stats.nct.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-nct-logpdf"></a>[`scipy.stats.nct.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-nct-cdf"></a>[`scipy.stats.nct.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nct-logcdf"></a>[`scipy.stats.nct.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nct-sf"></a>[`scipy.stats.nct.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nct-logsf"></a>[`scipy.stats.nct.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nct-ppf"></a>[`scipy.stats.nct.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nct-isf"></a>[`scipy.stats.nct.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nct-moment"></a>[`scipy.stats.nct.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nct-stats"></a>[`scipy.stats.nct.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nct-entropy"></a>[`scipy.stats.nct.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nct-fit"></a>[`scipy.stats.nct.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-nct-expect"></a>[`scipy.stats.nct.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nct-median"></a>[`scipy.stats.nct.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nct-mean"></a>[`scipy.stats.nct.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nct-var"></a>[`scipy.stats.nct.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-nct-std"></a>[`scipy.stats.nct.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nct-interval"></a>[`scipy.stats.nct.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nct.html#scipy.stats.nct) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-nct-fit-loc-scale"></a>[`scipy.stats.nct.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-nct-freeze"></a>[`scipy.stats.nct.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-nct-generic-moment"></a>[`scipy.stats.nct.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-nct-nnlf"></a>[`scipy.stats.nct.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-nct-support"></a>[`scipy.stats.nct.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nct-vecentropy"></a>[`scipy.stats.nct.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-nct-a"></a>[`scipy.stats.nct.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-nct-b"></a>[`scipy.stats.nct.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-nct-badvalue"></a>[`scipy.stats.nct.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-nct-moment-type"></a>[`scipy.stats.nct.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-nct-name"></a>[`scipy.stats.nct.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-nct-numargs"></a>[`scipy.stats.nct.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-nct-random-state"></a>[`scipy.stats.nct.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-nct-shapes"></a>[`scipy.stats.nct.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-nct-xtol"></a>[`scipy.stats.nct.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-nct-call"></a>[`scipy.stats.nct.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-nct-getstate"></a>[`scipy.stats.nct.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-nct-init"></a>[`scipy.stats.nct.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-nct-setstate"></a>[`scipy.stats.nct.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-nct-result"></a>`scipy.stats.nct()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-nct-result-cdf"></a>[`scipy.stats.nct().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nct-result-entropy"></a>[`scipy.stats.nct().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nct-result-expect"></a>[`scipy.stats.nct().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nct-result-interval"></a>[`scipy.stats.nct().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-nct-result-isf"></a>[`scipy.stats.nct().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nct-result-logcdf"></a>[`scipy.stats.nct().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nct-result-logpdf"></a>[`scipy.stats.nct().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-nct-result-logsf"></a>[`scipy.stats.nct().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nct-result-mean"></a>[`scipy.stats.nct().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nct-result-median"></a>[`scipy.stats.nct().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nct-result-moment"></a>[`scipy.stats.nct().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nct-result-pdf"></a>[`scipy.stats.nct().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-nct-result-ppf"></a>[`scipy.stats.nct().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nct-result-rvs"></a>[`scipy.stats.nct().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nct-result-sf"></a>[`scipy.stats.nct().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nct-result-stats"></a>[`scipy.stats.nct().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nct-result-std"></a>[`scipy.stats.nct().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nct-result-support"></a>[`scipy.stats.nct().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nct-result-var"></a>[`scipy.stats.nct().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-nct-result-a"></a>`scipy.stats.nct().a`
- [ ] <a id="stats-nct-result-args"></a>[`scipy.stats.nct().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-nct-result-b"></a>`scipy.stats.nct().b`
- [ ] <a id="stats-nct-result-dist"></a>[`scipy.stats.nct().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-nct-result-kwds"></a>[`scipy.stats.nct().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-nct-result-random-state"></a>[`scipy.stats.nct().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-nct-result-class-getitem"></a>[`scipy.stats.nct().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-nct-result-init"></a>[`scipy.stats.nct().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
