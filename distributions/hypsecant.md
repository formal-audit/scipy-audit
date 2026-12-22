# `scipy.stats.hypsecant`

[All topics](../README.md) · [`scipy.stats.hypsecant`](../reference/stats.md#stats-hypsecant) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.hypsecant(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-hypsecant-rvs"></a>[`scipy.stats.hypsecant.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-hypsecant-pdf"></a>[`scipy.stats.hypsecant.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-hypsecant-logpdf"></a>[`scipy.stats.hypsecant.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-hypsecant-cdf"></a>[`scipy.stats.hypsecant.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-hypsecant-logcdf"></a>[`scipy.stats.hypsecant.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-hypsecant-sf"></a>[`scipy.stats.hypsecant.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-hypsecant-logsf"></a>[`scipy.stats.hypsecant.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-hypsecant-ppf"></a>[`scipy.stats.hypsecant.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-hypsecant-isf"></a>[`scipy.stats.hypsecant.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-hypsecant-moment"></a>[`scipy.stats.hypsecant.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-hypsecant-stats"></a>[`scipy.stats.hypsecant.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-hypsecant-entropy"></a>[`scipy.stats.hypsecant.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-hypsecant-fit"></a>[`scipy.stats.hypsecant.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-hypsecant-expect"></a>[`scipy.stats.hypsecant.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-hypsecant-median"></a>[`scipy.stats.hypsecant.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-hypsecant-mean"></a>[`scipy.stats.hypsecant.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-hypsecant-var"></a>[`scipy.stats.hypsecant.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-hypsecant-std"></a>[`scipy.stats.hypsecant.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-hypsecant-interval"></a>[`scipy.stats.hypsecant.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.hypsecant.html#scipy.stats.hypsecant) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-hypsecant-fit-loc-scale"></a>[`scipy.stats.hypsecant.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-hypsecant-freeze"></a>[`scipy.stats.hypsecant.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-hypsecant-generic-moment"></a>[`scipy.stats.hypsecant.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-hypsecant-nnlf"></a>[`scipy.stats.hypsecant.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-hypsecant-support"></a>[`scipy.stats.hypsecant.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-hypsecant-vecentropy"></a>[`scipy.stats.hypsecant.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-hypsecant-a"></a>[`scipy.stats.hypsecant.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-hypsecant-b"></a>[`scipy.stats.hypsecant.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-hypsecant-badvalue"></a>[`scipy.stats.hypsecant.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-hypsecant-moment-type"></a>[`scipy.stats.hypsecant.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-hypsecant-name"></a>[`scipy.stats.hypsecant.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-hypsecant-numargs"></a>[`scipy.stats.hypsecant.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-hypsecant-random-state"></a>[`scipy.stats.hypsecant.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-hypsecant-shapes"></a>[`scipy.stats.hypsecant.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-hypsecant-xtol"></a>[`scipy.stats.hypsecant.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-hypsecant-call"></a>[`scipy.stats.hypsecant.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-hypsecant-getstate"></a>[`scipy.stats.hypsecant.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-hypsecant-init"></a>[`scipy.stats.hypsecant.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-hypsecant-setstate"></a>[`scipy.stats.hypsecant.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-hypsecant-result"></a>`scipy.stats.hypsecant()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-hypsecant-result-cdf"></a>[`scipy.stats.hypsecant().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-hypsecant-result-entropy"></a>[`scipy.stats.hypsecant().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-hypsecant-result-expect"></a>[`scipy.stats.hypsecant().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-hypsecant-result-interval"></a>[`scipy.stats.hypsecant().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-hypsecant-result-isf"></a>[`scipy.stats.hypsecant().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-hypsecant-result-logcdf"></a>[`scipy.stats.hypsecant().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-hypsecant-result-logpdf"></a>[`scipy.stats.hypsecant().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-hypsecant-result-logsf"></a>[`scipy.stats.hypsecant().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-hypsecant-result-mean"></a>[`scipy.stats.hypsecant().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-hypsecant-result-median"></a>[`scipy.stats.hypsecant().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-hypsecant-result-moment"></a>[`scipy.stats.hypsecant().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-hypsecant-result-pdf"></a>[`scipy.stats.hypsecant().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-hypsecant-result-ppf"></a>[`scipy.stats.hypsecant().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-hypsecant-result-rvs"></a>[`scipy.stats.hypsecant().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-hypsecant-result-sf"></a>[`scipy.stats.hypsecant().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-hypsecant-result-stats"></a>[`scipy.stats.hypsecant().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-hypsecant-result-std"></a>[`scipy.stats.hypsecant().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-hypsecant-result-support"></a>[`scipy.stats.hypsecant().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-hypsecant-result-var"></a>[`scipy.stats.hypsecant().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-hypsecant-result-a"></a>`scipy.stats.hypsecant().a`
- [ ] <a id="stats-hypsecant-result-args"></a>[`scipy.stats.hypsecant().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-hypsecant-result-b"></a>`scipy.stats.hypsecant().b`
- [ ] <a id="stats-hypsecant-result-dist"></a>[`scipy.stats.hypsecant().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-hypsecant-result-kwds"></a>[`scipy.stats.hypsecant().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-hypsecant-result-random-state"></a>[`scipy.stats.hypsecant().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-hypsecant-result-class-getitem"></a>[`scipy.stats.hypsecant().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-hypsecant-result-init"></a>[`scipy.stats.hypsecant().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
