# `scipy.stats.nchypergeom_wallenius`

[All topics](../README.md) · [`scipy.stats.nchypergeom_wallenius`](../reference/stats.md#stats-nchypergeom-wallenius) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.nchypergeom_wallenius(M, n, N, odds, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-nchypergeom-wallenius-rvs"></a>[`scipy.stats.nchypergeom_wallenius.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nchypergeom-wallenius-pmf"></a>[`scipy.stats.nchypergeom_wallenius.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nchypergeom-wallenius-logpmf"></a>[`scipy.stats.nchypergeom_wallenius.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nchypergeom-wallenius-cdf"></a>[`scipy.stats.nchypergeom_wallenius.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nchypergeom-wallenius-logcdf"></a>[`scipy.stats.nchypergeom_wallenius.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nchypergeom-wallenius-sf"></a>[`scipy.stats.nchypergeom_wallenius.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nchypergeom-wallenius-logsf"></a>[`scipy.stats.nchypergeom_wallenius.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nchypergeom-wallenius-ppf"></a>[`scipy.stats.nchypergeom_wallenius.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nchypergeom-wallenius-isf"></a>[`scipy.stats.nchypergeom_wallenius.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nchypergeom-wallenius-stats"></a>[`scipy.stats.nchypergeom_wallenius.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nchypergeom-wallenius-entropy"></a>[`scipy.stats.nchypergeom_wallenius.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nchypergeom-wallenius-expect"></a>[`scipy.stats.nchypergeom_wallenius.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nchypergeom-wallenius-median"></a>[`scipy.stats.nchypergeom_wallenius.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nchypergeom-wallenius-mean"></a>[`scipy.stats.nchypergeom_wallenius.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nchypergeom-wallenius-var"></a>[`scipy.stats.nchypergeom_wallenius.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-nchypergeom-wallenius-std"></a>[`scipy.stats.nchypergeom_wallenius.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nchypergeom-wallenius-interval"></a>[`scipy.stats.nchypergeom_wallenius.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_wallenius.html#scipy.stats.nchypergeom_wallenius) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-nchypergeom-wallenius-freeze"></a>[`scipy.stats.nchypergeom_wallenius.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-nchypergeom-wallenius-generic-moment"></a>[`scipy.stats.nchypergeom_wallenius.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-nchypergeom-wallenius-moment"></a>[`scipy.stats.nchypergeom_wallenius.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nchypergeom-wallenius-nnlf"></a>[`scipy.stats.nchypergeom_wallenius.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-nchypergeom-wallenius-support"></a>[`scipy.stats.nchypergeom_wallenius.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nchypergeom-wallenius-vecentropy"></a>[`scipy.stats.nchypergeom_wallenius.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-nchypergeom-wallenius-a"></a>[`scipy.stats.nchypergeom_wallenius.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-nchypergeom-wallenius-b"></a>[`scipy.stats.nchypergeom_wallenius.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-nchypergeom-wallenius-badvalue"></a>[`scipy.stats.nchypergeom_wallenius.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-nchypergeom-wallenius-dist"></a>[`scipy.stats.nchypergeom_wallenius.dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L2093)
- [ ] <a id="stats-nchypergeom-wallenius-inc"></a>[`scipy.stats.nchypergeom_wallenius.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-nchypergeom-wallenius-moment-tol"></a>[`scipy.stats.nchypergeom_wallenius.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-nchypergeom-wallenius-name"></a>[`scipy.stats.nchypergeom_wallenius.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-nchypergeom-wallenius-numargs"></a>[`scipy.stats.nchypergeom_wallenius.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-nchypergeom-wallenius-random-state"></a>[`scipy.stats.nchypergeom_wallenius.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-nchypergeom-wallenius-rvs-name"></a>[`scipy.stats.nchypergeom_wallenius.rvs_name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L2092)
- [ ] <a id="stats-nchypergeom-wallenius-shapes"></a>[`scipy.stats.nchypergeom_wallenius.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-nchypergeom-wallenius-call"></a>[`scipy.stats.nchypergeom_wallenius.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-nchypergeom-wallenius-getstate"></a>[`scipy.stats.nchypergeom_wallenius.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-nchypergeom-wallenius-init"></a>[`scipy.stats.nchypergeom_wallenius.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-nchypergeom-wallenius-new"></a>[`scipy.stats.nchypergeom_wallenius.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-nchypergeom-wallenius-setstate"></a>[`scipy.stats.nchypergeom_wallenius.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-nchypergeom-wallenius-result"></a>`scipy.stats.nchypergeom_wallenius()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-nchypergeom-wallenius-result-cdf"></a>[`scipy.stats.nchypergeom_wallenius().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nchypergeom-wallenius-result-entropy"></a>[`scipy.stats.nchypergeom_wallenius().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nchypergeom-wallenius-result-expect"></a>[`scipy.stats.nchypergeom_wallenius().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nchypergeom-wallenius-result-interval"></a>[`scipy.stats.nchypergeom_wallenius().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-nchypergeom-wallenius-result-isf"></a>[`scipy.stats.nchypergeom_wallenius().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nchypergeom-wallenius-result-logcdf"></a>[`scipy.stats.nchypergeom_wallenius().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nchypergeom-wallenius-result-logpmf"></a>[`scipy.stats.nchypergeom_wallenius().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nchypergeom-wallenius-result-logsf"></a>[`scipy.stats.nchypergeom_wallenius().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nchypergeom-wallenius-result-mean"></a>[`scipy.stats.nchypergeom_wallenius().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nchypergeom-wallenius-result-median"></a>[`scipy.stats.nchypergeom_wallenius().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nchypergeom-wallenius-result-moment"></a>[`scipy.stats.nchypergeom_wallenius().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nchypergeom-wallenius-result-pmf"></a>[`scipy.stats.nchypergeom_wallenius().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nchypergeom-wallenius-result-ppf"></a>[`scipy.stats.nchypergeom_wallenius().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nchypergeom-wallenius-result-rvs"></a>[`scipy.stats.nchypergeom_wallenius().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nchypergeom-wallenius-result-sf"></a>[`scipy.stats.nchypergeom_wallenius().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nchypergeom-wallenius-result-stats"></a>[`scipy.stats.nchypergeom_wallenius().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nchypergeom-wallenius-result-std"></a>[`scipy.stats.nchypergeom_wallenius().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nchypergeom-wallenius-result-support"></a>[`scipy.stats.nchypergeom_wallenius().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nchypergeom-wallenius-result-var"></a>[`scipy.stats.nchypergeom_wallenius().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-nchypergeom-wallenius-result-a"></a>`scipy.stats.nchypergeom_wallenius().a`
- [ ] <a id="stats-nchypergeom-wallenius-result-args"></a>[`scipy.stats.nchypergeom_wallenius().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-nchypergeom-wallenius-result-b"></a>`scipy.stats.nchypergeom_wallenius().b`
- [ ] <a id="stats-nchypergeom-wallenius-result-dist"></a>[`scipy.stats.nchypergeom_wallenius().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-nchypergeom-wallenius-result-kwds"></a>[`scipy.stats.nchypergeom_wallenius().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-nchypergeom-wallenius-result-random-state"></a>[`scipy.stats.nchypergeom_wallenius().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-nchypergeom-wallenius-result-class-getitem"></a>[`scipy.stats.nchypergeom_wallenius().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-nchypergeom-wallenius-result-init"></a>[`scipy.stats.nchypergeom_wallenius().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
