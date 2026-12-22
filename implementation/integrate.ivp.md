# `integrate.ivp`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`integrate/_ivp/__init__.py`](#file-scipy-integrate-_ivp-__init__-py) · [`integrate/_ivp/base.py`](#file-scipy-integrate-_ivp-base-py) · [`integrate/_ivp/bdf.py`](#file-scipy-integrate-_ivp-bdf-py) · [`integrate/_ivp/common.py`](#file-scipy-integrate-_ivp-common-py) · [`integrate/_ivp/dop853_coefficients.py`](#file-scipy-integrate-_ivp-dop853_coefficients-py) · [`integrate/_ivp/ivp.py`](#file-scipy-integrate-_ivp-ivp-py)

[`integrate/_ivp/lsoda.py`](#file-scipy-integrate-_ivp-lsoda-py) · [`integrate/_ivp/radau.py`](#file-scipy-integrate-_ivp-radau-py) · [`integrate/_ivp/rk.py`](#file-scipy-integrate-_ivp-rk-py)

<a id="file-scipy-integrate-_ivp-__init__-py"></a>

## [`scipy/integrate/_ivp/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-integrate-_ivp-base-py"></a>

## [`scipy/integrate/_ivp/base.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py)

- [ ] <a id="scipy-integrate-_ivp-base-py-l5-check-arguments"></a>[`check_arguments`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L5) · `function` · L5
- [ ] <a id="scipy-integrate-_ivp-base-py-l23-check-arguments-fun-wrapped"></a>[`check_arguments.fun_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L23) · `nested` · L23
- [ ] <a id="scipy-integrate-_ivp-base-py-l29-odesolver"></a>[`OdeSolver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L29) · `class` · L29
- [ ] <a id="scipy-integrate-_ivp-base-py-l135-odesolver-init"></a>[`OdeSolver.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L135) · `method` · L135
- [ ] <a id="scipy-integrate-_ivp-base-py-l144-odesolver-init-fun-single"></a>[`OdeSolver.__init__.fun_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L144) · `nested` · L144
- [ ] <a id="scipy-integrate-_ivp-base-py-l150-odesolver-init-fun-vectorized"></a>[`OdeSolver.__init__.fun_vectorized`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L150) · `nested` · L150
- [ ] <a id="scipy-integrate-_ivp-base-py-l156-odesolver-init-fun"></a>[`OdeSolver.__init__.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L156) · `nested` · L156
- [ ] <a id="scipy-integrate-_ivp-base-py-l173-odesolver-step-size"></a>[`OdeSolver.step_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L173) · `method` · L173
- [ ] <a id="scipy-integrate-_ivp-base-py-l179-odesolver-step"></a>[`OdeSolver.step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L179) · `method` · L179
- [ ] <a id="scipy-integrate-_ivp-base-py-l212-odesolver-dense-output"></a>[`OdeSolver.dense_output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L212) · `method` · L212
- [ ] <a id="scipy-integrate-_ivp-base-py-l230-odesolver-step-impl"></a>[`OdeSolver._step_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L230) · `method` · L230
- [ ] <a id="scipy-integrate-_ivp-base-py-l233-odesolver-dense-output-impl"></a>[`OdeSolver._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L233) · `method` · L233
- [ ] <a id="scipy-integrate-_ivp-base-py-l237-denseoutput"></a>[`DenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L237) · `class` · L237
- [ ] <a id="scipy-integrate-_ivp-base-py-l260-denseoutput-init"></a>[`DenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L260) · `method` · L260
- [ ] <a id="scipy-integrate-_ivp-base-py-l266-denseoutput-call"></a>[`DenseOutput.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L266) · `method` · L266
- [ ] <a id="scipy-integrate-_ivp-base-py-l285-denseoutput-call-impl"></a>[`DenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L285) · `method` · L285
- [ ] <a id="scipy-integrate-_ivp-base-py-l289-constantdenseoutput"></a>[`ConstantDenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L289) · `class` · L289
- [ ] <a id="scipy-integrate-_ivp-base-py-l295-constantdenseoutput-init"></a>[`ConstantDenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L295) · `method` · L295
- [ ] <a id="scipy-integrate-_ivp-base-py-l299-constantdenseoutput-call-impl"></a>[`ConstantDenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/base.py#L299) · `method` · L299

<a id="file-scipy-integrate-_ivp-bdf-py"></a>

## [`scipy/integrate/_ivp/bdf.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py)

- [ ] <a id="scipy-integrate-_ivp-bdf-py-l18-compute-r"></a>[`compute_R`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L18) · `function` · L18
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l28-change-d"></a>[`change_D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L28) · `function` · L28
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l36-solve-bdf-system"></a>[`solve_bdf_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L36) · `function` · L36
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l72-bdf"></a>[`BDF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L72) · `class` · L72
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l198-bdf-init"></a>[`BDF.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L198) · `method` · L198
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l222-bdf-init-lu"></a>[`BDF.__init__.lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L222) · `nested` · L222
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l226-bdf-init-solve-lu"></a>[`BDF.__init__.solve_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L226) · `nested` · L226
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l231-bdf-init-lu"></a>[`BDF.__init__.lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L231) · `nested` · L231
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l235-bdf-init-solve-lu"></a>[`BDF.__init__.solve_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L235) · `nested` · L235
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l258-bdf-validate-jac"></a>[`BDF._validate_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L258) · `method` · L258
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l272-bdf-validate-jac-jac-wrapped"></a>[`BDF._validate_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L272) · `nested` · L272
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l287-bdf-validate-jac-jac-wrapped"></a>[`BDF._validate_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L287) · `nested` · L287
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l294-bdf-validate-jac-jac-wrapped"></a>[`BDF._validate_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L294) · `nested` · L294
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l314-bdf-step-impl"></a>[`BDF._step_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L314) · `method` · L314
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l457-bdf-dense-output-impl"></a>[`BDF._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L457) · `method` · L457
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l462-bdfdenseoutput"></a>[`BdfDenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L462) · `class` · L462
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l463-bdfdenseoutput-init"></a>[`BdfDenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L463) · `method` · L463
- [ ] <a id="scipy-integrate-_ivp-bdf-py-l470-bdfdenseoutput-call-impl"></a>[`BdfDenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/bdf.py#L470) · `method` · L470

<a id="file-scipy-integrate-_ivp-common-py"></a>

## [`scipy/integrate/_ivp/common.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py)

- [ ] <a id="scipy-integrate-_ivp-common-py-l10-validate-first-step"></a>[`validate_first_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L10) · `function` · L10
- [ ] <a id="scipy-integrate-_ivp-common-py-l19-validate-max-step"></a>[`validate_max_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L19) · `function` · L19
- [ ] <a id="scipy-integrate-_ivp-common-py-l26-warn-extraneous"></a>[`warn_extraneous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L26) · `function` · L26
- [ ] <a id="scipy-integrate-_ivp-common-py-l44-validate-tol"></a>[`validate_tol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L44) · `function` · L44
- [ ] <a id="scipy-integrate-_ivp-common-py-l63-norm"></a>[`norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L63) · `function` · L63
- [ ] <a id="scipy-integrate-_ivp-common-py-l68-select-initial-step"></a>[`select_initial_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L68) · `function` · L68
- [ ] <a id="scipy-integrate-_ivp-common-py-l137-odesolution"></a>[`OdeSolution`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L137) · `class` · L137
- [ ] <a id="scipy-integrate-_ivp-common-py-l174-odesolution-init"></a>[`OdeSolution.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L174) · `method` · L174
- [ ] <a id="scipy-integrate-_ivp-common-py-l202-odesolution-call-single"></a>[`OdeSolution._call_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L202) · `method` · L202
- [ ] <a id="scipy-integrate-_ivp-common-py-l214-odesolution-call"></a>[`OdeSolution.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L214) · `method` · L214
- [ ] <a id="scipy-integrate-_ivp-common-py-l268-num-jac"></a>[`num_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L268) · `function` · L268
- [ ] <a id="scipy-integrate-_ivp-common-py-l343-dense-num-jac"></a>[`_dense_num_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L343) · `function` · L343
- [ ] <a id="scipy-integrate-_ivp-common-py-l385-sparse-num-jac"></a>[`_sparse_num_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/common.py#L385) · `function` · L385

<a id="file-scipy-integrate-_ivp-dop853_coefficients-py"></a>

## [`scipy/integrate/_ivp/dop853_coefficients.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/dop853_coefficients.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-integrate-_ivp-ivp-py"></a>

## [`scipy/integrate/_ivp/ivp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py)

- [ ] <a id="scipy-integrate-_ivp-ivp-py-l25-oderesult"></a>[`OdeResult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L25) · `class` · L25
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l29-prepare-events"></a>[`prepare_events`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L29) · `function` · L29
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l52-solve-event-equation"></a>[`solve_event_equation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L52) · `function` · L52
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l76-solve-event-equation-lambda-19"></a>[`solve_event_equation.<lambda:19>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L76) · `lambda` · L76
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l80-handle-events"></a>[`handle_events`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L80) · `function` · L80
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l134-find-active-events"></a>[`find_active_events`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L134) · `function` · L134
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l161-solve-ivp"></a>[`solve_ivp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L161) · `function` · L161
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l597-solve-ivp-fun"></a>[`solve_ivp.fun`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L597) · `nested` · L597
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l601-solve-ivp-options-jac"></a>[`solve_ivp.options['jac']`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L601) · `lambda` · L601
- [ ] <a id="scipy-integrate-_ivp-ivp-py-l649-solve-ivp-lambda-23"></a>[`solve_ivp.<lambda:23>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L649) · `lambda` · L649

<a id="file-scipy-integrate-_ivp-lsoda-py"></a>

## [`scipy/integrate/_ivp/lsoda.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py)

- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l7-lsoda"></a>[`LSODA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L7) · `class` · L7
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l120-lsoda-init"></a>[`LSODA.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L120) · `method` · L120
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l155-lsoda-step-impl"></a>[`LSODA._step_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L155) · `method` · L155
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l164-lsoda-step-impl-lambda-38"></a>[`LSODA._step_impl.<lambda:38>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L164) · `lambda` · L164
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l181-lsoda-dense-output-impl"></a>[`LSODA._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L181) · `method` · L181
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l216-lsodadenseoutput"></a>[`LsodaDenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L216) · `class` · L216
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l217-lsodadenseoutput-init"></a>[`LsodaDenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L217) · `method` · L217
- [ ] <a id="scipy-integrate-_ivp-lsoda-py-l223-lsodadenseoutput-call-impl"></a>[`LsodaDenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L223) · `method` · L223

<a id="file-scipy-integrate-_ivp-radau-py"></a>

## [`scipy/integrate/_ivp/radau.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py)

- [ ] <a id="scipy-integrate-_ivp-radau-py-l48-solve-collocation-system"></a>[`solve_collocation_system`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L48) · `function` · L48
- [ ] <a id="scipy-integrate-_ivp-radau-py-l139-predict-factor"></a>[`predict_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L139) · `function` · L139
- [ ] <a id="scipy-integrate-_ivp-radau-py-l179-radau"></a>[`Radau`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L179) · `class` · L179
- [ ] <a id="scipy-integrate-_ivp-radau-py-l295-radau-init"></a>[`Radau.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L295) · `method` · L295
- [ ] <a id="scipy-integrate-_ivp-radau-py-l321-radau-init-lu"></a>[`Radau.__init__.lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L321) · `nested` · L321
- [ ] <a id="scipy-integrate-_ivp-radau-py-l325-radau-init-solve-lu"></a>[`Radau.__init__.solve_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L325) · `nested` · L325
- [ ] <a id="scipy-integrate-_ivp-radau-py-l331-radau-init-lu"></a>[`Radau.__init__.lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L331) · `nested` · L331
- [ ] <a id="scipy-integrate-_ivp-radau-py-l335-radau-init-solve-lu"></a>[`Radau.__init__.solve_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L335) · `nested` · L335
- [ ] <a id="scipy-integrate-_ivp-radau-py-l349-radau-validate-jac"></a>[`Radau._validate_jac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L349) · `method` · L349
- [ ] <a id="scipy-integrate-_ivp-radau-py-l363-radau-validate-jac-jac-wrapped"></a>[`Radau._validate_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L363) · `nested` · L363
- [ ] <a id="scipy-integrate-_ivp-radau-py-l377-radau-validate-jac-jac-wrapped"></a>[`Radau._validate_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L377) · `nested` · L377
- [ ] <a id="scipy-integrate-_ivp-radau-py-l385-radau-validate-jac-jac-wrapped"></a>[`Radau._validate_jac.jac_wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L385) · `nested` · L385
- [ ] <a id="scipy-integrate-_ivp-radau-py-l405-radau-step-impl"></a>[`Radau._step_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L405) · `method` · L405
- [ ] <a id="scipy-integrate-_ivp-radau-py-l547-radau-compute-dense-output"></a>[`Radau._compute_dense_output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L547) · `method` · L547
- [ ] <a id="scipy-integrate-_ivp-radau-py-l551-radau-dense-output-impl"></a>[`Radau._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L551) · `method` · L551
- [ ] <a id="scipy-integrate-_ivp-radau-py-l555-radaudenseoutput"></a>[`RadauDenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L555) · `class` · L555
- [ ] <a id="scipy-integrate-_ivp-radau-py-l556-radaudenseoutput-init"></a>[`RadauDenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L556) · `method` · L556
- [ ] <a id="scipy-integrate-_ivp-radau-py-l563-radaudenseoutput-call-impl"></a>[`RadauDenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/radau.py#L563) · `method` · L563

<a id="file-scipy-integrate-_ivp-rk-py"></a>

## [`scipy/integrate/_ivp/rk.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py)

- [ ] <a id="scipy-integrate-_ivp-rk-py-l14-rk-step"></a>[`rk_step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L14) · `function` · L14
- [ ] <a id="scipy-integrate-_ivp-rk-py-l74-rungekutta"></a>[`RungeKutta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L74) · `class` · L74
- [ ] <a id="scipy-integrate-_ivp-rk-py-l85-rungekutta-init"></a>[`RungeKutta.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L85) · `method` · L85
- [ ] <a id="scipy-integrate-_ivp-rk-py-l105-rungekutta-estimate-error"></a>[`RungeKutta._estimate_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L105) · `method` · L105
- [ ] <a id="scipy-integrate-_ivp-rk-py-l108-rungekutta-estimate-error-norm"></a>[`RungeKutta._estimate_error_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L108) · `method` · L108
- [ ] <a id="scipy-integrate-_ivp-rk-py-l111-rungekutta-step-impl"></a>[`RungeKutta._step_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L111) · `method` · L111
- [ ] <a id="scipy-integrate-_ivp-rk-py-l178-rungekutta-dense-output-impl"></a>[`RungeKutta._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L178) · `method` · L178
- [ ] <a id="scipy-integrate-_ivp-rk-py-l183-rk23"></a>[`RK23`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L183) · `class` · L183
- [ ] <a id="scipy-integrate-_ivp-rk-py-l374-rk45"></a>[`RK45`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L374) · `class` · L374
- [ ] <a id="scipy-integrate-_ivp-rk-py-l568-dop853"></a>[`DOP853`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L568) · `class` · L568
- [ ] <a id="scipy-integrate-_ivp-rk-py-l665-dop853-init"></a>[`DOP853.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L665) · `method` · L665
- [ ] <a id="scipy-integrate-_ivp-rk-py-l674-dop853-estimate-error"></a>[`DOP853._estimate_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L674) · `method` · L674
- [ ] <a id="scipy-integrate-_ivp-rk-py-l683-dop853-estimate-error-norm"></a>[`DOP853._estimate_error_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L683) · `method` · L683
- [ ] <a id="scipy-integrate-_ivp-rk-py-l693-dop853-dense-output-impl"></a>[`DOP853._dense_output_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L693) · `method` · L693
- [ ] <a id="scipy-integrate-_ivp-rk-py-l715-rkdenseoutput"></a>[`RkDenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L715) · `class` · L715
- [ ] <a id="scipy-integrate-_ivp-rk-py-l716-rkdenseoutput-init"></a>[`RkDenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L716) · `method` · L716
- [ ] <a id="scipy-integrate-_ivp-rk-py-l723-rkdenseoutput-call-impl"></a>[`RkDenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L723) · `method` · L723
- [ ] <a id="scipy-integrate-_ivp-rk-py-l740-dop853denseoutput"></a>[`Dop853DenseOutput`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L740) · `class` · L740
- [ ] <a id="scipy-integrate-_ivp-rk-py-l741-dop853denseoutput-init"></a>[`Dop853DenseOutput.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L741) · `method` · L741
- [ ] <a id="scipy-integrate-_ivp-rk-py-l747-dop853denseoutput-call-impl"></a>[`Dop853DenseOutput._call_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/rk.py#L747) · `method` · L747
