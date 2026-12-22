# `scipy.stats.geninvgauss`

[All topics](../README.md) · [`scipy.stats.geninvgauss`](../reference/stats.md#stats-geninvgauss) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.geninvgauss(p, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-geninvgauss-rvs"></a>[`scipy.stats.geninvgauss.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-geninvgauss-pdf"></a>[`scipy.stats.geninvgauss.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-geninvgauss-logpdf"></a>[`scipy.stats.geninvgauss.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-geninvgauss-cdf"></a>[`scipy.stats.geninvgauss.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-geninvgauss-logcdf"></a>[`scipy.stats.geninvgauss.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-geninvgauss-sf"></a>[`scipy.stats.geninvgauss.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-geninvgauss-logsf"></a>[`scipy.stats.geninvgauss.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-geninvgauss-ppf"></a>[`scipy.stats.geninvgauss.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-geninvgauss-isf"></a>[`scipy.stats.geninvgauss.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-geninvgauss-moment"></a>[`scipy.stats.geninvgauss.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-geninvgauss-stats"></a>[`scipy.stats.geninvgauss.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-geninvgauss-entropy"></a>[`scipy.stats.geninvgauss.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-geninvgauss-fit"></a>[`scipy.stats.geninvgauss.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-geninvgauss-expect"></a>[`scipy.stats.geninvgauss.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-geninvgauss-median"></a>[`scipy.stats.geninvgauss.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-geninvgauss-mean"></a>[`scipy.stats.geninvgauss.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-geninvgauss-var"></a>[`scipy.stats.geninvgauss.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-geninvgauss-std"></a>[`scipy.stats.geninvgauss.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-geninvgauss-interval"></a>[`scipy.stats.geninvgauss.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.geninvgauss.html#scipy.stats.geninvgauss) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-geninvgauss-fit-loc-scale"></a>[`scipy.stats.geninvgauss.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-geninvgauss-freeze"></a>[`scipy.stats.geninvgauss.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-geninvgauss-generic-moment"></a>[`scipy.stats.geninvgauss.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-geninvgauss-nnlf"></a>[`scipy.stats.geninvgauss.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-geninvgauss-support"></a>[`scipy.stats.geninvgauss.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-geninvgauss-vecentropy"></a>[`scipy.stats.geninvgauss.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-geninvgauss-a"></a>[`scipy.stats.geninvgauss.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-geninvgauss-b"></a>[`scipy.stats.geninvgauss.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-geninvgauss-badvalue"></a>[`scipy.stats.geninvgauss.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-geninvgauss-moment-type"></a>[`scipy.stats.geninvgauss.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-geninvgauss-name"></a>[`scipy.stats.geninvgauss.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-geninvgauss-numargs"></a>[`scipy.stats.geninvgauss.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-geninvgauss-random-state"></a>[`scipy.stats.geninvgauss.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-geninvgauss-shapes"></a>[`scipy.stats.geninvgauss.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-geninvgauss-xtol"></a>[`scipy.stats.geninvgauss.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-geninvgauss-call"></a>[`scipy.stats.geninvgauss.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-geninvgauss-getstate"></a>[`scipy.stats.geninvgauss.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-geninvgauss-init"></a>[`scipy.stats.geninvgauss.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-geninvgauss-setstate"></a>[`scipy.stats.geninvgauss.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-geninvgauss-result"></a>`scipy.stats.geninvgauss()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-geninvgauss-result-cdf"></a>[`scipy.stats.geninvgauss().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-geninvgauss-result-entropy"></a>[`scipy.stats.geninvgauss().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-geninvgauss-result-expect"></a>[`scipy.stats.geninvgauss().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-geninvgauss-result-interval"></a>[`scipy.stats.geninvgauss().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-geninvgauss-result-isf"></a>[`scipy.stats.geninvgauss().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-geninvgauss-result-logcdf"></a>[`scipy.stats.geninvgauss().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-geninvgauss-result-logpdf"></a>[`scipy.stats.geninvgauss().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-geninvgauss-result-logsf"></a>[`scipy.stats.geninvgauss().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-geninvgauss-result-mean"></a>[`scipy.stats.geninvgauss().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-geninvgauss-result-median"></a>[`scipy.stats.geninvgauss().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-geninvgauss-result-moment"></a>[`scipy.stats.geninvgauss().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-geninvgauss-result-pdf"></a>[`scipy.stats.geninvgauss().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-geninvgauss-result-ppf"></a>[`scipy.stats.geninvgauss().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-geninvgauss-result-rvs"></a>[`scipy.stats.geninvgauss().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-geninvgauss-result-sf"></a>[`scipy.stats.geninvgauss().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-geninvgauss-result-stats"></a>[`scipy.stats.geninvgauss().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-geninvgauss-result-std"></a>[`scipy.stats.geninvgauss().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-geninvgauss-result-support"></a>[`scipy.stats.geninvgauss().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-geninvgauss-result-var"></a>[`scipy.stats.geninvgauss().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-geninvgauss-result-a"></a>`scipy.stats.geninvgauss().a`
- [ ] <a id="stats-geninvgauss-result-args"></a>[`scipy.stats.geninvgauss().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-geninvgauss-result-b"></a>`scipy.stats.geninvgauss().b`
- [ ] <a id="stats-geninvgauss-result-dist"></a>[`scipy.stats.geninvgauss().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-geninvgauss-result-kwds"></a>[`scipy.stats.geninvgauss().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-geninvgauss-result-random-state"></a>[`scipy.stats.geninvgauss().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-geninvgauss-result-class-getitem"></a>[`scipy.stats.geninvgauss().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-geninvgauss-result-init"></a>[`scipy.stats.geninvgauss().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
