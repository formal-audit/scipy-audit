# `scipy.stats.levy_stable`

[All topics](../README.md) · [`scipy.stats.levy_stable`](../reference/stats.md#stats-levy-stable) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) · [Audit guide](../guide.md)

[Object index](../objects/README.md) · [Distributions](README.md)

Bind parameters with `scipy.stats.levy_stable(alpha, beta, loc=0, scale=1)`. Check parameter domains, support endpoints and broadcast shape. Compare the generator with the frozen object at the same parameters.

[Documented members](#section-documented-members) · [Methods](#section-methods) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods) · [Frozen distribution](#section-frozen-distribution)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="stats-levy-stable-rvs"></a>[`scipy.stats.levy_stable.rvs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-levy-stable-pdf"></a>[`scipy.stats.levy_stable.pdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-levy-stable-logpdf"></a>[`scipy.stats.levy_stable.logpdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-levy-stable-cdf"></a>[`scipy.stats.levy_stable.cdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-levy-stable-logcdf"></a>[`scipy.stats.levy_stable.logcdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-levy-stable-sf"></a>[`scipy.stats.levy_stable.sf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-levy-stable-logsf"></a>[`scipy.stats.levy_stable.logsf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-levy-stable-ppf"></a>[`scipy.stats.levy_stable.ppf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-levy-stable-isf"></a>[`scipy.stats.levy_stable.isf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-levy-stable-moment"></a>[`scipy.stats.levy_stable.moment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-levy-stable-stats"></a>[`scipy.stats.levy_stable.stats`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-levy-stable-entropy"></a>[`scipy.stats.levy_stable.entropy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-levy-stable-fit"></a>[`scipy.stats.levy_stable.fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Evaluate the objective at the estimate and verify fixed parameters and support constraints.
- [ ] <a id="stats-levy-stable-expect"></a>[`scipy.stats.levy_stable.expect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-levy-stable-median"></a>[`scipy.stats.levy_stable.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-levy-stable-mean"></a>[`scipy.stats.levy_stable.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-levy-stable-var"></a>[`scipy.stats.levy_stable.var`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare with the second centered moment and check divergence at the existence boundary.
- [ ] <a id="stats-levy-stable-std"></a>[`scipy.stats.levy_stable.std`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-levy-stable-interval"></a>[`scipy.stats.levy_stable.interval`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.levy_stable.html#scipy.stats.levy_stable) Check coverage and equal-tail probabilities, allowing for jumps at the limits.

<a id="section-methods"></a>

## Methods

- [ ] <a id="stats-levy-stable-fit-loc-scale"></a>[`scipy.stats.levy_stable.fit_loc_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2864) Check recovered location and scale against the first moments when they exist.
- [ ] <a id="stats-levy-stable-freeze"></a>[`scipy.stats.levy_stable.freeze`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L893) Compare the bound methods with direct calls and inspect stored parameters.
- [ ] <a id="stats-levy-stable-generic-moment"></a>[`scipy.stats.levy_stable.generic_moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1952)
- [ ] <a id="stats-levy-stable-nnlf"></a>[`scipy.stats.levy_stable.nnlf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1556)
- [ ] <a id="stats-levy-stable-support"></a>[`scipy.stats.levy_stable.support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1521) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-levy-stable-vecentropy"></a>[`scipy.stats.levy_stable.vecentropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1947)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="stats-levy-stable-a"></a>[`scipy.stats.levy_stable.a`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1895)
- [ ] <a id="stats-levy-stable-b"></a>[`scipy.stats.levy_stable.b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1896)
- [ ] <a id="stats-levy-stable-badvalue"></a>[`scipy.stats.levy_stable.badvalue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1893)
- [ ] <a id="stats-levy-stable-cdf-default-method"></a>[`scipy.stats.levy_stable.cdf_default_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L817)
- [ ] <a id="stats-levy-stable-moment-type"></a>[`scipy.stats.levy_stable.moment_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1902)
- [ ] <a id="stats-levy-stable-name"></a>[`scipy.stats.levy_stable.name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1894)
- [ ] <a id="stats-levy-stable-numargs"></a>[`scipy.stats.levy_stable.numargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L832)
- [ ] <a id="stats-levy-stable-parameterization"></a>[`scipy.stats.levy_stable.parameterization`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L815)
- [ ] <a id="stats-levy-stable-pdf-default-method"></a>[`scipy.stats.levy_stable.pdf_default_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L816)
- [ ] <a id="stats-levy-stable-pdf-fft-grid-spacing"></a>[`scipy.stats.levy_stable.pdf_fft_grid_spacing`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L822)
- [ ] <a id="stats-levy-stable-pdf-fft-interpolation-degree"></a>[`scipy.stats.levy_stable.pdf_fft_interpolation_degree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L825)
- [ ] <a id="stats-levy-stable-pdf-fft-interpolation-level"></a>[`scipy.stats.levy_stable.pdf_fft_interpolation_level`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L824)
- [ ] <a id="stats-levy-stable-pdf-fft-min-points-threshold"></a>[`scipy.stats.levy_stable.pdf_fft_min_points_threshold`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L821)
- [ ] <a id="stats-levy-stable-pdf-fft-n-points-two-power"></a>[`scipy.stats.levy_stable.pdf_fft_n_points_two_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L823)
- [ ] <a id="stats-levy-stable-piecewise-alpha-tol-near-one"></a>[`scipy.stats.levy_stable.piecewise_alpha_tol_near_one`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L820)
- [ ] <a id="stats-levy-stable-piecewise-x-tol-near-zeta"></a>[`scipy.stats.levy_stable.piecewise_x_tol_near_zeta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L819)
- [ ] <a id="stats-levy-stable-quad-eps"></a>[`scipy.stats.levy_stable.quad_eps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L818)
- [ ] <a id="stats-levy-stable-random-state"></a>[`scipy.stats.levy_stable.random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L698) Check ownership of a supplied generator and state advancement across calls.
- [ ] <a id="stats-levy-stable-shapes"></a>[`scipy.stats.levy_stable.shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1903)
- [ ] <a id="stats-levy-stable-xtol"></a>[`scipy.stats.levy_stable.xtol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1901)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="stats-levy-stable-call"></a>[`scipy.stats.levy_stable.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L827)
- [ ] <a id="stats-levy-stable-getstate"></a>[`scipy.stats.levy_stable.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1927)
- [ ] <a id="stats-levy-stable-init"></a>[`scipy.stats.levy_stable.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1877)
- [ ] <a id="stats-levy-stable-setstate"></a>[`scipy.stats.levy_stable.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L715)

<a id="section-frozen-distribution"></a>

## Frozen distribution

- [ ] <a id="stats-levy-stable-result"></a>`scipy.stats.levy_stable()` Compare binding, stored arguments and random state with direct calls.

### Methods

- [ ] <a id="stats-levy-stable-result-cdf"></a>[`scipy.stats.levy_stable().cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L530) Check monotonicity, support endpoints and inclusion of mass at the evaluation point.
- [ ] <a id="stats-levy-stable-result-entropy"></a>[`scipy.stats.levy_stable().entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L573) Evaluate the expected negative log density or mass with the correct reference measure.
- [ ] <a id="stats-levy-stable-result-expect"></a>[`scipy.stats.levy_stable().expect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L579) Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.
- [ ] <a id="stats-levy-stable-result-interval"></a>[`scipy.stats.levy_stable().interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L576) Check coverage and equal-tail probabilities, allowing for jumps at the limits.
- [ ] <a id="stats-levy-stable-result-isf"></a>[`scipy.stats.levy_stable().isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L539) Check upper-tail inversion, rounding at jumps and endpoint conventions.
- [ ] <a id="stats-levy-stable-result-logcdf"></a>[`scipy.stats.levy_stable().logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L533) Compare in log space near the lower tail, including zero probability.
- [ ] <a id="stats-levy-stable-result-logpdf"></a>[`scipy.stats.levy_stable().logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L609) Compare with the density on the overlap and a direct log expression in the tails.
- [ ] <a id="stats-levy-stable-result-logsf"></a>[`scipy.stats.levy_stable().logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L550) Check tail accuracy when the ordinary survival probability underflows.
- [ ] <a id="stats-levy-stable-result-mean"></a>[`scipy.stats.levy_stable().mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L561) Compare with a direct expectation and test parameters near moment boundaries.
- [ ] <a id="stats-levy-stable-result-median"></a>[`scipy.stats.levy_stable().median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L558) Check the quantile convention at half probability, including ties or plateaus.
- [ ] <a id="stats-levy-stable-result-moment"></a>[`scipy.stats.levy_stable().moment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L570) Compare low orders against direct expectations and check the centering convention.
- [ ] <a id="stats-levy-stable-result-pdf"></a>[`scipy.stats.levy_stable().pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L606) Check density normalization, scaling and values on and beyond the support.
- [ ] <a id="stats-levy-stable-result-ppf"></a>[`scipy.stats.levy_stable().ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L536) Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.
- [ ] <a id="stats-levy-stable-result-rvs"></a>[`scipy.stats.levy_stable().rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L542) Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.
- [ ] <a id="stats-levy-stable-result-sf"></a>[`scipy.stats.levy_stable().sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L547) Compare the upper tail with direct integration or summation and check strict inequalities.
- [ ] <a id="stats-levy-stable-result-stats"></a>[`scipy.stats.levy_stable().stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L553) Check selected moments, return order and undefined or divergent moments.
- [ ] <a id="stats-levy-stable-result-std"></a>[`scipy.stats.levy_stable().std`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L567) Compare with the square root of the variance and verify scaling.
- [ ] <a id="stats-levy-stable-result-support"></a>[`scipy.stats.levy_stable().support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L591) Trace parameter-dependent endpoints and the effects of location and scale.
- [ ] <a id="stats-levy-stable-result-var"></a>[`scipy.stats.levy_stable().var`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L564) Compare with the second centered moment and check divergence at the existence boundary.

### Attributes and properties

- [ ] <a id="stats-levy-stable-result-a"></a>`scipy.stats.levy_stable().a`
- [ ] <a id="stats-levy-stable-result-args"></a>[`scipy.stats.levy_stable().args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L513)
- [ ] <a id="stats-levy-stable-result-b"></a>`scipy.stats.levy_stable().b`
- [ ] <a id="stats-levy-stable-result-dist"></a>[`scipy.stats.levy_stable().dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L517)
- [ ] <a id="stats-levy-stable-result-kwds"></a>[`scipy.stats.levy_stable().kwds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L514)
- [ ] <a id="stats-levy-stable-result-parameterization"></a>[`scipy.stats.levy_stable().parameterization`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1242)
- [ ] <a id="stats-levy-stable-result-random-state"></a>[`scipy.stats.levy_stable().random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L523) Check ownership of a supplied generator and state advancement across calls.

### Special methods

- [ ] <a id="stats-levy-stable-result-class-getitem"></a>[`scipy.stats.levy_stable().__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L510)
- [ ] <a id="stats-levy-stable-result-init"></a>[`scipy.stats.levy_stable().__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L512)
