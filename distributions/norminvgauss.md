# `scipy.stats.norminvgauss`

[All topics](../README.md) · [`scipy.stats.norminvgauss`](../reference/stats.md#stats-norminvgauss) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.norminvgauss(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-norminvgauss-rvs"></a>[`scipy.stats.norminvgauss.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-norminvgauss-pdf"></a>[`scipy.stats.norminvgauss.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-norminvgauss-logpdf"></a>[`scipy.stats.norminvgauss.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-norminvgauss-cdf"></a>[`scipy.stats.norminvgauss.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-norminvgauss-logcdf"></a>[`scipy.stats.norminvgauss.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-norminvgauss-sf"></a>[`scipy.stats.norminvgauss.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-norminvgauss-logsf"></a>[`scipy.stats.norminvgauss.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-norminvgauss-ppf"></a>[`scipy.stats.norminvgauss.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-norminvgauss-isf"></a>[`scipy.stats.norminvgauss.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-norminvgauss-moment"></a>[`scipy.stats.norminvgauss.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-norminvgauss-stats"></a>[`scipy.stats.norminvgauss.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-norminvgauss-entropy"></a>[`scipy.stats.norminvgauss.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-norminvgauss-fit"></a>[`scipy.stats.norminvgauss.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-norminvgauss-expect"></a>[`scipy.stats.norminvgauss.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-norminvgauss-median"></a>[`scipy.stats.norminvgauss.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-norminvgauss-mean"></a>[`scipy.stats.norminvgauss.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-norminvgauss-var"></a>[`scipy.stats.norminvgauss.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-norminvgauss-std"></a>[`scipy.stats.norminvgauss.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-norminvgauss-interval"></a>[`scipy.stats.norminvgauss.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norminvgauss.html#scipy.stats.norminvgauss) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-norminvgauss-fit-loc-scale"></a>[`scipy.stats.norminvgauss.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-norminvgauss-freeze"></a>[`scipy.stats.norminvgauss.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-norminvgauss-generic-moment"></a>[`scipy.stats.norminvgauss.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-norminvgauss-nnlf"></a>[`scipy.stats.norminvgauss.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-norminvgauss-support"></a>[`scipy.stats.norminvgauss.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-norminvgauss-vecentropy"></a>[`scipy.stats.norminvgauss.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-norminvgauss-a"></a>[`scipy.stats.norminvgauss.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-norminvgauss-b"></a>[`scipy.stats.norminvgauss.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-norminvgauss-badvalue"></a>[`scipy.stats.norminvgauss.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-norminvgauss-moment-type"></a>[`scipy.stats.norminvgauss.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-norminvgauss-name"></a>[`scipy.stats.norminvgauss.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-norminvgauss-numargs"></a>[`scipy.stats.norminvgauss.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-norminvgauss-random-state"></a>[`scipy.stats.norminvgauss.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-norminvgauss-shapes"></a>[`scipy.stats.norminvgauss.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-norminvgauss-xtol"></a>[`scipy.stats.norminvgauss.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-norminvgauss-call"></a>[`scipy.stats.norminvgauss.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-norminvgauss-getstate"></a>[`scipy.stats.norminvgauss.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-norminvgauss-init"></a>[`scipy.stats.norminvgauss.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-norminvgauss-setstate"></a>[`scipy.stats.norminvgauss.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-norminvgauss-result"></a>`scipy.stats.norminvgauss()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-norminvgauss-result-cdf"></a>[`scipy.stats.norminvgauss().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-norminvgauss-result-entropy"></a>[`scipy.stats.norminvgauss().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-norminvgauss-result-expect"></a>[`scipy.stats.norminvgauss().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-norminvgauss-result-interval"></a>[`scipy.stats.norminvgauss().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-norminvgauss-result-isf"></a>[`scipy.stats.norminvgauss().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-norminvgauss-result-logcdf"></a>[`scipy.stats.norminvgauss().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-norminvgauss-result-logpdf"></a>[`scipy.stats.norminvgauss().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-norminvgauss-result-logsf"></a>[`scipy.stats.norminvgauss().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-norminvgauss-result-mean"></a>[`scipy.stats.norminvgauss().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-norminvgauss-result-median"></a>[`scipy.stats.norminvgauss().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-norminvgauss-result-moment"></a>[`scipy.stats.norminvgauss().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-norminvgauss-result-pdf"></a>[`scipy.stats.norminvgauss().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-norminvgauss-result-ppf"></a>[`scipy.stats.norminvgauss().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-norminvgauss-result-rvs"></a>[`scipy.stats.norminvgauss().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-norminvgauss-result-sf"></a>[`scipy.stats.norminvgauss().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-norminvgauss-result-stats"></a>[`scipy.stats.norminvgauss().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-norminvgauss-result-std"></a>[`scipy.stats.norminvgauss().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-norminvgauss-result-support"></a>[`scipy.stats.norminvgauss().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-norminvgauss-result-var"></a>[`scipy.stats.norminvgauss().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-norminvgauss-result-a"></a>`scipy.stats.norminvgauss().a`
- [ ] <a id="stats-norminvgauss-result-args"></a>[`scipy.stats.norminvgauss().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-norminvgauss-result-b"></a>`scipy.stats.norminvgauss().b`
- [ ] <a id="stats-norminvgauss-result-dist"></a>[`scipy.stats.norminvgauss().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-norminvgauss-result-kwds"></a>[`scipy.stats.norminvgauss().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-norminvgauss-result-random-state"></a>[`scipy.stats.norminvgauss().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-norminvgauss-result-class-getitem"></a>[`scipy.stats.norminvgauss().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-norminvgauss-result-init"></a>[`scipy.stats.norminvgauss().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
