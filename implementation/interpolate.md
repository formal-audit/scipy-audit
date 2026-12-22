# `interpolate`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`interpolate/__init__.py`](#file-scipy-interpolate-__init__-py) · [`interpolate/_bary_rational.py`](#file-scipy-interpolate-_bary_rational-py) · [`interpolate/_bsplines.py`](#file-scipy-interpolate-_bsplines-py) · [`interpolate/_cubic.py`](#file-scipy-interpolate-_cubic-py) · [`interpolate/_fitpack2.py`](#file-scipy-interpolate-_fitpack2-py) · [`interpolate/_fitpack_impl.py`](#file-scipy-interpolate-_fitpack_impl-py)

[`interpolate/_fitpack_py.py`](#file-scipy-interpolate-_fitpack_py-py) · [`interpolate/_fitpack_repro.py`](#file-scipy-interpolate-_fitpack_repro-py) · [`interpolate/_interpnd.pyx`](#file-scipy-interpolate-_interpnd-pyx) · [`interpolate/_interpnd_info.py`](#file-scipy-interpolate-_interpnd_info-py) · [`interpolate/_interpolate.py`](#file-scipy-interpolate-_interpolate-py) · [`interpolate/_ndbspline.py`](#file-scipy-interpolate-_ndbspline-py)

[`interpolate/_ndgriddata.py`](#file-scipy-interpolate-_ndgriddata-py) · [`interpolate/_pade.py`](#file-scipy-interpolate-_pade-py) · [`interpolate/_poly_common.pxi`](#file-scipy-interpolate-_poly_common-pxi) · [`interpolate/_polyint.py`](#file-scipy-interpolate-_polyint-py) · [`interpolate/_ppoly.pyx`](#file-scipy-interpolate-_ppoly-pyx) · [`interpolate/_rbf.py`](#file-scipy-interpolate-_rbf-py)

[`interpolate/_rbfinterp.py`](#file-scipy-interpolate-_rbfinterp-py) · [`interpolate/_rbfinterp_common.py`](#file-scipy-interpolate-_rbfinterp_common-py) · [`interpolate/_rbfinterp_np.py`](#file-scipy-interpolate-_rbfinterp_np-py) · [`interpolate/_rbfinterp_pythran.py`](#file-scipy-interpolate-_rbfinterp_pythran-py) · [`interpolate/_rbfinterp_xp.py`](#file-scipy-interpolate-_rbfinterp_xp-py) · [`interpolate/_regrid.py`](#file-scipy-interpolate-_regrid-py)

[`interpolate/_rgi.py`](#file-scipy-interpolate-_rgi-py) · [`interpolate/_rgi_cython.pyx`](#file-scipy-interpolate-_rgi_cython-pyx) · [`interpolate/dfitpack.py`](#file-scipy-interpolate-dfitpack-py) · [`interpolate/fitpack.py`](#file-scipy-interpolate-fitpack-py) · [`interpolate/fitpack2.py`](#file-scipy-interpolate-fitpack2-py) · [`interpolate/interpnd.py`](#file-scipy-interpolate-interpnd-py)

[`interpolate/interpolate.py`](#file-scipy-interpolate-interpolate-py) · [`interpolate/ndgriddata.py`](#file-scipy-interpolate-ndgriddata-py) · [`interpolate/polyint.py`](#file-scipy-interpolate-polyint-py) · [`interpolate/rbf.py`](#file-scipy-interpolate-rbf-py)

<a id="file-scipy-interpolate-__init__-py"></a>

## [`scipy/interpolate/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-interpolate-_bary_rational-py"></a>

## [`scipy/interpolate/_bary_rational.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py)

- [ ] <a id="scipy-interpolate-_bary_rational-py-l37-barycentricrational"></a>[`_BarycentricRational`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L37) · `class` · L37
- [ ] <a id="scipy-interpolate-_bary_rational-py-l43-barycentricrational-init"></a>[`_BarycentricRational.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L43) · `method` · L43
- [ ] <a id="scipy-interpolate-_bary_rational-py-l74-barycentricrational-input-validation"></a>[`_BarycentricRational._input_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L74) · `method` · L74
- [ ] <a id="scipy-interpolate-_bary_rational-py-l88-barycentricrational-compute-weights"></a>[`_BarycentricRational._compute_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L88) · `method` · L88
- [ ] <a id="scipy-interpolate-_bary_rational-py-l91-barycentricrational-call"></a>[`_BarycentricRational.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L91) · `method` · L91
- [ ] <a id="scipy-interpolate-_bary_rational-py-l135-barycentricrational-poles"></a>[`_BarycentricRational.poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L135) · `method` · L135
- [ ] <a id="scipy-interpolate-_bary_rational-py-l160-barycentricrational-residues"></a>[`_BarycentricRational.residues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L160) · `method` · L160
- [ ] <a id="scipy-interpolate-_bary_rational-py-l184-barycentricrational-roots"></a>[`_BarycentricRational.roots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L184) · `method` · L184
- [ ] <a id="scipy-interpolate-_bary_rational-py-l213-aaa"></a>[`AAA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L213) · `class` · L213
- [ ] <a id="scipy-interpolate-_bary_rational-py-l429-aaa-init"></a>[`AAA.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L429) · `method` · L429
- [ ] <a id="scipy-interpolate-_bary_rational-py-l437-aaa-input-validation"></a>[`AAA._input_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L437) · `method` · L437
- [ ] <a id="scipy-interpolate-_bary_rational-py-l450-aaa-support-points"></a>[`AAA.support_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L450) · `method` · L450
- [ ] <a id="scipy-interpolate-_bary_rational-py-l454-aaa-support-values"></a>[`AAA.support_values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L454) · `method` · L454
- [ ] <a id="scipy-interpolate-_bary_rational-py-l458-aaa-compute-weights"></a>[`AAA._compute_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L458) · `method` · L458
- [ ] <a id="scipy-interpolate-_bary_rational-py-l562-aaa-clean-up"></a>[`AAA.clean_up`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L562) · `method` · L562
- [ ] <a id="scipy-interpolate-_bary_rational-py-l632-floaterhormanninterpolator"></a>[`FloaterHormannInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L632) · `class` · L632
- [ ] <a id="scipy-interpolate-_bary_rational-py-l731-floaterhormanninterpolator-init"></a>[`FloaterHormannInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L731) · `method` · L731
- [ ] <a id="scipy-interpolate-_bary_rational-py-l735-floaterhormanninterpolator-input-validation"></a>[`FloaterHormannInterpolator._input_validation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L735) · `method` · L735
- [ ] <a id="scipy-interpolate-_bary_rational-py-l743-floaterhormanninterpolator-compute-weights"></a>[`FloaterHormannInterpolator._compute_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bary_rational.py#L743) · `method` · L743

<a id="file-scipy-interpolate-_bsplines-py"></a>

## [`scipy/interpolate/_bsplines.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py)

- [ ] <a id="scipy-interpolate-_bsplines-py-l26-get-dtype"></a>[`_get_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L26) · `function` · L26
- [ ] <a id="scipy-interpolate-_bsplines-py-l34-as-float-array"></a>[`_as_float_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L34) · `function` · L34
- [ ] <a id="scipy-interpolate-_bsplines-py-l47-dual-poly"></a>[`_dual_poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L47) · `function` · L47
- [ ] <a id="scipy-interpolate-_bsplines-py-l58-diff-dual-poly"></a>[`_diff_dual_poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L58) · `function` · L58
- [ ] <a id="scipy-interpolate-_bsplines-py-l74-bspline"></a>[`_BSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L74) · `class` · L74
- [ ] <a id="scipy-interpolate-_bsplines-py-l82-bspline-init"></a>[`_BSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L82) · `method` · L82
- [ ] <a id="scipy-interpolate-_bsplines-py-l128-bspline-construct-fast"></a>[`_BSpline.construct_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L128) · `method` · L128
- [ ] <a id="scipy-interpolate-_bsplines-py-l144-bspline-basis-element"></a>[`_BSpline.basis_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L144) · `method` · L144
- [ ] <a id="scipy-interpolate-_bsplines-py-l159-bspline-design-matrix"></a>[`_BSpline.design_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L159) · `method` · L159
- [ ] <a id="scipy-interpolate-_bsplines-py-l219-bspline-call"></a>[`_BSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L219) · `method` · L219
- [ ] <a id="scipy-interpolate-_bsplines-py-l266-bspline-ensure-c-contiguous"></a>[`_BSpline._ensure_c_contiguous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L266) · `method` · L266
- [ ] <a id="scipy-interpolate-_bsplines-py-l277-bspline-integrate"></a>[`_BSpline.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L277) · `method` · L277
- [ ] <a id="scipy-interpolate-_bsplines-py-l361-bspline-from-power-basis"></a>[`_BSpline.from_power_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L361) · `method` · L361
- [ ] <a id="scipy-interpolate-_bsplines-py-l393-bspline-insert-knot"></a>[`_BSpline.insert_knot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L393) · `method` · L393
- [ ] <a id="scipy-interpolate-_bsplines-py-l410-get-xp-bspline-cls"></a>[`_get_xp_bspline_cls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L410) · `function` · L410
- [ ] <a id="scipy-interpolate-_bsplines-py-l469-bspline"></a>[`BSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L469) · `class` · L469
- [ ] <a id="scipy-interpolate-_bsplines-py-l612-bspline-init"></a>[`BSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L612) · `method` · L612
- [ ] <a id="scipy-interpolate-_bsplines-py-l637-bspline-construct-from-xp"></a>[`BSpline._construct_from_xp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L637) · `method` · L637
- [ ] <a id="scipy-interpolate-_bsplines-py-l645-bspline-construct-fast"></a>[`BSpline.construct_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L645) · `method` · L645
- [ ] <a id="scipy-interpolate-_bsplines-py-l664-bspline-tck"></a>[`BSpline.tck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L664) · `method` · L664
- [ ] <a id="scipy-interpolate-_bsplines-py-l670-bspline-t"></a>[`BSpline.t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L670) · `method` · L670
- [ ] <a id="scipy-interpolate-_bsplines-py-l674-bspline-t"></a>[`BSpline.t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L674) · `method` · L674
- [ ] <a id="scipy-interpolate-_bsplines-py-l682-bspline-c"></a>[`BSpline.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L682) · `method` · L682
- [ ] <a id="scipy-interpolate-_bsplines-py-l686-bspline-c"></a>[`BSpline.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L686) · `method` · L686
- [ ] <a id="scipy-interpolate-_bsplines-py-l694-bspline-k"></a>[`BSpline.k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L694) · `method` · L694
- [ ] <a id="scipy-interpolate-_bsplines-py-l698-bspline-k"></a>[`BSpline.k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L698) · `method` · L698
- [ ] <a id="scipy-interpolate-_bsplines-py-l702-bspline-extrapolate"></a>[`BSpline.extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L702) · `method` · L702
- [ ] <a id="scipy-interpolate-_bsplines-py-l706-bspline-extrapolate"></a>[`BSpline.extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L706) · `method` · L706
- [ ] <a id="scipy-interpolate-_bsplines-py-l710-bspline-axis"></a>[`BSpline.axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L710) · `method` · L710
- [ ] <a id="scipy-interpolate-_bsplines-py-l714-bspline-axis"></a>[`BSpline.axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L714) · `method` · L714
- [ ] <a id="scipy-interpolate-_bsplines-py-l718-bspline-basis-element"></a>[`BSpline.basis_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L718) · `method` · L718
- [ ] <a id="scipy-interpolate-_bsplines-py-l783-bspline-design-matrix"></a>[`BSpline.design_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L783) · `method` · L783
- [ ] <a id="scipy-interpolate-_bsplines-py-l864-bspline-call"></a>[`BSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L864) · `method` · L864
- [ ] <a id="scipy-interpolate-_bsplines-py-l892-bspline-derivative"></a>[`BSpline.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L892) · `method` · L892
- [ ] <a id="scipy-interpolate-_bsplines-py-l931-bspline-antiderivative"></a>[`BSpline.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L931) · `method` · L931
- [ ] <a id="scipy-interpolate-_bsplines-py-l982-bspline-integrate"></a>[`BSpline.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L982) · `method` · L982
- [ ] <a id="scipy-interpolate-_bsplines-py-l1035-bspline-from-power-basis"></a>[`BSpline.from_power_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1035) · `method` · L1035
- [ ] <a id="scipy-interpolate-_bsplines-py-l1118-bspline-insert-knot"></a>[`BSpline.insert_knot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1118) · `method` · L1118
- [ ] <a id="scipy-interpolate-_bsplines-py-l1193-bspline-getstate"></a>[`BSpline.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1193) · `method` · L1193
- [ ] <a id="scipy-interpolate-_bsplines-py-l1198-bspline-setstate"></a>[`BSpline.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1198) · `method` · L1198
- [ ] <a id="scipy-interpolate-_bsplines-py-l1204-insert"></a>[`_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1204) · `function` · L1204
- [ ] <a id="scipy-interpolate-_bsplines-py-l1278-not-a-knot"></a>[`_not_a_knot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1278) · `function` · L1278
- [ ] <a id="scipy-interpolate-_bsplines-py-l1300-augknt"></a>[`_augknt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1300) · `function` · L1300
- [ ] <a id="scipy-interpolate-_bsplines-py-l1305-convert-string-aliases"></a>[`_convert_string_aliases`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1305) · `function` · L1305
- [ ] <a id="scipy-interpolate-_bsplines-py-l1316-process-deriv-spec"></a>[`_process_deriv_spec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1316) · `function` · L1316
- [ ] <a id="scipy-interpolate-_bsplines-py-l1329-woodbury-algorithm"></a>[`_woodbury_algorithm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1329) · `function` · L1329
- [ ] <a id="scipy-interpolate-_bsplines-py-l1415-periodic-knots"></a>[`_periodic_knots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1415) · `function` · L1415
- [ ] <a id="scipy-interpolate-_bsplines-py-l1435-make-interp-per-full-matr"></a>[`_make_interp_per_full_matr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1435) · `function` · L1435
- [ ] <a id="scipy-interpolate-_bsplines-py-l1498-handle-lhs-derivatives"></a>[`_handle_lhs_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1498) · `function` · L1498
- [ ] <a id="scipy-interpolate-_bsplines-py-l1541-make-periodic-spline"></a>[`_make_periodic_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1541) · `function` · L1541
- [ ] <a id="scipy-interpolate-_bsplines-py-l1637-make-interp-spline"></a>[`make_interp_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1637) · `function` · L1637
- [ ] <a id="scipy-interpolate-_bsplines-py-l1915-make-lsq-spline"></a>[`make_lsq_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1915) · `function` · L1915
- [ ] <a id="scipy-interpolate-_bsplines-py-l2131-lsq-solve-qr-for-root-rati-periodic"></a>[`_lsq_solve_qr_for_root_rati_periodic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2131) · `function` · L2131
- [ ] <a id="scipy-interpolate-_bsplines-py-l2151-lsq-solve-qr"></a>[`_lsq_solve_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2151) · `function` · L2151
- [ ] <a id="scipy-interpolate-_bsplines-py-l2182-compute-optimal-gcv-parameter"></a>[`_compute_optimal_gcv_parameter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2182) · `function` · L2182
- [ ] <a id="scipy-interpolate-_bsplines-py-l2217-compute-optimal-gcv-parameter-compute-banded-symmetric-xt-w-y"></a>[`_compute_optimal_gcv_parameter.compute_banded_symmetric_XT_W_Y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2217) · `nested` · L2217
- [ ] <a id="scipy-interpolate-_bsplines-py-l2258-compute-optimal-gcv-parameter-compute-b-inv"></a>[`_compute_optimal_gcv_parameter.compute_b_inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2258) · `nested` · L2258
- [ ] <a id="scipy-interpolate-_bsplines-py-l2292-compute-optimal-gcv-parameter-compute-b-inv-find-b-inv-elem"></a>[`_compute_optimal_gcv_parameter.compute_b_inv.find_b_inv_elem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2292) · `nested` · L2292
- [ ] <a id="scipy-interpolate-_bsplines-py-l2325-compute-optimal-gcv-parameter-gcv"></a>[`_compute_optimal_gcv_parameter._gcv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2325) · `nested` · L2325
- [ ] <a id="scipy-interpolate-_bsplines-py-l2436-coeff-of-divided-diff"></a>[`_coeff_of_divided_diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2436) · `function` · L2436
- [ ] <a id="scipy-interpolate-_bsplines-py-l2470-make-smoothing-spline"></a>[`make_smoothing_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2470) · `function` · L2470
- [ ] <a id="scipy-interpolate-_bsplines-py-l2693-fpcheck"></a>[`fpcheck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2693) · `function` · L2693

<a id="file-scipy-interpolate-_cubic-py"></a>

## [`scipy/interpolate/_cubic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py)

- [ ] <a id="scipy-interpolate-_cubic-py-l18-prepare-input"></a>[`prepare_input`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L18) · `function` · L18
- [ ] <a id="scipy-interpolate-_cubic-py-l81-cubichermitespline"></a>[`CubicHermiteSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L81) · `class` · L81
- [ ] <a id="scipy-interpolate-_cubic-py-l150-cubichermitespline-init"></a>[`CubicHermiteSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L150) · `method` · L150
- [ ] <a id="scipy-interpolate-_cubic-py-l184-pchipinterpolator"></a>[`PchipInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L184) · `class` · L184
- [ ] <a id="scipy-interpolate-_cubic-py-l265-pchipinterpolator-init"></a>[`PchipInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L265) · `method` · L265
- [ ] <a id="scipy-interpolate-_cubic-py-l279-pchipinterpolator-edge-case"></a>[`PchipInterpolator._edge_case`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L279) · `method` · L279
- [ ] <a id="scipy-interpolate-_cubic-py-l294-pchipinterpolator-find-derivatives"></a>[`PchipInterpolator._find_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L294) · `method` · L294
- [ ] <a id="scipy-interpolate-_cubic-py-l343-pchip-interpolate"></a>[`pchip_interpolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L343) · `function` · L343
- [ ] <a id="scipy-interpolate-_cubic-py-l410-akima1dinterpolator"></a>[`Akima1DInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L410) · `class` · L410
- [ ] <a id="scipy-interpolate-_cubic-py-l524-akima1dinterpolator-init"></a>[`Akima1DInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L524) · `method` · L524
- [ ] <a id="scipy-interpolate-_cubic-py-l601-akima1dinterpolator-extend"></a>[`Akima1DInterpolator.extend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L601) · `method` · L601
- [ ] <a id="scipy-interpolate-_cubic-py-l610-akima1dinterpolator-from-spline"></a>[`Akima1DInterpolator.from_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L610) · `method` · L610
- [ ] <a id="scipy-interpolate-_cubic-py-l615-akima1dinterpolator-from-bernstein-basis"></a>[`Akima1DInterpolator.from_bernstein_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L615) · `method` · L615
- [ ] <a id="scipy-interpolate-_cubic-py-l627-cubicspline"></a>[`CubicSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L627) · `class` · L627
- [ ] <a id="scipy-interpolate-_cubic-py-l795-cubicspline-init"></a>[`CubicSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L795) · `method` · L795
- [ ] <a id="scipy-interpolate-_cubic-py-l967-cubicspline-validate-bc"></a>[`CubicSpline._validate_bc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L967) · `method` · L967

<a id="file-scipy-interpolate-_fitpack2-py"></a>

## [`scipy/interpolate/_fitpack2.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py)

- [ ] <a id="scipy-interpolate-_fitpack2-py-l33-calc-b"></a>[`_calc_b`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L33) · `function` · L33
- [ ] <a id="scipy-interpolate-_fitpack2-py-l43-calc-e"></a>[`_calc_e`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L43) · `function` · L43
- [ ] <a id="scipy-interpolate-_fitpack2-py-l53-curfit"></a>[`_curfit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L53) · `function` · L53
- [ ] <a id="scipy-interpolate-_fitpack2-py-l130-surfit-smth"></a>[`_surfit_smth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L130) · `function` · L130
- [ ] <a id="scipy-interpolate-_fitpack2-py-l176-surfit-lsq"></a>[`_surfit_lsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L176) · `function` · L176
- [ ] <a id="scipy-interpolate-_fitpack2-py-l212-regrid-smth"></a>[`_regrid_smth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L212) · `function` · L212
- [ ] <a id="scipy-interpolate-_fitpack2-py-l254-spherfit-smth"></a>[`_spherfit_smth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L254) · `function` · L254
- [ ] <a id="scipy-interpolate-_fitpack2-py-l294-spherfit-lsq"></a>[`_spherfit_lsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L294) · `function` · L294
- [ ] <a id="scipy-interpolate-_fitpack2-py-l333-regrid-smth-spher"></a>[`_regrid_smth_spher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L333) · `function` · L333
- [ ] <a id="scipy-interpolate-_fitpack2-py-l398-univariatespline"></a>[`UnivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L398) · `class` · L398
- [ ] <a id="scipy-interpolate-_fitpack2-py-l560-univariatespline-init"></a>[`UnivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L560) · `method` · L560
- [ ] <a id="scipy-interpolate-_fitpack2-py-l575-univariatespline-validate-input"></a>[`UnivariateSpline.validate_input`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L575) · `method` · L575
- [ ] <a id="scipy-interpolate-_fitpack2-py-l610-univariatespline-from-tck"></a>[`UnivariateSpline._from_tck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L610) · `method` · L610
- [ ] <a id="scipy-interpolate-_fitpack2-py-l621-univariatespline-reset-class"></a>[`UnivariateSpline._reset_class`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L621) · `method` · L621
- [ ] <a id="scipy-interpolate-_fitpack2-py-l645-univariatespline-set-class"></a>[`UnivariateSpline._set_class`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L645) · `method` · L645
- [ ] <a id="scipy-interpolate-_fitpack2-py-l654-univariatespline-reset-nest"></a>[`UnivariateSpline._reset_nest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L654) · `method` · L654
- [ ] <a id="scipy-interpolate-_fitpack2-py-l683-univariatespline-set-smoothing-factor"></a>[`UnivariateSpline.set_smoothing_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L683) · `method` · L683
- [ ] <a id="scipy-interpolate-_fitpack2-py-l720-univariatespline-call"></a>[`UnivariateSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L720) · `method` · L720
- [ ] <a id="scipy-interpolate-_fitpack2-py-l759-univariatespline-get-knots"></a>[`UnivariateSpline.get_knots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L759) · `method` · L759
- [ ] <a id="scipy-interpolate-_fitpack2-py-l768-univariatespline-get-coeffs"></a>[`UnivariateSpline.get_coeffs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L768) · `method` · L768
- [ ] <a id="scipy-interpolate-_fitpack2-py-l774-univariatespline-get-residual"></a>[`UnivariateSpline.get_residual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L774) · `method` · L774
- [ ] <a id="scipy-interpolate-_fitpack2-py-l784-univariatespline-integral"></a>[`UnivariateSpline.integral`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L784) · `method` · L784
- [ ] <a id="scipy-interpolate-_fitpack2-py-l823-univariatespline-derivatives"></a>[`UnivariateSpline.derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L823) · `method` · L823
- [ ] <a id="scipy-interpolate-_fitpack2-py-l849-univariatespline-roots"></a>[`UnivariateSpline.roots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L849) · `method` · L849
- [ ] <a id="scipy-interpolate-_fitpack2-py-l899-univariatespline-derivative"></a>[`UnivariateSpline.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L899) · `method` · L899
- [ ] <a id="scipy-interpolate-_fitpack2-py-l949-univariatespline-antiderivative"></a>[`UnivariateSpline.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L949) · `method` · L949
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1006-interpolatedunivariatespline"></a>[`InterpolatedUnivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1006) · `class` · L1006
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1098-interpolatedunivariatespline-init"></a>[`InterpolatedUnivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1098) · `method` · L1098
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1128-lsqunivariatespline"></a>[`LSQUnivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1128) · `class` · L1128
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1246-lsqunivariatespline-init"></a>[`LSQUnivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1246) · `method` · L1246
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1277-bivariatesplinebase"></a>[`_BivariateSplineBase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1277) · `class` · L1277
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1295-bivariatesplinebase-from-tck"></a>[`_BivariateSplineBase._from_tck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1295) · `method` · L1295
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1305-bivariatesplinebase-get-residual"></a>[`_BivariateSplineBase.get_residual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1305) · `method` · L1305
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1319-bivariatesplinebase-get-knots"></a>[`_BivariateSplineBase.get_knots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1319) · `method` · L1319
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1332-bivariatesplinebase-get-coeffs"></a>[`_BivariateSplineBase.get_coeffs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1332) · `method` · L1332
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1342-bivariatesplinebase-call"></a>[`_BivariateSplineBase.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1342) · `method` · L1342
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1470-bivariatesplinebase-partial-derivative"></a>[`_BivariateSplineBase.partial_derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1470) · `method` · L1470
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1563-bivariatespline"></a>[`BivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1563) · `class` · L1563
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1598-bivariatespline-ev"></a>[`BivariateSpline.ev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1598) · `method` · L1598
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1665-bivariatespline-integral"></a>[`BivariateSpline.integral`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1665) · `method` · L1665
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1687-bivariatespline-validate-input"></a>[`BivariateSpline._validate_input`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1687) · `method` · L1687
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1706-derivedbivariatespline"></a>[`_DerivedBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1706) · `class` · L1706
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1726-derivedbivariatespline-fp"></a>[`_DerivedBivariateSpline.fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1726) · `method` · L1726
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1729-derivedbivariatespline-get-residual"></a>[`_DerivedBivariateSpline.get_residual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1729) · `method` · L1729
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1734-smoothbivariatespline"></a>[`SmoothBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1734) · `class` · L1734
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1803-smoothbivariatespline-init"></a>[`SmoothBivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1803) · `method` · L1803
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1830-lsqbivariatespline"></a>[`LSQBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1830) · `class` · L1830
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1885-lsqbivariatespline-init"></a>[`LSQBivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1885) · `method` · L1885
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1936-rectbivariatespline"></a>[`RectBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1936) · `class` · L1936
- [ ] <a id="scipy-interpolate-_fitpack2-py-l1995-rectbivariatespline-init"></a>[`RectBivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1995) · `method` · L1995
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2052-spherebivariatespline"></a>[`SphereBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2052) · `class` · L2052
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2073-spherebivariatespline-call"></a>[`SphereBivariateSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2073) · `method` · L2073
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2155-spherebivariatespline-ev"></a>[`SphereBivariateSpline.ev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2155) · `method` · L2155
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2225-smoothspherebivariatespline"></a>[`SmoothSphereBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2225) · `class` · L2225
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2325-smoothspherebivariatespline-init"></a>[`SmoothSphereBivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2325) · `method` · L2325
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2352-smoothspherebivariatespline-call"></a>[`SmoothSphereBivariateSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2352) · `method` · L2352
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2365-lsqspherebivariatespline"></a>[`LSQSphereBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2365) · `class` · L2365
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2473-lsqspherebivariatespline-init"></a>[`LSQSphereBivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2473) · `method` · L2473
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2506-lsqspherebivariatespline-call"></a>[`LSQSphereBivariateSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2506) · `method` · L2506
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2548-rectspherebivariatespline"></a>[`RectSphereBivariateSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2548) · `class` · L2548
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2698-rectspherebivariatespline-init"></a>[`RectSphereBivariateSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2698) · `method` · L2698
- [ ] <a id="scipy-interpolate-_fitpack2-py-l2792-rectspherebivariatespline-call"></a>[`RectSphereBivariateSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2792) · `method` · L2792

<a id="file-scipy-interpolate-_fitpack_impl-py"></a>

## [`scipy/interpolate/_fitpack_impl.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py)

- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l38-int-overflow"></a>[`_int_overflow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L38) · `function` · L38
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l104-splprep"></a>[`splprep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L104) · `function` · L104
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l215-splrep"></a>[`splrep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L215) · `function` · L215
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l304-splev"></a>[`splev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L304) · `function` · L304
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l313-splev-lambda-25"></a>[`splev.<lambda:25>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L313) · `lambda` · L313
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l339-splint"></a>[`splint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L339) · `function` · L339
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l348-splint-lambda-25"></a>[`splint.<lambda:25>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L348) · `lambda` · L348
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l358-sproot"></a>[`sproot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L358) · `function` · L358
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l369-sproot-lambda-25"></a>[`sproot.<lambda:25>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L369) · `lambda` · L369
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l387-spalde"></a>[`spalde`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L387) · `function` · L387
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l396-spalde-lambda-25"></a>[`spalde.<lambda:25>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L396) · `lambda` · L396
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l401-spalde-lambda-29"></a>[`spalde.<lambda:29>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L401) · `lambda` · L401
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l418-bisplrep"></a>[`bisplrep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L418) · `function` · L418
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l626-bisplev"></a>[`bisplev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L626) · `function` · L626
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l710-dblint"></a>[`dblint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L710) · `function` · L710
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l733-insert"></a>[`insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L733) · `function` · L733
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l756-splder"></a>[`splder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L756) · `function` · L756
- [ ] <a id="scipy-interpolate-_fitpack_impl-py-l797-splantider"></a>[`splantider`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L797) · `function` · L797

<a id="file-scipy-interpolate-_fitpack_py-py"></a>

## [`scipy/interpolate/_fitpack_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py)

- [ ] <a id="scipy-interpolate-_fitpack_py-py-l15-splprep"></a>[`splprep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L15) · `function` · L15
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l165-splrep"></a>[`splrep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L165) · `function` · L165
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l310-splev"></a>[`splev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L310) · `function` · L310
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l401-splint"></a>[`splint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L401) · `function` · L401
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l472-sproot"></a>[`sproot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L472) · `function` · L472
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l568-spalde"></a>[`spalde`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L568) · `function` · L568
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l667-insert"></a>[`insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L667) · `function` · L667
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l769-splder"></a>[`splder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L769) · `function` · L769
- [ ] <a id="scipy-interpolate-_fitpack_py-py-l837-splantider"></a>[`splantider`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L837) · `function` · L837

<a id="file-scipy-interpolate-_fitpack_repro-py"></a>

## [`scipy/interpolate/_fitpack_repro.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py)

- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l45-get-residuals"></a>[`_get_residuals`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L45) · `function` · L45
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l62-validate-bc-type"></a>[`_validate_bc_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L62) · `function` · L62
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l74-add-knot"></a>[`add_knot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L74) · `function` · L74
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l98-validate-inputs"></a>[`_validate_inputs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L98) · `function` · L98
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l162-generate-knots"></a>[`generate_knots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L162) · `function` · L162
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l274-generate-knots-impl"></a>[`_generate_knots_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L274) · `function` · L274
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l431-prodd"></a>[`prodd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L431) · `function` · L431
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l439-disc"></a>[`disc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L439) · `function` · L439
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l512-f"></a>[`F`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L512) · `class` · L512
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l537-f-init"></a>[`F.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L537) · `method` · L537
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l586-f-call"></a>[`F.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L586) · `method` · L586
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l610-fperiodic"></a>[`Fperiodic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L610) · `class` · L610
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l680-fperiodic-init"></a>[`Fperiodic.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L680) · `method` · L680
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l736-fperiodic-call"></a>[`Fperiodic.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L736) · `method` · L736
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l779-fprati"></a>[`fprati`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L779) · `function` · L779
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l798-bunch"></a>[`Bunch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L798) · `class` · L798
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l799-bunch-init"></a>[`Bunch.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L799) · `method` · L799
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l825-root-rati"></a>[`root_rati`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L825) · `function` · L825
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l917-make-splrep-impl"></a>[`_make_splrep_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L917) · `function` · L917
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l1012-make-splrep"></a>[`make_splrep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L1012) · `function` · L1012
- [ ] <a id="scipy-interpolate-_fitpack_repro-py-l1166-make-splprep"></a>[`make_splprep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L1166) · `function` · L1166

<a id="file-scipy-interpolate-_interpnd-pyx"></a>

## [`scipy/interpolate/_interpnd.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx)

- [ ] <a id="scipy-interpolate-_interpnd-pyx-l51-ndinterpolatorbase"></a>[`NDInterpolatorBase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L51) · `class` · L51
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l62-ndinterpolatorbase-init"></a>[`NDInterpolatorBase.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L62) · `cython` · L62
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l104-ndinterpolatorbase-calculate-triangulation"></a>[`NDInterpolatorBase._calculate_triangulation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L104) · `cython` · L104
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l107-ndinterpolatorbase-set-values"></a>[`NDInterpolatorBase._set_values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L107) · `cython` · L107
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l134-ndinterpolatorbase-check-call-shape"></a>[`NDInterpolatorBase._check_call_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L134) · `cython` · L134
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l140-ndinterpolatorbase-scale-x"></a>[`NDInterpolatorBase._scale_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L140) · `cython` · L140
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l146-ndinterpolatorbase-preprocess-xi"></a>[`NDInterpolatorBase._preprocess_xi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L146) · `cython` · L146
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l154-ndinterpolatorbase-call"></a>[`NDInterpolatorBase.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L154) · `cython` · L154
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l194-ndim-coords-from-arrays"></a>[`_ndim_coords_from_arrays`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L194) · `cython` · L194
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l223-check-init-shape"></a>[`_check_init_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L223) · `cython` · L223
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l243-linearndinterpolator"></a>[`LinearNDInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L243) · `class` · L243
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l318-linearndinterpolator-init"></a>[`LinearNDInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L318) · `cython` · L318
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l322-linearndinterpolator-calculate-triangulation"></a>[`LinearNDInterpolator._calculate_triangulation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L322) · `cython` · L322
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l325-linearndinterpolator-evaluate-double"></a>[`LinearNDInterpolator._evaluate_double`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L325) · `cython` · L325
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l328-linearndinterpolator-evaluate-complex"></a>[`LinearNDInterpolator._evaluate_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L328) · `cython` · L328
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l331-linearndinterpolator-do-evaluate"></a>[`LinearNDInterpolator._do_evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L331) · `cython` · L331
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l390-gradientestimationwarning"></a>[`GradientEstimationWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L390) · `class` · L390
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l393-estimate-gradients-2d-global"></a>[`_estimate_gradients_2d_global`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L393) · `cython` · L393
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l568-estimate-gradients-2d-global"></a>[`estimate_gradients_2d_global`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L568) · `cython` · L568
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l626-clough-tocher-2d-single"></a>[`_clough_tocher_2d_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L626) · `cython` · L626
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l841-cloughtocher2dinterpolator"></a>[`CloughTocher2DInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L841) · `class` · L841
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l938-cloughtocher2dinterpolator-init"></a>[`CloughTocher2DInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L938) · `cython` · L938
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l946-cloughtocher2dinterpolator-set-values"></a>[`CloughTocher2DInterpolator._set_values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L946) · `cython` · L946
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l960-cloughtocher2dinterpolator-calculate-triangulation"></a>[`CloughTocher2DInterpolator._calculate_triangulation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L960) · `cython` · L960
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l963-cloughtocher2dinterpolator-evaluate-double"></a>[`CloughTocher2DInterpolator._evaluate_double`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L963) · `cython` · L963
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l966-cloughtocher2dinterpolator-evaluate-complex"></a>[`CloughTocher2DInterpolator._evaluate_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L966) · `cython` · L966
- [ ] <a id="scipy-interpolate-_interpnd-pyx-l969-cloughtocher2dinterpolator-do-evaluate"></a>[`CloughTocher2DInterpolator._do_evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd.pyx#L969) · `cython` · L969

<a id="file-scipy-interpolate-_interpnd_info-py"></a>

## [`scipy/interpolate/_interpnd_info.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd_info.py)

- [ ] <a id="scipy-interpolate-_interpnd_info-py-l9-estimate-gradients-2d-global"></a>[`_estimate_gradients_2d_global`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpnd_info.py#L9) · `function` · L9

<a id="file-scipy-interpolate-_interpolate-py"></a>

## [`scipy/interpolate/_interpolate.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py)

- [ ] <a id="scipy-interpolate-_interpolate-py-l27-lagrange"></a>[`lagrange`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L27) · `function` · L27
- [ ] <a id="scipy-interpolate-_interpolate-py-l140-interp2d"></a>[`interp2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L140) · `class` · L140
- [ ] <a id="scipy-interpolate-_interpolate-py-l161-interp2d-init"></a>[`interp2d.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L161) · `method` · L161
- [ ] <a id="scipy-interpolate-_interpolate-py-l166-check-broadcast-up-to"></a>[`_check_broadcast_up_to`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L166) · `function` · L166
- [ ] <a id="scipy-interpolate-_interpolate-py-l182-do-extrapolate"></a>[`_do_extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L182) · `function` · L182
- [ ] <a id="scipy-interpolate-_interpolate-py-l189-interp1d"></a>[`interp1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L189) · `class` · L189
- [ ] <a id="scipy-interpolate-_interpolate-py-l298-interp1d-init"></a>[`interp1d.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L298) · `method` · L298
- [ ] <a id="scipy-interpolate-_interpolate-py-l445-interp1d-fill-value"></a>[`interp1d.fill_value`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L445) · `method` · L445
- [ ] <a id="scipy-interpolate-_interpolate-py-l451-interp1d-fill-value"></a>[`interp1d.fill_value`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L451) · `method` · L451
- [ ] <a id="scipy-interpolate-_interpolate-py-l481-interp1d-check-and-update-bounds-error-for-extrapolation"></a>[`interp1d._check_and_update_bounds_error_for_extrapolation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L481) · `method` · L481
- [ ] <a id="scipy-interpolate-_interpolate-py-l487-interp1d-call-linear-np"></a>[`interp1d._call_linear_np`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L487) · `method` · L487
- [ ] <a id="scipy-interpolate-_interpolate-py-l491-interp1d-call-linear"></a>[`interp1d._call_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L491) · `method` · L491
- [ ] <a id="scipy-interpolate-_interpolate-py-l520-interp1d-call-nearest"></a>[`interp1d._call_nearest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L520) · `method` · L520
- [ ] <a id="scipy-interpolate-_interpolate-py-l537-interp1d-call-previousnext"></a>[`interp1d._call_previousnext`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L537) · `method` · L537
- [ ] <a id="scipy-interpolate-_interpolate-py-l552-interp1d-call-spline"></a>[`interp1d._call_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L552) · `method` · L552
- [ ] <a id="scipy-interpolate-_interpolate-py-l555-interp1d-call-nan-spline"></a>[`interp1d._call_nan_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L555) · `method` · L555
- [ ] <a id="scipy-interpolate-_interpolate-py-l561-interp1d-evaluate"></a>[`interp1d._evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L561) · `method` · L561
- [ ] <a id="scipy-interpolate-_interpolate-py-l576-interp1d-check-bounds"></a>[`interp1d._check_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L576) · `method` · L576
- [ ] <a id="scipy-interpolate-_interpolate-py-l609-ppolybase"></a>[`_PPolyBase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L609) · `class` · L609
- [ ] <a id="scipy-interpolate-_interpolate-py-l616-ppolybase-init"></a>[`_PPolyBase.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L616) · `method` · L616
- [ ] <a id="scipy-interpolate-_interpolate-py-l661-ppolybase-get-dtype"></a>[`_PPolyBase._get_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L661) · `method` · L661
- [ ] <a id="scipy-interpolate-_interpolate-py-l669-ppolybase-construct-fast"></a>[`_PPolyBase.construct_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L669) · `method` · L669
- [ ] <a id="scipy-interpolate-_interpolate-py-l679-ppolybase-ensure-c-contiguous"></a>[`_PPolyBase._ensure_c_contiguous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L679) · `method` · L679
- [ ] <a id="scipy-interpolate-_interpolate-py-l689-ppolybase-extend"></a>[`_PPolyBase.extend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L689) · `method` · L689
- [ ] <a id="scipy-interpolate-_interpolate-py-l753-ppolybase-call"></a>[`_PPolyBase.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L753) · `method` · L753
- [ ] <a id="scipy-interpolate-_interpolate-py-l778-ppoly"></a>[`_PPoly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L778) · `class` · L778
- [ ] <a id="scipy-interpolate-_interpolate-py-l781-ppoly-evaluate"></a>[`_PPoly._evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L781) · `method` · L781
- [ ] <a id="scipy-interpolate-_interpolate-py-l785-ppoly-derivative"></a>[`_PPoly.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L785) · `method` · L785
- [ ] <a id="scipy-interpolate-_interpolate-py-l806-ppoly-antiderivative"></a>[`_PPoly.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L806) · `method` · L806
- [ ] <a id="scipy-interpolate-_interpolate-py-l860-ppoly-integrate"></a>[`_PPoly.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L860) · `method` · L860
- [ ] <a id="scipy-interpolate-_interpolate-py-l922-ppoly-solve"></a>[`_PPoly.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L922) · `method` · L922
- [ ] <a id="scipy-interpolate-_interpolate-py-l948-ppoly-roots"></a>[`_PPoly.roots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L948) · `method` · L948
- [ ] <a id="scipy-interpolate-_interpolate-py-l952-ppoly-from-spline"></a>[`_PPoly.from_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L952) · `method` · L952
- [ ] <a id="scipy-interpolate-_interpolate-py-l963-ppoly-from-bernstein-basis"></a>[`_PPoly.from_bernstein_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L963) · `method` · L963
- [ ] <a id="scipy-interpolate-_interpolate-py-l982-bpoly"></a>[`_BPoly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L982) · `class` · L982
- [ ] <a id="scipy-interpolate-_interpolate-py-l985-bpoly-evaluate"></a>[`_BPoly._evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L985) · `method` · L985
- [ ] <a id="scipy-interpolate-_interpolate-py-l990-bpoly-derivative"></a>[`_BPoly.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L990) · `method` · L990
- [ ] <a id="scipy-interpolate-_interpolate-py-l1027-bpoly-antiderivative"></a>[`_BPoly.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1027) · `method` · L1027
- [ ] <a id="scipy-interpolate-_interpolate-py-l1061-bpoly-integrate"></a>[`_BPoly.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1061) · `method` · L1061
- [ ] <a id="scipy-interpolate-_interpolate-py-l1105-bpoly-extend"></a>[`_BPoly.extend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1105) · `method` · L1105
- [ ] <a id="scipy-interpolate-_interpolate-py-l1113-bpoly-from-power-basis"></a>[`_BPoly.from_power_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1113) · `method` · L1113
- [ ] <a id="scipy-interpolate-_interpolate-py-l1131-bpoly-from-derivatives"></a>[`_BPoly.from_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1131) · `method` · L1131
- [ ] <a id="scipy-interpolate-_interpolate-py-l1190-bpoly-construct-from-derivatives"></a>[`_BPoly._construct_from_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1190) · `method` · L1190
- [ ] <a id="scipy-interpolate-_interpolate-py-l1225-bpoly-raise-degree"></a>[`_BPoly._raise_degree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1225) · `method` · L1225
- [ ] <a id="scipy-interpolate-_interpolate-py-l1240-get-xp-ppoly-cls"></a>[`_get_xp_ppoly_cls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1240) · `function` · L1240
- [ ] <a id="scipy-interpolate-_interpolate-py-l1267-get-xp-bpoly-cls"></a>[`_get_xp_bpoly_cls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1267) · `function` · L1267
- [ ] <a id="scipy-interpolate-_interpolate-py-l1336-ppoly"></a>[`PPoly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1336) · `class` · L1336
- [ ] <a id="scipy-interpolate-_interpolate-py-l1399-ppoly-init"></a>[`PPoly.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1399) · `method` · L1399
- [ ] <a id="scipy-interpolate-_interpolate-py-l1408-ppoly-getstate"></a>[`PPoly.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1408) · `method` · L1408
- [ ] <a id="scipy-interpolate-_interpolate-py-l1414-ppoly-setstate"></a>[`PPoly.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1414) · `method` · L1414
- [ ] <a id="scipy-interpolate-_interpolate-py-l1421-ppoly-construct-from-xp"></a>[`PPoly._construct_from_xp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1421) · `method` · L1421
- [ ] <a id="scipy-interpolate-_interpolate-py-l1429-ppoly-construct-fast"></a>[`PPoly.construct_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1429) · `method` · L1429
- [ ] <a id="scipy-interpolate-_interpolate-py-l1449-ppoly-c"></a>[`PPoly.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1449) · `method` · L1449
- [ ] <a id="scipy-interpolate-_interpolate-py-l1453-ppoly-c"></a>[`PPoly.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1453) · `method` · L1453
- [ ] <a id="scipy-interpolate-_interpolate-py-l1459-ppoly-x"></a>[`PPoly.x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1459) · `method` · L1459
- [ ] <a id="scipy-interpolate-_interpolate-py-l1463-ppoly-x"></a>[`PPoly.x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1463) · `method` · L1463
- [ ] <a id="scipy-interpolate-_interpolate-py-l1469-ppoly-extrapolate"></a>[`PPoly.extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1469) · `method` · L1469
- [ ] <a id="scipy-interpolate-_interpolate-py-l1473-ppoly-extrapolate"></a>[`PPoly.extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1473) · `method` · L1473
- [ ] <a id="scipy-interpolate-_interpolate-py-l1477-ppoly-axis"></a>[`PPoly.axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1477) · `method` · L1477
- [ ] <a id="scipy-interpolate-_interpolate-py-l1481-ppoly-axis"></a>[`PPoly.axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1481) · `method` · L1481
- [ ] <a id="scipy-interpolate-_interpolate-py-l1484-ppoly-extend"></a>[`PPoly.extend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1484) · `method` · L1484
- [ ] <a id="scipy-interpolate-_interpolate-py-l1508-ppoly-call"></a>[`PPoly.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1508) · `method` · L1508
- [ ] <a id="scipy-interpolate-_interpolate-py-l1544-ppoly-derivative"></a>[`PPoly.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1544) · `method` · L1544
- [ ] <a id="scipy-interpolate-_interpolate-py-l1573-ppoly-antiderivative"></a>[`PPoly.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1573) · `method` · L1573
- [ ] <a id="scipy-interpolate-_interpolate-py-l1608-ppoly-integrate"></a>[`PPoly.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1608) · `method` · L1608
- [ ] <a id="scipy-interpolate-_interpolate-py-l1633-ppoly-solve"></a>[`PPoly.solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1633) · `method` · L1633
- [ ] <a id="scipy-interpolate-_interpolate-py-l1688-ppoly-roots"></a>[`PPoly.roots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1688) · `method` · L1688
- [ ] <a id="scipy-interpolate-_interpolate-py-l1718-ppoly-from-spline"></a>[`PPoly.from_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1718) · `method` · L1718
- [ ] <a id="scipy-interpolate-_interpolate-py-l1798-ppoly-from-bernstein-basis"></a>[`PPoly.from_bernstein_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1798) · `method` · L1798
- [ ] <a id="scipy-interpolate-_interpolate-py-l1842-bpoly"></a>[`BPoly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1842) · `class` · L1842
- [ ] <a id="scipy-interpolate-_interpolate-py-l1933-bpoly-init"></a>[`BPoly.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1933) · `method` · L1933
- [ ] <a id="scipy-interpolate-_interpolate-py-l1942-bpoly-getstate"></a>[`BPoly.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1942) · `method` · L1942
- [ ] <a id="scipy-interpolate-_interpolate-py-l1948-bpoly-setstate"></a>[`BPoly.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1948) · `method` · L1948
- [ ] <a id="scipy-interpolate-_interpolate-py-l1955-bpoly-construct-from-xp"></a>[`BPoly._construct_from_xp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1955) · `method` · L1955
- [ ] <a id="scipy-interpolate-_interpolate-py-l1963-bpoly-construct-fast"></a>[`BPoly.construct_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1963) · `method` · L1963
- [ ] <a id="scipy-interpolate-_interpolate-py-l1983-bpoly-c"></a>[`BPoly.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1983) · `method` · L1983
- [ ] <a id="scipy-interpolate-_interpolate-py-l1987-bpoly-c"></a>[`BPoly.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1987) · `method` · L1987
- [ ] <a id="scipy-interpolate-_interpolate-py-l1993-bpoly-x"></a>[`BPoly.x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1993) · `method` · L1993
- [ ] <a id="scipy-interpolate-_interpolate-py-l1997-bpoly-x"></a>[`BPoly.x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1997) · `method` · L1997
- [ ] <a id="scipy-interpolate-_interpolate-py-l2003-bpoly-extrapolate"></a>[`BPoly.extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2003) · `method` · L2003
- [ ] <a id="scipy-interpolate-_interpolate-py-l2007-bpoly-extrapolate"></a>[`BPoly.extrapolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2007) · `method` · L2007
- [ ] <a id="scipy-interpolate-_interpolate-py-l2011-bpoly-axis"></a>[`BPoly.axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2011) · `method` · L2011
- [ ] <a id="scipy-interpolate-_interpolate-py-l2015-bpoly-axis"></a>[`BPoly.axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2015) · `method` · L2015
- [ ] <a id="scipy-interpolate-_interpolate-py-l2018-bpoly-extend"></a>[`BPoly.extend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2018) · `method` · L2018
- [ ] <a id="scipy-interpolate-_interpolate-py-l2042-bpoly-call"></a>[`BPoly.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2042) · `method` · L2042
- [ ] <a id="scipy-interpolate-_interpolate-py-l2078-bpoly-derivative"></a>[`BPoly.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2078) · `method` · L2078
- [ ] <a id="scipy-interpolate-_interpolate-py-l2100-bpoly-antiderivative"></a>[`BPoly.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2100) · `method` · L2100
- [ ] <a id="scipy-interpolate-_interpolate-py-l2128-bpoly-integrate"></a>[`BPoly.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2128) · `method` · L2128
- [ ] <a id="scipy-interpolate-_interpolate-py-l2154-bpoly-from-power-basis"></a>[`BPoly.from_power_basis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2154) · `method` · L2154
- [ ] <a id="scipy-interpolate-_interpolate-py-l2177-bpoly-from-derivatives"></a>[`BPoly.from_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2177) · `method` · L2177
- [ ] <a id="scipy-interpolate-_interpolate-py-l2263-bpoly-construct-from-derivatives"></a>[`BPoly._construct_from_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2263) · `method` · L2263
- [ ] <a id="scipy-interpolate-_interpolate-py-l2323-bpoly-raise-degree"></a>[`BPoly._raise_degree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2323) · `method` · L2323
- [ ] <a id="scipy-interpolate-_interpolate-py-l2354-ndppoly"></a>[`NdPPoly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2354) · `class` · L2354
- [ ] <a id="scipy-interpolate-_interpolate-py-l2420-ndppoly-init"></a>[`NdPPoly.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2420) · `method` · L2420
- [ ] <a id="scipy-interpolate-_interpolate-py-l2443-ndppoly-construct-fast"></a>[`NdPPoly.construct_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2443) · `method` · L2443
- [ ] <a id="scipy-interpolate-_interpolate-py-l2461-ndppoly-get-dtype"></a>[`NdPPoly._get_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2461) · `method` · L2461
- [ ] <a id="scipy-interpolate-_interpolate-py-l2468-ndppoly-ensure-c-contiguous"></a>[`NdPPoly._ensure_c_contiguous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2468) · `method` · L2468
- [ ] <a id="scipy-interpolate-_interpolate-py-l2474-ndppoly-call"></a>[`NdPPoly.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2474) · `method` · L2474
- [ ] <a id="scipy-interpolate-_interpolate-py-l2539-ndppoly-derivative-inplace"></a>[`NdPPoly._derivative_inplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2539) · `method` · L2539
- [ ] <a id="scipy-interpolate-_interpolate-py-l2573-ndppoly-antiderivative-inplace"></a>[`NdPPoly._antiderivative_inplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2573) · `method` · L2573
- [ ] <a id="scipy-interpolate-_interpolate-py-l2613-ndppoly-derivative"></a>[`NdPPoly.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2613) · `method` · L2613
- [ ] <a id="scipy-interpolate-_interpolate-py-l2646-ndppoly-antiderivative"></a>[`NdPPoly.antiderivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2646) · `method` · L2646
- [ ] <a id="scipy-interpolate-_interpolate-py-l2680-ndppoly-integrate-1d"></a>[`NdPPoly.integrate_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2680) · `method` · L2680
- [ ] <a id="scipy-interpolate-_interpolate-py-l2741-ndppoly-integrate"></a>[`NdPPoly.integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L2741) · `method` · L2741

<a id="file-scipy-interpolate-_ndbspline-py"></a>

## [`scipy/interpolate/_ndbspline.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py)

- [ ] <a id="scipy-interpolate-_ndbspline-py-l20-get-dtype"></a>[`_get_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L20) · `function` · L20
- [ ] <a id="scipy-interpolate-_ndbspline-py-l35-ndbspline"></a>[`NdBSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L35) · `class` · L35
- [ ] <a id="scipy-interpolate-_ndbspline-py-l91-ndbspline-init"></a>[`NdBSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L91) · `method` · L91
- [ ] <a id="scipy-interpolate-_ndbspline-py-l122-ndbspline-k"></a>[`NdBSpline.k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L122) · `method` · L122
- [ ] <a id="scipy-interpolate-_ndbspline-py-l126-ndbspline-t"></a>[`NdBSpline.t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L126) · `method` · L126
- [ ] <a id="scipy-interpolate-_ndbspline-py-l133-ndbspline-c"></a>[`NdBSpline.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L133) · `method` · L133
- [ ] <a id="scipy-interpolate-_ndbspline-py-l136-ndbspline-call"></a>[`NdBSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L136) · `method` · L136
- [ ] <a id="scipy-interpolate-_ndbspline-py-l217-ndbspline-design-matrix"></a>[`NdBSpline.design_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L217) · `method` · L217
- [ ] <a id="scipy-interpolate-_ndbspline-py-l267-ndbspline-bspline-derivative-along-axis"></a>[`NdBSpline._bspline_derivative_along_axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L267) · `method` · L267
- [ ] <a id="scipy-interpolate-_ndbspline-py-l297-ndbspline-derivative"></a>[`NdBSpline.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L297) · `method` · L297
- [ ] <a id="scipy-interpolate-_ndbspline-py-l343-preprocess-inputs"></a>[`_preprocess_inputs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L343) · `function` · L343
- [ ] <a id="scipy-interpolate-_ndbspline-py-l420-iter-solve"></a>[`_iter_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L420) · `function` · L420
- [ ] <a id="scipy-interpolate-_ndbspline-py-l444-make-ndbspl"></a>[`make_ndbspl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L444) · `function` · L444

<a id="file-scipy-interpolate-_ndgriddata-py"></a>

## [`scipy/interpolate/_ndgriddata.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndgriddata.py)

- [ ] <a id="scipy-interpolate-_ndgriddata-py-l20-nearestndinterpolator"></a>[`NearestNDInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndgriddata.py#L20) · `class` · L20
- [ ] <a id="scipy-interpolate-_ndgriddata-py-l88-nearestndinterpolator-init"></a>[`NearestNDInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndgriddata.py#L88) · `method` · L88
- [ ] <a id="scipy-interpolate-_ndgriddata-py-l97-nearestndinterpolator-call"></a>[`NearestNDInterpolator.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndgriddata.py#L97) · `method` · L97
- [ ] <a id="scipy-interpolate-_ndgriddata-py-l170-griddata"></a>[`griddata`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndgriddata.py#L170) · `function` · L170

<a id="file-scipy-interpolate-_pade-py"></a>

## [`scipy/interpolate/_pade.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_pade.py)

- [ ] <a id="scipy-interpolate-_pade-py-l11-pade"></a>[`pade`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_pade.py#L11) · `function` · L11

<a id="file-scipy-interpolate-_poly_common-pxi"></a>

## [`scipy/interpolate/_poly_common.pxi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_poly_common.pxi)

- [ ] <a id="scipy-interpolate-_poly_common-pxi-l10-find-interval-ascending"></a>[`find_interval_ascending`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_poly_common.pxi#L10) · `cython` · L10

<a id="file-scipy-interpolate-_polyint-py"></a>

## [`scipy/interpolate/_polyint.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py)

- [ ] <a id="scipy-interpolate-_polyint-py-l17-isscalar"></a>[`_isscalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L17) · `function` · L17
- [ ] <a id="scipy-interpolate-_polyint-py-l22-interpolator1d"></a>[`_Interpolator1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L22) · `class` · L22
- [ ] <a id="scipy-interpolate-_polyint-py-l59-interpolator1d-init"></a>[`_Interpolator1D.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L59) · `method` · L59
- [ ] <a id="scipy-interpolate-_polyint-py-l66-interpolator1d-call"></a>[`_Interpolator1D.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L66) · `method` · L66
- [ ] <a id="scipy-interpolate-_polyint-py-l91-interpolator1d-evaluate"></a>[`_Interpolator1D._evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L91) · `method` · L91
- [ ] <a id="scipy-interpolate-_polyint-py-l97-interpolator1d-prepare-x"></a>[`_Interpolator1D._prepare_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L97) · `method` · L97
- [ ] <a id="scipy-interpolate-_polyint-py-l103-interpolator1d-finish-y"></a>[`_Interpolator1D._finish_y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L103) · `method` · L103
- [ ] <a id="scipy-interpolate-_polyint-py-l114-interpolator1d-reshape-yi"></a>[`_Interpolator1D._reshape_yi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L114) · `method` · L114
- [ ] <a id="scipy-interpolate-_polyint-py-l122-interpolator1d-set-yi"></a>[`_Interpolator1D._set_yi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L122) · `method` · L122
- [ ] <a id="scipy-interpolate-_polyint-py-l142-interpolator1d-set-dtype"></a>[`_Interpolator1D._set_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L142) · `method` · L142
- [ ] <a id="scipy-interpolate-_polyint-py-l151-interpolator1dwithderivatives"></a>[`_Interpolator1DWithDerivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L151) · `class` · L151
- [ ] <a id="scipy-interpolate-_polyint-py-l152-interpolator1dwithderivatives-derivatives"></a>[`_Interpolator1DWithDerivatives.derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L152) · `method` · L152
- [ ] <a id="scipy-interpolate-_polyint-py-l199-interpolator1dwithderivatives-derivative"></a>[`_Interpolator1DWithDerivatives.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L199) · `method` · L199
- [ ] <a id="scipy-interpolate-_polyint-py-l229-interpolator1dwithderivatives-evaluate-derivatives"></a>[`_Interpolator1DWithDerivatives._evaluate_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L229) · `method` · L229
- [ ] <a id="scipy-interpolate-_polyint-py-l251-kroghinterpolator"></a>[`KroghInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L251) · `class` · L251
- [ ] <a id="scipy-interpolate-_polyint-py-l326-kroghinterpolator-init"></a>[`KroghInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L326) · `method` · L326
- [ ] <a id="scipy-interpolate-_polyint-py-l357-kroghinterpolator-evaluate"></a>[`KroghInterpolator._evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L357) · `method` · L357
- [ ] <a id="scipy-interpolate-_polyint-py-l367-kroghinterpolator-evaluate-derivatives"></a>[`KroghInterpolator._evaluate_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L367) · `method` · L367
- [ ] <a id="scipy-interpolate-_polyint-py-l398-krogh-interpolate"></a>[`krogh_interpolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L398) · `function` · L398
- [ ] <a id="scipy-interpolate-_polyint-py-l465-approximate-taylor-polynomial"></a>[`approximate_taylor_polynomial`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L465) · `function` · L465
- [ ] <a id="scipy-interpolate-_polyint-py-l559-barycentricinterpolator"></a>[`BarycentricInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L559) · `class` · L559
- [ ] <a id="scipy-interpolate-_polyint-py-l731-barycentricinterpolator-init"></a>[`BarycentricInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L731) · `method` · L731
- [ ] <a id="scipy-interpolate-_polyint-py-l769-barycentricinterpolator-set-yi"></a>[`BarycentricInterpolator.set_yi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L769) · `method` · L769
- [ ] <a id="scipy-interpolate-_polyint-py-l794-barycentricinterpolator-add-xi"></a>[`BarycentricInterpolator.add_xi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L794) · `method` · L794
- [ ] <a id="scipy-interpolate-_polyint-py-l845-barycentricinterpolator-call"></a>[`BarycentricInterpolator.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L845) · `method` · L845
- [ ] <a id="scipy-interpolate-_polyint-py-l867-barycentricinterpolator-evaluate"></a>[`BarycentricInterpolator._evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L867) · `method` · L867
- [ ] <a id="scipy-interpolate-_polyint-py-l886-barycentricinterpolator-derivative"></a>[`BarycentricInterpolator.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L886) · `method` · L886
- [ ] <a id="scipy-interpolate-_polyint-py-l909-barycentricinterpolator-evaluate-derivatives"></a>[`BarycentricInterpolator._evaluate_derivatives`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L909) · `method` · L909
- [ ] <a id="scipy-interpolate-_polyint-py-l974-barycentric-interpolate"></a>[`barycentric_interpolate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L974) · `function` · L974

<a id="file-scipy-interpolate-_ppoly-pyx"></a>

## [`scipy/interpolate/_ppoly.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx)

- [ ] <a id="scipy-interpolate-_ppoly-pyx-l25-evaluate"></a>[`evaluate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L25) · `cython` · L25
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l102-evaluate-nd"></a>[`evaluate_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L102) · `cython` · L102
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l255-fix-continuity"></a>[`fix_continuity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L255) · `cython` · L255
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l317-integrate"></a>[`integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L317) · `cython` · L317
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l407-real-roots"></a>[`real_roots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L407) · `cython` · L407
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l560-find-interval-descending"></a>[`find_interval_descending`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L560) · `cython` · L560
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l648-evaluate-poly1"></a>[`evaluate_poly1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L648) · `cython` · L648
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l707-croots-poly1"></a>[`croots_poly1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L707) · `cython` · L707
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l870-croots-poly1"></a>[`_croots_poly1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L870) · `cython` · L870
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l931-evaluate-bpoly1"></a>[`evaluate_bpoly1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L931) · `cython` · L931
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l982-evaluate-bpoly1-deriv"></a>[`evaluate_bpoly1_deriv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L982) · `cython` · L982
- [ ] <a id="scipy-interpolate-_ppoly-pyx-l1043-evaluate-bernstein"></a>[`evaluate_bernstein`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ppoly.pyx#L1043) · `cython` · L1043

<a id="file-scipy-interpolate-_rbf-py"></a>

## [`scipy/interpolate/_rbf.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py)

- [ ] <a id="scipy-interpolate-_rbf-py-l57-rbf"></a>[`Rbf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L57) · `class` · L57
- [ ] <a id="scipy-interpolate-_rbf-py-l153-rbf-h-multiquadric"></a>[`Rbf._h_multiquadric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L153) · `method` · L153
- [ ] <a id="scipy-interpolate-_rbf-py-l156-rbf-h-inverse-multiquadric"></a>[`Rbf._h_inverse_multiquadric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L156) · `method` · L156
- [ ] <a id="scipy-interpolate-_rbf-py-l159-rbf-h-gaussian"></a>[`Rbf._h_gaussian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L159) · `method` · L159
- [ ] <a id="scipy-interpolate-_rbf-py-l162-rbf-h-linear"></a>[`Rbf._h_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L162) · `method` · L162
- [ ] <a id="scipy-interpolate-_rbf-py-l165-rbf-h-cubic"></a>[`Rbf._h_cubic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L165) · `method` · L165
- [ ] <a id="scipy-interpolate-_rbf-py-l168-rbf-h-quintic"></a>[`Rbf._h_quintic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L168) · `method` · L168
- [ ] <a id="scipy-interpolate-_rbf-py-l171-rbf-h-thin-plate"></a>[`Rbf._h_thin_plate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L171) · `method` · L171
- [ ] <a id="scipy-interpolate-_rbf-py-l175-rbf-init-function"></a>[`Rbf._init_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L175) · `method` · L175
- [ ] <a id="scipy-interpolate-_rbf-py-l220-rbf-init"></a>[`Rbf.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L220) · `method` · L220
- [ ] <a id="scipy-interpolate-_rbf-py-l273-rbf-a"></a>[`Rbf.A`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L273) · `method` · L273
- [ ] <a id="scipy-interpolate-_rbf-py-l279-rbf-call-norm"></a>[`Rbf._call_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L279) · `method` · L279
- [ ] <a id="scipy-interpolate-_rbf-py-l282-rbf-call"></a>[`Rbf.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L282) · `method` · L282

<a id="file-scipy-interpolate-_rbfinterp-py"></a>

## [`scipy/interpolate/_rbfinterp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py)

- [ ] <a id="scipy-interpolate-_rbfinterp-py-l51-get-backend"></a>[`_get_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L51) · `function` · L51
- [ ] <a id="scipy-interpolate-_rbfinterp-py-l69-rbfinterpolator"></a>[`RBFInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L69) · `class` · L69
- [ ] <a id="scipy-interpolate-_rbfinterp-py-l226-rbfinterpolator-init"></a>[`RBFInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L226) · `method` · L226
- [ ] <a id="scipy-interpolate-_rbfinterp-py-l351-rbfinterpolator-setstate"></a>[`RBFInterpolator.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L351) · `method` · L351
- [ ] <a id="scipy-interpolate-_rbfinterp-py-l363-rbfinterpolator-getstate"></a>[`RBFInterpolator.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L363) · `method` · L363
- [ ] <a id="scipy-interpolate-_rbfinterp-py-l375-rbfinterpolator-chunk-evaluator"></a>[`RBFInterpolator._chunk_evaluator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L375) · `method` · L375
- [ ] <a id="scipy-interpolate-_rbfinterp-py-l449-rbfinterpolator-call"></a>[`RBFInterpolator.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L449) · `method` · L449

<a id="file-scipy-interpolate-_rbfinterp_common-py"></a>

## [`scipy/interpolate/_rbfinterp_common.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_common.py)

- [ ] <a id="scipy-interpolate-_rbfinterp_common-py-l5-monomial-powers-impl"></a>[`_monomial_powers_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_common.py#L5) · `function` · L5

<a id="file-scipy-interpolate-_rbfinterp_np-py"></a>

## [`scipy/interpolate/_rbfinterp_np.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py)

- [ ] <a id="scipy-interpolate-_rbfinterp_np-py-l17-build-evaluation-coefficients"></a>[`_build_evaluation_coefficients`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py#L17) · `function` · L17
- [ ] <a id="scipy-interpolate-_rbfinterp_np-py-l24-polynomial-matrix"></a>[`polynomial_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py#L24) · `function` · L24
- [ ] <a id="scipy-interpolate-_rbfinterp_np-py-l28-monomial-powers"></a>[`_monomial_powers`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py#L28) · `function` · L28
- [ ] <a id="scipy-interpolate-_rbfinterp_np-py-l36-build-system"></a>[`_build_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py#L36) · `function` · L36
- [ ] <a id="scipy-interpolate-_rbfinterp_np-py-l40-build-and-solve-system"></a>[`_build_and_solve_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py#L40) · `function` · L40
- [ ] <a id="scipy-interpolate-_rbfinterp_np-py-l91-compute-interpolation"></a>[`compute_interpolation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_np.py#L91) · `function` · L91

<a id="file-scipy-interpolate-_rbfinterp_pythran-py"></a>

## [`scipy/interpolate/_rbfinterp_pythran.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py)

- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l4-linear"></a>[`linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L4) · `function` · L4
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l8-thin-plate-spline"></a>[`thin_plate_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L8) · `function` · L8
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l15-cubic"></a>[`cubic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L15) · `function` · L15
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l19-quintic"></a>[`quintic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L19) · `function` · L19
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l23-multiquadric"></a>[`multiquadric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L23) · `function` · L23
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l27-inverse-multiquadric"></a>[`inverse_multiquadric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L27) · `function` · L27
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l31-inverse-quadratic"></a>[`inverse_quadratic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L31) · `function` · L31
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l35-gaussian"></a>[`gaussian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L35) · `function` · L35
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l51-kernel-vector"></a>[`kernel_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L51) · `function` · L51
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l57-polynomial-vector"></a>[`polynomial_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L57) · `function` · L57
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l63-kernel-matrix"></a>[`kernel_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L63) · `function` · L63
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l71-polynomial-matrix"></a>[`polynomial_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L71) · `function` · L71
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l79-kernel-matrix"></a>[`_kernel_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L79) · `function` · L79
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l88-polynomial-matrix"></a>[`_polynomial_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L88) · `function` · L88
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l101-build-system"></a>[`_build_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L101) · `function` · L101
- [ ] <a id="scipy-interpolate-_rbfinterp_pythran-py-l174-build-evaluation-coefficients"></a>[`_build_evaluation_coefficients`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_pythran.py#L174) · `function` · L174

<a id="file-scipy-interpolate-_rbfinterp_xp-py"></a>

## [`scipy/interpolate/_rbfinterp_xp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py)

- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l32-monomial-powers"></a>[`_monomial_powers`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L32) · `function` · L32
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l40-build-and-solve-system"></a>[`_build_and_solve_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L40) · `function` · L40
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l94-linear"></a>[`linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L94) · `function` · L94
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l98-thin-plate-spline"></a>[`thin_plate_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L98) · `function` · L98
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l103-cubic"></a>[`cubic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L103) · `function` · L103
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l107-quintic"></a>[`quintic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L107) · `function` · L107
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l111-multiquadric"></a>[`multiquadric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L111) · `function` · L111
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l115-inverse-multiquadric"></a>[`inverse_multiquadric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L115) · `function` · L115
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l119-inverse-quadratic"></a>[`inverse_quadratic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L119) · `function` · L119
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l123-gaussian"></a>[`gaussian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L123) · `function` · L123
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l139-kernel-matrix"></a>[`kernel_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L139) · `function` · L139
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l146-polynomial-matrix"></a>[`polynomial_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L146) · `function` · L146
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l151-build-system"></a>[`_build_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L151) · `function` · L151
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l213-build-evaluation-coefficients"></a>[`_build_evaluation_coefficients`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L213) · `function` · L213
- [ ] <a id="scipy-interpolate-_rbfinterp_xp-py-l262-compute-interpolation"></a>[`compute_interpolation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp_xp.py#L262) · `function` · L262

<a id="file-scipy-interpolate-_regrid-py"></a>

## [`scipy/interpolate/_regrid.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py)

- [ ] <a id="scipy-interpolate-_regrid-py-l158-ndbspline-call-like-bivariate"></a>[`_ndbspline_call_like_bivariate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L158) · `function` · L158
- [ ] <a id="scipy-interpolate-_regrid-py-l232-return-ndbspline"></a>[`return_NdBSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L232) · `function` · L232
- [ ] <a id="scipy-interpolate-_regrid-py-l262-packedmatrix"></a>[`PackedMatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L262) · `class` · L262
- [ ] <a id="scipy-interpolate-_regrid-py-l271-packedmatrix-init"></a>[`PackedMatrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L271) · `method` · L271
- [ ] <a id="scipy-interpolate-_regrid-py-l277-packedmatrix-shape"></a>[`PackedMatrix.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L277) · `method` · L277
- [ ] <a id="scipy-interpolate-_regrid-py-l280-packedmatrix-todense"></a>[`PackedMatrix.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L280) · `method` · L280
- [ ] <a id="scipy-interpolate-_regrid-py-l288-packedmatrix-tocsr"></a>[`PackedMatrix.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L288) · `method` · L288
- [ ] <a id="scipy-interpolate-_regrid-py-l306-stack-augmented-fitpack"></a>[`_stack_augmented_fitpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L306) · `function` · L306
- [ ] <a id="scipy-interpolate-_regrid-py-l346-solve-2d-fitpack"></a>[`_solve_2d_fitpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L346) · `function` · L346
- [ ] <a id="scipy-interpolate-_regrid-py-l550-f"></a>[`F`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L550) · `class` · L550
- [ ] <a id="scipy-interpolate-_regrid-py-l585-f-init"></a>[`F.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L585) · `method` · L585
- [ ] <a id="scipy-interpolate-_regrid-py-l601-f-call"></a>[`F.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L601) · `method` · L601
- [ ] <a id="scipy-interpolate-_regrid-py-l616-p-search-hit-s"></a>[`_p_search_hit_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L616) · `function` · L616
- [ ] <a id="scipy-interpolate-_regrid-py-l673-p-search-hit-s-g"></a>[`_p_search_hit_s.g`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L673) · `nested` · L673
- [ ] <a id="scipy-interpolate-_regrid-py-l689-apply-bbox-grid"></a>[`_apply_bbox_grid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L689) · `function` · L689
- [ ] <a id="scipy-interpolate-_regrid-py-l729-build-design-matrices"></a>[`_build_design_matrices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L729) · `function` · L729
- [ ] <a id="scipy-interpolate-_regrid-py-l743-initialise-knots"></a>[`_initialise_knots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L743) · `function` · L743
- [ ] <a id="scipy-interpolate-_regrid-py-l796-add-knots"></a>[`_add_knots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L796) · `function` · L796
- [ ] <a id="scipy-interpolate-_regrid-py-l915-regrid-fitpack"></a>[`_regrid_fitpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L915) · `function` · L915
- [ ] <a id="scipy-interpolate-_regrid-py-l1057-regrid"></a>[`_regrid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_regrid.py#L1057) · `function` · L1057

<a id="file-scipy-interpolate-_rgi-py"></a>

## [`scipy/interpolate/_rgi.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py)

- [ ] <a id="scipy-interpolate-_rgi-py-l20-check-points"></a>[`_check_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L20) · `function` · L20
- [ ] <a id="scipy-interpolate-_rgi-py-l43-check-dimensionality"></a>[`_check_dimensionality`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L43) · `function` · L43
- [ ] <a id="scipy-interpolate-_rgi-py-l66-regulargridinterpolator"></a>[`RegularGridInterpolator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L66) · `class` · L66
- [ ] <a id="scipy-interpolate-_rgi-py-l288-regulargridinterpolator-init"></a>[`RegularGridInterpolator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L288) · `method` · L288
- [ ] <a id="scipy-interpolate-_rgi-py-l336-regulargridinterpolator-construct-spline"></a>[`RegularGridInterpolator._construct_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L336) · `method` · L336
- [ ] <a id="scipy-interpolate-_rgi-py-l345-regulargridinterpolator-check-dimensionality"></a>[`RegularGridInterpolator._check_dimensionality`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L345) · `method` · L345
- [ ] <a id="scipy-interpolate-_rgi-py-l348-regulargridinterpolator-check-points"></a>[`RegularGridInterpolator._check_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L348) · `method` · L348
- [ ] <a id="scipy-interpolate-_rgi-py-l351-regulargridinterpolator-check-values"></a>[`RegularGridInterpolator._check_values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L351) · `method` · L351
- [ ] <a id="scipy-interpolate-_rgi-py-l365-regulargridinterpolator-check-fill-value"></a>[`RegularGridInterpolator._check_fill_value`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L365) · `method` · L365
- [ ] <a id="scipy-interpolate-_rgi-py-l375-regulargridinterpolator-call"></a>[`RegularGridInterpolator.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L375) · `method` · L375
- [ ] <a id="scipy-interpolate-_rgi-py-l485-regulargridinterpolator-grid"></a>[`RegularGridInterpolator.grid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L485) · `method` · L485
- [ ] <a id="scipy-interpolate-_rgi-py-l489-regulargridinterpolator-values"></a>[`RegularGridInterpolator.values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L489) · `method` · L489
- [ ] <a id="scipy-interpolate-_rgi-py-l492-regulargridinterpolator-prepare-xi"></a>[`RegularGridInterpolator._prepare_xi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L492) · `method` · L492
- [ ] <a id="scipy-interpolate-_rgi-py-l520-regulargridinterpolator-evaluate-linear"></a>[`RegularGridInterpolator._evaluate_linear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L520) · `method` · L520
- [ ] <a id="scipy-interpolate-_rgi-py-l551-regulargridinterpolator-evaluate-nearest"></a>[`RegularGridInterpolator._evaluate_nearest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L551) · `method` · L551
- [ ] <a id="scipy-interpolate-_rgi-py-l556-regulargridinterpolator-validate-grid-dimensions"></a>[`RegularGridInterpolator._validate_grid_dimensions`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L556) · `method` · L556
- [ ] <a id="scipy-interpolate-_rgi-py-l565-regulargridinterpolator-evaluate-spline"></a>[`RegularGridInterpolator._evaluate_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L565) · `method` · L565
- [ ] <a id="scipy-interpolate-_rgi-py-l621-regulargridinterpolator-do-spline-fit"></a>[`RegularGridInterpolator._do_spline_fit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L621) · `method` · L621
- [ ] <a id="scipy-interpolate-_rgi-py-l627-regulargridinterpolator-do-pchip"></a>[`RegularGridInterpolator._do_pchip`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L627) · `method` · L627
- [ ] <a id="scipy-interpolate-_rgi-py-l632-regulargridinterpolator-find-indices"></a>[`RegularGridInterpolator._find_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L632) · `method` · L632
- [ ] <a id="scipy-interpolate-_rgi-py-l635-regulargridinterpolator-find-out-of-bounds"></a>[`RegularGridInterpolator._find_out_of_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L635) · `method` · L635
- [ ] <a id="scipy-interpolate-_rgi-py-l645-interpn"></a>[`interpn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L645) · `function` · L645

<a id="file-scipy-interpolate-_rgi_cython-pyx"></a>

## [`scipy/interpolate/_rgi_cython.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi_cython.pyx)

- [ ] <a id="scipy-interpolate-_rgi_cython-pyx-l16-evaluate-linear-2d"></a>[`evaluate_linear_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi_cython.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-interpolate-_rgi_cython-pyx-l66-find-indices"></a>[`find_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi_cython.pyx#L66) · `cython` · L66

<a id="file-scipy-interpolate-dfitpack-py"></a>

## [`scipy/interpolate/dfitpack.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/dfitpack.py)

- [ ] <a id="scipy-interpolate-dfitpack-py-l17-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/dfitpack.py#L17) · `function` · L17
- [ ] <a id="scipy-interpolate-dfitpack-py-l21-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/dfitpack.py#L21) · `function` · L21

<a id="file-scipy-interpolate-fitpack-py"></a>

## [`scipy/interpolate/fitpack.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/fitpack.py)

- [ ] <a id="scipy-interpolate-fitpack-py-l24-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/fitpack.py#L24) · `function` · L24
- [ ] <a id="scipy-interpolate-fitpack-py-l28-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/fitpack.py#L28) · `function` · L28

<a id="file-scipy-interpolate-fitpack2-py"></a>

## [`scipy/interpolate/fitpack2.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/fitpack2.py)

- [ ] <a id="scipy-interpolate-fitpack2-py-l22-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/fitpack2.py#L22) · `function` · L22
- [ ] <a id="scipy-interpolate-fitpack2-py-l26-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/fitpack2.py#L26) · `function` · L26

<a id="file-scipy-interpolate-interpnd-py"></a>

## [`scipy/interpolate/interpnd.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/interpnd.py)

- [ ] <a id="scipy-interpolate-interpnd-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/interpnd.py#L14) · `function` · L14
- [ ] <a id="scipy-interpolate-interpnd-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/interpnd.py#L18) · `function` · L18

<a id="file-scipy-interpolate-interpolate-py"></a>

## [`scipy/interpolate/interpolate.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/interpolate.py)

- [ ] <a id="scipy-interpolate-interpolate-py-l23-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/interpolate.py#L23) · `function` · L23
- [ ] <a id="scipy-interpolate-interpolate-py-l27-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/interpolate.py#L27) · `function` · L27

<a id="file-scipy-interpolate-ndgriddata-py"></a>

## [`scipy/interpolate/ndgriddata.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/ndgriddata.py)

- [ ] <a id="scipy-interpolate-ndgriddata-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/ndgriddata.py#L16) · `function` · L16
- [ ] <a id="scipy-interpolate-ndgriddata-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/ndgriddata.py#L20) · `function` · L20

<a id="file-scipy-interpolate-polyint-py"></a>

## [`scipy/interpolate/polyint.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/polyint.py)

- [ ] <a id="scipy-interpolate-polyint-py-l17-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/polyint.py#L17) · `function` · L17
- [ ] <a id="scipy-interpolate-polyint-py-l21-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/polyint.py#L21) · `function` · L21

<a id="file-scipy-interpolate-rbf-py"></a>

## [`scipy/interpolate/rbf.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/rbf.py)

- [ ] <a id="scipy-interpolate-rbf-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/rbf.py#L11) · `function` · L11
- [ ] <a id="scipy-interpolate-rbf-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/rbf.py#L15) · `function` · L15
