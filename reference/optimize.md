# Optimization and root finding (scipy.optimize)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.html) · [Audit guide](../guide.md)

[`scipy.optimize.cython_optimize`](optimize.cython_optimize.md) · [`scipy.optimize.elementwise`](optimize.elementwise.md)

Check objective, derivative and constraint conventions. Recompute the stopping test using the returned point and inspect failure results.

[Import paths](#section-import-paths) · [Functions and objects](#section-functions-and-objects) · [Optimization](#section-optimization) · [Least-squares and curve fitting](#section-least-squares-and-curve-fitting) · [Root finding](#section-root-finding) · [Linear programming / MILP](#section-linear-programming-milp) · [Assignment problems](#section-assignment-problems) · [Utilities](#section-utilities) · [Individual solver interfaces](#section-individual-solver-interfaces)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="optimize"></a>[`scipy.optimize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.html#module-scipy.optimize)

<a id="section-functions-and-objects"></a>

## Functions and objects

- [ ] <a id="optimize-show-options"></a>[`scipy.optimize.show_options`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.show_options.html#scipy.optimize.show_options) Match solver and method spellings to option names. Compare printed output and the returned text. [Options](../interfaces/modes/optimize.md#optimize-show-options-method-2opt)
- [ ] <a id="optimize-optimizeresult"></a>[`scipy.optimize.OptimizeResult`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.OptimizeResult.html#scipy.optimize.OptimizeResult) Compare mapping and attribute access to solver-specific fields and examine missing keys. [Members](../objects/optimize/OptimizeResult.md)
- [ ] <a id="optimize-optimizewarning"></a>[`scipy.optimize.OptimizeWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.OptimizeWarning.html#scipy.optimize.OptimizeWarning) Check the category and timing of warnings for unused options and ill-conditioned estimates. [Members](../objects/optimize/OptimizeWarning.md)

<a id="section-optimization"></a>

## Optimization

### Scalar functions optimization

- [ ] <a id="optimize-minimize-scalar"></a>[`scipy.optimize.minimize_scalar`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize_scalar.html#scipy.optimize.minimize_scalar) Verify bracket or bound handling, the stopping tolerance and the result at an endpoint optimum. [Inputs](../interfaces/inputs.md#optimize-minimize-scalar-options-maxiter) · [Options](../interfaces/modes/optimize.md#optimize-minimize-scalar-method-bounded) · [Results](../interfaces/results/optimize.md#optimize-minimize-scalar-result-fun) · [Solver options](../interfaces/solver-options.md#optimize-minimize-scalar-method-bounded-options-maxiter) · [Methods](../interfaces/solvers.md#optimize-minimize-scalar-method-bounded) · [Forms](../interfaces/variants.md#optimize-minimize-scalar-fun-callback)

### Local (multivariate) optimization

#### Drivers

- [ ] <a id="optimize-minimize"></a>[`scipy.optimize.minimize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) Trace dispatch, derivatives, tolerance translation and callback termination. Check stationarity and feasibility at the reported point. [Inputs](../interfaces/inputs.md#optimize-minimize-constraints-type) · [Options](../interfaces/modes/optimize.md#optimize-minimize-hess-2-point) · [Protocols](../interfaces/protocols.md#optimize-minimize-constraints-type) · [Results](../interfaces/results/optimize.md#optimize-minimize-result-final-simplex) · [Solver options](../interfaces/solver-options.md#optimize-minimize-method-bfgs-options-disp) · [Methods](../interfaces/solvers.md#optimize-minimize-method-bfgs) · [Forms](../interfaces/variants.md#optimize-minimize-callback-callback)

#### Constraints

- [ ] <a id="optimize-nonlinearconstraint"></a>[`scipy.optimize.NonlinearConstraint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NonlinearConstraint.html#scipy.optimize.NonlinearConstraint) Verify lower and upper residuals, broadcasting and feasibility rules for equalities and one-sided bounds. [Members](../objects/optimize/NonlinearConstraint.md) · [Options](../interfaces/modes/optimize.md#optimize-nonlinearconstraint-finite-diff-jac-sparsity-none) · [Forms](../interfaces/variants.md#optimize-nonlinearconstraint-fun-callback)
- [ ] <a id="optimize-linearconstraint"></a>[`scipy.optimize.LinearConstraint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.LinearConstraint.html#scipy.optimize.LinearConstraint) Verify lower and upper residuals, broadcasting and feasibility rules for equalities and one-sided bounds. [Members](../objects/optimize/LinearConstraint.md)

#### Variable bounds

- [ ] <a id="optimize-bounds"></a>[`scipy.optimize.Bounds`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.Bounds.html#scipy.optimize.Bounds) Verify lower and upper residuals, broadcasting and feasibility rules for equalities and one-sided bounds. [Members](../objects/optimize/Bounds.md)

#### Hessian updates

- [ ] <a id="optimize-bfgs"></a>[`scipy.optimize.BFGS`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BFGS.html#scipy.optimize.BFGS) Check the secant equation after an accepted update and the configured response to inadequate curvature. [Members](../objects/optimize/BFGS.md) · [Options](../interfaces/modes/optimize.md#optimize-bfgs-exception-strategy-damp-update)
- [ ] <a id="optimize-sr1"></a>[`scipy.optimize.SR1`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.SR1.html#scipy.optimize.SR1) Check the secant equation after an accepted update and the configured response to inadequate curvature. [Members](../objects/optimize/SR1.md) · [Options](../interfaces/modes/optimize.md#optimize-sr1-init-scale-auto)

### Global optimization

- [ ] <a id="optimize-basinhopping"></a>[`scipy.optimize.basinhopping`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.basinhopping.html#scipy.optimize.basinhopping) Trace proposals, local minimization, acceptance tests and the best solution across seeded steps. [Inputs](../interfaces/inputs.md#optimize-basinhopping-minimizer-kwargs-method) · [Options](../interfaces/modes/optimize.md#optimize-basinhopping-rng-none) · [Protocols](../interfaces/protocols.md#optimize-basinhopping-take-step-stepsize) · [Results](../interfaces/results/optimize.md#optimize-basinhopping-result-fun) · [Forms](../interfaces/variants.md#optimize-basinhopping-accept-test-callback)
- [ ] <a id="optimize-brute"></a>[`scipy.optimize.brute`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.brute.html#scipy.optimize.brute) Enumerate the grid explicitly and distinguish the grid minimizer from optional local refinement. [Forms](../interfaces/variants.md#optimize-brute-finish-callback)
- [ ] <a id="optimize-differential-evolution"></a>[`scipy.optimize.differential_evolution`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.differential_evolution.html#scipy.optimize.differential_evolution) Check mutation, crossover, bound repair and seeded population updates under each evaluation mode. [Options](../interfaces/modes/optimize.md#optimize-differential-evolution-init-halton) · [Results](../interfaces/results/optimize.md#optimize-differential-evolution-result-fun) · [Forms](../interfaces/variants.md#optimize-differential-evolution-callback-callback)
- [ ] <a id="optimize-shgo"></a>[`scipy.optimize.shgo`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) Recompute objective and feasibility at each local minimizer and inspect termination on a bounded domain. [Inputs](../interfaces/inputs.md#optimize-shgo-minimizer-kwargs-method) · [Results](../interfaces/results/optimize.md#optimize-shgo-result-fun) · [Forms](../interfaces/variants.md#optimize-shgo-callback-callback)
- [ ] <a id="optimize-dual-annealing"></a>[`scipy.optimize.dual_annealing`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.dual_annealing.html#scipy.optimize.dual_annealing) Follow the seeded trial sequence, acceptance rule, restart threshold and local search bounds. [Options](../interfaces/modes/optimize.md#optimize-dual-annealing-rng-none) · [Results](../interfaces/results/optimize.md#optimize-dual-annealing-result-fun) · [Forms](../interfaces/variants.md#optimize-dual-annealing-callback-callback)
- [ ] <a id="optimize-direct"></a>[`scipy.optimize.direct`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.direct.html#scipy.optimize.direct) Check that sampled rectangle centers remain feasible and that the returned value matches the best evaluation. [Results](../interfaces/results/optimize.md#optimize-direct-result-fun) · [Forms](../interfaces/variants.md#optimize-direct-callback-callback)

<a id="section-least-squares-and-curve-fitting"></a>

## Least-squares and curve fitting

### Nonlinear least-squares

- [ ] <a id="optimize-least-squares"></a>[`scipy.optimize.least_squares`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.least_squares.html#scipy.optimize.least_squares) Compare residual and Jacobian shapes, robust cost, active bounds and optimality for each algorithm. [Options](../interfaces/modes/optimize.md#optimize-least-squares-jac-2-point) · [Results](../interfaces/results/optimize.md#optimize-least-squares-result-active-mask) · [Forms](../interfaces/variants.md#optimize-least-squares-callback-callback)

### Linear least-squares

- [ ] <a id="optimize-nnls"></a>[`scipy.optimize.nnls`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.nnls.html#scipy.optimize.nnls) Check primal nonnegativity and complementarity with the least-squares gradient. [Results](../interfaces/results/optimize.md#optimize-nnls-result-0)
- [ ] <a id="optimize-lsq-linear"></a>[`scipy.optimize.lsq_linear`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.lsq_linear.html#scipy.optimize.lsq_linear) Compare active-set status with the signs of the gradient at both bounds. [Options](../interfaces/modes/optimize.md#optimize-lsq-linear-lsmr-tol-auto) · [Results](../interfaces/results/optimize.md#optimize-lsq-linear-result-active-mask) · [Forms](../interfaces/variants.md#optimize-lsq-linear-a-callback)
- [ ] <a id="optimize-isotonic-regression"></a>[`scipy.optimize.isotonic_regression`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.isotonic_regression.html#scipy.optimize.isotonic_regression) Check block membership, weighted means and monotone order, including ties. [Results](../interfaces/results/optimize.md#optimize-isotonic-regression-result-blocks)

### Curve fitting

- [ ] <a id="optimize-curve-fit"></a>[`scipy.optimize.curve_fit`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.curve_fit.html#scipy.optimize.curve_fit) Reconstruct the weighted residuals and compare covariance scaling for absolute and relative uncertainty. [Options](../interfaces/modes/optimize.md#optimize-curve-fit-method-dogbox) · [Results](../interfaces/results/optimize.md#optimize-curve-fit-result-0) · [Forms](../interfaces/variants.md#optimize-curve-fit-f-callback)

<a id="section-root-finding"></a>

## Root finding

### Scalar functions

#### Scalar roots

- [ ] <a id="optimize-root-scalar"></a>[`scipy.optimize.root_scalar`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.root_scalar.html#scipy.optimize.root_scalar) Check method selection from bracket, starts and derivatives. Confirm the returned root and termination status. [Results](../interfaces/results/optimize.md#optimize-root-scalar-result-converged) · [Solver options](../interfaces/solver-options.md#optimize-root-scalar-method-bisect-args) · [Methods](../interfaces/solvers.md#optimize-root-scalar-method-bisect) · [Forms](../interfaces/variants.md#optimize-root-scalar-f-callback)
- [ ] <a id="optimize-brentq"></a>[`scipy.optimize.brentq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.brentq.html#scipy.optimize.brentq) Verify the initial sign condition, endpoint roots, tolerance and failure reporting on a continuous example. [Results](../interfaces/results/optimize.md#optimize-brentq-result-0) · [Forms](../interfaces/variants.md#optimize-brentq-f-callback)
- [ ] <a id="optimize-brenth"></a>[`scipy.optimize.brenth`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.brenth.html#scipy.optimize.brenth) Verify the initial sign condition, endpoint roots, tolerance and failure reporting on a continuous example. [Results](../interfaces/results/optimize.md#optimize-brenth-result-0) · [Forms](../interfaces/variants.md#optimize-brenth-f-callback)
- [ ] <a id="optimize-ridder"></a>[`scipy.optimize.ridder`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.ridder.html#scipy.optimize.ridder) Verify the initial sign condition, endpoint roots, tolerance and failure reporting on a continuous example. [Results](../interfaces/results/optimize.md#optimize-ridder-result-0) · [Forms](../interfaces/variants.md#optimize-ridder-f-callback)
- [ ] <a id="optimize-bisect"></a>[`scipy.optimize.bisect`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.bisect.html#scipy.optimize.bisect) Verify the initial sign condition, endpoint roots, tolerance and failure reporting on a continuous example. [Results](../interfaces/results/optimize.md#optimize-bisect-result-0) · [Forms](../interfaces/variants.md#optimize-bisect-f-callback)
- [ ] <a id="optimize-newton"></a>[`scipy.optimize.newton`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton.html#scipy.optimize.newton) Compare Newton, secant and Halley branches, including zero derivatives and per-element convergence. [Results](../interfaces/results/optimize.md#optimize-newton-result-0) · [Forms](../interfaces/variants.md#optimize-newton-fprime-callback)
- [ ] <a id="optimize-toms748"></a>[`scipy.optimize.toms748`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.toms748.html#scipy.optimize.toms748) Verify the initial sign condition, endpoint roots, tolerance and failure reporting on a continuous example. [Results](../interfaces/results/optimize.md#optimize-toms748-result-0) · [Forms](../interfaces/variants.md#optimize-toms748-f-callback)
- [ ] <a id="optimize-rootresults"></a>[`scipy.optimize.RootResults`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.RootResults.html#scipy.optimize.RootResults) Reconcile method, convergence, flag and function-call data with a recorded iteration trace. [Members](../objects/optimize/RootResults.md)

#### Fixed points

- [ ] <a id="optimize-fixed-point"></a>[`scipy.optimize.fixed_point`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fixed_point.html#scipy.optimize.fixed_point) Substitute the iterate in the original map and compare accelerated and direct iteration. [Options](../interfaces/modes/optimize.md#optimize-fixed-point-method-del2) · [Forms](../interfaces/variants.md#optimize-fixed-point-func-callback)

### Multidimensional

- [ ] <a id="optimize-root"></a>[`scipy.optimize.root`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.root.html#scipy.optimize.root) Check residual size and method-specific termination even when the reported step is small. [Options](../interfaces/modes/optimize.md#optimize-root-method-anderson-line-search-none) · [Results](../interfaces/results/optimize.md#optimize-root-result-fjac) · [Solver options](../interfaces/solver-options.md#optimize-root-method-anderson-options-nit) · [Methods](../interfaces/solvers.md#optimize-root-method-anderson) · [Forms](../interfaces/variants.md#optimize-root-callback-callback)

<a id="section-linear-programming-milp"></a>

## Linear programming / MILP

### Programming solvers

- [ ] <a id="optimize-milp"></a>[`scipy.optimize.milp`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.milp.html#scipy.optimize.milp) Enumerate a bounded integer example. Check integrality, constraints, objective and reported gap. [Inputs](../interfaces/inputs.md#optimize-milp-options-disp) · [Results](../interfaces/results/optimize.md#optimize-milp-result-fun)
- [ ] <a id="optimize-linprog"></a>[`scipy.optimize.linprog`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) Recompute slack and equality residuals and compare marginal signs with small changes to a right-hand side. [Inputs](../interfaces/inputs.md#optimize-linprog-callback-x) · [Options](../interfaces/modes/optimize.md#optimize-linprog-method-interior-point-permc-spec-colamd) · [Results](../interfaces/results/optimize.md#optimize-linprog-result-con) · [Solver options](../interfaces/solver-options.md#optimize-linprog-method-highs-ds-options-maxiter) · [Methods](../interfaces/solvers.md#optimize-linprog-method-highs-ds) · [Forms](../interfaces/variants.md#optimize-linprog-callback-callback)

### Callbacks

- [ ] <a id="optimize-linprog-verbose-callback"></a>[`scipy.optimize.linprog_verbose_callback`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) Capture the phase and completion output associated with a known iteration record. [Inputs](../interfaces/inputs.md#optimize-linprog-verbose-callback-res-x)

<a id="section-assignment-problems"></a>

## Assignment problems

- [ ] <a id="optimize-linear-sum-assignment"></a>[`scipy.optimize.linear_sum_assignment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linear_sum_assignment.html#scipy.optimize.linear_sum_assignment) Enumerate feasible matchings of a rectangular cost matrix for both objective directions. [Results](../interfaces/results/optimize.md#optimize-linear-sum-assignment-result-0)
- [ ] <a id="optimize-quadratic-assignment"></a>[`scipy.optimize.quadratic_assignment`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.quadratic_assignment.html#scipy.optimize.quadratic_assignment) Check that the result is a permutation, preserves fixed matches and yields the reported objective. [Inputs](../interfaces/inputs.md#optimize-quadratic-assignment-options-maximize) · [Options](../interfaces/modes/optimize.md#optimize-quadratic-assignment-method-2opt-method-2opt) · [Results](../interfaces/results/optimize.md#optimize-quadratic-assignment-result-col-ind) · [Solver options](../interfaces/solver-options.md#optimize-quadratic-assignment-method-2opt-options-maximize) · [Methods](../interfaces/solvers.md#optimize-quadratic-assignment-method-2opt)

<a id="section-utilities"></a>

## Utilities

### Finite-difference approximation

- [ ] <a id="optimize-approx-fprime"></a>[`scipy.optimize.approx_fprime`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.approx_fprime.html#scipy.optimize.approx_fprime) Compare coordinate and directional differences with exact derivatives at multiple step sizes. [Forms](../interfaces/variants.md#optimize-approx-fprime-f-callback)
- [ ] <a id="optimize-check-grad"></a>[`scipy.optimize.check_grad`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.check_grad.html#scipy.optimize.check_grad) Compare coordinate and directional differences with exact derivatives at multiple step sizes. [Options](../interfaces/modes/optimize.md#optimize-check-grad-direction-all) · [Forms](../interfaces/variants.md#optimize-check-grad-func-callback)

### Line search

- [ ] <a id="optimize-bracket"></a>[`scipy.optimize.bracket`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.bracket.html#scipy.optimize.bracket) Check the order and objective inequalities of the final points and the evaluation limit. [Forms](../interfaces/variants.md#optimize-bracket-func-callback)
- [ ] <a id="optimize-line-search"></a>[`scipy.optimize.line_search`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.line_search.html#scipy.optimize.line_search) Verify sufficient decrease and curvature using the returned step and gradient evaluation. [Forms](../interfaces/variants.md#optimize-line-search-extra-condition-callback)

### Hessian approximation

- [ ] <a id="optimize-lbfgsinvhessproduct"></a>[`scipy.optimize.LbfgsInvHessProduct`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.LbfgsInvHessProduct.html#scipy.optimize.LbfgsInvHessProduct) Compare operator products with explicit application of the stored correction pairs. [Members](../objects/optimize/LbfgsInvHessProduct.md)
- [ ] <a id="optimize-hessianupdatestrategy"></a>[`scipy.optimize.HessianUpdateStrategy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.HessianUpdateStrategy.html#scipy.optimize.HessianUpdateStrategy) Trace initialization, shape validation, skip behavior and matrix products across updates. [Members](../objects/optimize/HessianUpdateStrategy.md)

### Benchmark problems

- [ ] <a id="optimize-rosen"></a>[`scipy.optimize.rosen`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.rosen.html#scipy.optimize.rosen) Verify derivatives by directional differences and compare the Hessian product with matrix multiplication. [Array API](../interfaces/dispatch.md#optimize-rosen-array-api)
- [ ] <a id="optimize-rosen-der"></a>[`scipy.optimize.rosen_der`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.rosen_der.html#scipy.optimize.rosen_der) Verify derivatives by directional differences and compare the Hessian product with matrix multiplication. [Array API](../interfaces/dispatch.md#optimize-rosen-der-array-api)
- [ ] <a id="optimize-rosen-hess"></a>[`scipy.optimize.rosen_hess`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.rosen_hess.html#scipy.optimize.rosen_hess) Verify derivatives by directional differences and compare the Hessian product with matrix multiplication. [Array API](../interfaces/dispatch.md#optimize-rosen-hess-array-api)
- [ ] <a id="optimize-rosen-hess-prod"></a>[`scipy.optimize.rosen_hess_prod`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.rosen_hess_prod.html#scipy.optimize.rosen_hess_prod) Verify derivatives by directional differences and compare the Hessian product with matrix multiplication. [Array API](../interfaces/dispatch.md#optimize-rosen-hess-prod-array-api)

<a id="section-individual-solver-interfaces"></a>

## Individual solver interfaces

### Optimization

#### Unconstrained methods

- [ ] <a id="optimize-fmin"></a>[`scipy.optimize.fmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin.html#scipy.optimize.fmin) Check the stopping test, evaluation trace, callback arguments and optional output tuple on a quadratic. [Forms](../interfaces/variants.md#optimize-fmin-callback-callback)
- [ ] <a id="optimize-fmin-powell"></a>[`scipy.optimize.fmin_powell`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_powell.html#scipy.optimize.fmin_powell) Check the stopping test, evaluation trace, callback arguments and optional output tuple on a quadratic. [Forms](../interfaces/variants.md#optimize-fmin-powell-callback-callback)
- [ ] <a id="optimize-fmin-cg"></a>[`scipy.optimize.fmin_cg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_cg.html#scipy.optimize.fmin_cg) Check the stopping test, evaluation trace, callback arguments and optional output tuple on a quadratic. [Forms](../interfaces/variants.md#optimize-fmin-cg-callback-callback)
- [ ] <a id="optimize-fmin-bfgs"></a>[`scipy.optimize.fmin_bfgs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_bfgs.html#scipy.optimize.fmin_bfgs) Check the stopping test, evaluation trace, callback arguments and optional output tuple on a quadratic. [Forms](../interfaces/variants.md#optimize-fmin-bfgs-callback-callback)
- [ ] <a id="optimize-fmin-ncg"></a>[`scipy.optimize.fmin_ncg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_ncg.html#scipy.optimize.fmin_ncg) Check the stopping test, evaluation trace, callback arguments and optional output tuple on a quadratic. [Forms](../interfaces/variants.md#optimize-fmin-ncg-callback-callback)

#### Constrained methods

- [ ] <a id="optimize-fmin-l-bfgs-b"></a>[`scipy.optimize.fmin_l_bfgs_b`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_l_bfgs_b.html#scipy.optimize.fmin_l_bfgs_b) Verify feasibility and the interpretation of status codes on an optimum at a constraint. [Results](../interfaces/results/optimize.md#optimize-fmin-l-bfgs-b-result-0) · [Forms](../interfaces/variants.md#optimize-fmin-l-bfgs-b-callback-callback)
- [ ] <a id="optimize-fmin-tnc"></a>[`scipy.optimize.fmin_tnc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_tnc.html#scipy.optimize.fmin_tnc) Verify feasibility and the interpretation of status codes on an optimum at a constraint. [Forms](../interfaces/variants.md#optimize-fmin-tnc-callback-callback)
- [ ] <a id="optimize-fmin-cobyla"></a>[`scipy.optimize.fmin_cobyla`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_cobyla.html#scipy.optimize.fmin_cobyla) Verify feasibility and the interpretation of status codes on an optimum at a constraint. [Options](../interfaces/modes/optimize.md#optimize-fmin-cobyla-disp-0) · [Forms](../interfaces/variants.md#optimize-fmin-cobyla-callback-callback)
- [ ] <a id="optimize-fmin-slsqp"></a>[`scipy.optimize.fmin_slsqp`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fmin_slsqp.html#scipy.optimize.fmin_slsqp) Verify feasibility and the interpretation of status codes on an optimum at a constraint. [Forms](../interfaces/variants.md#optimize-fmin-slsqp-callback-callback)

#### Scalar methods

- [ ] <a id="optimize-fminbound"></a>[`scipy.optimize.fminbound`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fminbound.html#scipy.optimize.fminbound) Track interval reduction and compare the result with an analytically known scalar optimum. [Forms](../interfaces/variants.md#optimize-fminbound-func-callback)
- [ ] <a id="optimize-brent"></a>[`scipy.optimize.brent`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.brent.html#scipy.optimize.brent) Track interval reduction and compare the result with an analytically known scalar optimum. [Forms](../interfaces/variants.md#optimize-brent-func-callback)
- [ ] <a id="optimize-golden"></a>[`scipy.optimize.golden`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.golden.html#scipy.optimize.golden) Track interval reduction and compare the result with an analytically known scalar optimum. [Forms](../interfaces/variants.md#optimize-golden-func-callback)

### Least-squares

- [ ] <a id="optimize-leastsq"></a>[`scipy.optimize.leastsq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.leastsq.html#scipy.optimize.leastsq) Reconstruct residuals and inspect the returned Jacobian factors and termination flag. [Results](../interfaces/results/optimize.md#optimize-leastsq-result-0) · [Forms](../interfaces/variants.md#optimize-leastsq-dfun-callback)

### Root finding

#### Systems of equations

- [ ] <a id="optimize-fsolve"></a>[`scipy.optimize.fsolve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.fsolve.html#scipy.optimize.fsolve) Reconstruct residuals and inspect the returned Jacobian factors and termination flag. [Results](../interfaces/results/optimize.md#optimize-fsolve-result-0) · [Forms](../interfaces/variants.md#optimize-fsolve-fprime-callback)
- [ ] <a id="optimize-broyden1"></a>[`scipy.optimize.broyden1`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden1.html#scipy.optimize.broyden1) Test the Jacobian approximation and rank controls on a system with an explicit linearization. [Options](../interfaces/modes/optimize.md#optimize-broyden1-line-search-none) · [Forms](../interfaces/variants.md#optimize-broyden1-f-callback)
- [ ] <a id="optimize-broyden2"></a>[`scipy.optimize.broyden2`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.broyden2.html#scipy.optimize.broyden2) Test the Jacobian approximation and rank controls on a system with an explicit linearization. [Options](../interfaces/modes/optimize.md#optimize-broyden2-line-search-none) · [Forms](../interfaces/variants.md#optimize-broyden2-f-callback)
- [ ] <a id="optimize-noconvergence"></a>[`scipy.optimize.NoConvergence`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.NoConvergence.html#scipy.optimize.NoConvergence) Check the attached iterate and residual after exhausting the iteration budget. [Members](../objects/optimize/NoConvergence.md)

#### Inexact Newton methods

- [ ] <a id="optimize-newton-krylov"></a>[`scipy.optimize.newton_krylov`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.newton_krylov.html#scipy.optimize.newton_krylov) Compare Jacobian-vector or inverse actions with a small dense system and inspect preconditioner updates. [Options](../interfaces/modes/optimize.md#optimize-newton-krylov-line-search-none) · [Forms](../interfaces/variants.md#optimize-newton-krylov-f-callback)
- [ ] <a id="optimize-anderson"></a>[`scipy.optimize.anderson`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.anderson.html#scipy.optimize.anderson) Check the residual history and regularization when successive differences are dependent. [Options](../interfaces/modes/optimize.md#optimize-anderson-line-search-none) · [Forms](../interfaces/variants.md#optimize-anderson-f-callback)
- [ ] <a id="optimize-broydenfirst"></a>[`scipy.optimize.BroydenFirst`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.BroydenFirst.html#scipy.optimize.BroydenFirst) Test the Jacobian approximation and rank controls on a system with an explicit linearization. [Members](../objects/optimize/BroydenFirst.md) · [Options](../interfaces/modes/optimize.md#optimize-broydenfirst-reduction-method-restart)
- [ ] <a id="optimize-inversejacobian"></a>[`scipy.optimize.InverseJacobian`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.InverseJacobian.html#scipy.optimize.InverseJacobian) Compare Jacobian-vector or inverse actions with a small dense system and inspect preconditioner updates. [Members](../objects/optimize/InverseJacobian.md)
- [ ] <a id="optimize-krylovjacobian"></a>[`scipy.optimize.KrylovJacobian`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.KrylovJacobian.html#scipy.optimize.KrylovJacobian) Compare Jacobian-vector or inverse actions with a small dense system and inspect preconditioner updates. [Members](../objects/optimize/KrylovJacobian.md) · [Options](../interfaces/modes/optimize.md#optimize-krylovjacobian-method-bicgstab) · [Forms](../interfaces/variants.md#optimize-krylovjacobian-inner-m-callback)

#### Jacobian approximations

- [ ] <a id="optimize-excitingmixing"></a>[`scipy.optimize.excitingmixing`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.excitingmixing.html#scipy.optimize.excitingmixing) Verify the step direction and scaling for residuals of known sign. [Options](../interfaces/modes/optimize.md#optimize-excitingmixing-line-search-none) · [Forms](../interfaces/variants.md#optimize-excitingmixing-f-callback)
- [ ] <a id="optimize-linearmixing"></a>[`scipy.optimize.linearmixing`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linearmixing.html#scipy.optimize.linearmixing) Verify the step direction and scaling for residuals of known sign. [Options](../interfaces/modes/optimize.md#optimize-linearmixing-line-search-none) · [Forms](../interfaces/variants.md#optimize-linearmixing-f-callback)
- [ ] <a id="optimize-diagbroyden"></a>[`scipy.optimize.diagbroyden`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.diagbroyden.html#scipy.optimize.diagbroyden) Test the Jacobian approximation and rank controls on a system with an explicit linearization. [Options](../interfaces/modes/optimize.md#optimize-diagbroyden-line-search-none) · [Forms](../interfaces/variants.md#optimize-diagbroyden-f-callback)
