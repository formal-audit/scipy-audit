# `scipy.stats.nchypergeom_fisher`

[All topics](../README.md) · [`scipy.stats.nchypergeom_fisher`](../reference/stats.md#stats-nchypergeom-fisher) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.nchypergeom_fisher(M, n, N, odds, loc=0)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-nchypergeom-fisher-rvs"></a>[`scipy.stats.nchypergeom_fisher.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nchypergeom-fisher-pmf"></a>[`scipy.stats.nchypergeom_fisher.pmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nchypergeom-fisher-logpmf"></a>[`scipy.stats.nchypergeom_fisher.logpmf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nchypergeom-fisher-cdf"></a>[`scipy.stats.nchypergeom_fisher.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nchypergeom-fisher-logcdf"></a>[`scipy.stats.nchypergeom_fisher.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nchypergeom-fisher-sf"></a>[`scipy.stats.nchypergeom_fisher.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nchypergeom-fisher-logsf"></a>[`scipy.stats.nchypergeom_fisher.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nchypergeom-fisher-ppf"></a>[`scipy.stats.nchypergeom_fisher.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nchypergeom-fisher-isf"></a>[`scipy.stats.nchypergeom_fisher.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nchypergeom-fisher-stats"></a>[`scipy.stats.nchypergeom_fisher.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nchypergeom-fisher-entropy"></a>[`scipy.stats.nchypergeom_fisher.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nchypergeom-fisher-expect"></a>[`scipy.stats.nchypergeom_fisher.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nchypergeom-fisher-median"></a>[`scipy.stats.nchypergeom_fisher.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nchypergeom-fisher-mean"></a>[`scipy.stats.nchypergeom_fisher.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nchypergeom-fisher-var"></a>[`scipy.stats.nchypergeom_fisher.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-nchypergeom-fisher-std"></a>[`scipy.stats.nchypergeom_fisher.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nchypergeom-fisher-interval"></a>[`scipy.stats.nchypergeom_fisher.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.nchypergeom_fisher.html#scipy.stats.nchypergeom_fisher) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-nchypergeom-fisher-freeze"></a>[`scipy.stats.nchypergeom_fisher.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-nchypergeom-fisher-generic-moment"></a>[`scipy.stats.nchypergeom_fisher.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3384)
- [ ] <a id="stats-nchypergeom-fisher-moment"></a>[`scipy.stats.nchypergeom_fisher.moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3972) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nchypergeom-fisher-nnlf"></a>[`scipy.stats.nchypergeom_fisher.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-nchypergeom-fisher-support"></a>[`scipy.stats.nchypergeom_fisher.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3981) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nchypergeom-fisher-vecentropy"></a>[`scipy.stats.nchypergeom_fisher.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3375)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-nchypergeom-fisher-a"></a>[`scipy.stats.nchypergeom_fisher.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3348)
- [ ] <a id="stats-nchypergeom-fisher-b"></a>[`scipy.stats.nchypergeom_fisher.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3349)
- [ ] <a id="stats-nchypergeom-fisher-badvalue"></a>[`scipy.stats.nchypergeom_fisher.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3347)
- [ ] <a id="stats-nchypergeom-fisher-dist"></a>[`scipy.stats.nchypergeom_fisher.dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L2010)
- [ ] <a id="stats-nchypergeom-fisher-inc"></a>[`scipy.stats.nchypergeom_fisher.inc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3351)
- [ ] <a id="stats-nchypergeom-fisher-moment-tol"></a>[`scipy.stats.nchypergeom_fisher.moment_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3350)
- [ ] <a id="stats-nchypergeom-fisher-name"></a>[`scipy.stats.nchypergeom_fisher.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3397)
- [ ] <a id="stats-nchypergeom-fisher-numargs"></a>[`scipy.stats.nchypergeom_fisher.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-nchypergeom-fisher-random-state"></a>[`scipy.stats.nchypergeom_fisher.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-nchypergeom-fisher-rvs-name"></a>[`scipy.stats.nchypergeom_fisher.rvs_name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_discrete_distns.py#L2009)
- [ ] <a id="stats-nchypergeom-fisher-shapes"></a>[`scipy.stats.nchypergeom_fisher.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3352)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-nchypergeom-fisher-call"></a>[`scipy.stats.nchypergeom_fisher.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L913)
- [ ] <a id="stats-nchypergeom-fisher-getstate"></a>[`scipy.stats.nchypergeom_fisher.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3364)
- [ ] <a id="stats-nchypergeom-fisher-init"></a>[`scipy.stats.nchypergeom_fisher.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3333)
- [ ] <a id="stats-nchypergeom-fisher-new"></a>[`scipy.stats.nchypergeom_fisher.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3322)
- [ ] <a id="stats-nchypergeom-fisher-setstate"></a>[`scipy.stats.nchypergeom_fisher.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-nchypergeom-fisher-result"></a>`scipy.stats.nchypergeom_fisher()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-nchypergeom-fisher-result-cdf"></a>[`scipy.stats.nchypergeom_fisher().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-nchypergeom-fisher-result-entropy"></a>[`scipy.stats.nchypergeom_fisher().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-nchypergeom-fisher-result-expect"></a>[`scipy.stats.nchypergeom_fisher().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-nchypergeom-fisher-result-interval"></a>[`scipy.stats.nchypergeom_fisher().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-nchypergeom-fisher-result-isf"></a>[`scipy.stats.nchypergeom_fisher().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-nchypergeom-fisher-result-logcdf"></a>[`scipy.stats.nchypergeom_fisher().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-nchypergeom-fisher-result-logpmf"></a>[`scipy.stats.nchypergeom_fisher().logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L600) Check impossible outcomes and compare with a direct log probability.
- [ ] <a id="stats-nchypergeom-fisher-result-logsf"></a>[`scipy.stats.nchypergeom_fisher().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-nchypergeom-fisher-result-mean"></a>[`scipy.stats.nchypergeom_fisher().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-nchypergeom-fisher-result-median"></a>[`scipy.stats.nchypergeom_fisher().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-nchypergeom-fisher-result-moment"></a>[`scipy.stats.nchypergeom_fisher().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-nchypergeom-fisher-result-pmf"></a>[`scipy.stats.nchypergeom_fisher().pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L597) Sum over the support and probe points outside the admissible lattice.
- [ ] <a id="stats-nchypergeom-fisher-result-ppf"></a>[`scipy.stats.nchypergeom_fisher().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-nchypergeom-fisher-result-rvs"></a>[`scipy.stats.nchypergeom_fisher().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-nchypergeom-fisher-result-sf"></a>[`scipy.stats.nchypergeom_fisher().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-nchypergeom-fisher-result-stats"></a>[`scipy.stats.nchypergeom_fisher().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-nchypergeom-fisher-result-std"></a>[`scipy.stats.nchypergeom_fisher().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-nchypergeom-fisher-result-support"></a>[`scipy.stats.nchypergeom_fisher().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-nchypergeom-fisher-result-var"></a>[`scipy.stats.nchypergeom_fisher().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-nchypergeom-fisher-result-a"></a>`scipy.stats.nchypergeom_fisher().a`
- [ ] <a id="stats-nchypergeom-fisher-result-args"></a>[`scipy.stats.nchypergeom_fisher().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-nchypergeom-fisher-result-b"></a>`scipy.stats.nchypergeom_fisher().b`
- [ ] <a id="stats-nchypergeom-fisher-result-dist"></a>[`scipy.stats.nchypergeom_fisher().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-nchypergeom-fisher-result-kwds"></a>[`scipy.stats.nchypergeom_fisher().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-nchypergeom-fisher-result-random-state"></a>[`scipy.stats.nchypergeom_fisher().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-nchypergeom-fisher-result-class-getitem"></a>[`scipy.stats.nchypergeom_fisher().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-nchypergeom-fisher-result-init"></a>[`scipy.stats.nchypergeom_fisher().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
