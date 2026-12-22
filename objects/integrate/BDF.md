# `scipy.integrate.BDF`

[All topics](../../README.md) · [`scipy.integrate.BDF`](../../reference/integrate.md#integrate-bdf) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.BDF.html#scipy.integrate.BDF) · [Audit guide](../../guide.md)

[Object index](../README.md)

Verify Jacobian reuse and convergence on a stiff linear system with dense and sparse Jacobians.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="integrate-bdf-n"></a>[`scipy.integrate.BDF.n`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L165)
- [ ] <a id="integrate-bdf-status"></a>[`scipy.integrate.BDF.status`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L166)
- [ ] <a id="integrate-bdf-t-bound"></a>[`scipy.integrate.BDF.t_bound`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L140)
- [ ] <a id="integrate-bdf-direction"></a>[`scipy.integrate.BDF.direction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L164)
- [ ] <a id="integrate-bdf-t"></a>[`scipy.integrate.BDF.t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L410)
- [ ] <a id="integrate-bdf-y"></a>[`scipy.integrate.BDF.y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L411)
- [ ] <a id="integrate-bdf-t-old"></a>[`scipy.integrate.BDF.t_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L137)
- [ ] <a id="integrate-bdf-step-size"></a>[`scipy.integrate.BDF.step_size`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.BDF.step_size.html#scipy.integrate.BDF.step_size)
- [ ] <a id="integrate-bdf-nfev"></a>[`scipy.integrate.BDF.nfev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L157)
- [ ] <a id="integrate-bdf-njev"></a>[`scipy.integrate.BDF.njev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L273)
- [ ] <a id="integrate-bdf-nlu"></a>[`scipy.integrate.BDF.nlu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L223)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="integrate-bdf-dense-output"></a>[`scipy.integrate.BDF.dense_output`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.BDF.dense_output.html#scipy.integrate.BDF.dense_output) [Results](../../interfaces/results/integrate.md#integrate-bdf-dense-output-result-d)
- [ ] <a id="integrate-bdf-step"></a>[`scipy.integrate.BDF.step`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.BDF.step.html#scipy.integrate.BDF.step)
- [ ] <a id="integrate-bdf-too-small-step"></a>[`scipy.integrate.BDF.TOO_SMALL_STEP`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.BDF.TOO_SMALL_STEP.html#scipy.integrate.BDF.TOO_SMALL_STEP)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="integrate-bdf-alpha"></a>[`scipy.integrate.BDF.alpha`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L246)
- [ ] <a id="integrate-bdf-atol"></a>`scipy.integrate.BDF.atol`
- [ ] <a id="integrate-bdf-d"></a>[`scipy.integrate.BDF.D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L252)
- [ ] <a id="integrate-bdf-error-const"></a>[`scipy.integrate.BDF.error_const`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L247)
- [ ] <a id="integrate-bdf-error-norm-old"></a>[`scipy.integrate.BDF.error_norm_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L215)
- [ ] <a id="integrate-bdf-fun"></a>[`scipy.integrate.BDF.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L156)
- [ ] <a id="integrate-bdf-fun-single"></a>[`scipy.integrate.BDF.fun_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L144)
- [ ] <a id="integrate-bdf-fun-vectorized"></a>[`scipy.integrate.BDF.fun_vectorized`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L150)
- [ ] <a id="integrate-bdf-gamma"></a>[`scipy.integrate.BDF.gamma`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L245)
- [ ] <a id="integrate-bdf-h-abs"></a>[`scipy.integrate.BDF.h_abs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L208)
- [ ] <a id="integrate-bdf-h-abs-old"></a>[`scipy.integrate.BDF.h_abs_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L214)
- [ ] <a id="integrate-bdf-i"></a>[`scipy.integrate.BDF.I`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L242)
- [ ] <a id="integrate-bdf-j"></a>[`scipy.integrate.BDF.J`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L414)
- [ ] <a id="integrate-bdf-jac"></a>`scipy.integrate.BDF.jac`
- [ ] <a id="integrate-bdf-jac-factor"></a>[`scipy.integrate.BDF.jac_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L219)
- [ ] <a id="integrate-bdf-lu"></a>[`scipy.integrate.BDF.LU`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L256)
- [ ] <a id="integrate-bdf-lu-bc096f95"></a>[`scipy.integrate.BDF.lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L222)
- [ ] <a id="integrate-bdf-max-step"></a>[`scipy.integrate.BDF.max_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L204)
- [ ] <a id="integrate-bdf-n-equal-steps"></a>[`scipy.integrate.BDF.n_equal_steps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L255)
- [ ] <a id="integrate-bdf-newton-tol"></a>[`scipy.integrate.BDF.newton_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L217)
- [ ] <a id="integrate-bdf-order"></a>[`scipy.integrate.BDF.order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L254)
- [ ] <a id="integrate-bdf-rtol"></a>`scipy.integrate.BDF.rtol`
- [ ] <a id="integrate-bdf-solve-lu"></a>[`scipy.integrate.BDF.solve_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L226)
- [ ] <a id="integrate-bdf-vectorized"></a>[`scipy.integrate.BDF.vectorized`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L141)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="integrate-bdf-class-getitem"></a>[`scipy.integrate.BDF.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L133)
- [ ] <a id="integrate-bdf-init"></a>[`scipy.integrate.BDF.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L198)
