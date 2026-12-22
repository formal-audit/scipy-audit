# `scipy.stats.invgauss`

[All topics](../README.md) · [`scipy.stats.invgauss`](../reference/stats.md#stats-invgauss) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.invgauss(mu, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-invgauss-rvs"></a>[`scipy.stats.invgauss.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-invgauss-pdf"></a>[`scipy.stats.invgauss.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-invgauss-logpdf"></a>[`scipy.stats.invgauss.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-invgauss-cdf"></a>[`scipy.stats.invgauss.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-invgauss-logcdf"></a>[`scipy.stats.invgauss.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-invgauss-sf"></a>[`scipy.stats.invgauss.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-invgauss-logsf"></a>[`scipy.stats.invgauss.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-invgauss-ppf"></a>[`scipy.stats.invgauss.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-invgauss-isf"></a>[`scipy.stats.invgauss.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-invgauss-moment"></a>[`scipy.stats.invgauss.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-invgauss-stats"></a>[`scipy.stats.invgauss.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-invgauss-entropy"></a>[`scipy.stats.invgauss.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-invgauss-fit"></a>[`scipy.stats.invgauss.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-invgauss-expect"></a>[`scipy.stats.invgauss.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-invgauss-median"></a>[`scipy.stats.invgauss.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-invgauss-mean"></a>[`scipy.stats.invgauss.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-invgauss-var"></a>[`scipy.stats.invgauss.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-invgauss-std"></a>[`scipy.stats.invgauss.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-invgauss-interval"></a>[`scipy.stats.invgauss.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.invgauss.html#scipy.stats.invgauss) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-invgauss-fit-loc-scale"></a>[`scipy.stats.invgauss.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-invgauss-freeze"></a>[`scipy.stats.invgauss.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-invgauss-generic-moment"></a>[`scipy.stats.invgauss.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-invgauss-nnlf"></a>[`scipy.stats.invgauss.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-invgauss-support"></a>[`scipy.stats.invgauss.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-invgauss-vecentropy"></a>[`scipy.stats.invgauss.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-invgauss-a"></a>[`scipy.stats.invgauss.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-invgauss-b"></a>[`scipy.stats.invgauss.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-invgauss-badvalue"></a>[`scipy.stats.invgauss.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-invgauss-moment-type"></a>[`scipy.stats.invgauss.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-invgauss-name"></a>[`scipy.stats.invgauss.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-invgauss-numargs"></a>[`scipy.stats.invgauss.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-invgauss-random-state"></a>[`scipy.stats.invgauss.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-invgauss-shapes"></a>[`scipy.stats.invgauss.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-invgauss-xtol"></a>[`scipy.stats.invgauss.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-invgauss-call"></a>[`scipy.stats.invgauss.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-invgauss-getstate"></a>[`scipy.stats.invgauss.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-invgauss-init"></a>[`scipy.stats.invgauss.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-invgauss-setstate"></a>[`scipy.stats.invgauss.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-invgauss-result"></a>`scipy.stats.invgauss()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-invgauss-result-cdf"></a>[`scipy.stats.invgauss().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-invgauss-result-entropy"></a>[`scipy.stats.invgauss().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-invgauss-result-expect"></a>[`scipy.stats.invgauss().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-invgauss-result-interval"></a>[`scipy.stats.invgauss().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-invgauss-result-isf"></a>[`scipy.stats.invgauss().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-invgauss-result-logcdf"></a>[`scipy.stats.invgauss().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-invgauss-result-logpdf"></a>[`scipy.stats.invgauss().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-invgauss-result-logsf"></a>[`scipy.stats.invgauss().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-invgauss-result-mean"></a>[`scipy.stats.invgauss().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-invgauss-result-median"></a>[`scipy.stats.invgauss().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-invgauss-result-moment"></a>[`scipy.stats.invgauss().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-invgauss-result-pdf"></a>[`scipy.stats.invgauss().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-invgauss-result-ppf"></a>[`scipy.stats.invgauss().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-invgauss-result-rvs"></a>[`scipy.stats.invgauss().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-invgauss-result-sf"></a>[`scipy.stats.invgauss().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-invgauss-result-stats"></a>[`scipy.stats.invgauss().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-invgauss-result-std"></a>[`scipy.stats.invgauss().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-invgauss-result-support"></a>[`scipy.stats.invgauss().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-invgauss-result-var"></a>[`scipy.stats.invgauss().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-invgauss-result-a"></a>`scipy.stats.invgauss().a`
- [ ] <a id="stats-invgauss-result-args"></a>[`scipy.stats.invgauss().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-invgauss-result-b"></a>`scipy.stats.invgauss().b`
- [ ] <a id="stats-invgauss-result-dist"></a>[`scipy.stats.invgauss().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-invgauss-result-kwds"></a>[`scipy.stats.invgauss().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-invgauss-result-random-state"></a>[`scipy.stats.invgauss().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-invgauss-result-class-getitem"></a>[`scipy.stats.invgauss().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-invgauss-result-init"></a>[`scipy.stats.invgauss().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
