# `scipy.stats.recipinvgauss`

[All topics](../README.md) · [`scipy.stats.recipinvgauss`](../reference/stats.md#stats-recipinvgauss) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.recipinvgauss(mu, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-recipinvgauss-rvs"></a>[`scipy.stats.recipinvgauss.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-recipinvgauss-pdf"></a>[`scipy.stats.recipinvgauss.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-recipinvgauss-logpdf"></a>[`scipy.stats.recipinvgauss.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-recipinvgauss-cdf"></a>[`scipy.stats.recipinvgauss.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-recipinvgauss-logcdf"></a>[`scipy.stats.recipinvgauss.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-recipinvgauss-sf"></a>[`scipy.stats.recipinvgauss.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-recipinvgauss-logsf"></a>[`scipy.stats.recipinvgauss.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-recipinvgauss-ppf"></a>[`scipy.stats.recipinvgauss.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-recipinvgauss-isf"></a>[`scipy.stats.recipinvgauss.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-recipinvgauss-moment"></a>[`scipy.stats.recipinvgauss.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-recipinvgauss-stats"></a>[`scipy.stats.recipinvgauss.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-recipinvgauss-entropy"></a>[`scipy.stats.recipinvgauss.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-recipinvgauss-fit"></a>[`scipy.stats.recipinvgauss.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-recipinvgauss-expect"></a>[`scipy.stats.recipinvgauss.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-recipinvgauss-median"></a>[`scipy.stats.recipinvgauss.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-recipinvgauss-mean"></a>[`scipy.stats.recipinvgauss.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-recipinvgauss-var"></a>[`scipy.stats.recipinvgauss.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-recipinvgauss-std"></a>[`scipy.stats.recipinvgauss.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-recipinvgauss-interval"></a>[`scipy.stats.recipinvgauss.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.recipinvgauss.html#scipy.stats.recipinvgauss) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-recipinvgauss-fit-loc-scale"></a>[`scipy.stats.recipinvgauss.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-recipinvgauss-freeze"></a>[`scipy.stats.recipinvgauss.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-recipinvgauss-generic-moment"></a>[`scipy.stats.recipinvgauss.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-recipinvgauss-nnlf"></a>[`scipy.stats.recipinvgauss.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-recipinvgauss-support"></a>[`scipy.stats.recipinvgauss.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-recipinvgauss-vecentropy"></a>[`scipy.stats.recipinvgauss.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-recipinvgauss-a"></a>[`scipy.stats.recipinvgauss.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-recipinvgauss-b"></a>[`scipy.stats.recipinvgauss.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-recipinvgauss-badvalue"></a>[`scipy.stats.recipinvgauss.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-recipinvgauss-moment-type"></a>[`scipy.stats.recipinvgauss.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-recipinvgauss-name"></a>[`scipy.stats.recipinvgauss.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-recipinvgauss-numargs"></a>[`scipy.stats.recipinvgauss.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-recipinvgauss-random-state"></a>[`scipy.stats.recipinvgauss.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-recipinvgauss-shapes"></a>[`scipy.stats.recipinvgauss.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-recipinvgauss-xtol"></a>[`scipy.stats.recipinvgauss.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-recipinvgauss-call"></a>[`scipy.stats.recipinvgauss.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-recipinvgauss-getstate"></a>[`scipy.stats.recipinvgauss.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-recipinvgauss-init"></a>[`scipy.stats.recipinvgauss.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-recipinvgauss-setstate"></a>[`scipy.stats.recipinvgauss.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-recipinvgauss-result"></a>`scipy.stats.recipinvgauss()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-recipinvgauss-result-cdf"></a>[`scipy.stats.recipinvgauss().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-recipinvgauss-result-entropy"></a>[`scipy.stats.recipinvgauss().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-recipinvgauss-result-expect"></a>[`scipy.stats.recipinvgauss().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-recipinvgauss-result-interval"></a>[`scipy.stats.recipinvgauss().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-recipinvgauss-result-isf"></a>[`scipy.stats.recipinvgauss().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-recipinvgauss-result-logcdf"></a>[`scipy.stats.recipinvgauss().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-recipinvgauss-result-logpdf"></a>[`scipy.stats.recipinvgauss().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-recipinvgauss-result-logsf"></a>[`scipy.stats.recipinvgauss().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-recipinvgauss-result-mean"></a>[`scipy.stats.recipinvgauss().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-recipinvgauss-result-median"></a>[`scipy.stats.recipinvgauss().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-recipinvgauss-result-moment"></a>[`scipy.stats.recipinvgauss().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-recipinvgauss-result-pdf"></a>[`scipy.stats.recipinvgauss().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-recipinvgauss-result-ppf"></a>[`scipy.stats.recipinvgauss().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-recipinvgauss-result-rvs"></a>[`scipy.stats.recipinvgauss().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-recipinvgauss-result-sf"></a>[`scipy.stats.recipinvgauss().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-recipinvgauss-result-stats"></a>[`scipy.stats.recipinvgauss().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-recipinvgauss-result-std"></a>[`scipy.stats.recipinvgauss().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-recipinvgauss-result-support"></a>[`scipy.stats.recipinvgauss().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-recipinvgauss-result-var"></a>[`scipy.stats.recipinvgauss().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-recipinvgauss-result-a"></a>`scipy.stats.recipinvgauss().a`
- [ ] <a id="stats-recipinvgauss-result-args"></a>[`scipy.stats.recipinvgauss().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-recipinvgauss-result-b"></a>`scipy.stats.recipinvgauss().b`
- [ ] <a id="stats-recipinvgauss-result-dist"></a>[`scipy.stats.recipinvgauss().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-recipinvgauss-result-kwds"></a>[`scipy.stats.recipinvgauss().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-recipinvgauss-result-random-state"></a>[`scipy.stats.recipinvgauss().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-recipinvgauss-result-class-getitem"></a>[`scipy.stats.recipinvgauss().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-recipinvgauss-result-init"></a>[`scipy.stats.recipinvgauss().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
