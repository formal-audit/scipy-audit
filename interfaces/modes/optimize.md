# Parameter choices for `scipy.optimize`

[All topics](../../README.md) · [Audit guide](../../guide.md)

[Choices by topic](README.md) · [Evidence](../choices.csv) · [Comparison sites](../comparisons.csv)

A value from an implementation comparison may be internal or rejected. Check the surrounding branch and the public documentation before treating it as accepted input.

[scipy.optimize.BFGS](#section-optimize-bfgs) · [scipy.optimize.BFGS.__init__](#section-optimize-bfgs-init) · [scipy.optimize.BFGS.initialize](#section-optimize-bfgs-initialize) · [scipy.optimize.BroydenFirst](#section-optimize-broydenfirst) · [scipy.optimize.BroydenFirst.__init__](#section-optimize-broydenfirst-init) · [scipy.optimize.HessianUpdateStrategy.initialize](#section-optimize-hessianupdatestrategy-initialize) · [scipy.optimize.KrylovJacobian](#section-optimize-krylovjacobian) · [scipy.optimize.NonlinearConstraint](#section-optimize-nonlinearconstraint) · [scipy.optimize.SR1](#section-optimize-sr1) · [scipy.optimize.SR1.initialize](#section-optimize-sr1-initialize) · [scipy.optimize.anderson](#section-optimize-anderson) · [scipy.optimize.basinhopping](#section-optimize-basinhopping) · [scipy.optimize.broyden1](#section-optimize-broyden1) · [scipy.optimize.broyden2](#section-optimize-broyden2) · [scipy.optimize.check_grad](#section-optimize-check-grad) · [scipy.optimize.curve_fit](#section-optimize-curve-fit) · [scipy.optimize.diagbroyden](#section-optimize-diagbroyden) · [scipy.optimize.differential_evolution](#section-optimize-differential-evolution) · [scipy.optimize.dual_annealing](#section-optimize-dual-annealing) · [scipy.optimize.excitingmixing](#section-optimize-excitingmixing) · [scipy.optimize.fixed_point](#section-optimize-fixed-point) · [scipy.optimize.fmin_cobyla](#section-optimize-fmin-cobyla) · [scipy.optimize.least_squares](#section-optimize-least-squares) · [scipy.optimize.linearmixing](#section-optimize-linearmixing) · [scipy.optimize.linprog(method='interior-point')](#section-optimize-linprog-method-interior-point) · [scipy.optimize.linprog(method='revised simplex')](#section-optimize-linprog-method-revised-simplex) · [scipy.optimize.lsq_linear](#section-optimize-lsq-linear) · [scipy.optimize.minimize](#section-optimize-minimize) · [scipy.optimize.minimize(method='trust-constr')](#section-optimize-minimize-method-trust-constr) · [scipy.optimize.minimize_scalar](#section-optimize-minimize-scalar) · [scipy.optimize.newton_krylov](#section-optimize-newton-krylov) · [scipy.optimize.quadratic_assignment(method='2opt')](#section-optimize-quadratic-assignment-method-2opt) · [scipy.optimize.quadratic_assignment(method='faq')](#section-optimize-quadratic-assignment-method-faq) · [scipy.optimize.root(method='anderson')](#section-optimize-root-method-anderson) · [scipy.optimize.root(method='broyden1')](#section-optimize-root-method-broyden1) · [scipy.optimize.root(method='broyden2')](#section-optimize-root-method-broyden2) · [scipy.optimize.root(method='df-sane')](#section-optimize-root-method-df-sane) · [scipy.optimize.root(method='diagbroyden')](#section-optimize-root-method-diagbroyden) · [scipy.optimize.root(method='excitingmixing')](#section-optimize-root-method-excitingmixing) · [scipy.optimize.root(method='krylov')](#section-optimize-root-method-krylov) · [scipy.optimize.root(method='linearmixing')](#section-optimize-root-method-linearmixing) · [scipy.optimize.show_options](#section-optimize-show-options)

<a id="section-optimize-bfgs"></a>

## [`scipy.optimize.BFGS`](../../reference/optimize.md#optimize-bfgs)

- [ ] <a id="optimize-bfgs-exception-strategy-damp-update"></a>[`scipy.optimize.BFGS(exception_strategy='damp_update')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BFGS.html#scipy.optimize.BFGS) · comparison · condition · declaration
- [ ] <a id="optimize-bfgs-exception-strategy-skip-update"></a>[`scipy.optimize.BFGS(exception_strategy='skip_update')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BFGS.html#scipy.optimize.BFGS) · comparison · condition · declaration
- [ ] <a id="optimize-bfgs-init-scale-auto"></a>[`scipy.optimize.BFGS(init_scale='auto')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BFGS.html#scipy.optimize.BFGS) · declaration

<a id="section-optimize-bfgs-init"></a>

## [`scipy.optimize.BFGS.__init__`](../../objects/optimize/BFGS.md#optimize-bfgs-init)

- [ ] <a id="optimize-bfgs-init-exception-strategy-damp-update"></a>[`scipy.optimize.BFGS.__init__(exception_strategy='damp_update')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L329) · comparison · Implementation spelling
- [ ] <a id="optimize-bfgs-init-exception-strategy-skip-update"></a>[`scipy.optimize.BFGS.__init__(exception_strategy='skip_update')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L324) · comparison · Implementation spelling

<a id="section-optimize-bfgs-initialize"></a>

## [`scipy.optimize.BFGS.initialize`](../../objects/optimize/BFGS.md#optimize-bfgs-initialize)

- [ ] <a id="optimize-bfgs-initialize-approx-type-hess"></a>[`scipy.optimize.BFGS.initialize(approx_type='hess')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BFGS.initialize.html#scipy.optimize.BFGS.initialize) · comparison · declaration
- [ ] <a id="optimize-bfgs-initialize-approx-type-inv-hess"></a>[`scipy.optimize.BFGS.initialize(approx_type='inv_hess')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BFGS.initialize.html#scipy.optimize.BFGS.initialize) · comparison · declaration

<a id="section-optimize-broydenfirst"></a>

## [`scipy.optimize.BroydenFirst`](../../reference/optimize.md#optimize-broydenfirst)

- [ ] <a id="optimize-broydenfirst-reduction-method-restart"></a>[`scipy.optimize.BroydenFirst(reduction_method='restart')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BroydenFirst.html#scipy.optimize.BroydenFirst) · comparison · list
- [ ] <a id="optimize-broydenfirst-reduction-method-simple"></a>[`scipy.optimize.BroydenFirst(reduction_method='simple')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BroydenFirst.html#scipy.optimize.BroydenFirst) · comparison · list
- [ ] <a id="optimize-broydenfirst-reduction-method-svd"></a>[`scipy.optimize.BroydenFirst(reduction_method='svd')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BroydenFirst.html#scipy.optimize.BroydenFirst) · comparison · list

<a id="section-optimize-broydenfirst-init"></a>

## [`scipy.optimize.BroydenFirst.__init__`](../../objects/optimize/BroydenFirst.md#optimize-broydenfirst-init)

- [ ] <a id="optimize-broydenfirst-init-reduction-method-restart"></a>[`scipy.optimize.BroydenFirst.__init__(reduction_method='restart')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L939) · comparison · Implementation spelling
- [ ] <a id="optimize-broydenfirst-init-reduction-method-simple"></a>[`scipy.optimize.BroydenFirst.__init__(reduction_method='simple')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L937) · comparison · Implementation spelling
- [ ] <a id="optimize-broydenfirst-init-reduction-method-svd"></a>[`scipy.optimize.BroydenFirst.__init__(reduction_method='svd')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L935) · comparison · Implementation spelling

<a id="section-optimize-hessianupdatestrategy-initialize"></a>

## [`scipy.optimize.HessianUpdateStrategy.initialize`](../../objects/optimize/HessianUpdateStrategy.md#optimize-hessianupdatestrategy-initialize)

- [ ] <a id="optimize-hessianupdatestrategy-initialize-approx-type-hess"></a>[`scipy.optimize.HessianUpdateStrategy.initialize(approx_type='hess')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.HessianUpdateStrategy.initialize.html#scipy.optimize.HessianUpdateStrategy.initialize) · declaration
- [ ] <a id="optimize-hessianupdatestrategy-initialize-approx-type-inv-hess"></a>[`scipy.optimize.HessianUpdateStrategy.initialize(approx_type='inv_hess')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.HessianUpdateStrategy.initialize.html#scipy.optimize.HessianUpdateStrategy.initialize) · declaration

<a id="section-optimize-krylovjacobian"></a>

## [`scipy.optimize.KrylovJacobian`](../../reference/optimize.md#optimize-krylovjacobian)

- [ ] <a id="optimize-krylovjacobian-method-bicgstab"></a>[`scipy.optimize.KrylovJacobian(method='bicgstab')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) · description
- [ ] <a id="optimize-krylovjacobian-method-cgs"></a>[`scipy.optimize.KrylovJacobian(method='cgs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) · description
- [ ] <a id="optimize-krylovjacobian-method-gmres"></a>[`scipy.optimize.KrylovJacobian(method='gmres')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) · description
- [ ] <a id="optimize-krylovjacobian-method-lgmres"></a>[`scipy.optimize.KrylovJacobian(method='lgmres')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) · description
- [ ] <a id="optimize-krylovjacobian-method-minres"></a>[`scipy.optimize.KrylovJacobian(method='minres')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) · description
- [ ] <a id="optimize-krylovjacobian-method-tfqmr"></a>[`scipy.optimize.KrylovJacobian(method='tfqmr')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) · description

<a id="section-optimize-nonlinearconstraint"></a>

## [`scipy.optimize.NonlinearConstraint`](../../reference/optimize.md#optimize-nonlinearconstraint)

- [ ] <a id="optimize-nonlinearconstraint-finite-diff-jac-sparsity-none"></a>[`scipy.optimize.NonlinearConstraint(finite_diff_jac_sparsity=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-hess-2-point"></a>[`scipy.optimize.NonlinearConstraint(hess='2-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-hess-3-point"></a>[`scipy.optimize.NonlinearConstraint(hess='3-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-hess-none"></a>[`scipy.optimize.NonlinearConstraint(hess=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-hess-cs"></a>[`scipy.optimize.NonlinearConstraint(hess='cs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-jac-2-point"></a>[`scipy.optimize.NonlinearConstraint(jac='2-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-jac-3-point"></a>[`scipy.optimize.NonlinearConstraint(jac='3-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration
- [ ] <a id="optimize-nonlinearconstraint-jac-cs"></a>[`scipy.optimize.NonlinearConstraint(jac='cs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) · declaration

<a id="section-optimize-sr1"></a>

## [`scipy.optimize.SR1`](../../reference/optimize.md#optimize-sr1)

- [ ] <a id="optimize-sr1-init-scale-auto"></a>[`scipy.optimize.SR1(init_scale='auto')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.SR1.html#scipy.optimize.SR1) · declaration

<a id="section-optimize-sr1-initialize"></a>

## [`scipy.optimize.SR1.initialize`](../../objects/optimize/SR1.md#optimize-sr1-initialize)

- [ ] <a id="optimize-sr1-initialize-approx-type-hess"></a>[`scipy.optimize.SR1.initialize(approx_type='hess')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.SR1.initialize.html#scipy.optimize.SR1.initialize) · comparison · declaration
- [ ] <a id="optimize-sr1-initialize-approx-type-inv-hess"></a>[`scipy.optimize.SR1.initialize(approx_type='inv_hess')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.SR1.initialize.html#scipy.optimize.SR1.initialize) · comparison · declaration

<a id="section-optimize-anderson"></a>

## [`scipy.optimize.anderson`](../../reference/optimize.md#optimize-anderson)

- [ ] <a id="optimize-anderson-line-search-none"></a>[`scipy.optimize.anderson(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.anderson.html#scipy.optimize.anderson) · declaration
- [ ] <a id="optimize-anderson-line-search-armijo"></a>[`scipy.optimize.anderson(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.anderson.html#scipy.optimize.anderson) · declaration
- [ ] <a id="optimize-anderson-line-search-wolfe"></a>[`scipy.optimize.anderson(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.anderson.html#scipy.optimize.anderson) · declaration

<a id="section-optimize-basinhopping"></a>

## [`scipy.optimize.basinhopping`](../../reference/optimize.md#optimize-basinhopping)

- [ ] <a id="optimize-basinhopping-rng-none"></a>[`scipy.optimize.basinhopping(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.basinhopping.html#scipy.optimize.basinhopping) · declaration

<a id="section-optimize-broyden1"></a>

## [`scipy.optimize.broyden1`](../../reference/optimize.md#optimize-broyden1)

- [ ] <a id="optimize-broyden1-line-search-none"></a>[`scipy.optimize.broyden1(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) · declaration
- [ ] <a id="optimize-broyden1-line-search-armijo"></a>[`scipy.optimize.broyden1(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) · declaration
- [ ] <a id="optimize-broyden1-line-search-wolfe"></a>[`scipy.optimize.broyden1(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) · declaration
- [ ] <a id="optimize-broyden1-reduction-method-restart"></a>[`scipy.optimize.broyden1(reduction_method='restart')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) · list
- [ ] <a id="optimize-broyden1-reduction-method-simple"></a>[`scipy.optimize.broyden1(reduction_method='simple')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) · list
- [ ] <a id="optimize-broyden1-reduction-method-svd"></a>[`scipy.optimize.broyden1(reduction_method='svd')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) · list

<a id="section-optimize-broyden2"></a>

## [`scipy.optimize.broyden2`](../../reference/optimize.md#optimize-broyden2)

- [ ] <a id="optimize-broyden2-line-search-none"></a>[`scipy.optimize.broyden2(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) · declaration
- [ ] <a id="optimize-broyden2-line-search-armijo"></a>[`scipy.optimize.broyden2(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) · declaration
- [ ] <a id="optimize-broyden2-line-search-wolfe"></a>[`scipy.optimize.broyden2(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) · declaration
- [ ] <a id="optimize-broyden2-reduction-method-restart"></a>[`scipy.optimize.broyden2(reduction_method='restart')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) · list
- [ ] <a id="optimize-broyden2-reduction-method-simple"></a>[`scipy.optimize.broyden2(reduction_method='simple')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) · list
- [ ] <a id="optimize-broyden2-reduction-method-svd"></a>[`scipy.optimize.broyden2(reduction_method='svd')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) · list

<a id="section-optimize-check-grad"></a>

## [`scipy.optimize.check_grad`](../../reference/optimize.md#optimize-check-grad)

- [ ] <a id="optimize-check-grad-direction-all"></a>[`scipy.optimize.check_grad(direction='all')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1131) · comparison · Implementation spelling
- [ ] <a id="optimize-check-grad-direction-random"></a>[`scipy.optimize.check_grad(direction='random')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1120) · comparison · Implementation spelling
- [ ] <a id="optimize-check-grad-rng-none"></a>[`scipy.optimize.check_grad(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.check_grad.html#scipy.optimize.check_grad) · declaration

<a id="section-optimize-curve-fit"></a>

## [`scipy.optimize.curve_fit`](../../reference/optimize.md#optimize-curve-fit)

- [ ] <a id="optimize-curve-fit-method-dogbox"></a>[`scipy.optimize.curve_fit(method='dogbox')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) · declaration
- [ ] <a id="optimize-curve-fit-method-lm"></a>[`scipy.optimize.curve_fit(method='lm')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) · comparison · condition · declaration
- [ ] <a id="optimize-curve-fit-method-trf"></a>[`scipy.optimize.curve_fit(method='trf')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) · declaration
- [ ] <a id="optimize-curve-fit-nan-policy-none"></a>[`scipy.optimize.curve_fit(nan_policy=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) · declaration · list
- [ ] <a id="optimize-curve-fit-nan-policy-omit"></a>[`scipy.optimize.curve_fit(nan_policy='omit')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) · comparison · declaration · list
- [ ] <a id="optimize-curve-fit-nan-policy-propagate"></a>[`scipy.optimize.curve_fit(nan_policy='propagate')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L957) · comparison · Implementation spelling
- [ ] <a id="optimize-curve-fit-nan-policy-raise"></a>[`scipy.optimize.curve_fit(nan_policy='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) · comparison · declaration · list

<a id="section-optimize-diagbroyden"></a>

## [`scipy.optimize.diagbroyden`](../../reference/optimize.md#optimize-diagbroyden)

- [ ] <a id="optimize-diagbroyden-line-search-none"></a>[`scipy.optimize.diagbroyden(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.diagbroyden.html#scipy.optimize.diagbroyden) · declaration
- [ ] <a id="optimize-diagbroyden-line-search-armijo"></a>[`scipy.optimize.diagbroyden(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.diagbroyden.html#scipy.optimize.diagbroyden) · declaration
- [ ] <a id="optimize-diagbroyden-line-search-wolfe"></a>[`scipy.optimize.diagbroyden(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.diagbroyden.html#scipy.optimize.diagbroyden) · declaration

<a id="section-optimize-differential-evolution"></a>

## [`scipy.optimize.differential_evolution`](../../reference/optimize.md#optimize-differential-evolution)

- [ ] <a id="optimize-differential-evolution-init-halton"></a>[`scipy.optimize.differential_evolution(init='halton')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-init-latinhypercube"></a>[`scipy.optimize.differential_evolution(init='latinhypercube')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-init-random"></a>[`scipy.optimize.differential_evolution(init='random')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-init-sobol"></a>[`scipy.optimize.differential_evolution(init='sobol')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · condition · list
- [ ] <a id="optimize-differential-evolution-rng-none"></a>[`scipy.optimize.differential_evolution(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · declaration
- [ ] <a id="optimize-differential-evolution-strategy-best1bin"></a>[`scipy.optimize.differential_evolution(strategy='best1bin')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-best1exp"></a>[`scipy.optimize.differential_evolution(strategy='best1exp')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-best2bin"></a>[`scipy.optimize.differential_evolution(strategy='best2bin')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-best2exp"></a>[`scipy.optimize.differential_evolution(strategy='best2exp')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-currenttobest1bin"></a>[`scipy.optimize.differential_evolution(strategy='currenttobest1bin')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-currenttobest1exp"></a>[`scipy.optimize.differential_evolution(strategy='currenttobest1exp')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-rand1bin"></a>[`scipy.optimize.differential_evolution(strategy='rand1bin')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-rand1exp"></a>[`scipy.optimize.differential_evolution(strategy='rand1exp')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-rand2bin"></a>[`scipy.optimize.differential_evolution(strategy='rand2bin')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-rand2exp"></a>[`scipy.optimize.differential_evolution(strategy='rand2exp')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-randtobest1bin"></a>[`scipy.optimize.differential_evolution(strategy='randtobest1bin')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-strategy-randtobest1exp"></a>[`scipy.optimize.differential_evolution(strategy='randtobest1exp')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · list
- [ ] <a id="optimize-differential-evolution-updating-deferred"></a>[`scipy.optimize.differential_evolution(updating='deferred')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · condition · declaration
- [ ] <a id="optimize-differential-evolution-updating-immediate"></a>[`scipy.optimize.differential_evolution(updating='immediate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) · declaration

<a id="section-optimize-dual-annealing"></a>

## [`scipy.optimize.dual_annealing`](../../reference/optimize.md#optimize-dual-annealing)

- [ ] <a id="optimize-dual-annealing-rng-none"></a>[`scipy.optimize.dual_annealing(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.dual_annealing.html#scipy.optimize.dual_annealing) · declaration

<a id="section-optimize-excitingmixing"></a>

## [`scipy.optimize.excitingmixing`](../../reference/optimize.md#optimize-excitingmixing)

- [ ] <a id="optimize-excitingmixing-line-search-none"></a>[`scipy.optimize.excitingmixing(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.excitingmixing.html#scipy.optimize.excitingmixing) · declaration
- [ ] <a id="optimize-excitingmixing-line-search-armijo"></a>[`scipy.optimize.excitingmixing(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.excitingmixing.html#scipy.optimize.excitingmixing) · declaration
- [ ] <a id="optimize-excitingmixing-line-search-wolfe"></a>[`scipy.optimize.excitingmixing(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.excitingmixing.html#scipy.optimize.excitingmixing) · declaration

<a id="section-optimize-fixed-point"></a>

## [`scipy.optimize.fixed_point`](../../reference/optimize.md#optimize-fixed-point)

- [ ] <a id="optimize-fixed-point-method-del2"></a>[`scipy.optimize.fixed_point(method='del2')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fixed_point.html#scipy.optimize.fixed_point) · declaration
- [ ] <a id="optimize-fixed-point-method-iteration"></a>[`scipy.optimize.fixed_point(method='iteration')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fixed_point.html#scipy.optimize.fixed_point) · declaration

<a id="section-optimize-fmin-cobyla"></a>

## [`scipy.optimize.fmin_cobyla`](../../reference/optimize.md#optimize-fmin-cobyla)

- [ ] <a id="optimize-fmin-cobyla-disp-0"></a>[`scipy.optimize.fmin_cobyla(disp=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_cobyla.html#scipy.optimize.fmin_cobyla) · declaration
- [ ] <a id="optimize-fmin-cobyla-disp-1"></a>[`scipy.optimize.fmin_cobyla(disp=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_cobyla.html#scipy.optimize.fmin_cobyla) · declaration
- [ ] <a id="optimize-fmin-cobyla-disp-2"></a>[`scipy.optimize.fmin_cobyla(disp=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_cobyla.html#scipy.optimize.fmin_cobyla) · declaration
- [ ] <a id="optimize-fmin-cobyla-disp-3"></a>[`scipy.optimize.fmin_cobyla(disp=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_cobyla.html#scipy.optimize.fmin_cobyla) · declaration

<a id="section-optimize-least-squares"></a>

## [`scipy.optimize.least_squares`](../../reference/optimize.md#optimize-least-squares)

- [ ] <a id="optimize-least-squares-jac-2-point"></a>[`scipy.optimize.least_squares(jac='2-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · declaration
- [ ] <a id="optimize-least-squares-jac-3-point"></a>[`scipy.optimize.least_squares(jac='3-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · declaration
- [ ] <a id="optimize-least-squares-jac-cs"></a>[`scipy.optimize.least_squares(jac='cs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · declaration
- [ ] <a id="optimize-least-squares-jac-sparsity-none"></a>[`scipy.optimize.least_squares(jac_sparsity=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · declaration
- [ ] <a id="optimize-least-squares-loss-arctan"></a>[`scipy.optimize.least_squares(loss='arctan')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · list
- [ ] <a id="optimize-least-squares-loss-cauchy"></a>[`scipy.optimize.least_squares(loss='cauchy')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · list
- [ ] <a id="optimize-least-squares-loss-huber"></a>[`scipy.optimize.least_squares(loss='huber')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · list
- [ ] <a id="optimize-least-squares-loss-linear"></a>[`scipy.optimize.least_squares(loss='linear')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · condition · list
- [ ] <a id="optimize-least-squares-loss-soft-l1"></a>[`scipy.optimize.least_squares(loss='soft_l1')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · list
- [ ] <a id="optimize-least-squares-method-dogbox"></a>[`scipy.optimize.least_squares(method='dogbox')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · declaration · list
- [ ] <a id="optimize-least-squares-method-lm"></a>[`scipy.optimize.least_squares(method='lm')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · declaration · list
- [ ] <a id="optimize-least-squares-method-trf"></a>[`scipy.optimize.least_squares(method='trf')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · condition · declaration · list
- [ ] <a id="optimize-least-squares-tr-solver-none"></a>[`scipy.optimize.least_squares(tr_solver=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · declaration
- [ ] <a id="optimize-least-squares-tr-solver-exact"></a>[`scipy.optimize.least_squares(tr_solver='exact')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · condition · declaration · list
- [ ] <a id="optimize-least-squares-tr-solver-lsmr"></a>[`scipy.optimize.least_squares(tr_solver='lsmr')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · condition · declaration · list
- [ ] <a id="optimize-least-squares-verbose-0"></a>[`scipy.optimize.least_squares(verbose=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · declaration · list
- [ ] <a id="optimize-least-squares-verbose-1"></a>[`scipy.optimize.least_squares(verbose=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · declaration · list
- [ ] <a id="optimize-least-squares-verbose-2"></a>[`scipy.optimize.least_squares(verbose=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · declaration · list
- [ ] <a id="optimize-least-squares-x-scale-none"></a>[`scipy.optimize.least_squares(x_scale=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · declaration
- [ ] <a id="optimize-least-squares-x-scale-jac"></a>[`scipy.optimize.least_squares(x_scale='jac')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) · comparison · condition · declaration

<a id="section-optimize-linearmixing"></a>

## [`scipy.optimize.linearmixing`](../../reference/optimize.md#optimize-linearmixing)

- [ ] <a id="optimize-linearmixing-line-search-none"></a>[`scipy.optimize.linearmixing(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linearmixing.html#scipy.optimize.linearmixing) · declaration
- [ ] <a id="optimize-linearmixing-line-search-armijo"></a>[`scipy.optimize.linearmixing(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linearmixing.html#scipy.optimize.linearmixing) · declaration
- [ ] <a id="optimize-linearmixing-line-search-wolfe"></a>[`scipy.optimize.linearmixing(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linearmixing.html#scipy.optimize.linearmixing) · declaration

<a id="section-optimize-linprog-method-interior-point"></a>

## [`scipy.optimize.linprog(method='interior-point')`](../solvers.md#optimize-linprog-method-interior-point)

- [ ] <a id="optimize-linprog-method-interior-point-permc-spec-colamd"></a>[`scipy.optimize.linprog(method='interior-point')(permc_spec='COLAMD')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.linprog-interior-point.html) · list
- [ ] <a id="optimize-linprog-method-interior-point-permc-spec-mmd-ata"></a>[`scipy.optimize.linprog(method='interior-point')(permc_spec='MMD_ATA')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.linprog-interior-point.html) · list
- [ ] <a id="optimize-linprog-method-interior-point-permc-spec-mmd-at-plus-a"></a>[`scipy.optimize.linprog(method='interior-point')(permc_spec='MMD_AT_PLUS_A')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.linprog-interior-point.html) · list
- [ ] <a id="optimize-linprog-method-interior-point-permc-spec-natural"></a>[`scipy.optimize.linprog(method='interior-point')(permc_spec='NATURAL')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.linprog-interior-point.html) · list

<a id="section-optimize-linprog-method-revised-simplex"></a>

## [`scipy.optimize.linprog(method='revised simplex')`](../solvers.md#optimize-linprog-method-revised-simplex)

- [ ] <a id="optimize-linprog-method-revised-simplex-pivot-bland"></a>[`scipy.optimize.linprog(method='revised simplex')(pivot='bland')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.linprog-revised_simplex.html) · declaration
- [ ] <a id="optimize-linprog-method-revised-simplex-pivot-mrc"></a>[`scipy.optimize.linprog(method='revised simplex')(pivot='mrc')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.linprog-revised_simplex.html) · declaration

<a id="section-optimize-lsq-linear"></a>

## [`scipy.optimize.lsq_linear`](../../reference/optimize.md#optimize-lsq-linear)

- [ ] <a id="optimize-lsq-linear-lsmr-tol-auto"></a>[`scipy.optimize.lsq_linear(lsmr_tol='auto')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/lsq_linear.py#L320) · comparison · Implementation spelling
- [ ] <a id="optimize-lsq-linear-lsq-solver-none"></a>[`scipy.optimize.lsq_linear(lsq_solver=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · declaration
- [ ] <a id="optimize-lsq-linear-lsq-solver-exact"></a>[`scipy.optimize.lsq_linear(lsq_solver='exact')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · comparison · condition · declaration · list
- [ ] <a id="optimize-lsq-linear-lsq-solver-lsmr"></a>[`scipy.optimize.lsq_linear(lsq_solver='lsmr')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · comparison · condition · declaration · list
- [ ] <a id="optimize-lsq-linear-method-bvls"></a>[`scipy.optimize.lsq_linear(method='bvls')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · comparison · condition · declaration · list
- [ ] <a id="optimize-lsq-linear-method-trf"></a>[`scipy.optimize.lsq_linear(method='trf')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · comparison · condition · declaration · list
- [ ] <a id="optimize-lsq-linear-verbose-0"></a>[`scipy.optimize.lsq_linear(verbose=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · declaration · list
- [ ] <a id="optimize-lsq-linear-verbose-1"></a>[`scipy.optimize.lsq_linear(verbose=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · declaration · list
- [ ] <a id="optimize-lsq-linear-verbose-2"></a>[`scipy.optimize.lsq_linear(verbose=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) · declaration · list

<a id="section-optimize-minimize"></a>

## [`scipy.optimize.minimize`](../../reference/optimize.md#optimize-minimize)

- [ ] <a id="optimize-minimize-hess-2-point"></a>[`scipy.optimize.minimize(hess='2-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · declaration
- [ ] <a id="optimize-minimize-hess-3-point"></a>[`scipy.optimize.minimize(hess='3-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · declaration
- [ ] <a id="optimize-minimize-hess-cs"></a>[`scipy.optimize.minimize(hess='cs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · declaration
- [ ] <a id="optimize-minimize-jac-2-point"></a>[`scipy.optimize.minimize(jac='2-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · declaration
- [ ] <a id="optimize-minimize-jac-3-point"></a>[`scipy.optimize.minimize(jac='3-point')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · declaration
- [ ] <a id="optimize-minimize-jac-cs"></a>[`scipy.optimize.minimize(jac='cs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · declaration
- [ ] <a id="optimize-minimize-method-custom"></a>[`scipy.optimize.minimize(method='_custom')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L691) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-bfgs"></a>[`scipy.optimize.minimize(method='bfgs')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L778) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-cg"></a>[`scipy.optimize.minimize(method='cg')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L776) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-cobyla"></a>[`scipy.optimize.minimize(method='cobyla')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L789) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-cobyqa"></a>[`scipy.optimize.minimize(method='cobyqa')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L792) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-l-bfgs-b"></a>[`scipy.optimize.minimize(method='l-bfgs-b')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L783) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-nelder-mead"></a>[`scipy.optimize.minimize(method='nelder-mead')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L771) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-newton-cg"></a>[`scipy.optimize.minimize(method='newton-cg')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L780) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-powell"></a>[`scipy.optimize.minimize(method='powell')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-powell.html) · comparison · condition
- [ ] <a id="optimize-minimize-method-slsqp"></a>[`scipy.optimize.minimize(method='slsqp')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L795) · comparison · Implementation spelling
- [ ] <a id="optimize-minimize-method-tnc"></a>[`scipy.optimize.minimize(method='tnc')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L786) · comparison · Implementation spelling

<a id="section-optimize-minimize-method-trust-constr"></a>

## [`scipy.optimize.minimize(method='trust-constr')`](../solvers.md#optimize-minimize-method-trust-constr)

- [ ] <a id="optimize-minimize-method-trust-constr-factorization-method-augmentedsystem"></a>[`scipy.optimize.minimize(method='trust-constr')(factorization_method='AugmentedSystem')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · description · list
- [ ] <a id="optimize-minimize-method-trust-constr-factorization-method-normalequation"></a>[`scipy.optimize.minimize(method='trust-constr')(factorization_method='NormalEquation')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · description · list
- [ ] <a id="optimize-minimize-method-trust-constr-factorization-method-qrfactorization"></a>[`scipy.optimize.minimize(method='trust-constr')(factorization_method='QRFactorization')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · list
- [ ] <a id="optimize-minimize-method-trust-constr-factorization-method-svdfactorization"></a>[`scipy.optimize.minimize(method='trust-constr')(factorization_method='SVDFactorization')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · list
- [ ] <a id="optimize-minimize-method-trust-constr-sparse-jacobian-none"></a>[`scipy.optimize.minimize(method='trust-constr')(sparse_jacobian=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · declaration
- [ ] <a id="optimize-minimize-method-trust-constr-verbose-0"></a>[`scipy.optimize.minimize(method='trust-constr')(verbose=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · declaration · list
- [ ] <a id="optimize-minimize-method-trust-constr-verbose-1"></a>[`scipy.optimize.minimize(method='trust-constr')(verbose=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · declaration · list
- [ ] <a id="optimize-minimize-method-trust-constr-verbose-2"></a>[`scipy.optimize.minimize(method='trust-constr')(verbose=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · declaration · list
- [ ] <a id="optimize-minimize-method-trust-constr-verbose-3"></a>[`scipy.optimize.minimize(method='trust-constr')(verbose=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.minimize-trustconstr.html) · declaration · list

<a id="section-optimize-minimize-scalar"></a>

## [`scipy.optimize.minimize_scalar`](../../reference/optimize.md#optimize-minimize-scalar)

- [ ] <a id="optimize-minimize-scalar-method-bounded"></a>[`scipy.optimize.minimize_scalar(method='Bounded')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize_scalar.html#scipy.optimize.minimize_scalar) · description · list
- [ ] <a id="optimize-minimize-scalar-method-brent"></a>[`scipy.optimize.minimize_scalar(method='Brent')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize_scalar.html#scipy.optimize.minimize_scalar) · description · list
- [ ] <a id="optimize-minimize-scalar-method-golden"></a>[`scipy.optimize.minimize_scalar(method='Golden')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize_scalar.html#scipy.optimize.minimize_scalar) · list
- [ ] <a id="optimize-minimize-scalar-method-custom"></a>[`scipy.optimize.minimize_scalar(method='_custom')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1018) · comparison · Implementation spelling

<a id="section-optimize-newton-krylov"></a>

## [`scipy.optimize.newton_krylov`](../../reference/optimize.md#optimize-newton-krylov)

- [ ] <a id="optimize-newton-krylov-line-search-none"></a>[`scipy.optimize.newton_krylov(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · declaration
- [ ] <a id="optimize-newton-krylov-line-search-armijo"></a>[`scipy.optimize.newton_krylov(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · declaration
- [ ] <a id="optimize-newton-krylov-line-search-wolfe"></a>[`scipy.optimize.newton_krylov(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · declaration
- [ ] <a id="optimize-newton-krylov-method-bicgstab"></a>[`scipy.optimize.newton_krylov(method='bicgstab')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · description
- [ ] <a id="optimize-newton-krylov-method-cgs"></a>[`scipy.optimize.newton_krylov(method='cgs')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · description
- [ ] <a id="optimize-newton-krylov-method-gmres"></a>[`scipy.optimize.newton_krylov(method='gmres')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · description
- [ ] <a id="optimize-newton-krylov-method-lgmres"></a>[`scipy.optimize.newton_krylov(method='lgmres')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · description
- [ ] <a id="optimize-newton-krylov-method-minres"></a>[`scipy.optimize.newton_krylov(method='minres')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · description
- [ ] <a id="optimize-newton-krylov-method-tfqmr"></a>[`scipy.optimize.newton_krylov(method='tfqmr')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) · description

<a id="section-optimize-quadratic-assignment-method-2opt"></a>

## [`scipy.optimize.quadratic_assignment(method='2opt')`](../solvers.md#optimize-quadratic-assignment-method-2opt)

- [ ] <a id="optimize-quadratic-assignment-method-2opt-method-2opt"></a>[`scipy.optimize.quadratic_assignment(method='2opt')(method='2opt')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-2opt.html) · declaration
- [ ] <a id="optimize-quadratic-assignment-method-2opt-method-faq"></a>[`scipy.optimize.quadratic_assignment(method='2opt')(method='faq')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-2opt.html) · declaration
- [ ] <a id="optimize-quadratic-assignment-method-2opt-rng-none"></a>[`scipy.optimize.quadratic_assignment(method='2opt')(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-2opt.html) · declaration

<a id="section-optimize-quadratic-assignment-method-faq"></a>

## [`scipy.optimize.quadratic_assignment(method='faq')`](../solvers.md#optimize-quadratic-assignment-method-faq)

- [ ] <a id="optimize-quadratic-assignment-method-faq-p0-barycenter"></a>[`scipy.optimize.quadratic_assignment(method='faq')(P0='barycenter')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-faq.html) · declaration
- [ ] <a id="optimize-quadratic-assignment-method-faq-p0-randomized"></a>[`scipy.optimize.quadratic_assignment(method='faq')(P0='randomized')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-faq.html) · declaration
- [ ] <a id="optimize-quadratic-assignment-method-faq-method-2opt"></a>[`scipy.optimize.quadratic_assignment(method='faq')(method='2opt')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-faq.html) · declaration
- [ ] <a id="optimize-quadratic-assignment-method-faq-method-faq"></a>[`scipy.optimize.quadratic_assignment(method='faq')(method='faq')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-faq.html) · declaration
- [ ] <a id="optimize-quadratic-assignment-method-faq-rng-none"></a>[`scipy.optimize.quadratic_assignment(method='faq')(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.qap-faq.html) · declaration

<a id="section-optimize-root-method-anderson"></a>

## [`scipy.optimize.root(method='anderson')`](../solvers.md#optimize-root-method-anderson)

- [ ] <a id="optimize-root-method-anderson-line-search-none"></a>[`scipy.optimize.root(method='anderson')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-anderson.html) · declaration
- [ ] <a id="optimize-root-method-anderson-line-search-armijo"></a>[`scipy.optimize.root(method='anderson')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-anderson.html) · declaration
- [ ] <a id="optimize-root-method-anderson-line-search-wolfe"></a>[`scipy.optimize.root(method='anderson')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-anderson.html) · declaration

<a id="section-optimize-root-method-broyden1"></a>

## [`scipy.optimize.root(method='broyden1')`](../solvers.md#optimize-root-method-broyden1)

- [ ] <a id="optimize-root-method-broyden1-line-search-none"></a>[`scipy.optimize.root(method='broyden1')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-broyden1.html) · declaration
- [ ] <a id="optimize-root-method-broyden1-line-search-armijo"></a>[`scipy.optimize.root(method='broyden1')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-broyden1.html) · declaration
- [ ] <a id="optimize-root-method-broyden1-line-search-wolfe"></a>[`scipy.optimize.root(method='broyden1')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-broyden1.html) · declaration

<a id="section-optimize-root-method-broyden2"></a>

## [`scipy.optimize.root(method='broyden2')`](../solvers.md#optimize-root-method-broyden2)

- [ ] <a id="optimize-root-method-broyden2-line-search-none"></a>[`scipy.optimize.root(method='broyden2')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-broyden2.html) · declaration
- [ ] <a id="optimize-root-method-broyden2-line-search-armijo"></a>[`scipy.optimize.root(method='broyden2')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-broyden2.html) · declaration
- [ ] <a id="optimize-root-method-broyden2-line-search-wolfe"></a>[`scipy.optimize.root(method='broyden2')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-broyden2.html) · declaration

<a id="section-optimize-root-method-df-sane"></a>

## [`scipy.optimize.root(method='df-sane')`](../solvers.md#optimize-root-method-df-sane)

- [ ] <a id="optimize-root-method-df-sane-line-search-cheng"></a>[`scipy.optimize.root(method='df-sane')(line_search='cheng')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-dfsane.html) · declaration
- [ ] <a id="optimize-root-method-df-sane-line-search-cruz"></a>[`scipy.optimize.root(method='df-sane')(line_search='cruz')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-dfsane.html) · declaration

<a id="section-optimize-root-method-diagbroyden"></a>

## [`scipy.optimize.root(method='diagbroyden')`](../solvers.md#optimize-root-method-diagbroyden)

- [ ] <a id="optimize-root-method-diagbroyden-line-search-none"></a>[`scipy.optimize.root(method='diagbroyden')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-diagbroyden.html) · declaration
- [ ] <a id="optimize-root-method-diagbroyden-line-search-armijo"></a>[`scipy.optimize.root(method='diagbroyden')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-diagbroyden.html) · declaration
- [ ] <a id="optimize-root-method-diagbroyden-line-search-wolfe"></a>[`scipy.optimize.root(method='diagbroyden')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-diagbroyden.html) · declaration

<a id="section-optimize-root-method-excitingmixing"></a>

## [`scipy.optimize.root(method='excitingmixing')`](../solvers.md#optimize-root-method-excitingmixing)

- [ ] <a id="optimize-root-method-excitingmixing-line-search-none"></a>[`scipy.optimize.root(method='excitingmixing')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-excitingmixing.html) · declaration
- [ ] <a id="optimize-root-method-excitingmixing-line-search-armijo"></a>[`scipy.optimize.root(method='excitingmixing')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-excitingmixing.html) · declaration
- [ ] <a id="optimize-root-method-excitingmixing-line-search-wolfe"></a>[`scipy.optimize.root(method='excitingmixing')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-excitingmixing.html) · declaration

<a id="section-optimize-root-method-krylov"></a>

## [`scipy.optimize.root(method='krylov')`](../solvers.md#optimize-root-method-krylov)

- [ ] <a id="optimize-root-method-krylov-line-search-none"></a>[`scipy.optimize.root(method='krylov')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-krylov.html) · declaration
- [ ] <a id="optimize-root-method-krylov-line-search-armijo"></a>[`scipy.optimize.root(method='krylov')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-krylov.html) · declaration
- [ ] <a id="optimize-root-method-krylov-line-search-wolfe"></a>[`scipy.optimize.root(method='krylov')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-krylov.html) · declaration

<a id="section-optimize-root-method-linearmixing"></a>

## [`scipy.optimize.root(method='linearmixing')`](../solvers.md#optimize-root-method-linearmixing)

- [ ] <a id="optimize-root-method-linearmixing-line-search-none"></a>[`scipy.optimize.root(method='linearmixing')(line_search=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-linearmixing.html) · declaration
- [ ] <a id="optimize-root-method-linearmixing-line-search-armijo"></a>[`scipy.optimize.root(method='linearmixing')(line_search='armijo')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-linearmixing.html) · declaration
- [ ] <a id="optimize-root-method-linearmixing-line-search-wolfe"></a>[`scipy.optimize.root(method='linearmixing')(line_search='wolfe')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.root-linearmixing.html) · declaration

<a id="section-optimize-show-options"></a>

## [`scipy.optimize.show_options`](../../reference/optimize.md#optimize-show-options)

- [ ] <a id="optimize-show-options-method-2opt"></a>[`scipy.optimize.show_options(method='2opt')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-bfgs"></a>[`scipy.optimize.show_options(method='BFGS')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-cg"></a>[`scipy.optimize.show_options(method='CG')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-cobyla"></a>[`scipy.optimize.show_options(method='COBYLA')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-cobyqa"></a>[`scipy.optimize.show_options(method='COBYQA')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-l-bfgs-b"></a>[`scipy.optimize.show_options(method='L-BFGS-B')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-nelder-mead"></a>[`scipy.optimize.show_options(method='Nelder-Mead')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-newton-cg"></a>[`scipy.optimize.show_options(method='Newton-CG')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-powell"></a>[`scipy.optimize.show_options(method='Powell')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-slsqp"></a>[`scipy.optimize.show_options(method='SLSQP')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-tnc"></a>[`scipy.optimize.show_options(method='TNC')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-anderson"></a>[`scipy.optimize.show_options(method='anderson')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-bisect"></a>[`scipy.optimize.show_options(method='bisect')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-bounded"></a>[`scipy.optimize.show_options(method='bounded')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-brent"></a>[`scipy.optimize.show_options(method='brent')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-brenth"></a>[`scipy.optimize.show_options(method='brenth')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-brentq"></a>[`scipy.optimize.show_options(method='brentq')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-broyden1"></a>[`scipy.optimize.show_options(method='broyden1')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-broyden2"></a>[`scipy.optimize.show_options(method='broyden2')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-df-sane"></a>[`scipy.optimize.show_options(method='df-sane')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-diagbroyden"></a>[`scipy.optimize.show_options(method='diagbroyden')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-dogleg"></a>[`scipy.optimize.show_options(method='dogleg')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-excitingmixing"></a>[`scipy.optimize.show_options(method='excitingmixing')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-faq"></a>[`scipy.optimize.show_options(method='faq')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-golden"></a>[`scipy.optimize.show_options(method='golden')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-halley"></a>[`scipy.optimize.show_options(method='halley')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-highs"></a>[`scipy.optimize.show_options(method='highs')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-highs-ds"></a>[`scipy.optimize.show_options(method='highs-ds')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-highs-ipm"></a>[`scipy.optimize.show_options(method='highs-ipm')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-hybr"></a>[`scipy.optimize.show_options(method='hybr')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-interior-point"></a>[`scipy.optimize.show_options(method='interior-point')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-krylov"></a>[`scipy.optimize.show_options(method='krylov')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-linearmixing"></a>[`scipy.optimize.show_options(method='linearmixing')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-lm"></a>[`scipy.optimize.show_options(method='lm')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-newton"></a>[`scipy.optimize.show_options(method='newton')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-revised-simplex"></a>[`scipy.optimize.show_options(method='revised simplex')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-ridder"></a>[`scipy.optimize.show_options(method='ridder')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-secant"></a>[`scipy.optimize.show_options(method='secant')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-simplex"></a>[`scipy.optimize.show_options(method='simplex')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-toms748"></a>[`scipy.optimize.show_options(method='toms748')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-trust-constr"></a>[`scipy.optimize.show_options(method='trust-constr')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-trust-exact"></a>[`scipy.optimize.show_options(method='trust-exact')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-trust-krylov"></a>[`scipy.optimize.show_options(method='trust-krylov')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-method-trust-ncg"></a>[`scipy.optimize.show_options(method='trust-ncg')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · registry
- [ ] <a id="optimize-show-options-solver-linprog"></a>[`scipy.optimize.show_options(solver='linprog')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) · comparison · description · registry
- [ ] <a id="optimize-show-options-solver-minimize"></a>[`scipy.optimize.show_options(solver='minimize')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) · comparison · description · registry
- [ ] <a id="optimize-show-options-solver-minimize-scalar"></a>[`scipy.optimize.show_options(solver='minimize_scalar')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) · comparison · description · registry
- [ ] <a id="optimize-show-options-solver-quadratic-assignment"></a>[`scipy.optimize.show_options(solver='quadratic_assignment')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) · comparison · description · registry
- [ ] <a id="optimize-show-options-solver-root"></a>[`scipy.optimize.show_options(solver='root')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) · comparison · description · registry
- [ ] <a id="optimize-show-options-solver-root-scalar"></a>[`scipy.optimize.show_options(solver='root_scalar')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) · comparison · description · registry
