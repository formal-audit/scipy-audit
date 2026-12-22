# `scipy.stats.gausshyper`

[All topics](../README.md) · [`scipy.stats.gausshyper`](../reference/stats.md#stats-gausshyper) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.gausshyper(a, b, c, z, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-gausshyper-rvs"></a>[`scipy.stats.gausshyper.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gausshyper-pdf"></a>[`scipy.stats.gausshyper.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gausshyper-logpdf"></a>[`scipy.stats.gausshyper.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gausshyper-cdf"></a>[`scipy.stats.gausshyper.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gausshyper-logcdf"></a>[`scipy.stats.gausshyper.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gausshyper-sf"></a>[`scipy.stats.gausshyper.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gausshyper-logsf"></a>[`scipy.stats.gausshyper.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gausshyper-ppf"></a>[`scipy.stats.gausshyper.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gausshyper-isf"></a>[`scipy.stats.gausshyper.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gausshyper-moment"></a>[`scipy.stats.gausshyper.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gausshyper-stats"></a>[`scipy.stats.gausshyper.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gausshyper-entropy"></a>[`scipy.stats.gausshyper.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gausshyper-fit"></a>[`scipy.stats.gausshyper.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-gausshyper-expect"></a>[`scipy.stats.gausshyper.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gausshyper-median"></a>[`scipy.stats.gausshyper.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gausshyper-mean"></a>[`scipy.stats.gausshyper.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gausshyper-var"></a>[`scipy.stats.gausshyper.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-gausshyper-std"></a>[`scipy.stats.gausshyper.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gausshyper-interval"></a>[`scipy.stats.gausshyper.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.gausshyper.html#scipy.stats.gausshyper) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-gausshyper-fit-loc-scale"></a>[`scipy.stats.gausshyper.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-gausshyper-freeze"></a>[`scipy.stats.gausshyper.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-gausshyper-generic-moment"></a>[`scipy.stats.gausshyper.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-gausshyper-nnlf"></a>[`scipy.stats.gausshyper.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-gausshyper-support"></a>[`scipy.stats.gausshyper.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gausshyper-vecentropy"></a>[`scipy.stats.gausshyper.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-gausshyper-a"></a>[`scipy.stats.gausshyper.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-gausshyper-b"></a>[`scipy.stats.gausshyper.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-gausshyper-badvalue"></a>[`scipy.stats.gausshyper.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-gausshyper-moment-type"></a>[`scipy.stats.gausshyper.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-gausshyper-name"></a>[`scipy.stats.gausshyper.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-gausshyper-numargs"></a>[`scipy.stats.gausshyper.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-gausshyper-random-state"></a>[`scipy.stats.gausshyper.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-gausshyper-shapes"></a>[`scipy.stats.gausshyper.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-gausshyper-xtol"></a>[`scipy.stats.gausshyper.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-gausshyper-call"></a>[`scipy.stats.gausshyper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-gausshyper-getstate"></a>[`scipy.stats.gausshyper.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-gausshyper-init"></a>[`scipy.stats.gausshyper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-gausshyper-setstate"></a>[`scipy.stats.gausshyper.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-gausshyper-result"></a>`scipy.stats.gausshyper()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-gausshyper-result-cdf"></a>[`scipy.stats.gausshyper().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-gausshyper-result-entropy"></a>[`scipy.stats.gausshyper().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-gausshyper-result-expect"></a>[`scipy.stats.gausshyper().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-gausshyper-result-interval"></a>[`scipy.stats.gausshyper().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-gausshyper-result-isf"></a>[`scipy.stats.gausshyper().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-gausshyper-result-logcdf"></a>[`scipy.stats.gausshyper().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-gausshyper-result-logpdf"></a>[`scipy.stats.gausshyper().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-gausshyper-result-logsf"></a>[`scipy.stats.gausshyper().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-gausshyper-result-mean"></a>[`scipy.stats.gausshyper().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-gausshyper-result-median"></a>[`scipy.stats.gausshyper().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-gausshyper-result-moment"></a>[`scipy.stats.gausshyper().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-gausshyper-result-pdf"></a>[`scipy.stats.gausshyper().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-gausshyper-result-ppf"></a>[`scipy.stats.gausshyper().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-gausshyper-result-rvs"></a>[`scipy.stats.gausshyper().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-gausshyper-result-sf"></a>[`scipy.stats.gausshyper().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-gausshyper-result-stats"></a>[`scipy.stats.gausshyper().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-gausshyper-result-std"></a>[`scipy.stats.gausshyper().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-gausshyper-result-support"></a>[`scipy.stats.gausshyper().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-gausshyper-result-var"></a>[`scipy.stats.gausshyper().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-gausshyper-result-a"></a>`scipy.stats.gausshyper().a`
- [ ] <a id="stats-gausshyper-result-args"></a>[`scipy.stats.gausshyper().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-gausshyper-result-b"></a>`scipy.stats.gausshyper().b`
- [ ] <a id="stats-gausshyper-result-dist"></a>[`scipy.stats.gausshyper().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-gausshyper-result-kwds"></a>[`scipy.stats.gausshyper().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-gausshyper-result-random-state"></a>[`scipy.stats.gausshyper().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-gausshyper-result-class-getitem"></a>[`scipy.stats.gausshyper().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-gausshyper-result-init"></a>[`scipy.stats.gausshyper().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
