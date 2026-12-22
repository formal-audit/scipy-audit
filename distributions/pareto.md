# `scipy.stats.pareto`

[All topics](../README.md) · [`scipy.stats.pareto`](../reference/stats.md#stats-pareto) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.pareto(b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-pareto-rvs"></a>[`scipy.stats.pareto.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-pareto-pdf"></a>[`scipy.stats.pareto.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-pareto-logpdf"></a>[`scipy.stats.pareto.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-pareto-cdf"></a>[`scipy.stats.pareto.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-pareto-logcdf"></a>[`scipy.stats.pareto.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-pareto-sf"></a>[`scipy.stats.pareto.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-pareto-logsf"></a>[`scipy.stats.pareto.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-pareto-ppf"></a>[`scipy.stats.pareto.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-pareto-isf"></a>[`scipy.stats.pareto.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-pareto-moment"></a>[`scipy.stats.pareto.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-pareto-stats"></a>[`scipy.stats.pareto.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-pareto-entropy"></a>[`scipy.stats.pareto.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-pareto-fit"></a>[`scipy.stats.pareto.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-pareto-expect"></a>[`scipy.stats.pareto.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-pareto-median"></a>[`scipy.stats.pareto.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-pareto-mean"></a>[`scipy.stats.pareto.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-pareto-var"></a>[`scipy.stats.pareto.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-pareto-std"></a>[`scipy.stats.pareto.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-pareto-interval"></a>[`scipy.stats.pareto.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.pareto.html#scipy.stats.pareto) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-pareto-fit-loc-scale"></a>[`scipy.stats.pareto.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-pareto-freeze"></a>[`scipy.stats.pareto.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-pareto-generic-moment"></a>[`scipy.stats.pareto.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-pareto-nnlf"></a>[`scipy.stats.pareto.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-pareto-support"></a>[`scipy.stats.pareto.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-pareto-vecentropy"></a>[`scipy.stats.pareto.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-pareto-a"></a>[`scipy.stats.pareto.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-pareto-b"></a>[`scipy.stats.pareto.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-pareto-badvalue"></a>[`scipy.stats.pareto.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-pareto-moment-type"></a>[`scipy.stats.pareto.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-pareto-name"></a>[`scipy.stats.pareto.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-pareto-numargs"></a>[`scipy.stats.pareto.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-pareto-random-state"></a>[`scipy.stats.pareto.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-pareto-shapes"></a>[`scipy.stats.pareto.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-pareto-xtol"></a>[`scipy.stats.pareto.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-pareto-call"></a>[`scipy.stats.pareto.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-pareto-getstate"></a>[`scipy.stats.pareto.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-pareto-init"></a>[`scipy.stats.pareto.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-pareto-setstate"></a>[`scipy.stats.pareto.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-pareto-result"></a>`scipy.stats.pareto()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-pareto-result-cdf"></a>[`scipy.stats.pareto().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-pareto-result-entropy"></a>[`scipy.stats.pareto().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-pareto-result-expect"></a>[`scipy.stats.pareto().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-pareto-result-interval"></a>[`scipy.stats.pareto().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-pareto-result-isf"></a>[`scipy.stats.pareto().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-pareto-result-logcdf"></a>[`scipy.stats.pareto().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-pareto-result-logpdf"></a>[`scipy.stats.pareto().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-pareto-result-logsf"></a>[`scipy.stats.pareto().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-pareto-result-mean"></a>[`scipy.stats.pareto().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-pareto-result-median"></a>[`scipy.stats.pareto().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-pareto-result-moment"></a>[`scipy.stats.pareto().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-pareto-result-pdf"></a>[`scipy.stats.pareto().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-pareto-result-ppf"></a>[`scipy.stats.pareto().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-pareto-result-rvs"></a>[`scipy.stats.pareto().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-pareto-result-sf"></a>[`scipy.stats.pareto().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-pareto-result-stats"></a>[`scipy.stats.pareto().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-pareto-result-std"></a>[`scipy.stats.pareto().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-pareto-result-support"></a>[`scipy.stats.pareto().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-pareto-result-var"></a>[`scipy.stats.pareto().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-pareto-result-a"></a>`scipy.stats.pareto().a`
- [ ] <a id="stats-pareto-result-args"></a>[`scipy.stats.pareto().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-pareto-result-b"></a>`scipy.stats.pareto().b`
- [ ] <a id="stats-pareto-result-dist"></a>[`scipy.stats.pareto().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-pareto-result-kwds"></a>[`scipy.stats.pareto().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-pareto-result-random-state"></a>[`scipy.stats.pareto().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-pareto-result-class-getitem"></a>[`scipy.stats.pareto().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-pareto-result-init"></a>[`scipy.stats.pareto().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
