# `optimize.lsq`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`optimize/_lsq/__init__.py`](#file-scipy-optimize-_lsq-__init__-py) · [`optimize/_lsq/bvls.py`](#file-scipy-optimize-_lsq-bvls-py) · [`optimize/_lsq/common.py`](#file-scipy-optimize-_lsq-common-py) · [`optimize/_lsq/dogbox.py`](#file-scipy-optimize-_lsq-dogbox-py) · [`optimize/_lsq/givens_elimination.pyx`](#file-scipy-optimize-_lsq-givens_elimination-pyx) · [`optimize/_lsq/least_squares.py`](#file-scipy-optimize-_lsq-least_squares-py)

[`optimize/_lsq/lsq_linear.py`](#file-scipy-optimize-_lsq-lsq_linear-py) · [`optimize/_lsq/trf.py`](#file-scipy-optimize-_lsq-trf-py) · [`optimize/_lsq/trf_linear.py`](#file-scipy-optimize-_lsq-trf_linear-py)

<a id="file-scipy-optimize-_lsq-__init__-py"></a>

## [`scipy/optimize/_lsq/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-optimize-_lsq-bvls-py"></a>

## [`scipy/optimize/_lsq/bvls.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/bvls.py)

- [ ] <a id="scipy-optimize-_lsq-bvls-py-l9-compute-kkt-optimality"></a>[`compute_kkt_optimality`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/bvls.py#L9) · `function` · L9
- [ ] <a id="scipy-optimize-_lsq-bvls-py-l17-bvls"></a>[`bvls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/bvls.py#L17) · `function` · L17

<a id="file-scipy-optimize-_lsq-common-py"></a>

## [`scipy/optimize/_lsq/common.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py)

- [ ] <a id="scipy-optimize-_lsq-common-py-l18-intersect-trust-region"></a>[`intersect_trust_region`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L18) · `function` · L18
- [ ] <a id="scipy-optimize-_lsq-common-py-l57-solve-lsq-trust-region"></a>[`solve_lsq_trust_region`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L57) · `function` · L57
- [ ] <a id="scipy-optimize-_lsq-common-py-l106-solve-lsq-trust-region-phi-and-derivative"></a>[`solve_lsq_trust_region.phi_and_derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L106) · `nested` · L106
- [ ] <a id="scipy-optimize-_lsq-common-py-l171-solve-trust-region-2d"></a>[`solve_trust_region_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L171) · `function` · L171
- [ ] <a id="scipy-optimize-_lsq-common-py-l222-update-tr-radius"></a>[`update_tr_radius`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L222) · `function` · L222
- [ ] <a id="scipy-optimize-_lsq-common-py-l251-build-quadratic-1d"></a>[`build_quadratic_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L251) · `function` · L251
- [ ] <a id="scipy-optimize-_lsq-common-py-l302-minimize-quadratic-1d"></a>[`minimize_quadratic_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L302) · `function` · L302
- [ ] <a id="scipy-optimize-_lsq-common-py-l325-evaluate-quadratic"></a>[`evaluate_quadratic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L325) · `function` · L325
- [ ] <a id="scipy-optimize-_lsq-common-py-l367-in-bounds"></a>[`in_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L367) · `function` · L367
- [ ] <a id="scipy-optimize-_lsq-common-py-l372-step-size-to-bound"></a>[`step_size_to_bound`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L372) · `function` · L372
- [ ] <a id="scipy-optimize-_lsq-common-py-l401-find-active-constraints"></a>[`find_active_constraints`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L401) · `function` · L401
- [ ] <a id="scipy-optimize-_lsq-common-py-l440-make-strictly-feasible"></a>[`make_strictly_feasible`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L440) · `function` · L440
- [ ] <a id="scipy-optimize-_lsq-common-py-l467-cl-scaling-vector"></a>[`CL_scaling_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L467) · `function` · L467
- [ ] <a id="scipy-optimize-_lsq-common-py-l511-reflective-transformation"></a>[`reflective_transformation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L511) · `function` · L511
- [ ] <a id="scipy-optimize-_lsq-common-py-l545-print-header-nonlinear"></a>[`print_header_nonlinear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L545) · `function` · L545
- [ ] <a id="scipy-optimize-_lsq-common-py-l551-print-iteration-nonlinear"></a>[`print_iteration_nonlinear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L551) · `function` · L551
- [ ] <a id="scipy-optimize-_lsq-common-py-l566-print-header-linear"></a>[`print_header_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L566) · `function` · L566
- [ ] <a id="scipy-optimize-_lsq-common-py-l572-print-iteration-linear"></a>[`print_iteration_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L572) · `function` · L572
- [ ] <a id="scipy-optimize-_lsq-common-py-l590-compute-grad"></a>[`compute_grad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L590) · `function` · L590
- [ ] <a id="scipy-optimize-_lsq-common-py-l598-compute-jac-scale"></a>[`compute_jac_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L598) · `function` · L598
- [ ] <a id="scipy-optimize-_lsq-common-py-l613-left-multiplied-operator"></a>[`left_multiplied_operator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L613) · `function` · L613
- [ ] <a id="scipy-optimize-_lsq-common-py-l617-left-multiplied-operator-matvec"></a>[`left_multiplied_operator.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L617) · `nested` · L617
- [ ] <a id="scipy-optimize-_lsq-common-py-l620-left-multiplied-operator-matmat"></a>[`left_multiplied_operator.matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L620) · `nested` · L620
- [ ] <a id="scipy-optimize-_lsq-common-py-l623-left-multiplied-operator-rmatvec"></a>[`left_multiplied_operator.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L623) · `nested` · L623
- [ ] <a id="scipy-optimize-_lsq-common-py-l630-right-multiplied-operator"></a>[`right_multiplied_operator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L630) · `function` · L630
- [ ] <a id="scipy-optimize-_lsq-common-py-l634-right-multiplied-operator-matvec"></a>[`right_multiplied_operator.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L634) · `nested` · L634
- [ ] <a id="scipy-optimize-_lsq-common-py-l637-right-multiplied-operator-matmat"></a>[`right_multiplied_operator.matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L637) · `nested` · L637
- [ ] <a id="scipy-optimize-_lsq-common-py-l640-right-multiplied-operator-rmatvec"></a>[`right_multiplied_operator.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L640) · `nested` · L640
- [ ] <a id="scipy-optimize-_lsq-common-py-l647-regularized-lsq-operator"></a>[`regularized_lsq_operator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L647) · `function` · L647
- [ ] <a id="scipy-optimize-_lsq-common-py-l658-regularized-lsq-operator-matvec"></a>[`regularized_lsq_operator.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L658) · `nested` · L658
- [ ] <a id="scipy-optimize-_lsq-common-py-l661-regularized-lsq-operator-rmatvec"></a>[`regularized_lsq_operator.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L661) · `nested` · L661
- [ ] <a id="scipy-optimize-_lsq-common-py-l669-right-multiply"></a>[`right_multiply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L669) · `function` · L669
- [ ] <a id="scipy-optimize-_lsq-common-py-l687-left-multiply"></a>[`left_multiply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L687) · `function` · L687
- [ ] <a id="scipy-optimize-_lsq-common-py-l705-check-termination"></a>[`check_termination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L705) · `function` · L705
- [ ] <a id="scipy-optimize-_lsq-common-py-l720-scale-for-robust-loss-function"></a>[`scale_for_robust_loss_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/common.py#L720) · `function` · L720

<a id="file-scipy-optimize-_lsq-dogbox-py"></a>

## [`scipy/optimize/_lsq/dogbox.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py)

- [ ] <a id="scipy-optimize-_lsq-dogbox-py-l58-lsmr-operator"></a>[`lsmr_operator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py#L58) · `function` · L58
- [ ] <a id="scipy-optimize-_lsq-dogbox-py-l66-lsmr-operator-matvec"></a>[`lsmr_operator.matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py#L66) · `nested` · L66
- [ ] <a id="scipy-optimize-_lsq-dogbox-py-l71-lsmr-operator-rmatvec"></a>[`lsmr_operator.rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py#L71) · `nested` · L71
- [ ] <a id="scipy-optimize-_lsq-dogbox-py-l79-find-intersection"></a>[`find_intersection`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py#L79) · `function` · L79
- [ ] <a id="scipy-optimize-_lsq-dogbox-py-l108-dogleg-step"></a>[`dogleg_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py#L108) · `function` · L108
- [ ] <a id="scipy-optimize-_lsq-dogbox-py-l151-dogbox"></a>[`dogbox`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/dogbox.py#L151) · `function` · L151

<a id="file-scipy-optimize-_lsq-givens_elimination-pyx"></a>

## [`scipy/optimize/_lsq/givens_elimination.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/givens_elimination.pyx)

- [ ] <a id="scipy-optimize-_lsq-givens_elimination-pyx-l8-givens-elimination"></a>[`givens_elimination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/givens_elimination.pyx#L8) · `cython` · L8

<a id="file-scipy-optimize-_lsq-least_squares-py"></a>

## [`scipy/optimize/_lsq/least_squares.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py)

- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l46-call-minpack"></a>[`call_minpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L46) · `function` · L46
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l102-prepare-bounds"></a>[`prepare_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L102) · `function` · L102
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l113-check-tolerance"></a>[`check_tolerance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L113) · `function` · L113
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l114-check-tolerance-check"></a>[`check_tolerance.check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L114) · `nested` · L114
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l137-check-x-scale"></a>[`check_x_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L137) · `function` · L137
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l167-check-jac-sparsity"></a>[`check_jac_sparsity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L167) · `function` · L167
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l183-huber"></a>[`huber`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L183) · `function` · L183
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l195-soft-l1"></a>[`soft_l1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L195) · `function` · L195
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l204-cauchy"></a>[`cauchy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L204) · `function` · L204
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l213-arctan"></a>[`arctan`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L213) · `function` · L213
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l226-construct-loss-function"></a>[`construct_loss_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L226) · `function` · L226
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l234-construct-loss-function-loss-function"></a>[`construct_loss_function.loss_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L234) · `nested` · L234
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l243-construct-loss-function-loss-function"></a>[`construct_loss_function.loss_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L243) · `nested` · L243
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l255-wrapargskwargs"></a>[`_WrapArgsKwargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L255) · `class` · L255
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l257-wrapargskwargs-init"></a>[`_WrapArgsKwargs.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L257) · `method` · L257
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l262-wrapargskwargs-call"></a>[`_WrapArgsKwargs.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L262) · `method` · L262
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l267-least-squares"></a>[`least_squares`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L267) · `function` · L267
- [ ] <a id="scipy-optimize-_lsq-least_squares-py-l922-least-squares-dummy-hess"></a>[`least_squares._dummy_hess`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/least_squares.py#L922) · `nested` · L922

<a id="file-scipy-optimize-_lsq-lsq_linear-py"></a>

## [`scipy/optimize/_lsq/lsq_linear.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/lsq_linear.py)

- [ ] <a id="scipy-optimize-_lsq-lsq_linear-py-l14-prepare-bounds"></a>[`prepare_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/lsq_linear.py#L14) · `function` · L14
- [ ] <a id="scipy-optimize-_lsq-lsq_linear-py-l37-lsq-linear"></a>[`lsq_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/lsq_linear.py#L37) · `function` · L37

<a id="file-scipy-optimize-_lsq-trf-py"></a>

## [`scipy/optimize/_lsq/trf.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf.py)

- [ ] <a id="scipy-optimize-_lsq-trf-py-l113-trf"></a>[`trf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf.py#L113) · `function` · L113
- [ ] <a id="scipy-optimize-_lsq-trf-py-l129-select-step"></a>[`select_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf.py#L129) · `function` · L129
- [ ] <a id="scipy-optimize-_lsq-trf-py-l206-trf-bounds"></a>[`trf_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf.py#L206) · `function` · L206
- [ ] <a id="scipy-optimize-_lsq-trf-py-l415-trf-no-bounds"></a>[`trf_no_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf.py#L415) · `function` · L415

<a id="file-scipy-optimize-_lsq-trf_linear-py"></a>

## [`scipy/optimize/_lsq/trf_linear.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf_linear.py)

- [ ] <a id="scipy-optimize-_lsq-trf_linear-py-l18-regularized-lsq-with-qr"></a>[`regularized_lsq_with_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf_linear.py#L18) · `function` · L18
- [ ] <a id="scipy-optimize-_lsq-trf_linear-py-l69-backtracking"></a>[`backtracking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf_linear.py#L69) · `function` · L69
- [ ] <a id="scipy-optimize-_lsq-trf_linear-py-l90-select-step"></a>[`select_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf_linear.py#L90) · `function` · L90
- [ ] <a id="scipy-optimize-_lsq-trf_linear-py-l142-trf-linear"></a>[`trf_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_lsq/trf_linear.py#L142) · `function` · L142
