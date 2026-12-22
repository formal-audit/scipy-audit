# `scipy.stats.johnsonsb`

[All topics](../README.md) · [`scipy.stats.johnsonsb`](../reference/stats.md#stats-johnsonsb) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.johnsonsb(a, b, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-johnsonsb-rvs"></a>[`scipy.stats.johnsonsb.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-johnsonsb-pdf"></a>[`scipy.stats.johnsonsb.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-johnsonsb-logpdf"></a>[`scipy.stats.johnsonsb.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-johnsonsb-cdf"></a>[`scipy.stats.johnsonsb.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-johnsonsb-logcdf"></a>[`scipy.stats.johnsonsb.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-johnsonsb-sf"></a>[`scipy.stats.johnsonsb.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-johnsonsb-logsf"></a>[`scipy.stats.johnsonsb.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-johnsonsb-ppf"></a>[`scipy.stats.johnsonsb.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-johnsonsb-isf"></a>[`scipy.stats.johnsonsb.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-johnsonsb-moment"></a>[`scipy.stats.johnsonsb.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-johnsonsb-stats"></a>[`scipy.stats.johnsonsb.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-johnsonsb-entropy"></a>[`scipy.stats.johnsonsb.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-johnsonsb-fit"></a>[`scipy.stats.johnsonsb.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-johnsonsb-expect"></a>[`scipy.stats.johnsonsb.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-johnsonsb-median"></a>[`scipy.stats.johnsonsb.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-johnsonsb-mean"></a>[`scipy.stats.johnsonsb.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-johnsonsb-var"></a>[`scipy.stats.johnsonsb.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-johnsonsb-std"></a>[`scipy.stats.johnsonsb.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-johnsonsb-interval"></a>[`scipy.stats.johnsonsb.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.johnsonsb.html#scipy.stats.johnsonsb) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-johnsonsb-fit-loc-scale"></a>[`scipy.stats.johnsonsb.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-johnsonsb-freeze"></a>[`scipy.stats.johnsonsb.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-johnsonsb-generic-moment"></a>[`scipy.stats.johnsonsb.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-johnsonsb-nnlf"></a>[`scipy.stats.johnsonsb.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-johnsonsb-support"></a>[`scipy.stats.johnsonsb.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-johnsonsb-vecentropy"></a>[`scipy.stats.johnsonsb.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-johnsonsb-a"></a>[`scipy.stats.johnsonsb.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-johnsonsb-b"></a>[`scipy.stats.johnsonsb.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-johnsonsb-badvalue"></a>[`scipy.stats.johnsonsb.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-johnsonsb-moment-type"></a>[`scipy.stats.johnsonsb.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-johnsonsb-name"></a>[`scipy.stats.johnsonsb.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-johnsonsb-numargs"></a>[`scipy.stats.johnsonsb.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-johnsonsb-random-state"></a>[`scipy.stats.johnsonsb.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-johnsonsb-shapes"></a>[`scipy.stats.johnsonsb.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-johnsonsb-xtol"></a>[`scipy.stats.johnsonsb.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-johnsonsb-call"></a>[`scipy.stats.johnsonsb.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-johnsonsb-getstate"></a>[`scipy.stats.johnsonsb.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-johnsonsb-init"></a>[`scipy.stats.johnsonsb.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-johnsonsb-setstate"></a>[`scipy.stats.johnsonsb.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-johnsonsb-result"></a>`scipy.stats.johnsonsb()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-johnsonsb-result-cdf"></a>[`scipy.stats.johnsonsb().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-johnsonsb-result-entropy"></a>[`scipy.stats.johnsonsb().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-johnsonsb-result-expect"></a>[`scipy.stats.johnsonsb().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-johnsonsb-result-interval"></a>[`scipy.stats.johnsonsb().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-johnsonsb-result-isf"></a>[`scipy.stats.johnsonsb().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-johnsonsb-result-logcdf"></a>[`scipy.stats.johnsonsb().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-johnsonsb-result-logpdf"></a>[`scipy.stats.johnsonsb().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-johnsonsb-result-logsf"></a>[`scipy.stats.johnsonsb().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-johnsonsb-result-mean"></a>[`scipy.stats.johnsonsb().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-johnsonsb-result-median"></a>[`scipy.stats.johnsonsb().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-johnsonsb-result-moment"></a>[`scipy.stats.johnsonsb().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-johnsonsb-result-pdf"></a>[`scipy.stats.johnsonsb().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-johnsonsb-result-ppf"></a>[`scipy.stats.johnsonsb().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-johnsonsb-result-rvs"></a>[`scipy.stats.johnsonsb().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-johnsonsb-result-sf"></a>[`scipy.stats.johnsonsb().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-johnsonsb-result-stats"></a>[`scipy.stats.johnsonsb().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-johnsonsb-result-std"></a>[`scipy.stats.johnsonsb().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-johnsonsb-result-support"></a>[`scipy.stats.johnsonsb().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-johnsonsb-result-var"></a>[`scipy.stats.johnsonsb().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-johnsonsb-result-a"></a>`scipy.stats.johnsonsb().a`
- [ ] <a id="stats-johnsonsb-result-args"></a>[`scipy.stats.johnsonsb().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-johnsonsb-result-b"></a>`scipy.stats.johnsonsb().b`
- [ ] <a id="stats-johnsonsb-result-dist"></a>[`scipy.stats.johnsonsb().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-johnsonsb-result-kwds"></a>[`scipy.stats.johnsonsb().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-johnsonsb-result-random-state"></a>[`scipy.stats.johnsonsb().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-johnsonsb-result-class-getitem"></a>[`scipy.stats.johnsonsb().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-johnsonsb-result-init"></a>[`scipy.stats.johnsonsb().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
