# `linalg.src`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`linalg/src/_batched_linalg_module.cc`](#file-scipy-linalg-src-_batched_linalg_module-cc) · [`linalg/src/_common_array_utils.h`](#file-scipy-linalg-src-_common_array_utils-h) · [`linalg/src/_common_array_utils.hh`](#file-scipy-linalg-src-_common_array_utils-hh) · [`linalg/src/_linalg_cholesky.hh`](#file-scipy-linalg-src-_linalg_cholesky-hh) · [`linalg/src/_linalg_eig.hh`](#file-scipy-linalg-src-_linalg_eig-hh) · [`linalg/src/_linalg_inv.hh`](#file-scipy-linalg-src-_linalg_inv-hh)

[`linalg/src/_linalg_lstsq.hh`](#file-scipy-linalg-src-_linalg_lstsq-hh) · [`linalg/src/_linalg_lu_det.hh`](#file-scipy-linalg-src-_linalg_lu_det-hh) · [`linalg/src/_linalg_qr.hh`](#file-scipy-linalg-src-_linalg_qr-hh) · [`linalg/src/_linalg_solve.hh`](#file-scipy-linalg-src-_linalg_solve-hh) · [`linalg/src/_linalg_svd.hh`](#file-scipy-linalg-src-_linalg_svd-hh) · [`linalg/src/_matfuncs_expm.c`](#file-scipy-linalg-src-_matfuncs_expm-c)

[`linalg/src/_matfuncs_sqrtm.c`](#file-scipy-linalg-src-_matfuncs_sqrtm-c) · [`linalg/src/_npymath.hh`](#file-scipy-linalg-src-_npymath-hh)

<a id="file-scipy-linalg-src-_batched_linalg_module-cc"></a>

## [`scipy/linalg/src/_batched_linalg_module.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc)

- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l32-check-dtype-and-flags"></a>[`_check_dtype_and_flags`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L32) · `cpp` · L32
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l54-linalg-inv"></a>[`_linalg_inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L54) · `cpp` · L54
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l130-linalg-solve"></a>[`_linalg_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L130) · `cpp` · L130
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l235-linalg-qr"></a>[`_linalg_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L235) · `cpp` · L235
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l430-linalg-svd"></a>[`_linalg_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L430) · `cpp` · L430
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l548-linalg-lstsq"></a>[`_linalg_lstsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L548) · `cpp` · L548
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l691-linalg-eig"></a>[`_linalg_eig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L691) · `cpp` · L691
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l822-linalg-cholesky"></a>[`_linalg_cholesky`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L822) · `cpp` · L822
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l897-convert-vec-status"></a>[`convert_vec_status`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L897) · `cpp` · L897
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l929-get-err-mesg"></a>[`get_err_mesg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L929) · `cpp` · L929
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l938-linalg-lu"></a>[`_linalg_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L938) · `cpp` · L938
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l1108-linalg-det"></a>[`_linalg_det`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L1108) · `cpp` · L1108
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l1229-bandwidth-strided-scalar"></a>[`bandwidth_strided_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L1229) · `cpp` · L1229
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l1260-bandwidth-contiguous-scalar"></a>[`bandwidth_contiguous_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L1260) · `cpp` · L1260
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l1290-linalg-bandwidth"></a>[`_linalg_bandwidth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L1290) · `cpp` · L1290
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l1509-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L1509) · `cpp` · L1509
- [ ] <a id="scipy-linalg-src-_batched_linalg_module-cc-l1546-pyinit-batched-linalg"></a>[`PyInit__batched_linalg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_batched_linalg_module.cc#L1546) · `cpp` · L1546

<a id="file-scipy-linalg-src-_common_array_utils-h"></a>

## [`scipy/linalg/src/_common_array_utils.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h)

- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l14-cplx-z"></a>[`CPLX_Z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L14) · `macro` · L14
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l15-cplx-c"></a>[`CPLX_C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L15) · `macro` · L15
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l19-cplx-z"></a>[`CPLX_Z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L19) · `macro` · L19
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l20-cplx-c"></a>[`CPLX_C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L20) · `macro` · L20
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l81-bandwidth-s"></a>[`bandwidth_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L81) · `cpp` · L81
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l104-bandwidth-d"></a>[`bandwidth_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L104) · `cpp` · L104
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l127-bandwidth-c"></a>[`bandwidth_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L127) · `cpp` · L127
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l153-bandwidth-z"></a>[`bandwidth_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L153) · `cpp` · L153
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l189-swap-cf-s"></a>[`swap_cf_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L189) · `cpp` · L189
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l222-swap-cf-d"></a>[`swap_cf_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L222) · `cpp` · L222
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l255-swap-cf-c"></a>[`swap_cf_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L255) · `cpp` · L255
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l288-swap-cf-z"></a>[`swap_cf_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L288) · `cpp` · L288
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l335-isschurf"></a>[`isschurf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L335) · `cpp` · L335
- [ ] <a id="scipy-linalg-src-_common_array_utils-h-l370-isschur"></a>[`isschur`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.h#L370) · `cpp` · L370

<a id="file-scipy-linalg-src-_common_array_utils-hh"></a>

## [`scipy/linalg/src/_common_array_utils.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh)

- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l275-sp-linalg-gen-getrf"></a>[`sp_linalg::GEN_GETRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L275) · `macro` · L275
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l282-sp-linalg-call-getrf"></a>[`sp_linalg::call_getrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L282) · `compiled` · L282
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l283-sp-linalg-call-getrf"></a>[`sp_linalg::call_getrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L283) · `compiled` · L283
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l284-sp-linalg-call-getrf"></a>[`sp_linalg::call_getrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L284) · `compiled` · L284
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l285-sp-linalg-call-getrf"></a>[`sp_linalg::call_getrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L285) · `compiled` · L285
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l288-sp-linalg-gen-getrs"></a>[`sp_linalg::GEN_GETRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L288) · `macro` · L288
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l295-sp-linalg-call-getrs"></a>[`sp_linalg::call_getrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L295) · `compiled` · L295
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l296-sp-linalg-call-getrs"></a>[`sp_linalg::call_getrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L296) · `compiled` · L296
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l297-sp-linalg-call-getrs"></a>[`sp_linalg::call_getrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L297) · `compiled` · L297
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l298-sp-linalg-call-getrs"></a>[`sp_linalg::call_getrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L298) · `compiled` · L298
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l301-sp-linalg-gen-getri"></a>[`sp_linalg::GEN_GETRI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L301) · `macro` · L301
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l308-sp-linalg-call-getri"></a>[`sp_linalg::call_getri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L308) · `compiled` · L308
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l309-sp-linalg-call-getri"></a>[`sp_linalg::call_getri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L309) · `compiled` · L309
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l310-sp-linalg-call-getri"></a>[`sp_linalg::call_getri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L310) · `compiled` · L310
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l311-sp-linalg-call-getri"></a>[`sp_linalg::call_getri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L311) · `compiled` · L311
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l315-sp-linalg-gen-gecon"></a>[`sp_linalg::GEN_GECON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L315) · `macro` · L315
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l322-sp-linalg-call-gecon"></a>[`sp_linalg::call_gecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L322) · `compiled` · L322
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l323-sp-linalg-call-gecon"></a>[`sp_linalg::call_gecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L323) · `compiled` · L323
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l324-sp-linalg-call-gecon"></a>[`sp_linalg::call_gecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L324) · `compiled` · L324
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l325-sp-linalg-call-gecon"></a>[`sp_linalg::call_gecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L325) · `compiled` · L325
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l328-sp-linalg-gen-trtri"></a>[`sp_linalg::GEN_TRTRI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L328) · `macro` · L328
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l335-sp-linalg-call-trtri"></a>[`sp_linalg::call_trtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L335) · `compiled` · L335
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l336-sp-linalg-call-trtri"></a>[`sp_linalg::call_trtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L336) · `compiled` · L336
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l337-sp-linalg-call-trtri"></a>[`sp_linalg::call_trtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L337) · `compiled` · L337
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l338-sp-linalg-call-trtri"></a>[`sp_linalg::call_trtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L338) · `compiled` · L338
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l341-sp-linalg-gen-trcon"></a>[`sp_linalg::GEN_TRCON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L341) · `macro` · L341
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l348-sp-linalg-call-trcon"></a>[`sp_linalg::call_trcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L348) · `compiled` · L348
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l349-sp-linalg-call-trcon"></a>[`sp_linalg::call_trcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L349) · `compiled` · L349
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l350-sp-linalg-call-trcon"></a>[`sp_linalg::call_trcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L350) · `compiled` · L350
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l351-sp-linalg-call-trcon"></a>[`sp_linalg::call_trcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L351) · `compiled` · L351
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l354-sp-linalg-gen-trtrs"></a>[`sp_linalg::GEN_TRTRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L354) · `macro` · L354
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l361-sp-linalg-call-trtrs"></a>[`sp_linalg::call_trtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L361) · `compiled` · L361
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l362-sp-linalg-call-trtrs"></a>[`sp_linalg::call_trtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L362) · `compiled` · L362
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l363-sp-linalg-call-trtrs"></a>[`sp_linalg::call_trtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L363) · `compiled` · L363
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l364-sp-linalg-call-trtrs"></a>[`sp_linalg::call_trtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L364) · `compiled` · L364
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l367-sp-linalg-gen-potrf"></a>[`sp_linalg::GEN_POTRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L367) · `macro` · L367
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l374-sp-linalg-call-potrf"></a>[`sp_linalg::call_potrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L374) · `compiled` · L374
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l375-sp-linalg-call-potrf"></a>[`sp_linalg::call_potrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L375) · `compiled` · L375
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l376-sp-linalg-call-potrf"></a>[`sp_linalg::call_potrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L376) · `compiled` · L376
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l377-sp-linalg-call-potrf"></a>[`sp_linalg::call_potrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L377) · `compiled` · L377
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l380-sp-linalg-gen-potri"></a>[`sp_linalg::GEN_POTRI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L380) · `macro` · L380
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l387-sp-linalg-call-potri"></a>[`sp_linalg::call_potri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L387) · `compiled` · L387
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l388-sp-linalg-call-potri"></a>[`sp_linalg::call_potri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L388) · `compiled` · L388
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l389-sp-linalg-call-potri"></a>[`sp_linalg::call_potri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L389) · `compiled` · L389
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l390-sp-linalg-call-potri"></a>[`sp_linalg::call_potri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L390) · `compiled` · L390
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l394-sp-linalg-gen-pocon"></a>[`sp_linalg::GEN_POCON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L394) · `macro` · L394
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l401-sp-linalg-call-pocon"></a>[`sp_linalg::call_pocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L401) · `compiled` · L401
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l402-sp-linalg-call-pocon"></a>[`sp_linalg::call_pocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L402) · `compiled` · L402
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l403-sp-linalg-call-pocon"></a>[`sp_linalg::call_pocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L403) · `compiled` · L403
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l404-sp-linalg-call-pocon"></a>[`sp_linalg::call_pocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L404) · `compiled` · L404
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l407-sp-linalg-gen-potrs"></a>[`sp_linalg::GEN_POTRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L407) · `macro` · L407
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l414-sp-linalg-call-potrs"></a>[`sp_linalg::call_potrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L414) · `compiled` · L414
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l415-sp-linalg-call-potrs"></a>[`sp_linalg::call_potrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L415) · `compiled` · L415
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l416-sp-linalg-call-potrs"></a>[`sp_linalg::call_potrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L416) · `compiled` · L416
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l417-sp-linalg-call-potrs"></a>[`sp_linalg::call_potrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L417) · `compiled` · L417
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l420-sp-linalg-gen-sytrf"></a>[`sp_linalg::GEN_SYTRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L420) · `macro` · L420
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l427-sp-linalg-call-sytrf"></a>[`sp_linalg::call_sytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L427) · `compiled` · L427
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l428-sp-linalg-call-sytrf"></a>[`sp_linalg::call_sytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L428) · `compiled` · L428
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l429-sp-linalg-call-sytrf"></a>[`sp_linalg::call_sytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L429) · `compiled` · L429
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l430-sp-linalg-call-sytrf"></a>[`sp_linalg::call_sytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L430) · `compiled` · L430
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l434-sp-linalg-gen-hetrf"></a>[`sp_linalg::GEN_HETRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L434) · `macro` · L434
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l441-sp-linalg-call-hetrf"></a>[`sp_linalg::call_hetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L441) · `compiled` · L441
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l442-sp-linalg-call-hetrf"></a>[`sp_linalg::call_hetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L442) · `compiled` · L442
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l443-sp-linalg-call-hetrf"></a>[`sp_linalg::call_hetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L443) · `compiled` · L443
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l444-sp-linalg-call-hetrf"></a>[`sp_linalg::call_hetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L444) · `compiled` · L444
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l447-sp-linalg-gen-sytri"></a>[`sp_linalg::GEN_SYTRI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L447) · `macro` · L447
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l454-sp-linalg-call-sytri"></a>[`sp_linalg::call_sytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L454) · `compiled` · L454
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l455-sp-linalg-call-sytri"></a>[`sp_linalg::call_sytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L455) · `compiled` · L455
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l456-sp-linalg-call-sytri"></a>[`sp_linalg::call_sytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L456) · `compiled` · L456
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l457-sp-linalg-call-sytri"></a>[`sp_linalg::call_sytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L457) · `compiled` · L457
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l461-sp-linalg-gen-hetri"></a>[`sp_linalg::GEN_HETRI`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L461) · `macro` · L461
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l468-sp-linalg-call-hetri"></a>[`sp_linalg::call_hetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L468) · `compiled` · L468
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l469-sp-linalg-call-hetri"></a>[`sp_linalg::call_hetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L469) · `compiled` · L469
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l470-sp-linalg-call-hetri"></a>[`sp_linalg::call_hetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L470) · `compiled` · L470
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l471-sp-linalg-call-hetri"></a>[`sp_linalg::call_hetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L471) · `compiled` · L471
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l475-sp-linalg-gen-sycon"></a>[`sp_linalg::GEN_SYCON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L475) · `macro` · L475
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l482-sp-linalg-call-sycon"></a>[`sp_linalg::call_sycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L482) · `compiled` · L482
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l483-sp-linalg-call-sycon"></a>[`sp_linalg::call_sycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L483) · `compiled` · L483
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l485-sp-linalg-gen-sycon-cz"></a>[`sp_linalg::GEN_SYCON_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L485) · `macro` · L485
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l492-sp-linalg-call-sycon"></a>[`sp_linalg::call_sycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L492) · `compiled` · L492
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l493-sp-linalg-call-sycon"></a>[`sp_linalg::call_sycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L493) · `compiled` · L493
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l497-sp-linalg-gen-hecon"></a>[`sp_linalg::GEN_HECON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L497) · `macro` · L497
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l504-sp-linalg-call-hecon"></a>[`sp_linalg::call_hecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L504) · `compiled` · L504
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l505-sp-linalg-call-hecon"></a>[`sp_linalg::call_hecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L505) · `compiled` · L505
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l507-sp-linalg-gen-hecon-cz"></a>[`sp_linalg::GEN_HECON_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L507) · `macro` · L507
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l514-sp-linalg-call-hecon"></a>[`sp_linalg::call_hecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L514) · `compiled` · L514
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l515-sp-linalg-call-hecon"></a>[`sp_linalg::call_hecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L515) · `compiled` · L515
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l518-sp-linalg-gen-sytrs"></a>[`sp_linalg::GEN_SYTRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L518) · `macro` · L518
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l525-sp-linalg-call-sytrs"></a>[`sp_linalg::call_sytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L525) · `compiled` · L525
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l526-sp-linalg-call-sytrs"></a>[`sp_linalg::call_sytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L526) · `compiled` · L526
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l527-sp-linalg-call-sytrs"></a>[`sp_linalg::call_sytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L527) · `compiled` · L527
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l528-sp-linalg-call-sytrs"></a>[`sp_linalg::call_sytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L528) · `compiled` · L528
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l532-sp-linalg-gen-hetrs"></a>[`sp_linalg::GEN_HETRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L532) · `macro` · L532
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l539-sp-linalg-call-hetrs"></a>[`sp_linalg::call_hetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L539) · `compiled` · L539
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l540-sp-linalg-call-hetrs"></a>[`sp_linalg::call_hetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L540) · `compiled` · L540
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l541-sp-linalg-call-hetrs"></a>[`sp_linalg::call_hetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L541) · `compiled` · L541
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l542-sp-linalg-call-hetrs"></a>[`sp_linalg::call_hetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L542) · `compiled` · L542
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l545-sp-linalg-gen-gttrf"></a>[`sp_linalg::GEN_GTTRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L545) · `macro` · L545
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l552-sp-linalg-call-gttrf"></a>[`sp_linalg::call_gttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L552) · `compiled` · L552
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l553-sp-linalg-call-gttrf"></a>[`sp_linalg::call_gttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L553) · `compiled` · L553
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l554-sp-linalg-call-gttrf"></a>[`sp_linalg::call_gttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L554) · `compiled` · L554
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l555-sp-linalg-call-gttrf"></a>[`sp_linalg::call_gttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L555) · `compiled` · L555
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l558-sp-linalg-gen-gttrs"></a>[`sp_linalg::GEN_GTTRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L558) · `macro` · L558
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l565-sp-linalg-call-gttrs"></a>[`sp_linalg::call_gttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L565) · `compiled` · L565
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l566-sp-linalg-call-gttrs"></a>[`sp_linalg::call_gttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L566) · `compiled` · L566
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l567-sp-linalg-call-gttrs"></a>[`sp_linalg::call_gttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L567) · `compiled` · L567
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l568-sp-linalg-call-gttrs"></a>[`sp_linalg::call_gttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L568) · `compiled` · L568
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l571-sp-linalg-gen-gtcon"></a>[`sp_linalg::GEN_GTCON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L571) · `macro` · L571
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l578-sp-linalg-call-gtcon"></a>[`sp_linalg::call_gtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L578) · `compiled` · L578
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l579-sp-linalg-call-gtcon"></a>[`sp_linalg::call_gtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L579) · `compiled` · L579
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l583-sp-linalg-gen-gtcon-cz"></a>[`sp_linalg::GEN_GTCON_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L583) · `macro` · L583
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l590-sp-linalg-call-gtcon"></a>[`sp_linalg::call_gtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L590) · `compiled` · L590
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l591-sp-linalg-call-gtcon"></a>[`sp_linalg::call_gtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L591) · `compiled` · L591
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l594-sp-linalg-gen-gbtrf"></a>[`sp_linalg::GEN_GBTRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L594) · `macro` · L594
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l601-sp-linalg-call-gbtrf"></a>[`sp_linalg::call_gbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L601) · `compiled` · L601
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l602-sp-linalg-call-gbtrf"></a>[`sp_linalg::call_gbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L602) · `compiled` · L602
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l603-sp-linalg-call-gbtrf"></a>[`sp_linalg::call_gbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L603) · `compiled` · L603
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l604-sp-linalg-call-gbtrf"></a>[`sp_linalg::call_gbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L604) · `compiled` · L604
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l607-sp-linalg-gen-gbtrs"></a>[`sp_linalg::GEN_GBTRS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L607) · `macro` · L607
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l614-sp-linalg-call-gbtrs"></a>[`sp_linalg::call_gbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L614) · `compiled` · L614
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l615-sp-linalg-call-gbtrs"></a>[`sp_linalg::call_gbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L615) · `compiled` · L615
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l616-sp-linalg-call-gbtrs"></a>[`sp_linalg::call_gbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L616) · `compiled` · L616
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l617-sp-linalg-call-gbtrs"></a>[`sp_linalg::call_gbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L617) · `compiled` · L617
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l621-sp-linalg-gen-gbcon"></a>[`sp_linalg::GEN_GBCON`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L621) · `macro` · L621
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l628-sp-linalg-call-gbcon"></a>[`sp_linalg::call_gbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L628) · `compiled` · L628
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l629-sp-linalg-call-gbcon"></a>[`sp_linalg::call_gbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L629) · `compiled` · L629
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l633-sp-linalg-gen-gbcon-cz"></a>[`sp_linalg::GEN_GBCON_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L633) · `macro` · L633
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l640-sp-linalg-call-gbcon"></a>[`sp_linalg::call_gbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L640) · `compiled` · L640
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l641-sp-linalg-call-gbcon"></a>[`sp_linalg::call_gbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L641) · `compiled` · L641
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l644-sp-linalg-gen-geqrf"></a>[`sp_linalg::GEN_GEQRF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L644) · `macro` · L644
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l651-sp-linalg-call-geqrf"></a>[`sp_linalg::call_geqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L651) · `compiled` · L651
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l652-sp-linalg-call-geqrf"></a>[`sp_linalg::call_geqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L652) · `compiled` · L652
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l653-sp-linalg-call-geqrf"></a>[`sp_linalg::call_geqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L653) · `compiled` · L653
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l654-sp-linalg-call-geqrf"></a>[`sp_linalg::call_geqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L654) · `compiled` · L654
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l658-sp-linalg-gen-geqp3"></a>[`sp_linalg::GEN_GEQP3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L658) · `macro` · L658
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l665-sp-linalg-call-geqp3"></a>[`sp_linalg::call_geqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L665) · `compiled` · L665
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l666-sp-linalg-call-geqp3"></a>[`sp_linalg::call_geqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L666) · `compiled` · L666
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l669-sp-linalg-gen-geqp3-cz"></a>[`sp_linalg::GEN_GEQP3_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L669) · `macro` · L669
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l676-sp-linalg-call-geqp3"></a>[`sp_linalg::call_geqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L676) · `compiled` · L676
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l677-sp-linalg-call-geqp3"></a>[`sp_linalg::call_geqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L677) · `compiled` · L677
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l681-sp-linalg-gen-or-un-gqr"></a>[`sp_linalg::GEN_OR_UN_GQR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L681) · `macro` · L681
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l688-sp-linalg-call-or-un-gqr"></a>[`sp_linalg::call_or_un_gqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L688) · `compiled` · L688
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l689-sp-linalg-call-or-un-gqr"></a>[`sp_linalg::call_or_un_gqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L689) · `compiled` · L689
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l690-sp-linalg-call-or-un-gqr"></a>[`sp_linalg::call_or_un_gqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L690) · `compiled` · L690
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l691-sp-linalg-call-or-un-gqr"></a>[`sp_linalg::call_or_un_gqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L691) · `compiled` · L691
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l705-sp-linalg-call-gesvd"></a>[`sp_linalg::call_gesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L705) · `cpp` · L705
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l713-sp-linalg-call-gesvd"></a>[`sp_linalg::call_gesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L713) · `cpp` · L713
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l721-sp-linalg-call-gesvd"></a>[`sp_linalg::call_gesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L721) · `cpp` · L721
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l729-sp-linalg-call-gesvd"></a>[`sp_linalg::call_gesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L729) · `cpp` · L729
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l748-sp-linalg-call-gesdd"></a>[`sp_linalg::call_gesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L748) · `cpp` · L748
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l755-sp-linalg-call-gesdd"></a>[`sp_linalg::call_gesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L755) · `cpp` · L755
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l762-sp-linalg-call-gesdd"></a>[`sp_linalg::call_gesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L762) · `cpp` · L762
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l769-sp-linalg-call-gesdd"></a>[`sp_linalg::call_gesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L769) · `cpp` · L769
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l778-sp-linalg-gen-gelss-sd"></a>[`sp_linalg::GEN_GELSS_SD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L778) · `macro` · L778
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l785-sp-linalg-call-gelss"></a>[`sp_linalg::call_gelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L785) · `compiled` · L785
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l786-sp-linalg-call-gelss"></a>[`sp_linalg::call_gelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L786) · `compiled` · L786
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l789-sp-linalg-gen-gelss-cz"></a>[`sp_linalg::GEN_GELSS_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L789) · `macro` · L789
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l796-sp-linalg-call-gelss"></a>[`sp_linalg::call_gelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L796) · `compiled` · L796
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l797-sp-linalg-call-gelss"></a>[`sp_linalg::call_gelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L797) · `compiled` · L797
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l801-sp-linalg-gen-gelsd-sd"></a>[`sp_linalg::GEN_GELSD_SD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L801) · `macro` · L801
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l808-sp-linalg-call-gelsd"></a>[`sp_linalg::call_gelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L808) · `compiled` · L808
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l809-sp-linalg-call-gelsd"></a>[`sp_linalg::call_gelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L809) · `compiled` · L809
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l812-sp-linalg-gen-gelsd-cz"></a>[`sp_linalg::GEN_GELSD_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L812) · `macro` · L812
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l819-sp-linalg-call-gelsd"></a>[`sp_linalg::call_gelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L819) · `compiled` · L819
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l820-sp-linalg-call-gelsd"></a>[`sp_linalg::call_gelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L820) · `compiled` · L820
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l824-sp-linalg-gen-gelsy-sd"></a>[`sp_linalg::GEN_GELSY_SD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L824) · `macro` · L824
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l831-sp-linalg-call-gelsy"></a>[`sp_linalg::call_gelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L831) · `compiled` · L831
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l832-sp-linalg-call-gelsy"></a>[`sp_linalg::call_gelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L832) · `compiled` · L832
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l835-sp-linalg-gen-gelsy-cz"></a>[`sp_linalg::GEN_GELSY_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L835) · `macro` · L835
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l842-sp-linalg-call-gelsy"></a>[`sp_linalg::call_gelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L842) · `compiled` · L842
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l843-sp-linalg-call-gelsy"></a>[`sp_linalg::call_gelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L843) · `compiled` · L843
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l862-sp-linalg-gen-geev-sd"></a>[`sp_linalg::GEN_GEEV_SD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L862) · `macro` · L862
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l869-sp-linalg-call-geev"></a>[`sp_linalg::call_geev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L869) · `compiled` · L869
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l870-sp-linalg-call-geev"></a>[`sp_linalg::call_geev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L870) · `compiled` · L870
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l872-sp-linalg-gen-geev-cz"></a>[`sp_linalg::GEN_GEEV_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L872) · `macro` · L872
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l880-sp-linalg-call-geev"></a>[`sp_linalg::call_geev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L880) · `compiled` · L880
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l881-sp-linalg-call-geev"></a>[`sp_linalg::call_geev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L881) · `compiled` · L881
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l889-gen-ggev-sd"></a>[`GEN_GGEV_SD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L889) · `macro` · L889
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l896-sp-linalg-call-ggev"></a>[`sp_linalg::call_ggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L896) · `compiled` · L896
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l897-sp-linalg-call-ggev"></a>[`sp_linalg::call_ggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L897) · `compiled` · L897
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l900-gen-ggev-cz"></a>[`GEN_GGEV_CZ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L900) · `macro` · L900
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l907-sp-linalg-call-ggev"></a>[`sp_linalg::call_ggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L907) · `compiled` · L907
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l908-sp-linalg-call-ggev"></a>[`sp_linalg::call_ggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L908) · `compiled` · L908
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l949-init-status"></a>[`init_status`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L949) · `cpp` · L949
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l973-detect-problems"></a>[`_detect_problems`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L973) · `cpp` · L973
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1006-calc-lwork"></a>[`_calc_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1006) · `cpp` · L1006
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1034-compute-slice-ptr"></a>[`compute_slice_ptr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1034) · `cpp` · L1034
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1050-copy-slice"></a>[`copy_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1050) · `cpp` · L1050
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1069-copy-slice-f"></a>[`copy_slice_F`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1069) · `cpp` · L1069
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1090-copy-slice-f-to-c"></a>[`copy_slice_F_to_C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1090) · `cpp` · L1090
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1121-copy-triangle-to-c"></a>[`copy_triangle_to_C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1121) · `cpp` · L1121
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1144-norm1"></a>[`norm1_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1144) · `cpp` · L1144
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1165-norm1-sym-herm-upper"></a>[`norm1_sym_herm_upper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1165) · `cpp` · L1165
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1196-norm1-sym-herm-lower"></a>[`norm1_sym_herm_lower`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1196) · `cpp` · L1196
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1225-norm1-sym-herm"></a>[`norm1_sym_herm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1225) · `cpp` · L1225
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1235-norm1-tridiag"></a>[`norm1_tridiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1235) · `cpp` · L1235
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1267-norm1-banded"></a>[`norm1_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1267) · `cpp` · L1267
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1306-bandwidth"></a>[`bandwidth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1306) · `cpp` · L1306
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1345-bandwidth-strided"></a>[`bandwidth_strided`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1345) · `cpp` · L1345
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1373-detect-bandwidths"></a>[`detect_bandwidths`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1373) · `cpp` · L1373
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1387-is-sym-or-herm"></a>[`is_sym_or_herm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1387) · `cpp` · L1387
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1411-swap-cf"></a>[`swap_cf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1411) · `cpp` · L1411
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1450-fill-other-triangle"></a>[`fill_other_triangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1450) · `cpp` · L1450
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1469-fill-other-triangle-noconj"></a>[`fill_other_triangle_noconj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1469) · `cpp` · L1469
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1496-to-tridiag"></a>[`to_tridiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1496) · `cpp` · L1496
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1522-to-banded"></a>[`to_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1522) · `cpp` · L1522
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1550-zero-other-triangle"></a>[`zero_other_triangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1550) · `cpp` · L1550
- [ ] <a id="scipy-linalg-src-_common_array_utils-hh-l1573-nan-matrix"></a>[`nan_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_common_array_utils.hh#L1573) · `cpp` · L1573

<a id="file-scipy-linalg-src-_linalg_cholesky-hh"></a>

## [`scipy/linalg/src/_linalg_cholesky.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_cholesky.hh)

- [ ] <a id="scipy-linalg-src-_linalg_cholesky-hh-l5-sp-linalg-cholesky"></a>[`sp_linalg::_cholesky`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_cholesky.hh#L5) · `cpp` · L5

<a id="file-scipy-linalg-src-_linalg_eig-hh"></a>

## [`scipy/linalg/src/_linalg_eig.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_eig.hh)

- [ ] <a id="scipy-linalg-src-_linalg_eig-hh-l14-sp-linalg-transform-eigvecs"></a>[`sp_linalg::transform_eigvecs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_eig.hh#L14) · `cpp` · L14
- [ ] <a id="scipy-linalg-src-_linalg_eig-hh-l39-sp-linalg-reg-eig"></a>[`sp_linalg::_reg_eig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_eig.hh#L39) · `cpp` · L39
- [ ] <a id="scipy-linalg-src-_linalg_eig-hh-l212-sp-linalg-gen-eig"></a>[`sp_linalg::_gen_eig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_eig.hh#L212) · `cpp` · L212
- [ ] <a id="scipy-linalg-src-_linalg_eig-hh-l416-sp-linalg-eig"></a>[`sp_linalg::_eig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_eig.hh#L416) · `cpp` · L416

<a id="file-scipy-linalg-src-_linalg_inv-hh"></a>

## [`scipy/linalg/src/_linalg_inv.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh)

- [ ] <a id="scipy-linalg-src-_linalg_inv-hh-l18-sp-linalg-invert-slice-general"></a>[`sp_linalg::invert_slice_general`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh#L18) · `cpp` · L18
- [ ] <a id="scipy-linalg-src-_linalg_inv-hh-l56-sp-linalg-invert-slice-cholesky"></a>[`sp_linalg::invert_slice_cholesky`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh#L56) · `cpp` · L56
- [ ] <a id="scipy-linalg-src-_linalg_inv-hh-l91-sp-linalg-invert-slice-sym-herm"></a>[`sp_linalg::invert_slice_sym_herm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh#L91) · `cpp` · L91
- [ ] <a id="scipy-linalg-src-_linalg_inv-hh-l139-sp-linalg-invert-slice-triangular"></a>[`sp_linalg::invert_slice_triangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh#L139) · `cpp` · L139
- [ ] <a id="scipy-linalg-src-_linalg_inv-hh-l166-sp-linalg-invert-slice-diagonal"></a>[`sp_linalg::invert_slice_diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh#L166) · `cpp` · L166
- [ ] <a id="scipy-linalg-src-_linalg_inv-hh-l200-sp-linalg-inverse"></a>[`sp_linalg::_inverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_inv.hh#L200) · `cpp` · L200

<a id="file-scipy-linalg-src-_linalg_lstsq-hh"></a>

## [`scipy/linalg/src/_linalg_lstsq.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lstsq.hh)

- [ ] <a id="scipy-linalg-src-_linalg_lstsq-hh-l8-sp-linalg-lstsq-gelss"></a>[`sp_linalg::_lstsq_gelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lstsq.hh#L8) · `cpp` · L8
- [ ] <a id="scipy-linalg-src-_linalg_lstsq-hh-l165-sp-linalg-lstsq-gelsd"></a>[`sp_linalg::_lstsq_gelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lstsq.hh#L165) · `cpp` · L165
- [ ] <a id="scipy-linalg-src-_linalg_lstsq-hh-l327-sp-linalg-lstsq-gelsy"></a>[`sp_linalg::_lstsq_gelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lstsq.hh#L327) · `cpp` · L327
- [ ] <a id="scipy-linalg-src-_linalg_lstsq-hh-l484-sp-linalg-lstsq"></a>[`sp_linalg::_lstsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lstsq.hh#L484) · `cpp` · L484

<a id="file-scipy-linalg-src-_linalg_lu_det-hh"></a>

## [`scipy/linalg/src/_linalg_lu_det.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh)

- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l38-sp-linalg-getrf"></a>[`sp_linalg::getrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L38) · `cpp` · L38
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l88-sp-linalg-copy-strided-to-f"></a>[`sp_linalg::copy_strided_to_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L88) · `cpp` · L88
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l107-sp-linalg-ipiv-to-perm"></a>[`sp_linalg::ipiv_to_perm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L107) · `cpp` · L107
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l132-sp-linalg-permute-rows"></a>[`sp_linalg::permute_rows`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L132) · `cpp` · L132
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l169-sp-linalg-lu-decompose"></a>[`sp_linalg::lu_decompose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L169) · `cpp` · L169
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l230-sp-linalg-lu-dispatch"></a>[`sp_linalg::lu_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L230) · `cpp` · L230
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l296-sp-linalg-det-from-lu"></a>[`sp_linalg::det_from_lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L296) · `cpp` · L296
- [ ] <a id="scipy-linalg-src-_linalg_lu_det-hh-l348-sp-linalg-det-dispatch"></a>[`sp_linalg::det_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_lu_det.hh#L348) · `cpp` · L348

<a id="file-scipy-linalg-src-_linalg_qr-hh"></a>

## [`scipy/linalg/src/_linalg_qr.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_qr.hh)

- [ ] <a id="scipy-linalg-src-_linalg_qr-hh-l8-sp-linalg-qr"></a>[`sp_linalg::_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_qr.hh#L8) · `cpp` · L8

<a id="file-scipy-linalg-src-_linalg_solve-hh"></a>

## [`scipy/linalg/src/_linalg_solve.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh)

- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l17-sp-linalg-solve-slice-general"></a>[`sp_linalg::solve_slice_general`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L17) · `cpp` · L17
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l53-sp-linalg-solve-slice-triangular"></a>[`sp_linalg::solve_slice_triangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L53) · `cpp` · L53
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l79-sp-linalg-solve-slice-cholesky"></a>[`sp_linalg::solve_slice_cholesky`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L79) · `cpp` · L79
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l114-sp-linalg-solve-slice-sym-herm"></a>[`sp_linalg::solve_slice_sym_herm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L114) · `cpp` · L114
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l161-sp-linalg-solve-slice-tridiag"></a>[`sp_linalg::solve_slice_tridiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L161) · `cpp` · L161
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l208-sp-linalg-solve-slice-banded"></a>[`sp_linalg::solve_slice_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L208) · `cpp` · L208
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l245-sp-linalg-solve-slice-diagonal"></a>[`sp_linalg::solve_slice_diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L245) · `cpp` · L245
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l284-sp-linalg-solve-assume-banded"></a>[`sp_linalg::_solve_assume_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L284) · `cpp` · L284
- [ ] <a id="scipy-linalg-src-_linalg_solve-hh-l426-sp-linalg-solve"></a>[`sp_linalg::_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_solve.hh#L426) · `cpp` · L426

<a id="file-scipy-linalg-src-_linalg_svd-hh"></a>

## [`scipy/linalg/src/_linalg_svd.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_svd.hh)

- [ ] <a id="scipy-linalg-src-_linalg_svd-hh-l13-sp-linalg-u-vh-shapes"></a>[`sp_linalg::u_vh_shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_svd.hh#L13) · `cpp` · L13
- [ ] <a id="scipy-linalg-src-_linalg_svd-hh-l47-sp-linalg-svd-gesdd"></a>[`sp_linalg::_svd_gesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_svd.hh#L47) · `cpp` · L47
- [ ] <a id="scipy-linalg-src-_linalg_svd-hh-l211-sp-linalg-svd-gesvd"></a>[`sp_linalg::_svd_gesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_svd.hh#L211) · `cpp` · L211
- [ ] <a id="scipy-linalg-src-_linalg_svd-hh-l357-sp-linalg-svd"></a>[`sp_linalg::_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_linalg_svd.hh#L357) · `cpp` · L357

<a id="file-scipy-linalg-src-_matfuncs_expm-c"></a>

## [`scipy/linalg/src/_matfuncs_expm.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c)

- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l17-snorm1"></a>[`snorm1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L17) · `c` · L17
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l30-dnorm1"></a>[`dnorm1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L30) · `c` · L30
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l43-cnorm1"></a>[`cnorm1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L43) · `c` · L43
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l56-znorm1"></a>[`znorm1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L56) · `c` · L56
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l69-snorm1est"></a>[`snorm1est`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L69) · `c` · L69
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l105-dnorm1est"></a>[`dnorm1est`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L105) · `c` · L105
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l141-cnorm1est"></a>[`cnorm1est`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L141) · `c` · L141
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l174-znorm1est"></a>[`znorm1est`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L174) · `c` · L174
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l211-pick-pade-structure-s"></a>[`pick_pade_structure_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L211) · `c` · L211
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l427-pick-pade-structure-d"></a>[`pick_pade_structure_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L427) · `c` · L427
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l643-pick-pade-structure-c"></a>[`pick_pade_structure_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L643) · `c` · L643
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l869-pick-pade-structure-z"></a>[`pick_pade_structure_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L869) · `c` · L869
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l1101-pade-uv-calc-s"></a>[`pade_UV_calc_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L1101) · `c` · L1101
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l1316-pade-uv-calc-d"></a>[`pade_UV_calc_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L1316) · `c` · L1316
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l1534-pade-uv-calc-c"></a>[`pade_UV_calc_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L1534) · `c` · L1534
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l1870-pade-uv-calc-z"></a>[`pade_UV_calc_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L1870) · `c` · L1870
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l2199-matrix-exponential-s"></a>[`matrix_exponential_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L2199) · `c` · L2199
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l2356-matrix-exponential-d"></a>[`matrix_exponential_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L2356) · `c` · L2356
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l2513-matrix-exponential-c"></a>[`matrix_exponential_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L2513) · `c` · L2513
- [ ] <a id="scipy-linalg-src-_matfuncs_expm-c-l2718-matrix-exponential-z"></a>[`matrix_exponential_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_expm.c#L2718) · `c` · L2718

<a id="file-scipy-linalg-src-_matfuncs_sqrtm-c"></a>

## [`scipy/linalg/src/_matfuncs_sqrtm.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c)

- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l7-zebra-pattern-s"></a>[`zebra_pattern_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L7) · `c` · L7
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l8-zebra-pattern-d"></a>[`zebra_pattern_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L8) · `c` · L8
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l10-matrix-squareroot-s"></a>[`matrix_squareroot_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L10) · `c` · L10
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l311-matrix-squareroot-d"></a>[`matrix_squareroot_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L311) · `c` · L311
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l504-matrix-squareroot-c"></a>[`matrix_squareroot_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L504) · `c` · L504
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l606-matrix-squareroot-z"></a>[`matrix_squareroot_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L606) · `c` · L606
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l727-sqrtm-recursion-s"></a>[`sqrtm_recursion_s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L727) · `c` · L727
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l818-sqrtm-recursion-d"></a>[`sqrtm_recursion_d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L818) · `c` · L818
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l909-sqrtm-recursion-c"></a>[`sqrtm_recursion_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L909) · `c` · L909
- [ ] <a id="scipy-linalg-src-_matfuncs_sqrtm-c-l983-sqrtm-recursion-z"></a>[`sqrtm_recursion_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_matfuncs_sqrtm.c#L983) · `c` · L983

<a id="file-scipy-linalg-src-_npymath-hh"></a>

## [`scipy/linalg/src/_npymath.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh)

- [ ] <a id="scipy-linalg-src-_npymath-hh-l100-sp-linalg-detail-real-part"></a>[`sp_linalg::detail::real_part`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L100) · `cpp` · L100
- [ ] <a id="scipy-linalg-src-_npymath-hh-l101-sp-linalg-detail-real-part"></a>[`sp_linalg::detail::real_part`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L101) · `cpp` · L101
- [ ] <a id="scipy-linalg-src-_npymath-hh-l102-sp-linalg-detail-real-part"></a>[`sp_linalg::detail::real_part`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L102) · `cpp` · L102
- [ ] <a id="scipy-linalg-src-_npymath-hh-l103-sp-linalg-detail-real-part"></a>[`sp_linalg::detail::real_part`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L103) · `cpp` · L103
- [ ] <a id="scipy-linalg-src-_npymath-hh-l106-sp-linalg-detail-conj"></a>[`sp_linalg::detail::conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L106) · `cpp` · L106
- [ ] <a id="scipy-linalg-src-_npymath-hh-l107-sp-linalg-detail-conj"></a>[`sp_linalg::detail::conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L107) · `cpp` · L107
- [ ] <a id="scipy-linalg-src-_npymath-hh-l108-sp-linalg-detail-conj"></a>[`sp_linalg::detail::conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L108) · `cpp` · L108
- [ ] <a id="scipy-linalg-src-_npymath-hh-l109-sp-linalg-detail-conj"></a>[`sp_linalg::detail::conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L109) · `cpp` · L109
- [ ] <a id="scipy-linalg-src-_npymath-hh-l113-sp-linalg-detail-cpack"></a>[`sp_linalg::detail::cpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L113) · `cpp` · L113
- [ ] <a id="scipy-linalg-src-_npymath-hh-l114-sp-linalg-detail-cpack"></a>[`sp_linalg::detail::cpack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L114) · `cpp` · L114
- [ ] <a id="scipy-linalg-src-_npymath-hh-l124-operator"></a>[`operator<<`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L124) · `cpp` · L124
- [ ] <a id="scipy-linalg-src-_npymath-hh-l128-operator"></a>[`operator<<`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/src/_npymath.hh#L128) · `cpp` · L128
