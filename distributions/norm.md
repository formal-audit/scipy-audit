# `scipy.stats.norm`

[All topics](../README.md) · [`scipy.stats.norm`](../reference/stats.md#stats-norm) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.norm(loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-norm-rvs"></a>[`scipy.stats.norm.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-norm-pdf"></a>[`scipy.stats.norm.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-norm-logpdf"></a>[`scipy.stats.norm.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-norm-cdf"></a>[`scipy.stats.norm.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-norm-logcdf"></a>[`scipy.stats.norm.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-norm-sf"></a>[`scipy.stats.norm.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-norm-logsf"></a>[`scipy.stats.norm.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-norm-ppf"></a>[`scipy.stats.norm.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-norm-isf"></a>[`scipy.stats.norm.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-norm-moment"></a>[`scipy.stats.norm.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-norm-stats"></a>[`scipy.stats.norm.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-norm-entropy"></a>[`scipy.stats.norm.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-norm-fit"></a>[`scipy.stats.norm.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-norm-expect"></a>[`scipy.stats.norm.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-norm-median"></a>[`scipy.stats.norm.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-norm-mean"></a>[`scipy.stats.norm.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-norm-var"></a>[`scipy.stats.norm.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-norm-std"></a>[`scipy.stats.norm.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-norm-interval"></a>[`scipy.stats.norm.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.norm.html#scipy.stats.norm) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-norm-fit-loc-scale"></a>[`scipy.stats.norm.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-norm-freeze"></a>[`scipy.stats.norm.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-norm-generic-moment"></a>[`scipy.stats.norm.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-norm-nnlf"></a>[`scipy.stats.norm.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-norm-support"></a>[`scipy.stats.norm.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-norm-vecentropy"></a>[`scipy.stats.norm.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-norm-a"></a>[`scipy.stats.norm.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-norm-b"></a>[`scipy.stats.norm.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-norm-badvalue"></a>[`scipy.stats.norm.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-norm-moment-type"></a>[`scipy.stats.norm.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-norm-name"></a>[`scipy.stats.norm.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-norm-numargs"></a>[`scipy.stats.norm.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-norm-random-state"></a>[`scipy.stats.norm.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-norm-shapes"></a>[`scipy.stats.norm.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-norm-xtol"></a>[`scipy.stats.norm.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-norm-call"></a>[`scipy.stats.norm.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-norm-getstate"></a>[`scipy.stats.norm.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-norm-init"></a>[`scipy.stats.norm.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-norm-setstate"></a>[`scipy.stats.norm.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-norm-result"></a>`scipy.stats.norm()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-norm-result-cdf"></a>[`scipy.stats.norm().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-norm-result-entropy"></a>[`scipy.stats.norm().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-norm-result-expect"></a>[`scipy.stats.norm().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-norm-result-interval"></a>[`scipy.stats.norm().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-norm-result-isf"></a>[`scipy.stats.norm().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-norm-result-logcdf"></a>[`scipy.stats.norm().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-norm-result-logpdf"></a>[`scipy.stats.norm().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-norm-result-logsf"></a>[`scipy.stats.norm().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-norm-result-mean"></a>[`scipy.stats.norm().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-norm-result-median"></a>[`scipy.stats.norm().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-norm-result-moment"></a>[`scipy.stats.norm().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-norm-result-pdf"></a>[`scipy.stats.norm().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-norm-result-ppf"></a>[`scipy.stats.norm().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-norm-result-rvs"></a>[`scipy.stats.norm().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-norm-result-sf"></a>[`scipy.stats.norm().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-norm-result-stats"></a>[`scipy.stats.norm().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-norm-result-std"></a>[`scipy.stats.norm().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-norm-result-support"></a>[`scipy.stats.norm().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-norm-result-var"></a>[`scipy.stats.norm().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-norm-result-a"></a>`scipy.stats.norm().a`
- [ ] <a id="stats-norm-result-args"></a>[`scipy.stats.norm().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-norm-result-b"></a>`scipy.stats.norm().b`
- [ ] <a id="stats-norm-result-dist"></a>[`scipy.stats.norm().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-norm-result-kwds"></a>[`scipy.stats.norm().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-norm-result-random-state"></a>[`scipy.stats.norm().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-norm-result-class-getitem"></a>[`scipy.stats.norm().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-norm-result-init"></a>[`scipy.stats.norm().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
