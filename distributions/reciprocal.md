# `scipy.stats.reciprocal`

[All topics](../README.md) · [`scipy.stats.reciprocal`](../reference/stats.md#stats-reciprocal) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html#module-scipy.stats) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.reciprocal(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-reciprocal-cdf"></a>[`scipy.stats.reciprocal.cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2135) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-reciprocal-entropy"></a>[`scipy.stats.reciprocal.entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1262) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-reciprocal-expect"></a>[`scipy.stats.reciprocal.expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2922) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-reciprocal-fit"></a>[`scipy.stats.reciprocal.fit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_continuous_distns.py#L9322) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-reciprocal-fit-loc-scale"></a>[`scipy.stats.reciprocal.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-reciprocal-freeze"></a>[`scipy.stats.reciprocal.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-reciprocal-generic-moment"></a>[`scipy.stats.reciprocal.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-reciprocal-interval"></a>[`scipy.stats.reciprocal.interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1475) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-reciprocal-isf"></a>[`scipy.stats.reciprocal.isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2350) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-reciprocal-logcdf"></a>[`scipy.stats.reciprocal.logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2177) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-reciprocal-logpdf"></a>[`scipy.stats.reciprocal.logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2093) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-reciprocal-logsf"></a>[`scipy.stats.reciprocal.logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2260) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-reciprocal-mean"></a>[`scipy.stats.reciprocal.mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1402) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-reciprocal-median"></a>[`scipy.stats.reciprocal.median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1376) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-reciprocal-moment"></a>[`scipy.stats.reciprocal.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1299) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-reciprocal-nnlf"></a>[`scipy.stats.reciprocal.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-reciprocal-pdf"></a>[`scipy.stats.reciprocal.pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2054) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-reciprocal-ppf"></a>[`scipy.stats.reciprocal.ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2305) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-reciprocal-rvs"></a>[`scipy.stats.reciprocal.rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1080) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-reciprocal-sf"></a>[`scipy.stats.reciprocal.sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2219) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-reciprocal-stats"></a>[`scipy.stats.reciprocal.stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1149) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-reciprocal-std"></a>[`scipy.stats.reciprocal.std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1452) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-reciprocal-support"></a>[`scipy.stats.reciprocal.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-reciprocal-var"></a>[`scipy.stats.reciprocal.var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1427) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-reciprocal-vecentropy"></a>[`scipy.stats.reciprocal.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-reciprocal-a"></a>[`scipy.stats.reciprocal.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-reciprocal-b"></a>[`scipy.stats.reciprocal.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-reciprocal-badvalue"></a>[`scipy.stats.reciprocal.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-reciprocal-fit-note"></a>[`scipy.stats.reciprocal.fit_note`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_continuous_distns.py#L9317)
- [ ] <a id="stats-reciprocal-moment-type"></a>[`scipy.stats.reciprocal.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-reciprocal-name"></a>[`scipy.stats.reciprocal.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-reciprocal-numargs"></a>[`scipy.stats.reciprocal.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-reciprocal-random-state"></a>[`scipy.stats.reciprocal.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-reciprocal-shapes"></a>[`scipy.stats.reciprocal.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-reciprocal-xtol"></a>[`scipy.stats.reciprocal.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-reciprocal-call"></a>[`scipy.stats.reciprocal.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-reciprocal-getstate"></a>[`scipy.stats.reciprocal.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-reciprocal-init"></a>[`scipy.stats.reciprocal.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-reciprocal-setstate"></a>[`scipy.stats.reciprocal.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-reciprocal-result"></a>`scipy.stats.reciprocal()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-reciprocal-result-cdf"></a>[`scipy.stats.reciprocal().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-reciprocal-result-entropy"></a>[`scipy.stats.reciprocal().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-reciprocal-result-expect"></a>[`scipy.stats.reciprocal().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-reciprocal-result-interval"></a>[`scipy.stats.reciprocal().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-reciprocal-result-isf"></a>[`scipy.stats.reciprocal().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-reciprocal-result-logcdf"></a>[`scipy.stats.reciprocal().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-reciprocal-result-logpdf"></a>[`scipy.stats.reciprocal().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-reciprocal-result-logsf"></a>[`scipy.stats.reciprocal().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-reciprocal-result-mean"></a>[`scipy.stats.reciprocal().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-reciprocal-result-median"></a>[`scipy.stats.reciprocal().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-reciprocal-result-moment"></a>[`scipy.stats.reciprocal().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-reciprocal-result-pdf"></a>[`scipy.stats.reciprocal().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-reciprocal-result-ppf"></a>[`scipy.stats.reciprocal().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-reciprocal-result-rvs"></a>[`scipy.stats.reciprocal().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-reciprocal-result-sf"></a>[`scipy.stats.reciprocal().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-reciprocal-result-stats"></a>[`scipy.stats.reciprocal().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-reciprocal-result-std"></a>[`scipy.stats.reciprocal().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-reciprocal-result-support"></a>[`scipy.stats.reciprocal().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-reciprocal-result-var"></a>[`scipy.stats.reciprocal().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-reciprocal-result-a"></a>`scipy.stats.reciprocal().a`
- [ ] <a id="stats-reciprocal-result-args"></a>[`scipy.stats.reciprocal().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-reciprocal-result-b"></a>`scipy.stats.reciprocal().b`
- [ ] <a id="stats-reciprocal-result-dist"></a>[`scipy.stats.reciprocal().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-reciprocal-result-kwds"></a>[`scipy.stats.reciprocal().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-reciprocal-result-random-state"></a>[`scipy.stats.reciprocal().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-reciprocal-result-class-getitem"></a>[`scipy.stats.reciprocal().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-reciprocal-result-init"></a>[`scipy.stats.reciprocal().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
