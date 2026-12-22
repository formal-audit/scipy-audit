# `linalg`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`linalg/__init__.pxd`](#file-scipy-linalg-__init__-pxd) · [`linalg/__init__.py`](#file-scipy-linalg-__init__-py) · [`linalg/_basic.py`](#file-scipy-linalg-_basic-py) · [`linalg/_cython_signature_generator.py`](#file-scipy-linalg-_cython_signature_generator-py) · [`linalg/_cythonized_array_utils.pxd`](#file-scipy-linalg-_cythonized_array_utils-pxd) · [`linalg/_cythonized_array_utils.pyi`](#file-scipy-linalg-_cythonized_array_utils-pyi)

[`linalg/_cythonized_array_utils.pyx`](#file-scipy-linalg-_cythonized_array_utils-pyx) · [`linalg/_decomp.py`](#file-scipy-linalg-_decomp-py) · [`linalg/_decomp_cholesky.py`](#file-scipy-linalg-_decomp_cholesky-py) · [`linalg/_decomp_cossin.py`](#file-scipy-linalg-_decomp_cossin-py) · [`linalg/_decomp_interpolative.pyx`](#file-scipy-linalg-_decomp_interpolative-pyx) · [`linalg/_decomp_ldl.py`](#file-scipy-linalg-_decomp_ldl-py)

[`linalg/_decomp_lu.py`](#file-scipy-linalg-_decomp_lu-py) · [`linalg/_decomp_polar.py`](#file-scipy-linalg-_decomp_polar-py) · [`linalg/_decomp_qr.py`](#file-scipy-linalg-_decomp_qr-py) · [`linalg/_decomp_qz.py`](#file-scipy-linalg-_decomp_qz-py) · [`linalg/_decomp_schur.py`](#file-scipy-linalg-_decomp_schur-py) · [`linalg/_decomp_svd.py`](#file-scipy-linalg-_decomp_svd-py)

[`linalg/_decomp_update.pyx.in`](#file-scipy-linalg-_decomp_update-pyx-in) · [`linalg/_expm_frechet.py`](#file-scipy-linalg-_expm_frechet-py) · [`linalg/_generate_pyx.py`](#file-scipy-linalg-_generate_pyx-py) · [`linalg/_linalg_pythran.py`](#file-scipy-linalg-_linalg_pythran-py) · [`linalg/_matfuncs.py`](#file-scipy-linalg-_matfuncs-py) · [`linalg/_matfuncs_inv_ssq.py`](#file-scipy-linalg-_matfuncs_inv_ssq-py)

[`linalg/_matfuncs_sqrtm.py`](#file-scipy-linalg-_matfuncs_sqrtm-py) · [`linalg/_matfuncs_sqrtm_triu.py`](#file-scipy-linalg-_matfuncs_sqrtm_triu-py) · [`linalg/_matfuncs_sqrtm_triu.pyx`](#file-scipy-linalg-_matfuncs_sqrtm_triu-pyx) · [`linalg/_matfuncsmodule.c`](#file-scipy-linalg-_matfuncsmodule-c) · [`linalg/_misc.py`](#file-scipy-linalg-_misc-py) · [`linalg/_procrustes.py`](#file-scipy-linalg-_procrustes-py)

[`linalg/_sketches.py`](#file-scipy-linalg-_sketches-py) · [`linalg/_solve_toeplitz.pyx`](#file-scipy-linalg-_solve_toeplitz-pyx) · [`linalg/_solvers.py`](#file-scipy-linalg-_solvers-py) · [`linalg/_special_matrices.py`](#file-scipy-linalg-_special_matrices-py) · [`linalg/_testutils.py`](#file-scipy-linalg-_testutils-py) · [`linalg/basic.py`](#file-scipy-linalg-basic-py)

[`linalg/blas.py`](#file-scipy-linalg-blas-py) · [`linalg/cython_blas_signatures.txt`](#file-scipy-linalg-cython_blas_signatures-txt) · [`linalg/decomp.py`](#file-scipy-linalg-decomp-py) · [`linalg/decomp_cholesky.py`](#file-scipy-linalg-decomp_cholesky-py) · [`linalg/decomp_lu.py`](#file-scipy-linalg-decomp_lu-py) · [`linalg/decomp_qr.py`](#file-scipy-linalg-decomp_qr-py)

[`linalg/decomp_schur.py`](#file-scipy-linalg-decomp_schur-py) · [`linalg/decomp_svd.py`](#file-scipy-linalg-decomp_svd-py) · [`linalg/fblas.pyf.src`](#file-scipy-linalg-fblas-pyf-src) · [`linalg/fblas_64.pyf.src`](#file-scipy-linalg-fblas_64-pyf-src) · [`linalg/fblas_l1.pyf.src`](#file-scipy-linalg-fblas_l1-pyf-src) · [`linalg/fblas_l2.pyf.src`](#file-scipy-linalg-fblas_l2-pyf-src)

[`linalg/fblas_l3.pyf.src`](#file-scipy-linalg-fblas_l3-pyf-src) · [`linalg/flapack.pyf.src`](#file-scipy-linalg-flapack-pyf-src) · [`linalg/flapack_64.pyf.src`](#file-scipy-linalg-flapack_64-pyf-src) · [`linalg/flapack_gen.pyf.src`](#file-scipy-linalg-flapack_gen-pyf-src) · [`linalg/flapack_gen_banded.pyf.src`](#file-scipy-linalg-flapack_gen_banded-pyf-src) · [`linalg/flapack_gen_tri.pyf.src`](#file-scipy-linalg-flapack_gen_tri-pyf-src)

[`linalg/flapack_other.pyf.src`](#file-scipy-linalg-flapack_other-pyf-src) · [`linalg/flapack_pos_def.pyf.src`](#file-scipy-linalg-flapack_pos_def-pyf-src) · [`linalg/flapack_pos_def_tri.pyf.src`](#file-scipy-linalg-flapack_pos_def_tri-pyf-src) · [`linalg/flapack_sym_herm.pyf.src`](#file-scipy-linalg-flapack_sym_herm-pyf-src) · [`linalg/flapack_user.pyf.src`](#file-scipy-linalg-flapack_user-pyf-src) · [`linalg/interpolative.py`](#file-scipy-linalg-interpolative-py)

[`linalg/lapack.py`](#file-scipy-linalg-lapack-py) · [`linalg/matfuncs.py`](#file-scipy-linalg-matfuncs-py) · [`linalg/misc.py`](#file-scipy-linalg-misc-py) · [`linalg/special_matrices.py`](#file-scipy-linalg-special_matrices-py)

<a id="file-scipy-linalg-__init__-pxd"></a>

## [`scipy/linalg/__init__.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/__init__.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-__init__-py"></a>

## [`scipy/linalg/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-_basic-py"></a>

## [`scipy/linalg/_basic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py)

- [ ] <a id="scipy-linalg-_basic-py-l27-format-emit-errors-warnings"></a>[`_format_emit_errors_warnings`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L27) · `function` · L27
- [ ] <a id="scipy-linalg-_basic-py-l57-solve"></a>[`solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L57) · `function` · L57
- [ ] <a id="scipy-linalg-_basic-py-l269-to-banded"></a>[`_to_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L269) · `function` · L269
- [ ] <a id="scipy-linalg-_basic-py-l282-solve-triangular"></a>[`solve_triangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L282) · `function` · L282
- [ ] <a id="scipy-linalg-_basic-py-l375-solve-triangular"></a>[`_solve_triangular`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L375) · `function` · L375
- [ ] <a id="scipy-linalg-_basic-py-l395-solve-banded"></a>[`solve_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L395) · `function` · L395
- [ ] <a id="scipy-linalg-_basic-py-l478-solve-banded"></a>[`_solve_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L478) · `function` · L478
- [ ] <a id="scipy-linalg-_basic-py-l529-solveh-banded"></a>[`solveh_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L529) · `function` · L529
- [ ] <a id="scipy-linalg-_basic-py-l671-solve-toeplitz"></a>[`solve_toeplitz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L671) · `function` · L671
- [ ] <a id="scipy-linalg-_basic-py-l751-solve-toeplitz"></a>[`_solve_toeplitz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L751) · `function` · L751
- [ ] <a id="scipy-linalg-_basic-py-l775-get-axis-len"></a>[`_get_axis_len`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L775) · `function` · L775
- [ ] <a id="scipy-linalg-_basic-py-l784-solve-circulant"></a>[`solve_circulant`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L784) · `function` · L784
- [ ] <a id="scipy-linalg-_basic-py-l984-inv"></a>[`inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L984) · `function` · L984
- [ ] <a id="scipy-linalg-_basic-py-l1130-det"></a>[`det`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1130) · `function` · L1130
- [ ] <a id="scipy-linalg-_basic-py-l1246-lstsq"></a>[`lstsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1246) · `function` · L1246
- [ ] <a id="scipy-linalg-_basic-py-l1471-pinv"></a>[`pinv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1471) · `function` · L1471
- [ ] <a id="scipy-linalg-_basic-py-l1610-pinvh"></a>[`pinvh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1610) · `function` · L1610
- [ ] <a id="scipy-linalg-_basic-py-l1704-matrix-balance"></a>[`matrix_balance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1704) · `function` · L1704
- [ ] <a id="scipy-linalg-_basic-py-l1859-validate-args-for-toeplitz-ops"></a>[`_validate_args_for_toeplitz_ops`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1859) · `function` · L1859
- [ ] <a id="scipy-linalg-_basic-py-l1932-matmul-toeplitz"></a>[`matmul_toeplitz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L1932) · `function` · L1932
- [ ] <a id="scipy-linalg-_basic-py-l2066-matmul-toepltiz"></a>[`_matmul_toepltiz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_basic.py#L2066) · `function` · L2066

<a id="file-scipy-linalg-_cython_signature_generator-py"></a>

## [`scipy/linalg/_cython_signature_generator.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cython_signature_generator.py)

- [ ] <a id="scipy-linalg-_cython_signature_generator-py-l30-get-type"></a>[`get_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cython_signature_generator.py#L30) · `function` · L30
- [ ] <a id="scipy-linalg-_cython_signature_generator-py-l37-make-signature"></a>[`make_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cython_signature_generator.py#L37) · `function` · L37
- [ ] <a id="scipy-linalg-_cython_signature_generator-py-l51-get-sig-name"></a>[`get_sig_name`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cython_signature_generator.py#L51) · `function` · L51
- [ ] <a id="scipy-linalg-_cython_signature_generator-py-l55-sigs-from-dir"></a>[`sigs_from_dir`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cython_signature_generator.py#L55) · `function` · L55

<a id="file-scipy-linalg-_cythonized_array_utils-pxd"></a>

## [`scipy/linalg/_cythonized_array_utils.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-_cythonized_array_utils-pyi"></a>

## [`scipy/linalg/_cythonized_array_utils.pyi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyi)

- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyi-l4-issymmetric"></a>[`issymmetric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyi#L4) · `stub` · L4
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyi-l10-ishermitian"></a>[`ishermitian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyi#L10) · `stub` · L10

<a id="file-scipy-linalg-_cythonized_array_utils-pyx"></a>

## [`scipy/linalg/_cythonized_array_utils.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx)

- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l16-swap-c-and-f-layout"></a>[`swap_c_and_f_layout`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l39-issymmetric"></a>[`issymmetric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L39) · `cython` · L39
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l128-is-sym-her-real-c"></a>[`is_sym_her_real_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L128) · `cython` · L128
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l136-is-sym-her-real-noncontig"></a>[`is_sym_her_real_noncontig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L136) · `cython` · L136
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l144-is-sym-her-real-c-internal"></a>[`is_sym_her_real_c_internal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L144) · `cython` · L144
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l157-is-sym-her-real-noncontig-internal"></a>[`is_sym_her_real_noncontig_internal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L157) · `cython` · L157
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l170-ishermitian"></a>[`ishermitian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L170) · `cython` · L170
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l274-is-sym-her-complex-c"></a>[`is_sym_her_complex_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L274) · `cython` · L274
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l281-is-sym-her-complex-noncontig"></a>[`is_sym_her_complex_noncontig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L281) · `cython` · L281
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l288-is-sym-her-complex-c-internal"></a>[`is_sym_her_complex_c_internal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L288) · `cython` · L288
- [ ] <a id="scipy-linalg-_cythonized_array_utils-pyx-l300-is-sym-her-complex-noncontig-internal"></a>[`is_sym_her_complex_noncontig_internal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_cythonized_array_utils.pyx#L300) · `cython` · L300

<a id="file-scipy-linalg-_decomp-py"></a>

## [`scipy/linalg/_decomp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py)

- [ ] <a id="scipy-linalg-_decomp-py-l33-make-eigvals"></a>[`_make_eigvals`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L33) · `function` · L33
- [ ] <a id="scipy-linalg-_decomp-py-l58-check-format-errors-warnings"></a>[`_check_format_errors_warnings`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L58) · `function` · L58
- [ ] <a id="scipy-linalg-_decomp-py-l67-eig"></a>[`eig`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L67) · `function` · L67
- [ ] <a id="scipy-linalg-_decomp-py-l312-eigh"></a>[`eigh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L312) · `function` · L312
- [ ] <a id="scipy-linalg-_decomp-py-l655-check-select"></a>[`_check_select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L655) · `function` · L655
- [ ] <a id="scipy-linalg-_decomp-py-l689-eig-banded"></a>[`eig_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L689) · `function` · L689
- [ ] <a id="scipy-linalg-_decomp-py-l869-eigvals"></a>[`eigvals`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L869) · `function` · L869
- [ ] <a id="scipy-linalg-_decomp-py-l971-eigvalsh"></a>[`eigvalsh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L971) · `function` · L971
- [ ] <a id="scipy-linalg-_decomp-py-l1091-eigvals-banded"></a>[`eigvals_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L1091) · `function` · L1091
- [ ] <a id="scipy-linalg-_decomp-py-l1186-eigvalsh-tridiagonal"></a>[`eigvalsh_tridiagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L1186) · `function` · L1186
- [ ] <a id="scipy-linalg-_decomp-py-l1268-eigh-tridiagonal"></a>[`eigh_tridiagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L1268) · `function` · L1268
- [ ] <a id="scipy-linalg-_decomp-py-l1452-check-info"></a>[`_check_info`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L1452) · `function` · L1452
- [ ] <a id="scipy-linalg-_decomp-py-l1461-hessenberg"></a>[`hessenberg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L1461) · `function` · L1461
- [ ] <a id="scipy-linalg-_decomp-py-l1553-cdf2rdf"></a>[`cdf2rdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp.py#L1553) · `function` · L1553

<a id="file-scipy-linalg-_decomp_cholesky-py"></a>

## [`scipy/linalg/_decomp_cholesky.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py)

- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l18-check-format-errors-warnings"></a>[`_check_format_errors_warnings`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L18) · `function` · L18
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l26-cholesky"></a>[`_cholesky`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L26) · `function` · L26
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l58-cholesky"></a>[`cholesky`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L58) · `function` · L58
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l125-cho-factor"></a>[`cho_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L125) · `function` · L125
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l222-cho-solve"></a>[`cho_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L222) · `function` · L222
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l272-cho-solve"></a>[`_cho_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L272) · `function` · L272
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l301-cholesky-banded"></a>[`cholesky_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L301) · `function` · L301
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l381-cho-solve-banded"></a>[`cho_solve_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L381) · `function` · L381
- [ ] <a id="scipy-linalg-_decomp_cholesky-py-l441-cho-solve-banded"></a>[`_cho_solve_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cholesky.py#L441) · `function` · L441

<a id="file-scipy-linalg-_decomp_cossin-py"></a>

## [`scipy/linalg/_decomp_cossin.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cossin.py)

- [ ] <a id="scipy-linalg-_decomp_cossin-py-l11-cossin"></a>[`cossin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cossin.py#L11) · `function` · L11
- [ ] <a id="scipy-linalg-_decomp_cossin-py-l144-cossin"></a>[`_cossin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_cossin.py#L144) · `function` · L144

<a id="file-scipy-linalg-_decomp_interpolative-pyx"></a>

## [`scipy/linalg/_decomp_interpolative.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx)

- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l135-idd-diffsnorm"></a>[`idd_diffsnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L135) · `cython` · L135
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l164-idd-estrank"></a>[`idd_estrank`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L164) · `cython` · L164
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l281-idd-findrank"></a>[`idd_findrank`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L281) · `cython` · L281
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l372-idd-id2svd"></a>[`idd_id2svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L372) · `cython` · L372
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l434-idd-ldiv"></a>[`idd_ldiv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L434) · `cython` · L434
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l441-idd-poweroftwo"></a>[`idd_poweroftwo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L441) · `cython` · L441
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l451-idd-reconid"></a>[`idd_reconid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L451) · `cython` · L451
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l462-idd-snorm"></a>[`idd_snorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L462) · `cython` · L462
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l484-iddp-aid"></a>[`iddp_aid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L484) · `cython` · L484
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l493-iddp-asvd"></a>[`iddp_asvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L493) · `cython` · L493
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l558-iddp-id"></a>[`iddp_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L558) · `cython` · L558
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l598-iddp-qrpiv"></a>[`iddp_qrpiv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L598) · `cython` · L598
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l678-iddp-rid"></a>[`iddp_rid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L678) · `cython` · L678
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l683-iddp-rsvd"></a>[`iddp_rsvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L683) · `cython` · L683
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l708-iddp-svd"></a>[`iddp_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L708) · `cython` · L708
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l741-iddr-aid"></a>[`iddr_aid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L741) · `cython` · L741
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l893-iddr-asvd"></a>[`iddr_asvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L893) · `cython` · L893
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l957-iddr-id"></a>[`iddr_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L957) · `cython` · L957
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l983-iddr-qrpiv"></a>[`iddr_qrpiv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L983) · `cython` · L983
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1053-iddr-rid"></a>[`iddr_rid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1053) · `cython` · L1053
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1065-iddr-rsvd"></a>[`iddr_rsvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1065) · `cython` · L1065
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1083-iddr-svd"></a>[`iddr_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1083) · `cython` · L1083
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1115-idz-diffsnorm"></a>[`idz_diffsnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1115) · `cython` · L1115
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1144-idz-estrank"></a>[`idz_estrank`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1144) · `cython` · L1144
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1235-idz-findrank"></a>[`idz_findrank`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1235) · `cython` · L1235
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1329-idz-id2svd"></a>[`idz_id2svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1329) · `cython` · L1329
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1394-idz-reconid"></a>[`idz_reconid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1394) · `cython` · L1394
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1405-idz-snorm"></a>[`idz_snorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1405) · `cython` · L1405
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1427-idzp-aid"></a>[`idzp_aid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1427) · `cython` · L1427
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1437-idzp-asvd"></a>[`idzp_asvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1437) · `cython` · L1437
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1505-idzp-id"></a>[`idzp_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1505) · `cython` · L1505
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1529-idzp-qrpiv"></a>[`idzp_qrpiv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1529) · `cython` · L1529
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1607-idzp-rid"></a>[`idzp_rid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1607) · `cython` · L1607
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1612-idzp-rsvd"></a>[`idzp_rsvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1612) · `cython` · L1612
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1638-idzp-svd"></a>[`idzp_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1638) · `cython` · L1638
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1669-idzr-aid"></a>[`idzr_aid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1669) · `cython` · L1669
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1756-idzr-asvd"></a>[`idzr_asvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1756) · `cython` · L1756
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1821-idzr-id"></a>[`idzr_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1821) · `cython` · L1821
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1845-idzr-qrpiv"></a>[`idzr_qrpiv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1845) · `cython` · L1845
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1915-idzr-rid"></a>[`idzr_rid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1915) · `cython` · L1915
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1927-idzr-rsvd"></a>[`idzr_rsvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1927) · `cython` · L1927
- [ ] <a id="scipy-linalg-_decomp_interpolative-pyx-l1945-idzr-svd"></a>[`idzr_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_interpolative.pyx#L1945) · `cython` · L1945

<a id="file-scipy-linalg-_decomp_ldl-py"></a>

## [`scipy/linalg/_decomp_ldl.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_ldl.py)

- [ ] <a id="scipy-linalg-_decomp_ldl-py-l16-ldl"></a>[`ldl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_ldl.py#L16) · `function` · L16
- [ ] <a id="scipy-linalg-_decomp_ldl-py-l162-ldl-sanitize-ipiv"></a>[`_ldl_sanitize_ipiv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_ldl.py#L162) · `function` · L162
- [ ] <a id="scipy-linalg-_decomp_ldl-py-l247-ldl-get-d-and-l"></a>[`_ldl_get_d_and_l`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_ldl.py#L247) · `function` · L247
- [ ] <a id="scipy-linalg-_decomp_ldl-py-l303-ldl-construct-tri-factor"></a>[`_ldl_construct_tri_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_ldl.py#L303) · `function` · L303

<a id="file-scipy-linalg-_decomp_lu-py"></a>

## [`scipy/linalg/_decomp_lu.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_lu.py)

- [ ] <a id="scipy-linalg-_decomp_lu-py-l20-lu-factor"></a>[`lu_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_lu.py#L20) · `function` · L20
- [ ] <a id="scipy-linalg-_decomp_lu-py-l134-lu-solve"></a>[`lu_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_lu.py#L134) · `function` · L134
- [ ] <a id="scipy-linalg-_decomp_lu-py-l194-lu-solve"></a>[`_lu_solve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_lu.py#L194) · `function` · L194
- [ ] <a id="scipy-linalg-_decomp_lu-py-l219-lu"></a>[`lu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_lu.py#L219) · `function` · L219

<a id="file-scipy-linalg-_decomp_polar-py"></a>

## [`scipy/linalg/_decomp_polar.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_polar.py)

- [ ] <a id="scipy-linalg-_decomp_polar-py-l10-polar"></a>[`polar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_polar.py#L10) · `function` · L10

<a id="file-scipy-linalg-_decomp_qr-py"></a>

## [`scipy/linalg/_decomp_qr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qr.py)

- [ ] <a id="scipy-linalg-_decomp_qr-py-l18-safecall"></a>[`safecall`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qr.py#L18) · `function` · L18
- [ ] <a id="scipy-linalg-_decomp_qr-py-l32-qr"></a>[`qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qr.py#L32) · `function` · L32
- [ ] <a id="scipy-linalg-_decomp_qr-py-l244-qr-multiply"></a>[`qr_multiply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qr.py#L244) · `function` · L244
- [ ] <a id="scipy-linalg-_decomp_qr-py-l399-rq"></a>[`rq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qr.py#L399) · `function` · L399

<a id="file-scipy-linalg-_decomp_qz-py"></a>

## [`scipy/linalg/_decomp_qz.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py)

- [ ] <a id="scipy-linalg-_decomp_qz-py-l15-select-function"></a>[`_select_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L15) · `function` · L15
- [ ] <a id="scipy-linalg-_decomp_qz-py-l34-lhp"></a>[`_lhp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L34) · `function` · L34
- [ ] <a id="scipy-linalg-_decomp_qz-py-l43-rhp"></a>[`_rhp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L43) · `function` · L43
- [ ] <a id="scipy-linalg-_decomp_qz-py-l52-iuc"></a>[`_iuc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L52) · `function` · L52
- [ ] <a id="scipy-linalg-_decomp_qz-py-l61-ouc"></a>[`_ouc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L61) · `function` · L61
- [ ] <a id="scipy-linalg-_decomp_qz-py-l71-qz"></a>[`_qz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L71) · `function` · L71
- [ ] <a id="scipy-linalg-_decomp_qz-py-l117-qz-lambda-23"></a>[`_qz.<lambda:23>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L117) · `lambda` · L117
- [ ] <a id="scipy-linalg-_decomp_qz-py-l120-qz-sfunction"></a>[`_qz.sfunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L120) · `nested` · L120
- [ ] <a id="scipy-linalg-_decomp_qz-py-l147-qz"></a>[`qz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L147) · `function` · L147
- [ ] <a id="scipy-linalg-_decomp_qz-py-l325-ordqz"></a>[`ordqz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_qz.py#L325) · `function` · L325

<a id="file-scipy-linalg-_decomp_schur-py"></a>

## [`scipy/linalg/_decomp_schur.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py)

- [ ] <a id="scipy-linalg-_decomp_schur-py-l18-schur"></a>[`schur`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L18) · `function` · L18
- [ ] <a id="scipy-linalg-_decomp_schur-py-l173-schur-lambda-23"></a>[`schur.<lambda:23>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L173) · `lambda` · L173
- [ ] <a id="scipy-linalg-_decomp_schur-py-l178-schur-sfunction"></a>[`schur.sfunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L178) · `nested` · L178
- [ ] <a id="scipy-linalg-_decomp_schur-py-l185-schur-sfunction"></a>[`schur.sfunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L185) · `nested` · L185
- [ ] <a id="scipy-linalg-_decomp_schur-py-l188-schur-sfunction"></a>[`schur.sfunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L188) · `nested` · L188
- [ ] <a id="scipy-linalg-_decomp_schur-py-l191-schur-sfunction"></a>[`schur.sfunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L191) · `nested` · L191
- [ ] <a id="scipy-linalg-_decomp_schur-py-l195-schur-sfunction"></a>[`schur.sfunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L195) · `nested` · L195
- [ ] <a id="scipy-linalg-_decomp_schur-py-l230-commontype"></a>[`_commonType`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L230) · `function` · L230
- [ ] <a id="scipy-linalg-_decomp_schur-py-l240-castcopy"></a>[`_castCopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L240) · `function` · L240
- [ ] <a id="scipy-linalg-_decomp_schur-py-l254-rsf2csf"></a>[`rsf2csf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_schur.py#L254) · `function` · L254

<a id="file-scipy-linalg-_decomp_svd-py"></a>

## [`scipy/linalg/_decomp_svd.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py)

- [ ] <a id="scipy-linalg-_decomp_svd-py-l17-format-emit-errors-warnings"></a>[`_format_emit_errors_warnings`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L17) · `function` · L17
- [ ] <a id="scipy-linalg-_decomp_svd-py-l37-svd"></a>[`svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L37) · `function` · L37
- [ ] <a id="scipy-linalg-_decomp_svd-py-l215-svdvals"></a>[`svdvals`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L215) · `function` · L215
- [ ] <a id="scipy-linalg-_decomp_svd-py-l305-diagsvd"></a>[`diagsvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L305) · `function` · L305
- [ ] <a id="scipy-linalg-_decomp_svd-py-l358-orth"></a>[`orth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L358) · `function` · L358
- [ ] <a id="scipy-linalg-_decomp_svd-py-l407-null-space"></a>[`null_space`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L407) · `function` · L407
- [ ] <a id="scipy-linalg-_decomp_svd-py-l486-subspace-angles"></a>[`subspace_angles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_svd.py#L486) · `function` · L486

<a id="file-scipy-linalg-_decomp_update-pyx-in"></a>

## [`scipy/linalg/_decomp_update.pyx.in`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in)

- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l89-index2"></a>[`index2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L89) · `cython` · L89
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l92-index1"></a>[`index1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L92) · `cython` · L92
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l95-row"></a>[`row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L95) · `cython` · L95
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l98-col"></a>[`col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L98) · `cython` · L98
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l101-copy"></a>[`copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L101) · `cython` · L101
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l107-swap"></a>[`swap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L107) · `cython` · L107
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l113-scal"></a>[`scal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L113) · `cython` · L113
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l119-axpy"></a>[`axpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L119) · `cython` · L119
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l126-nrm2"></a>[`nrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L126) · `cython` · L126
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l132-lartg"></a>[`lartg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L132) · `cython` · L132
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l148-rot"></a>[`rot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L148) · `cython` · L148
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l159-larfg"></a>[`larfg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L159) · `cython` · L159
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l166-larf"></a>[`larf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L166) · `cython` · L166
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l173-ger"></a>[`ger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L173) · `cython` · L173
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l184-gemv"></a>[`gemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L184) · `cython` · L184
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l192-gemm"></a>[`gemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L192) · `cython` · L192
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l201-trmm"></a>[`trmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L201) · `cython` · L201
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l209-geqrf"></a>[`geqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L209) · `cython` · L209
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l218-ormqr"></a>[`ormqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L218) · `cython` · L218
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l239-blas-t-conj"></a>[`blas_t_conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L239) · `cython` · L239
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l245-blas-t-2d-conj"></a>[`blas_t_2d_conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L245) · `cython` · L245
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l252-blas-t-sqrt"></a>[`blas_t_sqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L252) · `cython` · L252
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l262-blas-t-less-than"></a>[`blas_t_less_than`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L262) · `cython` · L262
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l268-blas-t-less-equal"></a>[`blas_t_less_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L268) · `cython` · L268
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l274-to-lwork"></a>[`to_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L274) · `cython` · L274
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l291-reorthx"></a>[`reorthx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L291) · `cython` · L291
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l350-thin-qr-row-delete"></a>[`thin_qr_row_delete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L350) · `cython` · L350
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l410-qr-block-row-delete"></a>[`qr_block_row_delete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L410) · `cython` · L410
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l446-qr-col-delete"></a>[`qr_col_delete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L446) · `cython` · L446
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l460-qr-block-col-delete"></a>[`qr_block_col_delete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L460) · `cython` · L460
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l484-thin-qr-row-insert"></a>[`thin_qr_row_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L484) · `cython` · L484
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l500-qr-row-insert"></a>[`qr_row_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L500) · `cython` · L500
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l516-thin-qr-block-row-insert"></a>[`thin_qr_block_row_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L516) · `cython` · L516
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l571-qr-block-row-insert"></a>[`qr_block_row_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L571) · `cython` · L571
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l622-thin-qr-col-insert"></a>[`thin_qr_col_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L622) · `cython` · L622
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l686-qr-col-insert"></a>[`qr_col_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L686) · `cython` · L686
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l702-qr-block-col-insert"></a>[`qr_block_col_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L702) · `cython` · L702
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l803-thin-qr-rank-1-update"></a>[`thin_qr_rank_1_update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L803) · `cython` · L803
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l845-thin-qr-rank-p-update"></a>[`thin_qr_rank_p_update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L845) · `cython` · L845
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l857-qr-rank-1-update"></a>[`qr_rank_1_update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L857) · `cython` · L857
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l891-qr-rank-p-update"></a>[`qr_rank_p_update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L891) · `cython` · L891
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l983-hessenberg-qr"></a>[`hessenberg_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L983) · `cython` · L983
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1004-p-subdiag-qr"></a>[`p_subdiag_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1004) · `cython` · L1004
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1043-reorth"></a>[`reorth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1043) · `cython` · L1043
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1151-form-qtu"></a>[`_form_qTu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1151) · `cython` · L1151
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1183-form-qtu"></a>[`form_qTu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1183) · `cython` · L1183
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1314-validate-array"></a>[`validate_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1314) · `cython` · L1314
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1336-validate-qr"></a>[`validate_qr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1336) · `cython` · L1336
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1390-extract"></a>[`extract`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1390) · `cython` · L1390
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1402-qr-delete"></a>[`qr_delete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1402) · `cython` · L1402
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1620-qr-insert"></a>[`qr_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1620) · `cython` · L1620
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1761-qr-insert-row"></a>[`qr_insert_row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1761) · `cython` · L1761
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l1881-qr-insert-col"></a>[`qr_insert_col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L1881) · `cython` · L1881
- [ ] <a id="scipy-linalg-_decomp_update-pyx-in-l2035-qr-update"></a>[`qr_update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_decomp_update.pyx.in#L2035) · `cython` · L2035

<a id="file-scipy-linalg-_expm_frechet-py"></a>

## [`scipy/linalg/_expm_frechet.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py)

- [ ] <a id="scipy-linalg-_expm_frechet-py-l11-expm-frechet"></a>[`expm_frechet`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L11) · `function` · L11
- [ ] <a id="scipy-linalg-_expm_frechet-py-l120-expm-frechet-block-enlarge"></a>[`expm_frechet_block_enlarge`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L120) · `function` · L120
- [ ] <a id="scipy-linalg-_expm_frechet-py-l168-diff-pade3"></a>[`_diff_pade3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L168) · `function` · L168
- [ ] <a id="scipy-linalg-_expm_frechet-py-l179-diff-pade5"></a>[`_diff_pade5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L179) · `function` · L179
- [ ] <a id="scipy-linalg-_expm_frechet-py-l193-diff-pade7"></a>[`_diff_pade7`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L193) · `function` · L193
- [ ] <a id="scipy-linalg-_expm_frechet-py-l209-diff-pade9"></a>[`_diff_pade9`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L209) · `function` · L209
- [ ] <a id="scipy-linalg-_expm_frechet-py-l228-expm-frechet-algo-64"></a>[`expm_frechet_algo_64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L228) · `function` · L228
- [ ] <a id="scipy-linalg-_expm_frechet-py-l284-vec"></a>[`vec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L284) · `function` · L284
- [ ] <a id="scipy-linalg-_expm_frechet-py-l304-expm-frechet-kronform"></a>[`expm_frechet_kronform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L304) · `function` · L304
- [ ] <a id="scipy-linalg-_expm_frechet-py-l357-expm-cond"></a>[`expm_cond`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_expm_frechet.py#L357) · `function` · L357

<a id="file-scipy-linalg-_generate_pyx-py"></a>

## [`scipy/linalg/_generate_pyx.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py)

- [ ] <a id="scipy-linalg-_generate_pyx-py-l16-import-wrappers-common"></a>[`import_wrappers_common`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L16) · `function` · L16
- [ ] <a id="scipy-linalg-_generate_pyx-py-l508-arg-casts"></a>[`arg_casts`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L508) · `function` · L508
- [ ] <a id="scipy-linalg-_generate_pyx-py-l515-generate-decl-pyx"></a>[`generate_decl_pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L515) · `function` · L515
- [ ] <a id="scipy-linalg-_generate_pyx-py-l552-generate-file-pyx"></a>[`generate_file_pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L552) · `function` · L552
- [ ] <a id="scipy-linalg-_generate_pyx-py-l654-get-pxd-preamble"></a>[`_get_pxd_preamble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L654) · `function` · L654
- [ ] <a id="scipy-linalg-_generate_pyx-py-l667-generate-decl-pxd"></a>[`generate_decl_pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L667) · `function` · L667
- [ ] <a id="scipy-linalg-_generate_pyx-py-l673-generate-file-pxd"></a>[`generate_file_pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L673) · `function` · L673
- [ ] <a id="scipy-linalg-_generate_pyx-py-l682-generate-decl-c"></a>[`generate_decl_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L682) · `function` · L682
- [ ] <a id="scipy-linalg-_generate_pyx-py-l698-generate-file-c"></a>[`generate_file_c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L698) · `function` · L698
- [ ] <a id="scipy-linalg-_generate_pyx-py-l713-sigs-replace-int"></a>[`_sigs_replace_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L713) · `function` · L713
- [ ] <a id="scipy-linalg-_generate_pyx-py-l737-make-all"></a>[`make_all`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L737) · `function` · L737

<a id="file-scipy-linalg-_linalg_pythran-py"></a>

## [`scipy/linalg/_linalg_pythran.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_linalg_pythran.py)

- [ ] <a id="scipy-linalg-_linalg_pythran-py-l5-funm-loops"></a>[`_funm_loops`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_linalg_pythran.py#L5) · `function` · L5

<a id="file-scipy-linalg-_matfuncs-py"></a>

## [`scipy/linalg/_matfuncs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py)

- [ ] <a id="scipy-linalg-_matfuncs-py-l36-asarray-square"></a>[`_asarray_square`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L36) · `function` · L36
- [ ] <a id="scipy-linalg-_matfuncs-py-l60-maybe-real"></a>[`_maybe_real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L60) · `function` · L60
- [ ] <a id="scipy-linalg-_matfuncs-py-l99-fractional-matrix-power"></a>[`fractional_matrix_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L99) · `function` · L99
- [ ] <a id="scipy-linalg-_matfuncs-py-l147-logm"></a>[`logm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L147) · `function` · L147
- [ ] <a id="scipy-linalg-_matfuncs-py-l210-expm"></a>[`expm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L210) · `function` · L210
- [ ] <a id="scipy-linalg-_matfuncs-py-l326-sqrtm"></a>[`sqrtm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L326) · `function` · L326
- [ ] <a id="scipy-linalg-_matfuncs-py-l438-cosm"></a>[`cosm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L438) · `function` · L438
- [ ] <a id="scipy-linalg-_matfuncs-py-l479-sinm"></a>[`sinm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L479) · `function` · L479
- [ ] <a id="scipy-linalg-_matfuncs-py-l520-tanm"></a>[`tanm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L520) · `function` · L520
- [ ] <a id="scipy-linalg-_matfuncs-py-l560-coshm"></a>[`coshm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L560) · `function` · L560
- [ ] <a id="scipy-linalg-_matfuncs-py-l600-sinhm"></a>[`sinhm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L600) · `function` · L600
- [ ] <a id="scipy-linalg-_matfuncs-py-l640-tanhm"></a>[`tanhm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L640) · `function` · L640
- [ ] <a id="scipy-linalg-_matfuncs-py-l680-funm"></a>[`funm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L680) · `function` · L680
- [ ] <a id="scipy-linalg-_matfuncs-py-l775-signm"></a>[`signm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L775) · `function` · L775
- [ ] <a id="scipy-linalg-_matfuncs-py-l803-signm-rounded-sign"></a>[`signm.rounded_sign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L803) · `nested` · L803
- [ ] <a id="scipy-linalg-_matfuncs-py-l846-khatri-rao"></a>[`khatri_rao`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs.py#L846) · `function` · L846

<a id="file-scipy-linalg-_matfuncs_inv_ssq-py"></a>

## [`scipy/linalg/_matfuncs_inv_ssq.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py)

- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l18-logmrankwarning"></a>[`LogmRankWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L18) · `class` · L18
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l22-logmexactlysingularwarning"></a>[`LogmExactlySingularWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L22) · `class` · L22
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l26-logmnearlysingularwarning"></a>[`LogmNearlySingularWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L26) · `class` · L26
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l30-logmerror"></a>[`LogmError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L30) · `class` · L30
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l34-fractionalmatrixpowererror"></a>[`FractionalMatrixPowerError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L34) · `class` · L34
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l39-matrixm1poweroperator"></a>[`_MatrixM1PowerOperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L39) · `class` · L39
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l44-matrixm1poweroperator-init"></a>[`_MatrixM1PowerOperator.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L44) · `method` · L44
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l53-matrixm1poweroperator-matvec"></a>[`_MatrixM1PowerOperator._matvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L53) · `method` · L53
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l58-matrixm1poweroperator-rmatvec"></a>[`_MatrixM1PowerOperator._rmatvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L58) · `method` · L58
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l63-matrixm1poweroperator-matmat"></a>[`_MatrixM1PowerOperator._matmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L63) · `method` · L63
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l68-matrixm1poweroperator-adjoint"></a>[`_MatrixM1PowerOperator._adjoint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L68) · `method` · L68
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l73-onenormest-m1-power"></a>[`_onenormest_m1_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L73) · `function` · L73
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l114-unwindk"></a>[`_unwindk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L114) · `function` · L114
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l153-briggs-helper-function"></a>[`_briggs_helper_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L153) · `function` · L153
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l208-fractional-power-superdiag-entry"></a>[`_fractional_power_superdiag_entry`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L208) · `function` · L208
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l264-logm-superdiag-entry"></a>[`_logm_superdiag_entry`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L264) · `function` · L264
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l311-inverse-squaring-helper"></a>[`_inverse_squaring_helper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L311) · `function` · L311
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l448-fractional-power-pade-constant"></a>[`_fractional_power_pade_constant`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L448) · `function` · L448
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l466-fractional-power-pade"></a>[`_fractional_power_pade`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L466) · `function` · L466
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l516-remainder-matrix-power-triu"></a>[`_remainder_matrix_power_triu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L516) · `function` · L516
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l595-remainder-matrix-power"></a>[`_remainder_matrix_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L595) · `function` · L595
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l670-fractional-matrix-power"></a>[`_fractional_matrix_power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L670) · `function` · L670
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l715-fractional-matrix-power-lambda-27"></a>[`_fractional_matrix_power.<lambda:27>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L715) · `lambda` · L715
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l720-logm-triu"></a>[`_logm_triu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L720) · `function` · L720
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l819-logm-force-nonsingular-triangular-matrix"></a>[`_logm_force_nonsingular_triangular_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L819) · `function` · L819
- [ ] <a id="scipy-linalg-_matfuncs_inv_ssq-py-l839-logm"></a>[`_logm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_inv_ssq.py#L839) · `function` · L839

<a id="file-scipy-linalg-_matfuncs_sqrtm-py"></a>

## [`scipy/linalg/_matfuncs_sqrtm.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm.py)

- [ ] <a id="scipy-linalg-_matfuncs_sqrtm-py-l14-sqrtmerror"></a>[`SqrtmError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm.py#L14) · `class` · L14
- [ ] <a id="scipy-linalg-_matfuncs_sqrtm-py-l20-sqrtm-triu"></a>[`_sqrtm_triu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm.py#L20) · `function` · L20

<a id="file-scipy-linalg-_matfuncs_sqrtm_triu-py"></a>

## [`scipy/linalg/_matfuncs_sqrtm_triu.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm_triu.py)

- [ ] <a id="scipy-linalg-_matfuncs_sqrtm_triu-py-l6-within-block-loop"></a>[`within_block_loop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm_triu.py#L6) · `function` · L6

<a id="file-scipy-linalg-_matfuncs_sqrtm_triu-pyx"></a>

## [`scipy/linalg/_matfuncs_sqrtm_triu.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm_triu.pyx)

- [ ] <a id="scipy-linalg-_matfuncs_sqrtm_triu-pyx-l12-within-block-loop"></a>[`within_block_loop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncs_sqrtm_triu.pyx#L12) · `cython` · L12

<a id="file-scipy-linalg-_matfuncsmodule-c"></a>

## [`scipy/linalg/_matfuncsmodule.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c)

- [ ] <a id="scipy-linalg-_matfuncsmodule-c-l13-pyerr"></a>[`PYERR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c#L13) · `macro` · L13
- [ ] <a id="scipy-linalg-_matfuncsmodule-c-l19-capsule-destructor"></a>[`capsule_destructor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c#L19) · `c` · L19
- [ ] <a id="scipy-linalg-_matfuncsmodule-c-l42-recursive-schur-sqrtm"></a>[`recursive_schur_sqrtm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c#L42) · `c` · L42
- [ ] <a id="scipy-linalg-_matfuncsmodule-c-l184-matrix-exponential"></a>[`matrix_exponential`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c#L184) · `c` · L184
- [ ] <a id="scipy-linalg-_matfuncsmodule-c-l290-matfuncs-module-exec"></a>[`matfuncs_module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c#L290) · `c` · L290
- [ ] <a id="scipy-linalg-_matfuncsmodule-c-l327-pyinit-internal-matfuncs"></a>[`PyInit__internal_matfuncs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_matfuncsmodule.c#L327) · `c` · L327

<a id="file-scipy-linalg-_misc-py"></a>

## [`scipy/linalg/_misc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_misc.py)

- [ ] <a id="scipy-linalg-_misc-py-l11-linalgwarning"></a>[`LinAlgWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_misc.py#L11) · `class` · L11
- [ ] <a id="scipy-linalg-_misc-py-l19-norm"></a>[`norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_misc.py#L19) · `function` · L19
- [ ] <a id="scipy-linalg-_misc-py-l184-datacopied"></a>[`_datacopied`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_misc.py#L184) · `function` · L184
- [ ] <a id="scipy-linalg-_misc-py-l197-bandwidth"></a>[`bandwidth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_misc.py#L197) · `function` · L197

<a id="file-scipy-linalg-_procrustes-py"></a>

## [`scipy/linalg/_procrustes.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_procrustes.py)

- [ ] <a id="scipy-linalg-_procrustes-py-l19-orthogonal-procrustes"></a>[`orthogonal_procrustes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_procrustes.py#L19) · `function` · L19

<a id="file-scipy-linalg-_sketches-py"></a>

## [`scipy/linalg/_sketches.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_sketches.py)

- [ ] <a id="scipy-linalg-_sketches-py-l14-cwt-matrix"></a>[`cwt_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_sketches.py#L14) · `function` · L14
- [ ] <a id="scipy-linalg-_sketches-py-l57-clarkson-woodruff-transform"></a>[`clarkson_woodruff_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_sketches.py#L57) · `function` · L57
- [ ] <a id="scipy-linalg-_sketches-py-l199-batch-dot"></a>[`_batch_dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_sketches.py#L199) · `function` · L199

<a id="file-scipy-linalg-_solve_toeplitz-pyx"></a>

## [`scipy/linalg/_solve_toeplitz.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solve_toeplitz.pyx)

- [ ] <a id="scipy-linalg-_solve_toeplitz-pyx-l14-levinson"></a>[`levinson`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solve_toeplitz.pyx#L14) · `cython` · L14

<a id="file-scipy-linalg-_solvers-py"></a>

## [`scipy/linalg/_solvers.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py)

- [ ] <a id="scipy-linalg-_solvers-py-l32-solve-sylvester"></a>[`solve_sylvester`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L32) · `function` · L32
- [ ] <a id="scipy-linalg-_solvers-py-l117-solve-continuous-lyapunov"></a>[`solve_continuous_lyapunov`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L117) · `function` · L117
- [ ] <a id="scipy-linalg-_solvers-py-l220-solve-discrete-lyapunov-direct"></a>[`_solve_discrete_lyapunov_direct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L220) · `function` · L220
- [ ] <a id="scipy-linalg-_solvers-py-l235-solve-discrete-lyapunov-bilinear"></a>[`_solve_discrete_lyapunov_bilinear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L235) · `function` · L235
- [ ] <a id="scipy-linalg-_solvers-py-l251-solve-discrete-lyapunov"></a>[`solve_discrete_lyapunov`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L251) · `function` · L251
- [ ] <a id="scipy-linalg-_solvers-py-l342-solve-continuous-are"></a>[`solve_continuous_are`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L342) · `function` · L342
- [ ] <a id="scipy-linalg-_solvers-py-l470-solve-continuous-are"></a>[`_solve_continuous_are`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L470) · `function` · L470
- [ ] <a id="scipy-linalg-_solvers-py-l557-solve-discrete-are"></a>[`solve_discrete_are`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L557) · `function` · L557
- [ ] <a id="scipy-linalg-_solvers-py-l687-solve-discrete-are"></a>[`_solve_discrete_are`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L687) · `function` · L687
- [ ] <a id="scipy-linalg-_solvers-py-l776-are-validate-args"></a>[`_are_validate_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L776) · `function` · L776

<a id="file-scipy-linalg-_special_matrices-py"></a>

## [`scipy/linalg/_special_matrices.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py)

- [ ] <a id="scipy-linalg-_special_matrices-py-l22-toeplitz"></a>[`toeplitz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L22) · `function` · L22
- [ ] <a id="scipy-linalg-_special_matrices-py-l84-toeplitz"></a>[`_toeplitz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L84) · `function` · L84
- [ ] <a id="scipy-linalg-_special_matrices-py-l93-circulant"></a>[`circulant`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L93) · `function` · L93
- [ ] <a id="scipy-linalg-_special_matrices-py-l158-hankel"></a>[`hankel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L158) · `function` · L158
- [ ] <a id="scipy-linalg-_special_matrices-py-l230-hadamard"></a>[`hadamard`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L230) · `function` · L230
- [ ] <a id="scipy-linalg-_special_matrices-py-l288-leslie"></a>[`leslie`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L288) · `function` · L288
- [ ] <a id="scipy-linalg-_special_matrices-py-l362-block-diag"></a>[`block_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L362) · `function` · L362
- [ ] <a id="scipy-linalg-_special_matrices-py-l454-companion"></a>[`companion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L454) · `function` · L454
- [ ] <a id="scipy-linalg-_special_matrices-py-l523-helmert"></a>[`helmert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L523) · `function` · L523
- [ ] <a id="scipy-linalg-_special_matrices-py-l568-hilbert"></a>[`hilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L568) · `function` · L568
- [ ] <a id="scipy-linalg-_special_matrices-py-l606-invhilbert"></a>[`invhilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L606) · `function` · L606
- [ ] <a id="scipy-linalg-_special_matrices-py-l683-pascal"></a>[`pascal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L683) · `function` · L683
- [ ] <a id="scipy-linalg-_special_matrices-py-l769-invpascal"></a>[`invpascal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L769) · `function` · L769
- [ ] <a id="scipy-linalg-_special_matrices-py-l879-dft"></a>[`dft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L879) · `function` · L879
- [ ] <a id="scipy-linalg-_special_matrices-py-l951-fiedler"></a>[`fiedler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L951) · `function` · L951
- [ ] <a id="scipy-linalg-_special_matrices-py-l1034-fiedler-companion"></a>[`fiedler_companion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L1034) · `function` · L1034
- [ ] <a id="scipy-linalg-_special_matrices-py-l1123-convolution-matrix"></a>[`convolution_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L1123) · `function` · L1123
- [ ] <a id="scipy-linalg-_special_matrices-py-l1293-convolution-matrix-lambda-36"></a>[`convolution_matrix.<lambda:36>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L1293) · `lambda` · L1293

<a id="file-scipy-linalg-_testutils-py"></a>

## [`scipy/linalg/_testutils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py)

- [ ] <a id="scipy-linalg-_testutils-py-l4-fakematrix"></a>[`_FakeMatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L4) · `class` · L4
- [ ] <a id="scipy-linalg-_testutils-py-l5-fakematrix-init"></a>[`_FakeMatrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L5) · `method` · L5
- [ ] <a id="scipy-linalg-_testutils-py-l10-fakematrix-shape"></a>[`_FakeMatrix.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L10) · `method` · L10
- [ ] <a id="scipy-linalg-_testutils-py-l14-fakematrix2"></a>[`_FakeMatrix2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L14) · `class` · L14
- [ ] <a id="scipy-linalg-_testutils-py-l15-fakematrix2-init"></a>[`_FakeMatrix2.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L15) · `method` · L15
- [ ] <a id="scipy-linalg-_testutils-py-l18-fakematrix2-array"></a>[`_FakeMatrix2.__array__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L18) · `method` · L18
- [ ] <a id="scipy-linalg-_testutils-py-l24-fakematrix2-shape"></a>[`_FakeMatrix2.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L24) · `method` · L24
- [ ] <a id="scipy-linalg-_testutils-py-l28-get-array"></a>[`_get_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L28) · `function` · L28
- [ ] <a id="scipy-linalg-_testutils-py-l53-id"></a>[`_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L53) · `function` · L53
- [ ] <a id="scipy-linalg-_testutils-py-l57-assert-no-overwrite"></a>[`assert_no_overwrite`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_testutils.py#L57) · `function` · L57

<a id="file-scipy-linalg-basic-py"></a>

## [`scipy/linalg/basic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/basic.py)

- [ ] <a id="scipy-linalg-basic-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/basic.py#L16) · `function` · L16
- [ ] <a id="scipy-linalg-basic-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/basic.py#L20) · `function` · L20

<a id="file-scipy-linalg-blas-py"></a>

## [`scipy/linalg/blas.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/blas.py)

- [ ] <a id="scipy-linalg-blas-py-l289-find-best-blas-type"></a>[`find_best_blas_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/blas.py#L289) · `function` · L289
- [ ] <a id="scipy-linalg-blas-py-l356-get-funcs"></a>[`_get_funcs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/blas.py#L356) · `function` · L356
- [ ] <a id="scipy-linalg-blas-py-l396-memoize-get-funcs"></a>[`_memoize_get_funcs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/blas.py#L396) · `function` · L396
- [ ] <a id="scipy-linalg-blas-py-l404-memoize-get-funcs-getter"></a>[`_memoize_get_funcs.getter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/blas.py#L404) · `nested` · L404
- [ ] <a id="scipy-linalg-blas-py-l431-get-blas-funcs"></a>[`get_blas_funcs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/blas.py#L431) · `function` · L431

<a id="file-scipy-linalg-cython_blas_signatures-txt"></a>

## [`scipy/linalg/cython_blas_signatures.txt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt)

- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l4-caxpy"></a>[`caxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L4) · `cython-wrapper` · L4
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l5-ccopy"></a>[`ccopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L5) · `cython-wrapper` · L5
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l6-cdotc"></a>[`cdotc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L6) · `cython-wrapper` · L6
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l7-cdotu"></a>[`cdotu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L7) · `cython-wrapper` · L7
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l8-cgbmv"></a>[`cgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L8) · `cython-wrapper` · L8
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l9-cgemm"></a>[`cgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L9) · `cython-wrapper` · L9
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l10-cgemv"></a>[`cgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L10) · `cython-wrapper` · L10
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l11-cgerc"></a>[`cgerc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L11) · `cython-wrapper` · L11
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l12-cgeru"></a>[`cgeru`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L12) · `cython-wrapper` · L12
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l13-chbmv"></a>[`chbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L13) · `cython-wrapper` · L13
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l14-chemm"></a>[`chemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L14) · `cython-wrapper` · L14
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l15-chemv"></a>[`chemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L15) · `cython-wrapper` · L15
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l16-cher"></a>[`cher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L16) · `cython-wrapper` · L16
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l17-cher2"></a>[`cher2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L17) · `cython-wrapper` · L17
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l18-cher2k"></a>[`cher2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L18) · `cython-wrapper` · L18
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l19-cherk"></a>[`cherk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L19) · `cython-wrapper` · L19
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l20-chpmv"></a>[`chpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L20) · `cython-wrapper` · L20
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l21-chpr"></a>[`chpr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L21) · `cython-wrapper` · L21
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l22-chpr2"></a>[`chpr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L22) · `cython-wrapper` · L22
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l23-crotg"></a>[`crotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L23) · `cython-wrapper` · L23
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l24-cscal"></a>[`cscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L24) · `cython-wrapper` · L24
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l25-csrot"></a>[`csrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L25) · `cython-wrapper` · L25
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l26-csscal"></a>[`csscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L26) · `cython-wrapper` · L26
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l27-cswap"></a>[`cswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L27) · `cython-wrapper` · L27
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l28-csymm"></a>[`csymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L28) · `cython-wrapper` · L28
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l29-csyr2k"></a>[`csyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L29) · `cython-wrapper` · L29
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l30-csyrk"></a>[`csyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L30) · `cython-wrapper` · L30
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l31-ctbmv"></a>[`ctbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L31) · `cython-wrapper` · L31
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l32-ctbsv"></a>[`ctbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L32) · `cython-wrapper` · L32
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l33-ctpmv"></a>[`ctpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L33) · `cython-wrapper` · L33
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l34-ctpsv"></a>[`ctpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L34) · `cython-wrapper` · L34
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l35-ctrmm"></a>[`ctrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L35) · `cython-wrapper` · L35
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l36-ctrmv"></a>[`ctrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L36) · `cython-wrapper` · L36
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l37-ctrsm"></a>[`ctrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L37) · `cython-wrapper` · L37
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l38-ctrsv"></a>[`ctrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L38) · `cython-wrapper` · L38
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l39-dasum"></a>[`dasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L39) · `cython-wrapper` · L39
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l40-daxpy"></a>[`daxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L40) · `cython-wrapper` · L40
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l41-dcabs1"></a>[`dcabs1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L41) · `cython-wrapper` · L41
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l42-dcopy"></a>[`dcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L42) · `cython-wrapper` · L42
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l43-ddot"></a>[`ddot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L43) · `cython-wrapper` · L43
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l44-dgbmv"></a>[`dgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L44) · `cython-wrapper` · L44
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l45-dgemm"></a>[`dgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L45) · `cython-wrapper` · L45
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l46-dgemv"></a>[`dgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L46) · `cython-wrapper` · L46
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l47-dger"></a>[`dger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L47) · `cython-wrapper` · L47
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l48-dnrm2"></a>[`dnrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L48) · `cython-wrapper` · L48
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l49-drot"></a>[`drot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L49) · `cython-wrapper` · L49
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l50-drotg"></a>[`drotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L50) · `cython-wrapper` · L50
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l51-drotm"></a>[`drotm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L51) · `cython-wrapper` · L51
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l52-drotmg"></a>[`drotmg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L52) · `cython-wrapper` · L52
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l53-dsbmv"></a>[`dsbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L53) · `cython-wrapper` · L53
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l54-dscal"></a>[`dscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L54) · `cython-wrapper` · L54
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l55-dsdot"></a>[`dsdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L55) · `cython-wrapper` · L55
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l56-dspmv"></a>[`dspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L56) · `cython-wrapper` · L56
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l57-dspr"></a>[`dspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L57) · `cython-wrapper` · L57
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l58-dspr2"></a>[`dspr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L58) · `cython-wrapper` · L58
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l59-dswap"></a>[`dswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L59) · `cython-wrapper` · L59
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l60-dsymm"></a>[`dsymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L60) · `cython-wrapper` · L60
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l61-dsymv"></a>[`dsymv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L61) · `cython-wrapper` · L61
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l62-dsyr"></a>[`dsyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L62) · `cython-wrapper` · L62
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l63-dsyr2"></a>[`dsyr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L63) · `cython-wrapper` · L63
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l64-dsyr2k"></a>[`dsyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L64) · `cython-wrapper` · L64
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l65-dsyrk"></a>[`dsyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L65) · `cython-wrapper` · L65
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l66-dtbmv"></a>[`dtbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L66) · `cython-wrapper` · L66
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l67-dtbsv"></a>[`dtbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L67) · `cython-wrapper` · L67
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l68-dtpmv"></a>[`dtpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L68) · `cython-wrapper` · L68
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l69-dtpsv"></a>[`dtpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L69) · `cython-wrapper` · L69
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l70-dtrmm"></a>[`dtrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L70) · `cython-wrapper` · L70
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l71-dtrmv"></a>[`dtrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L71) · `cython-wrapper` · L71
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l72-dtrsm"></a>[`dtrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L72) · `cython-wrapper` · L72
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l73-dtrsv"></a>[`dtrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L73) · `cython-wrapper` · L73
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l74-dzasum"></a>[`dzasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L74) · `cython-wrapper` · L74
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l75-dznrm2"></a>[`dznrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L75) · `cython-wrapper` · L75
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l76-icamax"></a>[`icamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L76) · `cython-wrapper` · L76
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l77-idamax"></a>[`idamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L77) · `cython-wrapper` · L77
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l78-isamax"></a>[`isamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L78) · `cython-wrapper` · L78
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l79-izamax"></a>[`izamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L79) · `cython-wrapper` · L79
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l80-lsame"></a>[`lsame`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L80) · `cython-wrapper` · L80
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l81-sasum"></a>[`sasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L81) · `cython-wrapper` · L81
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l82-saxpy"></a>[`saxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L82) · `cython-wrapper` · L82
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l83-scasum"></a>[`scasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L83) · `cython-wrapper` · L83
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l84-scnrm2"></a>[`scnrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L84) · `cython-wrapper` · L84
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l85-scopy"></a>[`scopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L85) · `cython-wrapper` · L85
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l86-sdot"></a>[`sdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L86) · `cython-wrapper` · L86
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l87-sdsdot"></a>[`sdsdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L87) · `cython-wrapper` · L87
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l88-sgbmv"></a>[`sgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L88) · `cython-wrapper` · L88
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l89-sgemm"></a>[`sgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L89) · `cython-wrapper` · L89
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l90-sgemv"></a>[`sgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L90) · `cython-wrapper` · L90
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l91-sger"></a>[`sger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L91) · `cython-wrapper` · L91
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l92-snrm2"></a>[`snrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L92) · `cython-wrapper` · L92
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l93-srot"></a>[`srot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L93) · `cython-wrapper` · L93
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l94-srotg"></a>[`srotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L94) · `cython-wrapper` · L94
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l95-srotm"></a>[`srotm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L95) · `cython-wrapper` · L95
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l96-srotmg"></a>[`srotmg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L96) · `cython-wrapper` · L96
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l97-ssbmv"></a>[`ssbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L97) · `cython-wrapper` · L97
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l98-sscal"></a>[`sscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L98) · `cython-wrapper` · L98
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l99-sspmv"></a>[`sspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L99) · `cython-wrapper` · L99
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l100-sspr"></a>[`sspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L100) · `cython-wrapper` · L100
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l101-sspr2"></a>[`sspr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L101) · `cython-wrapper` · L101
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l102-sswap"></a>[`sswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L102) · `cython-wrapper` · L102
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l103-ssymm"></a>[`ssymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L103) · `cython-wrapper` · L103
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l104-ssymv"></a>[`ssymv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L104) · `cython-wrapper` · L104
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l105-ssyr"></a>[`ssyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L105) · `cython-wrapper` · L105
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l106-ssyr2"></a>[`ssyr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L106) · `cython-wrapper` · L106
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l107-ssyr2k"></a>[`ssyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L107) · `cython-wrapper` · L107
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l108-ssyrk"></a>[`ssyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L108) · `cython-wrapper` · L108
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l109-stbmv"></a>[`stbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L109) · `cython-wrapper` · L109
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l110-stbsv"></a>[`stbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L110) · `cython-wrapper` · L110
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l111-stpmv"></a>[`stpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L111) · `cython-wrapper` · L111
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l112-stpsv"></a>[`stpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L112) · `cython-wrapper` · L112
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l113-strmm"></a>[`strmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L113) · `cython-wrapper` · L113
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l114-strmv"></a>[`strmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L114) · `cython-wrapper` · L114
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l115-strsm"></a>[`strsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L115) · `cython-wrapper` · L115
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l116-strsv"></a>[`strsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L116) · `cython-wrapper` · L116
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l117-zaxpy"></a>[`zaxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L117) · `cython-wrapper` · L117
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l118-zcopy"></a>[`zcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L118) · `cython-wrapper` · L118
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l119-zdotc"></a>[`zdotc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L119) · `cython-wrapper` · L119
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l120-zdotu"></a>[`zdotu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L120) · `cython-wrapper` · L120
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l121-zdrot"></a>[`zdrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L121) · `cython-wrapper` · L121
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l122-zdscal"></a>[`zdscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L122) · `cython-wrapper` · L122
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l123-zgbmv"></a>[`zgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L123) · `cython-wrapper` · L123
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l124-zgemm"></a>[`zgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L124) · `cython-wrapper` · L124
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l125-zgemv"></a>[`zgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L125) · `cython-wrapper` · L125
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l126-zgerc"></a>[`zgerc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L126) · `cython-wrapper` · L126
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l127-zgeru"></a>[`zgeru`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L127) · `cython-wrapper` · L127
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l128-zhbmv"></a>[`zhbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L128) · `cython-wrapper` · L128
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l129-zhemm"></a>[`zhemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L129) · `cython-wrapper` · L129
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l130-zhemv"></a>[`zhemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L130) · `cython-wrapper` · L130
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l131-zher"></a>[`zher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L131) · `cython-wrapper` · L131
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l132-zher2"></a>[`zher2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L132) · `cython-wrapper` · L132
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l133-zher2k"></a>[`zher2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L133) · `cython-wrapper` · L133
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l134-zherk"></a>[`zherk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L134) · `cython-wrapper` · L134
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l135-zhpmv"></a>[`zhpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L135) · `cython-wrapper` · L135
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l136-zhpr"></a>[`zhpr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L136) · `cython-wrapper` · L136
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l137-zhpr2"></a>[`zhpr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L137) · `cython-wrapper` · L137
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l138-zrotg"></a>[`zrotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L138) · `cython-wrapper` · L138
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l139-zscal"></a>[`zscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L139) · `cython-wrapper` · L139
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l140-zswap"></a>[`zswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L140) · `cython-wrapper` · L140
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l141-zsymm"></a>[`zsymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L141) · `cython-wrapper` · L141
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l142-zsyr2k"></a>[`zsyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L142) · `cython-wrapper` · L142
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l143-zsyrk"></a>[`zsyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L143) · `cython-wrapper` · L143
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l144-ztbmv"></a>[`ztbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L144) · `cython-wrapper` · L144
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l145-ztbsv"></a>[`ztbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L145) · `cython-wrapper` · L145
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l146-ztpmv"></a>[`ztpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L146) · `cython-wrapper` · L146
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l147-ztpsv"></a>[`ztpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L147) · `cython-wrapper` · L147
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l148-ztrmm"></a>[`ztrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L148) · `cython-wrapper` · L148
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l149-ztrmv"></a>[`ztrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L149) · `cython-wrapper` · L149
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l150-ztrsm"></a>[`ztrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L150) · `cython-wrapper` · L150
- [ ] <a id="scipy-linalg-cython_blas_signatures-txt-l151-ztrsv"></a>[`ztrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L151) · `cython-wrapper` · L151

<a id="file-scipy-linalg-decomp-py"></a>

## [`scipy/linalg/decomp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp.py)

- [ ] <a id="scipy-linalg-decomp-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp.py#L16) · `function` · L16
- [ ] <a id="scipy-linalg-decomp-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp.py#L20) · `function` · L20

<a id="file-scipy-linalg-decomp_cholesky-py"></a>

## [`scipy/linalg/decomp_cholesky.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_cholesky.py)

- [ ] <a id="scipy-linalg-decomp_cholesky-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_cholesky.py#L14) · `function` · L14
- [ ] <a id="scipy-linalg-decomp_cholesky-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_cholesky.py#L18) · `function` · L18

<a id="file-scipy-linalg-decomp_lu-py"></a>

## [`scipy/linalg/decomp_lu.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_lu.py)

- [ ] <a id="scipy-linalg-decomp_lu-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_lu.py#L14) · `function` · L14
- [ ] <a id="scipy-linalg-decomp_lu-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_lu.py#L18) · `function` · L18

<a id="file-scipy-linalg-decomp_qr-py"></a>

## [`scipy/linalg/decomp_qr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_qr.py)

- [ ] <a id="scipy-linalg-decomp_qr-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_qr.py#L13) · `function` · L13
- [ ] <a id="scipy-linalg-decomp_qr-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_qr.py#L17) · `function` · L17

<a id="file-scipy-linalg-decomp_schur-py"></a>

## [`scipy/linalg/decomp_schur.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_schur.py)

- [ ] <a id="scipy-linalg-decomp_schur-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_schur.py#L13) · `function` · L13
- [ ] <a id="scipy-linalg-decomp_schur-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_schur.py#L17) · `function` · L17

<a id="file-scipy-linalg-decomp_svd-py"></a>

## [`scipy/linalg/decomp_svd.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_svd.py)

- [ ] <a id="scipy-linalg-decomp_svd-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_svd.py#L14) · `function` · L14
- [ ] <a id="scipy-linalg-decomp_svd-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/decomp_svd.py#L18) · `function` · L18

<a id="file-scipy-linalg-fblas-pyf-src"></a>

## [`scipy/linalg/fblas.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas.pyf.src)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-fblas_64-pyf-src"></a>

## [`scipy/linalg/fblas_64.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_64.pyf.src)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-fblas_l1-pyf-src"></a>

## [`scipy/linalg/fblas_l1.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src)

- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l50-crotg"></a>[`crotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l50-drotg"></a>[`drotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l50-srotg"></a>[`srotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l50-zrotg"></a>[`zrotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l92-drotmg"></a>[`drotmg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L92) · `f2py` · L92
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l92-srotmg"></a>[`srotmg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L92) · `f2py` · L92
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l114-csrot"></a>[`csrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L114) · `f2py` · L114
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l114-drot"></a>[`drot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L114) · `f2py` · L114
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l114-srot"></a>[`srot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L114) · `f2py` · L114
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l114-zdrot"></a>[`zdrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L114) · `f2py` · L114
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l146-drotm"></a>[`drotm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L146) · `f2py` · L146
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l146-srotm"></a>[`srotm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L146) · `f2py` · L146
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l177-cswap"></a>[`cswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L177) · `f2py` · L177
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l177-dswap"></a>[`dswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L177) · `f2py` · L177
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l177-sswap"></a>[`sswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L177) · `f2py` · L177
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l177-zswap"></a>[`zswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L177) · `f2py` · L177
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l198-cscal"></a>[`cscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L198) · `f2py` · L198
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l198-dscal"></a>[`dscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L198) · `f2py` · L198
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l198-sscal"></a>[`sscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L198) · `f2py` · L198
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l198-zscal"></a>[`zscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L198) · `f2py` · L198
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l215-csscal"></a>[`csscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L215) · `f2py` · L215
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l215-zdscal"></a>[`zdscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L215) · `f2py` · L215
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l234-ccopy"></a>[`ccopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L234) · `f2py` · L234
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l234-dcopy"></a>[`dcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L234) · `f2py` · L234
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l234-scopy"></a>[`scopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L234) · `f2py` · L234
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l234-zcopy"></a>[`zcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L234) · `f2py` · L234
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l256-caxpy"></a>[`caxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L256) · `f2py` · L256
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l256-daxpy"></a>[`daxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L256) · `f2py` · L256
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l256-saxpy"></a>[`saxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L256) · `f2py` · L256
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l256-zaxpy"></a>[`zaxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L256) · `f2py` · L256
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l279-sdot"></a>[`sdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L279) · `f2py` · L279
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l304-ddot"></a>[`ddot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L304) · `f2py` · L304
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l329-cdotu"></a>[`cdotu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L329) · `f2py` · L329
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l329-zdotu"></a>[`zdotu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L329) · `f2py` · L329
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l355-cdotc"></a>[`cdotc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L355) · `f2py` · L355
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l355-zdotc"></a>[`zdotc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L355) · `f2py` · L355
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l380-scnrm2"></a>[`scnrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L380) · `f2py` · L380
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l380-snrm2"></a>[`snrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L380) · `f2py` · L380
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l402-dnrm2"></a>[`dnrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L402) · `f2py` · L402
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l402-dznrm2"></a>[`dznrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L402) · `f2py` · L402
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l424-sasum"></a>[`sasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L424) · `f2py` · L424
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l424-scasum"></a>[`scasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L424) · `f2py` · L424
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l443-dasum"></a>[`dasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L443) · `f2py` · L443
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l443-dzasum"></a>[`dzasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L443) · `f2py` · L443
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l462-icamax"></a>[`icamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L462) · `f2py` · L462
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l462-idamax"></a>[`idamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L462) · `f2py` · L462
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l462-isamax"></a>[`isamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L462) · `f2py` · L462
- [ ] <a id="scipy-linalg-fblas_l1-pyf-src-l462-izamax"></a>[`izamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l1.pyf.src#L462) · `f2py` · L462

<a id="file-scipy-linalg-fblas_l2-pyf-src"></a>

## [`scipy/linalg/fblas_l2.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src)

- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l17-cgemv"></a>[`cgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l17-dgemv"></a>[`dgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l17-sgemv"></a>[`sgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l17-zgemv"></a>[`zgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l58-cgbmv"></a>[`cgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L58) · `f2py` · L58
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l58-dgbmv"></a>[`dgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L58) · `f2py` · L58
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l58-sgbmv"></a>[`sgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L58) · `f2py` · L58
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l58-zgbmv"></a>[`zgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L58) · `f2py` · L58
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l101-chbmv"></a>[`chbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L101) · `f2py` · L101
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l101-dsbmv"></a>[`dsbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L101) · `f2py` · L101
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l101-ssbmv"></a>[`ssbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L101) · `f2py` · L101
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l101-zhbmv"></a>[`zhbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L101) · `f2py` · L101
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l140-chpmv"></a>[`chpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L140) · `f2py` · L140
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l140-cspmv"></a>[`cspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L140) · `f2py` · L140
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l140-dspmv"></a>[`dspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L140) · `f2py` · L140
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l140-sspmv"></a>[`sspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L140) · `f2py` · L140
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l140-zhpmv"></a>[`zhpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L140) · `f2py` · L140
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l140-zspmv"></a>[`zspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L140) · `f2py` · L140
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l174-chemv"></a>[`chemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L174) · `f2py` · L174
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l174-dsymv"></a>[`dsymv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L174) · `f2py` · L174
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l174-ssymv"></a>[`ssymv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L174) · `f2py` · L174
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l174-zhemv"></a>[`zhemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L174) · `f2py` · L174
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l210-cgerc"></a>[`cgerc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L210) · `f2py` · L210
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l210-cgeru"></a>[`cgeru`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L210) · `f2py` · L210
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l210-dger"></a>[`dger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L210) · `f2py` · L210
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l210-sger"></a>[`sger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L210) · `f2py` · L210
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l210-zgerc"></a>[`zgerc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L210) · `f2py` · L210
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l210-zgeru"></a>[`zgeru`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L210) · `f2py` · L210
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l232-cher"></a>[`cher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L232) · `f2py` · L232
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l232-csyr"></a>[`csyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L232) · `f2py` · L232
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l232-dsyr"></a>[`dsyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L232) · `f2py` · L232
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l232-ssyr"></a>[`ssyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L232) · `f2py` · L232
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l232-zher"></a>[`zher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L232) · `f2py` · L232
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l232-zsyr"></a>[`zsyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L232) · `f2py` · L232
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l260-cher2"></a>[`cher2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L260) · `f2py` · L260
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l260-dsyr2"></a>[`dsyr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L260) · `f2py` · L260
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l260-ssyr2"></a>[`ssyr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L260) · `f2py` · L260
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l260-zher2"></a>[`zher2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L260) · `f2py` · L260
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l289-chpr"></a>[`chpr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L289) · `f2py` · L289
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l289-cspr"></a>[`cspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L289) · `f2py` · L289
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l289-dspr"></a>[`dspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L289) · `f2py` · L289
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l289-sspr"></a>[`sspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L289) · `f2py` · L289
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l289-zhpr"></a>[`zhpr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L289) · `f2py` · L289
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l289-zspr"></a>[`zspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L289) · `f2py` · L289
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l317-chpr2"></a>[`chpr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L317) · `f2py` · L317
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l317-dspr2"></a>[`dspr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L317) · `f2py` · L317
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l317-sspr2"></a>[`sspr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L317) · `f2py` · L317
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l317-zhpr2"></a>[`zhpr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L317) · `f2py` · L317
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l350-ctbsv"></a>[`ctbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L350) · `f2py` · L350
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l350-dtbsv"></a>[`dtbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L350) · `f2py` · L350
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l350-stbsv"></a>[`stbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L350) · `f2py` · L350
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l350-ztbsv"></a>[`ztbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L350) · `f2py` · L350
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l383-ctpsv"></a>[`ctpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L383) · `f2py` · L383
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l383-dtpsv"></a>[`dtpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L383) · `f2py` · L383
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l383-stpsv"></a>[`stpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L383) · `f2py` · L383
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l383-ztpsv"></a>[`ztpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L383) · `f2py` · L383
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l414-ctrmv"></a>[`ctrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L414) · `f2py` · L414
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l414-dtrmv"></a>[`dtrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L414) · `f2py` · L414
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l414-strmv"></a>[`strmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L414) · `f2py` · L414
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l414-ztrmv"></a>[`ztrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L414) · `f2py` · L414
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l442-ctrsv"></a>[`ctrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L442) · `f2py` · L442
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l442-dtrsv"></a>[`dtrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L442) · `f2py` · L442
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l442-strsv"></a>[`strsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L442) · `f2py` · L442
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l442-ztrsv"></a>[`ztrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L442) · `f2py` · L442
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l474-ctbmv"></a>[`ctbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L474) · `f2py` · L474
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l474-dtbmv"></a>[`dtbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L474) · `f2py` · L474
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l474-stbmv"></a>[`stbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L474) · `f2py` · L474
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l474-ztbmv"></a>[`ztbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L474) · `f2py` · L474
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l504-ctpmv"></a>[`ctpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l504-dtpmv"></a>[`dtpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l504-stpmv"></a>[`stpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-fblas_l2-pyf-src-l504-ztpmv"></a>[`ztpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l2.pyf.src#L504) · `f2py` · L504

<a id="file-scipy-linalg-fblas_l3-pyf-src"></a>

## [`scipy/linalg/fblas_l3.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src)

- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l16-cgemm"></a>[`cgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L16) · `f2py` · L16
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l16-dgemm"></a>[`dgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L16) · `f2py` · L16
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l16-sgemm"></a>[`sgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L16) · `f2py` · L16
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l16-zgemm"></a>[`zgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L16) · `f2py` · L16
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l51-chemm"></a>[`chemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L51) · `f2py` · L51
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l51-csymm"></a>[`csymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L51) · `f2py` · L51
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l51-dsymm"></a>[`dsymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L51) · `f2py` · L51
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l51-ssymm"></a>[`ssymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L51) · `f2py` · L51
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l51-zhemm"></a>[`zhemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L51) · `f2py` · L51
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l51-zsymm"></a>[`zsymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L51) · `f2py` · L51
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l88-cherk"></a>[`cherk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l88-csyrk"></a>[`csyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l88-dsyrk"></a>[`dsyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l88-ssyrk"></a>[`ssyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l88-zherk"></a>[`zherk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l88-zsyrk"></a>[`zsyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l118-cher2k"></a>[`cher2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L118) · `f2py` · L118
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l118-csyr2k"></a>[`csyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L118) · `f2py` · L118
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l118-dsyr2k"></a>[`dsyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L118) · `f2py` · L118
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l118-ssyr2k"></a>[`ssyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L118) · `f2py` · L118
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l118-zher2k"></a>[`zher2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L118) · `f2py` · L118
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l118-zsyr2k"></a>[`zsyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L118) · `f2py` · L118
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l153-ctrmm"></a>[`ctrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L153) · `f2py` · L153
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l153-dtrmm"></a>[`dtrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L153) · `f2py` · L153
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l153-strmm"></a>[`strmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L153) · `f2py` · L153
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l153-ztrmm"></a>[`ztrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L153) · `f2py` · L153
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l189-ctrsm"></a>[`ctrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L189) · `f2py` · L189
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l189-dtrsm"></a>[`dtrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L189) · `f2py` · L189
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l189-strsm"></a>[`strsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L189) · `f2py` · L189
- [ ] <a id="scipy-linalg-fblas_l3-pyf-src-l189-ztrsm"></a>[`ztrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/fblas_l3.pyf.src#L189) · `f2py` · L189

<a id="file-scipy-linalg-flapack-pyf-src"></a>

## [`scipy/linalg/flapack.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack.pyf.src)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-flapack_64-pyf-src"></a>

## [`scipy/linalg/flapack_64.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_64.pyf.src)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-linalg-flapack_gen-pyf-src"></a>

## [`scipy/linalg/flapack_gen.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src)

- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l4-cgebal"></a>[`cgebal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l4-dgebal"></a>[`dgebal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l4-sgebal"></a>[`sgebal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l4-zgebal"></a>[`zgebal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l33-cgehrd"></a>[`cgehrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L33) · `f2py` · L33
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l33-dgehrd"></a>[`dgehrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L33) · `f2py` · L33
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l33-sgehrd"></a>[`sgehrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L33) · `f2py` · L33
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l33-zgehrd"></a>[`zgehrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L33) · `f2py` · L33
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l67-cgehrd-lwork"></a>[`cgehrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L67) · `f2py` · L67
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l67-dgehrd-lwork"></a>[`dgehrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L67) · `f2py` · L67
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l67-sgehrd-lwork"></a>[`sgehrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L67) · `f2py` · L67
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l67-zgehrd-lwork"></a>[`zgehrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L67) · `f2py` · L67
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l82-cgesv"></a>[`cgesv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L82) · `f2py` · L82
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l82-dgesv"></a>[`dgesv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L82) · `f2py` · L82
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l82-sgesv"></a>[`sgesv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L82) · `f2py` · L82
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l82-zgesv"></a>[`zgesv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L82) · `f2py` · L82
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l102-dgesvx"></a>[`dgesvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L102) · `f2py` · L102
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l102-sgesvx"></a>[`sgesvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L102) · `f2py` · L102
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l135-cgesvx"></a>[`cgesvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L135) · `f2py` · L135
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l135-zgesvx"></a>[`zgesvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L135) · `f2py` · L135
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l168-cgecon"></a>[`cgecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L168) · `f2py` · L168
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l168-dgecon"></a>[`dgecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L168) · `f2py` · L168
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l168-sgecon"></a>[`sgecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L168) · `f2py` · L168
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l168-zgecon"></a>[`zgecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L168) · `f2py` · L168
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l186-cgetrf"></a>[`cgetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L186) · `f2py` · L186
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l186-dgetrf"></a>[`dgetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L186) · `f2py` · L186
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l186-sgetrf"></a>[`sgetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L186) · `f2py` · L186
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l186-zgetrf"></a>[`zgetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L186) · `f2py` · L186
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l202-cgetrs"></a>[`cgetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L202) · `f2py` · L202
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l202-dgetrs"></a>[`dgetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L202) · `f2py` · L202
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l202-sgetrs"></a>[`sgetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L202) · `f2py` · L202
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l202-zgetrs"></a>[`zgetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L202) · `f2py` · L202
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l224-cgetc2"></a>[`cgetc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L224) · `f2py` · L224
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l224-dgetc2"></a>[`dgetc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L224) · `f2py` · L224
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l224-sgetc2"></a>[`sgetc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L224) · `f2py` · L224
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l224-zgetc2"></a>[`zgetc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L224) · `f2py` · L224
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l242-cgesc2"></a>[`cgesc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L242) · `f2py` · L242
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l242-dgesc2"></a>[`dgesc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L242) · `f2py` · L242
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l242-sgesc2"></a>[`sgesc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L242) · `f2py` · L242
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l242-zgesc2"></a>[`zgesc2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L242) · `f2py` · L242
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l261-cgetri"></a>[`cgetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l261-dgetri"></a>[`dgetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l261-sgetri"></a>[`sgetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l261-zgetri"></a>[`zgetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l279-cgetri-lwork"></a>[`cgetri_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L279) · `f2py` · L279
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l279-dgetri-lwork"></a>[`dgetri_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L279) · `f2py` · L279
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l279-sgetri-lwork"></a>[`sgetri_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L279) · `f2py` · L279
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l279-zgetri-lwork"></a>[`zgetri_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L279) · `f2py` · L279
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l293-dgesdd"></a>[`dgesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L293) · `f2py` · L293
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l293-sgesdd"></a>[`sgesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L293) · `f2py` · L293
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l327-dgesdd-lwork"></a>[`dgesdd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L327) · `f2py` · L327
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l327-sgesdd-lwork"></a>[`sgesdd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L327) · `f2py` · L327
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l352-cgesdd"></a>[`cgesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L352) · `f2py` · L352
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l352-zgesdd"></a>[`zgesdd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L352) · `f2py` · L352
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l387-cgesdd-lwork"></a>[`cgesdd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L387) · `f2py` · L387
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l387-zgesdd-lwork"></a>[`zgesdd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L387) · `f2py` · L387
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l413-dgesvd"></a>[`dgesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L413) · `f2py` · L413
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l413-sgesvd"></a>[`sgesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L413) · `f2py` · L413
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l445-dgesvd-lwork"></a>[`dgesvd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L445) · `f2py` · L445
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l445-sgesvd-lwork"></a>[`sgesvd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L445) · `f2py` · L445
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l469-cgesvd"></a>[`cgesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L469) · `f2py` · L469
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l469-zgesvd"></a>[`zgesvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L469) · `f2py` · L469
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l502-cgesvd-lwork"></a>[`cgesvd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L502) · `f2py` · L502
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l502-zgesvd-lwork"></a>[`zgesvd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L502) · `f2py` · L502
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l527-cgels"></a>[`cgels`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L527) · `f2py` · L527
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l527-dgels"></a>[`dgels`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L527) · `f2py` · L527
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l527-sgels"></a>[`sgels`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L527) · `f2py` · L527
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l527-zgels"></a>[`zgels`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L527) · `f2py` · L527
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l548-cgels-lwork"></a>[`cgels_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L548) · `f2py` · L548
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l548-dgels-lwork"></a>[`dgels_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L548) · `f2py` · L548
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l548-sgels-lwork"></a>[`sgels_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L548) · `f2py` · L548
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l548-zgels-lwork"></a>[`zgels_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L548) · `f2py` · L548
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l571-dgelss"></a>[`dgelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L571) · `f2py` · L571
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l571-sgelss"></a>[`sgelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L571) · `f2py` · L571
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l601-dgelss-lwork"></a>[`dgelss_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L601) · `f2py` · L601
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l601-sgelss-lwork"></a>[`sgelss_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L601) · `f2py` · L601
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l626-cgelss"></a>[`cgelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L626) · `f2py` · L626
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l626-zgelss"></a>[`zgelss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L626) · `f2py` · L626
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l657-cgelss-lwork"></a>[`cgelss_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L657) · `f2py` · L657
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l657-zgelss-lwork"></a>[`zgelss_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L657) · `f2py` · L657
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l684-dgelsy"></a>[`dgelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L684) · `f2py` · L684
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l684-sgelsy"></a>[`sgelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L684) · `f2py` · L684
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l713-dgelsy-lwork"></a>[`dgelsy_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L713) · `f2py` · L713
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l713-sgelsy-lwork"></a>[`sgelsy_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L713) · `f2py` · L713
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l739-cgelsy"></a>[`cgelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L739) · `f2py` · L739
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l739-zgelsy"></a>[`zgelsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L739) · `f2py` · L739
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l769-cgelsy-lwork"></a>[`cgelsy_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L769) · `f2py` · L769
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l769-zgelsy-lwork"></a>[`zgelsy_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L769) · `f2py` · L769
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l796-dgelsd"></a>[`dgelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L796) · `f2py` · L796
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l796-sgelsd"></a>[`sgelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L796) · `f2py` · L796
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l828-dgelsd-lwork"></a>[`dgelsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L828) · `f2py` · L828
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l828-sgelsd-lwork"></a>[`sgelsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L828) · `f2py` · L828
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l856-cgelsd"></a>[`cgelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L856) · `f2py` · L856
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l856-zgelsd"></a>[`zgelsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L856) · `f2py` · L856
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l891-cgelsd-lwork"></a>[`cgelsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L891) · `f2py` · L891
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l891-zgelsd-lwork"></a>[`zgelsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L891) · `f2py` · L891
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l920-dgeqp3"></a>[`dgeqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L920) · `f2py` · L920
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l920-sgeqp3"></a>[`sgeqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L920) · `f2py` · L920
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l939-cgeqp3"></a>[`cgeqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L939) · `f2py` · L939
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l939-zgeqp3"></a>[`zgeqp3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L939) · `f2py` · L939
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l961-cgeqrf"></a>[`cgeqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L961) · `f2py` · L961
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l961-dgeqrf"></a>[`dgeqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L961) · `f2py` · L961
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l961-sgeqrf"></a>[`sgeqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L961) · `f2py` · L961
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l961-zgeqrf"></a>[`zgeqrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L961) · `f2py` · L961
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l981-cgeqrf-lwork"></a>[`cgeqrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L981) · `f2py` · L981
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l981-dgeqrf-lwork"></a>[`dgeqrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L981) · `f2py` · L981
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l981-sgeqrf-lwork"></a>[`sgeqrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L981) · `f2py` · L981
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l981-zgeqrf-lwork"></a>[`zgeqrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L981) · `f2py` · L981
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l999-cgeqrfp"></a>[`cgeqrfp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L999) · `f2py` · L999
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l999-dgeqrfp"></a>[`dgeqrfp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L999) · `f2py` · L999
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l999-sgeqrfp"></a>[`sgeqrfp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L999) · `f2py` · L999
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l999-zgeqrfp"></a>[`zgeqrfp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L999) · `f2py` · L999
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1027-cgeqrfp-lwork"></a>[`cgeqrfp_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1027) · `f2py` · L1027
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1027-dgeqrfp-lwork"></a>[`dgeqrfp_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1027) · `f2py` · L1027
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1027-sgeqrfp-lwork"></a>[`sgeqrfp_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1027) · `f2py` · L1027
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1027-zgeqrfp-lwork"></a>[`zgeqrfp_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1027) · `f2py` · L1027
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1045-cgerqf"></a>[`cgerqf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1045) · `f2py` · L1045
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1045-dgerqf"></a>[`dgerqf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1045) · `f2py` · L1045
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1045-sgerqf"></a>[`sgerqf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1045) · `f2py` · L1045
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1045-zgerqf"></a>[`zgerqf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1045) · `f2py` · L1045
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1065-dgeev"></a>[`dgeev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1065) · `f2py` · L1065
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1065-sgeev"></a>[`sgeev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1065) · `f2py` · L1065
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1097-dgeev-lwork"></a>[`dgeev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1097) · `f2py` · L1097
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1097-sgeev-lwork"></a>[`sgeev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1097) · `f2py` · L1097
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1128-cgeev"></a>[`cgeev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1128) · `f2py` · L1128
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1128-zgeev"></a>[`zgeev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1128) · `f2py` · L1128
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1160-cgeev-lwork"></a>[`cgeev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1160) · `f2py` · L1160
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1160-zgeev-lwork"></a>[`zgeev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1160) · `f2py` · L1160
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1192-cgees"></a>[`cgees`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1192) · `f2py` · L1192
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1192-zgees"></a>[`zgees`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1192) · `f2py` · L1192
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1222-dgees"></a>[`dgees`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1222) · `f2py` · L1222
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1222-sgees"></a>[`sgees`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1222) · `f2py` · L1222
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1253-dgges"></a>[`dgges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1253) · `f2py` · L1253
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1253-sgges"></a>[`sgges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1253) · `f2py` · L1253
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1289-cgges"></a>[`cgges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1289) · `f2py` · L1289
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1289-zgges"></a>[`zgges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1289) · `f2py` · L1289
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1325-dggev"></a>[`dggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1325) · `f2py` · L1325
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1325-sggev"></a>[`sggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1325) · `f2py` · L1325
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1360-cggev"></a>[`cggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1360) · `f2py` · L1360
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1360-zggev"></a>[`zggev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1360) · `f2py` · L1360
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1395-cgeequ"></a>[`cgeequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1395) · `f2py` · L1395
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1395-dgeequ"></a>[`dgeequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1395) · `f2py` · L1395
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1395-sgeequ"></a>[`sgeequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1395) · `f2py` · L1395
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1395-zgeequ"></a>[`zgeequ`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1395) · `f2py` · L1395
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1414-cgeequb"></a>[`cgeequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1414) · `f2py` · L1414
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1414-dgeequb"></a>[`dgeequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1414) · `f2py` · L1414
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1414-sgeequb"></a>[`sgeequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1414) · `f2py` · L1414
- [ ] <a id="scipy-linalg-flapack_gen-pyf-src-l1414-zgeequb"></a>[`zgeequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen.pyf.src#L1414) · `f2py` · L1414

<a id="file-scipy-linalg-flapack_gen_banded-pyf-src"></a>

## [`scipy/linalg/flapack_gen_banded.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src)

- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l4-cgbsv"></a>[`cgbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l4-dgbsv"></a>[`dgbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l4-sgbsv"></a>[`sgbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l4-zgbsv"></a>[`zgbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l27-cgbtrf"></a>[`cgbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L27) · `f2py` · L27
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l27-dgbtrf"></a>[`dgbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L27) · `f2py` · L27
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l27-sgbtrf"></a>[`sgbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L27) · `f2py` · L27
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l27-zgbtrf"></a>[`zgbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L27) · `f2py` · L27
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l50-cgbtrs"></a>[`cgbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l50-dgbtrs"></a>[`dgbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l50-sgbtrs"></a>[`sgbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l50-zgbtrs"></a>[`zgbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L50) · `f2py` · L50
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l82-dgbcon"></a>[`dgbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L82) · `f2py` · L82
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l82-sgbcon"></a>[`sgbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L82) · `f2py` · L82
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l108-cgbcon"></a>[`cgbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L108) · `f2py` · L108
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l108-zgbcon"></a>[`zgbcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L108) · `f2py` · L108
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l134-clangb"></a>[`clangb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L134) · `f2py` · L134
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l134-dlangb"></a>[`dlangb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L134) · `f2py` · L134
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l134-slangb"></a>[`slangb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L134) · `f2py` · L134
- [ ] <a id="scipy-linalg-flapack_gen_banded-pyf-src-l134-zlangb"></a>[`zlangb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_banded.pyf.src#L134) · `f2py` · L134

<a id="file-scipy-linalg-flapack_gen_tri-pyf-src"></a>

## [`scipy/linalg/flapack_gen_tri.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src)

- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l4-cgtsv"></a>[`cgtsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l4-dgtsv"></a>[`dgtsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l4-sgtsv"></a>[`sgtsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l4-zgtsv"></a>[`zgtsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l18-cgttrf"></a>[`cgttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L18) · `f2py` · L18
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l18-dgttrf"></a>[`dgttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L18) · `f2py` · L18
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l18-sgttrf"></a>[`sgttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L18) · `f2py` · L18
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l18-zgttrf"></a>[`zgttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L18) · `f2py` · L18
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l43-cgttrs"></a>[`cgttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L43) · `f2py` · L43
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l43-dgttrs"></a>[`dgttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L43) · `f2py` · L43
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l43-sgttrs"></a>[`sgttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L43) · `f2py` · L43
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l43-zgttrs"></a>[`zgttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L43) · `f2py` · L43
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l69-dgtcon"></a>[`dgtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L69) · `f2py` · L69
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l69-sgtcon"></a>[`sgtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L69) · `f2py` · L69
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l95-cgtcon"></a>[`cgtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L95) · `f2py` · L95
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l95-zgtcon"></a>[`zgtcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L95) · `f2py` · L95
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l120-dgtsvx"></a>[`dgtsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L120) · `f2py` · L120
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l120-sgtsvx"></a>[`sgtsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L120) · `f2py` · L120
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l157-cgtsvx"></a>[`cgtsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L157) · `f2py` · L157
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l157-zgtsvx"></a>[`zgtsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L157) · `f2py` · L157
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l199-dstev"></a>[`dstev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L199) · `f2py` · L199
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l199-sstev"></a>[`sstev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L199) · `f2py` · L199
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l218-dstebz"></a>[`dstebz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L218) · `f2py` · L218
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l218-sstebz"></a>[`sstebz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L218) · `f2py` · L218
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l247-dsterf"></a>[`dsterf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L247) · `f2py` · L247
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l247-ssterf"></a>[`ssterf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L247) · `f2py` · L247
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l261-dstein"></a>[`dstein`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l261-sstein"></a>[`sstein`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l285-dstemr"></a>[`dstemr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L285) · `f2py` · L285
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l285-sstemr"></a>[`sstemr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L285) · `f2py` · L285
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l316-dstemr-lwork"></a>[`dstemr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L316) · `f2py` · L316
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l316-sstemr-lwork"></a>[`sstemr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L316) · `f2py` · L316
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l347-dstevd"></a>[`dstevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L347) · `f2py` · L347
- [ ] <a id="scipy-linalg-flapack_gen_tri-pyf-src-l347-sstevd"></a>[`sstevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_gen_tri.pyf.src#L347) · `f2py` · L347

<a id="file-scipy-linalg-flapack_other-pyf-src"></a>

## [`scipy/linalg/flapack_other.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src)

- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l4-dgejsv"></a>[`dgejsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l4-sgejsv"></a>[`sgejsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l45-dtrexc"></a>[`dtrexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L45) · `f2py` · L45
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l45-strexc"></a>[`strexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L45) · `f2py` · L45
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l65-ctrexc"></a>[`ctrexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L65) · `f2py` · L65
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l65-ztrexc"></a>[`ztrexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L65) · `f2py` · L65
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l84-dtgexc"></a>[`dtgexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L84) · `f2py` · L84
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l84-stgexc"></a>[`stgexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L84) · `f2py` · L84
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l110-ctgexc"></a>[`ctgexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L110) · `f2py` · L110
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l110-ztgexc"></a>[`ztgexc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L110) · `f2py` · L110
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l134-dtrsen"></a>[`dtrsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L134) · `f2py` · L134
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l134-strsen"></a>[`strsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L134) · `f2py` · L134
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l164-dtrsen-lwork"></a>[`dtrsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L164) · `f2py` · L164
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l164-strsen-lwork"></a>[`strsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L164) · `f2py` · L164
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l193-ctrsen"></a>[`ctrsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L193) · `f2py` · L193
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l193-ztrsen"></a>[`ztrsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L193) · `f2py` · L193
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l220-ctrsen-lwork"></a>[`ctrsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L220) · `f2py` · L220
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l220-ztrsen-lwork"></a>[`ztrsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L220) · `f2py` · L220
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l246-dtgsen"></a>[`dtgsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L246) · `f2py` · L246
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l246-stgsen"></a>[`stgsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L246) · `f2py` · L246
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l283-dtgsen-lwork"></a>[`dtgsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L283) · `f2py` · L283
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l283-stgsen-lwork"></a>[`stgsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L283) · `f2py` · L283
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l319-ctgsen"></a>[`ctgsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L319) · `f2py` · L319
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l319-ztgsen"></a>[`ztgsen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L319) · `f2py` · L319
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l354-ctgsen-lwork"></a>[`ctgsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L354) · `f2py` · L354
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l354-ztgsen-lwork"></a>[`ztgsen_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L354) · `f2py` · L354
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l389-dtgsyl"></a>[`dtgsyl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L389) · `f2py` · L389
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l389-stgsyl"></a>[`stgsyl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L389) · `f2py` · L389
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l437-dpbtrf"></a>[`dpbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L437) · `f2py` · L437
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l437-spbtrf"></a>[`spbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L437) · `f2py` · L437
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l457-cpbtrf"></a>[`cpbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L457) · `f2py` · L457
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l457-zpbtrf"></a>[`zpbtrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L457) · `f2py` · L457
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l477-dpbtrs"></a>[`dpbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L477) · `f2py` · L477
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l477-spbtrs"></a>[`spbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L477) · `f2py` · L477
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l502-cpbtrs"></a>[`cpbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L502) · `f2py` · L502
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l502-zpbtrs"></a>[`zpbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L502) · `f2py` · L502
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l526-ctrtrs"></a>[`ctrtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L526) · `f2py` · L526
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l526-dtrtrs"></a>[`dtrtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L526) · `f2py` · L526
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l526-strtrs"></a>[`strtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L526) · `f2py` · L526
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l526-ztrtrs"></a>[`ztrtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L526) · `f2py` · L526
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l549-ctrcon"></a>[`ctrcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L549) · `f2py` · L549
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l549-dtrcon"></a>[`dtrcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L549) · `f2py` · L549
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l549-strcon"></a>[`strcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L549) · `f2py` · L549
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l549-ztrcon"></a>[`ztrcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L549) · `f2py` · L549
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l571-ctbtrs"></a>[`ctbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L571) · `f2py` · L571
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l571-dtbtrs"></a>[`dtbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L571) · `f2py` · L571
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l571-stbtrs"></a>[`stbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L571) · `f2py` · L571
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l571-ztbtrs"></a>[`ztbtrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L571) · `f2py` · L571
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l601-dpbsv"></a>[`dpbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L601) · `f2py` · L601
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l601-spbsv"></a>[`spbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L601) · `f2py` · L601
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l632-cpbsv"></a>[`cpbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L632) · `f2py` · L632
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l632-zpbsv"></a>[`zpbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L632) · `f2py` · L632
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l662-dorcsd"></a>[`dorcsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L662) · `f2py` · L662
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l662-sorcsd"></a>[`sorcsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L662) · `f2py` · L662
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l729-dorcsd-lwork"></a>[`dorcsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L729) · `f2py` · L729
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l729-sorcsd-lwork"></a>[`sorcsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L729) · `f2py` · L729
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l767-cuncsd"></a>[`cuncsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L767) · `f2py` · L767
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l767-zuncsd"></a>[`zuncsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L767) · `f2py` · L767
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l837-cuncsd-lwork"></a>[`cuncsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L837) · `f2py` · L837
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l837-zuncsd-lwork"></a>[`zuncsd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L837) · `f2py` · L837
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l877-dorghr"></a>[`dorghr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L877) · `f2py` · L877
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l877-sorghr"></a>[`sorghr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L877) · `f2py` · L877
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l896-dorghr-lwork"></a>[`dorghr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L896) · `f2py` · L896
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l896-sorghr-lwork"></a>[`sorghr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L896) · `f2py` · L896
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l912-cunghr"></a>[`cunghr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L912) · `f2py` · L912
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l912-zunghr"></a>[`zunghr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L912) · `f2py` · L912
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l930-cunghr-lwork"></a>[`cunghr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L930) · `f2py` · L930
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l930-zunghr-lwork"></a>[`zunghr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L930) · `f2py` · L930
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l946-dorgqr"></a>[`dorgqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L946) · `f2py` · L946
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l946-sorgqr"></a>[`sorgqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L946) · `f2py` · L946
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l968-cungqr"></a>[`cungqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L968) · `f2py` · L968
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l968-zungqr"></a>[`zungqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L968) · `f2py` · L968
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l990-dormqr"></a>[`dormqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L990) · `f2py` · L990
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l990-sormqr"></a>[`sormqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L990) · `f2py` · L990
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1016-cunmqr"></a>[`cunmqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1016) · `f2py` · L1016
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1016-zunmqr"></a>[`zunmqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1016) · `f2py` · L1016
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1042-cgeqrt"></a>[`cgeqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1042) · `f2py` · L1042
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1042-dgeqrt"></a>[`dgeqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1042) · `f2py` · L1042
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1042-sgeqrt"></a>[`sgeqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1042) · `f2py` · L1042
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1042-zgeqrt"></a>[`zgeqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1042) · `f2py` · L1042
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1064-cgemqrt"></a>[`cgemqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1064) · `f2py` · L1064
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1064-dgemqrt"></a>[`dgemqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1064) · `f2py` · L1064
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1064-sgemqrt"></a>[`sgemqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1064) · `f2py` · L1064
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1064-zgemqrt"></a>[`zgemqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1064) · `f2py` · L1064
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1092-ctpqrt"></a>[`ctpqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1092) · `f2py` · L1092
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1092-dtpqrt"></a>[`dtpqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1092) · `f2py` · L1092
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1092-stpqrt"></a>[`stpqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1092) · `f2py` · L1092
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1092-ztpqrt"></a>[`ztpqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1092) · `f2py` · L1092
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1119-ctpmqrt"></a>[`ctpmqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1119) · `f2py` · L1119
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1119-dtpmqrt"></a>[`dtpmqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1119) · `f2py` · L1119
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1119-stpmqrt"></a>[`stpmqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1119) · `f2py` · L1119
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1119-ztpmqrt"></a>[`ztpmqrt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1119) · `f2py` · L1119
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1152-cunmrz"></a>[`cunmrz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1152) · `f2py` · L1152
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1152-dormrz"></a>[`dormrz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1152) · `f2py` · L1152
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1152-sormrz"></a>[`sormrz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1152) · `f2py` · L1152
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1152-zunmrz"></a>[`zunmrz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1152) · `f2py` · L1152
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1189-cunmrz-lwork"></a>[`cunmrz_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1189) · `f2py` · L1189
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1189-dormrz-lwork"></a>[`dormrz_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1189) · `f2py` · L1189
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1189-sormrz-lwork"></a>[`sormrz_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1189) · `f2py` · L1189
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1189-zunmrz-lwork"></a>[`zunmrz_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1189) · `f2py` · L1189
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1226-dorgrq"></a>[`dorgrq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1226) · `f2py` · L1226
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1226-sorgrq"></a>[`sorgrq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1226) · `f2py` · L1226
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1248-cungrq"></a>[`cungrq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1248) · `f2py` · L1248
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1248-zungrq"></a>[`zungrq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1248) · `f2py` · L1248
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1270-ctrtri"></a>[`ctrtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1270) · `f2py` · L1270
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1270-dtrtri"></a>[`dtrtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1270) · `f2py` · L1270
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1270-strtri"></a>[`strtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1270) · `f2py` · L1270
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1270-ztrtri"></a>[`ztrtri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1270) · `f2py` · L1270
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1292-ctrsyl"></a>[`ctrsyl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1292) · `f2py` · L1292
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1292-dtrsyl"></a>[`dtrsyl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1292) · `f2py` · L1292
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1292-strsyl"></a>[`strsyl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1292) · `f2py` · L1292
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1292-ztrsyl"></a>[`ztrsyl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1292) · `f2py` · L1292
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1343-chbevd"></a>[`chbevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1343) · `f2py` · L1343
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1343-zhbevd"></a>[`zhbevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1343) · `f2py` · L1343
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1384-chbevx"></a>[`chbevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1384) · `f2py` · L1384
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1384-zhbevx"></a>[`zhbevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1384) · `f2py` · L1384
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1457-cgglse"></a>[`cgglse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1457) · `f2py` · L1457
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1457-dgglse"></a>[`dgglse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1457) · `f2py` · L1457
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1457-sgglse"></a>[`sgglse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1457) · `f2py` · L1457
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1457-zgglse"></a>[`zgglse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1457) · `f2py` · L1457
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1499-cgglse-lwork"></a>[`cgglse_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1499) · `f2py` · L1499
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1499-dgglse-lwork"></a>[`dgglse_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1499) · `f2py` · L1499
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1499-sgglse-lwork"></a>[`sgglse_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1499) · `f2py` · L1499
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1499-zgglse-lwork"></a>[`zgglse_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1499) · `f2py` · L1499
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1524-cppcon"></a>[`cppcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1524) · `f2py` · L1524
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1524-dppcon"></a>[`dppcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1524) · `f2py` · L1524
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1524-sppcon"></a>[`sppcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1524) · `f2py` · L1524
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1524-zppcon"></a>[`zppcon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1524) · `f2py` · L1524
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1548-cppsv"></a>[`cppsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1548) · `f2py` · L1548
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1548-dppsv"></a>[`dppsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1548) · `f2py` · L1548
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1548-sppsv"></a>[`sppsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1548) · `f2py` · L1548
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1548-zppsv"></a>[`zppsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1548) · `f2py` · L1548
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1575-cpptrf"></a>[`cpptrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1575) · `f2py` · L1575
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1575-dpptrf"></a>[`dpptrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1575) · `f2py` · L1575
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1575-spptrf"></a>[`spptrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1575) · `f2py` · L1575
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1575-zpptrf"></a>[`zpptrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1575) · `f2py` · L1575
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1595-cpptri"></a>[`cpptri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1595) · `f2py` · L1595
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1595-dpptri"></a>[`dpptri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1595) · `f2py` · L1595
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1595-spptri"></a>[`spptri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1595) · `f2py` · L1595
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1595-zpptri"></a>[`zpptri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1595) · `f2py` · L1595
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1611-cpptrs"></a>[`cpptrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1611) · `f2py` · L1611
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1611-dpptrs"></a>[`dpptrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1611) · `f2py` · L1611
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1611-spptrs"></a>[`spptrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1611) · `f2py` · L1611
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1611-zpptrs"></a>[`zpptrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1611) · `f2py` · L1611
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1630-dsbev"></a>[`dsbev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1630) · `f2py` · L1630
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1630-ssbev"></a>[`ssbev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1630) · `f2py` · L1630
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1662-dsbevd"></a>[`dsbevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1662) · `f2py` · L1662
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1662-ssbevd"></a>[`ssbevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1662) · `f2py` · L1662
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1695-dsbevx"></a>[`dsbevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1695) · `f2py` · L1695
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1695-ssbevx"></a>[`ssbevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1695) · `f2py` · L1695
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1771-chfrk"></a>[`chfrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1771) · `f2py` · L1771
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1771-dsfrk"></a>[`dsfrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1771) · `f2py` · L1771
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1771-ssfrk"></a>[`ssfrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1771) · `f2py` · L1771
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1771-zhfrk"></a>[`zhfrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1771) · `f2py` · L1771
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1799-ctpttf"></a>[`ctpttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1799) · `f2py` · L1799
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1799-dtpttf"></a>[`dtpttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1799) · `f2py` · L1799
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1799-stpttf"></a>[`stpttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1799) · `f2py` · L1799
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1799-ztpttf"></a>[`ztpttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1799) · `f2py` · L1799
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1818-ctpttr"></a>[`ctpttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1818) · `f2py` · L1818
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1818-dtpttr"></a>[`dtpttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1818) · `f2py` · L1818
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1818-stpttr"></a>[`stpttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1818) · `f2py` · L1818
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1818-ztpttr"></a>[`ztpttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1818) · `f2py` · L1818
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1837-ctfttp"></a>[`ctfttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1837) · `f2py` · L1837
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1837-dtfttp"></a>[`dtfttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1837) · `f2py` · L1837
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1837-stfttp"></a>[`stfttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1837) · `f2py` · L1837
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1837-ztfttp"></a>[`ztfttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1837) · `f2py` · L1837
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1856-ctfttr"></a>[`ctfttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1856) · `f2py` · L1856
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1856-dtfttr"></a>[`dtfttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1856) · `f2py` · L1856
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1856-stfttr"></a>[`stfttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1856) · `f2py` · L1856
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1856-ztfttr"></a>[`ztfttr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1856) · `f2py` · L1856
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1875-ctrttf"></a>[`ctrttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1875) · `f2py` · L1875
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1875-dtrttf"></a>[`dtrttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1875) · `f2py` · L1875
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1875-strttf"></a>[`strttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1875) · `f2py` · L1875
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1875-ztrttf"></a>[`ztrttf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1875) · `f2py` · L1875
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1893-ctrttp"></a>[`ctrttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1893) · `f2py` · L1893
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1893-dtrttp"></a>[`dtrttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1893) · `f2py` · L1893
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1893-strttp"></a>[`strttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1893) · `f2py` · L1893
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1893-ztrttp"></a>[`ztrttp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1893) · `f2py` · L1893
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1910-ctfsm"></a>[`ctfsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1910) · `f2py` · L1910
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1910-dtfsm"></a>[`dtfsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1910) · `f2py` · L1910
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1910-stfsm"></a>[`stfsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1910) · `f2py` · L1910
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1910-ztfsm"></a>[`ztfsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1910) · `f2py` · L1910
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1944-cpftrf"></a>[`cpftrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1944) · `f2py` · L1944
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1944-dpftrf"></a>[`dpftrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1944) · `f2py` · L1944
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1944-spftrf"></a>[`spftrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1944) · `f2py` · L1944
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1944-zpftrf"></a>[`zpftrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1944) · `f2py` · L1944
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1966-cpftri"></a>[`cpftri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1966) · `f2py` · L1966
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1966-dpftri"></a>[`dpftri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1966) · `f2py` · L1966
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1966-spftri"></a>[`spftri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1966) · `f2py` · L1966
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1966-zpftri"></a>[`zpftri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1966) · `f2py` · L1966
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1985-cpftrs"></a>[`cpftrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1985) · `f2py` · L1985
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1985-dpftrs"></a>[`dpftrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1985) · `f2py` · L1985
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1985-spftrs"></a>[`spftrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1985) · `f2py` · L1985
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l1985-zpftrs"></a>[`zpftrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L1985) · `f2py` · L1985
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2006-ctzrzf"></a>[`ctzrzf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2006) · `f2py` · L2006
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2006-dtzrzf"></a>[`dtzrzf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2006) · `f2py` · L2006
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2006-stzrzf"></a>[`stzrzf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2006) · `f2py` · L2006
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2006-ztzrzf"></a>[`ztzrzf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2006) · `f2py` · L2006
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2031-ctzrzf-lwork"></a>[`ctzrzf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2031) · `f2py` · L2031
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2031-dtzrzf-lwork"></a>[`dtzrzf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2031) · `f2py` · L2031
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2031-stzrzf-lwork"></a>[`stzrzf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2031) · `f2py` · L2031
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2031-ztzrzf-lwork"></a>[`ztzrzf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2031) · `f2py` · L2031
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2048-dlasd4"></a>[`dlasd4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2048) · `f2py` · L2048
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2048-slasd4"></a>[`slasd4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2048) · `f2py` · L2048
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2070-clauum"></a>[`clauum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2070) · `f2py` · L2070
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2070-dlauum"></a>[`dlauum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2070) · `f2py` · L2070
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2070-slauum"></a>[`slauum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2070) · `f2py` · L2070
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2070-zlauum"></a>[`zlauum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2070) · `f2py` · L2070
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2089-claswp"></a>[`claswp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2089) · `f2py` · L2089
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2089-dlaswp"></a>[`dlaswp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2089) · `f2py` · L2089
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2089-slaswp"></a>[`slaswp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2089) · `f2py` · L2089
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2089-zlaswp"></a>[`zlaswp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2089) · `f2py` · L2089
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2142-dlamch"></a>[`dlamch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2142) · `f2py` · L2142
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2151-slamch"></a>[`slamch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2151) · `f2py` · L2151
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2160-dlange"></a>[`dlange`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2160) · `f2py` · L2160
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2160-slange"></a>[`slange`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2160) · `f2py` · L2160
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2177-clange"></a>[`clange`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2177) · `f2py` · L2177
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2177-zlange"></a>[`zlange`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2177) · `f2py` · L2177
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2194-clantr"></a>[`clantr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2194) · `f2py` · L2194
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2194-dlantr"></a>[`dlantr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2194) · `f2py` · L2194
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2194-slantr"></a>[`slantr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2194) · `f2py` · L2194
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2194-zlantr"></a>[`zlantr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2194) · `f2py` · L2194
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2217-clarfg"></a>[`clarfg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2217) · `f2py` · L2217
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2217-dlarfg"></a>[`dlarfg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2217) · `f2py` · L2217
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2217-slarfg"></a>[`slarfg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2217) · `f2py` · L2217
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2217-zlarfg"></a>[`zlarfg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2217) · `f2py` · L2217
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2228-clarf"></a>[`clarf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2228) · `f2py` · L2228
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2228-dlarf"></a>[`dlarf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2228) · `f2py` · L2228
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2228-slarf"></a>[`slarf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2228) · `f2py` · L2228
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2228-zlarf"></a>[`zlarf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2228) · `f2py` · L2228
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2244-clartg"></a>[`clartg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2244) · `f2py` · L2244
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2244-dlartg"></a>[`dlartg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2244) · `f2py` · L2244
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2244-slartg"></a>[`slartg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2244) · `f2py` · L2244
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2244-zlartg"></a>[`zlartg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2244) · `f2py` · L2244
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2252-crot"></a>[`crot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2252) · `f2py` · L2252
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2252-zrot"></a>[`zrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2252) · `f2py` · L2252
- [ ] <a id="scipy-linalg-flapack_other-pyf-src-l2270-ilaver"></a>[`ilaver`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_other.pyf.src#L2270) · `f2py` · L2270

<a id="file-scipy-linalg-flapack_pos_def-pyf-src"></a>

## [`scipy/linalg/flapack_pos_def.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src)

- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l4-cpstrf"></a>[`cpstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l4-dpstrf"></a>[`dpstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l4-spstrf"></a>[`spstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l4-zpstrf"></a>[`zpstrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l28-cpstf2"></a>[`cpstf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L28) · `f2py` · L28
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l28-dpstf2"></a>[`dpstf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L28) · `f2py` · L28
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l28-spstf2"></a>[`spstf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L28) · `f2py` · L28
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l28-zpstf2"></a>[`zpstf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L28) · `f2py` · L28
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l52-cposv"></a>[`cposv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L52) · `f2py` · L52
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l52-dposv"></a>[`dposv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L52) · `f2py` · L52
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l52-sposv"></a>[`sposv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L52) · `f2py` · L52
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l52-zposv"></a>[`zposv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L52) · `f2py` · L52
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l75-cposvx"></a>[`cposvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L75) · `f2py` · L75
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l75-dposvx"></a>[`dposvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L75) · `f2py` · L75
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l75-sposvx"></a>[`sposvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L75) · `f2py` · L75
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l75-zposvx"></a>[`zposvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L75) · `f2py` · L75
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l105-cpocon"></a>[`cpocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L105) · `f2py` · L105
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l105-dpocon"></a>[`dpocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L105) · `f2py` · L105
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l105-spocon"></a>[`spocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L105) · `f2py` · L105
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l105-zpocon"></a>[`zpocon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L105) · `f2py` · L105
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l124-dpotrf"></a>[`dpotrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L124) · `f2py` · L124
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l124-spotrf"></a>[`spotrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L124) · `f2py` · L124
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l144-cpotrf"></a>[`cpotrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L144) · `f2py` · L144
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l144-zpotrf"></a>[`zpotrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L144) · `f2py` · L144
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l164-cpotrs"></a>[`cpotrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L164) · `f2py` · L164
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l164-dpotrs"></a>[`dpotrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L164) · `f2py` · L164
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l164-spotrs"></a>[`spotrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L164) · `f2py` · L164
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l164-zpotrs"></a>[`zpotrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L164) · `f2py` · L164
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l187-cpotri"></a>[`cpotri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L187) · `f2py` · L187
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l187-dpotri"></a>[`dpotri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L187) · `f2py` · L187
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l187-spotri"></a>[`spotri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L187) · `f2py` · L187
- [ ] <a id="scipy-linalg-flapack_pos_def-pyf-src-l187-zpotri"></a>[`zpotri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def.pyf.src#L187) · `f2py` · L187

<a id="file-scipy-linalg-flapack_pos_def_tri-pyf-src"></a>

## [`scipy/linalg/flapack_pos_def_tri.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src)

- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l4-cptsv"></a>[`cptsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l4-dptsv"></a>[`dptsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l4-sptsv"></a>[`sptsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l4-zptsv"></a>[`zptsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l17-cpttrf"></a>[`cpttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l17-dpttrf"></a>[`dpttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l17-spttrf"></a>[`spttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l17-zpttrf"></a>[`zpttrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L17) · `f2py` · L17
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l35-dpttrs"></a>[`dpttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L35) · `f2py` · L35
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l35-spttrs"></a>[`spttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L35) · `f2py` · L35
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l61-cpttrs"></a>[`cpttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L61) · `f2py` · L61
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l61-zpttrs"></a>[`zpttrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L61) · `f2py` · L61
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l88-cpteqr"></a>[`cpteqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l88-dpteqr"></a>[`dpteqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l88-spteqr"></a>[`spteqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l88-zpteqr"></a>[`zpteqr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L88) · `f2py` · L88
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l119-dptsvx"></a>[`dptsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L119) · `f2py` · L119
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l119-sptsvx"></a>[`sptsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L119) · `f2py` · L119
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l150-cptsvx"></a>[`cptsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L150) · `f2py` · L150
- [ ] <a id="scipy-linalg-flapack_pos_def_tri-pyf-src-l150-zptsvx"></a>[`zptsvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_pos_def_tri.pyf.src#L150) · `f2py` · L150

<a id="file-scipy-linalg-flapack_sym_herm-pyf-src"></a>

## [`scipy/linalg/flapack_sym_herm.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src)

- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l4-dsyev"></a>[`dsyev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l4-ssyev"></a>[`ssyev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L4) · `f2py` · L4
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l34-dsyev-lwork"></a>[`dsyev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L34) · `f2py` · L34
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l34-ssyev-lwork"></a>[`ssyev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L34) · `f2py` · L34
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l55-cheev"></a>[`cheev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L55) · `f2py` · L55
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l55-zheev"></a>[`zheev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L55) · `f2py` · L55
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l85-cheev-lwork"></a>[`cheev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L85) · `f2py` · L85
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l85-zheev-lwork"></a>[`zheev_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L85) · `f2py` · L85
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l106-dsyevd"></a>[`dsyevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L106) · `f2py` · L106
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l106-ssyevd"></a>[`ssyevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L106) · `f2py` · L106
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l137-dsyevd-lwork"></a>[`dsyevd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L137) · `f2py` · L137
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l137-ssyevd-lwork"></a>[`ssyevd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L137) · `f2py` · L137
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l161-cheevd"></a>[`cheevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L161) · `f2py` · L161
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l161-zheevd"></a>[`zheevd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L161) · `f2py` · L161
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l195-cheevd-lwork"></a>[`cheevd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L195) · `f2py` · L195
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l195-zheevd-lwork"></a>[`zheevd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L195) · `f2py` · L195
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l221-csytf2"></a>[`csytf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L221) · `f2py` · L221
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l221-dsytf2"></a>[`dsytf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L221) · `f2py` · L221
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l221-ssytf2"></a>[`ssytf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L221) · `f2py` · L221
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l221-zsytf2"></a>[`zsytf2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L221) · `f2py` · L221
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l239-dsygst"></a>[`dsygst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L239) · `f2py` · L239
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l239-ssygst"></a>[`ssygst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L239) · `f2py` · L239
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l261-csytrf"></a>[`csytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l261-dsytrf"></a>[`dsytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l261-ssytrf"></a>[`ssytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l261-zsytrf"></a>[`zsytrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L261) · `f2py` · L261
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l283-csytrf-lwork"></a>[`csytrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L283) · `f2py` · L283
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l283-dsytrf-lwork"></a>[`dsytrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L283) · `f2py` · L283
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l283-ssytrf-lwork"></a>[`ssytrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L283) · `f2py` · L283
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l283-zsytrf-lwork"></a>[`zsytrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L283) · `f2py` · L283
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l305-csytrs"></a>[`csytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L305) · `f2py` · L305
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l305-dsytrs"></a>[`dsytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L305) · `f2py` · L305
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l305-ssytrs"></a>[`ssytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L305) · `f2py` · L305
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l305-zsytrs"></a>[`zsytrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L305) · `f2py` · L305
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l325-chetrs"></a>[`chetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L325) · `f2py` · L325
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l325-zhetrs"></a>[`zhetrs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L325) · `f2py` · L325
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l345-csysv"></a>[`csysv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L345) · `f2py` · L345
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l345-dsysv"></a>[`dsysv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L345) · `f2py` · L345
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l345-ssysv"></a>[`ssysv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L345) · `f2py` · L345
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l345-zsysv"></a>[`zsysv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L345) · `f2py` · L345
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l366-csysv-lwork"></a>[`csysv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L366) · `f2py` · L366
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l366-dsysv-lwork"></a>[`dsysv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L366) · `f2py` · L366
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l366-ssysv-lwork"></a>[`ssysv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L366) · `f2py` · L366
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l366-zsysv-lwork"></a>[`zsysv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L366) · `f2py` · L366
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l390-csysvx"></a>[`csysvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L390) · `f2py` · L390
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l390-dsysvx"></a>[`dsysvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L390) · `f2py` · L390
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l390-ssysvx"></a>[`ssysvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L390) · `f2py` · L390
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l390-zsysvx"></a>[`zsysvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L390) · `f2py` · L390
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l422-csysvx-lwork"></a>[`csysvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L422) · `f2py` · L422
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l422-dsysvx-lwork"></a>[`dsysvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L422) · `f2py` · L422
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l422-ssysvx-lwork"></a>[`ssysvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L422) · `f2py` · L422
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l422-zsysvx-lwork"></a>[`zsysvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L422) · `f2py` · L422
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l456-dsycon"></a>[`dsycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L456) · `f2py` · L456
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l456-ssycon"></a>[`ssycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L456) · `f2py` · L456
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l481-checon"></a>[`checon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L481) · `f2py` · L481
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l481-csycon"></a>[`csycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L481) · `f2py` · L481
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l481-zhecon"></a>[`zhecon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L481) · `f2py` · L481
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l481-zsycon"></a>[`zsycon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L481) · `f2py` · L481
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l504-csyconv"></a>[`csyconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l504-dsyconv"></a>[`dsyconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l504-ssyconv"></a>[`ssyconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l504-zsyconv"></a>[`zsyconv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L504) · `f2py` · L504
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l522-chegst"></a>[`chegst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L522) · `f2py` · L522
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l522-zhegst"></a>[`zhegst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L522) · `f2py` · L522
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l544-chetrf"></a>[`chetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L544) · `f2py` · L544
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l544-zhetrf"></a>[`zhetrf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L544) · `f2py` · L544
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l566-chetrf-lwork"></a>[`chetrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L566) · `f2py` · L566
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l566-zhetrf-lwork"></a>[`zhetrf_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L566) · `f2py` · L566
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l588-chesv"></a>[`chesv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L588) · `f2py` · L588
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l588-zhesv"></a>[`zhesv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L588) · `f2py` · L588
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l612-chesv-lwork"></a>[`chesv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L612) · `f2py` · L612
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l612-zhesv-lwork"></a>[`zhesv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L612) · `f2py` · L612
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l636-chesvx"></a>[`chesvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L636) · `f2py` · L636
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l636-zhesvx"></a>[`zhesvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L636) · `f2py` · L636
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l669-chesvx-lwork"></a>[`chesvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L669) · `f2py` · L669
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l669-zhesvx-lwork"></a>[`zhesvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L669) · `f2py` · L669
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l700-dsytrd"></a>[`dsytrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L700) · `f2py` · L700
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l700-ssytrd"></a>[`ssytrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L700) · `f2py` · L700
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l722-dsytrd-lwork"></a>[`dsytrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L722) · `f2py` · L722
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l722-ssytrd-lwork"></a>[`ssytrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L722) · `f2py` · L722
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l742-chetrd"></a>[`chetrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L742) · `f2py` · L742
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l742-zhetrd"></a>[`zhetrd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L742) · `f2py` · L742
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l764-chetrd-lwork"></a>[`chetrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L764) · `f2py` · L764
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l764-zhetrd-lwork"></a>[`zhetrd_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L764) · `f2py` · L764
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l784-dsyevr"></a>[`dsyevr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L784) · `f2py` · L784
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l784-ssyevr"></a>[`ssyevr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L784) · `f2py` · L784
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l823-dsyevr-lwork"></a>[`dsyevr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L823) · `f2py` · L823
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l823-ssyevr-lwork"></a>[`ssyevr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L823) · `f2py` · L823
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l854-cheevr"></a>[`cheevr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L854) · `f2py` · L854
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l854-zheevr"></a>[`zheevr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L854) · `f2py` · L854
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l902-cheevr-lwork"></a>[`cheevr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L902) · `f2py` · L902
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l902-zheevr-lwork"></a>[`zheevr_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L902) · `f2py` · L902
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l935-dsyevx"></a>[`dsyevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L935) · `f2py` · L935
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l935-ssyevx"></a>[`ssyevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L935) · `f2py` · L935
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l969-dsyevx-lwork"></a>[`dsyevx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L969) · `f2py` · L969
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l969-ssyevx-lwork"></a>[`ssyevx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L969) · `f2py` · L969
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l999-cheevx"></a>[`cheevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L999) · `f2py` · L999
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l999-zheevx"></a>[`zheevx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L999) · `f2py` · L999
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1034-cheevx-lwork"></a>[`cheevx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1034) · `f2py` · L1034
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1034-zheevx-lwork"></a>[`zheevx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1034) · `f2py` · L1034
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1065-dsygv"></a>[`dsygv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1065) · `f2py` · L1065
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1065-ssygv"></a>[`ssygv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1065) · `f2py` · L1065
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1093-dsygv-lwork"></a>[`dsygv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1093) · `f2py` · L1093
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1093-ssygv-lwork"></a>[`ssygv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1093) · `f2py` · L1093
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1118-chegv"></a>[`chegv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1118) · `f2py` · L1118
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1118-zhegv"></a>[`zhegv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1118) · `f2py` · L1118
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1147-chegv-lwork"></a>[`chegv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1147) · `f2py` · L1147
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1147-zhegv-lwork"></a>[`zhegv_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1147) · `f2py` · L1147
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1176-dsygvd"></a>[`dsygvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1176) · `f2py` · L1176
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1176-ssygvd"></a>[`ssygvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1176) · `f2py` · L1176
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1202-chegvd"></a>[`chegvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1202) · `f2py` · L1202
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1202-zhegvd"></a>[`zhegvd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1202) · `f2py` · L1202
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1233-dsygvx"></a>[`dsygvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1233) · `f2py` · L1233
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1233-ssygvx"></a>[`ssygvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1233) · `f2py` · L1233
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1272-dsygvx-lwork"></a>[`dsygvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1272) · `f2py` · L1272
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1272-ssygvx-lwork"></a>[`ssygvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1272) · `f2py` · L1272
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1304-chegvx"></a>[`chegvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1304) · `f2py` · L1304
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1304-zhegvx"></a>[`zhegvx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1304) · `f2py` · L1304
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1343-chegvx-lwork"></a>[`chegvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1343) · `f2py` · L1343
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1343-zhegvx-lwork"></a>[`zhegvx_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1343) · `f2py` · L1343
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1376-csyequb"></a>[`csyequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1376) · `f2py` · L1376
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1376-dsyequb"></a>[`dsyequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1376) · `f2py` · L1376
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1376-ssyequb"></a>[`ssyequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1376) · `f2py` · L1376
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1376-zsyequb"></a>[`zsyequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1376) · `f2py` · L1376
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1395-cheequb"></a>[`cheequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1395) · `f2py` · L1395
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1395-zheequb"></a>[`zheequb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1395) · `f2py` · L1395
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1414-dsytri"></a>[`dsytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1414) · `f2py` · L1414
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1414-ssytri"></a>[`ssytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1414) · `f2py` · L1414
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1431-csytri"></a>[`csytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1431) · `f2py` · L1431
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1431-zsytri"></a>[`zsytri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1431) · `f2py` · L1431
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1448-chetri"></a>[`chetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1448) · `f2py` · L1448
- [ ] <a id="scipy-linalg-flapack_sym_herm-pyf-src-l1448-zhetri"></a>[`zhetri`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_sym_herm.pyf.src#L1448) · `f2py` · L1448

<a id="file-scipy-linalg-flapack_user-pyf-src"></a>

## [`scipy/linalg/flapack_user.pyf.src`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src)

- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l3-cselect"></a>[`cselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L3) · `f2py` · L3
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l3-dselect"></a>[`dselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L3) · `f2py` · L3
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l3-sselect"></a>[`sselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L3) · `f2py` · L3
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l3-zselect"></a>[`zselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L3) · `f2py` · L3
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l12-cselect"></a>[`cselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L12) · `f2py` · L12
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l12-zselect"></a>[`zselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L12) · `f2py` · L12
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l16-dselect"></a>[`dselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L16) · `f2py` · L16
- [ ] <a id="scipy-linalg-flapack_user-pyf-src-l16-sselect"></a>[`sselect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/flapack_user.pyf.src#L16) · `f2py` · L16

<a id="file-scipy-linalg-interpolative-py"></a>

## [`scipy/linalg/interpolative.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py)

- [ ] <a id="scipy-linalg-interpolative-py-l379-c-contiguous-copy"></a>[`_C_contiguous_copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L379) · `function` · L379
- [ ] <a id="scipy-linalg-interpolative-py-l391-is-real"></a>[`_is_real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L391) · `function` · L391
- [ ] <a id="scipy-linalg-interpolative-py-l403-interp-decomp"></a>[`interp_decomp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L403) · `function` · L403
- [ ] <a id="scipy-linalg-interpolative-py-l536-reconstruct-matrix-from-id"></a>[`reconstruct_matrix_from_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L536) · `function` · L536
- [ ] <a id="scipy-linalg-interpolative-py-l573-reconstruct-interp-matrix"></a>[`reconstruct_interp_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L573) · `function` · L573
- [ ] <a id="scipy-linalg-interpolative-py-l617-reconstruct-skel-matrix"></a>[`reconstruct_skel_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L617) · `function` · L617
- [ ] <a id="scipy-linalg-interpolative-py-l654-id-to-svd"></a>[`id_to_svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L654) · `function` · L654
- [ ] <a id="scipy-linalg-interpolative-py-l697-estimate-spectral-norm"></a>[`estimate_spectral_norm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L697) · `function` · L697
- [ ] <a id="scipy-linalg-interpolative-py-l734-estimate-spectral-norm-diff"></a>[`estimate_spectral_norm_diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L734) · `function` · L734
- [ ] <a id="scipy-linalg-interpolative-py-l776-svd"></a>[`svd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L776) · `function` · L776
- [ ] <a id="scipy-linalg-interpolative-py-l885-estimate-rank"></a>[`estimate_rank`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/interpolative.py#L885) · `function` · L885

<a id="file-scipy-linalg-lapack-py"></a>

## [`scipy/linalg/lapack.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py)

- [ ] <a id="scipy-linalg-lapack-py-l932-backtickrepl"></a>[`backtickrepl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L932) · `function` · L932
- [ ] <a id="scipy-linalg-lapack-py-l952-get-lapack-funcs"></a>[`get_lapack_funcs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L952) · `function` · L952
- [ ] <a id="scipy-linalg-lapack-py-l1067-compute-lwork"></a>[`_compute_lwork`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L1067) · `function` · L1067
- [ ] <a id="scipy-linalg-lapack-py-l1101-check-work-float"></a>[`_check_work_float`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L1101) · `function` · L1101
- [ ] <a id="scipy-linalg-lapack-py-l1139-normalize-lapack-dtype"></a>[`_normalize_lapack_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L1139) · `function` · L1139
- [ ] <a id="scipy-linalg-lapack-py-l1149-normalize-lapack-dtype1"></a>[`_normalize_lapack_dtype1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L1149) · `function` · L1149
- [ ] <a id="scipy-linalg-lapack-py-l1161-ensure-dtype-cdsz"></a>[`_ensure_dtype_cdsz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L1161) · `function` · L1161
- [ ] <a id="scipy-linalg-lapack-py-l1176-ensure-aligned-and-native"></a>[`_ensure_aligned_and_native`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/lapack.py#L1176) · `function` · L1176

<a id="file-scipy-linalg-matfuncs-py"></a>

## [`scipy/linalg/matfuncs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/matfuncs.py)

- [ ] <a id="scipy-linalg-matfuncs-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/matfuncs.py#L16) · `function` · L16
- [ ] <a id="scipy-linalg-matfuncs-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/matfuncs.py#L20) · `function` · L20

<a id="file-scipy-linalg-misc-py"></a>

## [`scipy/linalg/misc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/misc.py)

- [ ] <a id="scipy-linalg-misc-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/misc.py#L14) · `function` · L14
- [ ] <a id="scipy-linalg-misc-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/misc.py#L18) · `function` · L18

<a id="file-scipy-linalg-special_matrices-py"></a>

## [`scipy/linalg/special_matrices.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/special_matrices.py)

- [ ] <a id="scipy-linalg-special_matrices-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/special_matrices.py#L15) · `function` · L15
- [ ] <a id="scipy-linalg-special_matrices-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/special_matrices.py#L19) · `function` · L19
