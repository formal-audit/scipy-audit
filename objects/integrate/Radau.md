# `scipy.integrate.Radau`

[All topics](../../README.md) · [`scipy.integrate.Radau`](../../reference/integrate.md#integrate-radau) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.Radau.html#scipy.integrate.Radau) · [Audit guide](../../guide.md)

[Object index](../README.md)

Verify Jacobian reuse and convergence on a stiff linear system with dense and sparse Jacobians.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="integrate-radau-n"></a>[`scipy.integrate.Radau.n`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L165)
- [ ] <a id="integrate-radau-status"></a>[`scipy.integrate.Radau.status`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L166)
- [ ] <a id="integrate-radau-t-bound"></a>[`scipy.integrate.Radau.t_bound`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L140)
- [ ] <a id="integrate-radau-direction"></a>[`scipy.integrate.Radau.direction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L164)
- [ ] <a id="integrate-radau-t"></a>[`scipy.integrate.Radau.t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L531)
- [ ] <a id="integrate-radau-y"></a>[`scipy.integrate.Radau.y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L532)
- [ ] <a id="integrate-radau-t-old"></a>[`scipy.integrate.Radau.t_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L542)
- [ ] <a id="integrate-radau-step-size"></a>[`scipy.integrate.Radau.step_size`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.Radau.step_size.html#scipy.integrate.Radau.step_size)
- [ ] <a id="integrate-radau-nfev"></a>[`scipy.integrate.Radau.nfev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L157)
- [ ] <a id="integrate-radau-njev"></a>[`scipy.integrate.Radau.njev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L364)
- [ ] <a id="integrate-radau-nlu"></a>[`scipy.integrate.Radau.nlu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L322)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="integrate-radau-dense-output"></a>[`scipy.integrate.Radau.dense_output`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.Radau.dense_output.html#scipy.integrate.Radau.dense_output) [Results](../../interfaces/results/integrate.md#integrate-radau-dense-output-result-q)
- [ ] <a id="integrate-radau-step"></a>[`scipy.integrate.Radau.step`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.Radau.step.html#scipy.integrate.Radau.step)
- [ ] <a id="integrate-radau-too-small-step"></a>[`scipy.integrate.Radau.TOO_SMALL_STEP`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.Radau.TOO_SMALL_STEP.html#scipy.integrate.Radau.TOO_SMALL_STEP)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="integrate-radau-atol"></a>`scipy.integrate.Radau.atol`
- [ ] <a id="integrate-radau-current-jac"></a>[`scipy.integrate.Radau.current_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L344)
- [ ] <a id="integrate-radau-error-norm-old"></a>[`scipy.integrate.Radau.error_norm_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L313)
- [ ] <a id="integrate-radau-f"></a>[`scipy.integrate.Radau.f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L303)
- [ ] <a id="integrate-radau-fun"></a>[`scipy.integrate.Radau.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L156)
- [ ] <a id="integrate-radau-fun-single"></a>[`scipy.integrate.Radau.fun_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L144)
- [ ] <a id="integrate-radau-fun-vectorized"></a>[`scipy.integrate.Radau.fun_vectorized`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L150)
- [ ] <a id="integrate-radau-h-abs"></a>[`scipy.integrate.Radau.h_abs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L307)
- [ ] <a id="integrate-radau-h-abs-old"></a>[`scipy.integrate.Radau.h_abs_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L312)
- [ ] <a id="integrate-radau-i"></a>[`scipy.integrate.Radau.I`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L342)
- [ ] <a id="integrate-radau-j"></a>[`scipy.integrate.Radau.J`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L540)
- [ ] <a id="integrate-radau-jac"></a>`scipy.integrate.Radau.jac`
- [ ] <a id="integrate-radau-jac-factor"></a>[`scipy.integrate.Radau.jac_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L318)
- [ ] <a id="integrate-radau-lu"></a>[`scipy.integrate.Radau.lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L321)
- [ ] <a id="integrate-radau-lu-complex"></a>[`scipy.integrate.Radau.LU_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L346)
- [ ] <a id="integrate-radau-lu-real"></a>[`scipy.integrate.Radau.LU_real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L345)
- [ ] <a id="integrate-radau-max-step"></a>[`scipy.integrate.Radau.max_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L301)
- [ ] <a id="integrate-radau-newton-tol"></a>[`scipy.integrate.Radau.newton_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L315)
- [ ] <a id="integrate-radau-rtol"></a>`scipy.integrate.Radau.rtol`
- [ ] <a id="integrate-radau-sol"></a>[`scipy.integrate.Radau.sol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L316)
- [ ] <a id="integrate-radau-solve-lu"></a>[`scipy.integrate.Radau.solve_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L325)
- [ ] <a id="integrate-radau-vectorized"></a>[`scipy.integrate.Radau.vectorized`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L141)
- [ ] <a id="integrate-radau-y-old"></a>[`scipy.integrate.Radau.y_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L300)
- [ ] <a id="integrate-radau-z"></a>[`scipy.integrate.Radau.Z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L347)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="integrate-radau-class-getitem"></a>[`scipy.integrate.Radau.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L133)
- [ ] <a id="integrate-radau-init"></a>[`scipy.integrate.Radau.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L295)
