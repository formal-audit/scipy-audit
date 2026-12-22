# `_lib.uarray`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`_lib/_uarray/__init__.py`](#file-scipy-_lib-_uarray-__init__-py) · [`_lib/_uarray/_backend.py`](#file-scipy-_lib-_uarray-_backend-py) · [`_lib/_uarray/_uarray_dispatch.cxx`](#file-scipy-_lib-_uarray-_uarray_dispatch-cxx) · [`_lib/_uarray/small_dynamic_array.h`](#file-scipy-_lib-_uarray-small_dynamic_array-h) · [`_lib/_uarray/vectorcall.cxx`](#file-scipy-_lib-_uarray-vectorcall-cxx) · [`_lib/_uarray/vectorcall.h`](#file-scipy-_lib-_uarray-vectorcall-h)

<a id="file-scipy-_lib-_uarray-__init__-py"></a>

## [`scipy/_lib/_uarray/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-_lib-_uarray-_backend-py"></a>

## [`scipy/_lib/_uarray/_backend.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py)

- [ ] <a id="scipy-_lib-_uarray-_backend-py-l49-unpickle-function"></a>[`unpickle_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L49) · `function` · L49
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l69-pickle-function"></a>[`pickle_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L69) · `function` · L69
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l87-pickle-state"></a>[`pickle_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L87) · `function` · L87
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l91-pickle-set-backend-context"></a>[`pickle_set_backend_context`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L91) · `function` · L91
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l95-pickle-skip-backend-context"></a>[`pickle_skip_backend_context`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L95) · `function` · L95
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l105-get-state"></a>[`get_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L105) · `function` · L105
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l120-reset-state"></a>[`reset_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L120) · `function` · L120
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l136-set-state"></a>[`set_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L136) · `function` · L136
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l153-create-multimethod"></a>[`create_multimethod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L153) · `function` · L153
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l168-create-multimethod-wrapper"></a>[`create_multimethod.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L168) · `nested` · L168
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l174-generate-multimethod"></a>[`generate_multimethod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L174) · `function` · L174
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l252-set-backend"></a>[`set_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L252) · `function` · L252
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l283-skip-backend"></a>[`skip_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L283) · `function` · L283
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l312-get-defaults"></a>[`get_defaults`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L312) · `function` · L312
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l330-set-global-backend"></a>[`set_global_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L330) · `function` · L330
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l365-register-backend"></a>[`register_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L365) · `function` · L365
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l381-clear-backends"></a>[`clear_backends`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L381) · `function` · L381
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l412-dispatchable"></a>[`Dispatchable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L412) · `class` · L412
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l440-dispatchable-init"></a>[`Dispatchable.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L440) · `method` · L440
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l445-dispatchable-getitem"></a>[`Dispatchable.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L445) · `method` · L445
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l448-dispatchable-str"></a>[`Dispatchable.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L448) · `method` · L448
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l454-mark-as"></a>[`mark_as`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L454) · `function` · L454
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l467-all-of-type"></a>[`all_of_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L467) · `function` · L467
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l481-all-of-type-outer"></a>[`all_of_type.outer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L481) · `nested` · L481
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l483-all-of-type-outer-inner"></a>[`all_of_type.outer.inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L483) · `nested` · L483
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l497-wrap-single-convertor"></a>[`wrap_single_convertor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L497) · `function` · L497
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l507-wrap-single-convertor-ua-convert"></a>[`wrap_single_convertor.__ua_convert__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L507) · `nested` · L507
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l522-wrap-single-convertor-instance"></a>[`wrap_single_convertor_instance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L522) · `function` · L522
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l532-wrap-single-convertor-instance-ua-convert"></a>[`wrap_single_convertor_instance.__ua_convert__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L532) · `nested` · L532
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l547-determine-backend"></a>[`determine_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L547) · `function` · L547
- [ ] <a id="scipy-_lib-_uarray-_backend-py-l621-determine-backend-multi"></a>[`determine_backend_multi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_backend.py#L621) · `function` · L621

<a id="file-scipy-_lib-_uarray-_uarray_dispatch-cxx"></a>

## [`scipy/_lib/_uarray/_uarray_dispatch.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx)

- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l24-immortal-immortal-t"></a>[`immortal::immortal<T>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L24) · `compiled` · L24
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l24-immortal-immortal"></a>[`immortal::immortal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L24) · `cpp` · L24
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l28-immortal-immortal-t"></a>[`immortal::~immortal<T>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L28) · `compiled` · L28
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l28-immortal-immortal"></a>[`immortal::~immortal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L28) · `cpp` · L28
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l32-immortal-get"></a>[`immortal::get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L32) · `cpp` · L32
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l33-immortal-get"></a>[`immortal::get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L33) · `cpp` · L33
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l34-immortal-get-const"></a>[`immortal::get_const`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L34) · `cpp` · L34
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l36-immortal-operator"></a>[`immortal::operator->`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L36) · `compiled` · L36
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l36-immortal-operator-2"></a>[`immortal::operator ->`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L36) · `cpp` · L36
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l37-immortal-operator"></a>[`immortal::operator->`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L37) · `compiled` · L37
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l37-immortal-operator-2"></a>[`immortal::operator ->`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L37) · `cpp` · L37
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l39-immortal-operator"></a>[`immortal::operator*`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L39) · `cpp` · L39
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l40-immortal-operator"></a>[`immortal::operator*`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L40) · `cpp` · L40
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l46-py-ref-py-ref"></a>[`py_ref::py_ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L46) · `cpp` · L46
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l49-py-ref-py-ref"></a>[`py_ref::py_ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L49) · `cpp` · L49
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l50-py-ref-py-ref"></a>[`py_ref::py_ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L50) · `cpp` · L50
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l52-py-ref-py-ref"></a>[`py_ref::py_ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L52) · `cpp` · L52
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l53-py-ref-py-ref"></a>[`py_ref::py_ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L53) · `cpp` · L53
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l56-py-ref-steal"></a>[`py_ref::steal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L56) · `cpp` · L56
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l59-py-ref-ref"></a>[`py_ref::ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L59) · `cpp` · L59
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l64-py-ref-py-ref"></a>[`py_ref::~py_ref`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L64) · `cpp` · L64
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l66-py-ref-operator"></a>[`py_ref::operator=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L66) · `cpp` · L66
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l71-py-ref-operator"></a>[`py_ref::operator=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L71) · `cpp` · L71
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l76-py-ref-operator"></a>[`py_ref::operator==`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L76) · `cpp` · L76
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l79-py-ref-operator"></a>[`py_ref::operator==`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L79) · `cpp` · L79
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l82-py-ref-operator"></a>[`py_ref::operator==`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L82) · `cpp` · L82
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l85-py-ref-operator"></a>[`py_ref::operator!=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L85) · `cpp` · L85
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l88-py-ref-operator"></a>[`py_ref::operator!=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L88) · `cpp` · L88
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l91-py-ref-operator"></a>[`py_ref::operator!=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L91) · `cpp` · L91
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l95-py-ref-swap"></a>[`py_ref::swap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L95) · `cpp` · L95
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l97-py-ref-operator-bool"></a>[`py_ref::operator bool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L97) · `cpp` · L97
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l99-py-ref-get"></a>[`py_ref::get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L99) · `cpp` · L99
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l100-py-ref-release"></a>[`py_ref::release`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L100) · `cpp` · L100
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l105-py-ref-reset"></a>[`py_ref::reset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L105) · `cpp` · L105
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l111-py-get"></a>[`py_get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L111) · `cpp` · L111
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l112-py-get"></a>[`py_get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L112) · `cpp` · L112
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l116-py-make-tuple"></a>[`py_make_tuple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L116) · `cpp` · L116
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l120-py-bool"></a>[`py_bool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L120) · `cpp` · L120
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l123-array-size"></a>[`array_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L123) · `cpp` · L123
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l132-backend-options-operator"></a>[`backend_options::operator==`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L132) · `cpp` · L132
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l138-backend-options-operator"></a>[`backend_options::operator!=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L138) · `cpp` · L138
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l173-init"></a>[`init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L173) · `cpp` · L173
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l189-clear"></a>[`clear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L189) · `cpp` · L189
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l196-domain-validate"></a>[`domain_validate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L196) · `cpp` · L196
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l211-domain-to-string"></a>[`domain_to_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L211) · `cpp` · L211
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l229-backend-get-num-domains"></a>[`backend_get_num_domains`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L229) · `cpp` · L229
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l252-backend-for-each-domain"></a>[`backend_for_each_domain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L252) · `cpp` · L252
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l291-backend-for-each-domain-string"></a>[`backend_for_each_domain_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L291) · `cpp` · L291
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l301-backend-validate-ua-domain"></a>[`backend_validate_ua_domain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L301) · `cpp` · L301
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l314-backendstate-dealloc"></a>[`BackendState::dealloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L314) · `cpp` · L314
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l319-backendstate-new"></a>[`BackendState::new_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L319) · `cpp` · L319
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l330-backendstate-pickle"></a>[`BackendState::pickle_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L330) · `cpp` · L330
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l344-backendstate-unpickle"></a>[`BackendState::unpickle_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L344) · `cpp` · L344
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l374-backendstate-convert-iter"></a>[`BackendState::convert_iter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L374) · `cpp` · L374
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l394-backendstate-convert-dict"></a>[`BackendState::convert_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L394) · `cpp` · L394
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l415-backendstate-convert-domain"></a>[`BackendState::convert_domain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L415) · `cpp` · L415
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l423-backendstate-convert-backend-options"></a>[`BackendState::convert_backend_options`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L423) · `cpp` · L423
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l439-backendstate-convert-backend"></a>[`BackendState::convert_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L439) · `cpp` · L439
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l441-backendstate-convert-local-backends"></a>[`BackendState::convert_local_backends`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L441) · `cpp` · L441
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l455-backendstate-convert-global-backends"></a>[`BackendState::convert_global_backends`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L455) · `cpp` · L455
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l471-backendstate-convert-global-state"></a>[`BackendState::convert_global_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L471) · `cpp` · L471
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l477-backendstate-convert-local-state"></a>[`BackendState::convert_local_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L477) · `cpp` · L477
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l483-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L483) · `cpp` · L483
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l485-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L485) · `cpp` · L485
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l487-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L487) · `cpp` · L487
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l498-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L498) · `cpp` · L498
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l507-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L507) · `cpp` · L507
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l521-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L521) · `cpp` · L521
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l532-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L532) · `cpp` · L532
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l545-backendstate-convert-py"></a>[`BackendState::convert_py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L545) · `cpp` · L545
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l565-globals-free"></a>[`globals_free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L565) · `cpp` · L565
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l578-globals-traverse"></a>[`globals_traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L578) · `cpp` · L578
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l591-globals-clear"></a>[`globals_clear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L591) · `cpp` · L591
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l596-set-global-backend"></a>[`set_global_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L596) · `cpp` · L596
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l625-register-backend"></a>[`register_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L625) · `cpp` · L625
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l646-clear-single"></a>[`clear_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L646) · `cpp` · L646
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l666-clear-backends"></a>[`clear_backends`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L666) · `cpp` · L666
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l693-context-helper-get-backend"></a>[`context_helper::get_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L693) · `cpp` · L693
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l695-context-helper-context-helper-t"></a>[`context_helper::context_helper<T>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L695) · `compiled` · L695
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l695-context-helper-context-helper"></a>[`context_helper::context_helper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L695) · `cpp` · L695
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l697-context-helper-init"></a>[`context_helper::init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L697) · `cpp` · L697
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l704-context-helper-init"></a>[`context_helper::init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L704) · `cpp` · L704
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l715-context-helper-enter"></a>[`context_helper::enter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L715) · `cpp` · L715
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l733-context-helper-exit"></a>[`context_helper::exit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L733) · `cpp` · L733
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l765-setbackendcontext-dealloc"></a>[`SetBackendContext::dealloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L765) · `cpp` · L765
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l771-setbackendcontext-new"></a>[`SetBackendContext::new_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L771) · `cpp` · L771
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l782-setbackendcontext-init"></a>[`SetBackendContext::init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L782) · `cpp` · L782
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l833-setbackendcontext-enter"></a>[`SetBackendContext::enter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L833) · `cpp` · L833
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l839-setbackendcontext-exit"></a>[`SetBackendContext::exit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L839) · `cpp` · L839
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l845-setbackendcontext-traverse"></a>[`SetBackendContext::traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L845) · `cpp` · L845
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l850-setbackendcontext-pickle"></a>[`SetBackendContext::pickle_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L850) · `cpp` · L850
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l863-skipbackendcontext-dealloc"></a>[`SkipBackendContext::dealloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L863) · `cpp` · L863
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l869-skipbackendcontext-new"></a>[`SkipBackendContext::new_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L869) · `cpp` · L869
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l880-skipbackendcontext-init"></a>[`SkipBackendContext::init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L880) · `cpp` · L880
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l924-skipbackendcontext-enter"></a>[`SkipBackendContext::enter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L924) · `cpp` · L924
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l930-skipbackendcontext-exit"></a>[`SkipBackendContext::exit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L930) · `cpp` · L930
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l936-skipbackendcontext-traverse"></a>[`SkipBackendContext::traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L936) · `cpp` · L936
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l941-skipbackendcontext-pickle"></a>[`SkipBackendContext::pickle_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L941) · `cpp` · L941
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l946-get-local-backends"></a>[`get_local_backends`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L946) · `cpp` · L946
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l956-get-global-backends"></a>[`get_global_backends`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L956) · `cpp` · L956
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l967-for-each-backend-in-domain"></a>[`for_each_backend_in_domain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L967) · `cpp` · L967
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1050-for-each-backend"></a>[`for_each_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1050) · `cpp` · L1050
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1088-function-dealloc"></a>[`Function::dealloc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1088) · `cpp` · L1088
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1094-function-new"></a>[`Function::new_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1094) · `cpp` · L1094
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1105-function-init"></a>[`Function::init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1105) · `cpp` · L1105
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1154-is-default"></a>[`is_default`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1154) · `cpp` · L1154
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1160-function-canonicalize-args"></a>[`Function::canonicalize_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1160) · `cpp` · L1160
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1181-function-canonicalize-kwargs"></a>[`Function::canonicalize_kwargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1181) · `cpp` · L1181
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1197-function-replace-dispatchables"></a>[`Function::replace_dispatchables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1197) · `cpp` · L1197
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1254-function-call"></a>[`Function_call`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1254) · `cpp` · L1254
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1262-py-errinf-fetch"></a>[`py_errinf::fetch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1262) · `cpp` · L1262
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1270-py-errinf-get-exception"></a>[`py_errinf::get_exception`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1270) · `cpp` · L1270
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1276-py-errinf-set"></a>[`py_errinf::set`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1276) · `cpp` · L1276
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1282-py-errinf-normalize"></a>[`py_errinf::normalize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1282) · `cpp` · L1282
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1295-function-call"></a>[`Function::call`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1295) · `cpp` · L1295
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1408-function-repr"></a>[`Function::repr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1408) · `cpp` · L1408
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1418-function-descr-get"></a>[`Function::descr_get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1418) · `cpp` · L1418
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1430-function-traverse"></a>[`Function::traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1430) · `cpp` · L1430
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1442-function-clear"></a>[`Function::clear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1442) · `cpp` · L1442
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1452-function-get-extractor"></a>[`Function::get_extractor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1452) · `cpp` · L1452
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1457-function-get-replacer"></a>[`Function::get_replacer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1457) · `cpp` · L1457
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1462-function-get-default"></a>[`Function::get_default`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1462) · `cpp` · L1462
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1467-function-get-domain"></a>[`Function::get_domain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1467) · `cpp` · L1467
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1521-get-state"></a>[`get_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1521) · `cpp` · L1521
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1534-set-state"></a>[`set_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1534) · `cpp` · L1534
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1563-determine-backend"></a>[`determine_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1563) · `cpp` · L1563
- [ ] <a id="scipy-_lib-_uarray-_uarray_dispatch-cxx-l1805-pyinit-uarray"></a>[`PyInit__uarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/_uarray_dispatch.cxx#L1805) · `cpp` · L1805

<a id="file-scipy-_lib-_uarray-small_dynamic_array-h"></a>

## [`scipy/_lib/_uarray/small_dynamic_array.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h)

- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l19-smalldynamicarray-is-small"></a>[`SmallDynamicArray::is_small`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L19) · `cpp` · L19
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l21-smalldynamicarray-destroy-buffer"></a>[`SmallDynamicArray::destroy_buffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L21) · `cpp` · L21
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l27-smalldynamicarray-default-construct-buffer"></a>[`SmallDynamicArray::default_construct_buffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L27) · `cpp` · L27
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l41-smalldynamicarray-move-construct-buffer"></a>[`SmallDynamicArray::move_construct_buffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L41) · `cpp` · L41
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l55-smalldynamicarray-allocate"></a>[`SmallDynamicArray::allocate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L55) · `cpp` · L55
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l66-smalldynamicarray-deallocate"></a>[`SmallDynamicArray::deallocate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L66) · `cpp` · L66
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l80-smalldynamicarray-smalldynamicarray-t-smallcapacity"></a>[`SmallDynamicArray::SmallDynamicArray<T, SmallCapacity>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L80) · `compiled` · L80
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l80-smalldynamicarray-smalldynamicarray"></a>[`SmallDynamicArray::SmallDynamicArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L80) · `cpp` · L80
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l82-smalldynamicarray-smalldynamicarray-t-smallcapacity"></a>[`SmallDynamicArray::SmallDynamicArray<T, SmallCapacity>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L82) · `compiled` · L82
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l82-smalldynamicarray-smalldynamicarray"></a>[`SmallDynamicArray::SmallDynamicArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L82) · `cpp` · L82
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l93-smalldynamicarray-smalldynamicarray-t-smallcapacity"></a>[`SmallDynamicArray::SmallDynamicArray<T, SmallCapacity>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L93) · `compiled` · L93
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l93-smalldynamicarray-smalldynamicarray"></a>[`SmallDynamicArray::SmallDynamicArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L93) · `cpp` · L93
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l103-smalldynamicarray-smalldynamicarray-t-smallcapacity"></a>[`SmallDynamicArray::SmallDynamicArray<T, SmallCapacity>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L103) · `compiled` · L103
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l103-smalldynamicarray-smalldynamicarray"></a>[`SmallDynamicArray::SmallDynamicArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L103) · `cpp` · L103
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l113-smalldynamicarray-smalldynamicarray-t-smallcapacity"></a>[`SmallDynamicArray::SmallDynamicArray<T, SmallCapacity>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L113) · `compiled` · L113
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l113-smalldynamicarray-smalldynamicarray"></a>[`SmallDynamicArray::SmallDynamicArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L113) · `cpp` · L113
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l137-smalldynamicarray-smalldynamicarray-t-smallcapacity"></a>[`SmallDynamicArray::~SmallDynamicArray<T, SmallCapacity>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L137) · `compiled` · L137
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l137-smalldynamicarray-smalldynamicarray"></a>[`SmallDynamicArray::~SmallDynamicArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L137) · `cpp` · L137
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l139-smalldynamicarray-operator"></a>[`SmallDynamicArray::operator=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L139) · `cpp` · L139
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l163-smalldynamicarray-operator"></a>[`SmallDynamicArray::operator=`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L163) · `cpp` · L163
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l194-smalldynamicarray-clear"></a>[`SmallDynamicArray::clear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L194) · `cpp` · L194
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l201-smalldynamicarray-begin"></a>[`SmallDynamicArray::begin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L201) · `cpp` · L201
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l205-smalldynamicarray-cbegin"></a>[`SmallDynamicArray::cbegin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L205) · `cpp` · L205
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l209-smalldynamicarray-end"></a>[`SmallDynamicArray::end`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L209) · `cpp` · L209
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l211-smalldynamicarray-cend"></a>[`SmallDynamicArray::cend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L211) · `cpp` · L211
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l213-smalldynamicarray-begin"></a>[`SmallDynamicArray::begin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L213) · `cpp` · L213
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l215-smalldynamicarray-end"></a>[`SmallDynamicArray::end`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L215) · `cpp` · L215
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l217-smalldynamicarray-size"></a>[`SmallDynamicArray::size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L217) · `cpp` · L217
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l219-smalldynamicarray-operator"></a>[`SmallDynamicArray::operator[]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L219) · `cpp` · L219
- [ ] <a id="scipy-_lib-_uarray-small_dynamic_array-h-l224-smalldynamicarray-operator"></a>[`SmallDynamicArray::operator[]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/small_dynamic_array.h#L224) · `cpp` · L224

<a id="file-scipy-_lib-_uarray-vectorcall-cxx"></a>

## [`scipy/_lib/_uarray/vectorcall.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx)

- [ ] <a id="scipy-_lib-_uarray-vectorcall-cxx-l8-build-arg-tuple"></a>[`build_arg_tuple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx#L8) · `cpp` · L8
- [ ] <a id="scipy-_lib-_uarray-vectorcall-cxx-l21-build-kwarg-dict"></a>[`build_kwarg_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx#L21) · `cpp` · L21
- [ ] <a id="scipy-_lib-_uarray-vectorcall-cxx-l41-q-pyvectorcall-nargs"></a>[`Q_PyVectorcall_NARGS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx#L41) · `cpp` · L41
- [ ] <a id="scipy-_lib-_uarray-vectorcall-cxx-l45-q-pyobject-vectorcall"></a>[`Q_PyObject_Vectorcall`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx#L45) · `cpp` · L45
- [ ] <a id="scipy-_lib-_uarray-vectorcall-cxx-l67-q-pyobject-vectorcalldict"></a>[`Q_PyObject_VectorcallDict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx#L67) · `cpp` · L67
- [ ] <a id="scipy-_lib-_uarray-vectorcall-cxx-l84-q-pyobject-vectorcallmethod"></a>[`Q_PyObject_VectorcallMethod`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.cxx#L84) · `cpp` · L84

<a id="file-scipy-_lib-_uarray-vectorcall-h"></a>

## [`scipy/_lib/_uarray/vectorcall.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_uarray/vectorcall.h)

File-level declarations or support code. No separate definition is indexed.
