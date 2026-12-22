# Callbacks, dispatch and protocols

[All topics](../README.md) · [Audit guide](../guide.md)

[Subclass hooks in scipy.integrate](#section-subclass-hooks-in-scipy-integrate) · [Subclass hooks in scipy.sparse.linalg](#section-subclass-hooks-in-scipy-sparse-linalg) · [Subclass hooks in scipy.stats.qmc](#section-subclass-hooks-in-scipy-stats-qmc) · [Subclass hooks in scipy.stats](#section-subclass-hooks-in-scipy-stats) · [Provider attributes in scipy.fft](#section-provider-attributes-in-scipy-fft) · [Provider attributes in scipy.integrate](#section-provider-attributes-in-scipy-integrate) · [Provider attributes in scipy.optimize](#section-provider-attributes-in-scipy-optimize) · [Provider attributes in scipy.sparse.linalg](#section-provider-attributes-in-scipy-sparse-linalg) · [Provider attributes in scipy.stats.sampling](#section-provider-attributes-in-scipy-stats-sampling) · [Provider attributes in scipy.stats.qmc](#section-provider-attributes-in-scipy-stats-qmc) · [Provider attributes in scipy.stats](#section-provider-attributes-in-scipy-stats)

<a id="section-subclass-hooks-in-scipy-integrate"></a>

## Subclass hooks in scipy.integrate

- [ ] <a id="integrate-odesolver-step-impl"></a>[`scipy.integrate.OdeSolver._step_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L230) · `_step_impl(self)`
- [ ] <a id="integrate-odesolver-dense-output-impl"></a>[`scipy.integrate.OdeSolver._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L233) · `_dense_output_impl(self)`
- [ ] <a id="integrate-denseoutput-call-impl"></a>[`scipy.integrate.DenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L285) · `_call_impl(self, t)` · Implementation spelling

<a id="section-subclass-hooks-in-scipy-sparse-linalg"></a>

## Subclass hooks in scipy.sparse.linalg

- [ ] <a id="sparse-linalg-linearoperator-matvec"></a>[`scipy.sparse.linalg.LinearOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L298) · `_matvec(self, x)`
- [ ] <a id="sparse-linalg-linearoperator-matmat"></a>[`scipy.sparse.linalg.LinearOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L278) · `_matmat(self, X, /)`
- [ ] <a id="sparse-linalg-linearoperator-rmatvec"></a>[`scipy.sparse.linalg.LinearOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L424) · `_rmatvec(self, x)`
- [ ] <a id="sparse-linalg-linearoperator-rmatmat"></a>[`scipy.sparse.linalg.LinearOperator._rmatmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L521) · `_rmatmat(self, X, /)` · Implementation spelling
- [ ] <a id="sparse-linalg-linearoperator-adjoint"></a>[`scipy.sparse.linalg.LinearOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L849) · `_adjoint(self)`
- [ ] <a id="sparse-linalg-linearoperator-transpose"></a>[`scipy.sparse.linalg.LinearOperator._transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L854) · `_transpose(self)` · Implementation spelling
- [ ] <a id="sparse-linalg-linearoperator-init-dtype"></a>[`scipy.sparse.linalg.LinearOperator._init_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L257) · `_init_dtype(self)` · Implementation spelling

<a id="section-subclass-hooks-in-scipy-stats-qmc"></a>

## Subclass hooks in scipy.stats.qmc

- [ ] <a id="stats-qmc-qmcengine-random"></a>[`scipy.stats.qmc.QMCEngine._random`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_qmc.py#L968) · `_random(self, n: IntNumber = 1, *, workers: IntNumber = 1) -> numpy.ndarray`

<a id="section-subclass-hooks-in-scipy-stats"></a>

## Subclass hooks in scipy.stats

- [ ] <a id="stats-rv-continuous-argcheck"></a>[`scipy.stats.rv_continuous._argcheck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1006) · `_argcheck(self, *args)`
- [ ] <a id="stats-rv-continuous-get-support"></a>[`scipy.stats.rv_continuous._get_support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1018) · `_get_support(self, *args, **kwargs)`
- [ ] <a id="stats-rv-continuous-pdf"></a>[`scipy.stats.rv_continuous._pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2013) · `_pdf(self, x, *args)`
- [ ] <a id="stats-rv-continuous-logpdf"></a>[`scipy.stats.rv_continuous._logpdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2017) · `_logpdf(self, x, *args)`
- [ ] <a id="stats-rv-continuous-cdf"></a>[`scipy.stats.rv_continuous._cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2032) · `_cdf(self, x, *args)`
- [ ] <a id="stats-rv-continuous-logcdf"></a>[`scipy.stats.rv_continuous._logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2035) · `_logcdf(self, x, *args)`
- [ ] <a id="stats-rv-continuous-sf"></a>[`scipy.stats.rv_continuous._sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1065) · `_sf(self, x, *args)`
- [ ] <a id="stats-rv-continuous-logsf"></a>[`scipy.stats.rv_continuous._logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2043) · `_logsf(self, x, *args)`
- [ ] <a id="stats-rv-continuous-ppf"></a>[`scipy.stats.rv_continuous._ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1072) · `_ppf(self, q, *args)`
- [ ] <a id="stats-rv-continuous-isf"></a>[`scipy.stats.rv_continuous._isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1075) · `_isf(self, q, *args)`
- [ ] <a id="stats-rv-continuous-rvs"></a>[`scipy.stats.rv_continuous._rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1050) · `_rvs(self, *args, size=None, random_state=None)`
- [ ] <a id="stats-rv-continuous-stats"></a>[`scipy.stats.rv_continuous._stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L920) · `_stats(self, *args, **kwds)`
- [ ] <a id="stats-rv-continuous-munp"></a>[`scipy.stats.rv_continuous._munp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L926) · `_munp(self, n, *args)`
- [ ] <a id="stats-rv-continuous-entropy"></a>[`scipy.stats.rv_continuous._entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L2897) · `_entropy(self, *args)`
- [ ] <a id="stats-rv-discrete-argcheck"></a>[`scipy.stats.rv_discrete._argcheck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1006) · `_argcheck(self, *args)`
- [ ] <a id="stats-rv-discrete-get-support"></a>[`scipy.stats.rv_discrete._get_support`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1018) · `_get_support(self, *args, **kwargs)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-pmf"></a>[`scipy.stats.rv_discrete._pmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3441) · `_pmf(self, k, *args)`
- [ ] <a id="stats-rv-discrete-logpmf"></a>[`scipy.stats.rv_discrete._logpmf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3444) · `_logpmf(self, k, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-cdf"></a>[`scipy.stats.rv_discrete._cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3468) · `_cdf(self, x, *args)`
- [ ] <a id="stats-rv-discrete-logcdf"></a>[`scipy.stats.rv_discrete._logcdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1061) · `_logcdf(self, x, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-sf"></a>[`scipy.stats.rv_discrete._sf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1065) · `_sf(self, x, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-logsf"></a>[`scipy.stats.rv_discrete._logsf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1068) · `_logsf(self, x, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-ppf"></a>[`scipy.stats.rv_discrete._ppf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1072) · `_ppf(self, q, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-isf"></a>[`scipy.stats.rv_discrete._isf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1075) · `_isf(self, q, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-rvs"></a>[`scipy.stats.rv_discrete._rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L1050) · `_rvs(self, *args, size=None, random_state=None)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-stats"></a>[`scipy.stats.rv_discrete._stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L920) · `_stats(self, *args, **kwds)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-munp"></a>[`scipy.stats.rv_discrete._munp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L926) · `_munp(self, n, *args)` · Implementation spelling
- [ ] <a id="stats-rv-discrete-entropy"></a>[`scipy.stats.rv_discrete._entropy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distn_infrastructure.py#L3849) · `_entropy(self, *args)` · Implementation spelling

<a id="section-provider-attributes-in-scipy-fft"></a>

## Provider attributes in scipy.fft

- [ ] <a id="fft-set-backend-backend-ua-domain"></a>[`scipy.fft.set_backend(backend.__ua_domain__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L139) · `numpy.scipy.fft`
- [ ] <a id="fft-set-backend-backend-ua-function"></a>[`scipy.fft.set_backend(backend.__ua_function__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L139) · `(method, args, kwargs)`
- [ ] <a id="fft-set-backend-backend-ua-convert"></a>[`scipy.fft.set_backend(backend.__ua_convert__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L139) · `(dispatchables, coerce)`
- [ ] <a id="fft-register-backend-backend-ua-domain"></a>[`scipy.fft.register_backend(backend.__ua_domain__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L98) · `numpy.scipy.fft`
- [ ] <a id="fft-register-backend-backend-ua-function"></a>[`scipy.fft.register_backend(backend.__ua_function__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L98) · `(method, args, kwargs)`
- [ ] <a id="fft-register-backend-backend-ua-convert"></a>[`scipy.fft.register_backend(backend.__ua_convert__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L98) · `(dispatchables, coerce)`
- [ ] <a id="fft-set-global-backend-backend-ua-domain"></a>[`scipy.fft.set_global_backend(backend.__ua_domain__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L53) · `numpy.scipy.fft`
- [ ] <a id="fft-set-global-backend-backend-ua-function"></a>[`scipy.fft.set_global_backend(backend.__ua_function__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L53) · `(method, args, kwargs)`
- [ ] <a id="fft-set-global-backend-backend-ua-convert"></a>[`scipy.fft.set_global_backend(backend.__ua_convert__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L53) · `(dispatchables, coerce)`
- [ ] <a id="fft-skip-backend-backend-ua-domain"></a>[`scipy.fft.skip_backend(backend.__ua_domain__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L177) · `numpy.scipy.fft`

<a id="section-provider-attributes-in-scipy-integrate"></a>

## Provider attributes in scipy.integrate

- [ ] <a id="integrate-solve-ivp-events-terminal"></a>[`scipy.integrate.solve_ivp(events.terminal)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L161)
- [ ] <a id="integrate-solve-ivp-events-direction"></a>[`scipy.integrate.solve_ivp(events.direction)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L161)

<a id="section-provider-attributes-in-scipy-optimize"></a>

## Provider attributes in scipy.optimize

- [ ] <a id="optimize-minimize-constraints-type"></a>[`scipy.optimize.minimize(constraints[].type)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L54)
- [ ] <a id="optimize-minimize-constraints-fun"></a>[`scipy.optimize.minimize(constraints[].fun)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L54)
- [ ] <a id="optimize-minimize-constraints-jac"></a>[`scipy.optimize.minimize(constraints[].jac)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L54)
- [ ] <a id="optimize-minimize-constraints-args"></a>[`scipy.optimize.minimize(constraints[].args)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L54)
- [ ] <a id="optimize-basinhopping-take-step-stepsize"></a>[`scipy.optimize.basinhopping(take_step.stepsize)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L351)

<a id="section-provider-attributes-in-scipy-sparse-linalg"></a>

## Provider attributes in scipy.sparse.linalg

- [ ] <a id="sparse-linalg-aslinearoperator-a-shape"></a>[`scipy.sparse.linalg.aslinearoperator(A.shape)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166)
- [ ] <a id="sparse-linalg-aslinearoperator-a-matvec"></a>[`scipy.sparse.linalg.aslinearoperator(A.matvec)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166)
- [ ] <a id="sparse-linalg-aslinearoperator-a-rmatvec"></a>[`scipy.sparse.linalg.aslinearoperator(A.rmatvec)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166) · Implementation spelling
- [ ] <a id="sparse-linalg-aslinearoperator-a-rmatmat"></a>[`scipy.sparse.linalg.aslinearoperator(A.rmatmat)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166) · Implementation spelling
- [ ] <a id="sparse-linalg-aslinearoperator-a-dtype"></a>[`scipy.sparse.linalg.aslinearoperator(A.dtype)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166)

<a id="section-provider-attributes-in-scipy-stats-sampling"></a>

## Provider attributes in scipy.stats.sampling

- [ ] <a id="stats-sampling-numericalinversehermite-dist-cdf"></a>[`scipy.stats.sampling.NumericalInverseHermite(dist.cdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1742)
- [ ] <a id="stats-sampling-numericalinversehermite-dist-pdf"></a>[`scipy.stats.sampling.NumericalInverseHermite(dist.pdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1742)
- [ ] <a id="stats-sampling-numericalinversehermite-dist-dpdf"></a>[`scipy.stats.sampling.NumericalInverseHermite(dist.dpdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1742)
- [ ] <a id="stats-sampling-numericalinversehermite-dist-support"></a>[`scipy.stats.sampling.NumericalInverseHermite(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1742)
- [ ] <a id="stats-sampling-numericalinversepolynomial-dist-pdf"></a>[`scipy.stats.sampling.NumericalInversePolynomial(dist.pdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1216)
- [ ] <a id="stats-sampling-numericalinversepolynomial-dist-logpdf"></a>[`scipy.stats.sampling.NumericalInversePolynomial(dist.logpdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1216)
- [ ] <a id="stats-sampling-numericalinversepolynomial-dist-cdf"></a>[`scipy.stats.sampling.NumericalInversePolynomial(dist.cdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1216)
- [ ] <a id="stats-sampling-numericalinversepolynomial-dist-support"></a>[`scipy.stats.sampling.NumericalInversePolynomial(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1216)
- [ ] <a id="stats-sampling-transformeddensityrejection-dist-pdf"></a>[`scipy.stats.sampling.TransformedDensityRejection(dist.pdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L693)
- [ ] <a id="stats-sampling-transformeddensityrejection-dist-dpdf"></a>[`scipy.stats.sampling.TransformedDensityRejection(dist.dpdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L693)
- [ ] <a id="stats-sampling-transformeddensityrejection-dist-support"></a>[`scipy.stats.sampling.TransformedDensityRejection(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L693)
- [ ] <a id="stats-sampling-simpleratiouniforms-dist-pdf"></a>[`scipy.stats.sampling.SimpleRatioUniforms(dist.pdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1030)
- [ ] <a id="stats-sampling-simpleratiouniforms-dist-support"></a>[`scipy.stats.sampling.SimpleRatioUniforms(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L1030)
- [ ] <a id="stats-sampling-discretealiasurn-dist-pmf"></a>[`scipy.stats.sampling.DiscreteAliasUrn(dist.pmf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L2235)
- [ ] <a id="stats-sampling-discretealiasurn-dist-support"></a>[`scipy.stats.sampling.DiscreteAliasUrn(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L2235)
- [ ] <a id="stats-sampling-discreteguidetable-dist-pmf"></a>[`scipy.stats.sampling.DiscreteGuideTable(dist.pmf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L2477)
- [ ] <a id="stats-sampling-discreteguidetable-dist-support"></a>[`scipy.stats.sampling.DiscreteGuideTable(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_unuran/unuran_wrapper.pyx#L2477)

<a id="section-provider-attributes-in-scipy-stats-qmc"></a>

## Provider attributes in scipy.stats.qmc

- [ ] <a id="stats-qmc-multinomialqmc-engine-random"></a>[`scipy.stats.qmc.MultinomialQMC(engine.random)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_qmc.py#L2484)
- [ ] <a id="stats-qmc-multivariatenormalqmc-engine-random"></a>[`scipy.stats.qmc.MultivariateNormalQMC(engine.random)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_qmc.py#L2310)

<a id="section-provider-attributes-in-scipy-stats"></a>

## Provider attributes in scipy.stats

- [ ] <a id="stats-make-distribution-dist-make-distribution-version"></a>[`scipy.stats.make_distribution(dist.__make_distribution_version__)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-parameters"></a>[`scipy.stats.make_distribution(dist.parameters)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-support"></a>[`scipy.stats.make_distribution(dist.support)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-parameters-endpoints"></a>[`scipy.stats.make_distribution(dist.parameters.endpoints)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-parameters-inclusive"></a>[`scipy.stats.make_distribution(dist.parameters.inclusive)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-parameters-typical"></a>[`scipy.stats.make_distribution(dist.parameters.typical)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-support-endpoints"></a>[`scipy.stats.make_distribution(dist.support.endpoints)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-support-inclusive"></a>[`scipy.stats.make_distribution(dist.support.inclusive)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-support-typical"></a>[`scipy.stats.make_distribution(dist.support.typical)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850)
- [ ] <a id="stats-make-distribution-dist-ccdf"></a>[`scipy.stats.make_distribution(dist.ccdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-ccdf2"></a>[`scipy.stats.make_distribution(dist.ccdf2)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270) · Implementation spelling
- [ ] <a id="stats-make-distribution-dist-cdf"></a>[`scipy.stats.make_distribution(dist.cdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-cdf2"></a>[`scipy.stats.make_distribution(dist.cdf2)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270) · Implementation spelling
- [ ] <a id="stats-make-distribution-dist-entropy"></a>[`scipy.stats.make_distribution(dist.entropy)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-iccdf"></a>[`scipy.stats.make_distribution(dist.iccdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-icdf"></a>[`scipy.stats.make_distribution(dist.icdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-ilogccdf"></a>[`scipy.stats.make_distribution(dist.ilogccdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-ilogcdf"></a>[`scipy.stats.make_distribution(dist.ilogcdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-lmoment"></a>[`scipy.stats.make_distribution(dist.lmoment)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-logccdf"></a>[`scipy.stats.make_distribution(dist.logccdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-logccdf2"></a>[`scipy.stats.make_distribution(dist.logccdf2)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270) · Implementation spelling
- [ ] <a id="stats-make-distribution-dist-logcdf"></a>[`scipy.stats.make_distribution(dist.logcdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-logcdf2"></a>[`scipy.stats.make_distribution(dist.logcdf2)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270) · Implementation spelling
- [ ] <a id="stats-make-distribution-dist-logentropy"></a>[`scipy.stats.make_distribution(dist.logentropy)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-logpdf"></a>[`scipy.stats.make_distribution(dist.logpdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-median"></a>[`scipy.stats.make_distribution(dist.median)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-mode"></a>[`scipy.stats.make_distribution(dist.mode)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-moment"></a>[`scipy.stats.make_distribution(dist.moment)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4283)
- [ ] <a id="stats-make-distribution-dist-pdf"></a>[`scipy.stats.make_distribution(dist.pdf)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
- [ ] <a id="stats-make-distribution-dist-sample"></a>[`scipy.stats.make_distribution(dist.sample)`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4270)
