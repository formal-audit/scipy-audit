# `scipy.stats.crystalball`

[All topics](../README.md) · [`scipy.stats.crystalball`](../reference/stats.md#stats-crystalball) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.crystalball(beta, m, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-crystalball-rvs"></a>[`scipy.stats.crystalball.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-crystalball-pdf"></a>[`scipy.stats.crystalball.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-crystalball-logpdf"></a>[`scipy.stats.crystalball.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-crystalball-cdf"></a>[`scipy.stats.crystalball.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-crystalball-logcdf"></a>[`scipy.stats.crystalball.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-crystalball-sf"></a>[`scipy.stats.crystalball.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-crystalball-logsf"></a>[`scipy.stats.crystalball.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-crystalball-ppf"></a>[`scipy.stats.crystalball.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-crystalball-isf"></a>[`scipy.stats.crystalball.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-crystalball-moment"></a>[`scipy.stats.crystalball.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-crystalball-stats"></a>[`scipy.stats.crystalball.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-crystalball-entropy"></a>[`scipy.stats.crystalball.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-crystalball-fit"></a>[`scipy.stats.crystalball.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-crystalball-expect"></a>[`scipy.stats.crystalball.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-crystalball-median"></a>[`scipy.stats.crystalball.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-crystalball-mean"></a>[`scipy.stats.crystalball.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-crystalball-var"></a>[`scipy.stats.crystalball.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-crystalball-std"></a>[`scipy.stats.crystalball.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-crystalball-interval"></a>[`scipy.stats.crystalball.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.crystalball.html#scipy.stats.crystalball) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-crystalball-fit-loc-scale"></a>[`scipy.stats.crystalball.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-crystalball-freeze"></a>[`scipy.stats.crystalball.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-crystalball-generic-moment"></a>[`scipy.stats.crystalball.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-crystalball-nnlf"></a>[`scipy.stats.crystalball.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-crystalball-support"></a>[`scipy.stats.crystalball.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-crystalball-vecentropy"></a>[`scipy.stats.crystalball.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-crystalball-a"></a>[`scipy.stats.crystalball.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-crystalball-b"></a>[`scipy.stats.crystalball.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-crystalball-badvalue"></a>[`scipy.stats.crystalball.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-crystalball-moment-type"></a>[`scipy.stats.crystalball.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-crystalball-name"></a>[`scipy.stats.crystalball.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-crystalball-numargs"></a>[`scipy.stats.crystalball.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-crystalball-random-state"></a>[`scipy.stats.crystalball.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-crystalball-shapes"></a>[`scipy.stats.crystalball.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-crystalball-xtol"></a>[`scipy.stats.crystalball.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-crystalball-call"></a>[`scipy.stats.crystalball.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-crystalball-getstate"></a>[`scipy.stats.crystalball.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-crystalball-init"></a>[`scipy.stats.crystalball.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-crystalball-setstate"></a>[`scipy.stats.crystalball.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-crystalball-result"></a>`scipy.stats.crystalball()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-crystalball-result-cdf"></a>[`scipy.stats.crystalball().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-crystalball-result-entropy"></a>[`scipy.stats.crystalball().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-crystalball-result-expect"></a>[`scipy.stats.crystalball().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-crystalball-result-interval"></a>[`scipy.stats.crystalball().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-crystalball-result-isf"></a>[`scipy.stats.crystalball().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-crystalball-result-logcdf"></a>[`scipy.stats.crystalball().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-crystalball-result-logpdf"></a>[`scipy.stats.crystalball().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-crystalball-result-logsf"></a>[`scipy.stats.crystalball().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-crystalball-result-mean"></a>[`scipy.stats.crystalball().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-crystalball-result-median"></a>[`scipy.stats.crystalball().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-crystalball-result-moment"></a>[`scipy.stats.crystalball().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-crystalball-result-pdf"></a>[`scipy.stats.crystalball().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-crystalball-result-ppf"></a>[`scipy.stats.crystalball().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-crystalball-result-rvs"></a>[`scipy.stats.crystalball().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-crystalball-result-sf"></a>[`scipy.stats.crystalball().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-crystalball-result-stats"></a>[`scipy.stats.crystalball().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-crystalball-result-std"></a>[`scipy.stats.crystalball().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-crystalball-result-support"></a>[`scipy.stats.crystalball().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-crystalball-result-var"></a>[`scipy.stats.crystalball().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-crystalball-result-a"></a>`scipy.stats.crystalball().a`
- [ ] <a id="stats-crystalball-result-args"></a>[`scipy.stats.crystalball().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-crystalball-result-b"></a>`scipy.stats.crystalball().b`
- [ ] <a id="stats-crystalball-result-dist"></a>[`scipy.stats.crystalball().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-crystalball-result-kwds"></a>[`scipy.stats.crystalball().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-crystalball-result-random-state"></a>[`scipy.stats.crystalball().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-crystalball-result-class-getitem"></a>[`scipy.stats.crystalball().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-crystalball-result-init"></a>[`scipy.stats.crystalball().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
