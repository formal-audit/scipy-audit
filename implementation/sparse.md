# `sparse`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`sparse/__init__.py`](#file-scipy-sparse-__init__-py) · [`sparse/_base.py`](#file-scipy-sparse-_base-py) · [`sparse/_bsr.py`](#file-scipy-sparse-_bsr-py) · [`sparse/_compressed.py`](#file-scipy-sparse-_compressed-py) · [`sparse/_construct.py`](#file-scipy-sparse-_construct-py) · [`sparse/_coo.py`](#file-scipy-sparse-_coo-py)

[`sparse/_csc.py`](#file-scipy-sparse-_csc-py) · [`sparse/_csparsetools.pyx.in`](#file-scipy-sparse-_csparsetools-pyx-in) · [`sparse/_csr.py`](#file-scipy-sparse-_csr-py) · [`sparse/_data.py`](#file-scipy-sparse-_data-py) · [`sparse/_dia.py`](#file-scipy-sparse-_dia-py) · [`sparse/_dok.py`](#file-scipy-sparse-_dok-py)

[`sparse/_extract.py`](#file-scipy-sparse-_extract-py) · [`sparse/_generate_sparsetools.py`](#file-scipy-sparse-_generate_sparsetools-py) · [`sparse/_index.py`](#file-scipy-sparse-_index-py) · [`sparse/_lil.py`](#file-scipy-sparse-_lil-py) · [`sparse/_matrix.py`](#file-scipy-sparse-_matrix-py) · [`sparse/_matrix_io.py`](#file-scipy-sparse-_matrix_io-py)

[`sparse/_spfuncs.py`](#file-scipy-sparse-_spfuncs-py) · [`sparse/_sputils.py`](#file-scipy-sparse-_sputils-py) · [`sparse/base.py`](#file-scipy-sparse-base-py) · [`sparse/bsr.py`](#file-scipy-sparse-bsr-py) · [`sparse/compressed.py`](#file-scipy-sparse-compressed-py) · [`sparse/construct.py`](#file-scipy-sparse-construct-py)

[`sparse/coo.py`](#file-scipy-sparse-coo-py) · [`sparse/csc.py`](#file-scipy-sparse-csc-py) · [`sparse/csr.py`](#file-scipy-sparse-csr-py) · [`sparse/data.py`](#file-scipy-sparse-data-py) · [`sparse/dia.py`](#file-scipy-sparse-dia-py) · [`sparse/dok.py`](#file-scipy-sparse-dok-py)

[`sparse/extract.py`](#file-scipy-sparse-extract-py) · [`sparse/lil.py`](#file-scipy-sparse-lil-py) · [`sparse/sparsetools.py`](#file-scipy-sparse-sparsetools-py) · [`sparse/spfuncs.py`](#file-scipy-sparse-spfuncs-py) · [`sparse/sputils.py`](#file-scipy-sparse-sputils-py)

<a id="file-scipy-sparse-__init__-py"></a>

## [`scipy/sparse/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/__init__.py)

- [ ] <a id="scipy-sparse-__init__-py-l279-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/__init__.py#L279) · `function` · L279
- [ ] <a id="scipy-sparse-__init__-py-l283-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/__init__.py#L283) · `function` · L283

<a id="file-scipy-sparse-_base-py"></a>

## [`scipy/sparse/_base.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py)

- [ ] <a id="scipy-sparse-_base-py-l19-sparsewarning"></a>[`SparseWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L19) · `class` · L19
- [ ] <a id="scipy-sparse-_base-py-l24-sparseformatwarning"></a>[`SparseFormatWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L24) · `class` · L24
- [ ] <a id="scipy-sparse-_base-py-l28-sparseefficiencywarning"></a>[`SparseEfficiencyWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L28) · `class` · L28
- [ ] <a id="scipy-sparse-_base-py-l85-spbase"></a>[`_spbase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L85) · `class` · L85
- [ ] <a id="scipy-sparse-_base-py-l95-spbase-ndim"></a>[`_spbase.ndim`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L95) · `method` · L95
- [ ] <a id="scipy-sparse-_base-py-l99-spbase-shape-as-2d"></a>[`_spbase._shape_as_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L99) · `method` · L99
- [ ] <a id="scipy-sparse-_base-py-l104-spbase-bsr-container"></a>[`_spbase._bsr_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L104) · `method` · L104
- [ ] <a id="scipy-sparse-_base-py-l109-spbase-coo-container"></a>[`_spbase._coo_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L109) · `method` · L109
- [ ] <a id="scipy-sparse-_base-py-l114-spbase-csc-container"></a>[`_spbase._csc_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L114) · `method` · L114
- [ ] <a id="scipy-sparse-_base-py-l119-spbase-csr-container"></a>[`_spbase._csr_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L119) · `method` · L119
- [ ] <a id="scipy-sparse-_base-py-l124-spbase-dia-container"></a>[`_spbase._dia_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L124) · `method` · L124
- [ ] <a id="scipy-sparse-_base-py-l129-spbase-dok-container"></a>[`_spbase._dok_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L129) · `method` · L129
- [ ] <a id="scipy-sparse-_base-py-l134-spbase-lil-container"></a>[`_spbase._lil_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L134) · `method` · L134
- [ ] <a id="scipy-sparse-_base-py-l138-spbase-init"></a>[`_spbase.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L138) · `method` · L138
- [ ] <a id="scipy-sparse-_base-py-l150-spbase-shape"></a>[`_spbase.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L150) · `method` · L150
- [ ] <a id="scipy-sparse-_base-py-l153-spbase-reshape"></a>[`_spbase.reshape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L153) · `method` · L153
- [ ] <a id="scipy-sparse-_base-py-l196-spbase-resize"></a>[`_spbase.resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L196) · `method` · L196
- [ ] <a id="scipy-sparse-_base-py-l223-spbase-astype"></a>[`_spbase.astype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L223) · `method` · L223
- [ ] <a id="scipy-sparse-_base-py-l260-spbase-ascontainer"></a>[`_spbase._ascontainer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L260) · `method` · L260
- [ ] <a id="scipy-sparse-_base-py-l267-spbase-container"></a>[`_spbase._container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L267) · `method` · L267
- [ ] <a id="scipy-sparse-_base-py-l273-spbase-asfptype"></a>[`_spbase._asfptype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L273) · `method` · L273
- [ ] <a id="scipy-sparse-_base-py-l289-spbase-iter"></a>[`_spbase.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L289) · `method` · L289
- [ ] <a id="scipy-sparse-_base-py-l293-spbase-getmaxprint"></a>[`_spbase._getmaxprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L293) · `method` · L293
- [ ] <a id="scipy-sparse-_base-py-l297-spbase-count-nonzero"></a>[`_spbase.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L297) · `method` · L297
- [ ] <a id="scipy-sparse-_base-py-l357-spbase-getnnz"></a>[`_spbase._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L357) · `method` · L357
- [ ] <a id="scipy-sparse-_base-py-l373-spbase-nnz"></a>[`_spbase.nnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L373) · `method` · L373
- [ ] <a id="scipy-sparse-_base-py-l383-spbase-size"></a>[`_spbase.size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L383) · `method` · L383
- [ ] <a id="scipy-sparse-_base-py-l393-spbase-format"></a>[`_spbase.format`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L393) · `method` · L393
- [ ] <a id="scipy-sparse-_base-py-l398-spbase-t"></a>[`_spbase.T`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L398) · `method` · L398
- [ ] <a id="scipy-sparse-_base-py-l403-spbase-mt"></a>[`_spbase.mT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L403) · `method` · L403
- [ ] <a id="scipy-sparse-_base-py-l416-spbase-real"></a>[`_spbase.real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L416) · `method` · L416
- [ ] <a id="scipy-sparse-_base-py-l420-spbase-imag"></a>[`_spbase.imag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L420) · `method` · L420
- [ ] <a id="scipy-sparse-_base-py-l423-spbase-repr"></a>[`_spbase.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L423) · `method` · L423
- [ ] <a id="scipy-sparse-_base-py-l431-spbase-str"></a>[`_spbase.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L431) · `method` · L431
- [ ] <a id="scipy-sparse-_base-py-l437-spbase-str-tostr"></a>[`_spbase.__str__.tostr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L437) · `nested` · L437
- [ ] <a id="scipy-sparse-_base-py-l457-spbase-bool"></a>[`_spbase.__bool__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L457) · `method` · L457
- [ ] <a id="scipy-sparse-_base-py-l467-spbase-len"></a>[`_spbase.__len__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L467) · `method` · L467
- [ ] <a id="scipy-sparse-_base-py-l471-spbase-asformat"></a>[`_spbase.asformat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L471) · `method` · L471
- [ ] <a id="scipy-sparse-_base-py-l511-spbase-multiply"></a>[`_spbase.multiply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L511) · `method` · L511
- [ ] <a id="scipy-sparse-_base-py-l568-spbase-maximum-minimum"></a>[`_spbase._maximum_minimum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L568) · `method` · L568
- [ ] <a id="scipy-sparse-_base-py-l611-spbase-maximum"></a>[`_spbase.maximum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L611) · `method` · L611
- [ ] <a id="scipy-sparse-_base-py-l629-spbase-minimum"></a>[`_spbase.minimum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L629) · `method` · L629
- [ ] <a id="scipy-sparse-_base-py-l647-spbase-dot"></a>[`_spbase.dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L647) · `method` · L647
- [ ] <a id="scipy-sparse-_base-py-l678-spbase-power"></a>[`_spbase.power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L678) · `method` · L678
- [ ] <a id="scipy-sparse-_base-py-l696-spbase-broadcast-to"></a>[`_spbase._broadcast_to`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L696) · `method` · L696
- [ ] <a id="scipy-sparse-_base-py-l702-spbase-comparison"></a>[`_spbase._comparison`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L702) · `method` · L702
- [ ] <a id="scipy-sparse-_base-py-l787-spbase-eq"></a>[`_spbase.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L787) · `method` · L787
- [ ] <a id="scipy-sparse-_base-py-l790-spbase-ne"></a>[`_spbase.__ne__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L790) · `method` · L790
- [ ] <a id="scipy-sparse-_base-py-l793-spbase-lt"></a>[`_spbase.__lt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L793) · `method` · L793
- [ ] <a id="scipy-sparse-_base-py-l796-spbase-gt"></a>[`_spbase.__gt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L796) · `method` · L796
- [ ] <a id="scipy-sparse-_base-py-l799-spbase-le"></a>[`_spbase.__le__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L799) · `method` · L799
- [ ] <a id="scipy-sparse-_base-py-l802-spbase-ge"></a>[`_spbase.__ge__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L802) · `method` · L802
- [ ] <a id="scipy-sparse-_base-py-l805-spbase-abs"></a>[`_spbase.__abs__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L805) · `method` · L805
- [ ] <a id="scipy-sparse-_base-py-l808-spbase-round"></a>[`_spbase.__round__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L808) · `method` · L808
- [ ] <a id="scipy-sparse-_base-py-l811-spbase-add-sparse"></a>[`_spbase._add_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L811) · `method` · L811
- [ ] <a id="scipy-sparse-_base-py-l814-spbase-add-dense"></a>[`_spbase._add_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L814) · `method` · L814
- [ ] <a id="scipy-sparse-_base-py-l817-spbase-sub-sparse"></a>[`_spbase._sub_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L817) · `method` · L817
- [ ] <a id="scipy-sparse-_base-py-l820-spbase-sub-dense"></a>[`_spbase._sub_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L820) · `method` · L820
- [ ] <a id="scipy-sparse-_base-py-l823-spbase-rsub-dense"></a>[`_spbase._rsub_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L823) · `method` · L823
- [ ] <a id="scipy-sparse-_base-py-l827-spbase-add"></a>[`_spbase.__add__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L827) · `method` · L827
- [ ] <a id="scipy-sparse-_base-py-l844-spbase-radd"></a>[`_spbase.__radd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L844) · `method` · L844
- [ ] <a id="scipy-sparse-_base-py-l847-spbase-sub"></a>[`_spbase.__sub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L847) · `method` · L847
- [ ] <a id="scipy-sparse-_base-py-l863-spbase-rsub"></a>[`_spbase.__rsub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L863) · `method` · L863
- [ ] <a id="scipy-sparse-_base-py-l875-spbase-matmul-dispatch"></a>[`_spbase._matmul_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L875) · `method` · L875
- [ ] <a id="scipy-sparse-_base-py-l969-spbase-mul"></a>[`_spbase.__mul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L969) · `method` · L969
- [ ] <a id="scipy-sparse-_base-py-l972-spbase-rmul"></a>[`_spbase.__rmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L972) · `method` · L972
- [ ] <a id="scipy-sparse-_base-py-l976-spbase-mul-scalar"></a>[`_spbase._mul_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L976) · `method` · L976
- [ ] <a id="scipy-sparse-_base-py-l979-spbase-matmul-vector"></a>[`_spbase._matmul_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L979) · `method` · L979
- [ ] <a id="scipy-sparse-_base-py-l982-spbase-matmul-multivector"></a>[`_spbase._matmul_multivector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L982) · `method` · L982
- [ ] <a id="scipy-sparse-_base-py-l985-spbase-matmul-sparse"></a>[`_spbase._matmul_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L985) · `method` · L985
- [ ] <a id="scipy-sparse-_base-py-l988-spbase-rmatmul-dispatch"></a>[`_spbase._rmatmul_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L988) · `method` · L988
- [ ] <a id="scipy-sparse-_base-py-l1006-spbase-matmul"></a>[`_spbase.__matmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1006) · `method` · L1006
- [ ] <a id="scipy-sparse-_base-py-l1012-spbase-rmatmul"></a>[`_spbase.__rmatmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1012) · `method` · L1012
- [ ] <a id="scipy-sparse-_base-py-l1022-spbase-divide"></a>[`_spbase._divide`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1022) · `method` · L1022
- [ ] <a id="scipy-sparse-_base-py-l1074-spbase-truediv"></a>[`_spbase.__truediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1074) · `method` · L1074
- [ ] <a id="scipy-sparse-_base-py-l1077-spbase-rtruediv"></a>[`_spbase.__rtruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1077) · `method` · L1077
- [ ] <a id="scipy-sparse-_base-py-l1081-spbase-neg"></a>[`_spbase.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1081) · `method` · L1081
- [ ] <a id="scipy-sparse-_base-py-l1084-spbase-iadd"></a>[`_spbase.__iadd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1084) · `method` · L1084
- [ ] <a id="scipy-sparse-_base-py-l1087-spbase-isub"></a>[`_spbase.__isub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1087) · `method` · L1087
- [ ] <a id="scipy-sparse-_base-py-l1090-spbase-imul"></a>[`_spbase.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1090) · `method` · L1090
- [ ] <a id="scipy-sparse-_base-py-l1093-spbase-itruediv"></a>[`_spbase.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1093) · `method` · L1093
- [ ] <a id="scipy-sparse-_base-py-l1096-spbase-pow"></a>[`_spbase.__pow__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1096) · `method` · L1096
- [ ] <a id="scipy-sparse-_base-py-l1099-spbase-transpose"></a>[`_spbase.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1099) · `method` · L1099
- [ ] <a id="scipy-sparse-_base-py-l1131-spbase-conjugate"></a>[`_spbase.conjugate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1131) · `method` · L1131
- [ ] <a id="scipy-sparse-_base-py-l1154-spbase-conj"></a>[`_spbase.conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1154) · `method` · L1154
- [ ] <a id="scipy-sparse-_base-py-l1159-spbase-real"></a>[`_spbase._real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1159) · `method` · L1159
- [ ] <a id="scipy-sparse-_base-py-l1162-spbase-imag"></a>[`_spbase._imag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1162) · `method` · L1162
- [ ] <a id="scipy-sparse-_base-py-l1165-spbase-nonzero"></a>[`_spbase.nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1165) · `method` · L1165
- [ ] <a id="scipy-sparse-_base-py-l1189-spbase-getcol"></a>[`_spbase._getcol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1189) · `method` · L1189
- [ ] <a id="scipy-sparse-_base-py-l1208-spbase-getrow"></a>[`_spbase._getrow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1208) · `method` · L1208
- [ ] <a id="scipy-sparse-_base-py-l1246-spbase-todense"></a>[`_spbase.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1246) · `method` · L1246
- [ ] <a id="scipy-sparse-_base-py-l1276-spbase-toarray"></a>[`_spbase.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1276) · `method` · L1276
- [ ] <a id="scipy-sparse-_base-py-l1311-spbase-tocsr"></a>[`_spbase.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1311) · `method` · L1311
- [ ] <a id="scipy-sparse-_base-py-l1327-spbase-todok"></a>[`_spbase.todok`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1327) · `method` · L1327
- [ ] <a id="scipy-sparse-_base-py-l1343-spbase-tocoo"></a>[`_spbase.tocoo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1343) · `method` · L1343
- [ ] <a id="scipy-sparse-_base-py-l1359-spbase-tolil"></a>[`_spbase.tolil`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1359) · `method` · L1359
- [ ] <a id="scipy-sparse-_base-py-l1375-spbase-todia"></a>[`_spbase.todia`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1375) · `method` · L1375
- [ ] <a id="scipy-sparse-_base-py-l1391-spbase-tobsr"></a>[`_spbase.tobsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1391) · `method` · L1391
- [ ] <a id="scipy-sparse-_base-py-l1410-spbase-tocsc"></a>[`_spbase.tocsc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1410) · `method` · L1410
- [ ] <a id="scipy-sparse-_base-py-l1426-spbase-copy"></a>[`_spbase.copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1426) · `method` · L1426
- [ ] <a id="scipy-sparse-_base-py-l1439-spbase-sum"></a>[`_spbase.sum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1439) · `method` · L1439
- [ ] <a id="scipy-sparse-_base-py-l1523-spbase-mean"></a>[`_spbase.mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1523) · `method` · L1523
- [ ] <a id="scipy-sparse-_base-py-l1580-spbase-diagonal"></a>[`_spbase.diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1580) · `method` · L1580
- [ ] <a id="scipy-sparse-_base-py-l1611-spbase-trace"></a>[`_spbase.trace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1611) · `method` · L1611
- [ ] <a id="scipy-sparse-_base-py-l1627-spbase-setdiag"></a>[`_spbase.setdiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1627) · `method` · L1627
- [ ] <a id="scipy-sparse-_base-py-l1652-spbase-setdiag"></a>[`_spbase._setdiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1652) · `method` · L1652
- [ ] <a id="scipy-sparse-_base-py-l1682-spbase-process-toarray-args"></a>[`_spbase._process_toarray_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1682) · `method` · L1682
- [ ] <a id="scipy-sparse-_base-py-l1695-spbase-get-index-dtype"></a>[`_spbase._get_index_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1695) · `method` · L1695
- [ ] <a id="scipy-sparse-_base-py-l1720-sparray"></a>[`sparray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1720) · `class` · L1720
- [ ] <a id="scipy-sparse-_base-py-l1728-sparray-class-getitem"></a>[`sparray.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1728) · `method` · L1728
- [ ] <a id="scipy-sparse-_base-py-l1754-isspmatrix"></a>[`isspmatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1754) · `function` · L1754

<a id="file-scipy-sparse-_bsr-py"></a>

## [`scipy/sparse/_bsr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py)

- [ ] <a id="scipy-sparse-_bsr-py-l24-bsr-base"></a>[`_bsr_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L24) · `class` · L24
- [ ] <a id="scipy-sparse-_bsr-py-l27-bsr-base-init"></a>[`_bsr_base.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L27) · `method` · L27
- [ ] <a id="scipy-sparse-_bsr-py-l144-bsr-base-check-format"></a>[`_bsr_base.check_format`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L144) · `method` · L144
- [ ] <a id="scipy-sparse-_bsr-py-l213-bsr-base-blocksize"></a>[`_bsr_base.blocksize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L213) · `method` · L213
- [ ] <a id="scipy-sparse-_bsr-py-l217-bsr-base-getnnz"></a>[`_bsr_base._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L217) · `method` · L217
- [ ] <a id="scipy-sparse-_bsr-py-l226-bsr-base-count-nonzero"></a>[`_bsr_base.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L226) · `method` · L226
- [ ] <a id="scipy-sparse-_bsr-py-l233-bsr-base-repr"></a>[`_bsr_base.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L233) · `method` · L233
- [ ] <a id="scipy-sparse-_bsr-py-l242-bsr-base-diagonal"></a>[`_bsr_base.diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L242) · `method` · L242
- [ ] <a id="scipy-sparse-_bsr-py-l260-bsr-base-getitem"></a>[`_bsr_base.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L260) · `method` · L260
- [ ] <a id="scipy-sparse-_bsr-py-l263-bsr-base-setitem"></a>[`_bsr_base.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L263) · `method` · L263
- [ ] <a id="scipy-sparse-_bsr-py-l270-bsr-base-add-dense"></a>[`_bsr_base._add_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L270) · `method` · L270
- [ ] <a id="scipy-sparse-_bsr-py-l273-bsr-base-matmul-vector"></a>[`_bsr_base._matmul_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L273) · `method` · L273
- [ ] <a id="scipy-sparse-_bsr-py-l285-bsr-base-matmul-multivector"></a>[`_bsr_base._matmul_multivector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L285) · `method` · L285
- [ ] <a id="scipy-sparse-_bsr-py-l298-bsr-base-matmul-sparse"></a>[`_bsr_base._matmul_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L298) · `method` · L298
- [ ] <a id="scipy-sparse-_bsr-py-l356-bsr-base-tobsr"></a>[`_bsr_base.tobsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L356) · `method` · L356
- [ ] <a id="scipy-sparse-_bsr-py-l366-bsr-base-tocsr"></a>[`_bsr_base.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L366) · `method` · L366
- [ ] <a id="scipy-sparse-_bsr-py-l389-bsr-base-tocsc"></a>[`_bsr_base.tocsc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L389) · `method` · L389
- [ ] <a id="scipy-sparse-_bsr-py-l394-bsr-base-tocoo"></a>[`_bsr_base.tocoo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L394) · `method` · L394
- [ ] <a id="scipy-sparse-_bsr-py-l428-bsr-base-toarray"></a>[`_bsr_base.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L428) · `method` · L428
- [ ] <a id="scipy-sparse-_bsr-py-l433-bsr-base-transpose"></a>[`_bsr_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L433) · `method` · L433
- [ ] <a id="scipy-sparse-_bsr-py-l464-bsr-base-eliminate-zeros"></a>[`_bsr_base.eliminate_zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L464) · `method` · L464
- [ ] <a id="scipy-sparse-_bsr-py-l484-bsr-base-sum-duplicates"></a>[`_bsr_base.sum_duplicates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L484) · `method` · L484
- [ ] <a id="scipy-sparse-_bsr-py-l517-bsr-base-sort-indices"></a>[`_bsr_base.sort_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L517) · `method` · L517
- [ ] <a id="scipy-sparse-_bsr-py-l530-bsr-base-prune"></a>[`_bsr_base.prune`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L530) · `method` · L530
- [ ] <a id="scipy-sparse-_bsr-py-l551-bsr-base-binopt"></a>[`_bsr_base._binopt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L551) · `method` · L551
- [ ] <a id="scipy-sparse-_bsr-py-l600-bsr-base-with-data"></a>[`_bsr_base._with_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L600) · `method` · L600
- [ ] <a id="scipy-sparse-_bsr-py-l619-bsr-base-broadcast-to"></a>[`_bsr_base._broadcast_to`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L619) · `method` · L619
- [ ] <a id="scipy-sparse-_bsr-py-l623-isspmatrix-bsr"></a>[`isspmatrix_bsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L623) · `function` · L623
- [ ] <a id="scipy-sparse-_bsr-py-l659-bsr-array"></a>[`bsr_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L659) · `class` · L659
- [ ] <a id="scipy-sparse-_bsr-py-l778-bsr-matrix"></a>[`bsr_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L778) · `class` · L778

<a id="file-scipy-sparse-_compressed-py"></a>

## [`scipy/sparse/_compressed.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py)

- [ ] <a id="scipy-sparse-_compressed-py-l25-cs-matrix"></a>[`_cs_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L25) · `class` · L25
- [ ] <a id="scipy-sparse-_compressed-py-l30-cs-matrix-init"></a>[`_cs_matrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L30) · `method` · L30
- [ ] <a id="scipy-sparse-_compressed-py-l118-cs-matrix-getnnz"></a>[`_cs_matrix._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L118) · `method` · L118
- [ ] <a id="scipy-sparse-_compressed-py-l138-cs-matrix-count-nonzero"></a>[`_cs_matrix.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L138) · `method` · L138
- [ ] <a id="scipy-sparse-_compressed-py-l166-cs-matrix-check-format"></a>[`_cs_matrix.check_format`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L166) · `method` · L166
- [ ] <a id="scipy-sparse-_compressed-py-l233-cs-matrix-scalar-binopt"></a>[`_cs_matrix._scalar_binopt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L233) · `method` · L233
- [ ] <a id="scipy-sparse-_compressed-py-l246-cs-matrix-add-dense"></a>[`_cs_matrix._add_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L246) · `method` · L246
- [ ] <a id="scipy-sparse-_compressed-py-l257-cs-matrix-add-sparse"></a>[`_cs_matrix._add_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L257) · `method` · L257
- [ ] <a id="scipy-sparse-_compressed-py-l260-cs-matrix-sub-sparse"></a>[`_cs_matrix._sub_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L260) · `method` · L260
- [ ] <a id="scipy-sparse-_compressed-py-l263-cs-matrix-multiply-2d-with-broadcasting"></a>[`_cs_matrix._multiply_2d_with_broadcasting`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L263) · `method` · L263
- [ ] <a id="scipy-sparse-_compressed-py-l387-cs-matrix-matmul-vector"></a>[`_cs_matrix._matmul_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L387) · `method` · L387
- [ ] <a id="scipy-sparse-_compressed-py-l399-cs-matrix-matmul-multivector"></a>[`_cs_matrix._matmul_multivector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L399) · `method` · L399
- [ ] <a id="scipy-sparse-_compressed-py-l415-cs-matrix-matmul-sparse"></a>[`_cs_matrix._matmul_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L415) · `method` · L415
- [ ] <a id="scipy-sparse-_compressed-py-l476-cs-matrix-diagonal"></a>[`_cs_matrix.diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L476) · `method` · L476
- [ ] <a id="scipy-sparse-_compressed-py-l492-cs-matrix-sum"></a>[`_cs_matrix.sum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L492) · `method` · L492
- [ ] <a id="scipy-sparse-_compressed-py-l519-cs-matrix-minor-reduce"></a>[`_cs_matrix._minor_reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L519) · `method` · L519
- [ ] <a id="scipy-sparse-_compressed-py-l545-cs-matrix-get-intxint"></a>[`_cs_matrix._get_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L545) · `method` · L545
- [ ] <a id="scipy-sparse-_compressed-py-l553-cs-matrix-get-slicexslice"></a>[`_cs_matrix._get_sliceXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L553) · `method` · L553
- [ ] <a id="scipy-sparse-_compressed-py-l559-cs-matrix-get-arrayxarray"></a>[`_cs_matrix._get_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L559) · `method` · L559
- [ ] <a id="scipy-sparse-_compressed-py-l574-cs-matrix-get-columnxarray"></a>[`_cs_matrix._get_columnXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L574) · `method` · L574
- [ ] <a id="scipy-sparse-_compressed-py-l579-cs-matrix-major-index-fancy"></a>[`_cs_matrix._major_index_fancy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L579) · `method` · L579
- [ ] <a id="scipy-sparse-_compressed-py-l614-cs-matrix-major-slice"></a>[`_cs_matrix._major_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L614) · `method` · L614
- [ ] <a id="scipy-sparse-_compressed-py-l654-cs-matrix-minor-index-fancy"></a>[`_cs_matrix._minor_index_fancy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L654) · `method` · L654
- [ ] <a id="scipy-sparse-_compressed-py-l693-cs-matrix-minor-slice"></a>[`_cs_matrix._minor_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L693) · `method` · L693
- [ ] <a id="scipy-sparse-_compressed-py-l709-cs-matrix-get-submatrix"></a>[`_cs_matrix._get_submatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L709) · `method` · L709
- [ ] <a id="scipy-sparse-_compressed-py-l730-cs-matrix-set-intxint"></a>[`_cs_matrix._set_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L730) · `method` · L730
- [ ] <a id="scipy-sparse-_compressed-py-l734-cs-matrix-set-arrayxarray"></a>[`_cs_matrix._set_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L734) · `method` · L734
- [ ] <a id="scipy-sparse-_compressed-py-l738-cs-matrix-set-arrayxarray-sparse"></a>[`_cs_matrix._set_arrayXarray_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L738) · `method` · L738
- [ ] <a id="scipy-sparse-_compressed-py-l763-cs-matrix-setdiag"></a>[`_cs_matrix._setdiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L763) · `method` · L763
- [ ] <a id="scipy-sparse-_compressed-py-l837-cs-matrix-prepare-indices"></a>[`_cs_matrix._prepare_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L837) · `method` · L837
- [ ] <a id="scipy-sparse-_compressed-py-l840-cs-matrix-prepare-indices-check-bounds"></a>[`_cs_matrix._prepare_indices.check_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L840) · `nested` · L840
- [ ] <a id="scipy-sparse-_compressed-py-l854-cs-matrix-set-many"></a>[`_cs_matrix._set_many`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L854) · `method` · L854
- [ ] <a id="scipy-sparse-_compressed-py-l893-cs-matrix-zero-many"></a>[`_cs_matrix._zero_many`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L893) · `method` · L893
- [ ] <a id="scipy-sparse-_compressed-py-l913-cs-matrix-insert-many"></a>[`_cs_matrix._insert_many`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L913) · `method` · L913
- [ ] <a id="scipy-sparse-_compressed-py-l995-cs-matrix-tocoo"></a>[`_cs_matrix.tocoo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L995) · `method` · L995
- [ ] <a id="scipy-sparse-_compressed-py-l1011-cs-matrix-toarray"></a>[`_cs_matrix.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1011) · `method` · L1011
- [ ] <a id="scipy-sparse-_compressed-py-l1034-cs-matrix-eliminate-zeros"></a>[`_cs_matrix.eliminate_zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1034) · `method` · L1034
- [ ] <a id="scipy-sparse-_compressed-py-l1044-cs-matrix-has-canonical-format"></a>[`_cs_matrix.has_canonical_format`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1044) · `method` · L1044
- [ ] <a id="scipy-sparse-_compressed-py-l1067-cs-matrix-has-canonical-format"></a>[`_cs_matrix.has_canonical_format`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1067) · `method` · L1067
- [ ] <a id="scipy-sparse-_compressed-py-l1072-cs-matrix-sum-duplicates"></a>[`_cs_matrix.sum_duplicates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1072) · `method` · L1072
- [ ] <a id="scipy-sparse-_compressed-py-l1088-cs-matrix-has-sorted-indices"></a>[`_cs_matrix.has_sorted_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1088) · `method` · L1088
- [ ] <a id="scipy-sparse-_compressed-py-l1104-cs-matrix-has-sorted-indices"></a>[`_cs_matrix.has_sorted_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1104) · `method` · L1104
- [ ] <a id="scipy-sparse-_compressed-py-l1108-cs-matrix-sorted-indices"></a>[`_cs_matrix.sorted_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1108) · `method` · L1108
- [ ] <a id="scipy-sparse-_compressed-py-l1124-cs-matrix-sort-indices"></a>[`_cs_matrix.sort_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1124) · `method` · L1124
- [ ] <a id="scipy-sparse-_compressed-py-l1132-cs-matrix-prune"></a>[`_cs_matrix.prune`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1132) · `method` · L1132
- [ ] <a id="scipy-sparse-_compressed-py-l1147-cs-matrix-resize"></a>[`_cs_matrix.resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1147) · `method` · L1147
- [ ] <a id="scipy-sparse-_compressed-py-l1189-cs-matrix-with-data"></a>[`_cs_matrix._with_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1189) · `method` · L1189
- [ ] <a id="scipy-sparse-_compressed-py-l1203-cs-matrix-binopt"></a>[`_cs_matrix._binopt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1203) · `method` · L1203
- [ ] <a id="scipy-sparse-_compressed-py-l1238-cs-matrix-divide-sparse"></a>[`_cs_matrix._divide_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1238) · `method` · L1238
- [ ] <a id="scipy-sparse-_compressed-py-l1266-cs-matrix-broadcast-to"></a>[`_cs_matrix._broadcast_to`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1266) · `method` · L1266
- [ ] <a id="scipy-sparse-_compressed-py-l1317-make-diagonal-csr"></a>[`_make_diagonal_csr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1317) · `function` · L1317
- [ ] <a id="scipy-sparse-_compressed-py-l1334-process-slice"></a>[`_process_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L1334) · `function` · L1334

<a id="file-scipy-sparse-_construct-py"></a>

## [`scipy/sparse/_construct.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py)

- [ ] <a id="scipy-sparse-_construct-py-l31-expand-dims"></a>[`expand_dims`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L31) · `function` · L31
- [ ] <a id="scipy-sparse-_construct-py-l84-swapaxes"></a>[`swapaxes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L84) · `function` · L84
- [ ] <a id="scipy-sparse-_construct-py-l131-permute-dims"></a>[`permute_dims`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L131) · `function` · L131
- [ ] <a id="scipy-sparse-_construct-py-l208-matrix-transpose"></a>[`matrix_transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L208) · `function` · L208
- [ ] <a id="scipy-sparse-_construct-py-l255-spdiags"></a>[`spdiags`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L255) · `function` · L255
- [ ] <a id="scipy-sparse-_construct-py-l319-diags-array"></a>[`diags_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L319) · `function` · L319
- [ ] <a id="scipy-sparse-_construct-py-l479-diags"></a>[`diags`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L479) · `function` · L479
- [ ] <a id="scipy-sparse-_construct-py-l580-identity"></a>[`identity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L580) · `function` · L580
- [ ] <a id="scipy-sparse-_construct-py-l632-eye-array"></a>[`eye_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L632) · `function` · L632
- [ ] <a id="scipy-sparse-_construct-py-l674-eye"></a>[`_eye`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L674) · `function` · L674
- [ ] <a id="scipy-sparse-_construct-py-l711-eye"></a>[`eye`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L711) · `function` · L711
- [ ] <a id="scipy-sparse-_construct-py-l761-kron"></a>[`kron`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L761) · `function` · L761
- [ ] <a id="scipy-sparse-_construct-py-l908-kronsum"></a>[`kronsum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L908) · `function` · L908
- [ ] <a id="scipy-sparse-_construct-py-l1009-compressed-sparse-stack"></a>[`_compressed_sparse_stack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1009) · `function` · L1009
- [ ] <a id="scipy-sparse-_construct-py-l1052-stack-along-minor-axis"></a>[`_stack_along_minor_axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1052) · `function` · L1052
- [ ] <a id="scipy-sparse-_construct-py-l1108-hstack"></a>[`hstack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1108) · `function` · L1108
- [ ] <a id="scipy-sparse-_construct-py-l1155-vstack"></a>[`vstack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1155) · `function` · L1155
- [ ] <a id="scipy-sparse-_construct-py-l1203-bmat"></a>[`bmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1203) · `function` · L1203
- [ ] <a id="scipy-sparse-_construct-py-l1267-block-array"></a>[`block_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1267) · `function` · L1267
- [ ] <a id="scipy-sparse-_construct-py-l1314-block"></a>[`_block`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1314) · `function` · L1314
- [ ] <a id="scipy-sparse-_construct-py-l1410-block-diag"></a>[`block_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1410) · `function` · L1410
- [ ] <a id="scipy-sparse-_construct-py-l1525-random-array"></a>[`random_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1525) · `function` · L1525
- [ ] <a id="scipy-sparse-_construct-py-l1630-random"></a>[`_random`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1630) · `function` · L1630
- [ ] <a id="scipy-sparse-_construct-py-l1644-random-data-sampler"></a>[`_random.data_sampler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1644) · `nested` · L1644
- [ ] <a id="scipy-sparse-_construct-py-l1651-random-data-sampler"></a>[`_random.data_sampler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1651) · `nested` · L1651
- [ ] <a id="scipy-sparse-_construct-py-l1678-random"></a>[`random`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1678) · `function` · L1678
- [ ] <a id="scipy-sparse-_construct-py-l1776-random-data-rvs-kw"></a>[`random.data_rvs_kw`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1776) · `nested` · L1776
- [ ] <a id="scipy-sparse-_construct-py-l1785-rand"></a>[`rand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_construct.py#L1785) · `function` · L1785

<a id="file-scipy-sparse-_coo-py"></a>

## [`scipy/sparse/_coo.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py)

- [ ] <a id="scipy-sparse-_coo-py-l28-coo-base"></a>[`_coo_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L28) · `class` · L28
- [ ] <a id="scipy-sparse-_coo-py-l32-coo-base-init"></a>[`_coo_base.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L32) · `method` · L32
- [ ] <a id="scipy-sparse-_coo-py-l106-coo-base-row"></a>[`_coo_base.row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L106) · `method` · L106
- [ ] <a id="scipy-sparse-_coo-py-l115-coo-base-row"></a>[`_coo_base.row`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L115) · `method` · L115
- [ ] <a id="scipy-sparse-_coo-py-l122-coo-base-col"></a>[`_coo_base.col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L122) · `method` · L122
- [ ] <a id="scipy-sparse-_coo-py-l126-coo-base-col"></a>[`_coo_base.col`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L126) · `method` · L126
- [ ] <a id="scipy-sparse-_coo-py-l130-coo-base-reshape"></a>[`_coo_base.reshape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L130) · `method` · L130
- [ ] <a id="scipy-sparse-_coo-py-l166-coo-base-getnnz"></a>[`_coo_base._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L166) · `method` · L166
- [ ] <a id="scipy-sparse-_coo-py-l188-coo-base-count-nonzero"></a>[`_coo_base.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L188) · `method` · L188
- [ ] <a id="scipy-sparse-_coo-py-l203-coo-base-check"></a>[`_coo_base._check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L203) · `method` · L203
- [ ] <a id="scipy-sparse-_coo-py-l228-coo-base-transpose"></a>[`_coo_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L228) · `method` · L228
- [ ] <a id="scipy-sparse-_coo-py-l249-coo-base-mt"></a>[`_coo_base.mT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L249) · `method` · L249
- [ ] <a id="scipy-sparse-_coo-py-l257-coo-base-resize"></a>[`_coo_base.resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L257) · `method` · L257
- [ ] <a id="scipy-sparse-_coo-py-l297-coo-base-toarray"></a>[`_coo_base.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L297) · `method` · L297
- [ ] <a id="scipy-sparse-_coo-py-l324-coo-base-tocsc"></a>[`_coo_base.tocsc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L324) · `method` · L324
- [ ] <a id="scipy-sparse-_coo-py-l368-coo-base-tocsr"></a>[`_coo_base.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L368) · `method` · L368
- [ ] <a id="scipy-sparse-_coo-py-l414-coo-base-coo-to-compressed"></a>[`_coo_base._coo_to_compressed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L414) · `method` · L414
- [ ] <a id="scipy-sparse-_coo-py-l441-coo-base-tocoo"></a>[`_coo_base.tocoo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L441) · `method` · L441
- [ ] <a id="scipy-sparse-_coo-py-l449-coo-base-todia"></a>[`_coo_base.todia`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L449) · `method` · L449
- [ ] <a id="scipy-sparse-_coo-py-l473-coo-base-todok"></a>[`_coo_base.todok`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L473) · `method` · L473
- [ ] <a id="scipy-sparse-_coo-py-l489-coo-base-diagonal"></a>[`_coo_base.diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L489) · `method` · L489
- [ ] <a id="scipy-sparse-_coo-py-l511-coo-base-setdiag"></a>[`_coo_base._setdiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L511) · `method` · L511
- [ ] <a id="scipy-sparse-_coo-py-l550-coo-base-with-data"></a>[`_coo_base._with_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L550) · `method` · L550
- [ ] <a id="scipy-sparse-_coo-py-l560-coo-base-getitem"></a>[`_coo_base.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L560) · `method` · L560
- [ ] <a id="scipy-sparse-_coo-py-l644-coo-base-setitem"></a>[`_coo_base.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L644) · `method` · L644
- [ ] <a id="scipy-sparse-_coo-py-l756-coo-base-zero-many"></a>[`_coo_base._zero_many`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L756) · `method` · L756
- [ ] <a id="scipy-sparse-_coo-py-l799-coo-base-sum-duplicates"></a>[`_coo_base.sum_duplicates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L799) · `method` · L799
- [ ] <a id="scipy-sparse-_coo-py-l810-coo-base-sum-duplicates"></a>[`_coo_base._sum_duplicates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L810) · `method` · L810
- [ ] <a id="scipy-sparse-_coo-py-l829-coo-base-eliminate-zeros"></a>[`_coo_base.eliminate_zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L829) · `method` · L829
- [ ] <a id="scipy-sparse-_coo-py-l842-coo-base-add-dense"></a>[`_coo_base._add_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L842) · `method` · L842
- [ ] <a id="scipy-sparse-_coo-py-l866-coo-base-add-sparse"></a>[`_coo_base._add_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L866) · `method` · L866
- [ ] <a id="scipy-sparse-_coo-py-l878-coo-base-sub-sparse"></a>[`_coo_base._sub_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L878) · `method` · L878
- [ ] <a id="scipy-sparse-_coo-py-l890-coo-base-matmul-vector"></a>[`_coo_base._matmul_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L890) · `method` · L890
- [ ] <a id="scipy-sparse-_coo-py-l923-coo-base-rmatmul-dispatch"></a>[`_coo_base._rmatmul_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L923) · `method` · L923
- [ ] <a id="scipy-sparse-_coo-py-l948-coo-base-matmul-dispatch"></a>[`_coo_base._matmul_dispatch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L948) · `method` · L948
- [ ] <a id="scipy-sparse-_coo-py-l1041-coo-base-matmul-multivector"></a>[`_coo_base._matmul_multivector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1041) · `method` · L1041
- [ ] <a id="scipy-sparse-_coo-py-l1076-coo-base-dot"></a>[`_coo_base.dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1076) · `method` · L1076
- [ ] <a id="scipy-sparse-_coo-py-l1156-coo-base-sparse-dot"></a>[`_coo_base._sparse_dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1156) · `method` · L1156
- [ ] <a id="scipy-sparse-_coo-py-l1177-coo-base-dense-dot"></a>[`_coo_base._dense_dot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1177) · `method` · L1177
- [ ] <a id="scipy-sparse-_coo-py-l1204-coo-base-tensordot"></a>[`_coo_base.tensordot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1204) · `method` · L1204
- [ ] <a id="scipy-sparse-_coo-py-l1315-coo-base-sparse-tensordot"></a>[`_coo_base._sparse_tensordot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1315) · `method` · L1315
- [ ] <a id="scipy-sparse-_coo-py-l1341-coo-base-dense-tensordot"></a>[`_coo_base._dense_tensordot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1341) · `method` · L1341
- [ ] <a id="scipy-sparse-_coo-py-l1362-coo-base-matmul-sparse"></a>[`_coo_base._matmul_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1362) · `method` · L1362
- [ ] <a id="scipy-sparse-_coo-py-l1404-coo-base-broadcast-to"></a>[`_coo_base._broadcast_to`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1404) · `method` · L1404
- [ ] <a id="scipy-sparse-_coo-py-l1459-coo-base-sum-nd"></a>[`_coo_base._sum_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1459) · `method` · L1459
- [ ] <a id="scipy-sparse-_coo-py-l1467-coo-base-min-or-max-axis-nd"></a>[`_coo_base._min_or_max_axis_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1467) · `method` · L1467
- [ ] <a id="scipy-sparse-_coo-py-l1474-coo-base-argminmax-axis-nd"></a>[`_coo_base._argminmax_axis_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1474) · `method` · L1474
- [ ] <a id="scipy-sparse-_coo-py-l1480-block-diag"></a>[`_block_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1480) · `function` · L1480
- [ ] <a id="scipy-sparse-_coo-py-l1505-extract-block-diag"></a>[`_extract_block_diag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1505) · `function` · L1505
- [ ] <a id="scipy-sparse-_coo-py-l1530-get-sparse-data-and-coords"></a>[`_get_sparse_data_and_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1530) · `function` · L1530
- [ ] <a id="scipy-sparse-_coo-py-l1579-get-dense-data-and-coords"></a>[`_get_dense_data_and_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1579) · `function` · L1579
- [ ] <a id="scipy-sparse-_coo-py-l1592-process-axes"></a>[`_process_axes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1592) · `function` · L1592
- [ ] <a id="scipy-sparse-_coo-py-l1615-convert-to-2d"></a>[`_convert_to_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1615) · `function` · L1615
- [ ] <a id="scipy-sparse-_coo-py-l1637-ravel-coords"></a>[`_ravel_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1637) · `function` · L1637
- [ ] <a id="scipy-sparse-_coo-py-l1658-isspmatrix-coo"></a>[`isspmatrix_coo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1658) · `function` · L1658
- [ ] <a id="scipy-sparse-_coo-py-l1694-coo-array"></a>[`coo_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1694) · `class` · L1694
- [ ] <a id="scipy-sparse-_coo-py-l1811-coo-matrix"></a>[`coo_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1811) · `class` · L1811
- [ ] <a id="scipy-sparse-_coo-py-l1937-coo-matrix-setstate"></a>[`coo_matrix.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1937) · `method` · L1937
- [ ] <a id="scipy-sparse-_coo-py-l1944-coo-matrix-getitem"></a>[`coo_matrix.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1944) · `method` · L1944
- [ ] <a id="scipy-sparse-_coo-py-l1947-coo-matrix-setitem"></a>[`coo_matrix.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_coo.py#L1947) · `method` · L1947

<a id="file-scipy-sparse-_csc-py"></a>

## [`scipy/sparse/_csc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py)

- [ ] <a id="scipy-sparse-_csc-py-l17-csc-base"></a>[`_csc_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L17) · `class` · L17
- [ ] <a id="scipy-sparse-_csc-py-l20-csc-base-transpose"></a>[`_csc_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L20) · `method` · L20
- [ ] <a id="scipy-sparse-_csc-py-l33-csc-base-iter"></a>[`_csc_base.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L33) · `method` · L33
- [ ] <a id="scipy-sparse-_csc-py-l36-csc-base-tocsc"></a>[`_csc_base.tocsc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L36) · `method` · L36
- [ ] <a id="scipy-sparse-_csc-py-l44-csc-base-tocsr"></a>[`_csc_base.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L44) · `method` · L44
- [ ] <a id="scipy-sparse-_csc-py-l69-csc-base-nonzero"></a>[`_csc_base.nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L69) · `method` · L69
- [ ] <a id="scipy-sparse-_csc-py-l94-csc-base-getrow"></a>[`_csc_base._getrow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L94) · `method` · L94
- [ ] <a id="scipy-sparse-_csc-py-l106-csc-base-getcol"></a>[`_csc_base._getcol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L106) · `method` · L106
- [ ] <a id="scipy-sparse-_csc-py-l118-csc-base-get-intxarray"></a>[`_csc_base._get_intXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L118) · `method` · L118
- [ ] <a id="scipy-sparse-_csc-py-l121-csc-base-get-intxslice"></a>[`_csc_base._get_intXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L121) · `method` · L121
- [ ] <a id="scipy-sparse-_csc-py-l126-csc-base-get-slicexint"></a>[`_csc_base._get_sliceXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L126) · `method` · L126
- [ ] <a id="scipy-sparse-_csc-py-l131-csc-base-get-slicexarray"></a>[`_csc_base._get_sliceXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L131) · `method` · L131
- [ ] <a id="scipy-sparse-_csc-py-l134-csc-base-get-arrayxint"></a>[`_csc_base._get_arrayXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L134) · `method` · L134
- [ ] <a id="scipy-sparse-_csc-py-l140-csc-base-get-arrayxslice"></a>[`_csc_base._get_arrayXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L140) · `method` · L140
- [ ] <a id="scipy-sparse-_csc-py-l146-csc-base-swap"></a>[`_csc_base._swap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L146) · `method` · L146
- [ ] <a id="scipy-sparse-_csc-py-l152-isspmatrix-csc"></a>[`isspmatrix_csc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L152) · `function` · L152
- [ ] <a id="scipy-sparse-_csc-py-l188-csc-array"></a>[`csc_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L188) · `class` · L188
- [ ] <a id="scipy-sparse-_csc-py-l292-csc-matrix"></a>[`csc_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L292) · `class` · L292

<a id="file-scipy-sparse-_csparsetools-pyx-in"></a>

## [`scipy/sparse/_csparsetools.pyx.in`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in)

- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l72-lil-get1"></a>[`lil_get1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L72) · `cython` · L72
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l115-lil-insert"></a>[`lil_insert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L115) · `cython` · L115
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l163-lil-get-lengths"></a>[`lil_get_lengths`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L163) · `cython` · L163
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l170-lil-get-lengths-int32"></a>[`_lil_get_lengths_int32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L170) · `cython` · L170
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l170-lil-get-lengths-int64"></a>[`_lil_get_lengths_int64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L170) · `cython` · L170
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l187-lil-flatten-to-array"></a>[`lil_flatten_to_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L187) · `cython` · L187
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-bool"></a>[`_lil_flatten_to_array_bool_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-clongdouble"></a>[`_lil_flatten_to_array_clongdouble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-complex128"></a>[`_lil_flatten_to_array_complex128`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-complex64"></a>[`_lil_flatten_to_array_complex64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-float32"></a>[`_lil_flatten_to_array_float32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-float64"></a>[`_lil_flatten_to_array_float64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-int16"></a>[`_lil_flatten_to_array_int16`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-int32"></a>[`_lil_flatten_to_array_int32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-int64"></a>[`_lil_flatten_to_array_int64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-int8"></a>[`_lil_flatten_to_array_int8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-longdouble"></a>[`_lil_flatten_to_array_longdouble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-uint16"></a>[`_lil_flatten_to_array_uint16`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-uint32"></a>[`_lil_flatten_to_array_uint32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-uint64"></a>[`_lil_flatten_to_array_uint64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l194-lil-flatten-to-array-uint8"></a>[`_lil_flatten_to_array_uint8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L194) · `cython` · L194
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l207-lil-fancy-get"></a>[`lil_fancy_get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L207) · `cython` · L207
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l233-lil-fancy-get-int32"></a>[`_lil_fancy_get_int32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L233) · `cython` · L233
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l233-lil-fancy-get-int64"></a>[`_lil_fancy_get_int64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L233) · `cython` · L233
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l269-lil-fancy-set"></a>[`lil_fancy_set`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L269) · `cython` · L269
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-bool"></a>[`_lil_fancy_set_int32_bool_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-clongdouble"></a>[`_lil_fancy_set_int32_clongdouble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-complex128"></a>[`_lil_fancy_set_int32_complex128`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-complex64"></a>[`_lil_fancy_set_int32_complex64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-float32"></a>[`_lil_fancy_set_int32_float32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-float64"></a>[`_lil_fancy_set_int32_float64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-int16"></a>[`_lil_fancy_set_int32_int16`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-int32"></a>[`_lil_fancy_set_int32_int32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-int64"></a>[`_lil_fancy_set_int32_int64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-int8"></a>[`_lil_fancy_set_int32_int8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-longdouble"></a>[`_lil_fancy_set_int32_longdouble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-uint16"></a>[`_lil_fancy_set_int32_uint16`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-uint32"></a>[`_lil_fancy_set_int32_uint32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-uint64"></a>[`_lil_fancy_set_int32_uint64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int32-uint8"></a>[`_lil_fancy_set_int32_uint8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-bool"></a>[`_lil_fancy_set_int64_bool_`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-clongdouble"></a>[`_lil_fancy_set_int64_clongdouble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-complex128"></a>[`_lil_fancy_set_int64_complex128`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-complex64"></a>[`_lil_fancy_set_int64_complex64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-float32"></a>[`_lil_fancy_set_int64_float32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-float64"></a>[`_lil_fancy_set_int64_float64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-int16"></a>[`_lil_fancy_set_int64_int16`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-int32"></a>[`_lil_fancy_set_int64_int32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-int64"></a>[`_lil_fancy_set_int64_int64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-int8"></a>[`_lil_fancy_set_int64_int8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-longdouble"></a>[`_lil_fancy_set_int64_longdouble`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-uint16"></a>[`_lil_fancy_set_int64_uint16`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-uint32"></a>[`_lil_fancy_set_int64_uint32`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-uint64"></a>[`_lil_fancy_set_int64_uint64`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l301-lil-fancy-set-int64-uint8"></a>[`_lil_fancy_set_int64_uint8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L301) · `cython` · L301
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l321-lil-get-row-ranges"></a>[`lil_get_row_ranges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L321) · `cython` · L321
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l400-bisect-left"></a>[`bisect_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L400) · `cython` · L400
- [ ] <a id="scipy-sparse-_csparsetools-pyx-in-l437-bisect-right"></a>[`bisect_right`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csparsetools.pyx.in#L437) · `cython` · L437

<a id="file-scipy-sparse-_csr-py"></a>

## [`scipy/sparse/_csr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py)

- [ ] <a id="scipy-sparse-_csr-py-l18-csr-base"></a>[`_csr_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L18) · `class` · L18
- [ ] <a id="scipy-sparse-_csr-py-l22-csr-base-transpose"></a>[`_csr_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L22) · `method` · L22
- [ ] <a id="scipy-sparse-_csr-py-l36-csr-base-tolil"></a>[`_csr_base.tolil`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L36) · `method` · L36
- [ ] <a id="scipy-sparse-_csr-py-l55-csr-base-tocsr"></a>[`_csr_base.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L55) · `method` · L55
- [ ] <a id="scipy-sparse-_csr-py-l63-csr-base-tocoo"></a>[`_csr_base.tocoo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L63) · `method` · L63
- [ ] <a id="scipy-sparse-_csr-py-l73-csr-base-tocsc"></a>[`_csr_base.tocsc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L73) · `method` · L73
- [ ] <a id="scipy-sparse-_csr-py-l97-csr-base-tobsr"></a>[`_csr_base.tobsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L97) · `method` · L97
- [ ] <a id="scipy-sparse-_csr-py-l138-csr-base-swap"></a>[`_csr_base._swap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L138) · `method` · L138
- [ ] <a id="scipy-sparse-_csr-py-l143-csr-base-iter"></a>[`_csr_base.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L143) · `method` · L143
- [ ] <a id="scipy-sparse-_csr-py-l167-csr-base-getrow"></a>[`_csr_base._getrow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L167) · `method` · L167
- [ ] <a id="scipy-sparse-_csr-py-l187-csr-base-getcol"></a>[`_csr_base._getcol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L187) · `method` · L187
- [ ] <a id="scipy-sparse-_csr-py-l203-csr-base-get-int"></a>[`_csr_base._get_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L203) · `method` · L203
- [ ] <a id="scipy-sparse-_csr-py-l209-csr-base-get-slice"></a>[`_csr_base._get_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L209) · `method` · L209
- [ ] <a id="scipy-sparse-_csr-py-l217-csr-base-get-array"></a>[`_csr_base._get_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L217) · `method` · L217
- [ ] <a id="scipy-sparse-_csr-py-l233-csr-base-get-intxarray"></a>[`_csr_base._get_intXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L233) · `method` · L233
- [ ] <a id="scipy-sparse-_csr-py-l236-csr-base-get-intxslice"></a>[`_csr_base._get_intXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L236) · `method` · L236
- [ ] <a id="scipy-sparse-_csr-py-l269-csr-base-get-slicexint"></a>[`_csr_base._get_sliceXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L269) · `method` · L269
- [ ] <a id="scipy-sparse-_csr-py-l274-csr-base-get-slicexarray"></a>[`_csr_base._get_sliceXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L274) · `method` · L274
- [ ] <a id="scipy-sparse-_csr-py-l277-csr-base-get-arrayxint"></a>[`_csr_base._get_arrayXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L277) · `method` · L277
- [ ] <a id="scipy-sparse-_csr-py-l283-csr-base-get-arrayxslice"></a>[`_csr_base._get_arrayXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L283) · `method` · L283
- [ ] <a id="scipy-sparse-_csr-py-l289-csr-base-set-int"></a>[`_csr_base._set_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L289) · `method` · L289
- [ ] <a id="scipy-sparse-_csr-py-l292-csr-base-set-array"></a>[`_csr_base._set_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L292) · `method` · L292
- [ ] <a id="scipy-sparse-_csr-py-l297-isspmatrix-csr"></a>[`isspmatrix_csr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L297) · `function` · L297
- [ ] <a id="scipy-sparse-_csr-py-l333-csr-array"></a>[`csr_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L333) · `class` · L333
- [ ] <a id="scipy-sparse-_csr-py-l465-csr-matrix"></a>[`csr_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L465) · `class` · L465

<a id="file-scipy-sparse-_data-py"></a>

## [`scipy/sparse/_data.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py)

- [ ] <a id="scipy-sparse-_data-py-l20-data-matrix"></a>[`_data_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L20) · `class` · L20
- [ ] <a id="scipy-sparse-_data-py-l21-data-matrix-init"></a>[`_data_matrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L21) · `method` · L21
- [ ] <a id="scipy-sparse-_data-py-l25-data-matrix-dtype"></a>[`_data_matrix.dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L25) · `method` · L25
- [ ] <a id="scipy-sparse-_data-py-l29-data-matrix-dtype"></a>[`_data_matrix.dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L29) · `method` · L29
- [ ] <a id="scipy-sparse-_data-py-l32-data-matrix-deduped-data"></a>[`_data_matrix._deduped_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L32) · `method` · L32
- [ ] <a id="scipy-sparse-_data-py-l37-data-matrix-abs"></a>[`_data_matrix.__abs__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L37) · `method` · L37
- [ ] <a id="scipy-sparse-_data-py-l40-data-matrix-round"></a>[`_data_matrix.__round__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L40) · `method` · L40
- [ ] <a id="scipy-sparse-_data-py-l43-data-matrix-real"></a>[`_data_matrix._real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L43) · `method` · L43
- [ ] <a id="scipy-sparse-_data-py-l46-data-matrix-imag"></a>[`_data_matrix._imag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L46) · `method` · L46
- [ ] <a id="scipy-sparse-_data-py-l49-data-matrix-neg"></a>[`_data_matrix.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L49) · `method` · L49
- [ ] <a id="scipy-sparse-_data-py-l55-data-matrix-imul"></a>[`_data_matrix.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L55) · `method` · L55
- [ ] <a id="scipy-sparse-_data-py-l61-data-matrix-itruediv"></a>[`_data_matrix.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L61) · `method` · L61
- [ ] <a id="scipy-sparse-_data-py-l69-data-matrix-astype"></a>[`_data_matrix.astype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L69) · `method` · L69
- [ ] <a id="scipy-sparse-_data-py-l84-data-matrix-conjugate"></a>[`_data_matrix.conjugate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L84) · `method` · L84
- [ ] <a id="scipy-sparse-_data-py-l94-data-matrix-copy"></a>[`_data_matrix.copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L94) · `method` · L94
- [ ] <a id="scipy-sparse-_data-py-l99-data-matrix-power"></a>[`_data_matrix.power`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L99) · `method` · L99
- [ ] <a id="scipy-sparse-_data-py-l140-data-matrix-mul-scalar"></a>[`_data_matrix._mul_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L140) · `method` · L140
- [ ] <a id="scipy-sparse-_data-py-l148-create-method"></a>[`_create_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L148) · `function` · L148
- [ ] <a id="scipy-sparse-_data-py-l149-create-method-method"></a>[`_create_method.method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L149) · `nested` · L149
- [ ] <a id="scipy-sparse-_data-py-l170-find-missing-index"></a>[`_find_missing_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L170) · `function` · L170
- [ ] <a id="scipy-sparse-_data-py-l182-minmax-mixin"></a>[`_minmax_mixin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L182) · `class` · L182
- [ ] <a id="scipy-sparse-_data-py-l188-minmax-mixin-min-or-max-axis"></a>[`_minmax_mixin._min_or_max_axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L188) · `method` · L188
- [ ] <a id="scipy-sparse-_data-py-l222-minmax-mixin-min-or-max"></a>[`_minmax_mixin._min_or_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L222) · `method` · L222
- [ ] <a id="scipy-sparse-_data-py-l248-minmax-mixin-argminmax-axis"></a>[`_minmax_mixin._argminmax_axis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L248) · `method` · L248
- [ ] <a id="scipy-sparse-_data-py-l285-minmax-mixin-argminmax"></a>[`_minmax_mixin._argminmax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L285) · `method` · L285
- [ ] <a id="scipy-sparse-_data-py-l349-minmax-mixin-max"></a>[`_minmax_mixin.max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L349) · `method` · L349
- [ ] <a id="scipy-sparse-_data-py-l389-minmax-mixin-min"></a>[`_minmax_mixin.min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L389) · `method` · L389
- [ ] <a id="scipy-sparse-_data-py-l429-minmax-mixin-nanmax"></a>[`_minmax_mixin.nanmax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L429) · `method` · L429
- [ ] <a id="scipy-sparse-_data-py-l475-minmax-mixin-nanmin"></a>[`_minmax_mixin.nanmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L475) · `method` · L475
- [ ] <a id="scipy-sparse-_data-py-l521-minmax-mixin-argmax"></a>[`_minmax_mixin.argmax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L521) · `method` · L521
- [ ] <a id="scipy-sparse-_data-py-l553-minmax-mixin-argmin"></a>[`_minmax_mixin.argmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L553) · `method` · L553

<a id="file-scipy-sparse-_dia-py"></a>

## [`scipy/sparse/_dia.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py)

- [ ] <a id="scipy-sparse-_dia-py-l20-dia-base"></a>[`_dia_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L20) · `class` · L20
- [ ] <a id="scipy-sparse-_dia-py-l23-dia-base-init"></a>[`_dia_base.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L23) · `method` · L23
- [ ] <a id="scipy-sparse-_dia-py-l100-dia-base-repr"></a>[`_dia_base.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L100) · `method` · L100
- [ ] <a id="scipy-sparse-_dia-py-l109-dia-base-data-mask"></a>[`_dia_base._data_mask`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L109) · `method` · L109
- [ ] <a id="scipy-sparse-_dia-py-l120-dia-base-count-nonzero"></a>[`_dia_base.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L120) · `method` · L120
- [ ] <a id="scipy-sparse-_dia-py-l130-dia-base-getnnz"></a>[`_dia_base._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L130) · `method` · L130
- [ ] <a id="scipy-sparse-_dia-py-l142-dia-base-sum"></a>[`_dia_base.sum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L142) · `method` · L142
- [ ] <a id="scipy-sparse-_dia-py-l177-dia-base-add-sparse"></a>[`_dia_base._add_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L177) · `method` · L177
- [ ] <a id="scipy-sparse-_dia-py-l224-dia-base-sub-sparse"></a>[`_dia_base._sub_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L224) · `method` · L224
- [ ] <a id="scipy-sparse-_dia-py-l231-dia-base-mul-scalar"></a>[`_dia_base._mul_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L231) · `method` · L231
- [ ] <a id="scipy-sparse-_dia-py-l234-dia-base-multiply"></a>[`_dia_base.multiply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L234) · `method` · L234
- [ ] <a id="scipy-sparse-_dia-py-l285-dia-base-matmul-vector"></a>[`_dia_base._matmul_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L285) · `method` · L285
- [ ] <a id="scipy-sparse-_dia-py-l300-dia-base-matmul-multivector"></a>[`_dia_base._matmul_multivector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L300) · `method` · L300
- [ ] <a id="scipy-sparse-_dia-py-l307-dia-base-matmul-sparse"></a>[`_dia_base._matmul_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L307) · `method` · L307
- [ ] <a id="scipy-sparse-_dia-py-l323-dia-base-setdiag"></a>[`_dia_base._setdiag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L323) · `method` · L323
- [ ] <a id="scipy-sparse-_dia-py-l360-dia-base-todia"></a>[`_dia_base.todia`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L360) · `method` · L360
- [ ] <a id="scipy-sparse-_dia-py-l368-dia-base-transpose"></a>[`_dia_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L368) · `method` · L368
- [ ] <a id="scipy-sparse-_dia-py-l392-dia-base-diagonal"></a>[`_dia_base.diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L392) · `method` · L392
- [ ] <a id="scipy-sparse-_dia-py-l410-dia-base-tocsr"></a>[`_dia_base.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L410) · `method` · L410
- [ ] <a id="scipy-sparse-_dia-py-l442-dia-base-with-data"></a>[`_dia_base._with_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L442) · `method` · L442
- [ ] <a id="scipy-sparse-_dia-py-l455-dia-base-resize"></a>[`_dia_base.resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L455) · `method` · L455
- [ ] <a id="scipy-sparse-_dia-py-l473-invert-index"></a>[`_invert_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L473) · `function` · L473
- [ ] <a id="scipy-sparse-_dia-py-l480-isspmatrix-dia"></a>[`isspmatrix_dia`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L480) · `function` · L480
- [ ] <a id="scipy-sparse-_dia-py-l516-dia-array"></a>[`dia_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L516) · `class` · L516
- [ ] <a id="scipy-sparse-_dia-py-l621-dia-matrix"></a>[`dia_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dia.py#L621) · `class` · L621

<a id="file-scipy-sparse-_dok-py"></a>

## [`scipy/sparse/_dok.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py)

- [ ] <a id="scipy-sparse-_dok-py-l20-dok-base"></a>[`_dok_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L20) · `class` · L20
- [ ] <a id="scipy-sparse-_dok-py-l24-dok-base-init"></a>[`_dok_base.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L24) · `method` · L24
- [ ] <a id="scipy-sparse-_dok-py-l63-dok-base-update"></a>[`_dok_base.update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L63) · `method` · L63
- [ ] <a id="scipy-sparse-_dok-py-l100-dok-base-getnnz"></a>[`_dok_base._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L100) · `method` · L100
- [ ] <a id="scipy-sparse-_dok-py-l107-dok-base-count-nonzero"></a>[`_dok_base.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L107) · `method` · L107
- [ ] <a id="scipy-sparse-_dok-py-l115-dok-base-len"></a>[`_dok_base.__len__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L115) · `method` · L115
- [ ] <a id="scipy-sparse-_dok-py-l118-dok-base-contains"></a>[`_dok_base.__contains__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L118) · `method` · L118
- [ ] <a id="scipy-sparse-_dok-py-l121-dok-base-setdefault"></a>[`_dok_base.setdefault`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L121) · `method` · L121
- [ ] <a id="scipy-sparse-_dok-py-l138-dok-base-delitem"></a>[`_dok_base.__delitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L138) · `method` · L138
- [ ] <a id="scipy-sparse-_dok-py-l141-dok-base-clear"></a>[`_dok_base.clear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L141) · `method` · L141
- [ ] <a id="scipy-sparse-_dok-py-l145-dok-base-pop"></a>[`_dok_base.pop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L145) · `method` · L145
- [ ] <a id="scipy-sparse-_dok-py-l171-dok-base-reversed"></a>[`_dok_base.__reversed__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L171) · `method` · L171
- [ ] <a id="scipy-sparse-_dok-py-l174-dok-base-or"></a>[`_dok_base.__or__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L174) · `method` · L174
- [ ] <a id="scipy-sparse-_dok-py-l178-dok-base-ror"></a>[`_dok_base.__ror__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L178) · `method` · L178
- [ ] <a id="scipy-sparse-_dok-py-l182-dok-base-ior"></a>[`_dok_base.__ior__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L182) · `method` · L182
- [ ] <a id="scipy-sparse-_dok-py-l186-dok-base-popitem"></a>[`_dok_base.popitem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L186) · `method` · L186
- [ ] <a id="scipy-sparse-_dok-py-l205-dok-base-items"></a>[`_dok_base.items`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L205) · `method` · L205
- [ ] <a id="scipy-sparse-_dok-py-l216-dok-base-keys"></a>[`_dok_base.keys`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L216) · `method` · L216
- [ ] <a id="scipy-sparse-_dok-py-l227-dok-base-values"></a>[`_dok_base.values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L227) · `method` · L227
- [ ] <a id="scipy-sparse-_dok-py-l238-dok-base-get"></a>[`_dok_base.get`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L238) · `method` · L238
- [ ] <a id="scipy-sparse-_dok-py-l272-dok-base-get-int"></a>[`_dok_base._get_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L272) · `method` · L272
- [ ] <a id="scipy-sparse-_dok-py-l275-dok-base-get-slice"></a>[`_dok_base._get_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L275) · `method` · L275
- [ ] <a id="scipy-sparse-_dok-py-l279-dok-base-get-array"></a>[`_dok_base._get_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L279) · `method` · L279
- [ ] <a id="scipy-sparse-_dok-py-l300-dok-base-get-intxint"></a>[`_dok_base._get_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L300) · `method` · L300
- [ ] <a id="scipy-sparse-_dok-py-l303-dok-base-get-intxslice"></a>[`_dok_base._get_intXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L303) · `method` · L303
- [ ] <a id="scipy-sparse-_dok-py-l306-dok-base-get-slicexint"></a>[`_dok_base._get_sliceXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L306) · `method` · L306
- [ ] <a id="scipy-sparse-_dok-py-l309-dok-base-get-slicexslice"></a>[`_dok_base._get_sliceXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L309) · `method` · L309
- [ ] <a id="scipy-sparse-_dok-py-l332-dok-base-get-intxarray"></a>[`_dok_base._get_intXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L332) · `method` · L332
- [ ] <a id="scipy-sparse-_dok-py-l335-dok-base-get-arrayxint"></a>[`_dok_base._get_arrayXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L335) · `method` · L335
- [ ] <a id="scipy-sparse-_dok-py-l341-dok-base-get-slicexarray"></a>[`_dok_base._get_sliceXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L341) · `method` · L341
- [ ] <a id="scipy-sparse-_dok-py-l345-dok-base-get-arrayxslice"></a>[`_dok_base._get_arrayXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L345) · `method` · L345
- [ ] <a id="scipy-sparse-_dok-py-l349-dok-base-get-columnxarray"></a>[`_dok_base._get_columnXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L349) · `method` · L349
- [ ] <a id="scipy-sparse-_dok-py-l360-dok-base-get-arrayxarray"></a>[`_dok_base._get_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L360) · `method` · L360
- [ ] <a id="scipy-sparse-_dok-py-l372-dok-base-set-int"></a>[`_dok_base._set_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L372) · `method` · L372
- [ ] <a id="scipy-sparse-_dok-py-l378-dok-base-set-array"></a>[`_dok_base._set_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L378) · `method` · L378
- [ ] <a id="scipy-sparse-_dok-py-l393-dok-base-set-intxint"></a>[`_dok_base._set_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L393) · `method` · L393
- [ ] <a id="scipy-sparse-_dok-py-l400-dok-base-set-arrayxarray"></a>[`_dok_base._set_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L400) · `method` · L400
- [ ] <a id="scipy-sparse-_dok-py-l412-dok-base-add"></a>[`_dok_base.__add__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L412) · `method` · L412
- [ ] <a id="scipy-sparse-_dok-py-l443-dok-base-radd"></a>[`_dok_base.__radd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L443) · `method` · L443
- [ ] <a id="scipy-sparse-_dok-py-l446-dok-base-neg"></a>[`_dok_base.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L446) · `method` · L446
- [ ] <a id="scipy-sparse-_dok-py-l455-dok-base-mul-scalar"></a>[`_dok_base._mul_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L455) · `method` · L455
- [ ] <a id="scipy-sparse-_dok-py-l462-dok-base-matmul-vector"></a>[`_dok_base._matmul_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L462) · `method` · L462
- [ ] <a id="scipy-sparse-_dok-py-l484-dok-base-matmul-multivector"></a>[`_dok_base._matmul_multivector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L484) · `method` · L484
- [ ] <a id="scipy-sparse-_dok-py-l499-dok-base-imul"></a>[`_dok_base.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L499) · `method` · L499
- [ ] <a id="scipy-sparse-_dok-py-l505-dok-base-truediv"></a>[`_dok_base.__truediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L505) · `method` · L505
- [ ] <a id="scipy-sparse-_dok-py-l513-dok-base-itruediv"></a>[`_dok_base.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L513) · `method` · L513
- [ ] <a id="scipy-sparse-_dok-py-l519-dok-base-reduce"></a>[`_dok_base.__reduce__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L519) · `method` · L519
- [ ] <a id="scipy-sparse-_dok-py-l525-dok-base-diagonal"></a>[`_dok_base.diagonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L525) · `method` · L525
- [ ] <a id="scipy-sparse-_dok-py-l532-dok-base-transpose"></a>[`_dok_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L532) · `method` · L532
- [ ] <a id="scipy-sparse-_dok-py-l550-dok-base-copy"></a>[`_dok_base.copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L550) · `method` · L550
- [ ] <a id="scipy-sparse-_dok-py-l558-dok-base-fromkeys"></a>[`_dok_base.fromkeys`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L558) · `method` · L558
- [ ] <a id="scipy-sparse-_dok-py-l568-dok-base-tocoo"></a>[`_dok_base.tocoo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L568) · `method` · L568
- [ ] <a id="scipy-sparse-_dok-py-l584-dok-base-todok"></a>[`_dok_base.todok`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L584) · `method` · L584
- [ ] <a id="scipy-sparse-_dok-py-l591-dok-base-tocsc"></a>[`_dok_base.tocsc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L591) · `method` · L591
- [ ] <a id="scipy-sparse-_dok-py-l598-dok-base-resize"></a>[`_dok_base.resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L598) · `method` · L598
- [ ] <a id="scipy-sparse-_dok-py-l624-dok-base-astype"></a>[`_dok_base.astype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L624) · `method` · L624
- [ ] <a id="scipy-sparse-_dok-py-l638-isspmatrix-dok"></a>[`isspmatrix_dok`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L638) · `function` · L638
- [ ] <a id="scipy-sparse-_dok-py-l674-dok-array"></a>[`dok_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L674) · `class` · L674
- [ ] <a id="scipy-sparse-_dok-py-l733-dok-matrix"></a>[`dok_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L733) · `class` · L733
- [ ] <a id="scipy-sparse-_dok-py-l800-dok-matrix-set-shape"></a>[`dok_matrix.set_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L800) · `method` · L800
- [ ] <a id="scipy-sparse-_dok-py-l804-dok-matrix-get-shape"></a>[`dok_matrix.get_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L804) · `method` · L804
- [ ] <a id="scipy-sparse-_dok-py-l810-dok-matrix-reversed"></a>[`dok_matrix.__reversed__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L810) · `method` · L810
- [ ] <a id="scipy-sparse-_dok-py-l813-dok-matrix-or"></a>[`dok_matrix.__or__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L813) · `method` · L813
- [ ] <a id="scipy-sparse-_dok-py-l818-dok-matrix-ror"></a>[`dok_matrix.__ror__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L818) · `method` · L818
- [ ] <a id="scipy-sparse-_dok-py-l823-dok-matrix-ior"></a>[`dok_matrix.__ior__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_dok.py#L823) · `method` · L823

<a id="file-scipy-sparse-_extract-py"></a>

## [`scipy/sparse/_extract.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_extract.py)

- [ ] <a id="scipy-sparse-_extract-py-l15-find"></a>[`find`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_extract.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-_extract-py-l48-tril"></a>[`tril`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_extract.py#L48) · `function` · L48
- [ ] <a id="scipy-sparse-_extract-py-l148-triu"></a>[`triu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_extract.py#L148) · `function` · L148

<a id="file-scipy-sparse-_generate_sparsetools-py"></a>

## [`scipy/sparse/_generate_sparsetools.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py)

- [ ] <a id="scipy-sparse-_generate_sparsetools-py-l192-newer"></a>[`newer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py#L192) · `function` · L192
- [ ] <a id="scipy-sparse-_generate_sparsetools-py-l209-get-thunk-type-set"></a>[`get_thunk_type_set`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py#L209) · `function` · L209
- [ ] <a id="scipy-sparse-_generate_sparsetools-py-l257-parse-routine"></a>[`parse_routine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py#L257) · `function` · L257
- [ ] <a id="scipy-sparse-_generate_sparsetools-py-l275-parse-routine-get-arglist"></a>[`parse_routine.get_arglist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py#L275) · `nested` · L275
- [ ] <a id="scipy-sparse-_generate_sparsetools-py-l347-main"></a>[`main`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py#L347) · `function` · L347
- [ ] <a id="scipy-sparse-_generate_sparsetools-py-l444-write-autogen-blurb"></a>[`write_autogen_blurb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_generate_sparsetools.py#L444) · `function` · L444

<a id="file-scipy-sparse-_index-py"></a>

## [`scipy/sparse/_index.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py)

- [ ] <a id="scipy-sparse-_index-py-l10-broadcast-arrays"></a>[`_broadcast_arrays`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L10) · `function` · L10
- [ ] <a id="scipy-sparse-_index-py-l25-indexmixin"></a>[`IndexMixin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L25) · `class` · L25
- [ ] <a id="scipy-sparse-_index-py-l29-indexmixin-getitem"></a>[`IndexMixin.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L29) · `method` · L29
- [ ] <a id="scipy-sparse-_index-py-l127-indexmixin-setitem"></a>[`IndexMixin.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L127) · `method` · L127
- [ ] <a id="scipy-sparse-_index-py-l218-indexmixin-getrow"></a>[`IndexMixin._getrow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L218) · `method` · L218
- [ ] <a id="scipy-sparse-_index-py-l229-indexmixin-getcol"></a>[`IndexMixin._getcol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L229) · `method` · L229
- [ ] <a id="scipy-sparse-_index-py-l240-indexmixin-get-int"></a>[`IndexMixin._get_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L240) · `method` · L240
- [ ] <a id="scipy-sparse-_index-py-l243-indexmixin-get-slice"></a>[`IndexMixin._get_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L243) · `method` · L243
- [ ] <a id="scipy-sparse-_index-py-l246-indexmixin-get-array"></a>[`IndexMixin._get_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L246) · `method` · L246
- [ ] <a id="scipy-sparse-_index-py-l249-indexmixin-get-intxint"></a>[`IndexMixin._get_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L249) · `method` · L249
- [ ] <a id="scipy-sparse-_index-py-l252-indexmixin-get-intxarray"></a>[`IndexMixin._get_intXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L252) · `method` · L252
- [ ] <a id="scipy-sparse-_index-py-l255-indexmixin-get-intxslice"></a>[`IndexMixin._get_intXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L255) · `method` · L255
- [ ] <a id="scipy-sparse-_index-py-l258-indexmixin-get-slicexint"></a>[`IndexMixin._get_sliceXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L258) · `method` · L258
- [ ] <a id="scipy-sparse-_index-py-l261-indexmixin-get-slicexslice"></a>[`IndexMixin._get_sliceXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L261) · `method` · L261
- [ ] <a id="scipy-sparse-_index-py-l264-indexmixin-get-slicexarray"></a>[`IndexMixin._get_sliceXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L264) · `method` · L264
- [ ] <a id="scipy-sparse-_index-py-l267-indexmixin-get-arrayxint"></a>[`IndexMixin._get_arrayXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L267) · `method` · L267
- [ ] <a id="scipy-sparse-_index-py-l270-indexmixin-get-arrayxslice"></a>[`IndexMixin._get_arrayXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L270) · `method` · L270
- [ ] <a id="scipy-sparse-_index-py-l273-indexmixin-get-columnxarray"></a>[`IndexMixin._get_columnXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L273) · `method` · L273
- [ ] <a id="scipy-sparse-_index-py-l276-indexmixin-get-arrayxarray"></a>[`IndexMixin._get_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L276) · `method` · L276
- [ ] <a id="scipy-sparse-_index-py-l279-indexmixin-set-int"></a>[`IndexMixin._set_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L279) · `method` · L279
- [ ] <a id="scipy-sparse-_index-py-l282-indexmixin-set-array"></a>[`IndexMixin._set_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L282) · `method` · L282
- [ ] <a id="scipy-sparse-_index-py-l285-indexmixin-set-intxint"></a>[`IndexMixin._set_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L285) · `method` · L285
- [ ] <a id="scipy-sparse-_index-py-l288-indexmixin-set-arrayxarray"></a>[`IndexMixin._set_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L288) · `method` · L288
- [ ] <a id="scipy-sparse-_index-py-l291-indexmixin-set-arrayxarray-sparse"></a>[`IndexMixin._set_arrayXarray_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L291) · `method` · L291
- [ ] <a id="scipy-sparse-_index-py-l298-validate-indices"></a>[`_validate_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L298) · `function` · L298
- [ ] <a id="scipy-sparse-_index-py-l435-asindices"></a>[`_asindices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L435) · `function` · L435
- [ ] <a id="scipy-sparse-_index-py-l470-compatible-boolean-index"></a>[`_compatible_boolean_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L470) · `function` · L470

<a id="file-scipy-sparse-_lil-py"></a>

## [`scipy/sparse/_lil.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py)

- [ ] <a id="scipy-sparse-_lil-py-l20-lil-base"></a>[`_lil_base`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L20) · `class` · L20
- [ ] <a id="scipy-sparse-_lil-py-l23-lil-base-init"></a>[`_lil_base.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L23) · `method` · L23
- [ ] <a id="scipy-sparse-_lil-py-l70-lil-base-iadd"></a>[`_lil_base.__iadd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L70) · `method` · L70
- [ ] <a id="scipy-sparse-_lil-py-l74-lil-base-isub"></a>[`_lil_base.__isub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L74) · `method` · L74
- [ ] <a id="scipy-sparse-_lil-py-l78-lil-base-imul"></a>[`_lil_base.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L78) · `method` · L78
- [ ] <a id="scipy-sparse-_lil-py-l85-lil-base-itruediv"></a>[`_lil_base.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L85) · `method` · L85
- [ ] <a id="scipy-sparse-_lil-py-l95-lil-base-getnnz"></a>[`_lil_base._getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L95) · `method` · L95
- [ ] <a id="scipy-sparse-_lil-py-l112-lil-base-count-nonzero"></a>[`_lil_base.count_nonzero`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L112) · `method` · L112
- [ ] <a id="scipy-sparse-_lil-py-l133-lil-base-getrowview"></a>[`_lil_base.getrowview`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L133) · `method` · L133
- [ ] <a id="scipy-sparse-_lil-py-l151-lil-base-getrow"></a>[`_lil_base.getrow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L151) · `method` · L151
- [ ] <a id="scipy-sparse-_lil-py-l174-lil-base-getitem"></a>[`_lil_base.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L174) · `method` · L174
- [ ] <a id="scipy-sparse-_lil-py-l184-lil-base-get-intxint"></a>[`_lil_base._get_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L184) · `method` · L184
- [ ] <a id="scipy-sparse-_lil-py-l189-lil-base-get-slicexint"></a>[`_lil_base._get_sliceXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L189) · `method` · L189
- [ ] <a id="scipy-sparse-_lil-py-l193-lil-base-get-arrayxint"></a>[`_lil_base._get_arrayXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L193) · `method` · L193
- [ ] <a id="scipy-sparse-_lil-py-l199-lil-base-get-intxslice"></a>[`_lil_base._get_intXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L199) · `method` · L199
- [ ] <a id="scipy-sparse-_lil-py-l202-lil-base-get-slicexslice"></a>[`_lil_base._get_sliceXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L202) · `method` · L202
- [ ] <a id="scipy-sparse-_lil-py-l206-lil-base-get-arrayxslice"></a>[`_lil_base._get_arrayXslice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L206) · `method` · L206
- [ ] <a id="scipy-sparse-_lil-py-l209-lil-base-get-intxarray"></a>[`_lil_base._get_intXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L209) · `method` · L209
- [ ] <a id="scipy-sparse-_lil-py-l213-lil-base-get-slicexarray"></a>[`_lil_base._get_sliceXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L213) · `method` · L213
- [ ] <a id="scipy-sparse-_lil-py-l217-lil-base-get-columnxarray"></a>[`_lil_base._get_columnXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L217) · `method` · L217
- [ ] <a id="scipy-sparse-_lil-py-l222-lil-base-get-arrayxarray"></a>[`_lil_base._get_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L222) · `method` · L222
- [ ] <a id="scipy-sparse-_lil-py-l232-lil-base-get-row-ranges"></a>[`_lil_base._get_row_ranges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L232) · `method` · L232
- [ ] <a id="scipy-sparse-_lil-py-l261-lil-base-set-intxint"></a>[`_lil_base._set_intXint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L261) · `method` · L261
- [ ] <a id="scipy-sparse-_lil-py-l265-lil-base-set-arrayxarray"></a>[`_lil_base._set_arrayXarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L265) · `method` · L265
- [ ] <a id="scipy-sparse-_lil-py-l271-lil-base-set-arrayxarray-sparse"></a>[`_lil_base._set_arrayXarray_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L271) · `method` · L271
- [ ] <a id="scipy-sparse-_lil-py-l277-lil-base-setitem"></a>[`_lil_base.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L277) · `method` · L277
- [ ] <a id="scipy-sparse-_lil-py-l301-lil-base-mul-scalar"></a>[`_lil_base._mul_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L301) · `method` · L301
- [ ] <a id="scipy-sparse-_lil-py-l314-lil-base-truediv"></a>[`_lil_base.__truediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L314) · `method` · L314
- [ ] <a id="scipy-sparse-_lil-py-l325-lil-base-copy"></a>[`_lil_base.copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L325) · `method` · L325
- [ ] <a id="scipy-sparse-_lil-py-l336-lil-base-reshape"></a>[`_lil_base.reshape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L336) · `method` · L336
- [ ] <a id="scipy-sparse-_lil-py-l367-lil-base-resize"></a>[`_lil_base.resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L367) · `method` · L367
- [ ] <a id="scipy-sparse-_lil-py-l392-lil-base-toarray"></a>[`_lil_base.toarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L392) · `method` · L392
- [ ] <a id="scipy-sparse-_lil-py-l401-lil-base-transpose"></a>[`_lil_base.transpose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L401) · `method` · L401
- [ ] <a id="scipy-sparse-_lil-py-l406-lil-base-tolil"></a>[`_lil_base.tolil`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L406) · `method` · L406
- [ ] <a id="scipy-sparse-_lil-py-l414-lil-base-tocsr"></a>[`_lil_base.tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L414) · `method` · L414
- [ ] <a id="scipy-sparse-_lil-py-l449-prepare-index-for-memoryview"></a>[`_prepare_index_for_memoryview`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L449) · `function` · L449
- [ ] <a id="scipy-sparse-_lil-py-l490-isspmatrix-lil"></a>[`isspmatrix_lil`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L490) · `function` · L490
- [ ] <a id="scipy-sparse-_lil-py-l526-lil-array"></a>[`lil_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L526) · `class` · L526
- [ ] <a id="scipy-sparse-_lil-py-l598-lil-matrix"></a>[`lil_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_lil.py#L598) · `class` · L598

<a id="file-scipy-sparse-_matrix-py"></a>

## [`scipy/sparse/_matrix.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py)

- [ ] <a id="scipy-sparse-_matrix-py-l1-spmatrix"></a>[`spmatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L1) · `class` · L1
- [ ] <a id="scipy-sparse-_matrix-py-l19-spmatrix-bsr-container"></a>[`spmatrix._bsr_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L19) · `method` · L19
- [ ] <a id="scipy-sparse-_matrix-py-l24-spmatrix-coo-container"></a>[`spmatrix._coo_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L24) · `method` · L24
- [ ] <a id="scipy-sparse-_matrix-py-l29-spmatrix-csc-container"></a>[`spmatrix._csc_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L29) · `method` · L29
- [ ] <a id="scipy-sparse-_matrix-py-l34-spmatrix-csr-container"></a>[`spmatrix._csr_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L34) · `method` · L34
- [ ] <a id="scipy-sparse-_matrix-py-l39-spmatrix-dia-container"></a>[`spmatrix._dia_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L39) · `method` · L39
- [ ] <a id="scipy-sparse-_matrix-py-l44-spmatrix-dok-container"></a>[`spmatrix._dok_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L44) · `method` · L44
- [ ] <a id="scipy-sparse-_matrix-py-l49-spmatrix-lil-container"></a>[`spmatrix._lil_container`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L49) · `method` · L49
- [ ] <a id="scipy-sparse-_matrix-py-l54-spmatrix-mul"></a>[`spmatrix.__mul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L54) · `method` · L54
- [ ] <a id="scipy-sparse-_matrix-py-l57-spmatrix-rmul"></a>[`spmatrix.__rmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L57) · `method` · L57
- [ ] <a id="scipy-sparse-_matrix-py-l61-spmatrix-pow"></a>[`spmatrix.__pow__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L61) · `method` · L61
- [ ] <a id="scipy-sparse-_matrix-py-l68-spmatrix-set-shape"></a>[`spmatrix.set_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L68) · `method` · L68
- [ ] <a id="scipy-sparse-_matrix-py-l75-spmatrix-get-shape"></a>[`spmatrix.get_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L75) · `method` · L75
- [ ] <a id="scipy-sparse-_matrix-py-l82-spmatrix-asfptype"></a>[`spmatrix.asfptype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L82) · `method` · L82
- [ ] <a id="scipy-sparse-_matrix-py-l86-spmatrix-getmaxprint"></a>[`spmatrix.getmaxprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L86) · `method` · L86
- [ ] <a id="scipy-sparse-_matrix-py-l90-spmatrix-getformat"></a>[`spmatrix.getformat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L90) · `method` · L90
- [ ] <a id="scipy-sparse-_matrix-py-l94-spmatrix-getnnz"></a>[`spmatrix.getnnz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L94) · `method` · L94
- [ ] <a id="scipy-sparse-_matrix-py-l105-spmatrix-geth"></a>[`spmatrix.getH`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L105) · `method` · L105
- [ ] <a id="scipy-sparse-_matrix-py-l114-spmatrix-getcol"></a>[`spmatrix.getcol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L114) · `method` · L114
- [ ] <a id="scipy-sparse-_matrix-py-l120-spmatrix-getrow"></a>[`spmatrix.getrow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L120) · `method` · L120
- [ ] <a id="scipy-sparse-_matrix-py-l126-spmatrix-todense"></a>[`spmatrix.todense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L126) · `method` · L126
- [ ] <a id="scipy-sparse-_matrix-py-l159-spmatrix-class-getitem"></a>[`spmatrix.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L159) · `method` · L159

<a id="file-scipy-sparse-_matrix_io-py"></a>

## [`scipy/sparse/_matrix_io.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py)

- [ ] <a id="scipy-sparse-_matrix_io-py-l11-save-npz"></a>[`save_npz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · `function` · L11
- [ ] <a id="scipy-sparse-_matrix_io-py-l84-load-npz"></a>[`load_npz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · `function` · L84

<a id="file-scipy-sparse-_spfuncs-py"></a>

## [`scipy/sparse/_spfuncs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_spfuncs.py)

- [ ] <a id="scipy-sparse-_spfuncs-py-l11-estimate-blocksize"></a>[`estimate_blocksize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_spfuncs.py#L11) · `function` · L11
- [ ] <a id="scipy-sparse-_spfuncs-py-l62-count-blocks"></a>[`count_blocks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_spfuncs.py#L62) · `function` · L62

<a id="file-scipy-sparse-_sputils-py"></a>

## [`scipy/sparse/_sputils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py)

- [ ] <a id="scipy-sparse-_sputils-py-l24-upcast"></a>[`upcast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L24) · `function` · L24
- [ ] <a id="scipy-sparse-_sputils-py-l58-upcast-char"></a>[`upcast_char`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L58) · `function` · L58
- [ ] <a id="scipy-sparse-_sputils-py-l68-upcast-scalar"></a>[`upcast_scalar`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L68) · `function` · L68
- [ ] <a id="scipy-sparse-_sputils-py-l75-downcast-intp-index"></a>[`downcast_intp_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L75) · `function` · L75
- [ ] <a id="scipy-sparse-_sputils-py-l95-to-native"></a>[`to_native`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L95) · `function` · L95
- [ ] <a id="scipy-sparse-_sputils-py-l111-getdtype"></a>[`getdtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L111) · `function` · L111
- [ ] <a id="scipy-sparse-_sputils-py-l141-getdata"></a>[`getdata`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L141) · `function` · L141
- [ ] <a id="scipy-sparse-_sputils-py-l153-safely-cast-index-arrays"></a>[`safely_cast_index_arrays`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L153) · `function` · L153
- [ ] <a id="scipy-sparse-_sputils-py-l263-get-index-dtype"></a>[`get_index_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L263) · `function` · L263
- [ ] <a id="scipy-sparse-_sputils-py-l335-get-sum-dtype"></a>[`get_sum_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L335) · `function` · L335
- [ ] <a id="scipy-sparse-_sputils-py-l344-isscalarlike"></a>[`isscalarlike`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L344) · `function` · L344
- [ ] <a id="scipy-sparse-_sputils-py-l349-isintlike"></a>[`isintlike`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L349) · `function` · L349
- [ ] <a id="scipy-sparse-_sputils-py-l371-isshape"></a>[`isshape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L371) · `function` · L371
- [ ] <a id="scipy-sparse-_sputils-py-l389-issequence"></a>[`issequence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L389) · `function` · L389
- [ ] <a id="scipy-sparse-_sputils-py-l395-ismatrix"></a>[`ismatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L395) · `function` · L395
- [ ] <a id="scipy-sparse-_sputils-py-l401-isdense"></a>[`isdense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L401) · `function` · L401
- [ ] <a id="scipy-sparse-_sputils-py-l405-validateaxis"></a>[`validateaxis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L405) · `function` · L405
- [ ] <a id="scipy-sparse-_sputils-py-l443-check-shape"></a>[`check_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L443) · `function` · L443
- [ ] <a id="scipy-sparse-_sputils-py-l507-broadcast-shapes"></a>[`broadcast_shapes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L507) · `function` · L507
- [ ] <a id="scipy-sparse-_sputils-py-l540-is-pydata-spmatrix"></a>[`is_pydata_spmatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L540) · `function` · L540
- [ ] <a id="scipy-sparse-_sputils-py-l548-convert-pydata-sparse-to-scipy"></a>[`convert_pydata_sparse_to_scipy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L548) · `function` · L548
- [ ] <a id="scipy-sparse-_sputils-py-l577-matrix"></a>[`matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L577) · `function` · L577
- [ ] <a id="scipy-sparse-_sputils-py-l581-asmatrix"></a>[`asmatrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L581) · `function` · L581
- [ ] <a id="scipy-sparse-_sputils-py-l589-todata"></a>[`_todata`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_sputils.py#L589) · `function` · L589

<a id="file-scipy-sparse-base-py"></a>

## [`scipy/sparse/base.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/base.py)

- [ ] <a id="scipy-sparse-base-py-l17-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/base.py#L17) · `function` · L17
- [ ] <a id="scipy-sparse-base-py-l21-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/base.py#L21) · `function` · L21

<a id="file-scipy-sparse-bsr-py"></a>

## [`scipy/sparse/bsr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/bsr.py)

- [ ] <a id="scipy-sparse-bsr-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/bsr.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-bsr-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/bsr.py#L19) · `function` · L19

<a id="file-scipy-sparse-compressed-py"></a>

## [`scipy/sparse/compressed.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/compressed.py)

- [ ] <a id="scipy-sparse-compressed-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/compressed.py#L13) · `function` · L13
- [ ] <a id="scipy-sparse-compressed-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/compressed.py#L17) · `function` · L17

<a id="file-scipy-sparse-construct-py"></a>

## [`scipy/sparse/construct.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/construct.py)

- [ ] <a id="scipy-sparse-construct-py-l31-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/construct.py#L31) · `function` · L31
- [ ] <a id="scipy-sparse-construct-py-l35-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/construct.py#L35) · `function` · L35

<a id="file-scipy-sparse-coo-py"></a>

## [`scipy/sparse/coo.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/coo.py)

- [ ] <a id="scipy-sparse-coo-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/coo.py#L16) · `function` · L16
- [ ] <a id="scipy-sparse-coo-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/coo.py#L20) · `function` · L20

<a id="file-scipy-sparse-csc-py"></a>

## [`scipy/sparse/csc.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csc.py)

- [ ] <a id="scipy-sparse-csc-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csc.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-csc-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csc.py#L19) · `function` · L19

<a id="file-scipy-sparse-csr-py"></a>

## [`scipy/sparse/csr.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csr.py)

- [ ] <a id="scipy-sparse-csr-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csr.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-csr-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csr.py#L19) · `function` · L19

<a id="file-scipy-sparse-data-py"></a>

## [`scipy/sparse/data.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/data.py)

- [ ] <a id="scipy-sparse-data-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/data.py#L11) · `function` · L11
- [ ] <a id="scipy-sparse-data-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/data.py#L15) · `function` · L15

<a id="file-scipy-sparse-dia-py"></a>

## [`scipy/sparse/dia.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/dia.py)

- [ ] <a id="scipy-sparse-dia-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/dia.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-dia-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/dia.py#L19) · `function` · L19

<a id="file-scipy-sparse-dok-py"></a>

## [`scipy/sparse/dok.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/dok.py)

- [ ] <a id="scipy-sparse-dok-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/dok.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-dok-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/dok.py#L19) · `function` · L19

<a id="file-scipy-sparse-extract-py"></a>

## [`scipy/sparse/extract.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/extract.py)

- [ ] <a id="scipy-sparse-extract-py-l16-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/extract.py#L16) · `function` · L16
- [ ] <a id="scipy-sparse-extract-py-l20-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/extract.py#L20) · `function` · L20

<a id="file-scipy-sparse-lil-py"></a>

## [`scipy/sparse/lil.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/lil.py)

- [ ] <a id="scipy-sparse-lil-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/lil.py#L15) · `function` · L15
- [ ] <a id="scipy-sparse-lil-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/lil.py#L19) · `function` · L19

<a id="file-scipy-sparse-sparsetools-py"></a>

## [`scipy/sparse/sparsetools.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/sparsetools.py)

- [ ] <a id="scipy-sparse-sparsetools-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/sparsetools.py#L10) · `function` · L10
- [ ] <a id="scipy-sparse-sparsetools-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/sparsetools.py#L14) · `function` · L14

<a id="file-scipy-sparse-spfuncs-py"></a>

## [`scipy/sparse/spfuncs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/spfuncs.py)

- [ ] <a id="scipy-sparse-spfuncs-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/spfuncs.py#L10) · `function` · L10
- [ ] <a id="scipy-sparse-spfuncs-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/spfuncs.py#L14) · `function` · L14

<a id="file-scipy-sparse-sputils-py"></a>

## [`scipy/sparse/sputils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/sputils.py)

- [ ] <a id="scipy-sparse-sputils-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/sputils.py#L10) · `function` · L10
- [ ] <a id="scipy-sparse-sputils-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/sputils.py#L14) · `function` · L14
