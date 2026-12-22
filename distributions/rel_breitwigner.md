# `scipy.stats.rel_breitwigner`

[All topics](../README.md) · [`scipy.stats.rel_breitwigner`](../reference/stats.md#stats-rel-breitwigner) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.rel_breitwigner(rho, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-rel-breitwigner-rvs"></a>[`scipy.stats.rel_breitwigner.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rel-breitwigner-pdf"></a>[`scipy.stats.rel_breitwigner.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rel-breitwigner-logpdf"></a>[`scipy.stats.rel_breitwigner.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rel-breitwigner-cdf"></a>[`scipy.stats.rel_breitwigner.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rel-breitwigner-logcdf"></a>[`scipy.stats.rel_breitwigner.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rel-breitwigner-sf"></a>[`scipy.stats.rel_breitwigner.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rel-breitwigner-logsf"></a>[`scipy.stats.rel_breitwigner.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rel-breitwigner-ppf"></a>[`scipy.stats.rel_breitwigner.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rel-breitwigner-isf"></a>[`scipy.stats.rel_breitwigner.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rel-breitwigner-moment"></a>[`scipy.stats.rel_breitwigner.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rel-breitwigner-stats"></a>[`scipy.stats.rel_breitwigner.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rel-breitwigner-entropy"></a>[`scipy.stats.rel_breitwigner.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rel-breitwigner-fit"></a>[`scipy.stats.rel_breitwigner.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-rel-breitwigner-expect"></a>[`scipy.stats.rel_breitwigner.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rel-breitwigner-median"></a>[`scipy.stats.rel_breitwigner.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rel-breitwigner-mean"></a>[`scipy.stats.rel_breitwigner.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rel-breitwigner-var"></a>[`scipy.stats.rel_breitwigner.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-rel-breitwigner-std"></a>[`scipy.stats.rel_breitwigner.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rel-breitwigner-interval"></a>[`scipy.stats.rel_breitwigner.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.rel_breitwigner.html#scipy.stats.rel_breitwigner) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-rel-breitwigner-fit-loc-scale"></a>[`scipy.stats.rel_breitwigner.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-rel-breitwigner-freeze"></a>[`scipy.stats.rel_breitwigner.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-rel-breitwigner-generic-moment"></a>[`scipy.stats.rel_breitwigner.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-rel-breitwigner-nnlf"></a>[`scipy.stats.rel_breitwigner.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-rel-breitwigner-support"></a>[`scipy.stats.rel_breitwigner.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rel-breitwigner-vecentropy"></a>[`scipy.stats.rel_breitwigner.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-rel-breitwigner-a"></a>[`scipy.stats.rel_breitwigner.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-rel-breitwigner-b"></a>[`scipy.stats.rel_breitwigner.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-rel-breitwigner-badvalue"></a>[`scipy.stats.rel_breitwigner.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-rel-breitwigner-moment-type"></a>[`scipy.stats.rel_breitwigner.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-rel-breitwigner-name"></a>[`scipy.stats.rel_breitwigner.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-rel-breitwigner-numargs"></a>[`scipy.stats.rel_breitwigner.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-rel-breitwigner-random-state"></a>[`scipy.stats.rel_breitwigner.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-rel-breitwigner-shapes"></a>[`scipy.stats.rel_breitwigner.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-rel-breitwigner-xtol"></a>[`scipy.stats.rel_breitwigner.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-rel-breitwigner-call"></a>[`scipy.stats.rel_breitwigner.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-rel-breitwigner-getstate"></a>[`scipy.stats.rel_breitwigner.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-rel-breitwigner-init"></a>[`scipy.stats.rel_breitwigner.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-rel-breitwigner-setstate"></a>[`scipy.stats.rel_breitwigner.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-rel-breitwigner-result"></a>`scipy.stats.rel_breitwigner()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-rel-breitwigner-result-cdf"></a>[`scipy.stats.rel_breitwigner().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-rel-breitwigner-result-entropy"></a>[`scipy.stats.rel_breitwigner().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-rel-breitwigner-result-expect"></a>[`scipy.stats.rel_breitwigner().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-rel-breitwigner-result-interval"></a>[`scipy.stats.rel_breitwigner().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-rel-breitwigner-result-isf"></a>[`scipy.stats.rel_breitwigner().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-rel-breitwigner-result-logcdf"></a>[`scipy.stats.rel_breitwigner().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-rel-breitwigner-result-logpdf"></a>[`scipy.stats.rel_breitwigner().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-rel-breitwigner-result-logsf"></a>[`scipy.stats.rel_breitwigner().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-rel-breitwigner-result-mean"></a>[`scipy.stats.rel_breitwigner().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-rel-breitwigner-result-median"></a>[`scipy.stats.rel_breitwigner().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-rel-breitwigner-result-moment"></a>[`scipy.stats.rel_breitwigner().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-rel-breitwigner-result-pdf"></a>[`scipy.stats.rel_breitwigner().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-rel-breitwigner-result-ppf"></a>[`scipy.stats.rel_breitwigner().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-rel-breitwigner-result-rvs"></a>[`scipy.stats.rel_breitwigner().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-rel-breitwigner-result-sf"></a>[`scipy.stats.rel_breitwigner().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-rel-breitwigner-result-stats"></a>[`scipy.stats.rel_breitwigner().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-rel-breitwigner-result-std"></a>[`scipy.stats.rel_breitwigner().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-rel-breitwigner-result-support"></a>[`scipy.stats.rel_breitwigner().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-rel-breitwigner-result-var"></a>[`scipy.stats.rel_breitwigner().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-rel-breitwigner-result-a"></a>`scipy.stats.rel_breitwigner().a`
- [ ] <a id="stats-rel-breitwigner-result-args"></a>[`scipy.stats.rel_breitwigner().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-rel-breitwigner-result-b"></a>`scipy.stats.rel_breitwigner().b`
- [ ] <a id="stats-rel-breitwigner-result-dist"></a>[`scipy.stats.rel_breitwigner().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-rel-breitwigner-result-kwds"></a>[`scipy.stats.rel_breitwigner().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-rel-breitwigner-result-random-state"></a>[`scipy.stats.rel_breitwigner().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-rel-breitwigner-result-class-getitem"></a>[`scipy.stats.rel_breitwigner().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-rel-breitwigner-result-init"></a>[`scipy.stats.rel_breitwigner().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
