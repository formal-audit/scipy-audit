# `scipy.stats.betaprime`

[All topics](../README.md) · [`scipy.stats.betaprime`](../reference/stats.md#stats-betaprime) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.betaprime(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-betaprime-rvs"></a>[`scipy.stats.betaprime.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-betaprime-pdf"></a>[`scipy.stats.betaprime.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-betaprime-logpdf"></a>[`scipy.stats.betaprime.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-betaprime-cdf"></a>[`scipy.stats.betaprime.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-betaprime-logcdf"></a>[`scipy.stats.betaprime.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-betaprime-sf"></a>[`scipy.stats.betaprime.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-betaprime-logsf"></a>[`scipy.stats.betaprime.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-betaprime-ppf"></a>[`scipy.stats.betaprime.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-betaprime-isf"></a>[`scipy.stats.betaprime.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-betaprime-moment"></a>[`scipy.stats.betaprime.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-betaprime-stats"></a>[`scipy.stats.betaprime.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-betaprime-entropy"></a>[`scipy.stats.betaprime.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-betaprime-fit"></a>[`scipy.stats.betaprime.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-betaprime-expect"></a>[`scipy.stats.betaprime.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-betaprime-median"></a>[`scipy.stats.betaprime.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-betaprime-mean"></a>[`scipy.stats.betaprime.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-betaprime-var"></a>[`scipy.stats.betaprime.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-betaprime-std"></a>[`scipy.stats.betaprime.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-betaprime-interval"></a>[`scipy.stats.betaprime.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.betaprime.html#scipy.stats.betaprime) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-betaprime-fit-loc-scale"></a>[`scipy.stats.betaprime.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-betaprime-freeze"></a>[`scipy.stats.betaprime.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-betaprime-generic-moment"></a>[`scipy.stats.betaprime.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-betaprime-nnlf"></a>[`scipy.stats.betaprime.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-betaprime-support"></a>[`scipy.stats.betaprime.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-betaprime-vecentropy"></a>[`scipy.stats.betaprime.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-betaprime-a"></a>[`scipy.stats.betaprime.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-betaprime-b"></a>[`scipy.stats.betaprime.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-betaprime-badvalue"></a>[`scipy.stats.betaprime.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-betaprime-moment-type"></a>[`scipy.stats.betaprime.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-betaprime-name"></a>[`scipy.stats.betaprime.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-betaprime-numargs"></a>[`scipy.stats.betaprime.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-betaprime-random-state"></a>[`scipy.stats.betaprime.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-betaprime-shapes"></a>[`scipy.stats.betaprime.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-betaprime-xtol"></a>[`scipy.stats.betaprime.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-betaprime-call"></a>[`scipy.stats.betaprime.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-betaprime-getstate"></a>[`scipy.stats.betaprime.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-betaprime-init"></a>[`scipy.stats.betaprime.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-betaprime-setstate"></a>[`scipy.stats.betaprime.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-betaprime-result"></a>`scipy.stats.betaprime()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-betaprime-result-cdf"></a>[`scipy.stats.betaprime().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-betaprime-result-entropy"></a>[`scipy.stats.betaprime().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-betaprime-result-expect"></a>[`scipy.stats.betaprime().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-betaprime-result-interval"></a>[`scipy.stats.betaprime().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-betaprime-result-isf"></a>[`scipy.stats.betaprime().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-betaprime-result-logcdf"></a>[`scipy.stats.betaprime().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-betaprime-result-logpdf"></a>[`scipy.stats.betaprime().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-betaprime-result-logsf"></a>[`scipy.stats.betaprime().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-betaprime-result-mean"></a>[`scipy.stats.betaprime().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-betaprime-result-median"></a>[`scipy.stats.betaprime().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-betaprime-result-moment"></a>[`scipy.stats.betaprime().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-betaprime-result-pdf"></a>[`scipy.stats.betaprime().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-betaprime-result-ppf"></a>[`scipy.stats.betaprime().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-betaprime-result-rvs"></a>[`scipy.stats.betaprime().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-betaprime-result-sf"></a>[`scipy.stats.betaprime().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-betaprime-result-stats"></a>[`scipy.stats.betaprime().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-betaprime-result-std"></a>[`scipy.stats.betaprime().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-betaprime-result-support"></a>[`scipy.stats.betaprime().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-betaprime-result-var"></a>[`scipy.stats.betaprime().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-betaprime-result-a"></a>`scipy.stats.betaprime().a`
- [ ] <a id="stats-betaprime-result-args"></a>[`scipy.stats.betaprime().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-betaprime-result-b"></a>`scipy.stats.betaprime().b`
- [ ] <a id="stats-betaprime-result-dist"></a>[`scipy.stats.betaprime().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-betaprime-result-kwds"></a>[`scipy.stats.betaprime().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-betaprime-result-random-state"></a>[`scipy.stats.betaprime().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-betaprime-result-class-getitem"></a>[`scipy.stats.betaprime().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-betaprime-result-init"></a>[`scipy.stats.betaprime().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
