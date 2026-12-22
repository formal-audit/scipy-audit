# Orthogonal distance regression (scipy.odr)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/odr.html) · [Audit guide](../guide.md)

This deprecated interface requires a Fortran build. Trace the parameter and observation errors separately through model callbacks and fit diagnostics.

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="odr"></a>[`scipy.odr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/odr.html#module-scipy.odr) Deprecated. Requires a Fortran build. [Command](../interfaces/commands.md#from-scipy-import-odr)

<a id="section-package-content"></a>

## Package Content

- [ ] <a id="odr-data"></a>[`scipy.odr.Data`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.Data.html#scipy.odr.Data) Map weights, standard deviations and covariance matrices to the residual metric. Check fixed-coordinate masks. [Members](../objects/odr/Data.md)
- [ ] <a id="odr-realdata"></a>[`scipy.odr.RealData`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.RealData.html#scipy.odr.RealData) Map weights, standard deviations and covariance matrices to the residual metric. Check fixed-coordinate masks. [Members](../objects/odr/RealData.md)
- [ ] <a id="odr-model"></a>[`scipy.odr.Model`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.Model.html#scipy.odr.Model) Compare the analytic Jacobians with perturbations of parameters and observations separately. [Members](../objects/odr/Model.md) · [Forms](../interfaces/variants.md#odr-model-fcn-callback)
- [ ] <a id="odr-odr"></a>[`scipy.odr.ODR`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.ODR.html#scipy.odr.ODR) Check data layout, fit type, restart state and the stopping reason on a line with known orthogonal residuals. [Members](../objects/odr/ODR.md)
- [ ] <a id="odr-output"></a>[`scipy.odr.Output`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.Output.html#scipy.odr.Output) Reconcile fitted parameters, covariance scaling, residual variance and reported sums of squares. [Members](../objects/odr/Output.md)
- [ ] <a id="odr-odr-af363c26"></a>[`scipy.odr.odr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/odr-function.html#scipy.odr.odr) Check data layout, fit type, restart state and the stopping reason on a line with known orthogonal residuals. [Results](../interfaces/results/odr.md#odr-odr-result-0)
- [ ] <a id="odr-odrwarning"></a>[`scipy.odr.OdrWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.OdrWarning.html#scipy.odr.OdrWarning) Distinguish invalid inputs, solver failures and a requested termination from inside a callback. [Members](../objects/odr/OdrWarning.md)
- [ ] <a id="odr-odrerror"></a>[`scipy.odr.OdrError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.OdrError.html#scipy.odr.OdrError) Distinguish invalid inputs, solver failures and a requested termination from inside a callback. [Members](../objects/odr/OdrError.md)
- [ ] <a id="odr-odrstop"></a>[`scipy.odr.OdrStop`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.OdrStop.html#scipy.odr.OdrStop) Distinguish invalid inputs, solver failures and a requested termination from inside a callback. [Members](../objects/odr/OdrStop.md)
- [ ] <a id="odr-polynomial"></a>[`scipy.odr.polynomial`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.polynomial.html#scipy.odr.polynomial) Match the model, initial estimate and Jacobians to the documented parameter order.
- [ ] <a id="odr-exponential"></a>[`scipy.odr.exponential`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.exponential.html#scipy.odr.exponential) Match the model, initial estimate and Jacobians to the documented parameter order. [Members](../objects/odr/exponential.md)
- [ ] <a id="odr-multilinear"></a>[`scipy.odr.multilinear`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.multilinear.html#scipy.odr.multilinear) Match the model, initial estimate and Jacobians to the documented parameter order. [Members](../objects/odr/multilinear.md)
- [ ] <a id="odr-unilinear"></a>[`scipy.odr.unilinear`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.unilinear.html#scipy.odr.unilinear) Match the model, initial estimate and Jacobians to the documented parameter order. [Members](../objects/odr/unilinear.md)
- [ ] <a id="odr-quadratic"></a>[`scipy.odr.quadratic`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.odr.quadratic.html#scipy.odr.quadratic) Match the model, initial estimate and Jacobians to the documented parameter order. [Members](../objects/odr/quadratic.md)
