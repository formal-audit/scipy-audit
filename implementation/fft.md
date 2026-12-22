# `fft`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`fft/__init__.py`](#file-scipy-fft-__init__-py) · [`fft/_backend.py`](#file-scipy-fft-_backend-py) · [`fft/_basic.py`](#file-scipy-fft-_basic-py) · [`fft/_basic_backend.py`](#file-scipy-fft-_basic_backend-py) · [`fft/_debug_backends.py`](#file-scipy-fft-_debug_backends-py) · [`fft/_fftlog.py`](#file-scipy-fft-_fftlog-py)

[`fft/_fftlog_backend.py`](#file-scipy-fft-_fftlog_backend-py) · [`fft/_helper.py`](#file-scipy-fft-_helper-py) · [`fft/_realtransforms.py`](#file-scipy-fft-_realtransforms-py) · [`fft/_realtransforms_backend.py`](#file-scipy-fft-_realtransforms_backend-py)

<a id="file-scipy-fft-__init__-py"></a>

## [`scipy/fft/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-fft-_backend-py"></a>

## [`scipy/fft/_backend.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py)

- [ ] <a id="scipy-fft-_backend-py-l8-scipybackend"></a>[`_ScipyBackend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L8) · `class` · L8
- [ ] <a id="scipy-fft-_backend-py-l20-scipybackend-ua-function"></a>[`_ScipyBackend.__ua_function__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L20) · `method` · L20
- [ ] <a id="scipy-fft-_backend-py-l37-backend-from-arg"></a>[`_backend_from_arg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L37) · `function` · L37
- [ ] <a id="scipy-fft-_backend-py-l53-set-global-backend"></a>[`set_global_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L53) · `function` · L53
- [ ] <a id="scipy-fft-_backend-py-l98-register-backend"></a>[`register_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L98) · `function` · L98
- [ ] <a id="scipy-fft-_backend-py-l139-set-backend"></a>[`set_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L139) · `function` · L139
- [ ] <a id="scipy-fft-_backend-py-l177-skip-backend"></a>[`skip_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L177) · `function` · L177

<a id="file-scipy-fft-_basic-py"></a>

## [`scipy/fft/_basic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py)

- [ ] <a id="scipy-fft-_basic-py-l7-x-replacer"></a>[`_x_replacer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L7) · `function` · L7
- [ ] <a id="scipy-fft-_basic-py-l18-dispatch"></a>[`_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L18) · `function` · L18
- [ ] <a id="scipy-fft-_basic-py-l27-fft"></a>[`fft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · `function` · L27
- [ ] <a id="scipy-fft-_basic-py-l173-ifft"></a>[`ifft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L173) · `function` · L173
- [ ] <a id="scipy-fft-_basic-py-l280-rfft"></a>[`rfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L280) · `function` · L280
- [ ] <a id="scipy-fft-_basic-py-l375-irfft"></a>[`irfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L375) · `function` · L375
- [ ] <a id="scipy-fft-_basic-py-l477-hfft"></a>[`hfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L477) · `function` · L477
- [ ] <a id="scipy-fft-_basic-py-l561-ihfft"></a>[`ihfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L561) · `function` · L561
- [ ] <a id="scipy-fft-_basic-py-l629-fftn"></a>[`fftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L629) · `function` · L629
- [ ] <a id="scipy-fft-_basic-py-l735-ifftn"></a>[`ifftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L735) · `function` · L735
- [ ] <a id="scipy-fft-_basic-py-l840-fft2"></a>[`fft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L840) · `function` · L840
- [ ] <a id="scipy-fft-_basic-py-l940-ifft2"></a>[`ifft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L940) · `function` · L940
- [ ] <a id="scipy-fft-_basic-py-l1037-rfftn"></a>[`rfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1037) · `function` · L1037
- [ ] <a id="scipy-fft-_basic-py-l1138-rfft2"></a>[`rfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1138) · `function` · L1138
- [ ] <a id="scipy-fft-_basic-py-l1200-irfftn"></a>[`irfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1200) · `function` · L1200
- [ ] <a id="scipy-fft-_basic-py-l1308-irfft2"></a>[`irfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1308) · `function` · L1308
- [ ] <a id="scipy-fft-_basic-py-l1359-hfftn"></a>[`hfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1359) · `function` · L1359
- [ ] <a id="scipy-fft-_basic-py-l1473-hfft2"></a>[`hfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1473) · `function` · L1473
- [ ] <a id="scipy-fft-_basic-py-l1531-ihfftn"></a>[`ihfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1531) · `function` · L1531
- [ ] <a id="scipy-fft-_basic-py-l1626-ihfft2"></a>[`ihfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1626) · `function` · L1626

<a id="file-scipy-fft-_basic_backend-py"></a>

## [`scipy/fft/_basic_backend.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py)

- [ ] <a id="scipy-fft-_basic_backend-py-l8-validate-fft-args"></a>[`_validate_fft_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L8) · `function` · L8
- [ ] <a id="scipy-fft-_basic_backend-py-l27-execute-1d"></a>[`_execute_1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L27) · `function` · L27
- [ ] <a id="scipy-fft-_basic_backend-py-l52-execute-nd"></a>[`_execute_nD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L52) · `function` · L52
- [ ] <a id="scipy-fft-_basic_backend-py-l77-fft"></a>[`fft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L77) · `function` · L77
- [ ] <a id="scipy-fft-_basic_backend-py-l83-ifft"></a>[`ifft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L83) · `function` · L83
- [ ] <a id="scipy-fft-_basic_backend-py-l89-rfft"></a>[`rfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L89) · `function` · L89
- [ ] <a id="scipy-fft-_basic_backend-py-l95-irfft"></a>[`irfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L95) · `function` · L95
- [ ] <a id="scipy-fft-_basic_backend-py-l101-hfft"></a>[`hfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L101) · `function` · L101
- [ ] <a id="scipy-fft-_basic_backend-py-l107-ihfft"></a>[`ihfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L107) · `function` · L107
- [ ] <a id="scipy-fft-_basic_backend-py-l113-fftn"></a>[`fftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L113) · `function` · L113
- [ ] <a id="scipy-fft-_basic_backend-py-l120-ifftn"></a>[`ifftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L120) · `function` · L120
- [ ] <a id="scipy-fft-_basic_backend-py-l126-fft2"></a>[`fft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L126) · `function` · L126
- [ ] <a id="scipy-fft-_basic_backend-py-l131-ifft2"></a>[`ifft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L131) · `function` · L131
- [ ] <a id="scipy-fft-_basic_backend-py-l136-rfftn"></a>[`rfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L136) · `function` · L136
- [ ] <a id="scipy-fft-_basic_backend-py-l142-rfft2"></a>[`rfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L142) · `function` · L142
- [ ] <a id="scipy-fft-_basic_backend-py-l147-irfftn"></a>[`irfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L147) · `function` · L147
- [ ] <a id="scipy-fft-_basic_backend-py-l153-irfft2"></a>[`irfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L153) · `function` · L153
- [ ] <a id="scipy-fft-_basic_backend-py-l158-swap-direction"></a>[`_swap_direction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L158) · `function` · L158
- [ ] <a id="scipy-fft-_basic_backend-py-l169-hfftn"></a>[`hfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L169) · `function` · L169
- [ ] <a id="scipy-fft-_basic_backend-py-l181-hfft2"></a>[`hfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L181) · `function` · L181
- [ ] <a id="scipy-fft-_basic_backend-py-l186-ihfftn"></a>[`ihfftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L186) · `function` · L186
- [ ] <a id="scipy-fft-_basic_backend-py-l195-ihfft2"></a>[`ihfft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic_backend.py#L195) · `function` · L195

<a id="file-scipy-fft-_debug_backends-py"></a>

## [`scipy/fft/_debug_backends.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_debug_backends.py)

- [ ] <a id="scipy-fft-_debug_backends-py-l3-numpybackend"></a>[`NumPyBackend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_debug_backends.py#L3) · `class` · L3
- [ ] <a id="scipy-fft-_debug_backends-py-l8-numpybackend-ua-function"></a>[`NumPyBackend.__ua_function__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_debug_backends.py#L8) · `method` · L8
- [ ] <a id="scipy-fft-_debug_backends-py-l16-echobackend"></a>[`EchoBackend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_debug_backends.py#L16) · `class` · L16
- [ ] <a id="scipy-fft-_debug_backends-py-l21-echobackend-ua-function"></a>[`EchoBackend.__ua_function__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_debug_backends.py#L21) · `method` · L21

<a id="file-scipy-fft-_fftlog-py"></a>

## [`scipy/fft/_fftlog.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog.py)

- [ ] <a id="scipy-fft-_fftlog-py-l20-fht"></a>[`fht`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog.py#L20) · `function` · L20
- [ ] <a id="scipy-fft-_fftlog-py-l181-ifht"></a>[`ifht`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog.py#L181) · `function` · L181

<a id="file-scipy-fft-_fftlog_backend-py"></a>

## [`scipy/fft/_fftlog_backend.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py)

- [ ] <a id="scipy-fft-_fftlog_backend-py-l14-fht"></a>[`fht`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py#L14) · `function` · L14
- [ ] <a id="scipy-fft-_fftlog_backend-py-l42-ifht"></a>[`ifht`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py#L42) · `function` · L42
- [ ] <a id="scipy-fft-_fftlog_backend-py-l70-fhtcoeff"></a>[`fhtcoeff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py#L70) · `function` · L70
- [ ] <a id="scipy-fft-_fftlog_backend-py-l122-fhtoffset"></a>[`fhtoffset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py#L122) · `function` · L122
- [ ] <a id="scipy-fft-_fftlog_backend-py-l179-fhtq"></a>[`_fhtq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py#L179) · `function` · L179

<a id="file-scipy-fft-_helper-py"></a>

## [`scipy/fft/_helper.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py)

- [ ] <a id="scipy-fft-_helper-py-l14-next-fast-len"></a>[`next_fast_len`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L14) · `function` · L14
- [ ] <a id="scipy-fft-_helper-py-l82-prev-fast-len"></a>[`prev_fast_len`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L82) · `function` · L82
- [ ] <a id="scipy-fft-_helper-py-l150-fftfreq"></a>[`fftfreq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L150) · `function` · L150
- [ ] <a id="scipy-fft-_helper-py-l203-rfftfreq"></a>[`rfftfreq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L203) · `function` · L203
- [ ] <a id="scipy-fft-_helper-py-l263-fftshift"></a>[`fftshift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L263) · `function` · L263
- [ ] <a id="scipy-fft-_helper-py-l316-ifftshift"></a>[`ifftshift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L316) · `function` · L316

<a id="file-scipy-fft-_realtransforms-py"></a>

## [`scipy/fft/_realtransforms.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py)

- [ ] <a id="scipy-fft-_realtransforms-py-l11-dctn"></a>[`dctn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L11) · `function` · L11
- [ ] <a id="scipy-fft-_realtransforms-py-l77-idctn"></a>[`idctn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L77) · `function` · L77
- [ ] <a id="scipy-fft-_realtransforms-py-l143-dstn"></a>[`dstn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L143) · `function` · L143
- [ ] <a id="scipy-fft-_realtransforms-py-l209-idstn"></a>[`idstn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L209) · `function` · L209
- [ ] <a id="scipy-fft-_realtransforms-py-l276-dct"></a>[`dct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L276) · `function` · L276
- [ ] <a id="scipy-fft-_realtransforms-py-l427-idct"></a>[`idct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L427) · `function` · L427
- [ ] <a id="scipy-fft-_realtransforms-py-l509-dst"></a>[`dst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L509) · `function` · L509
- [ ] <a id="scipy-fft-_realtransforms-py-l658-idst"></a>[`idst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L658) · `function` · L658

<a id="file-scipy-fft-_realtransforms_backend-py"></a>

## [`scipy/fft/_realtransforms_backend.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py)

- [ ] <a id="scipy-fft-_realtransforms_backend-py-l8-execute"></a>[`_execute`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L8) · `function` · L8
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l18-dctn"></a>[`dctn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L18) · `function` · L18
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l24-idctn"></a>[`idctn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L24) · `function` · L24
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l30-dstn"></a>[`dstn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L30) · `function` · L30
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l36-idstn"></a>[`idstn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L36) · `function` · L36
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l42-dct"></a>[`dct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L42) · `function` · L42
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l48-idct"></a>[`idct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L48) · `function` · L48
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l54-dst"></a>[`dst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L54) · `function` · L54
- [ ] <a id="scipy-fft-_realtransforms_backend-py-l60-idst"></a>[`idst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms_backend.py#L60) · `function` · L60
