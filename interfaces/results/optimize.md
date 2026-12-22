# Result fields for `scipy.optimize`

[All topics](../../README.md) · [Audit guide](../../guide.md)

A field can depend on arguments or solver choice. Use the [observations](../observations.csv) to identify the producing example. Bracketed indices denote tuple or sequence positions.

[scipy.optimize.minimize](#section-optimize-minimize) · [scipy.optimize.minimize_scalar](#section-optimize-minimize-scalar) · [scipy.optimize.root](#section-optimize-root) · [scipy.optimize.root_scalar](#section-optimize-root-scalar) · [scipy.optimize.bisect](#section-optimize-bisect) · [scipy.optimize.brentq](#section-optimize-brentq) · [scipy.optimize.brenth](#section-optimize-brenth) · [scipy.optimize.ridder](#section-optimize-ridder) · [scipy.optimize.toms748](#section-optimize-toms748) · [scipy.optimize.newton](#section-optimize-newton) · [scipy.optimize.curve_fit](#section-optimize-curve-fit) · [scipy.optimize.fsolve](#section-optimize-fsolve) · [scipy.optimize.leastsq](#section-optimize-leastsq) · [scipy.optimize.least_squares](#section-optimize-least-squares) · [scipy.optimize.lsq_linear](#section-optimize-lsq-linear) · [scipy.optimize.isotonic_regression](#section-optimize-isotonic-regression) · [scipy.optimize.linprog](#section-optimize-linprog) · [scipy.optimize.milp](#section-optimize-milp) · [scipy.optimize.quadratic_assignment](#section-optimize-quadratic-assignment) · [scipy.optimize.nnls](#section-optimize-nnls) · [scipy.optimize.linear_sum_assignment](#section-optimize-linear-sum-assignment) · [scipy.optimize.basinhopping](#section-optimize-basinhopping) · [scipy.optimize.differential_evolution](#section-optimize-differential-evolution) · [scipy.optimize.direct](#section-optimize-direct) · [scipy.optimize.dual_annealing](#section-optimize-dual-annealing) · [scipy.optimize.shgo](#section-optimize-shgo) · [scipy.optimize.fmin_l_bfgs_b](#section-optimize-fmin-l-bfgs-b) · [scipy.optimize.elementwise.bracket_root](#section-optimize-elementwise-bracket-root) · [scipy.optimize.elementwise.bracket_minimum](#section-optimize-elementwise-bracket-minimum) · [scipy.optimize.elementwise.find_root](#section-optimize-elementwise-find-root) · [scipy.optimize.elementwise.find_minimum](#section-optimize-elementwise-find-minimum)

<a id="section-optimize-minimize"></a>

## [`scipy.optimize.minimize`](../../reference/optimize.md#optimize-minimize)

- [ ] <a id="optimize-minimize-result-final-simplex"></a>`scipy.optimize.minimize().final_simplex` · `tuple`
- [ ] <a id="optimize-minimize-result-final-simplex-0"></a>`scipy.optimize.minimize().final_simplex[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-minimize-result-final-simplex-1"></a>`scipy.optimize.minimize().final_simplex[1]` · `numpy.ndarray` · at `[1]`
- [ ] <a id="optimize-minimize-result-fun"></a>`scipy.optimize.minimize().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-minimize-result-message"></a>`scipy.optimize.minimize().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-minimize-result-nfev"></a>`scipy.optimize.minimize().nfev` · `int` · `numpy.int64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-minimize-result-nit"></a>`scipy.optimize.minimize().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-minimize-result-status"></a>`scipy.optimize.minimize().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-minimize-result-success"></a>`scipy.optimize.minimize().success` · `bool` · `numpy.bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-minimize-result-x"></a>`scipy.optimize.minimize().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)
- [ ] <a id="optimize-minimize-result-direc"></a>`scipy.optimize.minimize().direc` · `numpy.ndarray`
- [ ] <a id="optimize-minimize-result-jac"></a>`scipy.optimize.minimize().jac` · `numpy.ndarray` · `list` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-jac)
- [ ] <a id="optimize-minimize-result-njev"></a>`scipy.optimize.minimize().njev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-njev)
- [ ] <a id="optimize-minimize-result-hess-inv"></a>`scipy.optimize.minimize().hess_inv` · `numpy.ndarray` · `scipy.optimize._lbfgsb_py.LbfgsInvHessProduct` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-hess-inv) · [`scipy.optimize.LbfgsInvHessProduct`](../../reference/optimize.md#optimize-lbfgsinvhessproduct)
- [ ] <a id="optimize-minimize-result-nhev"></a>`scipy.optimize.minimize().nhev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nhev)
- [ ] <a id="optimize-minimize-result-maxcv"></a>`scipy.optimize.minimize().maxcv` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-maxcv)
- [ ] <a id="optimize-minimize-result-multipliers"></a>`scipy.optimize.minimize().multipliers` · `numpy.ndarray`
- [ ] <a id="optimize-minimize-result-cg-niter"></a>`scipy.optimize.minimize().cg_niter` · `int`
- [ ] <a id="optimize-minimize-result-cg-stop-cond"></a>`scipy.optimize.minimize().cg_stop_cond` · `int`
- [ ] <a id="optimize-minimize-result-constr"></a>`scipy.optimize.minimize().constr` · `list`
- [ ] <a id="optimize-minimize-result-constr-nfev"></a>`scipy.optimize.minimize().constr_nfev` · `list`
- [ ] <a id="optimize-minimize-result-constr-nhev"></a>`scipy.optimize.minimize().constr_nhev` · `list`
- [ ] <a id="optimize-minimize-result-constr-njev"></a>`scipy.optimize.minimize().constr_njev` · `list`
- [ ] <a id="optimize-minimize-result-constr-penalty"></a>`scipy.optimize.minimize().constr_penalty` · `float`
- [ ] <a id="optimize-minimize-result-constr-violation"></a>`scipy.optimize.minimize().constr_violation` · `int`
- [ ] <a id="optimize-minimize-result-execution-time"></a>`scipy.optimize.minimize().execution_time` · `float`
- [ ] <a id="optimize-minimize-result-grad"></a>`scipy.optimize.minimize().grad` · `numpy.ndarray`
- [ ] <a id="optimize-minimize-result-lagrangian-grad"></a>`scipy.optimize.minimize().lagrangian_grad` · `numpy.ndarray`
- [ ] <a id="optimize-minimize-result-method"></a>`scipy.optimize.minimize().method` · `str`
- [ ] <a id="optimize-minimize-result-niter"></a>`scipy.optimize.minimize().niter` · `int`
- [ ] <a id="optimize-minimize-result-optimality"></a>`scipy.optimize.minimize().optimality` · `numpy.float64`
- [ ] <a id="optimize-minimize-result-tr-radius"></a>`scipy.optimize.minimize().tr_radius` · `numpy.float64`
- [ ] <a id="optimize-minimize-result-v"></a>`scipy.optimize.minimize().v` · `list`
- [ ] <a id="optimize-minimize-result-hess"></a>`scipy.optimize.minimize().hess` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-hess)

<a id="section-optimize-minimize-scalar"></a>

## [`scipy.optimize.minimize_scalar`](../../reference/optimize.md#optimize-minimize-scalar)

- [ ] <a id="optimize-minimize-scalar-result-fun"></a>`scipy.optimize.minimize_scalar().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-minimize-scalar-result-message"></a>`scipy.optimize.minimize_scalar().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-minimize-scalar-result-nfev"></a>`scipy.optimize.minimize_scalar().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-minimize-scalar-result-nit"></a>`scipy.optimize.minimize_scalar().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-minimize-scalar-result-success"></a>`scipy.optimize.minimize_scalar().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-minimize-scalar-result-x"></a>`scipy.optimize.minimize_scalar().x` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)
- [ ] <a id="optimize-minimize-scalar-result-status"></a>`scipy.optimize.minimize_scalar().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)

<a id="section-optimize-root"></a>

## [`scipy.optimize.root`](../../reference/optimize.md#optimize-root)

- [ ] <a id="optimize-root-result-fjac"></a>`scipy.optimize.root().fjac` · `numpy.ndarray`
- [ ] <a id="optimize-root-result-fun"></a>`scipy.optimize.root().fun` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-root-result-message"></a>`scipy.optimize.root().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-root-result-method"></a>`scipy.optimize.root().method` · `str`
- [ ] <a id="optimize-root-result-nfev"></a>`scipy.optimize.root().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-root-result-qtf"></a>`scipy.optimize.root().qtf` · `numpy.ndarray`
- [ ] <a id="optimize-root-result-r"></a>`scipy.optimize.root().r` · `numpy.ndarray`
- [ ] <a id="optimize-root-result-status"></a>`scipy.optimize.root().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-root-result-success"></a>`scipy.optimize.root().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-root-result-x"></a>`scipy.optimize.root().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)
- [ ] <a id="optimize-root-result-cov-x"></a>`scipy.optimize.root().cov_x` · `numpy.ndarray`
- [ ] <a id="optimize-root-result-ipvt"></a>`scipy.optimize.root().ipvt` · `numpy.ndarray`
- [ ] <a id="optimize-root-result-nit"></a>`scipy.optimize.root().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)

<a id="section-optimize-root-scalar"></a>

## [`scipy.optimize.root_scalar`](../../reference/optimize.md#optimize-root-scalar)

- [ ] <a id="optimize-root-scalar-result-converged"></a>`scipy.optimize.root_scalar().converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-root-scalar-result-flag"></a>`scipy.optimize.root_scalar().flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-root-scalar-result-function-calls"></a>`scipy.optimize.root_scalar().function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-root-scalar-result-iterations"></a>`scipy.optimize.root_scalar().iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-root-scalar-result-method"></a>`scipy.optimize.root_scalar().method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-root-scalar-result-root"></a>`scipy.optimize.root_scalar().root` · `float` · `numpy.float64` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)

<a id="section-optimize-bisect"></a>

## [`scipy.optimize.bisect`](../../reference/optimize.md#optimize-bisect)

- [ ] <a id="optimize-bisect-result-0"></a>`scipy.optimize.bisect()[0]` · `float` · at `[0]`
- [ ] <a id="optimize-bisect-result-1"></a>`scipy.optimize.bisect()[1]` · `scipy.optimize._zeros_py.RootResults` · at `[1]` · [`scipy.optimize.RootResults`](../../reference/optimize.md#optimize-rootresults)
- [ ] <a id="optimize-bisect-result-1-converged"></a>`scipy.optimize.bisect()[1].converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-bisect-result-1-flag"></a>`scipy.optimize.bisect()[1].flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-bisect-result-1-function-calls"></a>`scipy.optimize.bisect()[1].function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-bisect-result-1-iterations"></a>`scipy.optimize.bisect()[1].iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-bisect-result-1-method"></a>`scipy.optimize.bisect()[1].method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-bisect-result-1-root"></a>`scipy.optimize.bisect()[1].root` · `float` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)

<a id="section-optimize-brentq"></a>

## [`scipy.optimize.brentq`](../../reference/optimize.md#optimize-brentq)

- [ ] <a id="optimize-brentq-result-0"></a>`scipy.optimize.brentq()[0]` · `float` · at `[0]`
- [ ] <a id="optimize-brentq-result-1"></a>`scipy.optimize.brentq()[1]` · `scipy.optimize._zeros_py.RootResults` · at `[1]` · [`scipy.optimize.RootResults`](../../reference/optimize.md#optimize-rootresults)
- [ ] <a id="optimize-brentq-result-1-converged"></a>`scipy.optimize.brentq()[1].converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-brentq-result-1-flag"></a>`scipy.optimize.brentq()[1].flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-brentq-result-1-function-calls"></a>`scipy.optimize.brentq()[1].function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-brentq-result-1-iterations"></a>`scipy.optimize.brentq()[1].iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-brentq-result-1-method"></a>`scipy.optimize.brentq()[1].method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-brentq-result-1-root"></a>`scipy.optimize.brentq()[1].root` · `float` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)

<a id="section-optimize-brenth"></a>

## [`scipy.optimize.brenth`](../../reference/optimize.md#optimize-brenth)

- [ ] <a id="optimize-brenth-result-0"></a>`scipy.optimize.brenth()[0]` · `float` · at `[0]`
- [ ] <a id="optimize-brenth-result-1"></a>`scipy.optimize.brenth()[1]` · `scipy.optimize._zeros_py.RootResults` · at `[1]` · [`scipy.optimize.RootResults`](../../reference/optimize.md#optimize-rootresults)
- [ ] <a id="optimize-brenth-result-1-converged"></a>`scipy.optimize.brenth()[1].converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-brenth-result-1-flag"></a>`scipy.optimize.brenth()[1].flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-brenth-result-1-function-calls"></a>`scipy.optimize.brenth()[1].function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-brenth-result-1-iterations"></a>`scipy.optimize.brenth()[1].iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-brenth-result-1-method"></a>`scipy.optimize.brenth()[1].method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-brenth-result-1-root"></a>`scipy.optimize.brenth()[1].root` · `float` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)

<a id="section-optimize-ridder"></a>

## [`scipy.optimize.ridder`](../../reference/optimize.md#optimize-ridder)

- [ ] <a id="optimize-ridder-result-0"></a>`scipy.optimize.ridder()[0]` · `float` · at `[0]`
- [ ] <a id="optimize-ridder-result-1"></a>`scipy.optimize.ridder()[1]` · `scipy.optimize._zeros_py.RootResults` · at `[1]` · [`scipy.optimize.RootResults`](../../reference/optimize.md#optimize-rootresults)
- [ ] <a id="optimize-ridder-result-1-converged"></a>`scipy.optimize.ridder()[1].converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-ridder-result-1-flag"></a>`scipy.optimize.ridder()[1].flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-ridder-result-1-function-calls"></a>`scipy.optimize.ridder()[1].function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-ridder-result-1-iterations"></a>`scipy.optimize.ridder()[1].iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-ridder-result-1-method"></a>`scipy.optimize.ridder()[1].method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-ridder-result-1-root"></a>`scipy.optimize.ridder()[1].root` · `float` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)

<a id="section-optimize-toms748"></a>

## [`scipy.optimize.toms748`](../../reference/optimize.md#optimize-toms748)

- [ ] <a id="optimize-toms748-result-0"></a>`scipy.optimize.toms748()[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-toms748-result-1"></a>`scipy.optimize.toms748()[1]` · `scipy.optimize._zeros_py.RootResults` · at `[1]` · [`scipy.optimize.RootResults`](../../reference/optimize.md#optimize-rootresults)
- [ ] <a id="optimize-toms748-result-1-converged"></a>`scipy.optimize.toms748()[1].converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-toms748-result-1-flag"></a>`scipy.optimize.toms748()[1].flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-toms748-result-1-function-calls"></a>`scipy.optimize.toms748()[1].function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-toms748-result-1-iterations"></a>`scipy.optimize.toms748()[1].iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-toms748-result-1-method"></a>`scipy.optimize.toms748()[1].method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-toms748-result-1-root"></a>`scipy.optimize.toms748()[1].root` · `numpy.float64` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)

<a id="section-optimize-newton"></a>

## [`scipy.optimize.newton`](../../reference/optimize.md#optimize-newton)

- [ ] <a id="optimize-newton-result-0"></a>`scipy.optimize.newton()[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-newton-result-1"></a>`scipy.optimize.newton()[1]` · `scipy.optimize._zeros_py.RootResults` · at `[1]` · [`scipy.optimize.RootResults`](../../reference/optimize.md#optimize-rootresults)
- [ ] <a id="optimize-newton-result-1-converged"></a>`scipy.optimize.newton()[1].converged` · `bool` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-converged)
- [ ] <a id="optimize-newton-result-1-flag"></a>`scipy.optimize.newton()[1].flag` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-flag)
- [ ] <a id="optimize-newton-result-1-function-calls"></a>`scipy.optimize.newton()[1].function_calls` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-function-calls)
- [ ] <a id="optimize-newton-result-1-iterations"></a>`scipy.optimize.newton()[1].iterations` · `int` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-iterations)
- [ ] <a id="optimize-newton-result-1-method"></a>`scipy.optimize.newton()[1].method` · `str` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-method)
- [ ] <a id="optimize-newton-result-1-root"></a>`scipy.optimize.newton()[1].root` · `numpy.float64` · [Member](../../objects/optimize/RootResults.md#optimize-rootresults-root)
- [ ] <a id="optimize-newton-result-root"></a>`scipy.optimize.newton().root` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-newton-result-converged"></a>`scipy.optimize.newton().converged` · `numpy.ndarray` · at `[1]`
- [ ] <a id="optimize-newton-result-zero-der"></a>`scipy.optimize.newton().zero_der` · `numpy.ndarray` · at `[2]`

<a id="section-optimize-curve-fit"></a>

## [`scipy.optimize.curve_fit`](../../reference/optimize.md#optimize-curve-fit)

- [ ] <a id="optimize-curve-fit-result-0"></a>`scipy.optimize.curve_fit()[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-curve-fit-result-1"></a>`scipy.optimize.curve_fit()[1]` · `numpy.ndarray` · at `[1]`
- [ ] <a id="optimize-curve-fit-result-2"></a>`scipy.optimize.curve_fit()[2]` · `dict` · at `[2]`
- [ ] <a id="optimize-curve-fit-result-2-fjac"></a>`scipy.optimize.curve_fit()[2]['fjac']` · `numpy.ndarray`
- [ ] <a id="optimize-curve-fit-result-2-fvec"></a>`scipy.optimize.curve_fit()[2]['fvec']` · `numpy.ndarray`
- [ ] <a id="optimize-curve-fit-result-2-ipvt"></a>`scipy.optimize.curve_fit()[2]['ipvt']` · `numpy.ndarray`
- [ ] <a id="optimize-curve-fit-result-2-nfev"></a>`scipy.optimize.curve_fit()[2]['nfev']` · `int`
- [ ] <a id="optimize-curve-fit-result-2-qtf"></a>`scipy.optimize.curve_fit()[2]['qtf']` · `numpy.ndarray`
- [ ] <a id="optimize-curve-fit-result-3"></a>`scipy.optimize.curve_fit()[3]` · `str` · at `[3]`
- [ ] <a id="optimize-curve-fit-result-4"></a>`scipy.optimize.curve_fit()[4]` · `int` · at `[4]`

<a id="section-optimize-fsolve"></a>

## [`scipy.optimize.fsolve`](../../reference/optimize.md#optimize-fsolve)

- [ ] <a id="optimize-fsolve-result-0"></a>`scipy.optimize.fsolve()[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-fsolve-result-1"></a>`scipy.optimize.fsolve()[1]` · `dict` · at `[1]`
- [ ] <a id="optimize-fsolve-result-1-fjac"></a>`scipy.optimize.fsolve()[1]['fjac']` · `numpy.ndarray`
- [ ] <a id="optimize-fsolve-result-1-fvec"></a>`scipy.optimize.fsolve()[1]['fvec']` · `numpy.ndarray`
- [ ] <a id="optimize-fsolve-result-1-nfev"></a>`scipy.optimize.fsolve()[1]['nfev']` · `int`
- [ ] <a id="optimize-fsolve-result-1-qtf"></a>`scipy.optimize.fsolve()[1]['qtf']` · `numpy.ndarray`
- [ ] <a id="optimize-fsolve-result-1-r"></a>`scipy.optimize.fsolve()[1]['r']` · `numpy.ndarray`
- [ ] <a id="optimize-fsolve-result-2"></a>`scipy.optimize.fsolve()[2]` · `int` · at `[2]`
- [ ] <a id="optimize-fsolve-result-3"></a>`scipy.optimize.fsolve()[3]` · `str` · at `[3]`
- [ ] <a id="optimize-fsolve-result-1-njev"></a>`scipy.optimize.fsolve()[1]['njev']` · `int`

<a id="section-optimize-leastsq"></a>

## [`scipy.optimize.leastsq`](../../reference/optimize.md#optimize-leastsq)

- [ ] <a id="optimize-leastsq-result-0"></a>`scipy.optimize.leastsq()[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-leastsq-result-1"></a>`scipy.optimize.leastsq()[1]` · `numpy.ndarray` · at `[1]`
- [ ] <a id="optimize-leastsq-result-2"></a>`scipy.optimize.leastsq()[2]` · `dict` · at `[2]`
- [ ] <a id="optimize-leastsq-result-2-fjac"></a>`scipy.optimize.leastsq()[2]['fjac']` · `numpy.ndarray`
- [ ] <a id="optimize-leastsq-result-2-fvec"></a>`scipy.optimize.leastsq()[2]['fvec']` · `numpy.ndarray`
- [ ] <a id="optimize-leastsq-result-2-ipvt"></a>`scipy.optimize.leastsq()[2]['ipvt']` · `numpy.ndarray`
- [ ] <a id="optimize-leastsq-result-2-nfev"></a>`scipy.optimize.leastsq()[2]['nfev']` · `int`
- [ ] <a id="optimize-leastsq-result-2-qtf"></a>`scipy.optimize.leastsq()[2]['qtf']` · `numpy.ndarray`
- [ ] <a id="optimize-leastsq-result-3"></a>`scipy.optimize.leastsq()[3]` · `str` · at `[3]`
- [ ] <a id="optimize-leastsq-result-4"></a>`scipy.optimize.leastsq()[4]` · `int` · at `[4]`

<a id="section-optimize-least-squares"></a>

## [`scipy.optimize.least_squares`](../../reference/optimize.md#optimize-least-squares)

- [ ] <a id="optimize-least-squares-result-active-mask"></a>`scipy.optimize.least_squares().active_mask` · `numpy.ndarray`
- [ ] <a id="optimize-least-squares-result-cost"></a>`scipy.optimize.least_squares().cost` · `numpy.float64`
- [ ] <a id="optimize-least-squares-result-fun"></a>`scipy.optimize.least_squares().fun` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-least-squares-result-grad"></a>`scipy.optimize.least_squares().grad` · `numpy.ndarray`
- [ ] <a id="optimize-least-squares-result-jac"></a>`scipy.optimize.least_squares().jac` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-jac)
- [ ] <a id="optimize-least-squares-result-message"></a>`scipy.optimize.least_squares().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-least-squares-result-nfev"></a>`scipy.optimize.least_squares().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-least-squares-result-njev"></a>`scipy.optimize.least_squares().njev` · `int` · `NoneType` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-njev)
- [ ] <a id="optimize-least-squares-result-optimality"></a>`scipy.optimize.least_squares().optimality` · `numpy.float64`
- [ ] <a id="optimize-least-squares-result-status"></a>`scipy.optimize.least_squares().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-least-squares-result-success"></a>`scipy.optimize.least_squares().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-least-squares-result-x"></a>`scipy.optimize.least_squares().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-lsq-linear"></a>

## [`scipy.optimize.lsq_linear`](../../reference/optimize.md#optimize-lsq-linear)

- [ ] <a id="optimize-lsq-linear-result-active-mask"></a>`scipy.optimize.lsq_linear().active_mask` · `numpy.ndarray`
- [ ] <a id="optimize-lsq-linear-result-cost"></a>`scipy.optimize.lsq_linear().cost` · `numpy.float64`
- [ ] <a id="optimize-lsq-linear-result-fun"></a>`scipy.optimize.lsq_linear().fun` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-lsq-linear-result-message"></a>`scipy.optimize.lsq_linear().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-lsq-linear-result-nit"></a>`scipy.optimize.lsq_linear().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-lsq-linear-result-optimality"></a>`scipy.optimize.lsq_linear().optimality` · `numpy.float64`
- [ ] <a id="optimize-lsq-linear-result-status"></a>`scipy.optimize.lsq_linear().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-lsq-linear-result-success"></a>`scipy.optimize.lsq_linear().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-lsq-linear-result-unbounded-sol"></a>`scipy.optimize.lsq_linear().unbounded_sol` · `tuple`
- [ ] <a id="optimize-lsq-linear-result-unbounded-sol-0"></a>`scipy.optimize.lsq_linear().unbounded_sol[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-lsq-linear-result-unbounded-sol-1"></a>`scipy.optimize.lsq_linear().unbounded_sol[1]` · `numpy.ndarray` · at `[1]`
- [ ] <a id="optimize-lsq-linear-result-unbounded-sol-2"></a>`scipy.optimize.lsq_linear().unbounded_sol[2]` · `numpy.int32` · at `[2]`
- [ ] <a id="optimize-lsq-linear-result-unbounded-sol-3"></a>`scipy.optimize.lsq_linear().unbounded_sol[3]` · `numpy.ndarray` · at `[3]`
- [ ] <a id="optimize-lsq-linear-result-x"></a>`scipy.optimize.lsq_linear().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-isotonic-regression"></a>

## [`scipy.optimize.isotonic_regression`](../../reference/optimize.md#optimize-isotonic-regression)

- [ ] <a id="optimize-isotonic-regression-result-blocks"></a>`scipy.optimize.isotonic_regression().blocks` · `numpy.ndarray`
- [ ] <a id="optimize-isotonic-regression-result-weights"></a>`scipy.optimize.isotonic_regression().weights` · `numpy.ndarray`
- [ ] <a id="optimize-isotonic-regression-result-x"></a>`scipy.optimize.isotonic_regression().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-linprog"></a>

## [`scipy.optimize.linprog`](../../reference/optimize.md#optimize-linprog)

- [ ] <a id="optimize-linprog-result-con"></a>`scipy.optimize.linprog().con` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-crossover-nit"></a>`scipy.optimize.linprog().crossover_nit` · `int`
- [ ] <a id="optimize-linprog-result-eqlin"></a>`scipy.optimize.linprog().eqlin` · `scipy.optimize._optimize.OptimizeResult` · [`scipy.optimize.OptimizeResult`](../../reference/optimize.md#optimize-optimizeresult)
- [ ] <a id="optimize-linprog-result-eqlin-marginals"></a>`scipy.optimize.linprog().eqlin.marginals` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-eqlin-residual"></a>`scipy.optimize.linprog().eqlin.residual` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-fun"></a>`scipy.optimize.linprog().fun` · `float` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-linprog-result-ineqlin"></a>`scipy.optimize.linprog().ineqlin` · `scipy.optimize._optimize.OptimizeResult` · [`scipy.optimize.OptimizeResult`](../../reference/optimize.md#optimize-optimizeresult)
- [ ] <a id="optimize-linprog-result-ineqlin-marginals"></a>`scipy.optimize.linprog().ineqlin.marginals` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-ineqlin-residual"></a>`scipy.optimize.linprog().ineqlin.residual` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-lower"></a>`scipy.optimize.linprog().lower` · `scipy.optimize._optimize.OptimizeResult` · [`scipy.optimize.OptimizeResult`](../../reference/optimize.md#optimize-optimizeresult)
- [ ] <a id="optimize-linprog-result-lower-marginals"></a>`scipy.optimize.linprog().lower.marginals` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-lower-residual"></a>`scipy.optimize.linprog().lower.residual` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-message"></a>`scipy.optimize.linprog().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-linprog-result-mip-dual-bound"></a>`scipy.optimize.linprog().mip_dual_bound` · `float`
- [ ] <a id="optimize-linprog-result-mip-gap"></a>`scipy.optimize.linprog().mip_gap` · `float`
- [ ] <a id="optimize-linprog-result-mip-node-count"></a>`scipy.optimize.linprog().mip_node_count` · `int`
- [ ] <a id="optimize-linprog-result-nit"></a>`scipy.optimize.linprog().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-linprog-result-slack"></a>`scipy.optimize.linprog().slack` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-status"></a>`scipy.optimize.linprog().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-linprog-result-success"></a>`scipy.optimize.linprog().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-linprog-result-upper"></a>`scipy.optimize.linprog().upper` · `scipy.optimize._optimize.OptimizeResult` · [`scipy.optimize.OptimizeResult`](../../reference/optimize.md#optimize-optimizeresult)
- [ ] <a id="optimize-linprog-result-upper-marginals"></a>`scipy.optimize.linprog().upper.marginals` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-upper-residual"></a>`scipy.optimize.linprog().upper.residual` · `numpy.ndarray`
- [ ] <a id="optimize-linprog-result-x"></a>`scipy.optimize.linprog().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-milp"></a>

## [`scipy.optimize.milp`](../../reference/optimize.md#optimize-milp)

- [ ] <a id="optimize-milp-result-fun"></a>`scipy.optimize.milp().fun` · `float` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-milp-result-message"></a>`scipy.optimize.milp().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-milp-result-mip-dual-bound"></a>`scipy.optimize.milp().mip_dual_bound` · `float`
- [ ] <a id="optimize-milp-result-mip-gap"></a>`scipy.optimize.milp().mip_gap` · `float`
- [ ] <a id="optimize-milp-result-mip-node-count"></a>`scipy.optimize.milp().mip_node_count` · `int`
- [ ] <a id="optimize-milp-result-status"></a>`scipy.optimize.milp().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-milp-result-success"></a>`scipy.optimize.milp().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-milp-result-x"></a>`scipy.optimize.milp().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-quadratic-assignment"></a>

## [`scipy.optimize.quadratic_assignment`](../../reference/optimize.md#optimize-quadratic-assignment)

- [ ] <a id="optimize-quadratic-assignment-result-col-ind"></a>`scipy.optimize.quadratic_assignment().col_ind` · `numpy.ndarray`
- [ ] <a id="optimize-quadratic-assignment-result-fun"></a>`scipy.optimize.quadratic_assignment().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-quadratic-assignment-result-nit"></a>`scipy.optimize.quadratic_assignment().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)

<a id="section-optimize-nnls"></a>

## [`scipy.optimize.nnls`](../../reference/optimize.md#optimize-nnls)

- [ ] <a id="optimize-nnls-result-0"></a>`scipy.optimize.nnls()[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-nnls-result-1"></a>`scipy.optimize.nnls()[1]` · `float` · at `[1]`

<a id="section-optimize-linear-sum-assignment"></a>

## [`scipy.optimize.linear_sum_assignment`](../../reference/optimize.md#optimize-linear-sum-assignment)

- [ ] <a id="optimize-linear-sum-assignment-result-0"></a>`scipy.optimize.linear_sum_assignment()[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-linear-sum-assignment-result-1"></a>`scipy.optimize.linear_sum_assignment()[1]` · `numpy.ndarray` · at `[1]`

<a id="section-optimize-basinhopping"></a>

## [`scipy.optimize.basinhopping`](../../reference/optimize.md#optimize-basinhopping)

- [ ] <a id="optimize-basinhopping-result-fun"></a>`scipy.optimize.basinhopping().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result"></a>`scipy.optimize.basinhopping().lowest_optimization_result` · `scipy.optimize._optimize.OptimizeResult` · [`scipy.optimize.OptimizeResult`](../../reference/optimize.md#optimize-optimizeresult)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-fun"></a>`scipy.optimize.basinhopping().lowest_optimization_result.fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-hess-inv"></a>`scipy.optimize.basinhopping().lowest_optimization_result.hess_inv` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-hess-inv)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-jac"></a>`scipy.optimize.basinhopping().lowest_optimization_result.jac` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-jac)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-message"></a>`scipy.optimize.basinhopping().lowest_optimization_result.message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-nfev"></a>`scipy.optimize.basinhopping().lowest_optimization_result.nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-nit"></a>`scipy.optimize.basinhopping().lowest_optimization_result.nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-njev"></a>`scipy.optimize.basinhopping().lowest_optimization_result.njev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-njev)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-status"></a>`scipy.optimize.basinhopping().lowest_optimization_result.status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-success"></a>`scipy.optimize.basinhopping().lowest_optimization_result.success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-basinhopping-result-lowest-optimization-result-x"></a>`scipy.optimize.basinhopping().lowest_optimization_result.x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)
- [ ] <a id="optimize-basinhopping-result-message"></a>`scipy.optimize.basinhopping().message` · `list` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-basinhopping-result-minimization-failures"></a>`scipy.optimize.basinhopping().minimization_failures` · `int`
- [ ] <a id="optimize-basinhopping-result-nfev"></a>`scipy.optimize.basinhopping().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-basinhopping-result-nit"></a>`scipy.optimize.basinhopping().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-basinhopping-result-njev"></a>`scipy.optimize.basinhopping().njev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-njev)
- [ ] <a id="optimize-basinhopping-result-success"></a>`scipy.optimize.basinhopping().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-basinhopping-result-x"></a>`scipy.optimize.basinhopping().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-differential-evolution"></a>

## [`scipy.optimize.differential_evolution`](../../reference/optimize.md#optimize-differential-evolution)

- [ ] <a id="optimize-differential-evolution-result-fun"></a>`scipy.optimize.differential_evolution().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-differential-evolution-result-jac"></a>`scipy.optimize.differential_evolution().jac` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-jac)
- [ ] <a id="optimize-differential-evolution-result-message"></a>`scipy.optimize.differential_evolution().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-differential-evolution-result-nfev"></a>`scipy.optimize.differential_evolution().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-differential-evolution-result-nit"></a>`scipy.optimize.differential_evolution().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-differential-evolution-result-population"></a>`scipy.optimize.differential_evolution().population` · `numpy.ndarray`
- [ ] <a id="optimize-differential-evolution-result-population-energies"></a>`scipy.optimize.differential_evolution().population_energies` · `numpy.ndarray`
- [ ] <a id="optimize-differential-evolution-result-success"></a>`scipy.optimize.differential_evolution().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-differential-evolution-result-x"></a>`scipy.optimize.differential_evolution().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-direct"></a>

## [`scipy.optimize.direct`](../../reference/optimize.md#optimize-direct)

- [ ] <a id="optimize-direct-result-fun"></a>`scipy.optimize.direct().fun` · `float` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-direct-result-message"></a>`scipy.optimize.direct().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-direct-result-nfev"></a>`scipy.optimize.direct().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-direct-result-nit"></a>`scipy.optimize.direct().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-direct-result-status"></a>`scipy.optimize.direct().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-direct-result-success"></a>`scipy.optimize.direct().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-direct-result-x"></a>`scipy.optimize.direct().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-dual-annealing"></a>

## [`scipy.optimize.dual_annealing`](../../reference/optimize.md#optimize-dual-annealing)

- [ ] <a id="optimize-dual-annealing-result-fun"></a>`scipy.optimize.dual_annealing().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-dual-annealing-result-message"></a>`scipy.optimize.dual_annealing().message` · `list` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-dual-annealing-result-nfev"></a>`scipy.optimize.dual_annealing().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-dual-annealing-result-nhev"></a>`scipy.optimize.dual_annealing().nhev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nhev)
- [ ] <a id="optimize-dual-annealing-result-nit"></a>`scipy.optimize.dual_annealing().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-dual-annealing-result-njev"></a>`scipy.optimize.dual_annealing().njev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-njev)
- [ ] <a id="optimize-dual-annealing-result-status"></a>`scipy.optimize.dual_annealing().status` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-status)
- [ ] <a id="optimize-dual-annealing-result-success"></a>`scipy.optimize.dual_annealing().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-dual-annealing-result-x"></a>`scipy.optimize.dual_annealing().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)

<a id="section-optimize-shgo"></a>

## [`scipy.optimize.shgo`](../../reference/optimize.md#optimize-shgo)

- [ ] <a id="optimize-shgo-result-fun"></a>`scipy.optimize.shgo().fun` · `numpy.float64` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-fun)
- [ ] <a id="optimize-shgo-result-funl"></a>`scipy.optimize.shgo().funl` · `numpy.ndarray`
- [ ] <a id="optimize-shgo-result-message"></a>`scipy.optimize.shgo().message` · `str` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-message)
- [ ] <a id="optimize-shgo-result-nfev"></a>`scipy.optimize.shgo().nfev` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nfev)
- [ ] <a id="optimize-shgo-result-nit"></a>`scipy.optimize.shgo().nit` · `int` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-nit)
- [ ] <a id="optimize-shgo-result-nlfev"></a>`scipy.optimize.shgo().nlfev` · `int`
- [ ] <a id="optimize-shgo-result-nlhev"></a>`scipy.optimize.shgo().nlhev` · `int`
- [ ] <a id="optimize-shgo-result-nljev"></a>`scipy.optimize.shgo().nljev` · `int`
- [ ] <a id="optimize-shgo-result-success"></a>`scipy.optimize.shgo().success` · `bool` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-success)
- [ ] <a id="optimize-shgo-result-x"></a>`scipy.optimize.shgo().x` · `numpy.ndarray` · [Member](../../objects/optimize/OptimizeResult.md#optimize-optimizeresult-x)
- [ ] <a id="optimize-shgo-result-xl"></a>`scipy.optimize.shgo().xl` · `numpy.ndarray`

<a id="section-optimize-fmin-l-bfgs-b"></a>

## [`scipy.optimize.fmin_l_bfgs_b`](../../reference/optimize.md#optimize-fmin-l-bfgs-b)

- [ ] <a id="optimize-fmin-l-bfgs-b-result-0"></a>`scipy.optimize.fmin_l_bfgs_b()[0]` · `numpy.ndarray` · at `[0]`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-1"></a>`scipy.optimize.fmin_l_bfgs_b()[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-2"></a>`scipy.optimize.fmin_l_bfgs_b()[2]` · `dict` · at `[2]`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-2-funcalls"></a>`scipy.optimize.fmin_l_bfgs_b()[2]['funcalls']` · `int`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-2-grad"></a>`scipy.optimize.fmin_l_bfgs_b()[2]['grad']` · `numpy.ndarray`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-2-nit"></a>`scipy.optimize.fmin_l_bfgs_b()[2]['nit']` · `int`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-2-task"></a>`scipy.optimize.fmin_l_bfgs_b()[2]['task']` · `str`
- [ ] <a id="optimize-fmin-l-bfgs-b-result-2-warnflag"></a>`scipy.optimize.fmin_l_bfgs_b()[2]['warnflag']` · `int`

<a id="section-optimize-elementwise-bracket-root"></a>

## [`scipy.optimize.elementwise.bracket_root`](../../reference/optimize.elementwise.md#optimize-elementwise-bracket-root)

- [ ] <a id="optimize-elementwise-bracket-root-result-bracket"></a>`scipy.optimize.elementwise.bracket_root().bracket` · `tuple`
- [ ] <a id="optimize-elementwise-bracket-root-result-bracket-0"></a>`scipy.optimize.elementwise.bracket_root().bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-bracket-root-result-bracket-1"></a>`scipy.optimize.elementwise.bracket_root().bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-bracket-root-result-f-bracket"></a>`scipy.optimize.elementwise.bracket_root().f_bracket` · `tuple`
- [ ] <a id="optimize-elementwise-bracket-root-result-f-bracket-0"></a>`scipy.optimize.elementwise.bracket_root().f_bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-bracket-root-result-f-bracket-1"></a>`scipy.optimize.elementwise.bracket_root().f_bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-bracket-root-result-nfev"></a>`scipy.optimize.elementwise.bracket_root().nfev` · `numpy.int32`
- [ ] <a id="optimize-elementwise-bracket-root-result-nit"></a>`scipy.optimize.elementwise.bracket_root().nit` · `numpy.int32`
- [ ] <a id="optimize-elementwise-bracket-root-result-status"></a>`scipy.optimize.elementwise.bracket_root().status` · `numpy.int32`
- [ ] <a id="optimize-elementwise-bracket-root-result-success"></a>`scipy.optimize.elementwise.bracket_root().success` · `numpy.bool`

<a id="section-optimize-elementwise-bracket-minimum"></a>

## [`scipy.optimize.elementwise.bracket_minimum`](../../reference/optimize.elementwise.md#optimize-elementwise-bracket-minimum)

- [ ] <a id="optimize-elementwise-bracket-minimum-result-bracket"></a>`scipy.optimize.elementwise.bracket_minimum().bracket` · `tuple`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-bracket-0"></a>`scipy.optimize.elementwise.bracket_minimum().bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-bracket-1"></a>`scipy.optimize.elementwise.bracket_minimum().bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-bracket-2"></a>`scipy.optimize.elementwise.bracket_minimum().bracket[2]` · `numpy.float64` · at `[2]`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-f-bracket"></a>`scipy.optimize.elementwise.bracket_minimum().f_bracket` · `tuple`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-f-bracket-0"></a>`scipy.optimize.elementwise.bracket_minimum().f_bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-f-bracket-1"></a>`scipy.optimize.elementwise.bracket_minimum().f_bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-f-bracket-2"></a>`scipy.optimize.elementwise.bracket_minimum().f_bracket[2]` · `numpy.float64` · at `[2]`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-nfev"></a>`scipy.optimize.elementwise.bracket_minimum().nfev` · `numpy.int32`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-nit"></a>`scipy.optimize.elementwise.bracket_minimum().nit` · `numpy.int32`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-status"></a>`scipy.optimize.elementwise.bracket_minimum().status` · `numpy.int32`
- [ ] <a id="optimize-elementwise-bracket-minimum-result-success"></a>`scipy.optimize.elementwise.bracket_minimum().success` · `numpy.bool`

<a id="section-optimize-elementwise-find-root"></a>

## [`scipy.optimize.elementwise.find_root`](../../reference/optimize.elementwise.md#optimize-elementwise-find-root)

- [ ] <a id="optimize-elementwise-find-root-result-bracket"></a>`scipy.optimize.elementwise.find_root().bracket` · `tuple`
- [ ] <a id="optimize-elementwise-find-root-result-bracket-0"></a>`scipy.optimize.elementwise.find_root().bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-find-root-result-bracket-1"></a>`scipy.optimize.elementwise.find_root().bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-find-root-result-f-bracket"></a>`scipy.optimize.elementwise.find_root().f_bracket` · `tuple`
- [ ] <a id="optimize-elementwise-find-root-result-f-bracket-0"></a>`scipy.optimize.elementwise.find_root().f_bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-find-root-result-f-bracket-1"></a>`scipy.optimize.elementwise.find_root().f_bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-find-root-result-f-x"></a>`scipy.optimize.elementwise.find_root().f_x` · `numpy.float64`
- [ ] <a id="optimize-elementwise-find-root-result-nfev"></a>`scipy.optimize.elementwise.find_root().nfev` · `numpy.int32`
- [ ] <a id="optimize-elementwise-find-root-result-nit"></a>`scipy.optimize.elementwise.find_root().nit` · `numpy.int32`
- [ ] <a id="optimize-elementwise-find-root-result-status"></a>`scipy.optimize.elementwise.find_root().status` · `numpy.int32`
- [ ] <a id="optimize-elementwise-find-root-result-success"></a>`scipy.optimize.elementwise.find_root().success` · `numpy.bool`
- [ ] <a id="optimize-elementwise-find-root-result-x"></a>`scipy.optimize.elementwise.find_root().x` · `numpy.float64`

<a id="section-optimize-elementwise-find-minimum"></a>

## [`scipy.optimize.elementwise.find_minimum`](../../reference/optimize.elementwise.md#optimize-elementwise-find-minimum)

- [ ] <a id="optimize-elementwise-find-minimum-result-bracket"></a>`scipy.optimize.elementwise.find_minimum().bracket` · `tuple`
- [ ] <a id="optimize-elementwise-find-minimum-result-bracket-0"></a>`scipy.optimize.elementwise.find_minimum().bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-find-minimum-result-bracket-1"></a>`scipy.optimize.elementwise.find_minimum().bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-find-minimum-result-bracket-2"></a>`scipy.optimize.elementwise.find_minimum().bracket[2]` · `numpy.float64` · at `[2]`
- [ ] <a id="optimize-elementwise-find-minimum-result-f-bracket"></a>`scipy.optimize.elementwise.find_minimum().f_bracket` · `tuple`
- [ ] <a id="optimize-elementwise-find-minimum-result-f-bracket-0"></a>`scipy.optimize.elementwise.find_minimum().f_bracket[0]` · `numpy.float64` · at `[0]`
- [ ] <a id="optimize-elementwise-find-minimum-result-f-bracket-1"></a>`scipy.optimize.elementwise.find_minimum().f_bracket[1]` · `numpy.float64` · at `[1]`
- [ ] <a id="optimize-elementwise-find-minimum-result-f-bracket-2"></a>`scipy.optimize.elementwise.find_minimum().f_bracket[2]` · `numpy.float64` · at `[2]`
- [ ] <a id="optimize-elementwise-find-minimum-result-f-x"></a>`scipy.optimize.elementwise.find_minimum().f_x` · `numpy.float64`
- [ ] <a id="optimize-elementwise-find-minimum-result-nfev"></a>`scipy.optimize.elementwise.find_minimum().nfev` · `numpy.int32`
- [ ] <a id="optimize-elementwise-find-minimum-result-nit"></a>`scipy.optimize.elementwise.find_minimum().nit` · `numpy.int32`
- [ ] <a id="optimize-elementwise-find-minimum-result-status"></a>`scipy.optimize.elementwise.find_minimum().status` · `numpy.int32`
- [ ] <a id="optimize-elementwise-find-minimum-result-success"></a>`scipy.optimize.elementwise.find_minimum().success` · `numpy.bool`
- [ ] <a id="optimize-elementwise-find-minimum-result-x"></a>`scipy.optimize.elementwise.find_minimum().x` · `numpy.float64`
