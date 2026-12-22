# `_lib`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`_lib/__init__.py`](#file-scipy-_lib-__init__-py) · [`_lib/_array_api.py`](#file-scipy-_lib-_array_api-py) · [`_lib/_array_api_docs_tables.py`](#file-scipy-_lib-_array_api_docs_tables-py) · [`_lib/_array_api_no_0d.py`](#file-scipy-_lib-_array_api_no_0d-py) · [`_lib/_array_api_override.py`](#file-scipy-_lib-_array_api_override-py) · [`_lib/_bunch.py`](#file-scipy-_lib-_bunch-py)

[`_lib/_ccallback.py`](#file-scipy-_lib-_ccallback-py) · [`_lib/_ccallback_c.pxd`](#file-scipy-_lib-_ccallback_c-pxd) · [`_lib/_ccallback_c.pyx`](#file-scipy-_lib-_ccallback_c-pyx) · [`_lib/_disjoint_set.py`](#file-scipy-_lib-_disjoint_set-py) · [`_lib/_docscrape.py`](#file-scipy-_lib-_docscrape-py) · [`_lib/_elementwise_iterative_method.py`](#file-scipy-_lib-_elementwise_iterative_method-py)

[`_lib/_fpumode.c`](#file-scipy-_lib-_fpumode-c) · [`_lib/_gcutils.py`](#file-scipy-_lib-_gcutils-py) · [`_lib/_public_api.py`](#file-scipy-_lib-_public_api-py) · [`_lib/_sparse.py`](#file-scipy-_lib-_sparse-py) · [`_lib/_test_deprecation_call.pyx`](#file-scipy-_lib-_test_deprecation_call-pyx) · [`_lib/_test_deprecation_def.pxd`](#file-scipy-_lib-_test_deprecation_def-pxd)

[`_lib/_test_deprecation_def.pyx`](#file-scipy-_lib-_test_deprecation_def-pyx) · [`_lib/_testutils.py`](#file-scipy-_lib-_testutils-py) · [`_lib/_util.py`](#file-scipy-_lib-_util-py) · [`_lib/ccallback.pxd`](#file-scipy-_lib-ccallback-pxd) · [`_lib/deprecation.py`](#file-scipy-_lib-deprecation-py) · [`_lib/doccer.py`](#file-scipy-_lib-doccer-py)

[`_lib/messagestream.pxd`](#file-scipy-_lib-messagestream-pxd) · [`_lib/messagestream.pyx`](#file-scipy-_lib-messagestream-pyx) · [`_lib/uarray.py`](#file-scipy-_lib-uarray-py)

<a id="file-scipy-_lib-__init__-py"></a>

## [`scipy/_lib/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-_lib-_array_api-py"></a>

## [`scipy/_lib/_array_api.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py)

- [ ] <a id="scipy-_lib-_array_api-py-l70-check-finite"></a>[`_check_finite`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L70) · `function` · L70
- [ ] <a id="scipy-_lib-_array_api-py-l76-asarray"></a>[`_asarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L76) · `function` · L76
- [ ] <a id="scipy-_lib-_array_api-py-l123-xp-copy"></a>[`xp_copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L123) · `function` · L123
- [ ] <a id="scipy-_lib-_array_api-py-l151-xp-copy-to-numpy"></a>[`_xp_copy_to_numpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L151) · `function` · L151
- [ ] <a id="scipy-_lib-_array_api-py-l196-default-xp"></a>[`default_xp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L196) · `function` · L196
- [ ] <a id="scipy-_lib-_array_api-py-l212-eager-warns"></a>[`eager_warns`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L212) · `function` · L212
- [ ] <a id="scipy-_lib-_array_api-py-l224-strict-check"></a>[`_strict_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L224) · `function` · L224
- [ ] <a id="scipy-_lib-_array_api-py-l264-assert-matching-namespace"></a>[`_assert_matching_namespace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L264) · `function` · L264
- [ ] <a id="scipy-_lib-_array_api-py-l282-xp-assert-equal"></a>[`xp_assert_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L282) · `function` · L282
- [ ] <a id="scipy-_lib-_array_api-py-l304-xp-assert-close"></a>[`xp_assert_close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L304) · `function` · L304
- [ ] <a id="scipy-_lib-_array_api-py-l336-xp-assert-close-nulp"></a>[`xp_assert_close_nulp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L336) · `function` · L336
- [ ] <a id="scipy-_lib-_array_api-py-l351-assert-less"></a>[`_assert_less`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L351) · `function` · L351
- [ ] <a id="scipy-_lib-_array_api-py-l365-xp-assert-less"></a>[`xp_assert_less`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L365) · `function` · L365
- [ ] <a id="scipy-_lib-_array_api-py-l378-xp-assert-less-equal"></a>[`xp_assert_less_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L378) · `function` · L378
- [ ] <a id="scipy-_lib-_array_api-py-l398-assert-array-almost-equal"></a>[`assert_array_almost_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L398) · `function` · L398
- [ ] <a id="scipy-_lib-_array_api-py-l407-assert-almost-equal"></a>[`assert_almost_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L407) · `function` · L407
- [ ] <a id="scipy-_lib-_array_api-py-l416-xp-unsupported-param-msg"></a>[`xp_unsupported_param_msg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L416) · `function` · L416
- [ ] <a id="scipy-_lib-_array_api-py-l420-is-complex"></a>[`is_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L420) · `function` · L420
- [ ] <a id="scipy-_lib-_array_api-py-l424-get-native-namespace-name"></a>[`get_native_namespace_name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L424) · `function` · L424
- [ ] <a id="scipy-_lib-_array_api-py-l430-scipy-namespace-for"></a>[`scipy_namespace_for`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L430) · `function` · L430
- [ ] <a id="scipy-_lib-_array_api-py-l453-xp-vector-norm"></a>[`xp_vector_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L453) · `function` · L453
- [ ] <a id="scipy-_lib-_array_api-py-l479-xp-ravel"></a>[`xp_ravel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L479) · `function` · L479
- [ ] <a id="scipy-_lib-_array_api-py-l487-xp-swapaxes"></a>[`xp_swapaxes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L487) · `function` · L487
- [ ] <a id="scipy-_lib-_array_api-py-l497-xp-result-type"></a>[`xp_result_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L497) · `function` · L497
- [ ] <a id="scipy-_lib-_array_api-py-l548-xp-promote"></a>[`xp_promote`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L548) · `function` · L548
- [ ] <a id="scipy-_lib-_array_api-py-l616-xp-float-to-complex"></a>[`xp_float_to_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L616) · `function` · L616
- [ ] <a id="scipy-_lib-_array_api-py-l630-xp-default-dtype"></a>[`xp_default_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L630) · `function` · L630
- [ ] <a id="scipy-_lib-_array_api-py-l641-xp-result-device"></a>[`xp_result_device`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L641) · `function` · L641
- [ ] <a id="scipy-_lib-_array_api-py-l656-concat-1d"></a>[`concat_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L656) · `function` · L656
- [ ] <a id="scipy-_lib-_array_api-py-l667-is-marray"></a>[`is_marray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L667) · `function` · L667
- [ ] <a id="scipy-_lib-_array_api-py-l672-count-nonmasked"></a>[`_count_nonmasked`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L672) · `function` · L672
- [ ] <a id="scipy-_lib-_array_api-py-l684-share-masks"></a>[`_share_masks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L684) · `function` · L684
- [ ] <a id="scipy-_lib-_array_api-py-l691-masked-apply"></a>[`_masked_apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L691) · `function` · L691
- [ ] <a id="scipy-_lib-_array_api-py-l715-xpsphinxcapability"></a>[`_XPSphinxCapability`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L715) · `class` · L715
- [ ] <a id="scipy-_lib-_array_api-py-l720-xpsphinxcapability-render"></a>[`_XPSphinxCapability._render`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L720) · `method` · L720
- [ ] <a id="scipy-_lib-_array_api-py-l731-xpsphinxcapability-str"></a>[`_XPSphinxCapability.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L731) · `method` · L731
- [ ] <a id="scipy-_lib-_array_api-py-l737-make-sphinx-capabilities"></a>[`_make_sphinx_capabilities`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L737) · `function` · L737
- [ ] <a id="scipy-_lib-_array_api-py-l799-make-capabilities-note"></a>[`_make_capabilities_note`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L799) · `function` · L799
- [ ] <a id="scipy-_lib-_array_api-py-l847-xp-capabilities"></a>[`xp_capabilities`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L847) · `function` · L847
- [ ] <a id="scipy-_lib-_array_api-py-l930-xp-capabilities-decorator"></a>[`xp_capabilities.decorator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L930) · `nested` · L930
- [ ] <a id="scipy-_lib-_array_api-py-l950-make-xp-test-case"></a>[`make_xp_test_case`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L950) · `function` · L950
- [ ] <a id="scipy-_lib-_array_api-py-l1014-make-xp-test-case-lambda-12"></a>[`make_xp_test_case.<lambda:12>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L1014) · `lambda` · L1014
- [ ] <a id="scipy-_lib-_array_api-py-l1014-make-xp-test-case-lambda-42"></a>[`make_xp_test_case.<lambda:42>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L1014) · `lambda` · L1014
- [ ] <a id="scipy-_lib-_array_api-py-l1017-make-xp-pytest-param"></a>[`make_xp_pytest_param`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L1017) · `function` · L1017
- [ ] <a id="scipy-_lib-_array_api-py-l1091-make-xp-pytest-marks"></a>[`make_xp_pytest_marks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L1091) · `function` · L1091
- [ ] <a id="scipy-_lib-_array_api-py-l1175-xp-device-type"></a>[`xp_device_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L1175) · `function` · L1175
- [ ] <a id="scipy-_lib-_array_api-py-l1192-xp-isscalar"></a>[`xp_isscalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api.py#L1192) · `function` · L1192

<a id="file-scipy-_lib-_array_api_docs_tables-py"></a>

## [`scipy/_lib/_array_api_docs_tables.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py)

- [ ] <a id="scipy-_lib-_array_api_docs_tables-py-l77-backendsupportstatus"></a>[`BackendSupportStatus`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py#L77) · `class` · L77
- [ ] <a id="scipy-_lib-_array_api_docs_tables-py-l84-process-capabilities-table-entry"></a>[`_process_capabilities_table_entry`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py#L84) · `function` · L84
- [ ] <a id="scipy-_lib-_array_api_docs_tables-py-l176-is-inherently-out-of-scope"></a>[`is_inherently_out_of_scope`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py#L176) · `function` · L176
- [ ] <a id="scipy-_lib-_array_api_docs_tables-py-l186-make-flat-capabilities-table"></a>[`make_flat_capabilities_table`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py#L186) · `function` · L186
- [ ] <a id="scipy-_lib-_array_api_docs_tables-py-l251-calculate-table-statistics"></a>[`calculate_table_statistics`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py#L251) · `function` · L251
- [ ] <a id="scipy-_lib-_array_api_docs_tables-py-l275-calculate-table-statistics-lambda-27"></a>[`calculate_table_statistics.<lambda:27>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_docs_tables.py#L275) · `lambda` · L275

<a id="file-scipy-_lib-_array_api_no_0d-py"></a>

## [`scipy/_lib/_array_api_no_0d.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py)

- [ ] <a id="scipy-_lib-_array_api_no_0d-py-l35-check-scalar"></a>[`_check_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py#L35) · `function` · L35
- [ ] <a id="scipy-_lib-_array_api_no_0d-py-l59-xp-assert-equal"></a>[`xp_assert_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py#L59) · `function` · L59
- [ ] <a id="scipy-_lib-_array_api_no_0d-py-l70-xp-assert-close"></a>[`xp_assert_close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py#L70) · `function` · L70
- [ ] <a id="scipy-_lib-_array_api_no_0d-py-l79-xp-assert-less"></a>[`xp_assert_less`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py#L79) · `function` · L79
- [ ] <a id="scipy-_lib-_array_api_no_0d-py-l88-assert-array-almost-equal"></a>[`assert_array_almost_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py#L88) · `function` · L88
- [ ] <a id="scipy-_lib-_array_api_no_0d-py-l97-assert-almost-equal"></a>[`assert_almost_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_no_0d.py#L97) · `function` · L97

<a id="file-scipy-_lib-_array_api_override-py"></a>

## [`scipy/_lib/_array_api_override.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_override.py)

- [ ] <a id="scipy-_lib-_array_api_override-py-l32-arrayclsinfo"></a>[`_ArrayClsInfo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_override.py#L32) · `class` · L32
- [ ] <a id="scipy-_lib-_array_api_override-py-l40-validate-array-cls"></a>[`_validate_array_cls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_override.py#L40) · `function` · L40
- [ ] <a id="scipy-_lib-_array_api_override-py-l73-array-namespace"></a>[`array_namespace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_override.py#L73) · `function` · L73

<a id="file-scipy-_lib-_bunch-py"></a>

## [`scipy/_lib/_bunch.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py)

- [ ] <a id="scipy-_lib-_bunch-py-l5-validate-names"></a>[`_validate_names`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L5) · `function` · L5
- [ ] <a id="scipy-_lib-_bunch-py-l32-make-tuple-bunch"></a>[`_make_tuple_bunch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L32) · `function` · L32
- [ ] <a id="scipy-_lib-_bunch-py-l167-make-tuple-bunch-repr"></a>[`_make_tuple_bunch.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L167) · `nested` · L167
- [ ] <a id="scipy-_lib-_bunch-py-l171-make-tuple-bunch-asdict"></a>[`_make_tuple_bunch._asdict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L171) · `nested` · L171
- [ ] <a id="scipy-_lib-_bunch-py-l177-make-tuple-bunch-getnewargs-ex"></a>[`_make_tuple_bunch.__getnewargs_ex__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L177) · `nested` · L177
- [ ] <a id="scipy-_lib-_bunch-py-l204-make-tuple-bunch-get"></a>[`_make_tuple_bunch._get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L204) · `nested` · L204
- [ ] <a id="scipy-_lib-_bunch-py-l209-make-tuple-bunch-get"></a>[`_make_tuple_bunch._get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_bunch.py#L209) · `nested` · L209

<a id="file-scipy-_lib-_ccallback-py"></a>

## [`scipy/_lib/_ccallback.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py)

- [ ] <a id="scipy-_lib-_ccallback-py-l9-cdata"></a>[`CData`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L9) · `class` · L9
- [ ] <a id="scipy-_lib-_ccallback-py-l12-import-cffi"></a>[`_import_cffi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L12) · `function` · L12
- [ ] <a id="scipy-_lib-_ccallback-py-l26-lowlevelcallable"></a>[`LowLevelCallable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L26) · `class` · L26
- [ ] <a id="scipy-_lib-_ccallback-py-l104-lowlevelcallable-new"></a>[`LowLevelCallable.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L104) · `method` · L104
- [ ] <a id="scipy-_lib-_ccallback-py-l110-lowlevelcallable-repr"></a>[`LowLevelCallable.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L110) · `method` · L110
- [ ] <a id="scipy-_lib-_ccallback-py-l114-lowlevelcallable-function"></a>[`LowLevelCallable.function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L114) · `method` · L114
- [ ] <a id="scipy-_lib-_ccallback-py-l118-lowlevelcallable-user-data"></a>[`LowLevelCallable.user_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L118) · `method` · L118
- [ ] <a id="scipy-_lib-_ccallback-py-l122-lowlevelcallable-signature"></a>[`LowLevelCallable.signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L122) · `method` · L122
- [ ] <a id="scipy-_lib-_ccallback-py-l125-lowlevelcallable-getitem"></a>[`LowLevelCallable.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L125) · `method` · L125
- [ ] <a id="scipy-_lib-_ccallback-py-l129-lowlevelcallable-from-cython"></a>[`LowLevelCallable.from_cython`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L129) · `method` · L129
- [ ] <a id="scipy-_lib-_ccallback-py-l156-lowlevelcallable-parse-callback"></a>[`LowLevelCallable._parse_callback`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L156) · `method` · L156
- [ ] <a id="scipy-_lib-_ccallback-py-l190-get-ctypes-func"></a>[`_get_ctypes_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L190) · `function` · L190
- [ ] <a id="scipy-_lib-_ccallback-py-l207-typename-from-ctypes"></a>[`_typename_from_ctypes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L207) · `function` · L207
- [ ] <a id="scipy-_lib-_ccallback-py-l229-get-ctypes-data"></a>[`_get_ctypes_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L229) · `function` · L229
- [ ] <a id="scipy-_lib-_ccallback-py-l238-get-cffi-func"></a>[`_get_cffi_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L238) · `function` · L238
- [ ] <a id="scipy-_lib-_ccallback-py-l249-get-cffi-data"></a>[`_get_cffi_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback.py#L249) · `function` · L249

<a id="file-scipy-_lib-_ccallback_c-pxd"></a>

## [`scipy/_lib/_ccallback_c.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-_lib-_ccallback_c-pyx"></a>

## [`scipy/_lib/_ccallback_c.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx)

- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l20-raw-capsule-destructor"></a>[`raw_capsule_destructor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L20) · `cython` · L20
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l26-get-raw-capsule"></a>[`get_raw_capsule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L26) · `cython` · L26
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l89-get-capsule-signature"></a>[`get_capsule_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L89) · `cython` · L89
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l97-check-capsule"></a>[`check_capsule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L97) · `cython` · L97
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l130-test-thunk-cython"></a>[`test_thunk_cython`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L130) · `cython` · L130
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l160-test-call-cython"></a>[`test_call_cython`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L160) · `cython` · L160
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l179-plus1-cython"></a>[`plus1_cython`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L179) · `cython` · L179
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l194-plus1b-cython"></a>[`plus1b_cython`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L194) · `cython` · L194
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l197-plus1bc-cython"></a>[`plus1bc_cython`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L197) · `cython` · L197
- [ ] <a id="scipy-_lib-_ccallback_c-pyx-l200-sine"></a>[`sine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_ccallback_c.pyx#L200) · `cython` · L200

<a id="file-scipy-_lib-_disjoint_set-py"></a>

## [`scipy/_lib/_disjoint_set.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py)

- [ ] <a id="scipy-_lib-_disjoint_set-py-l6-disjointset"></a>[`DisjointSet`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L6) · `class` · L6
- [ ] <a id="scipy-_lib-_disjoint_set-py-l96-disjointset-init"></a>[`DisjointSet.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L96) · `method` · L96
- [ ] <a id="scipy-_lib-_disjoint_set-py-l108-disjointset-iter"></a>[`DisjointSet.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L108) · `method` · L108
- [ ] <a id="scipy-_lib-_disjoint_set-py-l115-disjointset-len"></a>[`DisjointSet.__len__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L115) · `method` · L115
- [ ] <a id="scipy-_lib-_disjoint_set-py-l118-disjointset-contains"></a>[`DisjointSet.__contains__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L118) · `method` · L118
- [ ] <a id="scipy-_lib-_disjoint_set-py-l121-disjointset-getitem"></a>[`DisjointSet.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L121) · `method` · L121
- [ ] <a id="scipy-_lib-_disjoint_set-py-l144-disjointset-add"></a>[`DisjointSet.add`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L144) · `method` · L144
- [ ] <a id="scipy-_lib-_disjoint_set-py-l161-disjointset-merge"></a>[`DisjointSet.merge`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L161) · `method` · L161
- [ ] <a id="scipy-_lib-_disjoint_set-py-l192-disjointset-connected"></a>[`DisjointSet.connected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L192) · `method` · L192
- [ ] <a id="scipy-_lib-_disjoint_set-py-l207-disjointset-subset"></a>[`DisjointSet.subset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L207) · `method` · L207
- [ ] <a id="scipy-_lib-_disjoint_set-py-l230-disjointset-subset-size"></a>[`DisjointSet.subset_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L230) · `method` · L230
- [ ] <a id="scipy-_lib-_disjoint_set-py-l249-disjointset-subsets"></a>[`DisjointSet.subsets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_disjoint_set.py#L249) · `method` · L249

<a id="file-scipy-_lib-_docscrape-py"></a>

## [`scipy/_lib/_docscrape.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py)

- [ ] <a id="scipy-_lib-_docscrape-py-l16-strip-blank-lines"></a>[`strip_blank_lines`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L16) · `function` · L16
- [ ] <a id="scipy-_lib-_docscrape-py-l25-reader"></a>[`Reader`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L25) · `class` · L25
- [ ] <a id="scipy-_lib-_docscrape-py-l28-reader-init"></a>[`Reader.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L28) · `method` · L28
- [ ] <a id="scipy-_lib-_docscrape-py-l43-reader-getitem"></a>[`Reader.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L43) · `method` · L43
- [ ] <a id="scipy-_lib-_docscrape-py-l46-reader-reset"></a>[`Reader.reset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L46) · `method` · L46
- [ ] <a id="scipy-_lib-_docscrape-py-l49-reader-read"></a>[`Reader.read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L49) · `method` · L49
- [ ] <a id="scipy-_lib-_docscrape-py-l57-reader-seek-next-non-empty-line"></a>[`Reader.seek_next_non_empty_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L57) · `method` · L57
- [ ] <a id="scipy-_lib-_docscrape-py-l64-reader-eof"></a>[`Reader.eof`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L64) · `method` · L64
- [ ] <a id="scipy-_lib-_docscrape-py-l67-reader-read-to-condition"></a>[`Reader.read_to_condition`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L67) · `method` · L67
- [ ] <a id="scipy-_lib-_docscrape-py-l77-reader-read-to-next-empty-line"></a>[`Reader.read_to_next_empty_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L77) · `method` · L77
- [ ] <a id="scipy-_lib-_docscrape-py-l80-reader-read-to-next-empty-line-is-empty"></a>[`Reader.read_to_next_empty_line.is_empty`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L80) · `nested` · L80
- [ ] <a id="scipy-_lib-_docscrape-py-l85-reader-read-to-next-unindented-line"></a>[`Reader.read_to_next_unindented_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L85) · `method` · L85
- [ ] <a id="scipy-_lib-_docscrape-py-l86-reader-read-to-next-unindented-line-is-unindented"></a>[`Reader.read_to_next_unindented_line.is_unindented`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L86) · `nested` · L86
- [ ] <a id="scipy-_lib-_docscrape-py-l91-reader-peek"></a>[`Reader.peek`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L91) · `method` · L91
- [ ] <a id="scipy-_lib-_docscrape-py-l97-reader-is-empty"></a>[`Reader.is_empty`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L97) · `method` · L97
- [ ] <a id="scipy-_lib-_docscrape-py-l101-parseerror"></a>[`ParseError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L101) · `class` · L101
- [ ] <a id="scipy-_lib-_docscrape-py-l102-parseerror-str"></a>[`ParseError.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L102) · `method` · L102
- [ ] <a id="scipy-_lib-_docscrape-py-l112-numpydocstring"></a>[`NumpyDocString`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L112) · `class` · L112
- [ ] <a id="scipy-_lib-_docscrape-py-l140-numpydocstring-init"></a>[`NumpyDocString.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L140) · `method` · L140
- [ ] <a id="scipy-_lib-_docscrape-py-l153-numpydocstring-getitem"></a>[`NumpyDocString.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L153) · `method` · L153
- [ ] <a id="scipy-_lib-_docscrape-py-l156-numpydocstring-setitem"></a>[`NumpyDocString.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L156) · `method` · L156
- [ ] <a id="scipy-_lib-_docscrape-py-l162-numpydocstring-iter"></a>[`NumpyDocString.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L162) · `method` · L162
- [ ] <a id="scipy-_lib-_docscrape-py-l165-numpydocstring-len"></a>[`NumpyDocString.__len__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L165) · `method` · L165
- [ ] <a id="scipy-_lib-_docscrape-py-l168-numpydocstring-is-at-section"></a>[`NumpyDocString._is_at_section`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L168) · `method` · L168
- [ ] <a id="scipy-_lib-_docscrape-py-l188-numpydocstring-strip"></a>[`NumpyDocString._strip`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L188) · `method` · L188
- [ ] <a id="scipy-_lib-_docscrape-py-l201-numpydocstring-read-to-next-section"></a>[`NumpyDocString._read_to_next_section`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L201) · `method` · L201
- [ ] <a id="scipy-_lib-_docscrape-py-l212-numpydocstring-read-sections"></a>[`NumpyDocString._read_sections`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L212) · `method` · L212
- [ ] <a id="scipy-_lib-_docscrape-py-l224-numpydocstring-parse-param-list"></a>[`NumpyDocString._parse_param_list`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L224) · `method` · L224
- [ ] <a id="scipy-_lib-_docscrape-py-l290-numpydocstring-parse-see-also"></a>[`NumpyDocString._parse_see_also`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L290) · `method` · L290
- [ ] <a id="scipy-_lib-_docscrape-py-l303-numpydocstring-parse-see-also-parse-item-name"></a>[`NumpyDocString._parse_see_also.parse_item_name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L303) · `nested` · L303
- [ ] <a id="scipy-_lib-_docscrape-py-l346-numpydocstring-parse-index"></a>[`NumpyDocString._parse_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L346) · `method` · L346
- [ ] <a id="scipy-_lib-_docscrape-py-l353-numpydocstring-parse-index-strip-each-in"></a>[`NumpyDocString._parse_index.strip_each_in`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L353) · `nested` · L353
- [ ] <a id="scipy-_lib-_docscrape-py-l366-numpydocstring-parse-summary"></a>[`NumpyDocString._parse_summary`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L366) · `method` · L366
- [ ] <a id="scipy-_lib-_docscrape-py-l388-numpydocstring-parse"></a>[`NumpyDocString._parse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L388) · `method` · L388
- [ ] <a id="scipy-_lib-_docscrape-py-l425-numpydocstring-obj"></a>[`NumpyDocString._obj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L425) · `method` · L425
- [ ] <a id="scipy-_lib-_docscrape-py-l432-numpydocstring-error-location"></a>[`NumpyDocString._error_location`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L432) · `method` · L432
- [ ] <a id="scipy-_lib-_docscrape-py-l454-numpydocstring-str-header"></a>[`NumpyDocString._str_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L454) · `method` · L454
- [ ] <a id="scipy-_lib-_docscrape-py-l457-numpydocstring-str-indent"></a>[`NumpyDocString._str_indent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L457) · `method` · L457
- [ ] <a id="scipy-_lib-_docscrape-py-l460-numpydocstring-str-signature"></a>[`NumpyDocString._str_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L460) · `method` · L460
- [ ] <a id="scipy-_lib-_docscrape-py-l465-numpydocstring-str-summary"></a>[`NumpyDocString._str_summary`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L465) · `method` · L465
- [ ] <a id="scipy-_lib-_docscrape-py-l470-numpydocstring-str-extended-summary"></a>[`NumpyDocString._str_extended_summary`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L470) · `method` · L470
- [ ] <a id="scipy-_lib-_docscrape-py-l475-numpydocstring-str-param-list"></a>[`NumpyDocString._str_param_list`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L475) · `method` · L475
- [ ] <a id="scipy-_lib-_docscrape-py-l491-numpydocstring-str-section"></a>[`NumpyDocString._str_section`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L491) · `method` · L491
- [ ] <a id="scipy-_lib-_docscrape-py-l499-numpydocstring-str-see-also"></a>[`NumpyDocString._str_see_also`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L499) · `method` · L499
- [ ] <a id="scipy-_lib-_docscrape-py-l531-numpydocstring-str-index"></a>[`NumpyDocString._str_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L531) · `method` · L531
- [ ] <a id="scipy-_lib-_docscrape-py-l548-numpydocstring-str"></a>[`NumpyDocString.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L548) · `method` · L548
- [ ] <a id="scipy-_lib-_docscrape-py-l573-dedent-lines"></a>[`dedent_lines`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L573) · `function` · L573
- [ ] <a id="scipy-_lib-_docscrape-py-l578-functiondoc"></a>[`FunctionDoc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L578) · `class` · L578
- [ ] <a id="scipy-_lib-_docscrape-py-l579-functiondoc-init"></a>[`FunctionDoc.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L579) · `method` · L579
- [ ] <a id="scipy-_lib-_docscrape-py-l591-functiondoc-get-func"></a>[`FunctionDoc.get_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L591) · `method` · L591
- [ ] <a id="scipy-_lib-_docscrape-py-l599-functiondoc-str"></a>[`FunctionDoc.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L599) · `method` · L599
- [ ] <a id="scipy-_lib-_docscrape-py-l615-objdoc"></a>[`ObjDoc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L615) · `class` · L615
- [ ] <a id="scipy-_lib-_docscrape-py-l616-objdoc-init"></a>[`ObjDoc.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L616) · `method` · L616
- [ ] <a id="scipy-_lib-_docscrape-py-l623-classdoc"></a>[`ClassDoc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L623) · `class` · L623
- [ ] <a id="scipy-_lib-_docscrape-py-l626-classdoc-init"></a>[`ClassDoc.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L626) · `method` · L626
- [ ] <a id="scipy-_lib-_docscrape-py-l658-classdoc-init-splitlines-x"></a>[`ClassDoc.__init__.splitlines_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L658) · `nested` · L658
- [ ] <a id="scipy-_lib-_docscrape-py-l681-classdoc-methods"></a>[`ClassDoc.methods`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L681) · `method` · L681
- [ ] <a id="scipy-_lib-_docscrape-py-l695-classdoc-properties"></a>[`ClassDoc.properties`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L695) · `method` · L695
- [ ] <a id="scipy-_lib-_docscrape-py-l714-classdoc-should-skip-member"></a>[`ClassDoc._should_skip_member`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L714) · `method` · L714
- [ ] <a id="scipy-_lib-_docscrape-py-l724-classdoc-is-show-member"></a>[`ClassDoc._is_show_member`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L724) · `method` · L724
- [ ] <a id="scipy-_lib-_docscrape-py-l733-get-doc-object"></a>[`get_doc_object`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_docscrape.py#L733) · `function` · L733

<a id="file-scipy-_lib-_elementwise_iterative_method-py"></a>

## [`scipy/_lib/_elementwise_iterative_method.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py)

- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l29-initialize"></a>[`_initialize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L29) · `function` · L29
- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l87-initialize-func"></a>[`_initialize.func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L87) · `nested` · L87
- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l107-initialize-func"></a>[`_initialize.func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L107) · `nested` · L107
- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l139-loop"></a>[`_loop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L139) · `function` · L139
- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l283-check-termination"></a>[`_check_termination`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L283) · `function` · L283
- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l313-update-active"></a>[`_update_active`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L313) · `function` · L313
- [ ] <a id="scipy-_lib-_elementwise_iterative_method-py-l341-prepare-result"></a>[`_prepare_result`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_elementwise_iterative_method.py#L341) · `function` · L341

<a id="file-scipy-_lib-_fpumode-c"></a>

## [`scipy/_lib/_fpumode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_fpumode.c)

- [ ] <a id="scipy-_lib-_fpumode-c-l20-get-fpu-mode"></a>[`get_fpu_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_fpumode.c#L20) · `c` · L20
- [ ] <a id="scipy-_lib-_fpumode-c-l66-pyinit-fpumode"></a>[`PyInit__fpumode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_fpumode.c#L66) · `c` · L66

<a id="file-scipy-_lib-_gcutils-py"></a>

## [`scipy/_lib/_gcutils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_gcutils.py)

- [ ] <a id="scipy-_lib-_gcutils-py-l20-referenceerror"></a>[`ReferenceError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_gcutils.py#L20) · `class` · L20
- [ ] <a id="scipy-_lib-_gcutils-py-l24-set-gc-state"></a>[`set_gc_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_gcutils.py#L24) · `function` · L24
- [ ] <a id="scipy-_lib-_gcutils-py-l35-gc-state"></a>[`gc_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_gcutils.py#L35) · `function` · L35
- [ ] <a id="scipy-_lib-_gcutils-py-l57-assert-deallocated"></a>[`assert_deallocated`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_gcutils.py#L57) · `function` · L57

<a id="file-scipy-_lib-_public_api-py"></a>

## [`scipy/_lib/_public_api.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_public_api.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-_lib-_sparse-py"></a>

## [`scipy/_lib/_sparse.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_sparse.py)

- [ ] <a id="scipy-_lib-_sparse-py-l6-sparseabc"></a>[`SparseABC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_sparse.py#L6) · `class` · L6
- [ ] <a id="scipy-_lib-_sparse-py-l10-issparse"></a>[`issparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_sparse.py#L10) · `function` · L10

<a id="file-scipy-_lib-_test_deprecation_call-pyx"></a>

## [`scipy/_lib/_test_deprecation_call.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_test_deprecation_call.pyx)

- [ ] <a id="scipy-_lib-_test_deprecation_call-pyx-l3-call"></a>[`call`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_test_deprecation_call.pyx#L3) · `cython` · L3

<a id="file-scipy-_lib-_test_deprecation_def-pxd"></a>

## [`scipy/_lib/_test_deprecation_def.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_test_deprecation_def.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-_lib-_test_deprecation_def-pyx"></a>

## [`scipy/_lib/_test_deprecation_def.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_test_deprecation_def.pyx)

- [ ] <a id="scipy-_lib-_test_deprecation_def-pyx-l1-foo"></a>[`foo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_test_deprecation_def.pyx#L1) · `cython` · L1
- [ ] <a id="scipy-_lib-_test_deprecation_def-pyx-l4-foo-deprecated"></a>[`foo_deprecated`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_test_deprecation_def.pyx#L4) · `cython` · L4

<a id="file-scipy-_lib-_testutils-py"></a>

## [`scipy/_lib/_testutils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py)

- [ ] <a id="scipy-_lib-_testutils-py-l52-fpumodechangewarning"></a>[`FPUModeChangeWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L52) · `class` · L52
- [ ] <a id="scipy-_lib-_testutils-py-l57-pytesttester"></a>[`PytestTester`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L57) · `class` · L57
- [ ] <a id="scipy-_lib-_testutils-py-l87-pytesttester-init"></a>[`PytestTester.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L87) · `method` · L87
- [ ] <a id="scipy-_lib-_testutils-py-l90-pytesttester-call"></a>[`PytestTester.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L90) · `method` · L90
- [ ] <a id="scipy-_lib-_testutils-py-l139-testpythranfunc"></a>[`_TestPythranFunc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L139) · `class` · L139
- [ ] <a id="scipy-_lib-_testutils-py-l156-testpythranfunc-setup-method"></a>[`_TestPythranFunc.setup_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L156) · `method` · L156
- [ ] <a id="scipy-_lib-_testutils-py-l161-testpythranfunc-get-optional-args"></a>[`_TestPythranFunc.get_optional_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L161) · `method` · L161
- [ ] <a id="scipy-_lib-_testutils-py-l171-testpythranfunc-get-max-dtype-list-length"></a>[`_TestPythranFunc.get_max_dtype_list_length`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L171) · `method` · L171
- [ ] <a id="scipy-_lib-_testutils-py-l180-testpythranfunc-get-dtype"></a>[`_TestPythranFunc.get_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L180) · `method` · L180
- [ ] <a id="scipy-_lib-_testutils-py-l188-testpythranfunc-test-all-dtypes"></a>[`_TestPythranFunc.test_all_dtypes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L188) · `method` · L188
- [ ] <a id="scipy-_lib-_testutils-py-l197-testpythranfunc-test-views"></a>[`_TestPythranFunc.test_views`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L197) · `method` · L197
- [ ] <a id="scipy-_lib-_testutils-py-l203-testpythranfunc-test-strided"></a>[`_TestPythranFunc.test_strided`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L203) · `method` · L203
- [ ] <a id="scipy-_lib-_testutils-py-l211-pytest-has-xdist"></a>[`_pytest_has_xdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L211) · `function` · L211
- [ ] <a id="scipy-_lib-_testutils-py-l220-check-free-memory"></a>[`check_free_memory`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L220) · `function` · L220
- [ ] <a id="scipy-_lib-_testutils-py-l241-parse-size"></a>[`_parse_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L241) · `function` · L241
- [ ] <a id="scipy-_lib-_testutils-py-l256-get-mem-available"></a>[`_get_mem_available`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L256) · `function` · L256
- [ ] <a id="scipy-_lib-_testutils-py-l281-test-cython-extension"></a>[`_test_cython_extension`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L281) · `function` · L281
- [ ] <a id="scipy-_lib-_testutils-py-l326-test-cython-extension-load"></a>[`_test_cython_extension.load`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L326) · `nested` · L326
- [ ] <a id="scipy-_lib-_testutils-py-l337-run-concurrent-barrier"></a>[`_run_concurrent_barrier`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L337) · `function` · L337
- [ ] <a id="scipy-_lib-_testutils-py-l362-run-concurrent-barrier-closure"></a>[`_run_concurrent_barrier.closure`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L362) · `nested` · L362

<a id="file-scipy-_lib-_util-py"></a>

## [`scipy/_lib/_util.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py)

- [ ] <a id="scipy-_lib-_util-py-l41-wrapped-inspect-signature"></a>[`wrapped_inspect_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L41) · `function` · L41
- [ ] <a id="scipy-_lib-_util-py-l55-lazyselect"></a>[`_lazyselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L55) · `function` · L55
- [ ] <a id="scipy-_lib-_util-py-l95-prune-array"></a>[`_prune_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L95) · `function` · L95
- [ ] <a id="scipy-_lib-_util-py-l105-float-factorial"></a>[`float_factorial`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L105) · `function` · L105
- [ ] <a id="scipy-_lib-_util-py-l142-transition-to-rng"></a>[`_transition_to_rng`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L142) · `function` · L142
- [ ] <a id="scipy-_lib-_util-py-l231-transition-to-rng-decorator"></a>[`_transition_to_rng.decorator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L231) · `nested` · L231
- [ ] <a id="scipy-_lib-_util-py-l233-transition-to-rng-decorator-wrapper"></a>[`_transition_to_rng.decorator.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L233) · `nested` · L233
- [ ] <a id="scipy-_lib-_util-py-l334-check-random-state"></a>[`check_random_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L334) · `function` · L334
- [ ] <a id="scipy-_lib-_util-py-l364-asarray-validated"></a>[`_asarray_validated`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L364) · `function` · L364
- [ ] <a id="scipy-_lib-_util-py-l419-validate-int"></a>[`_validate_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L419) · `function` · L419
- [ ] <a id="scipy-_lib-_util-py-l465-getfullargspec-no-self"></a>[`getfullargspec_no_self`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L465) · `function` · L465
- [ ] <a id="scipy-_lib-_util-py-l520-functionwrapper"></a>[`_FunctionWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L520) · `class` · L520
- [ ] <a id="scipy-_lib-_util-py-l524-functionwrapper-init"></a>[`_FunctionWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L524) · `method` · L524
- [ ] <a id="scipy-_lib-_util-py-l528-functionwrapper-call"></a>[`_FunctionWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L528) · `method` · L528
- [ ] <a id="scipy-_lib-_util-py-l532-scalarfunctionwrapper"></a>[`_ScalarFunctionWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L532) · `class` · L532
- [ ] <a id="scipy-_lib-_util-py-l536-scalarfunctionwrapper-init"></a>[`_ScalarFunctionWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L536) · `method` · L536
- [ ] <a id="scipy-_lib-_util-py-l541-scalarfunctionwrapper-call"></a>[`_ScalarFunctionWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L541) · `method` · L541
- [ ] <a id="scipy-_lib-_util-py-l559-mapwrapper"></a>[`MapWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L559) · `class` · L559
- [ ] <a id="scipy-_lib-_util-py-l575-mapwrapper-init"></a>[`MapWrapper.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L575) · `method` · L575
- [ ] <a id="scipy-_lib-_util-py-l614-mapwrapper-enter"></a>[`MapWrapper.__enter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L614) · `method` · L614
- [ ] <a id="scipy-_lib-_util-py-l617-mapwrapper-terminate"></a>[`MapWrapper.terminate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L617) · `method` · L617
- [ ] <a id="scipy-_lib-_util-py-l621-mapwrapper-join"></a>[`MapWrapper.join`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L621) · `method` · L621
- [ ] <a id="scipy-_lib-_util-py-l625-mapwrapper-close"></a>[`MapWrapper.close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L625) · `method` · L625
- [ ] <a id="scipy-_lib-_util-py-l629-mapwrapper-exit"></a>[`MapWrapper.__exit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L629) · `method` · L629
- [ ] <a id="scipy-_lib-_util-py-l634-mapwrapper-call"></a>[`MapWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L634) · `method` · L634
- [ ] <a id="scipy-_lib-_util-py-l644-workers-wrapper"></a>[`_workers_wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L644) · `function` · L644
- [ ] <a id="scipy-_lib-_util-py-l651-workers-wrapper-inner"></a>[`_workers_wrapper.inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L651) · `nested` · L651
- [ ] <a id="scipy-_lib-_util-py-l667-rng-integers"></a>[`rng_integers`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L667) · `function` · L667
- [ ] <a id="scipy-_lib-_util-py-l732-fixed-default-rng"></a>[`_fixed_default_rng`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L732) · `function` · L732
- [ ] <a id="scipy-_lib-_util-py-l735-fixed-default-rng-np-random-default-rng"></a>[`_fixed_default_rng.np.random.default_rng`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L735) · `lambda` · L735
- [ ] <a id="scipy-_lib-_util-py-l743-ignore-warns"></a>[`ignore_warns`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L743) · `function` · L743
- [ ] <a id="scipy-_lib-_util-py-l749-rng-html-rewrite"></a>[`_rng_html_rewrite`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L749) · `function` · L749
- [ ] <a id="scipy-_lib-_util-py-l761-rng-html-rewrite-wrapped"></a>[`_rng_html_rewrite._wrapped`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L761) · `nested` · L761
- [ ] <a id="scipy-_lib-_util-py-l772-contains-nan"></a>[`_contains_nan`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L772) · `function` · L772
- [ ] <a id="scipy-_lib-_util-py-l832-rename-parameter"></a>[`_rename_parameter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L832) · `function` · L832
- [ ] <a id="scipy-_lib-_util-py-l864-rename-parameter-decorator"></a>[`_rename_parameter.decorator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L864) · `nested` · L864
- [ ] <a id="scipy-_lib-_util-py-l866-rename-parameter-decorator-wrapper"></a>[`_rename_parameter.decorator.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L866) · `nested` · L866
- [ ] <a id="scipy-_lib-_util-py-l887-rng-spawn"></a>[`_rng_spawn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L887) · `function` · L887
- [ ] <a id="scipy-_lib-_util-py-l896-get-nan"></a>[`_get_nan`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L896) · `function` · L896
- [ ] <a id="scipy-_lib-_util-py-l908-normalize-axis-index"></a>[`normalize_axis_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L908) · `function` · L908
- [ ] <a id="scipy-_lib-_util-py-l919-call-callback-maybe-halt"></a>[`_call_callback_maybe_halt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L919) · `function` · L919
- [ ] <a id="scipy-_lib-_util-py-l945-richresult"></a>[`_RichResult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L945) · `class` · L945
- [ ] <a id="scipy-_lib-_util-py-l947-richresult-getattr"></a>[`_RichResult.__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L947) · `method` · L947
- [ ] <a id="scipy-_lib-_util-py-l956-richresult-repr"></a>[`_RichResult.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L956) · `method` · L956
- [ ] <a id="scipy-_lib-_util-py-l966-richresult-repr-key"></a>[`_RichResult.__repr__.key`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L966) · `nested` · L966
- [ ] <a id="scipy-_lib-_util-py-l972-richresult-repr-omit-redundant"></a>[`_RichResult.__repr__.omit_redundant`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L972) · `nested` · L972
- [ ] <a id="scipy-_lib-_util-py-l978-richresult-repr-item-sorter"></a>[`_RichResult.__repr__.item_sorter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L978) · `nested` · L978
- [ ] <a id="scipy-_lib-_util-py-l986-richresult-dir"></a>[`_RichResult.__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L986) · `method` · L986
- [ ] <a id="scipy-_lib-_util-py-l990-indenter"></a>[`_indenter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L990) · `function` · L990
- [ ] <a id="scipy-_lib-_util-py-l999-float-formatter-10"></a>[`_float_formatter_10`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L999) · `function` · L999
- [ ] <a id="scipy-_lib-_util-py-l1012-dict-formatter"></a>[`_dict_formatter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1012) · `function` · L1012
- [ ] <a id="scipy-_lib-_util-py-l1041-deprecate-dtypes"></a>[`_deprecate_dtypes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1041) · `function` · L1041
- [ ] <a id="scipy-_lib-_util-py-l1071-apply-over-batch"></a>[`_apply_over_batch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1071) · `function` · L1071
- [ ] <a id="scipy-_lib-_util-py-l1101-apply-over-batch-decorator"></a>[`_apply_over_batch.decorator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1101) · `nested` · L1101
- [ ] <a id="scipy-_lib-_util-py-l1103-apply-over-batch-decorator-wrapper"></a>[`_apply_over_batch.decorator.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1103) · `nested` · L1103
- [ ] <a id="scipy-_lib-_util-py-l1187-dedent-for-py313"></a>[`_dedent_for_py313`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1187) · `function` · L1187
- [ ] <a id="scipy-_lib-_util-py-l1192-broadcastable"></a>[`broadcastable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_util.py#L1192) · `function` · L1192

<a id="file-scipy-_lib-ccallback-pxd"></a>

## [`scipy/_lib/ccallback.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/ccallback.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-_lib-deprecation-py"></a>

## [`scipy/_lib/deprecation.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py)

- [ ] <a id="scipy-_lib-deprecation-py-l15-sub-module-deprecation"></a>[`_sub_module_deprecation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L15) · `function` · L15
- [ ] <a id="scipy-_lib-deprecation-py-l81-deprecated"></a>[`_deprecated`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L81) · `function` · L81
- [ ] <a id="scipy-_lib-deprecation-py-l83-deprecated-wrap"></a>[`_deprecated.wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L83) · `nested` · L83
- [ ] <a id="scipy-_lib-deprecation-py-l91-deprecated-wrap-call"></a>[`_deprecated.wrap.call`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L91) · `nested` · L91
- [ ] <a id="scipy-_lib-deprecation-py-l101-deprecationhelperstr"></a>[`_DeprecationHelperStr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L101) · `class` · L101
- [ ] <a id="scipy-_lib-deprecation-py-l105-deprecationhelperstr-init"></a>[`_DeprecationHelperStr.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L105) · `method` · L105
- [ ] <a id="scipy-_lib-deprecation-py-l109-deprecationhelperstr-hash"></a>[`_DeprecationHelperStr.__hash__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L109) · `method` · L109
- [ ] <a id="scipy-_lib-deprecation-py-l112-deprecationhelperstr-eq"></a>[`_DeprecationHelperStr.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L112) · `method` · L112
- [ ] <a id="scipy-_lib-deprecation-py-l120-deprecate-cython-api"></a>[`deprecate_cython_api`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L120) · `function` · L120
- [ ] <a id="scipy-_lib-deprecation-py-l184-deprecate-positional-args"></a>[`_deprecate_positional_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L184) · `function` · L184
- [ ] <a id="scipy-_lib-deprecation-py-l208-deprecate-positional-args-inner-deprecate-positional-args"></a>[`_deprecate_positional_args._inner_deprecate_positional_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L208) · `nested` · L208
- [ ] <a id="scipy-_lib-deprecation-py-l219-deprecate-positional-args-inner-deprecate-positional-args-warn-deprecated-args"></a>[`_deprecate_positional_args._inner_deprecate_positional_args.warn_deprecated_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L219) · `nested` · L219
- [ ] <a id="scipy-_lib-deprecation-py-l229-deprecate-positional-args-inner-deprecate-positional-args-inner-f"></a>[`_deprecate_positional_args._inner_deprecate_positional_args.inner_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/deprecation.py#L229) · `nested` · L229

<a id="file-scipy-_lib-doccer-py"></a>

## [`scipy/_lib/doccer.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py)

- [ ] <a id="scipy-_lib-doccer-py-l23-decorator"></a>[`Decorator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L23) · `class` · L23
- [ ] <a id="scipy-_lib-doccer-py-l26-decorator-call"></a>[`Decorator.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L26) · `method` · L26
- [ ] <a id="scipy-_lib-doccer-py-l29-docformat"></a>[`docformat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L29) · `function` · L29
- [ ] <a id="scipy-_lib-doccer-py-l82-inherit-docstring-from"></a>[`inherit_docstring_from`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L82) · `function` · L82
- [ ] <a id="scipy-_lib-doccer-py-l126-inherit-docstring-from-doc"></a>[`inherit_docstring_from._doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L126) · `nested` · L126
- [ ] <a id="scipy-_lib-doccer-py-l139-extend-notes-in-docstring"></a>[`extend_notes_in_docstring`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L139) · `function` · L139
- [ ] <a id="scipy-_lib-doccer-py-l161-extend-notes-in-docstring-doc"></a>[`extend_notes_in_docstring._doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L161) · `nested` · L161
- [ ] <a id="scipy-_lib-doccer-py-l180-replace-notes-in-docstring"></a>[`replace_notes_in_docstring`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L180) · `function` · L180
- [ ] <a id="scipy-_lib-doccer-py-l202-replace-notes-in-docstring-doc"></a>[`replace_notes_in_docstring._doc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L202) · `nested` · L202
- [ ] <a id="scipy-_lib-doccer-py-l225-indentcount-lines"></a>[`indentcount_lines`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L225) · `function` · L225
- [ ] <a id="scipy-_lib-doccer-py-l263-filldoc"></a>[`filldoc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L263) · `function` · L263
- [ ] <a id="scipy-_lib-doccer-py-l283-filldoc-decorate"></a>[`filldoc.decorate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L283) · `nested` · L283
- [ ] <a id="scipy-_lib-doccer-py-l292-unindent-dict"></a>[`unindent_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L292) · `function` · L292
- [ ] <a id="scipy-_lib-doccer-py-l311-unindent-string"></a>[`unindent_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L311) · `function` · L311
- [ ] <a id="scipy-_lib-doccer-py-l338-doc-replace"></a>[`doc_replace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L338) · `function` · L338
- [ ] <a id="scipy-_lib-doccer-py-l362-doc-replace-inner"></a>[`doc_replace.inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/doccer.py#L362) · `nested` · L362

<a id="file-scipy-_lib-messagestream-pxd"></a>

## [`scipy/_lib/messagestream.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pxd)

- [ ] <a id="scipy-_lib-messagestream-pxd-l4-messagestream"></a>[`MessageStream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pxd#L4) · `class` · L4

<a id="file-scipy-_lib-messagestream-pyx"></a>

## [`scipy/_lib/messagestream.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx)

- [ ] <a id="scipy-_lib-messagestream-pyx-l12-messagestream"></a>[`MessageStream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx#L12) · `class` · L12
- [ ] <a id="scipy-_lib-messagestream-pyx-l19-messagestream-cinit"></a>[`MessageStream.__cinit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx#L19) · `cython` · L19
- [ ] <a id="scipy-_lib-messagestream-pyx-l45-messagestream-dealloc"></a>[`MessageStream.__dealloc__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx#L45) · `cython` · L45
- [ ] <a id="scipy-_lib-messagestream-pyx-l48-messagestream-get"></a>[`MessageStream.get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx#L48) · `cython` · L48
- [ ] <a id="scipy-_lib-messagestream-pyx-l78-messagestream-clear"></a>[`MessageStream.clear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx#L78) · `cython` · L78
- [ ] <a id="scipy-_lib-messagestream-pyx-l81-messagestream-close"></a>[`MessageStream.close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/messagestream.pyx#L81) · `cython` · L81

<a id="file-scipy-_lib-uarray-py"></a>

## [`scipy/_lib/uarray.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/uarray.py)

File-level declarations or support code. No separate definition is indexed.
