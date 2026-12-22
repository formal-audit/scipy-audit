# Keywords, nested options and callback fields

[All topics](../README.md) · [Audit guide](../guide.md)

[scipy.integrate.solve_ivp](#section-integrate-solve-ivp) · [scipy.io.loadmat](#section-io-loadmat) · [scipy.optimize.basinhopping](#section-optimize-basinhopping) · [scipy.optimize.linprog](#section-optimize-linprog) · [scipy.optimize.linprog_verbose_callback](#section-optimize-linprog-verbose-callback) · [scipy.optimize.milp](#section-optimize-milp) · [scipy.optimize.minimize](#section-optimize-minimize) · [scipy.optimize.minimize_scalar](#section-optimize-minimize-scalar) · [scipy.optimize.quadratic_assignment](#section-optimize-quadratic-assignment) · [scipy.optimize.shgo](#section-optimize-shgo) · [scipy.sparse.linalg.use_solver](#section-sparse-linalg-use-solver) · [scipy.spatial.voronoi_plot_2d](#section-spatial-voronoi-plot-2d) · [scipy.special.seterr](#section-special-seterr) · [scipy.stats.boxcox](#section-stats-boxcox) · [scipy.stats.boxcox_normmax](#section-stats-boxcox-normmax) · [scipy.stats.fit](#section-stats-fit)

<a id="section-integrate-solve-ivp"></a>

## [`scipy.integrate.solve_ivp`](../reference/integrate.md#integrate-solve-ivp)

- [ ] <a id="integrate-solve-ivp-first-step"></a>[`scipy.integrate.solve_ivp(first_step=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `float or None, optional`
- [ ] <a id="integrate-solve-ivp-max-step"></a>[`scipy.integrate.solve_ivp(max_step=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `float, optional`
- [ ] <a id="integrate-solve-ivp-rtol"></a>[`scipy.integrate.solve_ivp(rtol=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `float or array_like, optional`
- [ ] <a id="integrate-solve-ivp-atol"></a>[`scipy.integrate.solve_ivp(atol=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `float or array_like, optional`
- [ ] <a id="integrate-solve-ivp-jac"></a>[`scipy.integrate.solve_ivp(jac=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `array_like, sparse_matrix, callable or None, optional`
- [ ] <a id="integrate-solve-ivp-jac-sparsity"></a>[`scipy.integrate.solve_ivp(jac_sparsity=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `array_like, sparse matrix or None, optional`
- [ ] <a id="integrate-solve-ivp-lband"></a>[`scipy.integrate.solve_ivp(lband=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `int or None, optional`
- [ ] <a id="integrate-solve-ivp-uband"></a>[`scipy.integrate.solve_ivp(uband=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `int or None, optional`
- [ ] <a id="integrate-solve-ivp-min-step"></a>[`scipy.integrate.solve_ivp(min_step=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) · keyword · `float, optional`

<a id="section-io-loadmat"></a>

## [`scipy.io.loadmat`](../reference/io.md#io-loadmat)

- [ ] <a id="io-loadmat-byte-order"></a>[`scipy.io.loadmat(byte_order=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `str or None, optional`
- [ ] <a id="io-loadmat-mat-dtype"></a>[`scipy.io.loadmat(mat_dtype=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `bool, optional`
- [ ] <a id="io-loadmat-squeeze-me"></a>[`scipy.io.loadmat(squeeze_me=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `bool, optional`
- [ ] <a id="io-loadmat-chars-as-strings"></a>[`scipy.io.loadmat(chars_as_strings=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `bool, optional`
- [ ] <a id="io-loadmat-matlab-compatible"></a>[`scipy.io.loadmat(matlab_compatible=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `bool, optional`
- [ ] <a id="io-loadmat-struct-as-record"></a>[`scipy.io.loadmat(struct_as_record=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `bool, optional`
- [ ] <a id="io-loadmat-verify-compressed-data-integrity"></a>[`scipy.io.loadmat(verify_compressed_data_integrity=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `bool, optional`
- [ ] <a id="io-loadmat-variable-names"></a>[`scipy.io.loadmat(variable_names=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `None or sequence`
- [ ] <a id="io-loadmat-simplify-cells"></a>[`scipy.io.loadmat(simplify_cells=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `False, optional`
- [ ] <a id="io-loadmat-uint16-codec"></a>[`scipy.io.loadmat(uint16_codec=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) · keyword · `str, optional`

<a id="section-optimize-basinhopping"></a>

## [`scipy.optimize.basinhopping`](../reference/optimize.md#optimize-basinhopping)

- [ ] <a id="optimize-basinhopping-minimizer-kwargs-method"></a>[`scipy.optimize.basinhopping.minimizer_kwargs['method']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.basinhopping.html#scipy.optimize.basinhopping) · mapping key · `str`
- [ ] <a id="optimize-basinhopping-minimizer-kwargs-args"></a>[`scipy.optimize.basinhopping.minimizer_kwargs['args']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.basinhopping.html#scipy.optimize.basinhopping) · mapping key · `tuple`

<a id="section-optimize-linprog"></a>

## [`scipy.optimize.linprog`](../reference/optimize.md#optimize-linprog)

- [ ] <a id="optimize-linprog-callback-x"></a>[`scipy.optimize.linprog(callback.x)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `1-D array`
- [ ] <a id="optimize-linprog-callback-fun"></a>[`scipy.optimize.linprog(callback.fun)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `float`
- [ ] <a id="optimize-linprog-callback-success"></a>[`scipy.optimize.linprog(callback.success)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `bool`
- [ ] <a id="optimize-linprog-callback-slack"></a>[`scipy.optimize.linprog(callback.slack)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `1-D array`
- [ ] <a id="optimize-linprog-callback-con"></a>[`scipy.optimize.linprog(callback.con)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `1-D array`
- [ ] <a id="optimize-linprog-callback-phase"></a>[`scipy.optimize.linprog(callback.phase)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `int`
- [ ] <a id="optimize-linprog-callback-status"></a>[`scipy.optimize.linprog(callback.status)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `int`
- [ ] <a id="optimize-linprog-callback-nit"></a>[`scipy.optimize.linprog(callback.nit)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `int`
- [ ] <a id="optimize-linprog-callback-message"></a>[`scipy.optimize.linprog(callback.message)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · callback field · `str`
- [ ] <a id="optimize-linprog-options-maxiter"></a>[`scipy.optimize.linprog.options['maxiter']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `int`
- [ ] <a id="optimize-linprog-options-disp"></a>[`scipy.optimize.linprog.options['disp']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `bool`
- [ ] <a id="optimize-linprog-options-presolve"></a>[`scipy.optimize.linprog.options['presolve']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `bool`
- [ ] <a id="optimize-linprog-options-tol"></a>[`scipy.optimize.linprog.options['tol']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `float`
- [ ] <a id="optimize-linprog-options-autoscale"></a>[`scipy.optimize.linprog.options['autoscale']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `bool`
- [ ] <a id="optimize-linprog-options-rr"></a>[`scipy.optimize.linprog.options['rr']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `bool`
- [ ] <a id="optimize-linprog-options-rr-method"></a>[`scipy.optimize.linprog.options['rr_method']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog.html#scipy.optimize.linprog) · mapping key · `str`

<a id="section-optimize-linprog-verbose-callback"></a>

## [`scipy.optimize.linprog_verbose_callback`](../reference/optimize.md#optimize-linprog-verbose-callback)

- [ ] <a id="optimize-linprog-verbose-callback-res-x"></a>[`scipy.optimize.linprog_verbose_callback(res.x)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `1-D array`
- [ ] <a id="optimize-linprog-verbose-callback-res-fun"></a>[`scipy.optimize.linprog_verbose_callback(res.fun)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `float`
- [ ] <a id="optimize-linprog-verbose-callback-res-success"></a>[`scipy.optimize.linprog_verbose_callback(res.success)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `bool`
- [ ] <a id="optimize-linprog-verbose-callback-res-slack"></a>[`scipy.optimize.linprog_verbose_callback(res.slack)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `1-D array`
- [ ] <a id="optimize-linprog-verbose-callback-res-con"></a>[`scipy.optimize.linprog_verbose_callback(res.con)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `1-D array`
- [ ] <a id="optimize-linprog-verbose-callback-res-phase"></a>[`scipy.optimize.linprog_verbose_callback(res.phase)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `int`
- [ ] <a id="optimize-linprog-verbose-callback-res-status"></a>[`scipy.optimize.linprog_verbose_callback(res.status)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `int`
- [ ] <a id="optimize-linprog-verbose-callback-res-nit"></a>[`scipy.optimize.linprog_verbose_callback(res.nit)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `int`
- [ ] <a id="optimize-linprog-verbose-callback-res-message"></a>[`scipy.optimize.linprog_verbose_callback(res.message)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.linprog_verbose_callback.html#scipy.optimize.linprog_verbose_callback) · callback field · `str`

<a id="section-optimize-milp"></a>

## [`scipy.optimize.milp`](../reference/optimize.md#optimize-milp)

- [ ] <a id="optimize-milp-options-disp"></a>[`scipy.optimize.milp.options['disp']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.milp.html#scipy.optimize.milp) · mapping key · `bool (default: False)`
- [ ] <a id="optimize-milp-options-node-limit"></a>[`scipy.optimize.milp.options['node_limit']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.milp.html#scipy.optimize.milp) · mapping key · `int, optional`
- [ ] <a id="optimize-milp-options-presolve"></a>[`scipy.optimize.milp.options['presolve']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.milp.html#scipy.optimize.milp) · mapping key · `bool (default: True)`
- [ ] <a id="optimize-milp-options-time-limit"></a>[`scipy.optimize.milp.options['time_limit']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.milp.html#scipy.optimize.milp) · mapping key · `float, optional`
- [ ] <a id="optimize-milp-options-mip-rel-gap"></a>[`scipy.optimize.milp.options['mip_rel_gap']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.milp.html#scipy.optimize.milp) · mapping key · `float, optional`

<a id="section-optimize-minimize"></a>

## [`scipy.optimize.minimize`](../reference/optimize.md#optimize-minimize)

- [ ] <a id="optimize-minimize-constraints-type"></a>[`scipy.optimize.minimize.constraints['type']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · mapping key · `str`
- [ ] <a id="optimize-minimize-constraints-fun"></a>[`scipy.optimize.minimize.constraints['fun']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · mapping key · `callable`
- [ ] <a id="optimize-minimize-constraints-jac"></a>[`scipy.optimize.minimize.constraints['jac']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · mapping key · `callable, optional`
- [ ] <a id="optimize-minimize-constraints-args"></a>[`scipy.optimize.minimize.constraints['args']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · mapping key · `sequence, optional`
- [ ] <a id="optimize-minimize-options-maxiter"></a>[`scipy.optimize.minimize.options['maxiter']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · mapping key · `int`
- [ ] <a id="optimize-minimize-options-disp"></a>[`scipy.optimize.minimize.options['disp']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize.html#scipy.optimize.minimize) · mapping key · `bool`

<a id="section-optimize-minimize-scalar"></a>

## [`scipy.optimize.minimize_scalar`](../reference/optimize.md#optimize-minimize-scalar)

- [ ] <a id="optimize-minimize-scalar-options-maxiter"></a>[`scipy.optimize.minimize_scalar.options['maxiter']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize_scalar.html#scipy.optimize.minimize_scalar) · mapping key · `int`
- [ ] <a id="optimize-minimize-scalar-options-disp"></a>[`scipy.optimize.minimize_scalar.options['disp']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.minimize_scalar.html#scipy.optimize.minimize_scalar) · mapping key · `bool`

<a id="section-optimize-quadratic-assignment"></a>

## [`scipy.optimize.quadratic_assignment`](../reference/optimize.md#optimize-quadratic-assignment)

- [ ] <a id="optimize-quadratic-assignment-options-maximize"></a>[`scipy.optimize.quadratic_assignment.options['maximize']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.quadratic_assignment.html#scipy.optimize.quadratic_assignment) · mapping key · `bool (default: False)`
- [ ] <a id="optimize-quadratic-assignment-options-partial-match"></a>[`scipy.optimize.quadratic_assignment.options['partial_match']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.quadratic_assignment.html#scipy.optimize.quadratic_assignment) · mapping key · `2-D array of integers, optional (default: None)`
- [ ] <a id="optimize-quadratic-assignment-options-rng"></a>[`scipy.optimize.quadratic_assignment.options['rng']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.quadratic_assignment.html#scipy.optimize.quadratic_assignment) · mapping key · `numpy.random.Generator, optional`

<a id="section-optimize-shgo"></a>

## [`scipy.optimize.shgo`](../reference/optimize.md#optimize-shgo)

- [ ] <a id="optimize-shgo-minimizer-kwargs-method"></a>[`scipy.optimize.shgo.minimizer_kwargs['method']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `str`
- [ ] <a id="optimize-shgo-minimizer-kwargs-args"></a>[`scipy.optimize.shgo.minimizer_kwargs['args']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `tuple`
- [ ] <a id="optimize-shgo-minimizer-kwargs-options"></a>[`scipy.optimize.shgo.minimizer_kwargs['options']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `dict, optional`
- [ ] <a id="optimize-shgo-options-maxfev"></a>[`scipy.optimize.shgo.options['maxfev']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `int (L)`
- [ ] <a id="optimize-shgo-options-f-min"></a>[`scipy.optimize.shgo.options['f_min']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `float`
- [ ] <a id="optimize-shgo-options-f-tol"></a>[`scipy.optimize.shgo.options['f_tol']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `float`
- [ ] <a id="optimize-shgo-options-maxiter"></a>[`scipy.optimize.shgo.options['maxiter']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `int`
- [ ] <a id="optimize-shgo-options-maxev"></a>[`scipy.optimize.shgo.options['maxev']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `int`
- [ ] <a id="optimize-shgo-options-maxtime"></a>[`scipy.optimize.shgo.options['maxtime']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `float`
- [ ] <a id="optimize-shgo-options-minhgrd"></a>[`scipy.optimize.shgo.options['minhgrd']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `int`
- [ ] <a id="optimize-shgo-options-symmetry"></a>[`scipy.optimize.shgo.options['symmetry']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `list or bool`
- [ ] <a id="optimize-shgo-options-jac"></a>[`scipy.optimize.shgo.options['jac']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `bool or callable, optional`
- [ ] <a id="optimize-shgo-options-hess"></a>[`scipy.optimize.shgo.options['hess']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `callable, optional`
- [ ] <a id="optimize-shgo-options-hessp"></a>[`scipy.optimize.shgo.options['hessp']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `callable, optional`
- [ ] <a id="optimize-shgo-options-minimize-every-iter"></a>[`scipy.optimize.shgo.options['minimize_every_iter']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `bool`
- [ ] <a id="optimize-shgo-options-local-iter"></a>[`scipy.optimize.shgo.options['local_iter']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `int`
- [ ] <a id="optimize-shgo-options-infty-constraints"></a>[`scipy.optimize.shgo.options['infty_constraints']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `bool`
- [ ] <a id="optimize-shgo-options-disp"></a>[`scipy.optimize.shgo.options['disp']`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.shgo.html#scipy.optimize.shgo) · mapping key · `bool (L)`

<a id="section-sparse-linalg-use-solver"></a>

## [`scipy.sparse.linalg.use_solver`](../reference/sparse.linalg.md#sparse-linalg-use-solver)

- [ ] <a id="sparse-linalg-use-solver-useumfpack"></a>[`scipy.sparse.linalg.use_solver(useUmfpack=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.use_solver.html#scipy.sparse.linalg.use_solver) · keyword · `bool, optional`
- [ ] <a id="sparse-linalg-use-solver-assumesortedindices"></a>[`scipy.sparse.linalg.use_solver(assumeSortedIndices=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.use_solver.html#scipy.sparse.linalg.use_solver) · keyword · `bool, optional`

<a id="section-spatial-voronoi-plot-2d"></a>

## [`scipy.spatial.voronoi_plot_2d`](../reference/spatial.md#spatial-voronoi-plot-2d)

- [ ] <a id="spatial-voronoi-plot-2d-show-points"></a>[`scipy.spatial.voronoi_plot_2d(show_points=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) · keyword · `bool, optional`
- [ ] <a id="spatial-voronoi-plot-2d-show-vertices"></a>[`scipy.spatial.voronoi_plot_2d(show_vertices=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) · keyword · `bool, optional`
- [ ] <a id="spatial-voronoi-plot-2d-line-colors"></a>[`scipy.spatial.voronoi_plot_2d(line_colors=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) · keyword · `str, optional`
- [ ] <a id="spatial-voronoi-plot-2d-line-width"></a>[`scipy.spatial.voronoi_plot_2d(line_width=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) · keyword · `float, optional`
- [ ] <a id="spatial-voronoi-plot-2d-line-alpha"></a>[`scipy.spatial.voronoi_plot_2d(line_alpha=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) · keyword · `float, optional`
- [ ] <a id="spatial-voronoi-plot-2d-point-size"></a>[`scipy.spatial.voronoi_plot_2d(point_size=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) · keyword · `float, optional`

<a id="section-special-seterr"></a>

## [`scipy.special.seterr`](../reference/special.md#special-seterr)

- [ ] <a id="special-seterr-all"></a>[`scipy.special.seterr(all=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn' 'raise'}, optional`
- [ ] <a id="special-seterr-singular"></a>[`scipy.special.seterr(singular=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-underflow"></a>[`scipy.special.seterr(underflow=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-overflow"></a>[`scipy.special.seterr(overflow=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-slow"></a>[`scipy.special.seterr(slow=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-loss"></a>[`scipy.special.seterr(loss=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-no-result"></a>[`scipy.special.seterr(no_result=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-domain"></a>[`scipy.special.seterr(domain=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-arg"></a>[`scipy.special.seterr(arg=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`
- [ ] <a id="special-seterr-other"></a>[`scipy.special.seterr(other=...)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.special.seterr.html#scipy.special.seterr) · keyword · `{'ignore', 'warn', 'raise'}, optional`

<a id="section-stats-boxcox"></a>

## [`scipy.stats.boxcox`](../reference/stats.md#stats-boxcox)

- [ ] <a id="stats-boxcox-optimizer-fun"></a>[`scipy.stats.boxcox(optimizer(fun=...))`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boxcox.html#scipy.stats.boxcox) · optimizer argument · `callable`

<a id="section-stats-boxcox-normmax"></a>

## [`scipy.stats.boxcox_normmax`](../reference/stats.md#stats-boxcox-normmax)

- [ ] <a id="stats-boxcox-normmax-optimizer-fun"></a>[`scipy.stats.boxcox_normmax(optimizer(fun=...))`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.boxcox_normmax.html#scipy.stats.boxcox_normmax) · optimizer argument · `callable`

<a id="section-stats-fit"></a>

## [`scipy.stats.fit`](../reference/stats.md#stats-fit)

- [ ] <a id="stats-fit-optimizer-fun"></a>[`scipy.stats.fit(optimizer(fun=...))`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fit.html#scipy.stats.fit) · optimizer argument · `callable`
- [ ] <a id="stats-fit-optimizer-bounds"></a>[`scipy.stats.fit(optimizer(bounds=...))`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fit.html#scipy.stats.fit) · optimizer argument · `sequence of tuples`
- [ ] <a id="stats-fit-optimizer-x0"></a>[`scipy.stats.fit(optimizer(x0=...))`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fit.html#scipy.stats.fit) · optimizer argument · `array_like`
- [ ] <a id="stats-fit-optimizer-integrality"></a>[`scipy.stats.fit(optimizer(integrality=...))`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fit.html#scipy.stats.fit) · optimizer argument · `array_like of bools`
