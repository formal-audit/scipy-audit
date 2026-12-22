# `optimize`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`optimize/__init__.pxd`](#file-scipy-optimize-__init__-pxd) · [`optimize/__init__.py`](#file-scipy-optimize-__init__-py) · [`optimize/_basinhopping.py`](#file-scipy-optimize-_basinhopping-py) · [`optimize/_bglu_dense.pyx`](#file-scipy-optimize-_bglu_dense-pyx) · [`optimize/_bracket.py`](#file-scipy-optimize-_bracket-py) · [`optimize/_chandrupatla.py`](#file-scipy-optimize-_chandrupatla-py)

[`optimize/_cobyla_py.py`](#file-scipy-optimize-_cobyla_py-py) · [`optimize/_cobyqa_py.py`](#file-scipy-optimize-_cobyqa_py-py) · [`optimize/_constraints.py`](#file-scipy-optimize-_constraints-py) · [`optimize/_dcsrch.py`](#file-scipy-optimize-_dcsrch-py) · [`optimize/_differentiable_functions.py`](#file-scipy-optimize-_differentiable_functions-py) · [`optimize/_differentialevolution.py`](#file-scipy-optimize-_differentialevolution-py)

[`optimize/_direct_py.py`](#file-scipy-optimize-_direct_py-py) · [`optimize/_directmodule.c`](#file-scipy-optimize-_directmodule-c) · [`optimize/_directmodule.h`](#file-scipy-optimize-_directmodule-h) · [`optimize/_dual_annealing.py`](#file-scipy-optimize-_dual_annealing-py) · [`optimize/_elementwise.py`](#file-scipy-optimize-_elementwise-py) · [`optimize/_group_columns.py`](#file-scipy-optimize-_group_columns-py)

[`optimize/_group_columns.pyx`](#file-scipy-optimize-_group_columns-pyx) · [`optimize/_hessian_update_strategy.py`](#file-scipy-optimize-_hessian_update_strategy-py) · [`optimize/_isotonic.py`](#file-scipy-optimize-_isotonic-py) · [`optimize/_lbfgsb_py.py`](#file-scipy-optimize-_lbfgsb_py-py) · [`optimize/_lbfgsbmodule.c`](#file-scipy-optimize-_lbfgsbmodule-c) · [`optimize/_linesearch.py`](#file-scipy-optimize-_linesearch-py)

[`optimize/_linprog.py`](#file-scipy-optimize-_linprog-py) · [`optimize/_linprog_doc.py`](#file-scipy-optimize-_linprog_doc-py) · [`optimize/_linprog_highs.py`](#file-scipy-optimize-_linprog_highs-py) · [`optimize/_linprog_ip.py`](#file-scipy-optimize-_linprog_ip-py) · [`optimize/_linprog_rs.py`](#file-scipy-optimize-_linprog_rs-py) · [`optimize/_linprog_simplex.py`](#file-scipy-optimize-_linprog_simplex-py)

[`optimize/_linprog_util.py`](#file-scipy-optimize-_linprog_util-py) · [`optimize/_lsapmodule.c`](#file-scipy-optimize-_lsapmodule-c) · [`optimize/_milp.py`](#file-scipy-optimize-_milp-py) · [`optimize/_minimize.py`](#file-scipy-optimize-_minimize-py) · [`optimize/_minpack_py.py`](#file-scipy-optimize-_minpack_py-py) · [`optimize/_minpackmodule.c`](#file-scipy-optimize-_minpackmodule-c)

[`optimize/_nnls.py`](#file-scipy-optimize-_nnls-py) · [`optimize/_nonlin.py`](#file-scipy-optimize-_nonlin-py) · [`optimize/_numdiff.py`](#file-scipy-optimize-_numdiff-py) · [`optimize/_optimize.py`](#file-scipy-optimize-_optimize-py) · [`optimize/_qap.py`](#file-scipy-optimize-_qap-py) · [`optimize/_remove_redundancy.py`](#file-scipy-optimize-_remove_redundancy-py)

[`optimize/_root.py`](#file-scipy-optimize-_root-py) · [`optimize/_root_scalar.py`](#file-scipy-optimize-_root_scalar-py) · [`optimize/_shgo.py`](#file-scipy-optimize-_shgo-py) · [`optimize/_slsqp_py.py`](#file-scipy-optimize-_slsqp_py-py) · [`optimize/_slsqpmodule.c`](#file-scipy-optimize-_slsqpmodule-c) · [`optimize/_spectral.py`](#file-scipy-optimize-_spectral-py)

[`optimize/_tnc.py`](#file-scipy-optimize-_tnc-py) · [`optimize/_trustregion.py`](#file-scipy-optimize-_trustregion-py) · [`optimize/_trustregion_dogleg.py`](#file-scipy-optimize-_trustregion_dogleg-py) · [`optimize/_trustregion_exact.py`](#file-scipy-optimize-_trustregion_exact-py) · [`optimize/_trustregion_krylov.py`](#file-scipy-optimize-_trustregion_krylov-py) · [`optimize/_trustregion_ncg.py`](#file-scipy-optimize-_trustregion_ncg-py)

[`optimize/_tstutils.py`](#file-scipy-optimize-_tstutils-py) · [`optimize/_zeros_py.py`](#file-scipy-optimize-_zeros_py-py) · [`optimize/_zerosmodule.c`](#file-scipy-optimize-_zerosmodule-c) · [`optimize/cobyla.py`](#file-scipy-optimize-cobyla-py) · [`optimize/cython_optimize.pxd`](#file-scipy-optimize-cython_optimize-pxd) · [`optimize/elementwise.py`](#file-scipy-optimize-elementwise-py)

[`optimize/lbfgsb.py`](#file-scipy-optimize-lbfgsb-py) · [`optimize/linesearch.py`](#file-scipy-optimize-linesearch-py) · [`optimize/minpack.py`](#file-scipy-optimize-minpack-py) · [`optimize/minpack2.py`](#file-scipy-optimize-minpack2-py) · [`optimize/moduleTNC.py`](#file-scipy-optimize-moduletnc-py) · [`optimize/nonlin.py`](#file-scipy-optimize-nonlin-py)

[`optimize/optimize.py`](#file-scipy-optimize-optimize-py) · [`optimize/slsqp.py`](#file-scipy-optimize-slsqp-py) · [`optimize/tnc.py`](#file-scipy-optimize-tnc-py) · [`optimize/zeros.py`](#file-scipy-optimize-zeros-py)

<a id="file-scipy-optimize-__init__-pxd"></a>

## [`scipy/optimize/__init__.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/__init__.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-optimize-__init__-py"></a>

## [`scipy/optimize/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-optimize-_basinhopping-py"></a>

## [`scipy/optimize/_basinhopping.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py)

- [ ] <a id="scipy-optimize-_basinhopping-py-l19-storage"></a>[`Storage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L19) · `class` · L19
- [ ] <a id="scipy-optimize-_basinhopping-py-l23-storage-init"></a>[`Storage.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L23) · `method` · L23
- [ ] <a id="scipy-optimize-_basinhopping-py-l26-storage-add"></a>[`Storage._add`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L26) · `method` · L26
- [ ] <a id="scipy-optimize-_basinhopping-py-l30-storage-update"></a>[`Storage.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L30) · `method` · L30
- [ ] <a id="scipy-optimize-_basinhopping-py-l38-storage-get-lowest"></a>[`Storage.get_lowest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L38) · `method` · L38
- [ ] <a id="scipy-optimize-_basinhopping-py-l42-basinhoppingrunner"></a>[`BasinHoppingRunner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L42) · `class` · L42
- [ ] <a id="scipy-optimize-_basinhopping-py-l65-basinhoppingrunner-init"></a>[`BasinHoppingRunner.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L65) · `method` · L65
- [ ] <a id="scipy-optimize-_basinhopping-py-l100-basinhoppingrunner-monte-carlo-step"></a>[`BasinHoppingRunner._monte_carlo_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L100) · `method` · L100
- [ ] <a id="scipy-optimize-_basinhopping-py-l157-basinhoppingrunner-one-cycle"></a>[`BasinHoppingRunner.one_cycle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L157) · `method` · L157
- [ ] <a id="scipy-optimize-_basinhopping-py-l187-basinhoppingrunner-print-report"></a>[`BasinHoppingRunner.print_report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L187) · `method` · L187
- [ ] <a id="scipy-optimize-_basinhopping-py-l197-adaptivestepsize"></a>[`AdaptiveStepsize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L197) · `class` · L197
- [ ] <a id="scipy-optimize-_basinhopping-py-l220-adaptivestepsize-init"></a>[`AdaptiveStepsize.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L220) · `method` · L220
- [ ] <a id="scipy-optimize-_basinhopping-py-l232-adaptivestepsize-call"></a>[`AdaptiveStepsize.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L232) · `method` · L232
- [ ] <a id="scipy-optimize-_basinhopping-py-l235-adaptivestepsize-adjust-step-size"></a>[`AdaptiveStepsize._adjust_step_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L235) · `method` · L235
- [ ] <a id="scipy-optimize-_basinhopping-py-l250-adaptivestepsize-take-step"></a>[`AdaptiveStepsize.take_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L250) · `method` · L250
- [ ] <a id="scipy-optimize-_basinhopping-py-l257-adaptivestepsize-report"></a>[`AdaptiveStepsize.report`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L257) · `method` · L257
- [ ] <a id="scipy-optimize-_basinhopping-py-l263-randomdisplacement"></a>[`RandomDisplacement`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L263) · `class` · L263
- [ ] <a id="scipy-optimize-_basinhopping-py-l276-randomdisplacement-init"></a>[`RandomDisplacement.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L276) · `method` · L276
- [ ] <a id="scipy-optimize-_basinhopping-py-l280-randomdisplacement-call"></a>[`RandomDisplacement.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L280) · `method` · L280
- [ ] <a id="scipy-optimize-_basinhopping-py-l286-minimizerwrapper"></a>[`MinimizerWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L286) · `class` · L286
- [ ] <a id="scipy-optimize-_basinhopping-py-l290-minimizerwrapper-init"></a>[`MinimizerWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L290) · `method` · L290
- [ ] <a id="scipy-optimize-_basinhopping-py-l295-minimizerwrapper-call"></a>[`MinimizerWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L295) · `method` · L295
- [ ] <a id="scipy-optimize-_basinhopping-py-l302-metropolis"></a>[`Metropolis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L302) · `class` · L302
- [ ] <a id="scipy-optimize-_basinhopping-py-l314-metropolis-init"></a>[`Metropolis.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L314) · `method` · L314
- [ ] <a id="scipy-optimize-_basinhopping-py-l321-metropolis-accept-reject"></a>[`Metropolis.accept_reject`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L321) · `method` · L321
- [ ] <a id="scipy-optimize-_basinhopping-py-l343-metropolis-call"></a>[`Metropolis.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L343) · `method` · L343
- [ ] <a id="scipy-optimize-_basinhopping-py-l351-basinhopping"></a>[`basinhopping`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_basinhopping.py#L351) · `function` · L351

<a id="file-scipy-optimize-_bglu_dense-pyx"></a>

## [`scipy/optimize/_bglu_dense.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx)

- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l18-swap-rows"></a>[`swap_rows`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L18) · `cython` · L18
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l32-row-subtract"></a>[`row_subtract`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L32) · `cython` · L32
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l53-hess-lu"></a>[`hess_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L53) · `cython` · L53
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l79-perform-ops"></a>[`perform_ops`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L79) · `cython` · L79
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l110-consider-refactor"></a>[`_consider_refactor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L110) · `cython` · L110
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l131-consider-refactor-f"></a>[`_consider_refactor.f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L131) · `cython` · L131
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l182-lu"></a>[`LU`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L182) · `class` · L182
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l193-lu-init"></a>[`LU.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L193) · `cython` · L193
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l200-lu-update"></a>[`LU.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L200) · `cython` · L200
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l207-lu-solve"></a>[`LU.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L207) · `cython` · L207
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l215-bglu"></a>[`BGLU`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L215) · `class` · L215
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l235-bglu-init"></a>[`BGLU.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L235) · `cython` · L235
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l247-bglu-refactor"></a>[`BGLU.refactor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L247) · `cython` · L247
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l267-bglu-update-basis"></a>[`BGLU.update_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L267) · `cython` · L267
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l271-bglu-update"></a>[`BGLU.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L271) · `cython` · L271
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l296-bglu-solve"></a>[`BGLU.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L296) · `cython` · L296
- [ ] <a id="scipy-optimize-_bglu_dense-pyx-l337-bglu-perform-perm"></a>[`BGLU.perform_perm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bglu_dense.pyx#L337) · `cython` · L337

<a id="file-scipy-optimize-_bracket-py"></a>

## [`scipy/optimize/_bracket.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py)

- [ ] <a id="scipy-optimize-_bracket-py-l9-bracket-root-iv"></a>[`_bracket_root_iv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L9) · `function` · L9
- [ ] <a id="scipy-optimize-_bracket-py-l72-bracket-root"></a>[`_bracket_root`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L72) · `function` · L72
- [ ] <a id="scipy-optimize-_bracket-py-l244-bracket-root-pre-func-eval"></a>[`_bracket_root.pre_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L244) · `nested` · L244
- [ ] <a id="scipy-optimize-_bracket-py-l262-bracket-root-post-func-eval"></a>[`_bracket_root.post_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L262) · `nested` · L262
- [ ] <a id="scipy-optimize-_bracket-py-l271-bracket-root-check-termination"></a>[`_bracket_root.check_termination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L271) · `nested` · L271
- [ ] <a id="scipy-optimize-_bracket-py-l334-bracket-root-post-termination-check"></a>[`_bracket_root.post_termination_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L334) · `nested` · L334
- [ ] <a id="scipy-optimize-_bracket-py-l337-bracket-root-customize-result"></a>[`_bracket_root.customize_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L337) · `nested` · L337
- [ ] <a id="scipy-optimize-_bracket-py-l419-bracket-minimum-iv"></a>[`_bracket_minimum_iv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L419) · `function` · L419
- [ ] <a id="scipy-optimize-_bracket-py-l497-bracket-minimum"></a>[`_bracket_minimum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L497) · `function` · L497
- [ ] <a id="scipy-optimize-_bracket-py-l653-bracket-minimum-pre-func-eval"></a>[`_bracket_minimum.pre_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L653) · `nested` · L653
- [ ] <a id="scipy-optimize-_bracket-py-l669-bracket-minimum-post-func-eval"></a>[`_bracket_minimum.post_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L669) · `nested` · L669
- [ ] <a id="scipy-optimize-_bracket-py-l673-bracket-minimum-check-termination"></a>[`_bracket_minimum.check_termination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L673) · `nested` · L673
- [ ] <a id="scipy-optimize-_bracket-py-l697-bracket-minimum-post-termination-check"></a>[`_bracket_minimum.post_termination_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L697) · `nested` · L697
- [ ] <a id="scipy-optimize-_bracket-py-l700-bracket-minimum-customize-result"></a>[`_bracket_minimum.customize_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_bracket.py#L700) · `nested` · L700

<a id="file-scipy-optimize-_chandrupatla-py"></a>

## [`scipy/optimize/_chandrupatla.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py)

- [ ] <a id="scipy-optimize-_chandrupatla-py-l8-chandrupatla"></a>[`_chandrupatla`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L8) · `function` · L8
- [ ] <a id="scipy-optimize-_chandrupatla-py-l152-chandrupatla-pre-func-eval"></a>[`_chandrupatla.pre_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L152) · `nested` · L152
- [ ] <a id="scipy-optimize-_chandrupatla-py-l157-chandrupatla-post-func-eval"></a>[`_chandrupatla.post_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L157) · `nested` · L157
- [ ] <a id="scipy-optimize-_chandrupatla-py-l168-chandrupatla-check-termination"></a>[`_chandrupatla.check_termination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L168) · `nested` · L168
- [ ] <a id="scipy-optimize-_chandrupatla-py-l211-chandrupatla-post-termination-check"></a>[`_chandrupatla.post_termination_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L211) · `nested` · L211
- [ ] <a id="scipy-optimize-_chandrupatla-py-l229-chandrupatla-customize-result"></a>[`_chandrupatla.customize_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L229) · `nested` · L229
- [ ] <a id="scipy-optimize-_chandrupatla-py-l244-chandrupatla-iv"></a>[`_chandrupatla_iv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L244) · `function` · L244
- [ ] <a id="scipy-optimize-_chandrupatla-py-l274-chandrupatla-minimize"></a>[`_chandrupatla_minimize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L274) · `function` · L274
- [ ] <a id="scipy-optimize-_chandrupatla-py-l427-chandrupatla-minimize-pre-func-eval"></a>[`_chandrupatla_minimize.pre_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L427) · `nested` · L427
- [ ] <a id="scipy-optimize-_chandrupatla-py-l464-chandrupatla-minimize-post-func-eval"></a>[`_chandrupatla_minimize.post_func_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L464) · `nested` · L464
- [ ] <a id="scipy-optimize-_chandrupatla-py-l490-chandrupatla-minimize-check-termination"></a>[`_chandrupatla_minimize.check_termination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L490) · `nested` · L490
- [ ] <a id="scipy-optimize-_chandrupatla-py-l536-chandrupatla-minimize-post-termination-check"></a>[`_chandrupatla_minimize.post_termination_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L536) · `nested` · L536
- [ ] <a id="scipy-optimize-_chandrupatla-py-l539-chandrupatla-minimize-customize-result"></a>[`_chandrupatla_minimize.customize_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_chandrupatla.py#L539) · `nested` · L539

<a id="file-scipy-optimize-_cobyla_py-py"></a>

## [`scipy/optimize/_cobyla_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py)

- [ ] <a id="scipy-optimize-_cobyla_py-py-l23-fmin-cobyla"></a>[`fmin_cobyla`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L23) · `function` · L23
- [ ] <a id="scipy-optimize-_cobyla_py-py-l167-fmin-cobyla-wrapped-con"></a>[`fmin_cobyla.wrapped_con`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L167) · `nested` · L167
- [ ] <a id="scipy-optimize-_cobyla_py-py-l186-minimize-cobyla"></a>[`_minimize_cobyla`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L186) · `function` · L186
- [ ] <a id="scipy-optimize-_cobyla_py-py-l242-minimize-cobyla-jac"></a>[`_minimize_cobyla._jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L242) · `nested` · L242
- [ ] <a id="scipy-optimize-_cobyla_py-py-l250-minimize-cobyla-wrapped-callback-intermediate"></a>[`_minimize_cobyla.wrapped_callback_intermediate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L250) · `nested` · L250
- [ ] <a id="scipy-optimize-_cobyla_py-py-l255-minimize-cobyla-wrapped-callback-intermediate"></a>[`_minimize_cobyla.wrapped_callback_intermediate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L255) · `nested` · L255
- [ ] <a id="scipy-optimize-_cobyla_py-py-l257-minimize-cobyla-wrapped-callback"></a>[`_minimize_cobyla.wrapped_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyla_py.py#L257) · `nested` · L257

<a id="file-scipy-optimize-_cobyqa_py-py"></a>

## [`scipy/optimize/_cobyqa_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyqa_py.py)

- [ ] <a id="scipy-optimize-_cobyqa_py-py-l6-minimize-cobyqa"></a>[`_minimize_cobyqa`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_cobyqa_py.py#L6) · `function` · L6

<a id="file-scipy-optimize-_constraints-py"></a>

## [`scipy/optimize/_constraints.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py)

- [ ] <a id="scipy-optimize-_constraints-py-l16-arr-to-scalar"></a>[`_arr_to_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L16) · `function` · L16
- [ ] <a id="scipy-optimize-_constraints-py-l22-nonlinearconstraint"></a>[`NonlinearConstraint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L22) · `class` · L22
- [ ] <a id="scipy-optimize-_constraints-py-l124-nonlinearconstraint-init"></a>[`NonlinearConstraint.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L124) · `method` · L124
- [ ] <a id="scipy-optimize-_constraints-py-l139-linearconstraint"></a>[`LinearConstraint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L139) · `class` · L139
- [ ] <a id="scipy-optimize-_constraints-py-l185-linearconstraint-input-validation"></a>[`LinearConstraint._input_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L185) · `method` · L185
- [ ] <a id="scipy-optimize-_constraints-py-l200-linearconstraint-init"></a>[`LinearConstraint.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L200) · `method` · L200
- [ ] <a id="scipy-optimize-_constraints-py-l222-linearconstraint-residual"></a>[`LinearConstraint.residual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L222) · `method` · L222
- [ ] <a id="scipy-optimize-_constraints-py-l253-bounds"></a>[`Bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L253) · `class` · L253
- [ ] <a id="scipy-optimize-_constraints-py-l294-bounds-input-validation"></a>[`Bounds._input_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L294) · `method` · L294
- [ ] <a id="scipy-optimize-_constraints-py-l304-bounds-init"></a>[`Bounds.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L304) · `method` · L304
- [ ] <a id="scipy-optimize-_constraints-py-l315-bounds-repr"></a>[`Bounds.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L315) · `method` · L315
- [ ] <a id="scipy-optimize-_constraints-py-l323-bounds-residual"></a>[`Bounds.residual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L323) · `method` · L323
- [ ] <a id="scipy-optimize-_constraints-py-l352-preparedconstraint"></a>[`PreparedConstraint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L352) · `class` · L352
- [ ] <a id="scipy-optimize-_constraints-py-l390-preparedconstraint-init"></a>[`PreparedConstraint.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L390) · `method` · L390
- [ ] <a id="scipy-optimize-_constraints-py-l429-preparedconstraint-violation"></a>[`PreparedConstraint.violation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L429) · `method` · L429
- [ ] <a id="scipy-optimize-_constraints-py-l457-new-bounds-to-old"></a>[`new_bounds_to_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L457) · `function` · L457
- [ ] <a id="scipy-optimize-_constraints-py-l475-old-bound-to-new"></a>[`old_bound_to_new`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L475) · `function` · L475
- [ ] <a id="scipy-optimize-_constraints-py-l496-strict-bounds"></a>[`strict_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L496) · `function` · L496
- [ ] <a id="scipy-optimize-_constraints-py-l506-new-constraint-to-old"></a>[`new_constraint_to_old`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L506) · `function` · L506
- [ ] <a id="scipy-optimize-_constraints-py-l534-new-constraint-to-old-fun"></a>[`new_constraint_to_old.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L534) · `nested` · L534
- [ ] <a id="scipy-optimize-_constraints-py-l536-new-constraint-to-old-jac"></a>[`new_constraint_to_old.jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L536) · `nested` · L536
- [ ] <a id="scipy-optimize-_constraints-py-l556-new-constraint-to-old-f-eq"></a>[`new_constraint_to_old.f_eq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L556) · `nested` · L556
- [ ] <a id="scipy-optimize-_constraints-py-l562-new-constraint-to-old-j-eq"></a>[`new_constraint_to_old.j_eq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L562) · `nested` · L562
- [ ] <a id="scipy-optimize-_constraints-py-l574-new-constraint-to-old-f-ineq"></a>[`new_constraint_to_old.f_ineq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L574) · `nested` · L574
- [ ] <a id="scipy-optimize-_constraints-py-l583-new-constraint-to-old-j-ineq"></a>[`new_constraint_to_old.j_ineq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L583) · `nested` · L583
- [ ] <a id="scipy-optimize-_constraints-py-l605-old-constraint-to-new"></a>[`old_constraint_to_new`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L605) · `function` · L605
- [ ] <a id="scipy-optimize-_constraints-py-l635-old-constraint-to-new-fun"></a>[`old_constraint_to_new.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L635) · `nested` · L635
- [ ] <a id="scipy-optimize-_constraints-py-l638-old-constraint-to-new-jac"></a>[`old_constraint_to_new.jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_constraints.py#L638) · `nested` · L638

<a id="file-scipy-optimize-_dcsrch-py"></a>

## [`scipy/optimize/_dcsrch.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dcsrch.py)

- [ ] <a id="scipy-optimize-_dcsrch-py-l17-dcsrch"></a>[`DCSRCH`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dcsrch.py#L17) · `class` · L17
- [ ] <a id="scipy-optimize-_dcsrch-py-l174-dcsrch-init"></a>[`DCSRCH.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dcsrch.py#L174) · `method` · L174
- [ ] <a id="scipy-optimize-_dcsrch-py-l201-dcsrch-call"></a>[`DCSRCH.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dcsrch.py#L201) · `method` · L201
- [ ] <a id="scipy-optimize-_dcsrch-py-l269-dcsrch-iterate"></a>[`DCSRCH._iterate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dcsrch.py#L269) · `method` · L269
- [ ] <a id="scipy-optimize-_dcsrch-py-l502-dcstep"></a>[`dcstep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dcsrch.py#L502) · `function` · L502

<a id="file-scipy-optimize-_differentiable_functions-py"></a>

## [`scipy/optimize/_differentiable_functions.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py)

- [ ] <a id="scipy-optimize-_differentiable_functions-py-l16-scalargradwrapper"></a>[`_ScalarGradWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L16) · `class` · L16
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l20-scalargradwrapper-init"></a>[`_ScalarGradWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L20) · `method` · L20
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l35-scalargradwrapper-call"></a>[`_ScalarGradWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L35) · `method` · L35
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l53-scalarhesswrapper"></a>[`_ScalarHessWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L53) · `class` · L53
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l57-scalarhesswrapper-init"></a>[`_ScalarHessWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L57) · `method` · L57
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l91-scalarhesswrapper-call"></a>[`_ScalarHessWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L91) · `method` · L91
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l104-scalarhesswrapper-fd-hess"></a>[`_ScalarHessWrapper._fd_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L104) · `method` · L104
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l111-scalarhesswrapper-sparse-callable"></a>[`_ScalarHessWrapper._sparse_callable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L111) · `method` · L111
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l116-scalarhesswrapper-dense-callable"></a>[`_ScalarHessWrapper._dense_callable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L116) · `method` · L116
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l123-scalarhesswrapper-linearoperator-callable"></a>[`_ScalarHessWrapper._linearoperator_callable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L123) · `method` · L123
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l128-scalarfunction"></a>[`ScalarFunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L128) · `class` · L128
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l218-scalarfunction-init"></a>[`ScalarFunction.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L218) · `method` · L218
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l326-scalarfunction-nfev"></a>[`ScalarFunction.nfev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L326) · `method` · L326
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l330-scalarfunction-ngev"></a>[`ScalarFunction.ngev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L330) · `method` · L330
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l334-scalarfunction-nhev"></a>[`ScalarFunction.nhev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L334) · `method` · L334
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l337-scalarfunction-update-x"></a>[`ScalarFunction._update_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L337) · `method` · L337
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l360-scalarfunction-update-fun"></a>[`ScalarFunction._update_fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L360) · `method` · L360
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l371-scalarfunction-update-grad"></a>[`ScalarFunction._update_grad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L371) · `method` · L371
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l378-scalarfunction-update-hess"></a>[`ScalarFunction._update_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L378) · `method` · L378
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l391-scalarfunction-fun"></a>[`ScalarFunction.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L391) · `method` · L391
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l397-scalarfunction-grad"></a>[`ScalarFunction.grad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L397) · `method` · L397
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l403-scalarfunction-hess"></a>[`ScalarFunction.hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L403) · `method` · L403
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l409-scalarfunction-fun-and-grad"></a>[`ScalarFunction.fun_and_grad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L409) · `method` · L409
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l417-vectorfunwrapper"></a>[`_VectorFunWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L417) · `class` · L417
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l418-vectorfunwrapper-init"></a>[`_VectorFunWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L418) · `method` · L418
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l422-vectorfunwrapper-call"></a>[`_VectorFunWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L422) · `method` · L422
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l427-vectorjacwrapper"></a>[`_VectorJacWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L427) · `class` · L427
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l431-vectorjacwrapper-init"></a>[`_VectorJacWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L431) · `method` · L431
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l447-vectorjacwrapper-call"></a>[`_VectorJacWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L447) · `method` · L447
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l472-vectorhesswrapper"></a>[`_VectorHessWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L472) · `class` · L472
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l476-vectorhesswrapper-init"></a>[`_VectorHessWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L476) · `method` · L476
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l489-vectorhesswrapper-call"></a>[`_VectorHessWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L489) · `method` · L489
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l498-vectorhesswrapper-fd-hess"></a>[`_VectorHessWrapper._fd_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L498) · `method` · L498
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l510-vectorhesswrapper-jac-dot-v"></a>[`_VectorHessWrapper.jac_dot_v`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L510) · `method` · L510
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l514-vectorhesswrapper-callable-hess"></a>[`_VectorHessWrapper._callable_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L514) · `method` · L514
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l525-vectorfunction"></a>[`VectorFunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L525) · `class` · L525
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l542-vectorfunction-init"></a>[`VectorFunction.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L542) · `method` · L542
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l670-vectorfunction-nfev"></a>[`VectorFunction.nfev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L670) · `method` · L670
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l674-vectorfunction-njev"></a>[`VectorFunction.njev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L674) · `method` · L674
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l678-vectorfunction-nhev"></a>[`VectorFunction.nhev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L678) · `method` · L678
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l681-vectorfunction-update-v"></a>[`VectorFunction._update_v`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L681) · `method` · L681
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l686-vectorfunction-update-x"></a>[`VectorFunction._update_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L686) · `method` · L686
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l705-vectorfunction-update-fun"></a>[`VectorFunction._update_fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L705) · `method` · L705
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l711-vectorfunction-update-jac"></a>[`VectorFunction._update_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L711) · `method` · L711
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l722-vectorfunction-update-hess"></a>[`VectorFunction._update_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L722) · `method` · L722
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l741-vectorfunction-fun"></a>[`VectorFunction.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L741) · `method` · L741
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l748-vectorfunction-jac"></a>[`VectorFunction.jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L748) · `method` · L748
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l757-vectorfunction-hess"></a>[`VectorFunction.hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L757) · `method` · L757
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l769-linearvectorfunction"></a>[`LinearVectorFunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L769) · `class` · L769
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l776-linearvectorfunction-init"></a>[`LinearVectorFunction.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L776) · `method` · L776
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l806-linearvectorfunction-update-x"></a>[`LinearVectorFunction._update_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L806) · `method` · L806
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l812-linearvectorfunction-fun"></a>[`LinearVectorFunction.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L812) · `method` · L812
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l819-linearvectorfunction-jac"></a>[`LinearVectorFunction.jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L819) · `method` · L819
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l823-linearvectorfunction-hess"></a>[`LinearVectorFunction.hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L823) · `method` · L823
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l829-identityvectorfunction"></a>[`IdentityVectorFunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L829) · `class` · L829
- [ ] <a id="scipy-optimize-_differentiable_functions-py-l836-identityvectorfunction-init"></a>[`IdentityVectorFunction.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentiable_functions.py#L836) · `method` · L836

<a id="file-scipy-optimize-_differentialevolution-py"></a>

## [`scipy/optimize/_differentialevolution.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py)

- [ ] <a id="scipy-optimize-_differentialevolution-py-l26-differential-evolution"></a>[`differential_evolution`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L26) · `function` · L26
- [ ] <a id="scipy-optimize-_differentialevolution-py-l538-differentialevolutionsolver"></a>[`DifferentialEvolutionSolver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L538) · `class` · L538
- [ ] <a id="scipy-optimize-_differentialevolution-py-l805-differentialevolutionsolver-init"></a>[`DifferentialEvolutionSolver.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L805) · `method` · L805
- [ ] <a id="scipy-optimize-_differentialevolution-py-l849-differentialevolutionsolver-init-maplike-for-vectorized-func"></a>[`DifferentialEvolutionSolver.__init__.maplike_for_vectorized_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L849) · `nested` · L849
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1029-differentialevolutionsolver-mutation-func"></a>[`DifferentialEvolutionSolver.mutation_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1029) · `method` · L1029
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1032-differentialevolutionsolver-init-population-lhs"></a>[`DifferentialEvolutionSolver.init_population_lhs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1032) · `method` · L1032
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1070-differentialevolutionsolver-init-population-qmc"></a>[`DifferentialEvolutionSolver.init_population_qmc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1070) · `method` · L1070
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1106-differentialevolutionsolver-init-population-random"></a>[`DifferentialEvolutionSolver.init_population_random`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1106) · `method` · L1106
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1121-differentialevolutionsolver-init-population-array"></a>[`DifferentialEvolutionSolver.init_population_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1121) · `method` · L1121
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1157-differentialevolutionsolver-x"></a>[`DifferentialEvolutionSolver.x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1157) · `method` · L1157
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1164-differentialevolutionsolver-convergence"></a>[`DifferentialEvolutionSolver.convergence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1164) · `method` · L1164
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1174-differentialevolutionsolver-converged"></a>[`DifferentialEvolutionSolver.converged`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1174) · `method` · L1174
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1185-differentialevolutionsolver-solve"></a>[`DifferentialEvolutionSolver.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1185) · `method` · L1185
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1293-differentialevolutionsolver-solve-f"></a>[`DifferentialEvolutionSolver.solve._f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1293) · `nested` · L1293
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1343-differentialevolutionsolver-result"></a>[`DifferentialEvolutionSolver._result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1343) · `method` · L1343
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1368-differentialevolutionsolver-calculate-population-energies"></a>[`DifferentialEvolutionSolver._calculate_population_energies`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1368) · `method` · L1368
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1423-differentialevolutionsolver-promote-lowest-energy"></a>[`DifferentialEvolutionSolver._promote_lowest_energy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1423) · `method` · L1423
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1443-differentialevolutionsolver-constraint-violation-fn"></a>[`DifferentialEvolutionSolver._constraint_violation_fn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1443) · `method` · L1443
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1502-differentialevolutionsolver-calculate-population-feasibilities"></a>[`DifferentialEvolutionSolver._calculate_population_feasibilities`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1502) · `method` · L1502
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1547-differentialevolutionsolver-iter"></a>[`DifferentialEvolutionSolver.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1547) · `method` · L1547
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1550-differentialevolutionsolver-enter"></a>[`DifferentialEvolutionSolver.__enter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1550) · `method` · L1550
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1553-differentialevolutionsolver-exit"></a>[`DifferentialEvolutionSolver.__exit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1553) · `method` · L1553
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1556-differentialevolutionsolver-accept-trial"></a>[`DifferentialEvolutionSolver._accept_trial`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1556) · `method` · L1556
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1601-differentialevolutionsolver-next"></a>[`DifferentialEvolutionSolver.__next__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1601) · `method` · L1601
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1726-differentialevolutionsolver-scale-parameters"></a>[`DifferentialEvolutionSolver._scale_parameters`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1726) · `method` · L1726
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1736-differentialevolutionsolver-unscale-parameters"></a>[`DifferentialEvolutionSolver._unscale_parameters`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1736) · `method` · L1736
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1740-differentialevolutionsolver-ensure-constraint"></a>[`DifferentialEvolutionSolver._ensure_constraint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1740) · `method` · L1740
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1746-differentialevolutionsolver-mutate-custom"></a>[`DifferentialEvolutionSolver._mutate_custom`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1746) · `method` · L1746
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1769-differentialevolutionsolver-mutate-many"></a>[`DifferentialEvolutionSolver._mutate_many`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1769) · `method` · L1769
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1815-differentialevolutionsolver-mutate"></a>[`DifferentialEvolutionSolver._mutate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1815) · `method` · L1815
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1858-differentialevolutionsolver-best1"></a>[`DifferentialEvolutionSolver._best1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1858) · `method` · L1858
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1867-differentialevolutionsolver-rand1"></a>[`DifferentialEvolutionSolver._rand1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1867) · `method` · L1867
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1873-differentialevolutionsolver-randtobest1"></a>[`DifferentialEvolutionSolver._randtobest1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1873) · `method` · L1873
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1882-differentialevolutionsolver-currenttobest1"></a>[`DifferentialEvolutionSolver._currenttobest1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1882) · `method` · L1882
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1890-differentialevolutionsolver-best2"></a>[`DifferentialEvolutionSolver._best2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1890) · `method` · L1890
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1899-differentialevolutionsolver-rand2"></a>[`DifferentialEvolutionSolver._rand2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1899) · `method` · L1899
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1908-differentialevolutionsolver-select-samples"></a>[`DifferentialEvolutionSolver._select_samples`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1908) · `method` · L1908
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1918-constraintwrapper"></a>[`_ConstraintWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1918) · `class` · L1918
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1949-constraintwrapper-init"></a>[`_ConstraintWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1949) · `method` · L1949
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1953-constraintwrapper-init-fun"></a>[`_ConstraintWrapper.__init__.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1953) · `nested` · L1953
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1957-constraintwrapper-init-fun"></a>[`_ConstraintWrapper.__init__.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1957) · `nested` · L1957
- [ ] <a id="scipy-optimize-_differentialevolution-py-l1976-constraintwrapper-init-fun"></a>[`_ConstraintWrapper.__init__.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L1976) · `nested` · L1976
- [ ] <a id="scipy-optimize-_differentialevolution-py-l2000-constraintwrapper-call"></a>[`_ConstraintWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L2000) · `method` · L2000
- [ ] <a id="scipy-optimize-_differentialevolution-py-l2003-constraintwrapper-violation"></a>[`_ConstraintWrapper.violation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_differentialevolution.py#L2003) · `method` · L2003

<a id="file-scipy-optimize-_direct_py-py"></a>

## [`scipy/optimize/_direct_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_direct_py.py)

- [ ] <a id="scipy-optimize-_direct_py-py-l36-direct"></a>[`direct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_direct_py.py#L36) · `function` · L36
- [ ] <a id="scipy-optimize-_direct_py-py-l247-direct-func-wrap"></a>[`direct._func_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_direct_py.py#L247) · `nested` · L247

<a id="file-scipy-optimize-_directmodule-c"></a>

## [`scipy/optimize/_directmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_directmodule.c)

- [ ] <a id="scipy-optimize-_directmodule-c-l5-direct"></a>[`direct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_directmodule.c#L5) · `c` · L5
- [ ] <a id="scipy-optimize-_directmodule-c-l93-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_directmodule.c#L93) · `c` · L93
- [ ] <a id="scipy-optimize-_directmodule-c-l125-pyinit-direct"></a>[`PyInit__direct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_directmodule.c#L125) · `c` · L125

<a id="file-scipy-optimize-_directmodule-h"></a>

## [`scipy/optimize/_directmodule.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_directmodule.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-optimize-_dual_annealing-py"></a>

## [`scipy/optimize/_dual_annealing.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py)

- [ ] <a id="scipy-optimize-_dual_annealing-py-l20-visitingdistribution"></a>[`VisitingDistribution`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L20) · `class` · L20
- [ ] <a id="scipy-optimize-_dual_annealing-py-l50-visitingdistribution-init"></a>[`VisitingDistribution.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L50) · `method` · L50
- [ ] <a id="scipy-optimize-_dual_annealing-py-l74-visitingdistribution-visiting"></a>[`VisitingDistribution.visiting`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L74) · `method` · L74
- [ ] <a id="scipy-optimize-_dual_annealing-py-l112-visitingdistribution-visit-fn"></a>[`VisitingDistribution.visit_fn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L112) · `method` · L112
- [ ] <a id="scipy-optimize-_dual_annealing-py-l129-energystate"></a>[`EnergyState`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L129) · `class` · L129
- [ ] <a id="scipy-optimize-_dual_annealing-py-l151-energystate-init"></a>[`EnergyState.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L151) · `method` · L151
- [ ] <a id="scipy-optimize-_dual_annealing-py-l160-energystate-reset"></a>[`EnergyState.reset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L160) · `method` · L160
- [ ] <a id="scipy-optimize-_dual_annealing-py-l197-energystate-update-best"></a>[`EnergyState.update_best`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L197) · `method` · L197
- [ ] <a id="scipy-optimize-_dual_annealing-py-l207-energystate-update-current"></a>[`EnergyState.update_current`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L207) · `method` · L207
- [ ] <a id="scipy-optimize-_dual_annealing-py-l212-strategychain"></a>[`StrategyChain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L212) · `class` · L212
- [ ] <a id="scipy-optimize-_dual_annealing-py-l244-strategychain-init"></a>[`StrategyChain.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L244) · `method` · L244
- [ ] <a id="scipy-optimize-_dual_annealing-py-l265-strategychain-accept-reject"></a>[`StrategyChain.accept_reject`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L265) · `method` · L265
- [ ] <a id="scipy-optimize-_dual_annealing-py-l286-strategychain-run"></a>[`StrategyChain.run`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L286) · `method` · L286
- [ ] <a id="scipy-optimize-_dual_annealing-py-l317-strategychain-local-search"></a>[`StrategyChain.local_search`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L317) · `method` · L317
- [ ] <a id="scipy-optimize-_dual_annealing-py-l366-objectivefunwrapper"></a>[`ObjectiveFunWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L366) · `class` · L366
- [ ] <a id="scipy-optimize-_dual_annealing-py-l368-objectivefunwrapper-init"></a>[`ObjectiveFunWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L368) · `method` · L368
- [ ] <a id="scipy-optimize-_dual_annealing-py-l379-objectivefunwrapper-fun"></a>[`ObjectiveFunWrapper.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L379) · `method` · L379
- [ ] <a id="scipy-optimize-_dual_annealing-py-l384-localsearchwrapper"></a>[`LocalSearchWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L384) · `class` · L384
- [ ] <a id="scipy-optimize-_dual_annealing-py-l394-localsearchwrapper-init"></a>[`LocalSearchWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L394) · `method` · L394
- [ ] <a id="scipy-optimize-_dual_annealing-py-l419-localsearchwrapper-init-wrapped-jac"></a>[`LocalSearchWrapper.__init__.wrapped_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L419) · `nested` · L419
- [ ] <a id="scipy-optimize-_dual_annealing-py-l423-localsearchwrapper-init-wrapped-hess"></a>[`LocalSearchWrapper.__init__.wrapped_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L423) · `nested` · L423
- [ ] <a id="scipy-optimize-_dual_annealing-py-l427-localsearchwrapper-init-wrapped-hessp"></a>[`LocalSearchWrapper.__init__.wrapped_hessp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L427) · `nested` · L427
- [ ] <a id="scipy-optimize-_dual_annealing-py-l431-localsearchwrapper-local-search"></a>[`LocalSearchWrapper.local_search`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L431) · `method` · L431
- [ ] <a id="scipy-optimize-_dual_annealing-py-l453-dual-annealing"></a>[`dual_annealing`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_dual_annealing.py#L453) · `function` · L453

<a id="file-scipy-optimize-_elementwise-py"></a>

## [`scipy/optimize/_elementwise.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py)

- [ ] <a id="scipy-optimize-_elementwise-py-l11-find-root"></a>[`find_root`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L11) · `function` · L11
- [ ] <a id="scipy-optimize-_elementwise-py-l211-find-root-reformat-result"></a>[`find_root.reformat_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L211) · `nested` · L211
- [ ] <a id="scipy-optimize-_elementwise-py-l232-find-root-callback"></a>[`find_root._callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L232) · `nested` · L232
- [ ] <a id="scipy-optimize-_elementwise-py-l246-find-minimum"></a>[`find_minimum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L246) · `function` · L246
- [ ] <a id="scipy-optimize-_elementwise-py-l443-find-minimum-reformat-result"></a>[`find_minimum.reformat_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L443) · `nested` · L443
- [ ] <a id="scipy-optimize-_elementwise-py-l464-find-minimum-callback"></a>[`find_minimum._callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L464) · `nested` · L464
- [ ] <a id="scipy-optimize-_elementwise-py-l478-bracket-root"></a>[`bracket_root`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L478) · `function` · L478
- [ ] <a id="scipy-optimize-_elementwise-py-l650-bracket-minimum"></a>[`bracket_minimum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L650) · `function` · L650

<a id="file-scipy-optimize-_group_columns-py"></a>

## [`scipy/optimize/_group_columns.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_group_columns.py)

- [ ] <a id="scipy-optimize-_group_columns-py-l10-group-dense"></a>[`group_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_group_columns.py#L10) · `function` · L10
- [ ] <a id="scipy-optimize-_group_columns-py-l59-group-sparse"></a>[`group_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_group_columns.py#L59) · `function` · L59

<a id="file-scipy-optimize-_group_columns-pyx"></a>

## [`scipy/optimize/_group_columns.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_group_columns.pyx)

- [ ] <a id="scipy-optimize-_group_columns-pyx-l15-group-dense"></a>[`group_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_group_columns.pyx#L15) · `cython` · L15
- [ ] <a id="scipy-optimize-_group_columns-pyx-l64-group-sparse"></a>[`group_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_group_columns.pyx#L64) · `cython` · L64

<a id="file-scipy-optimize-_hessian_update_strategy-py"></a>

## [`scipy/optimize/_hessian_update_strategy.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py)

- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l11-hessianupdatestrategy"></a>[`HessianUpdateStrategy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L11) · `class` · L11
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l37-hessianupdatestrategy-initialize"></a>[`HessianUpdateStrategy.initialize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L37) · `method` · L37
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l55-hessianupdatestrategy-update"></a>[`HessianUpdateStrategy.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L55) · `method` · L55
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l73-hessianupdatestrategy-dot"></a>[`HessianUpdateStrategy.dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L73) · `method` · L73
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l90-hessianupdatestrategy-get-matrix"></a>[`HessianUpdateStrategy.get_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L90) · `method` · L90
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l103-hessianupdatestrategy-matmul"></a>[`HessianUpdateStrategy.__matmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L103) · `method` · L103
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l107-fullhessianupdatestrategy"></a>[`FullHessianUpdateStrategy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L107) · `class` · L107
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l115-fullhessianupdatestrategy-init"></a>[`FullHessianUpdateStrategy.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L115) · `method` · L115
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l124-fullhessianupdatestrategy-initialize"></a>[`FullHessianUpdateStrategy.initialize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L124) · `method` · L124
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l150-fullhessianupdatestrategy-auto-scale"></a>[`FullHessianUpdateStrategy._auto_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L150) · `method` · L150
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l164-fullhessianupdatestrategy-update-implementation"></a>[`FullHessianUpdateStrategy._update_implementation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L164) · `method` · L164
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l168-fullhessianupdatestrategy-update"></a>[`FullHessianUpdateStrategy.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L168) · `method` · L168
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l248-fullhessianupdatestrategy-dot"></a>[`FullHessianUpdateStrategy.dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L248) · `method` · L248
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l267-fullhessianupdatestrategy-get-matrix"></a>[`FullHessianUpdateStrategy.get_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L267) · `method` · L267
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l285-bfgs"></a>[`BFGS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L285) · `class` · L285
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l322-bfgs-init"></a>[`BFGS.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L322) · `method` · L322
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l341-bfgs-update-inverse-hessian"></a>[`BFGS._update_inverse_hessian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L341) · `method` · L341
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l361-bfgs-update-hessian"></a>[`BFGS._update_hessian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L361) · `method` · L361
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l379-bfgs-update-implementation"></a>[`BFGS._update_implementation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L379) · `method` · L379
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l425-sr1"></a>[`SR1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L425) · `class` · L425
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l455-sr1-init"></a>[`SR1.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L455) · `method` · L455
- [ ] <a id="scipy-optimize-_hessian_update_strategy-py-l459-sr1-update-implementation"></a>[`SR1._update_implementation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_hessian_update_strategy.py#L459) · `method` · L459

<a id="file-scipy-optimize-_isotonic-py"></a>

## [`scipy/optimize/_isotonic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_isotonic.py)

- [ ] <a id="scipy-optimize-_isotonic-py-l15-isotonic-regression"></a>[`isotonic_regression`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_isotonic.py#L15) · `function` · L15

<a id="file-scipy-optimize-_lbfgsb_py-py"></a>

## [`scipy/optimize/_lbfgsb_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py)

- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l93-fmin-l-bfgs-b"></a>[`fmin_l_bfgs_b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L93) · `function` · L93
- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l272-minimize-lbfgsb"></a>[`_minimize_lbfgsb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L272) · `function` · L272
- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l464-lbfgsinvhessproduct"></a>[`LbfgsInvHessProduct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L464) · `class` · L464
- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l490-lbfgsinvhessproduct-init"></a>[`LbfgsInvHessProduct.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L490) · `method` · L490
- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l503-lbfgsinvhessproduct-matvec"></a>[`LbfgsInvHessProduct._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L503) · `method` · L503
- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l537-lbfgsinvhessproduct-matmat"></a>[`LbfgsInvHessProduct._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L537) · `method` · L537
- [ ] <a id="scipy-optimize-_lbfgsb_py-py-l574-lbfgsinvhessproduct-todense"></a>[`LbfgsInvHessProduct.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsb_py.py#L574) · `method` · L574

<a id="file-scipy-optimize-_lbfgsbmodule-c"></a>

## [`scipy/optimize/_lbfgsbmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsbmodule.c)

- [ ] <a id="scipy-optimize-_lbfgsbmodule-c-l7-pyerr"></a>[`PYERR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsbmodule.c#L7) · `macro` · L7
- [ ] <a id="scipy-optimize-_lbfgsbmodule-c-l59-lbfgsb-setulb"></a>[`lbfgsb_setulb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsbmodule.c#L59) · `c` · L59
- [ ] <a id="scipy-optimize-_lbfgsbmodule-c-l175-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsbmodule.c#L175) · `c` · L175
- [ ] <a id="scipy-optimize-_lbfgsbmodule-c-l213-pyinit-lbfgsb"></a>[`PyInit__lbfgsb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lbfgsbmodule.c#L213) · `c` · L213

<a id="file-scipy-optimize-_linesearch-py"></a>

## [`scipy/optimize/_linesearch.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py)

- [ ] <a id="scipy-optimize-_linesearch-py-l23-linesearchwarning"></a>[`LineSearchWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L23) · `class` · L23
- [ ] <a id="scipy-optimize-_linesearch-py-l27-check-c1-c2"></a>[`_check_c1_c2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L27) · `function` · L27
- [ ] <a id="scipy-optimize-_linesearch-py-l37-line-search-wolfe1"></a>[`line_search_wolfe1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L37) · `function` · L37
- [ ] <a id="scipy-optimize-_linesearch-py-l90-line-search-wolfe1-phi"></a>[`line_search_wolfe1.phi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L90) · `nested` · L90
- [ ] <a id="scipy-optimize-_linesearch-py-l94-line-search-wolfe1-derphi"></a>[`line_search_wolfe1.derphi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L94) · `nested` · L94
- [ ] <a id="scipy-optimize-_linesearch-py-l108-scalar-search-wolfe1"></a>[`scalar_search_wolfe1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L108) · `function` · L108
- [ ] <a id="scipy-optimize-_linesearch-py-l192-line-search-wolfe2"></a>[`line_search_wolfe2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L192) · `function` · L192
- [ ] <a id="scipy-optimize-_linesearch-py-l299-line-search-wolfe2-phi"></a>[`line_search_wolfe2.phi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L299) · `nested` · L299
- [ ] <a id="scipy-optimize-_linesearch-py-l305-line-search-wolfe2-derphi"></a>[`line_search_wolfe2.derphi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L305) · `nested` · L305
- [ ] <a id="scipy-optimize-_linesearch-py-l318-line-search-wolfe2-extra-condition2"></a>[`line_search_wolfe2.extra_condition2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L318) · `nested` · L318
- [ ] <a id="scipy-optimize-_linesearch-py-l343-scalar-search-wolfe2"></a>[`scalar_search_wolfe2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L343) · `function` · L343
- [ ] <a id="scipy-optimize-_linesearch-py-l426-scalar-search-wolfe2-extra-condition"></a>[`scalar_search_wolfe2.extra_condition`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L426) · `nested` · L426
- [ ] <a id="scipy-optimize-_linesearch-py-l491-cubicmin"></a>[`_cubicmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L491) · `function` · L491
- [ ] <a id="scipy-optimize-_linesearch-py-l525-quadmin"></a>[`_quadmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L525) · `function` · L525
- [ ] <a id="scipy-optimize-_linesearch-py-l546-zoom"></a>[`_zoom`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L546) · `function` · L546
- [ ] <a id="scipy-optimize-_linesearch-py-l637-line-search-armijo"></a>[`line_search_armijo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L637) · `function` · L637
- [ ] <a id="scipy-optimize-_linesearch-py-l674-line-search-armijo-phi"></a>[`line_search_armijo.phi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L674) · `nested` · L674
- [ ] <a id="scipy-optimize-_linesearch-py-l689-line-search-bfgs"></a>[`line_search_BFGS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L689) · `function` · L689
- [ ] <a id="scipy-optimize-_linesearch-py-l698-scalar-search-armijo"></a>[`scalar_search_armijo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L698) · `function` · L698
- [ ] <a id="scipy-optimize-_linesearch-py-l760-nonmonotone-line-search-cruz"></a>[`_nonmonotone_line_search_cruz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L760) · `function` · L760
- [ ] <a id="scipy-optimize-_linesearch-py-l832-nonmonotone-line-search-cheng"></a>[`_nonmonotone_line_search_cheng`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linesearch.py#L832) · `function` · L832

<a id="file-scipy-optimize-_linprog-py"></a>

## [`scipy/optimize/_linprog.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog.py)

- [ ] <a id="scipy-optimize-_linprog-py-l42-linprog-verbose-callback"></a>[`linprog_verbose_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog.py#L42) · `function` · L42
- [ ] <a id="scipy-optimize-_linprog-py-l98-linprog-verbose-callback-lambda-45"></a>[`linprog_verbose_callback.<lambda:45>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog.py#L98) · `lambda` · L98
- [ ] <a id="scipy-optimize-_linprog-py-l123-linprog-terse-callback"></a>[`linprog_terse_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog.py#L123) · `function` · L123
- [ ] <a id="scipy-optimize-_linprog-py-l178-linprog"></a>[`linprog`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog.py#L178) · `function` · L178

<a id="file-scipy-optimize-_linprog_doc-py"></a>

## [`scipy/optimize/_linprog_doc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py)

- [ ] <a id="scipy-optimize-_linprog_doc-py-l8-linprog-highs-doc"></a>[`_linprog_highs_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py#L8) · `function` · L8
- [ ] <a id="scipy-optimize-_linprog_doc-py-l292-linprog-highs-ds-doc"></a>[`_linprog_highs_ds_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py#L292) · `function` · L292
- [ ] <a id="scipy-optimize-_linprog_doc-py-l533-linprog-highs-ipm-doc"></a>[`_linprog_highs_ipm_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py#L533) · `function` · L533
- [ ] <a id="scipy-optimize-_linprog_doc-py-l761-linprog-ip-doc"></a>[`_linprog_ip_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py#L761) · `function` · L761
- [ ] <a id="scipy-optimize-_linprog_doc-py-l1092-linprog-rs-doc"></a>[`_linprog_rs_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py#L1092) · `function` · L1092
- [ ] <a id="scipy-optimize-_linprog_doc-py-l1278-linprog-simplex-doc"></a>[`_linprog_simplex_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_doc.py#L1278) · `function` · L1278

<a id="file-scipy-optimize-_linprog_highs-py"></a>

## [`scipy/optimize/_linprog_highs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_highs.py)

- [ ] <a id="scipy-optimize-_linprog_highs-py-l34-highs-to-scipy-status-message"></a>[`_highs_to_scipy_status_message`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_highs.py#L34) · `function` · L34
- [ ] <a id="scipy-optimize-_linprog_highs-py-l64-replace-inf"></a>[`_replace_inf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_highs.py#L64) · `function` · L64
- [ ] <a id="scipy-optimize-_linprog_highs-py-l72-convert-to-highs-enum"></a>[`_convert_to_highs_enum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_highs.py#L72) · `function` · L72
- [ ] <a id="scipy-optimize-_linprog_highs-py-l89-linprog-highs"></a>[`_linprog_highs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_highs.py#L89) · `function` · L89

<a id="file-scipy-optimize-_linprog_ip-py"></a>

## [`scipy/optimize/_linprog_ip.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py)

- [ ] <a id="scipy-optimize-_linprog_ip-py-l44-get-solver"></a>[`_get_solver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L44) · `function` · L44
- [ ] <a id="scipy-optimize-_linprog_ip-py-l89-get-solver-solve"></a>[`_get_solver.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L89) · `nested` · L89
- [ ] <a id="scipy-optimize-_linprog_ip-py-l121-get-solver-solve"></a>[`_get_solver.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L121) · `nested` · L121
- [ ] <a id="scipy-optimize-_linprog_ip-py-l126-get-solver-solve"></a>[`_get_solver.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L126) · `nested` · L126
- [ ] <a id="scipy-optimize-_linprog_ip-py-l131-get-solver-solve"></a>[`_get_solver.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L131) · `nested` · L131
- [ ] <a id="scipy-optimize-_linprog_ip-py-l147-get-delta"></a>[`_get_delta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L147) · `function` · L147
- [ ] <a id="scipy-optimize-_linprog_ip-py-l348-sym-solve"></a>[`_sym_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L348) · `function` · L348
- [ ] <a id="scipy-optimize-_linprog_ip-py-l368-get-step"></a>[`_get_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L368) · `function` · L368
- [ ] <a id="scipy-optimize-_linprog_ip-py-l394-get-message"></a>[`_get_message`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L394) · `function` · L394
- [ ] <a id="scipy-optimize-_linprog_ip-py-l431-do-step"></a>[`_do_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L431) · `function` · L431
- [ ] <a id="scipy-optimize-_linprog_ip-py-l451-get-blind-start"></a>[`_get_blind_start`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L451) · `function` · L451
- [ ] <a id="scipy-optimize-_linprog_ip-py-l472-indicators"></a>[`_indicators`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L472) · `function` · L472
- [ ] <a id="scipy-optimize-_linprog_ip-py-l490-indicators-r-p"></a>[`_indicators.r_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L490) · `nested` · L490
- [ ] <a id="scipy-optimize-_linprog_ip-py-l493-indicators-r-d"></a>[`_indicators.r_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L493) · `nested` · L493
- [ ] <a id="scipy-optimize-_linprog_ip-py-l496-indicators-r-g"></a>[`_indicators.r_g`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L496) · `nested` · L496
- [ ] <a id="scipy-optimize-_linprog_ip-py-l500-indicators-mu"></a>[`_indicators.mu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L500) · `nested` · L500
- [ ] <a id="scipy-optimize-_linprog_ip-py-l505-indicators-norm"></a>[`_indicators.norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L505) · `nested` · L505
- [ ] <a id="scipy-optimize-_linprog_ip-py-l521-display-iter"></a>[`_display_iter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L521) · `function` · L521
- [ ] <a id="scipy-optimize-_linprog_ip-py-l569-ip-hsd"></a>[`_ip_hsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L569) · `function` · L569
- [ ] <a id="scipy-optimize-_linprog_ip-py-l751-ip-hsd-eta"></a>[`_ip_hsd.eta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L751) · `nested` · L751
- [ ] <a id="scipy-optimize-_linprog_ip-py-l760-ip-hsd-eta"></a>[`_ip_hsd.eta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L760) · `nested` · L760
- [ ] <a id="scipy-optimize-_linprog_ip-py-l836-linprog-ip"></a>[`_linprog_ip`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_ip.py#L836) · `function` · L836

<a id="file-scipy-optimize-_linprog_rs-py"></a>

## [`scipy/optimize/_linprog_rs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py)

- [ ] <a id="scipy-optimize-_linprog_rs-py-l31-phase-one"></a>[`_phase_one`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L31) · `function` · L31
- [ ] <a id="scipy-optimize-_linprog_rs-py-l101-get-more-basis-columns"></a>[`_get_more_basis_columns`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L101) · `function` · L101
- [ ] <a id="scipy-optimize-_linprog_rs-py-l136-generate-auxiliary-problem"></a>[`_generate_auxiliary_problem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L136) · `function` · L136
- [ ] <a id="scipy-optimize-_linprog_rs-py-l239-select-singleton-columns"></a>[`_select_singleton_columns`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L239) · `function` · L239
- [ ] <a id="scipy-optimize-_linprog_rs-py-l271-find-nonzero-rows"></a>[`_find_nonzero_rows`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L271) · `function` · L271
- [ ] <a id="scipy-optimize-_linprog_rs-py-l279-select-enter-pivot"></a>[`_select_enter_pivot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L279) · `function` · L279
- [ ] <a id="scipy-optimize-_linprog_rs-py-l290-display-iter"></a>[`_display_iter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L290) · `function` · L290
- [ ] <a id="scipy-optimize-_linprog_rs-py-l312-display-and-callback"></a>[`_display_and_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L312) · `function` · L312
- [ ] <a id="scipy-optimize-_linprog_rs-py-l334-phase-two"></a>[`_phase_two`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L334) · `function` · L334
- [ ] <a id="scipy-optimize-_linprog_rs-py-l417-linprog-rs"></a>[`_linprog_rs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_rs.py#L417) · `function` · L417

<a id="file-scipy-optimize-_linprog_simplex-py"></a>

## [`scipy/optimize/_linprog_simplex.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_simplex.py)

- [ ] <a id="scipy-optimize-_linprog_simplex-py-l37-pivot-col"></a>[`_pivot_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_simplex.py#L37) · `function` · L37
- [ ] <a id="scipy-optimize-_linprog_simplex-py-l98-pivot-row"></a>[`_pivot_row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_simplex.py#L98) · `function` · L98
- [ ] <a id="scipy-optimize-_linprog_simplex-py-l169-apply-pivot"></a>[`_apply_pivot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_simplex.py#L169) · `function` · L169
- [ ] <a id="scipy-optimize-_linprog_simplex-py-l232-solve-simplex"></a>[`_solve_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_simplex.py#L232) · `function` · L232
- [ ] <a id="scipy-optimize-_linprog_simplex-py-l438-linprog-simplex"></a>[`_linprog_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_simplex.py#L438) · `function` · L438

<a id="file-scipy-optimize-_linprog_util-py"></a>

## [`scipy/optimize/_linprog_util.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py)

- [ ] <a id="scipy-optimize-_linprog_util-py-l91-check-sparse-inputs"></a>[`_check_sparse_inputs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L91) · `function` · L91
- [ ] <a id="scipy-optimize-_linprog_util-py-l160-format-a-constraints"></a>[`_format_A_constraints`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L160) · `function` · L160
- [ ] <a id="scipy-optimize-_linprog_util-py-l191-format-b-constraints"></a>[`_format_b_constraints`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L191) · `function` · L191
- [ ] <a id="scipy-optimize-_linprog_util-py-l213-clean-inputs"></a>[`_clean_inputs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L213) · `function` · L213
- [ ] <a id="scipy-optimize-_linprog_util-py-l477-presolve"></a>[`_presolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L477) · `function` · L477
- [ ] <a id="scipy-optimize-_linprog_util-py-l627-presolve-where"></a>[`_presolve.where`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L627) · `nested` · L627
- [ ] <a id="scipy-optimize-_linprog_util-py-l800-presolve-rev"></a>[`_presolve.rev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L800) · `nested` · L800
- [ ] <a id="scipy-optimize-_linprog_util-py-l919-parse-linprog"></a>[`_parse_linprog`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L919) · `function` · L919
- [ ] <a id="scipy-optimize-_linprog_util-py-l1030-get-abc"></a>[`_get_Abc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1030) · `function` · L1030
- [ ] <a id="scipy-optimize-_linprog_util-py-l1122-get-abc-hstack"></a>[`_get_Abc.hstack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1122) · `nested` · L1122
- [ ] <a id="scipy-optimize-_linprog_util-py-l1125-get-abc-vstack"></a>[`_get_Abc.vstack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1125) · `nested` · L1125
- [ ] <a id="scipy-optimize-_linprog_util-py-l1226-round-to-power-of-two"></a>[`_round_to_power_of_two`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1226) · `function` · L1226
- [ ] <a id="scipy-optimize-_linprog_util-py-l1233-autoscale"></a>[`_autoscale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1233) · `function` · L1233
- [ ] <a id="scipy-optimize-_linprog_util-py-l1271-unscale"></a>[`_unscale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1271) · `function` · L1271
- [ ] <a id="scipy-optimize-_linprog_util-py-l1286-display-summary"></a>[`_display_summary`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1286) · `function` · L1286
- [ ] <a id="scipy-optimize-_linprog_util-py-l1314-postsolve"></a>[`_postsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1314) · `function` · L1314
- [ ] <a id="scipy-optimize-_linprog_util-py-l1418-check-result"></a>[`_check_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_util.py#L1418) · `function` · L1418

<a id="file-scipy-optimize-_lsapmodule-c"></a>

## [`scipy/optimize/_lsapmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsapmodule.c)

- [ ] <a id="scipy-optimize-_lsapmodule-c-l36-linear-sum-assignment"></a>[`linear_sum_assignment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsapmodule.c#L36) · `c` · L36
- [ ] <a id="scipy-optimize-_lsapmodule-c-l90-if"></a>[`if`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsapmodule.c#L90) · `c` · L90
- [ ] <a id="scipy-optimize-_lsapmodule-c-l96-if"></a>[`if`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsapmodule.c#L96) · `c` · L96
- [ ] <a id="scipy-optimize-_lsapmodule-c-l190-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsapmodule.c#L190) · `c` · L190
- [ ] <a id="scipy-optimize-_lsapmodule-c-l223-pyinit-lsap"></a>[`PyInit__lsap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsapmodule.c#L223) · `c` · L223

<a id="file-scipy-optimize-_milp-py"></a>

## [`scipy/optimize/_milp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_milp.py)

- [ ] <a id="scipy-optimize-_milp-py-l13-constraints-to-components"></a>[`_constraints_to_components`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_milp.py#L13) · `function` · L13
- [ ] <a id="scipy-optimize-_milp-py-l78-milp-iv"></a>[`_milp_iv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_milp.py#L78) · `function` · L78
- [ ] <a id="scipy-optimize-_milp-py-l154-milp"></a>[`milp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_milp.py#L154) · `function` · L154

<a id="file-scipy-optimize-_minimize-py"></a>

## [`scipy/optimize/_minimize.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py)

- [ ] <a id="scipy-optimize-_minimize-py-l54-minimize"></a>[`minimize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L54) · `function` · L54
- [ ] <a id="scipy-optimize-_minimize-py-l831-minimize-scalar"></a>[`minimize_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L831) · `function` · L831
- [ ] <a id="scipy-optimize-_minimize-py-l1042-remove-from-bounds"></a>[`_remove_from_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1042) · `function` · L1042
- [ ] <a id="scipy-optimize-_minimize-py-l1049-patch-callback-equal-variables"></a>[`_Patch_Callback_Equal_Variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1049) · `class` · L1049
- [ ] <a id="scipy-optimize-_minimize-py-l1051-patch-callback-equal-variables-init"></a>[`_Patch_Callback_Equal_Variables.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1051) · `method` · L1051
- [ ] <a id="scipy-optimize-_minimize-py-l1056-patch-callback-equal-variables-call"></a>[`_Patch_Callback_Equal_Variables.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1056) · `method` · L1056
- [ ] <a id="scipy-optimize-_minimize-py-l1065-remove-from-func"></a>[`_Remove_From_Func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1065) · `class` · L1065
- [ ] <a id="scipy-optimize-_minimize-py-l1067-remove-from-func-init"></a>[`_Remove_From_Func.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1067) · `method` · L1067
- [ ] <a id="scipy-optimize-_minimize-py-l1074-remove-from-func-call"></a>[`_Remove_From_Func.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1074) · `method` · L1074
- [ ] <a id="scipy-optimize-_minimize-py-l1094-add-to-array"></a>[`_add_to_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1094) · `function` · L1094
- [ ] <a id="scipy-optimize-_minimize-py-l1105-validate-bounds"></a>[`_validate_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1105) · `function` · L1105
- [ ] <a id="scipy-optimize-_minimize-py-l1121-standardize-bounds"></a>[`standardize_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1121) · `function` · L1121
- [ ] <a id="scipy-optimize-_minimize-py-l1134-standardize-constraints"></a>[`standardize_constraints`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1134) · `function` · L1134
- [ ] <a id="scipy-optimize-_minimize-py-l1160-optimize-result-for-equal-bounds"></a>[`_optimize_result_for_equal_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py#L1160) · `function` · L1160

<a id="file-scipy-optimize-_minpack_py-py"></a>

## [`scipy/optimize/_minpack_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py)

- [ ] <a id="scipy-optimize-_minpack_py-py-l22-check-func"></a>[`_check_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L22) · `function` · L22
- [ ] <a id="scipy-optimize-_minpack_py-py-l46-fsolve"></a>[`fsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L46) · `function` · L46
- [ ] <a id="scipy-optimize-_minpack_py-py-l153-fsolve-wrapped-func"></a>[`fsolve._wrapped_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L153) · `nested` · L153
- [ ] <a id="scipy-optimize-_minpack_py-py-l194-root-hybr"></a>[`_root_hybr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L194) · `function` · L194
- [ ] <a id="scipy-optimize-_minpack_py-py-l292-leastsq"></a>[`leastsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L292) · `function` · L292
- [ ] <a id="scipy-optimize-_minpack_py-py-l510-lightweight-memoizer"></a>[`_lightweight_memoizer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L510) · `function` · L510
- [ ] <a id="scipy-optimize-_minpack_py-py-l514-lightweight-memoizer-memoized-func"></a>[`_lightweight_memoizer._memoized_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L514) · `nested` · L514
- [ ] <a id="scipy-optimize-_minpack_py-py-l537-wrap-func"></a>[`_wrap_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L537) · `function` · L537
- [ ] <a id="scipy-optimize-_minpack_py-py-l539-wrap-func-func-wrapped"></a>[`_wrap_func.func_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L539) · `nested` · L539
- [ ] <a id="scipy-optimize-_minpack_py-py-l542-wrap-func-func-wrapped"></a>[`_wrap_func.func_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L542) · `nested` · L542
- [ ] <a id="scipy-optimize-_minpack_py-py-l553-wrap-func-func-wrapped"></a>[`_wrap_func.func_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L553) · `nested` · L553
- [ ] <a id="scipy-optimize-_minpack_py-py-l558-wrap-jac"></a>[`_wrap_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L558) · `function` · L558
- [ ] <a id="scipy-optimize-_minpack_py-py-l560-wrap-jac-jac-wrapped"></a>[`_wrap_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L560) · `nested` · L560
- [ ] <a id="scipy-optimize-_minpack_py-py-l563-wrap-jac-jac-wrapped"></a>[`_wrap_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L563) · `nested` · L563
- [ ] <a id="scipy-optimize-_minpack_py-py-l566-wrap-jac-jac-wrapped"></a>[`_wrap_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L566) · `nested` · L566
- [ ] <a id="scipy-optimize-_minpack_py-py-l573-initialize-feasible"></a>[`_initialize_feasible`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L573) · `function` · L573
- [ ] <a id="scipy-optimize-_minpack_py-py-l590-curve-fit"></a>[`curve_fit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L590) · `function` · L590
- [ ] <a id="scipy-optimize-_minpack_py-py-l1080-check-gradient"></a>[`check_gradient`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L1080) · `function` · L1080
- [ ] <a id="scipy-optimize-_minpack_py-py-l1111-del2"></a>[`_del2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L1111) · `function` · L1111
- [ ] <a id="scipy-optimize-_minpack_py-py-l1115-relerr"></a>[`_relerr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L1115) · `function` · L1115
- [ ] <a id="scipy-optimize-_minpack_py-py-l1119-fixed-point-helper"></a>[`_fixed_point_helper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L1119) · `function` · L1119
- [ ] <a id="scipy-optimize-_minpack_py-py-l1137-fixed-point"></a>[`fixed_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpack_py.py#L1137) · `function` · L1137

<a id="file-scipy-optimize-_minpackmodule-c"></a>

## [`scipy/optimize/_minpackmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c)

- [ ] <a id="scipy-optimize-_minpackmodule-c-l8-pyerr"></a>[`PYERR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L8) · `macro` · L8
- [ ] <a id="scipy-optimize-_minpackmodule-c-l9-pyerr2"></a>[`PYERR2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L9) · `macro` · L9
- [ ] <a id="scipy-optimize-_minpackmodule-c-l11-store-vars"></a>[`STORE_VARS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L11) · `macro` · L11
- [ ] <a id="scipy-optimize-_minpackmodule-c-l12-store-vars-no-info"></a>[`STORE_VARS_NO_INFO`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L12) · `macro` · L12
- [ ] <a id="scipy-optimize-_minpackmodule-c-l14-init-func"></a>[`INIT_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L14) · `macro` · L14
- [ ] <a id="scipy-optimize-_minpackmodule-c-l30-init-jac-func"></a>[`INIT_JAC_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L30) · `macro` · L30
- [ ] <a id="scipy-optimize-_minpackmodule-c-l46-restore-jac-func"></a>[`RESTORE_JAC_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L46) · `macro` · L46
- [ ] <a id="scipy-optimize-_minpackmodule-c-l51-restore-func"></a>[`RESTORE_FUNC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L51) · `macro` · L51
- [ ] <a id="scipy-optimize-_minpackmodule-c-l69-matrixc2f"></a>[`MATRIXC2F`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L69) · `macro` · L69
- [ ] <a id="scipy-optimize-_minpackmodule-c-l83-call-python-function"></a>[`call_python_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L83) · `c` · L83
- [ ] <a id="scipy-optimize-_minpackmodule-c-l156-init-callback"></a>[`init_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L156) · `c` · L156
- [ ] <a id="scipy-optimize-_minpackmodule-c-l171-release-callback"></a>[`release_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L171) · `c` · L171
- [ ] <a id="scipy-optimize-_minpackmodule-c-l176-init-jac-callback"></a>[`init_jac_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L176) · `c` · L176
- [ ] <a id="scipy-optimize-_minpackmodule-c-l196-raw-multipack-calling-function"></a>[`raw_multipack_calling_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L196) · `c` · L196
- [ ] <a id="scipy-optimize-_minpackmodule-c-l222-jac-multipack-calling-function"></a>[`jac_multipack_calling_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L222) · `c` · L222
- [ ] <a id="scipy-optimize-_minpackmodule-c-l265-raw-multipack-lm-function"></a>[`raw_multipack_lm_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L265) · `c` · L265
- [ ] <a id="scipy-optimize-_minpackmodule-c-l289-jac-multipack-lm-function"></a>[`jac_multipack_lm_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L289) · `c` · L289
- [ ] <a id="scipy-optimize-_minpackmodule-c-l376-minpack-hybrd"></a>[`minpack_hybrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L376) · `c` · L376
- [ ] <a id="scipy-optimize-_minpackmodule-c-l521-minpack-hybrj"></a>[`minpack_hybrj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L521) · `c` · L521
- [ ] <a id="scipy-optimize-_minpackmodule-c-l666-minpack-lmdif"></a>[`minpack_lmdif`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L666) · `c` · L666
- [ ] <a id="scipy-optimize-_minpackmodule-c-l809-minpack-lmder"></a>[`minpack_lmder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L809) · `c` · L809
- [ ] <a id="scipy-optimize-_minpackmodule-c-l948-minpack-chkder"></a>[`minpack_chkder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L948) · `c` · L948
- [ ] <a id="scipy-optimize-_minpackmodule-c-l1021-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L1021) · `c` · L1021
- [ ] <a id="scipy-optimize-_minpackmodule-c-l1058-pyinit-minpack"></a>[`PyInit__minpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minpackmodule.c#L1058) · `c` · L1058

<a id="file-scipy-optimize-_nnls-py"></a>

## [`scipy/optimize/_nnls.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nnls.py)

- [ ] <a id="scipy-optimize-_nnls-py-l8-nnls"></a>[`nnls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nnls.py#L8) · `function` · L8

<a id="file-scipy-optimize-_nonlin-py"></a>

## [`scipy/optimize/_nonlin.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py)

- [ ] <a id="scipy-optimize-_nonlin-py-l34-noconvergence"></a>[`NoConvergence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L34) · `class` · L34
- [ ] <a id="scipy-optimize-_nonlin-py-l40-maxnorm"></a>[`maxnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L40) · `function` · L40
- [ ] <a id="scipy-optimize-_nonlin-py-l44-as-inexact"></a>[`_as_inexact`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L44) · `function` · L44
- [ ] <a id="scipy-optimize-_nonlin-py-l52-array-like"></a>[`_array_like`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L52) · `function` · L52
- [ ] <a id="scipy-optimize-_nonlin-py-l59-safe-norm"></a>[`_safe_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L59) · `function` · L59
- [ ] <a id="scipy-optimize-_nonlin-py-l121-set-doc"></a>[`_set_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L121) · `function` · L121
- [ ] <a id="scipy-optimize-_nonlin-py-l126-set-doc-class"></a>[`_set_doc_class`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L126) · `function` · L126
- [ ] <a id="scipy-optimize-_nonlin-py-l134-nonlin-solve"></a>[`nonlin_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L134) · `function` · L134
- [ ] <a id="scipy-optimize-_nonlin-py-l185-nonlin-solve-func"></a>[`nonlin_solve.func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L185) · `nested` · L185
- [ ] <a id="scipy-optimize-_nonlin-py-l283-nonlin-line-search"></a>[`_nonlin_line_search`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L283) · `function` · L283
- [ ] <a id="scipy-optimize-_nonlin-py-l290-nonlin-line-search-phi"></a>[`_nonlin_line_search.phi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L290) · `nested` · L290
- [ ] <a id="scipy-optimize-_nonlin-py-l302-nonlin-line-search-derphi"></a>[`_nonlin_line_search.derphi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L302) · `nested` · L302
- [ ] <a id="scipy-optimize-_nonlin-py-l328-terminationcondition"></a>[`TerminationCondition`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L328) · `class` · L328
- [ ] <a id="scipy-optimize-_nonlin-py-l341-terminationcondition-init"></a>[`TerminationCondition.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L341) · `method` · L341
- [ ] <a id="scipy-optimize-_nonlin-py-l365-terminationcondition-check"></a>[`TerminationCondition.check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L365) · `method` · L365
- [ ] <a id="scipy-optimize-_nonlin-py-l392-jacobian"></a>[`Jacobian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L392) · `class` · L392
- [ ] <a id="scipy-optimize-_nonlin-py-l433-jacobian-init"></a>[`Jacobian.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L433) · `method` · L433
- [ ] <a id="scipy-optimize-_nonlin-py-l444-jacobian-init-array"></a>[`Jacobian.__init__.__array__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L444) · `nested` · L444
- [ ] <a id="scipy-optimize-_nonlin-py-l449-jacobian-aspreconditioner"></a>[`Jacobian.aspreconditioner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L449) · `method` · L449
- [ ] <a id="scipy-optimize-_nonlin-py-l452-jacobian-solve"></a>[`Jacobian.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L452) · `method` · L452
- [ ] <a id="scipy-optimize-_nonlin-py-l455-jacobian-update"></a>[`Jacobian.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L455) · `method` · L455
- [ ] <a id="scipy-optimize-_nonlin-py-l458-jacobian-setup"></a>[`Jacobian.setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L458) · `method` · L458
- [ ] <a id="scipy-optimize-_nonlin-py-l467-inversejacobian"></a>[`InverseJacobian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L467) · `class` · L467
- [ ] <a id="scipy-optimize-_nonlin-py-l492-inversejacobian-init"></a>[`InverseJacobian.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L492) · `method` · L492
- [ ] <a id="scipy-optimize-_nonlin-py-l502-inversejacobian-shape"></a>[`InverseJacobian.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L502) · `method` · L502
- [ ] <a id="scipy-optimize-_nonlin-py-l506-inversejacobian-dtype"></a>[`InverseJacobian.dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L506) · `method` · L506
- [ ] <a id="scipy-optimize-_nonlin-py-l510-asjacobian"></a>[`asjacobian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L510) · `function` · L510
- [ ] <a id="scipy-optimize-_nonlin-py-l526-asjacobian-matvec-lambda"></a>[`asjacobian.matvec=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L526) · `lambda` · L526
- [ ] <a id="scipy-optimize-_nonlin-py-l527-asjacobian-rmatvec-lambda"></a>[`asjacobian.rmatvec=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L527) · `lambda` · L527
- [ ] <a id="scipy-optimize-_nonlin-py-l528-asjacobian-solve-lambda"></a>[`asjacobian.solve=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L528) · `lambda` · L528
- [ ] <a id="scipy-optimize-_nonlin-py-l529-asjacobian-rsolve-lambda"></a>[`asjacobian.rsolve=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L529) · `lambda` · L529
- [ ] <a id="scipy-optimize-_nonlin-py-l534-asjacobian-matvec-lambda"></a>[`asjacobian.matvec=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L534) · `lambda` · L534
- [ ] <a id="scipy-optimize-_nonlin-py-l535-asjacobian-rmatvec-lambda"></a>[`asjacobian.rmatvec=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L535) · `lambda` · L535
- [ ] <a id="scipy-optimize-_nonlin-py-l536-asjacobian-solve-lambda"></a>[`asjacobian.solve=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L536) · `lambda` · L536
- [ ] <a id="scipy-optimize-_nonlin-py-l537-asjacobian-rsolve-lambda"></a>[`asjacobian.rsolve=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L537) · `lambda` · L537
- [ ] <a id="scipy-optimize-_nonlin-py-l550-asjacobian-jac"></a>[`asjacobian.Jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L550) · `class` · L550
- [ ] <a id="scipy-optimize-_nonlin-py-l551-asjacobian-jac-update"></a>[`asjacobian.Jac.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L551) · `method` · L551
- [ ] <a id="scipy-optimize-_nonlin-py-l554-asjacobian-jac-solve"></a>[`asjacobian.Jac.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L554) · `method` · L554
- [ ] <a id="scipy-optimize-_nonlin-py-l563-asjacobian-jac-matvec"></a>[`asjacobian.Jac.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L563) · `method` · L563
- [ ] <a id="scipy-optimize-_nonlin-py-l572-asjacobian-jac-rsolve"></a>[`asjacobian.Jac.rsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L572) · `method` · L572
- [ ] <a id="scipy-optimize-_nonlin-py-l581-asjacobian-jac-rmatvec"></a>[`asjacobian.Jac.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L581) · `method` · L581
- [ ] <a id="scipy-optimize-_nonlin-py-l606-genericbroyden"></a>[`GenericBroyden`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L606) · `class` · L606
- [ ] <a id="scipy-optimize-_nonlin-py-l610-genericbroyden-setup"></a>[`GenericBroyden.setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L610) · `method` · L610
- [ ] <a id="scipy-optimize-_nonlin-py-l624-genericbroyden-update"></a>[`GenericBroyden._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L624) · `method` · L624
- [ ] <a id="scipy-optimize-_nonlin-py-l627-genericbroyden-update"></a>[`GenericBroyden.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L627) · `method` · L627
- [ ] <a id="scipy-optimize-_nonlin-py-l635-lowrankmatrix"></a>[`LowRankMatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L635) · `class` · L635
- [ ] <a id="scipy-optimize-_nonlin-py-l649-lowrankmatrix-init"></a>[`LowRankMatrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L649) · `method` · L649
- [ ] <a id="scipy-optimize-_nonlin-py-l658-lowrankmatrix-matvec"></a>[`LowRankMatrix._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L658) · `method` · L658
- [ ] <a id="scipy-optimize-_nonlin-py-l668-lowrankmatrix-solve"></a>[`LowRankMatrix._solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L668) · `method` · L668
- [ ] <a id="scipy-optimize-_nonlin-py-l695-lowrankmatrix-matvec"></a>[`LowRankMatrix.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L695) · `method` · L695
- [ ] <a id="scipy-optimize-_nonlin-py-l701-lowrankmatrix-rmatvec"></a>[`LowRankMatrix.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L701) · `method` · L701
- [ ] <a id="scipy-optimize-_nonlin-py-l707-lowrankmatrix-solve"></a>[`LowRankMatrix.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L707) · `method` · L707
- [ ] <a id="scipy-optimize-_nonlin-py-l713-lowrankmatrix-rsolve"></a>[`LowRankMatrix.rsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L713) · `method` · L713
- [ ] <a id="scipy-optimize-_nonlin-py-l719-lowrankmatrix-append"></a>[`LowRankMatrix.append`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L719) · `method` · L719
- [ ] <a id="scipy-optimize-_nonlin-py-l730-lowrankmatrix-array"></a>[`LowRankMatrix.__array__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L730) · `method` · L730
- [ ] <a id="scipy-optimize-_nonlin-py-l747-lowrankmatrix-collapse"></a>[`LowRankMatrix.collapse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L747) · `method` · L747
- [ ] <a id="scipy-optimize-_nonlin-py-l754-lowrankmatrix-restart-reduce"></a>[`LowRankMatrix.restart_reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L754) · `method` · L754
- [ ] <a id="scipy-optimize-_nonlin-py-l765-lowrankmatrix-simple-reduce"></a>[`LowRankMatrix.simple_reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L765) · `method` · L765
- [ ] <a id="scipy-optimize-_nonlin-py-l776-lowrankmatrix-svd-reduce"></a>[`LowRankMatrix.svd_reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L776) · `method` · L776
- [ ] <a id="scipy-optimize-_nonlin-py-l866-broydenfirst"></a>[`BroydenFirst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L866) · `class` · L866
- [ ] <a id="scipy-optimize-_nonlin-py-l919-broydenfirst-init"></a>[`BroydenFirst.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L919) · `method` · L919
- [ ] <a id="scipy-optimize-_nonlin-py-l936-broydenfirst-init-self-reduce"></a>[`BroydenFirst.__init__.self._reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L936) · `lambda` · L936
- [ ] <a id="scipy-optimize-_nonlin-py-l938-broydenfirst-init-self-reduce"></a>[`BroydenFirst.__init__.self._reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L938) · `lambda` · L938
- [ ] <a id="scipy-optimize-_nonlin-py-l940-broydenfirst-init-self-reduce"></a>[`BroydenFirst.__init__.self._reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L940) · `lambda` · L940
- [ ] <a id="scipy-optimize-_nonlin-py-l944-broydenfirst-setup"></a>[`BroydenFirst.setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L944) · `method` · L944
- [ ] <a id="scipy-optimize-_nonlin-py-l948-broydenfirst-todense"></a>[`BroydenFirst.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L948) · `method` · L948
- [ ] <a id="scipy-optimize-_nonlin-py-l951-broydenfirst-solve"></a>[`BroydenFirst.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L951) · `method` · L951
- [ ] <a id="scipy-optimize-_nonlin-py-l959-broydenfirst-matvec"></a>[`BroydenFirst.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L959) · `method` · L959
- [ ] <a id="scipy-optimize-_nonlin-py-l962-broydenfirst-rsolve"></a>[`BroydenFirst.rsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L962) · `method` · L962
- [ ] <a id="scipy-optimize-_nonlin-py-l965-broydenfirst-rmatvec"></a>[`BroydenFirst.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L965) · `method` · L965
- [ ] <a id="scipy-optimize-_nonlin-py-l968-broydenfirst-update"></a>[`BroydenFirst._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L968) · `method` · L968
- [ ] <a id="scipy-optimize-_nonlin-py-l978-broydensecond"></a>[`BroydenSecond`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L978) · `class` · L978
- [ ] <a id="scipy-optimize-_nonlin-py-l1029-broydensecond-update"></a>[`BroydenSecond._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1029) · `method` · L1029
- [ ] <a id="scipy-optimize-_nonlin-py-l1042-anderson"></a>[`Anderson`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1042) · `class` · L1042
- [ ] <a id="scipy-optimize-_nonlin-py-l1113-anderson-init"></a>[`Anderson.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1113) · `method` · L1113
- [ ] <a id="scipy-optimize-_nonlin-py-l1122-anderson-solve"></a>[`Anderson.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1122) · `method` · L1122
- [ ] <a id="scipy-optimize-_nonlin-py-l1145-anderson-matvec"></a>[`Anderson.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1145) · `method` · L1145
- [ ] <a id="scipy-optimize-_nonlin-py-l1168-anderson-update"></a>[`Anderson._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1168) · `method` · L1168
- [ ] <a id="scipy-optimize-_nonlin-py-l1198-diagbroyden"></a>[`DiagBroyden`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1198) · `class` · L1198
- [ ] <a id="scipy-optimize-_nonlin-py-l1239-diagbroyden-init"></a>[`DiagBroyden.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1239) · `method` · L1239
- [ ] <a id="scipy-optimize-_nonlin-py-l1243-diagbroyden-setup"></a>[`DiagBroyden.setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1243) · `method` · L1243
- [ ] <a id="scipy-optimize-_nonlin-py-l1247-diagbroyden-solve"></a>[`DiagBroyden.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1247) · `method` · L1247
- [ ] <a id="scipy-optimize-_nonlin-py-l1250-diagbroyden-matvec"></a>[`DiagBroyden.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1250) · `method` · L1250
- [ ] <a id="scipy-optimize-_nonlin-py-l1253-diagbroyden-rsolve"></a>[`DiagBroyden.rsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1253) · `method` · L1253
- [ ] <a id="scipy-optimize-_nonlin-py-l1256-diagbroyden-rmatvec"></a>[`DiagBroyden.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1256) · `method` · L1256
- [ ] <a id="scipy-optimize-_nonlin-py-l1259-diagbroyden-todense"></a>[`DiagBroyden.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1259) · `method` · L1259
- [ ] <a id="scipy-optimize-_nonlin-py-l1262-diagbroyden-update"></a>[`DiagBroyden._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1262) · `method` · L1262
- [ ] <a id="scipy-optimize-_nonlin-py-l1266-linearmixing"></a>[`LinearMixing`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1266) · `class` · L1266
- [ ] <a id="scipy-optimize-_nonlin-py-l1289-linearmixing-init"></a>[`LinearMixing.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1289) · `method` · L1289
- [ ] <a id="scipy-optimize-_nonlin-py-l1293-linearmixing-solve"></a>[`LinearMixing.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1293) · `method` · L1293
- [ ] <a id="scipy-optimize-_nonlin-py-l1296-linearmixing-matvec"></a>[`LinearMixing.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1296) · `method` · L1296
- [ ] <a id="scipy-optimize-_nonlin-py-l1299-linearmixing-rsolve"></a>[`LinearMixing.rsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1299) · `method` · L1299
- [ ] <a id="scipy-optimize-_nonlin-py-l1302-linearmixing-rmatvec"></a>[`LinearMixing.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1302) · `method` · L1302
- [ ] <a id="scipy-optimize-_nonlin-py-l1305-linearmixing-todense"></a>[`LinearMixing.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1305) · `method` · L1305
- [ ] <a id="scipy-optimize-_nonlin-py-l1308-linearmixing-update"></a>[`LinearMixing._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1308) · `method` · L1308
- [ ] <a id="scipy-optimize-_nonlin-py-l1312-excitingmixing"></a>[`ExcitingMixing`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1312) · `class` · L1312
- [ ] <a id="scipy-optimize-_nonlin-py-l1339-excitingmixing-init"></a>[`ExcitingMixing.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1339) · `method` · L1339
- [ ] <a id="scipy-optimize-_nonlin-py-l1345-excitingmixing-setup"></a>[`ExcitingMixing.setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1345) · `method` · L1345
- [ ] <a id="scipy-optimize-_nonlin-py-l1349-excitingmixing-solve"></a>[`ExcitingMixing.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1349) · `method` · L1349
- [ ] <a id="scipy-optimize-_nonlin-py-l1352-excitingmixing-matvec"></a>[`ExcitingMixing.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1352) · `method` · L1352
- [ ] <a id="scipy-optimize-_nonlin-py-l1355-excitingmixing-rsolve"></a>[`ExcitingMixing.rsolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1355) · `method` · L1355
- [ ] <a id="scipy-optimize-_nonlin-py-l1358-excitingmixing-rmatvec"></a>[`ExcitingMixing.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1358) · `method` · L1358
- [ ] <a id="scipy-optimize-_nonlin-py-l1361-excitingmixing-todense"></a>[`ExcitingMixing.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1361) · `method` · L1361
- [ ] <a id="scipy-optimize-_nonlin-py-l1364-excitingmixing-update"></a>[`ExcitingMixing._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1364) · `method` · L1364
- [ ] <a id="scipy-optimize-_nonlin-py-l1375-krylovjacobian"></a>[`KrylovJacobian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1375) · `class` · L1375
- [ ] <a id="scipy-optimize-_nonlin-py-l1477-krylovjacobian-init"></a>[`KrylovJacobian.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1477) · `method` · L1477
- [ ] <a id="scipy-optimize-_nonlin-py-l1552-krylovjacobian-update-diff-step"></a>[`KrylovJacobian._update_diff_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1552) · `method` · L1552
- [ ] <a id="scipy-optimize-_nonlin-py-l1557-krylovjacobian-matvec"></a>[`KrylovJacobian.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1557) · `method` · L1557
- [ ] <a id="scipy-optimize-_nonlin-py-l1567-krylovjacobian-solve"></a>[`KrylovJacobian.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1567) · `method` · L1567
- [ ] <a id="scipy-optimize-_nonlin-py-l1574-krylovjacobian-update"></a>[`KrylovJacobian.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1574) · `method` · L1574
- [ ] <a id="scipy-optimize-_nonlin-py-l1584-krylovjacobian-setup"></a>[`KrylovJacobian.setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1584) · `method` · L1584
- [ ] <a id="scipy-optimize-_nonlin-py-l1605-nonlin-wrapper"></a>[`_nonlin_wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_nonlin.py#L1605) · `function` · L1605

<a id="file-scipy-optimize-_numdiff-py"></a>

## [`scipy/optimize/_numdiff.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py)

- [ ] <a id="scipy-optimize-_numdiff-py-l14-adjust-scheme-to-bounds"></a>[`_adjust_scheme_to_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L14) · `function` · L14
- [ ] <a id="scipy-optimize-_numdiff-py-l94-eps-for-method"></a>[`_eps_for_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L94) · `function` · L94
- [ ] <a id="scipy-optimize-_numdiff-py-l147-compute-absolute-step"></a>[`_compute_absolute_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L147) · `function` · L147
- [ ] <a id="scipy-optimize-_numdiff-py-l206-prepare-bounds"></a>[`_prepare_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L206) · `function` · L206
- [ ] <a id="scipy-optimize-_numdiff-py-l227-group-columns"></a>[`group_columns`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L227) · `function` · L227
- [ ] <a id="scipy-optimize-_numdiff-py-l288-approx-derivative"></a>[`approx_derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L288) · `function` · L288
- [ ] <a id="scipy-optimize-_numdiff-py-l638-linear-operator-difference"></a>[`_linear_operator_difference`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L638) · `function` · L638
- [ ] <a id="scipy-optimize-_numdiff-py-l646-linear-operator-difference-matvec"></a>[`_linear_operator_difference.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L646) · `nested` · L646
- [ ] <a id="scipy-optimize-_numdiff-py-l656-linear-operator-difference-matvec"></a>[`_linear_operator_difference.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L656) · `nested` · L656
- [ ] <a id="scipy-optimize-_numdiff-py-l669-linear-operator-difference-matvec"></a>[`_linear_operator_difference.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L669) · `nested` · L669
- [ ] <a id="scipy-optimize-_numdiff-py-l683-dense-difference"></a>[`_dense_difference`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L683) · `function` · L683
- [ ] <a id="scipy-optimize-_numdiff-py-l694-dense-difference-x-generator2"></a>[`_dense_difference.x_generator2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L694) · `nested` · L694
- [ ] <a id="scipy-optimize-_numdiff-py-l715-dense-difference-x-generator3"></a>[`_dense_difference.x_generator3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L715) · `nested` · L715
- [ ] <a id="scipy-optimize-_numdiff-py-l749-dense-difference-x-generator-cs"></a>[`_dense_difference.x_generator_cs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L749) · `nested` · L749
- [ ] <a id="scipy-optimize-_numdiff-py-l770-sparse-difference"></a>[`_sparse_difference`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L770) · `function` · L770
- [ ] <a id="scipy-optimize-_numdiff-py-l782-sparse-difference-e-generator"></a>[`_sparse_difference.e_generator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L782) · `nested` · L782
- [ ] <a id="scipy-optimize-_numdiff-py-l787-sparse-difference-x-generator2"></a>[`_sparse_difference.x_generator2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L787) · `nested` · L787
- [ ] <a id="scipy-optimize-_numdiff-py-l794-sparse-difference-x-generator3"></a>[`_sparse_difference.x_generator3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L794) · `nested` · L794
- [ ] <a id="scipy-optimize-_numdiff-py-l811-sparse-difference-x-generator-cs"></a>[`_sparse_difference.x_generator_cs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L811) · `nested` · L811
- [ ] <a id="scipy-optimize-_numdiff-py-l896-fun-wrapper"></a>[`_Fun_Wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L896) · `class` · L896
- [ ] <a id="scipy-optimize-_numdiff-py-l898-fun-wrapper-init"></a>[`_Fun_Wrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L898) · `method` · L898
- [ ] <a id="scipy-optimize-_numdiff-py-l904-fun-wrapper-call"></a>[`_Fun_Wrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L904) · `method` · L904
- [ ] <a id="scipy-optimize-_numdiff-py-l919-check-derivative"></a>[`check_derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_numdiff.py#L919) · `function` · L919

<a id="file-scipy-optimize-_optimize-py"></a>

## [`scipy/optimize/_optimize.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py)

- [ ] <a id="scipy-optimize-_optimize-py-l61-memoizejac"></a>[`MemoizeJac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L61) · `class` · L61
- [ ] <a id="scipy-optimize-_optimize-py-l65-memoizejac-init"></a>[`MemoizeJac.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L65) · `method` · L65
- [ ] <a id="scipy-optimize-_optimize-py-l71-memoizejac-compute-if-needed"></a>[`MemoizeJac._compute_if_needed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L71) · `method` · L71
- [ ] <a id="scipy-optimize-_optimize-py-l78-memoizejac-call"></a>[`MemoizeJac.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L78) · `method` · L78
- [ ] <a id="scipy-optimize-_optimize-py-l83-memoizejac-derivative"></a>[`MemoizeJac.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L83) · `method` · L83
- [ ] <a id="scipy-optimize-_optimize-py-l88-wrap-callback"></a>[`_wrap_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L88) · `function` · L88
- [ ] <a id="scipy-optimize-_optimize-py-l96-wrap-callback-wrapped-callback"></a>[`_wrap_callback.wrapped_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L96) · `nested` · L96
- [ ] <a id="scipy-optimize-_optimize-py-l99-wrap-callback-wrapped-callback"></a>[`_wrap_callback.wrapped_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L99) · `nested` · L99
- [ ] <a id="scipy-optimize-_optimize-py-l102-wrap-callback-wrapped-callback"></a>[`_wrap_callback.wrapped_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L102) · `nested` · L102
- [ ] <a id="scipy-optimize-_optimize-py-l105-wrap-callback-wrapped-callback"></a>[`_wrap_callback.wrapped_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L105) · `nested` · L105
- [ ] <a id="scipy-optimize-_optimize-py-l112-optimizeresult"></a>[`OptimizeResult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L112) · `class` · L112
- [ ] <a id="scipy-optimize-_optimize-py-l157-optimizewarning"></a>[`OptimizeWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L157) · `class` · L157
- [ ] <a id="scipy-optimize-_optimize-py-l161-check-positive-definite"></a>[`_check_positive_definite`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L161) · `function` · L161
- [ ] <a id="scipy-optimize-_optimize-py-l162-check-positive-definite-is-pos-def"></a>[`_check_positive_definite.is_pos_def`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L162) · `nested` · L162
- [ ] <a id="scipy-optimize-_optimize-py-l176-check-unknown-options"></a>[`_check_unknown_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L176) · `function` · L176
- [ ] <a id="scipy-optimize-_optimize-py-l185-is-finite-scalar"></a>[`is_finite_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L185) · `function` · L185
- [ ] <a id="scipy-optimize-_optimize-py-l195-vecnorm"></a>[`vecnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L195) · `function` · L195
- [ ] <a id="scipy-optimize-_optimize-py-l204-prepare-scalar-function"></a>[`_prepare_scalar_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L204) · `function` · L204
- [ ] <a id="scipy-optimize-_optimize-py-l299-prepare-scalar-function-hess"></a>[`_prepare_scalar_function.hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L299) · `nested` · L299
- [ ] <a id="scipy-optimize-_optimize-py-l317-clip-x-for-func"></a>[`_clip_x_for_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L317) · `function` · L317
- [ ] <a id="scipy-optimize-_optimize-py-l323-clip-x-for-func-eval"></a>[`_clip_x_for_func.eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L323) · `nested` · L323
- [ ] <a id="scipy-optimize-_optimize-py-l330-check-clip-x"></a>[`_check_clip_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L330) · `function` · L330
- [ ] <a id="scipy-optimize-_optimize-py-l342-rosen"></a>[`rosen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L342) · `function` · L342
- [ ] <a id="scipy-optimize-_optimize-py-l392-rosen-der"></a>[`rosen_der`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L392) · `function` · L392
- [ ] <a id="scipy-optimize-_optimize-py-l433-rosen-hess"></a>[`rosen_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L433) · `function` · L433
- [ ] <a id="scipy-optimize-_optimize-py-l476-rosen-hess-prod"></a>[`rosen_hess_prod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L476) · `function` · L476
- [ ] <a id="scipy-optimize-_optimize-py-l520-wrap-scalar-function"></a>[`_wrap_scalar_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L520) · `function` · L520
- [ ] <a id="scipy-optimize-_optimize-py-l527-wrap-scalar-function-function-wrapper"></a>[`_wrap_scalar_function.function_wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L527) · `nested` · L527
- [ ] <a id="scipy-optimize-_optimize-py-l545-maxfunccallerror"></a>[`_MaxFuncCallError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L545) · `class` · L545
- [ ] <a id="scipy-optimize-_optimize-py-l549-wrap-scalar-function-maxfun-validation"></a>[`_wrap_scalar_function_maxfun_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L549) · `function` · L549
- [ ] <a id="scipy-optimize-_optimize-py-l556-wrap-scalar-function-maxfun-validation-function-wrapper"></a>[`_wrap_scalar_function_maxfun_validation.function_wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L556) · `nested` · L556
- [ ] <a id="scipy-optimize-_optimize-py-l577-fmin"></a>[`fmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L577) · `function` · L577
- [ ] <a id="scipy-optimize-_optimize-py-l701-minimize-neldermead"></a>[`_minimize_neldermead`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L701) · `function` · L701
- [ ] <a id="scipy-optimize-_optimize-py-l971-approx-fprime"></a>[`approx_fprime`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L971) · `function` · L971
- [ ] <a id="scipy-optimize-_optimize-py-l1053-check-grad"></a>[`check_grad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1053) · `function` · L1053
- [ ] <a id="scipy-optimize-_optimize-py-l1117-check-grad-g"></a>[`check_grad.g`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1117) · `nested` · L1117
- [ ] <a id="scipy-optimize-_optimize-py-l1145-approx-fhess-p"></a>[`approx_fhess_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1145) · `function` · L1145
- [ ] <a id="scipy-optimize-_optimize-py-l1152-linesearcherror"></a>[`_LineSearchError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1152) · `class` · L1152
- [ ] <a id="scipy-optimize-_optimize-py-l1156-line-search-wolfe12"></a>[`_line_search_wolfe12`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1156) · `function` · L1156
- [ ] <a id="scipy-optimize-_optimize-py-l1201-fmin-bfgs"></a>[`fmin_bfgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1201) · `function` · L1201
- [ ] <a id="scipy-optimize-_optimize-py-l1345-minimize-bfgs"></a>[`_minimize_bfgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1345) · `function` · L1345
- [ ] <a id="scipy-optimize-_optimize-py-l1529-print-success-message-or-warn"></a>[`_print_success_message_or_warn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1529) · `function` · L1529
- [ ] <a id="scipy-optimize-_optimize-py-l1536-fmin-cg"></a>[`fmin_cg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1536) · `function` · L1536
- [ ] <a id="scipy-optimize-_optimize-py-l1719-minimize-cg"></a>[`_minimize_cg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1719) · `function` · L1719
- [ ] <a id="scipy-optimize-_optimize-py-l1803-minimize-cg-polak-ribiere-powell-step"></a>[`_minimize_cg.polak_ribiere_powell_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1803) · `nested` · L1803
- [ ] <a id="scipy-optimize-_optimize-py-l1813-minimize-cg-descent-condition"></a>[`_minimize_cg.descent_condition`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1813) · `nested` · L1813
- [ ] <a id="scipy-optimize-_optimize-py-l1881-fmin-ncg"></a>[`fmin_ncg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L1881) · `function` · L1881
- [ ] <a id="scipy-optimize-_optimize-py-l2001-minimize-newtoncg"></a>[`_minimize_newtoncg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2001) · `function` · L2001
- [ ] <a id="scipy-optimize-_optimize-py-l2068-minimize-newtoncg-hessp"></a>[`_minimize_newtoncg._hessp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2068) · `nested` · L2068
- [ ] <a id="scipy-optimize-_optimize-py-l2073-minimize-newtoncg-terminate"></a>[`_minimize_newtoncg.terminate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2073) · `nested` · L2073
- [ ] <a id="scipy-optimize-_optimize-py-l2195-fminbound"></a>[`fminbound`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2195) · `function` · L2195
- [ ] <a id="scipy-optimize-_optimize-py-l2289-minimize-scalar-bounded"></a>[`_minimize_scalar_bounded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2289) · `function` · L2289
- [ ] <a id="scipy-optimize-_optimize-py-l2439-brent"></a>[`Brent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2439) · `class` · L2439
- [ ] <a id="scipy-optimize-_optimize-py-l2441-brent-init"></a>[`Brent.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2441) · `method` · L2441
- [ ] <a id="scipy-optimize-_optimize-py-l2456-brent-set-bracket"></a>[`Brent.set_bracket`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2456) · `method` · L2456
- [ ] <a id="scipy-optimize-_optimize-py-l2459-brent-get-bracket-info"></a>[`Brent.get_bracket_info`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2459) · `method` · L2459
- [ ] <a id="scipy-optimize-_optimize-py-l2497-brent-optimize"></a>[`Brent.optimize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2497) · `method` · L2497
- [ ] <a id="scipy-optimize-_optimize-py-l2613-brent-get-result"></a>[`Brent.get_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2613) · `method` · L2613
- [ ] <a id="scipy-optimize-_optimize-py-l2620-brent"></a>[`brent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2620) · `function` · L2620
- [ ] <a id="scipy-optimize-_optimize-py-l2700-minimize-scalar-brent"></a>[`_minimize_scalar_brent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2700) · `function` · L2700
- [ ] <a id="scipy-optimize-_optimize-py-l2757-golden"></a>[`golden`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2757) · `function` · L2757
- [ ] <a id="scipy-optimize-_optimize-py-l2834-minimize-scalar-golden"></a>[`_minimize_scalar_golden`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2834) · `function` · L2834
- [ ] <a id="scipy-optimize-_optimize-py-l2954-bracket"></a>[`bracket`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L2954) · `function` · L2954
- [ ] <a id="scipy-optimize-_optimize-py-l3113-bracketerror"></a>[`BracketError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3113) · `class` · L3113
- [ ] <a id="scipy-optimize-_optimize-py-l3117-recover-from-bracket-error"></a>[`_recover_from_bracket_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3117) · `function` · L3117
- [ ] <a id="scipy-optimize-_optimize-py-l3151-line-for-search"></a>[`_line_for_search`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3151) · `function` · L3151
- [ ] <a id="scipy-optimize-_optimize-py-l3214-linesearch-powell"></a>[`_linesearch_powell`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3214) · `function` · L3214
- [ ] <a id="scipy-optimize-_optimize-py-l3235-linesearch-powell-myfunc"></a>[`_linesearch_powell.myfunc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3235) · `nested` · L3235
- [ ] <a id="scipy-optimize-_optimize-py-l3264-linesearch-powell-lambda-17"></a>[`_linesearch_powell.<lambda:17>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3264) · `lambda` · L3264
- [ ] <a id="scipy-optimize-_optimize-py-l3271-fmin-powell"></a>[`fmin_powell`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3271) · `function` · L3271
- [ ] <a id="scipy-optimize-_optimize-py-l3413-minimize-powell"></a>[`_minimize_powell`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3413) · `function` · L3413
- [ ] <a id="scipy-optimize-_optimize-py-l3655-endprint"></a>[`_endprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3655) · `function` · L3655
- [ ] <a id="scipy-optimize-_optimize-py-l3673-brute"></a>[`brute`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3673) · `function` · L3673
- [ ] <a id="scipy-optimize-_optimize-py-l3934-brute-wrapper"></a>[`_Brute_Wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3934) · `class` · L3934
- [ ] <a id="scipy-optimize-_optimize-py-l3939-brute-wrapper-init"></a>[`_Brute_Wrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3939) · `method` · L3939
- [ ] <a id="scipy-optimize-_optimize-py-l3943-brute-wrapper-call"></a>[`_Brute_Wrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3943) · `method` · L3943
- [ ] <a id="scipy-optimize-_optimize-py-l3948-show-options"></a>[`show_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L3948) · `function` · L3948

<a id="file-scipy-optimize-_qap-py"></a>

## [`scipy/optimize/_qap.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py)

- [ ] <a id="scipy-optimize-_qap-py-l11-quadratic-assignment"></a>[`quadratic_assignment`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L11) · `function` · L11
- [ ] <a id="scipy-optimize-_qap-py-l193-calc-score"></a>[`_calc_score`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L193) · `function` · L193
- [ ] <a id="scipy-optimize-_qap-py-l198-common-input-validation"></a>[`_common_input_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L198) · `function` · L198
- [ ] <a id="scipy-optimize-_qap-py-l235-quadratic-assignment-faq"></a>[`_quadratic_assignment_faq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L235) · `function` · L235
- [ ] <a id="scipy-optimize-_qap-py-l505-split-matrix"></a>[`_split_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L505) · `function` · L505
- [ ] <a id="scipy-optimize-_qap-py-l511-doubly-stochastic"></a>[`_doubly_stochastic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L511) · `function` · L511
- [ ] <a id="scipy-optimize-_qap-py-l535-quadratic-assignment-2opt"></a>[`_quadratic_assignment_2opt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_qap.py#L535) · `function` · L535

<a id="file-scipy-optimize-_remove_redundancy-py"></a>

## [`scipy/optimize/_remove_redundancy.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py)

- [ ] <a id="scipy-optimize-_remove_redundancy-py-l14-row-count"></a>[`_row_count`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L14) · `function` · L14
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l35-get-densest"></a>[`_get_densest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L35) · `function` · L35
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l58-remove-zero-rows"></a>[`_remove_zero_rows`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L58) · `function` · L58
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l96-bg-update-dense"></a>[`bg_update_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L96) · `function` · L96
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l108-remove-redundancy-pivot-dense"></a>[`_remove_redundancy_pivot_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L108) · `function` · L108
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l235-remove-redundancy-pivot-sparse"></a>[`_remove_redundancy_pivot_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L235) · `function` · L235
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l362-remove-redundancy-svd"></a>[`_remove_redundancy_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L362) · `function` · L362
- [ ] <a id="scipy-optimize-_remove_redundancy-py-l454-remove-redundancy-id"></a>[`_remove_redundancy_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_remove_redundancy.py#L454) · `function` · L454

<a id="file-scipy-optimize-_root-py"></a>

## [`scipy/optimize/_root.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py)

- [ ] <a id="scipy-optimize-_root-py-l25-root"></a>[`root`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L25) · `function` · L25
- [ ] <a id="scipy-optimize-_root-py-l210-root-wrapped-fun"></a>[`root._wrapped_fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L210) · `nested` · L210
- [ ] <a id="scipy-optimize-_root-py-l274-warn-jac-unused"></a>[`_warn_jac_unused`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L274) · `function` · L274
- [ ] <a id="scipy-optimize-_root-py-l280-root-leastsq"></a>[`_root_leastsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L280) · `function` · L280
- [ ] <a id="scipy-optimize-_root-py-l314-root-leastsq-wrapped-fun"></a>[`_root_leastsq._wrapped_fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L314) · `nested` · L314
- [ ] <a id="scipy-optimize-_root-py-l338-root-nonlin-solve"></a>[`_root_nonlin_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L338) · `function` · L338
- [ ] <a id="scipy-optimize-_root-py-l365-root-nonlin-solve-f"></a>[`_root_nonlin_solve.f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L365) · `nested` · L365
- [ ] <a id="scipy-optimize-_root-py-l368-root-nonlin-solve-f"></a>[`_root_nonlin_solve.f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L368) · `nested` · L368
- [ ] <a id="scipy-optimize-_root-py-l385-root-broyden1-doc"></a>[`_root_broyden1_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L385) · `function` · L385
- [ ] <a id="scipy-optimize-_root-py-l455-root-broyden2-doc"></a>[`_root_broyden2_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L455) · `function` · L455
- [ ] <a id="scipy-optimize-_root-py-l511-root-anderson-doc"></a>[`_root_anderson_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L511) · `function` · L511
- [ ] <a id="scipy-optimize-_root-py-l552-root-linearmixing-doc"></a>[`_root_linearmixing_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L552) · `function` · L552
- [ ] <a id="scipy-optimize-_root-py-l588-root-diagbroyden-doc"></a>[`_root_diagbroyden_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L588) · `function` · L588
- [ ] <a id="scipy-optimize-_root-py-l624-root-excitingmixing-doc"></a>[`_root_excitingmixing_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L624) · `function` · L624
- [ ] <a id="scipy-optimize-_root-py-l663-root-krylov-doc"></a>[`_root_krylov_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root.py#L663) · `function` · L663

<a id="file-scipy-optimize-_root_scalar-py"></a>

## [`scipy/optimize/_root_scalar.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py)

- [ ] <a id="scipy-optimize-_root_scalar-py-l20-memoizeder"></a>[`MemoizeDer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L20) · `class` · L20
- [ ] <a id="scipy-optimize-_root_scalar-py-l30-memoizeder-init"></a>[`MemoizeDer.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L30) · `method` · L30
- [ ] <a id="scipy-optimize-_root_scalar-py-l36-memoizeder-call"></a>[`MemoizeDer.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L36) · `method` · L36
- [ ] <a id="scipy-optimize-_root_scalar-py-l46-memoizeder-fprime"></a>[`MemoizeDer.fprime`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L46) · `method` · L46
- [ ] <a id="scipy-optimize-_root_scalar-py-l52-memoizeder-fprime2"></a>[`MemoizeDer.fprime2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L52) · `method` · L52
- [ ] <a id="scipy-optimize-_root_scalar-py-l58-memoizeder-ncalls"></a>[`MemoizeDer.ncalls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L58) · `method` · L58
- [ ] <a id="scipy-optimize-_root_scalar-py-l62-root-scalar"></a>[`root_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L62) · `function` · L62
- [ ] <a id="scipy-optimize-_root_scalar-py-l312-root-scalar-fprime"></a>[`root_scalar.fprime`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L312) · `nested` · L312
- [ ] <a id="scipy-optimize-_root_scalar-py-l320-root-scalar-fprime-f-wrapped"></a>[`root_scalar.fprime.f_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L320) · `nested` · L320
- [ ] <a id="scipy-optimize-_root_scalar-py-l350-root-scalar-brentq-doc"></a>[`_root_scalar_brentq_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L350) · `function` · L350
- [ ] <a id="scipy-optimize-_root_scalar-py-l372-root-scalar-brenth-doc"></a>[`_root_scalar_brenth_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L372) · `function` · L372
- [ ] <a id="scipy-optimize-_root_scalar-py-l393-root-scalar-toms748-doc"></a>[`_root_scalar_toms748_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L393) · `function` · L393
- [ ] <a id="scipy-optimize-_root_scalar-py-l415-root-scalar-secant-doc"></a>[`_root_scalar_secant_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L415) · `function` · L415
- [ ] <a id="scipy-optimize-_root_scalar-py-l439-root-scalar-newton-doc"></a>[`_root_scalar_newton_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L439) · `function` · L439
- [ ] <a id="scipy-optimize-_root_scalar-py-l465-root-scalar-halley-doc"></a>[`_root_scalar_halley_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L465) · `function` · L465
- [ ] <a id="scipy-optimize-_root_scalar-py-l496-root-scalar-ridder-doc"></a>[`_root_scalar_ridder_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L496) · `function` · L496
- [ ] <a id="scipy-optimize-_root_scalar-py-l518-root-scalar-bisect-doc"></a>[`_root_scalar_bisect_doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_root_scalar.py#L518) · `function` · L518

<a id="file-scipy-optimize-_shgo-py"></a>

## [`scipy/optimize/_shgo.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py)

- [ ] <a id="scipy-optimize-_shgo-py-l22-shgo"></a>[`shgo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L22) · `function` · L22
- [ ] <a id="scipy-optimize-_shgo-py-l488-shgo"></a>[`SHGO`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L488) · `class` · L488
- [ ] <a id="scipy-optimize-_shgo-py-l489-shgo-init"></a>[`SHGO.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L489) · `method` · L489
- [ ] <a id="scipy-optimize-_shgo-py-l671-shgo-init-restrict-to-keys"></a>[`SHGO.__init__._restrict_to_keys`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L671) · `nested` · L671
- [ ] <a id="scipy-optimize-_shgo-py-l748-shgo-init-sampling-method"></a>[`SHGO.__init__.sampling_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L748) · `nested` · L748
- [ ] <a id="scipy-optimize-_shgo-py-l776-shgo-init-options"></a>[`SHGO.init_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L776) · `method` · L776
- [ ] <a id="scipy-optimize-_shgo-py-l839-shgo-enter"></a>[`SHGO.__enter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L839) · `method` · L839
- [ ] <a id="scipy-optimize-_shgo-py-l842-shgo-exit"></a>[`SHGO.__exit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L842) · `method` · L842
- [ ] <a id="scipy-optimize-_shgo-py-l847-shgo-iterate-all"></a>[`SHGO.iterate_all`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L847) · `method` · L847
- [ ] <a id="scipy-optimize-_shgo-py-l877-shgo-find-minima"></a>[`SHGO.find_minima`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L877) · `method` · L877
- [ ] <a id="scipy-optimize-_shgo-py-l904-shgo-find-lowest-vertex"></a>[`SHGO.find_lowest_vertex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L904) · `method` · L904
- [ ] <a id="scipy-optimize-_shgo-py-l924-shgo-finite-iterations"></a>[`SHGO.finite_iterations`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L924) · `method` · L924
- [ ] <a id="scipy-optimize-_shgo-py-l937-shgo-finite-fev"></a>[`SHGO.finite_fev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L937) · `method` · L937
- [ ] <a id="scipy-optimize-_shgo-py-l945-shgo-finite-ev"></a>[`SHGO.finite_ev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L945) · `method` · L945
- [ ] <a id="scipy-optimize-_shgo-py-l953-shgo-finite-time"></a>[`SHGO.finite_time`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L953) · `method` · L953
- [ ] <a id="scipy-optimize-_shgo-py-l960-shgo-finite-precision"></a>[`SHGO.finite_precision`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L960) · `method` · L960
- [ ] <a id="scipy-optimize-_shgo-py-l996-shgo-finite-homology-growth"></a>[`SHGO.finite_homology_growth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L996) · `method` · L996
- [ ] <a id="scipy-optimize-_shgo-py-l1012-shgo-stopping-criteria"></a>[`SHGO.stopping_criteria`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1012) · `method` · L1012
- [ ] <a id="scipy-optimize-_shgo-py-l1036-shgo-iterate"></a>[`SHGO.iterate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1036) · `method` · L1036
- [ ] <a id="scipy-optimize-_shgo-py-l1047-shgo-iterate-hypercube"></a>[`SHGO.iterate_hypercube`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1047) · `method` · L1047
- [ ] <a id="scipy-optimize-_shgo-py-l1094-shgo-iterate-delaunay"></a>[`SHGO.iterate_delaunay`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1094) · `method` · L1094
- [ ] <a id="scipy-optimize-_shgo-py-l1151-shgo-minimizers"></a>[`SHGO.minimizers`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1151) · `method` · L1151
- [ ] <a id="scipy-optimize-_shgo-py-l1203-shgo-minimise-pool"></a>[`SHGO.minimise_pool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1203) · `method` · L1203
- [ ] <a id="scipy-optimize-_shgo-py-l1255-shgo-sort-min-pool"></a>[`SHGO.sort_min_pool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1255) · `method` · L1255
- [ ] <a id="scipy-optimize-_shgo-py-l1263-shgo-trim-min-pool"></a>[`SHGO.trim_min_pool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1263) · `method` · L1263
- [ ] <a id="scipy-optimize-_shgo-py-l1269-shgo-g-topograph"></a>[`SHGO.g_topograph`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1269) · `method` · L1269
- [ ] <a id="scipy-optimize-_shgo-py-l1288-shgo-construct-lcb-simplicial"></a>[`SHGO.construct_lcb_simplicial`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1288) · `method` · L1288
- [ ] <a id="scipy-optimize-_shgo-py-l1322-shgo-construct-lcb-delaunay"></a>[`SHGO.construct_lcb_delaunay`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1322) · `method` · L1322
- [ ] <a id="scipy-optimize-_shgo-py-l1342-shgo-minimize"></a>[`SHGO.minimize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1342) · `method` · L1342
- [ ] <a id="scipy-optimize-_shgo-py-l1418-shgo-sort-result"></a>[`SHGO.sort_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1418) · `method` · L1418
- [ ] <a id="scipy-optimize-_shgo-py-l1435-shgo-fail-routine"></a>[`SHGO.fail_routine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1435) · `method` · L1435
- [ ] <a id="scipy-optimize-_shgo-py-l1441-shgo-sampled-surface"></a>[`SHGO.sampled_surface`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1441) · `method` · L1441
- [ ] <a id="scipy-optimize-_shgo-py-l1474-shgo-sampling-custom"></a>[`SHGO.sampling_custom`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1474) · `method` · L1474
- [ ] <a id="scipy-optimize-_shgo-py-l1489-shgo-sampling-subspace"></a>[`SHGO.sampling_subspace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1489) · `method` · L1489
- [ ] <a id="scipy-optimize-_shgo-py-l1511-shgo-sorted-samples"></a>[`SHGO.sorted_samples`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1511) · `method` · L1511
- [ ] <a id="scipy-optimize-_shgo-py-l1517-shgo-delaunay-triangulation"></a>[`SHGO.delaunay_triangulation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1517) · `method` · L1517
- [ ] <a id="scipy-optimize-_shgo-py-l1546-lmap"></a>[`LMap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1546) · `class` · L1546
- [ ] <a id="scipy-optimize-_shgo-py-l1547-lmap-init"></a>[`LMap.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1547) · `method` · L1547
- [ ] <a id="scipy-optimize-_shgo-py-l1555-lmapcache"></a>[`LMapCache`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1555) · `class` · L1555
- [ ] <a id="scipy-optimize-_shgo-py-l1556-lmapcache-init"></a>[`LMapCache.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1556) · `method` · L1556
- [ ] <a id="scipy-optimize-_shgo-py-l1567-lmapcache-getitem"></a>[`LMapCache.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1567) · `method` · L1567
- [ ] <a id="scipy-optimize-_shgo-py-l1581-lmapcache-add-res"></a>[`LMapCache.add_res`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1581) · `method` · L1581
- [ ] <a id="scipy-optimize-_shgo-py-l1599-lmapcache-sort-cache-result"></a>[`LMapCache.sort_cache_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_shgo.py#L1599) · `method` · L1599

<a id="file-scipy-optimize-_slsqp_py-py"></a>

## [`scipy/optimize/_slsqp_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py)

- [ ] <a id="scipy-optimize-_slsqp_py-py-l37-approx-jacobian"></a>[`approx_jacobian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L37) · `function` · L37
- [ ] <a id="scipy-optimize-_slsqp_py-py-l71-fmin-slsqp"></a>[`fmin_slsqp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L71) · `function` · L71
- [ ] <a id="scipy-optimize-_slsqp_py-py-l220-minimize-slsqp"></a>[`_minimize_slsqp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L220) · `function` · L220
- [ ] <a id="scipy-optimize-_slsqp_py-py-l353-minimize-slsqp-cjac-factory"></a>[`_minimize_slsqp.cjac_factory`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L353) · `nested` · L353
- [ ] <a id="scipy-optimize-_slsqp_py-py-l354-minimize-slsqp-cjac-factory-cjac"></a>[`_minimize_slsqp.cjac_factory.cjac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L354) · `nested` · L354
- [ ] <a id="scipy-optimize-_slsqp_py-py-l574-eval-constraint"></a>[`_eval_constraint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L574) · `function` · L574
- [ ] <a id="scipy-optimize-_slsqp_py-py-l599-eval-con-normals"></a>[`_eval_con_normals`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqp_py.py#L599) · `function` · L599

<a id="file-scipy-optimize-_slsqpmodule-c"></a>

## [`scipy/optimize/_slsqpmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c)

- [ ] <a id="scipy-optimize-_slsqpmodule-c-l5-pyerr"></a>[`PYERR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L5) · `macro` · L5
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l13-capsule-destructor"></a>[`capsule_destructor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L13) · `c` · L13
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l20-nnls"></a>[`nnls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L20) · `c` · L20
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l155-slsqp"></a>[`slsqp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L155) · `c` · L155
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l201-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L201) · `macro` · L201
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l206-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L206) · `macro` · L206
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l213-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L213) · `macro` · L213
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l284-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L284) · `macro` · L284
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l295-x"></a>[`X`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L295) · `macro` · L295
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l385-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L385) · `c` · L385
- [ ] <a id="scipy-optimize-_slsqpmodule-c-l424-pyinit-slsqplib"></a>[`PyInit__slsqplib`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_slsqpmodule.c#L424) · `c` · L424

<a id="file-scipy-optimize-_spectral-py"></a>

## [`scipy/optimize/_spectral.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py)

- [ ] <a id="scipy-optimize-_spectral-py-l11-noconvergence"></a>[`_NoConvergence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L11) · `class` · L11
- [ ] <a id="scipy-optimize-_spectral-py-l15-root-df-sane"></a>[`_root_df_sane`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L15) · `function` · L15
- [ ] <a id="scipy-optimize-_spectral-py-l74-root-df-sane-eta-strategy"></a>[`_root_df_sane.eta_strategy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L74) · `nested` · L74
- [ ] <a id="scipy-optimize-_spectral-py-l79-root-df-sane-fnorm"></a>[`_root_df_sane.fnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L79) · `nested` · L79
- [ ] <a id="scipy-optimize-_spectral-py-l83-root-df-sane-fmerit"></a>[`_root_df_sane.fmerit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L83) · `nested` · L83
- [ ] <a id="scipy-optimize-_spectral-py-l168-wrap-func"></a>[`_wrap_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L168) · `function` · L168
- [ ] <a id="scipy-optimize-_spectral-py-l217-wrap-func-wrap-func"></a>[`_wrap_func.wrap_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L217) · `nested` · L217
- [ ] <a id="scipy-optimize-_spectral-py-l230-wrap-func-wrap-func"></a>[`_wrap_func.wrap_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L230) · `nested` · L230
- [ ] <a id="scipy-optimize-_spectral-py-l242-wrap-result"></a>[`_wrap_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L242) · `function` · L242
- [ ] <a id="scipy-optimize-_spectral-py-l255-real2complex"></a>[`_real2complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L255) · `function` · L255
- [ ] <a id="scipy-optimize-_spectral-py-l259-complex2real"></a>[`_complex2real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_spectral.py#L259) · `function` · L259

<a id="file-scipy-optimize-_tnc-py"></a>

## [`scipy/optimize/_tnc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tnc.py)

- [ ] <a id="scipy-optimize-_tnc-py-l89-fmin-tnc"></a>[`fmin_tnc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tnc.py#L89) · `function` · L89
- [ ] <a id="scipy-optimize-_tnc-py-l285-minimize-tnc"></a>[`_minimize_tnc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tnc.py#L285) · `function` · L285

<a id="file-scipy-optimize-_trustregion-py"></a>

## [`scipy/optimize/_trustregion.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py)

- [ ] <a id="scipy-optimize-_trustregion-py-l15-wrap-function"></a>[`_wrap_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L15) · `function` · L15
- [ ] <a id="scipy-optimize-_trustregion-py-l22-wrap-function-function-wrapper"></a>[`_wrap_function.function_wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L22) · `nested` · L22
- [ ] <a id="scipy-optimize-_trustregion-py-l30-basequadraticsubproblem"></a>[`BaseQuadraticSubproblem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L30) · `class` · L30
- [ ] <a id="scipy-optimize-_trustregion-py-l40-basequadraticsubproblem-init"></a>[`BaseQuadraticSubproblem.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L40) · `method` · L40
- [ ] <a id="scipy-optimize-_trustregion-py-l53-basequadraticsubproblem-call"></a>[`BaseQuadraticSubproblem.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L53) · `method` · L53
- [ ] <a id="scipy-optimize-_trustregion-py-l57-basequadraticsubproblem-fun"></a>[`BaseQuadraticSubproblem.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L57) · `method` · L57
- [ ] <a id="scipy-optimize-_trustregion-py-l64-basequadraticsubproblem-jac"></a>[`BaseQuadraticSubproblem.jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L64) · `method` · L64
- [ ] <a id="scipy-optimize-_trustregion-py-l71-basequadraticsubproblem-hess"></a>[`BaseQuadraticSubproblem.hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L71) · `method` · L71
- [ ] <a id="scipy-optimize-_trustregion-py-l77-basequadraticsubproblem-hessp"></a>[`BaseQuadraticSubproblem.hessp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L77) · `method` · L77
- [ ] <a id="scipy-optimize-_trustregion-py-l84-basequadraticsubproblem-jac-mag"></a>[`BaseQuadraticSubproblem.jac_mag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L84) · `method` · L84
- [ ] <a id="scipy-optimize-_trustregion-py-l90-basequadraticsubproblem-get-boundaries-intersections"></a>[`BaseQuadraticSubproblem.get_boundaries_intersections`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L90) · `method` · L90
- [ ] <a id="scipy-optimize-_trustregion-py-l113-basequadraticsubproblem-solve"></a>[`BaseQuadraticSubproblem.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L113) · `method` · L113
- [ ] <a id="scipy-optimize-_trustregion-py-l118-minimize-trust-region"></a>[`_minimize_trust_region`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L118) · `function` · L118
- [ ] <a id="scipy-optimize-_trustregion-py-l212-minimize-trust-region-hessp"></a>[`_minimize_trust_region.hessp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion.py#L212) · `nested` · L212

<a id="file-scipy-optimize-_trustregion_dogleg-py"></a>

## [`scipy/optimize/_trustregion_dogleg.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_dogleg.py)

- [ ] <a id="scipy-optimize-_trustregion_dogleg-py-l9-minimize-dogleg"></a>[`_minimize_dogleg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_dogleg.py#L9) · `function` · L9
- [ ] <a id="scipy-optimize-_trustregion_dogleg-py-l38-doglegsubproblem"></a>[`DoglegSubproblem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_dogleg.py#L38) · `class` · L38
- [ ] <a id="scipy-optimize-_trustregion_dogleg-py-l41-doglegsubproblem-cauchy-point"></a>[`DoglegSubproblem.cauchy_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_dogleg.py#L41) · `method` · L41
- [ ] <a id="scipy-optimize-_trustregion_dogleg-py-l51-doglegsubproblem-newton-point"></a>[`DoglegSubproblem.newton_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_dogleg.py#L51) · `method` · L51
- [ ] <a id="scipy-optimize-_trustregion_dogleg-py-l62-doglegsubproblem-solve"></a>[`DoglegSubproblem.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_dogleg.py#L62) · `method` · L62

<a id="file-scipy-optimize-_trustregion_exact-py"></a>

## [`scipy/optimize/_trustregion_exact.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py)

- [ ] <a id="scipy-optimize-_trustregion_exact-py-l13-minimize-trustregion-exact"></a>[`_minimize_trustregion_exact`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L13) · `function` · L13
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l48-estimate-smallest-singular-value"></a>[`estimate_smallest_singular_value`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L48) · `function` · L48
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l127-gershgorin-bounds"></a>[`gershgorin_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L127) · `function` · L127
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l148-singular-leading-submatrix"></a>[`singular_leading_submatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L148) · `function` · L148
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l190-iterativesubproblem"></a>[`IterativeSubproblem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L190) · `class` · L190
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l225-iterativesubproblem-init"></a>[`IterativeSubproblem.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L225) · `method` · L225
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l274-iterativesubproblem-initial-values"></a>[`IterativeSubproblem._initial_values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L274) · `method` · L274
- [ ] <a id="scipy-optimize-_trustregion_exact-py-l305-iterativesubproblem-solve"></a>[`IterativeSubproblem.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_exact.py#L305) · `method` · L305

<a id="file-scipy-optimize-_trustregion_krylov-py"></a>

## [`scipy/optimize/_trustregion_krylov.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_krylov.py)

- [ ] <a id="scipy-optimize-_trustregion_krylov-py-l6-minimize-trust-krylov"></a>[`_minimize_trust_krylov`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_krylov.py#L6) · `function` · L6

<a id="file-scipy-optimize-_trustregion_ncg-py"></a>

## [`scipy/optimize/_trustregion_ncg.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_ncg.py)

- [ ] <a id="scipy-optimize-_trustregion_ncg-py-l11-minimize-trust-ncg"></a>[`_minimize_trust_ncg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_ncg.py#L11) · `function` · L11
- [ ] <a id="scipy-optimize-_trustregion_ncg-py-l42-cgsteihaugsubproblem"></a>[`CGSteihaugSubproblem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_ncg.py#L42) · `class` · L42
- [ ] <a id="scipy-optimize-_trustregion_ncg-py-l44-cgsteihaugsubproblem-solve"></a>[`CGSteihaugSubproblem.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_trustregion_ncg.py#L44) · `method` · L44

<a id="file-scipy-optimize-_tstutils-py"></a>

## [`scipy/optimize/_tstutils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py)

- [ ] <a id="scipy-optimize-_tstutils-py-l65-f1"></a>[`f1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L65) · `function` · L65
- [ ] <a id="scipy-optimize-_tstutils-py-l70-f1-fp"></a>[`f1_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L70) · `function` · L70
- [ ] <a id="scipy-optimize-_tstutils-py-l74-f1-fpp"></a>[`f1_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L74) · `function` · L74
- [ ] <a id="scipy-optimize-_tstutils-py-l78-f2"></a>[`f2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L78) · `function` · L78
- [ ] <a id="scipy-optimize-_tstutils-py-l83-f2-fp"></a>[`f2_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L83) · `function` · L83
- [ ] <a id="scipy-optimize-_tstutils-py-l87-f2-fpp"></a>[`f2_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L87) · `function` · L87
- [ ] <a id="scipy-optimize-_tstutils-py-l91-f3"></a>[`f3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L91) · `function` · L91
- [ ] <a id="scipy-optimize-_tstutils-py-l96-f3-fp"></a>[`f3_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L96) · `function` · L96
- [ ] <a id="scipy-optimize-_tstutils-py-l100-f3-fpp"></a>[`f3_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L100) · `function` · L100
- [ ] <a id="scipy-optimize-_tstutils-py-l104-f4"></a>[`f4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L104) · `function` · L104
- [ ] <a id="scipy-optimize-_tstutils-py-l113-f5"></a>[`f5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L113) · `function` · L113
- [ ] <a id="scipy-optimize-_tstutils-py-l126-f6"></a>[`f6`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L126) · `function` · L126
- [ ] <a id="scipy-optimize-_tstutils-py-l169-aps01-f"></a>[`aps01_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L169) · `function` · L169
- [ ] <a id="scipy-optimize-_tstutils-py-l174-aps01-fp"></a>[`aps01_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L174) · `function` · L174
- [ ] <a id="scipy-optimize-_tstutils-py-l178-aps01-fpp"></a>[`aps01_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L178) · `function` · L178
- [ ] <a id="scipy-optimize-_tstutils-py-l182-aps02-f"></a>[`aps02_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L182) · `function` · L182
- [ ] <a id="scipy-optimize-_tstutils-py-l188-aps02-fp"></a>[`aps02_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L188) · `function` · L188
- [ ] <a id="scipy-optimize-_tstutils-py-l193-aps02-fpp"></a>[`aps02_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L193) · `function` · L193
- [ ] <a id="scipy-optimize-_tstutils-py-l198-aps03-f"></a>[`aps03_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L198) · `function` · L198
- [ ] <a id="scipy-optimize-_tstutils-py-l203-aps03-fp"></a>[`aps03_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L203) · `function` · L203
- [ ] <a id="scipy-optimize-_tstutils-py-l207-aps03-fpp"></a>[`aps03_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L207) · `function` · L207
- [ ] <a id="scipy-optimize-_tstutils-py-l211-aps04-f"></a>[`aps04_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L211) · `function` · L211
- [ ] <a id="scipy-optimize-_tstutils-py-l216-aps04-fp"></a>[`aps04_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L216) · `function` · L216
- [ ] <a id="scipy-optimize-_tstutils-py-l220-aps04-fpp"></a>[`aps04_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L220) · `function` · L220
- [ ] <a id="scipy-optimize-_tstutils-py-l224-aps05-f"></a>[`aps05_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L224) · `function` · L224
- [ ] <a id="scipy-optimize-_tstutils-py-l229-aps05-fp"></a>[`aps05_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L229) · `function` · L229
- [ ] <a id="scipy-optimize-_tstutils-py-l233-aps05-fpp"></a>[`aps05_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L233) · `function` · L233
- [ ] <a id="scipy-optimize-_tstutils-py-l237-aps06-f"></a>[`aps06_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L237) · `function` · L237
- [ ] <a id="scipy-optimize-_tstutils-py-l242-aps06-fp"></a>[`aps06_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L242) · `function` · L242
- [ ] <a id="scipy-optimize-_tstutils-py-l246-aps06-fpp"></a>[`aps06_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L246) · `function` · L246
- [ ] <a id="scipy-optimize-_tstutils-py-l250-aps07-f"></a>[`aps07_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L250) · `function` · L250
- [ ] <a id="scipy-optimize-_tstutils-py-l255-aps07-fp"></a>[`aps07_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L255) · `function` · L255
- [ ] <a id="scipy-optimize-_tstutils-py-l259-aps07-fpp"></a>[`aps07_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L259) · `function` · L259
- [ ] <a id="scipy-optimize-_tstutils-py-l263-aps08-f"></a>[`aps08_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L263) · `function` · L263
- [ ] <a id="scipy-optimize-_tstutils-py-l268-aps08-fp"></a>[`aps08_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L268) · `function` · L268
- [ ] <a id="scipy-optimize-_tstutils-py-l272-aps08-fpp"></a>[`aps08_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L272) · `function` · L272
- [ ] <a id="scipy-optimize-_tstutils-py-l276-aps09-f"></a>[`aps09_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L276) · `function` · L276
- [ ] <a id="scipy-optimize-_tstutils-py-l281-aps09-fp"></a>[`aps09_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L281) · `function` · L281
- [ ] <a id="scipy-optimize-_tstutils-py-l285-aps09-fpp"></a>[`aps09_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L285) · `function` · L285
- [ ] <a id="scipy-optimize-_tstutils-py-l289-aps10-f"></a>[`aps10_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L289) · `function` · L289
- [ ] <a id="scipy-optimize-_tstutils-py-l294-aps10-fp"></a>[`aps10_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L294) · `function` · L294
- [ ] <a id="scipy-optimize-_tstutils-py-l298-aps10-fpp"></a>[`aps10_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L298) · `function` · L298
- [ ] <a id="scipy-optimize-_tstutils-py-l303-aps11-f"></a>[`aps11_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L303) · `function` · L303
- [ ] <a id="scipy-optimize-_tstutils-py-l308-aps11-fp"></a>[`aps11_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L308) · `function` · L308
- [ ] <a id="scipy-optimize-_tstutils-py-l312-aps11-fpp"></a>[`aps11_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L312) · `function` · L312
- [ ] <a id="scipy-optimize-_tstutils-py-l316-aps12-f"></a>[`aps12_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L316) · `function` · L316
- [ ] <a id="scipy-optimize-_tstutils-py-l321-aps12-fp"></a>[`aps12_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L321) · `function` · L321
- [ ] <a id="scipy-optimize-_tstutils-py-l325-aps12-fpp"></a>[`aps12_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L325) · `function` · L325
- [ ] <a id="scipy-optimize-_tstutils-py-l332-aps13-f"></a>[`aps13_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L332) · `function` · L332
- [ ] <a id="scipy-optimize-_tstutils-py-l345-aps13-fp"></a>[`aps13_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L345) · `function` · L345
- [ ] <a id="scipy-optimize-_tstutils-py-l354-aps13-fpp"></a>[`aps13_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L354) · `function` · L354
- [ ] <a id="scipy-optimize-_tstutils-py-l363-aps14-f"></a>[`aps14_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L363) · `function` · L363
- [ ] <a id="scipy-optimize-_tstutils-py-l370-aps14-fp"></a>[`aps14_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L370) · `function` · L370
- [ ] <a id="scipy-optimize-_tstutils-py-l376-aps14-fpp"></a>[`aps14_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L376) · `function` · L376
- [ ] <a id="scipy-optimize-_tstutils-py-l382-aps15-f"></a>[`aps15_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L382) · `function` · L382
- [ ] <a id="scipy-optimize-_tstutils-py-l391-aps15-fp"></a>[`aps15_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L391) · `function` · L391
- [ ] <a id="scipy-optimize-_tstutils-py-l397-aps15-fpp"></a>[`aps15_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L397) · `function` · L397
- [ ] <a id="scipy-optimize-_tstutils-py-l739-cplx01-f"></a>[`cplx01_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L739) · `function` · L739
- [ ] <a id="scipy-optimize-_tstutils-py-l744-cplx01-fp"></a>[`cplx01_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L744) · `function` · L744
- [ ] <a id="scipy-optimize-_tstutils-py-l748-cplx01-fpp"></a>[`cplx01_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L748) · `function` · L748
- [ ] <a id="scipy-optimize-_tstutils-py-l752-cplx02-f"></a>[`cplx02_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L752) · `function` · L752
- [ ] <a id="scipy-optimize-_tstutils-py-l757-cplx02-fp"></a>[`cplx02_fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L757) · `function` · L757
- [ ] <a id="scipy-optimize-_tstutils-py-l761-cplx02-fpp"></a>[`cplx02_fpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L761) · `function` · L761
- [ ] <a id="scipy-optimize-_tstutils-py-l804-add-a-b"></a>[`_add_a_b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L804) · `function` · L804
- [ ] <a id="scipy-optimize-_tstutils-py-l816-get-tests"></a>[`get_tests`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L816) · `function` · L816
- [ ] <a id="scipy-optimize-_tstutils-py-l860-fun1"></a>[`fun1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L860) · `function` · L860
- [ ] <a id="scipy-optimize-_tstutils-py-l865-fun2"></a>[`fun2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L865) · `function` · L865
- [ ] <a id="scipy-optimize-_tstutils-py-l870-fun3"></a>[`fun3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L870) · `function` · L870
- [ ] <a id="scipy-optimize-_tstutils-py-l875-fun4"></a>[`fun4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L875) · `function` · L875
- [ ] <a id="scipy-optimize-_tstutils-py-l880-fun5"></a>[`fun5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L880) · `function` · L880
- [ ] <a id="scipy-optimize-_tstutils-py-l885-fun6"></a>[`fun6`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L885) · `function` · L885
- [ ] <a id="scipy-optimize-_tstutils-py-l890-fun7"></a>[`fun7`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L890) · `function` · L890
- [ ] <a id="scipy-optimize-_tstutils-py-l896-fun8"></a>[`fun8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L896) · `function` · L896
- [ ] <a id="scipy-optimize-_tstutils-py-l903-fun9"></a>[`fun9`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_tstutils.py#L903) · `function` · L903

<a id="file-scipy-optimize-_zeros_py-py"></a>

## [`scipy/optimize/_zeros_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py)

- [ ] <a id="scipy-optimize-_zeros_py-py-l35-rootresults"></a>[`RootResults`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L35) · `class` · L35
- [ ] <a id="scipy-optimize-_zeros_py-py-l68-rootresults-init"></a>[`RootResults.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L68) · `method` · L68
- [ ] <a id="scipy-optimize-_zeros_py-py-l80-results-c"></a>[`results_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L80) · `function` · L80
- [ ] <a id="scipy-optimize-_zeros_py-py-l92-results-select"></a>[`_results_select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L92) · `function` · L92
- [ ] <a id="scipy-optimize-_zeros_py-py-l104-wrap-nan-raise"></a>[`_wrap_nan_raise`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L104) · `function` · L104
- [ ] <a id="scipy-optimize-_zeros_py-py-l106-wrap-nan-raise-f-raise"></a>[`_wrap_nan_raise.f_raise`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L106) · `nested` · L106
- [ ] <a id="scipy-optimize-_zeros_py-py-l122-newton"></a>[`newton`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L122) · `function` · L122
- [ ] <a id="scipy-optimize-_zeros_py-py-l410-array-newton"></a>[`_array_newton`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L410) · `function` · L410
- [ ] <a id="scipy-optimize-_zeros_py-py-l509-bisect"></a>[`bisect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L509) · `function` · L509
- [ ] <a id="scipy-optimize-_zeros_py-py-l611-ridder"></a>[`ridder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L611) · `function` · L611
- [ ] <a id="scipy-optimize-_zeros_py-py-l724-brentq"></a>[`brentq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L724) · `function` · L724
- [ ] <a id="scipy-optimize-_zeros_py-py-l862-brenth"></a>[`brenth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L862) · `function` · L862
- [ ] <a id="scipy-optimize-_zeros_py-py-l996-notclose"></a>[`_notclose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L996) · `function` · L996
- [ ] <a id="scipy-optimize-_zeros_py-py-l1005-secant"></a>[`_secant`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1005) · `function` · L1005
- [ ] <a id="scipy-optimize-_zeros_py-py-l1024-update-bracket"></a>[`_update_bracket`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1024) · `function` · L1024
- [ ] <a id="scipy-optimize-_zeros_py-py-l1034-compute-divided-differences"></a>[`_compute_divided_differences`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1034) · `function` · L1034
- [ ] <a id="scipy-optimize-_zeros_py-py-l1069-interpolated-poly"></a>[`_interpolated_poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1069) · `function` · L1069
- [ ] <a id="scipy-optimize-_zeros_py-py-l1089-inverse-poly-zero"></a>[`_inverse_poly_zero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1089) · `function` · L1089
- [ ] <a id="scipy-optimize-_zeros_py-py-l1099-newton-quadratic"></a>[`_newton_quadratic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1099) · `function` · L1099
- [ ] <a id="scipy-optimize-_zeros_py-py-l1113-newton-quadratic-p"></a>[`_newton_quadratic._P`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1113) · `nested` · L1113
- [ ] <a id="scipy-optimize-_zeros_py-py-l1134-toms748solver"></a>[`TOMS748Solver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1134) · `class` · L1134
- [ ] <a id="scipy-optimize-_zeros_py-py-l1141-toms748solver-init"></a>[`TOMS748Solver.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1141) · `method` · L1141
- [ ] <a id="scipy-optimize-_zeros_py-py-l1160-toms748solver-configure"></a>[`TOMS748Solver.configure`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1160) · `method` · L1160
- [ ] <a id="scipy-optimize-_zeros_py-py-l1173-toms748solver-callf"></a>[`TOMS748Solver._callf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1173) · `method` · L1173
- [ ] <a id="scipy-optimize-_zeros_py-py-l1181-toms748solver-get-result"></a>[`TOMS748Solver.get_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1181) · `method` · L1181
- [ ] <a id="scipy-optimize-_zeros_py-py-l1185-toms748solver-update-bracket"></a>[`TOMS748Solver._update_bracket`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1185) · `method` · L1185
- [ ] <a id="scipy-optimize-_zeros_py-py-l1188-toms748solver-start"></a>[`TOMS748Solver.start`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1188) · `method` · L1188
- [ ] <a id="scipy-optimize-_zeros_py-py-l1219-toms748solver-get-status"></a>[`TOMS748Solver.get_status`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1219) · `method` · L1219
- [ ] <a id="scipy-optimize-_zeros_py-py-l1228-toms748solver-iterate"></a>[`TOMS748Solver.iterate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1228) · `method` · L1228
- [ ] <a id="scipy-optimize-_zeros_py-py-l1309-toms748solver-solve"></a>[`TOMS748Solver.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1309) · `method` · L1309
- [ ] <a id="scipy-optimize-_zeros_py-py-l1341-toms748"></a>[`toms748`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zeros_py.py#L1341) · `function` · L1341

<a id="file-scipy-optimize-_zerosmodule-c"></a>

## [`scipy/optimize/_zerosmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c)

- [ ] <a id="scipy-optimize-_zerosmodule-c-l16-pyargs"></a>[`PyArgs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L16) · `macro` · L16
- [ ] <a id="scipy-optimize-_zerosmodule-c-l26-scipy-zeros-functions-func"></a>[`scipy_zeros_functions_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L26) · `c` · L26
- [ ] <a id="scipy-optimize-_zerosmodule-c-l71-call-solver"></a>[`call_solver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L71) · `c` · L71
- [ ] <a id="scipy-optimize-_zerosmodule-c-l170-bisect"></a>[`_bisect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L170) · `c` · L170
- [ ] <a id="scipy-optimize-_zerosmodule-c-l205-ridder"></a>[`_ridder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L205) · `c` · L205
- [ ] <a id="scipy-optimize-_zerosmodule-c-l241-brenth"></a>[`_brenth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L241) · `c` · L241
- [ ] <a id="scipy-optimize-_zerosmodule-c-l277-brentq"></a>[`_brentq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L277) · `c` · L277
- [ ] <a id="scipy-optimize-_zerosmodule-c-l296-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L296) · `c` · L296
- [ ] <a id="scipy-optimize-_zerosmodule-c-l333-pyinit-zeros"></a>[`PyInit__zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_zerosmodule.c#L333) · `c` · L333

<a id="file-scipy-optimize-cobyla-py"></a>

## [`scipy/optimize/cobyla.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cobyla.py)

- [ ] <a id="scipy-optimize-cobyla-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cobyla.py#L13) · `function` · L13
- [ ] <a id="scipy-optimize-cobyla-py-l16-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cobyla.py#L16) · `function` · L16

<a id="file-scipy-optimize-cython_optimize-pxd"></a>

## [`scipy/optimize/cython_optimize.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/cython_optimize.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-optimize-elementwise-py"></a>

## [`scipy/optimize/elementwise.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/elementwise.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-optimize-lbfgsb-py"></a>

## [`scipy/optimize/lbfgsb.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/lbfgsb.py)

- [ ] <a id="scipy-optimize-lbfgsb-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/lbfgsb.py#L16) · `function` · L16
- [ ] <a id="scipy-optimize-lbfgsb-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/lbfgsb.py#L20) · `function` · L20

<a id="file-scipy-optimize-linesearch-py"></a>

## [`scipy/optimize/linesearch.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/linesearch.py)

- [ ] <a id="scipy-optimize-linesearch-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/linesearch.py#L11) · `function` · L11
- [ ] <a id="scipy-optimize-linesearch-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/linesearch.py#L15) · `function` · L15

<a id="file-scipy-optimize-minpack-py"></a>

## [`scipy/optimize/minpack.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/minpack.py)

- [ ] <a id="scipy-optimize-minpack-py-l20-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/minpack.py#L20) · `function` · L20
- [ ] <a id="scipy-optimize-minpack-py-l24-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/minpack.py#L24) · `function` · L24

<a id="file-scipy-optimize-minpack2-py"></a>

## [`scipy/optimize/minpack2.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/minpack2.py)

- [ ] <a id="scipy-optimize-minpack2-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/minpack2.py#L10) · `function` · L10
- [ ] <a id="scipy-optimize-minpack2-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/minpack2.py#L14) · `function` · L14

<a id="file-scipy-optimize-moduletnc-py"></a>

## [`scipy/optimize/moduleTNC.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/moduleTNC.py)

- [ ] <a id="scipy-optimize-moduletnc-py-l12-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/moduleTNC.py#L12) · `function` · L12
- [ ] <a id="scipy-optimize-moduletnc-py-l16-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/moduleTNC.py#L16) · `function` · L16

<a id="file-scipy-optimize-nonlin-py"></a>

## [`scipy/optimize/nonlin.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/nonlin.py)

- [ ] <a id="scipy-optimize-nonlin-py-l22-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/nonlin.py#L22) · `function` · L22
- [ ] <a id="scipy-optimize-nonlin-py-l26-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/nonlin.py#L26) · `function` · L26

<a id="file-scipy-optimize-optimize-py"></a>

## [`scipy/optimize/optimize.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/optimize.py)

- [ ] <a id="scipy-optimize-optimize-py-l33-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/optimize.py#L33) · `function` · L33
- [ ] <a id="scipy-optimize-optimize-py-l37-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/optimize.py#L37) · `function` · L37

<a id="file-scipy-optimize-slsqp-py"></a>

## [`scipy/optimize/slsqp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/slsqp.py)

- [ ] <a id="scipy-optimize-slsqp-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/slsqp.py#L15) · `function` · L15
- [ ] <a id="scipy-optimize-slsqp-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/slsqp.py#L19) · `function` · L19

<a id="file-scipy-optimize-tnc-py"></a>

## [`scipy/optimize/tnc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/tnc.py)

- [ ] <a id="scipy-optimize-tnc-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/tnc.py#L15) · `function` · L15
- [ ] <a id="scipy-optimize-tnc-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/tnc.py#L19) · `function` · L19

<a id="file-scipy-optimize-zeros-py"></a>

## [`scipy/optimize/zeros.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/zeros.py)

- [ ] <a id="scipy-optimize-zeros-py-l19-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/zeros.py#L19) · `function` · L19
- [ ] <a id="scipy-optimize-zeros-py-l23-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/zeros.py#L23) · `function` · L23
