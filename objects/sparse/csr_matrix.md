# `scipy.sparse.csr_matrix`

[All topics](../../README.md) · [`scipy.sparse.csr_matrix`](../../reference/sparse.spmatrix_api.md#sparse-csr-matrix) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix) · [Audit guide](../../guide.md)

[Object index](../README.md)

Repeat applicable operations with an empty dimension, duplicate entries, explicit zeros and noncanonical storage. Check whether the returned object shares data or indices.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="sparse-csr-matrix-data"></a>[`scipy.sparse.csr_matrix.data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L51)
- [ ] <a id="sparse-csr-matrix-indices"></a>[`scipy.sparse.csr_matrix.indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L52) Check bounds, width and ordering against the compressed axis.
- [ ] <a id="sparse-csr-matrix-indptr"></a>[`scipy.sparse.csr_matrix.indptr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L53) Check monotonicity, empty segments and terminal offset.
- [ ] <a id="sparse-csr-matrix-has-sorted-indices"></a>[`scipy.sparse.csr_matrix.has_sorted_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.has_sorted_indices.html#scipy.sparse.csr_matrix.has_sorted_indices)
- [ ] <a id="sparse-csr-matrix-has-canonical-format"></a>[`scipy.sparse.csr_matrix.has_canonical_format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.has_canonical_format.html#scipy.sparse.csr_matrix.has_canonical_format) Check whether sortedness and duplicate flags reflect structural edits.
- [ ] <a id="sparse-csr-matrix-dtype"></a>[`scipy.sparse.csr_matrix.dtype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.dtype.html#scipy.sparse.csr_matrix.dtype)
- [ ] <a id="sparse-csr-matrix-shape"></a>[`scipy.sparse.csr_matrix.shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.shape.html#scipy.sparse.csr_matrix.shape)
- [ ] <a id="sparse-csr-matrix-ndim"></a>[`scipy.sparse.csr_matrix.ndim`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.ndim.html#scipy.sparse.csr_matrix.ndim)
- [ ] <a id="sparse-csr-matrix-format"></a>[`scipy.sparse.csr_matrix.format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.format.html#scipy.sparse.csr_matrix.format)
- [ ] <a id="sparse-csr-matrix-nnz"></a>[`scipy.sparse.csr_matrix.nnz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.nnz.html#scipy.sparse.csr_matrix.nnz) Count stored positions including explicit zeros and duplicates.
- [ ] <a id="sparse-csr-matrix-size"></a>[`scipy.sparse.csr_matrix.size`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.size.html#scipy.sparse.csr_matrix.size)
- [ ] <a id="sparse-csr-matrix-t"></a>[`scipy.sparse.csr_matrix.T`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.T.html#scipy.sparse.csr_matrix.T)
- [ ] <a id="sparse-csr-matrix-mt"></a>[`scipy.sparse.csr_matrix.mT`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.mT.html#scipy.sparse.csr_matrix.mT)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="sparse-csr-matrix-len"></a>[`scipy.sparse.csr_matrix.__len__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__len__.html#scipy.sparse.csr_matrix.__len__)
- [ ] <a id="sparse-csr-matrix-mul"></a>[`scipy.sparse.csr_matrix.__mul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__mul__.html#scipy.sparse.csr_matrix.__mul__) Check whether the operands select entrywise or matrix multiplication.
- [ ] <a id="sparse-csr-matrix-pow"></a>[`scipy.sparse.csr_matrix.__pow__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__pow__.html#scipy.sparse.csr_matrix.__pow__)
- [ ] <a id="sparse-csr-matrix-arcsin"></a>[`scipy.sparse.csr_matrix.arcsin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.arcsin.html#scipy.sparse.csr_matrix.arcsin)
- [ ] <a id="sparse-csr-matrix-arcsinh"></a>[`scipy.sparse.csr_matrix.arcsinh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.arcsinh.html#scipy.sparse.csr_matrix.arcsinh)
- [ ] <a id="sparse-csr-matrix-arctan"></a>[`scipy.sparse.csr_matrix.arctan`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.arctan.html#scipy.sparse.csr_matrix.arctan)
- [ ] <a id="sparse-csr-matrix-arctanh"></a>[`scipy.sparse.csr_matrix.arctanh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.arctanh.html#scipy.sparse.csr_matrix.arctanh)
- [ ] <a id="sparse-csr-matrix-argmax"></a>[`scipy.sparse.csr_matrix.argmax`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.argmax.html#scipy.sparse.csr_matrix.argmax) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-argmax-axis-1)
- [ ] <a id="sparse-csr-matrix-argmin"></a>[`scipy.sparse.csr_matrix.argmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.argmin.html#scipy.sparse.csr_matrix.argmin) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-argmin-axis-1)
- [ ] <a id="sparse-csr-matrix-asformat"></a>[`scipy.sparse.csr_matrix.asformat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.asformat.html#scipy.sparse.csr_matrix.asformat) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-asformat-format-none) · [Formats](../../interfaces/sparse-formats.md#sparse-csr-matrix-asformat-format-bsr)
- [ ] <a id="sparse-csr-matrix-asfptype"></a>[`scipy.sparse.csr_matrix.asfptype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.asfptype.html#scipy.sparse.csr_matrix.asfptype)
- [ ] <a id="sparse-csr-matrix-astype"></a>[`scipy.sparse.csr_matrix.astype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.astype.html#scipy.sparse.csr_matrix.astype) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-astype-casting-equiv)
- [ ] <a id="sparse-csr-matrix-ceil"></a>[`scipy.sparse.csr_matrix.ceil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.ceil.html#scipy.sparse.csr_matrix.ceil)
- [ ] <a id="sparse-csr-matrix-check-format"></a>[`scipy.sparse.csr_matrix.check_format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.check_format.html#scipy.sparse.csr_matrix.check_format)
- [ ] <a id="sparse-csr-matrix-conj"></a>[`scipy.sparse.csr_matrix.conj`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.conj.html#scipy.sparse.csr_matrix.conj)
- [ ] <a id="sparse-csr-matrix-conjugate"></a>[`scipy.sparse.csr_matrix.conjugate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.conjugate.html#scipy.sparse.csr_matrix.conjugate)
- [ ] <a id="sparse-csr-matrix-copy"></a>[`scipy.sparse.csr_matrix.copy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.copy.html#scipy.sparse.csr_matrix.copy)
- [ ] <a id="sparse-csr-matrix-count-nonzero"></a>[`scipy.sparse.csr_matrix.count_nonzero`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.count_nonzero.html#scipy.sparse.csr_matrix.count_nonzero) Compare with dense nonzero counts after duplicate cancellation. [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-count-nonzero-axis-1)
- [ ] <a id="sparse-csr-matrix-deg2rad"></a>[`scipy.sparse.csr_matrix.deg2rad`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.deg2rad.html#scipy.sparse.csr_matrix.deg2rad)
- [ ] <a id="sparse-csr-matrix-diagonal"></a>[`scipy.sparse.csr_matrix.diagonal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.diagonal.html#scipy.sparse.csr_matrix.diagonal)
- [ ] <a id="sparse-csr-matrix-dot"></a>[`scipy.sparse.csr_matrix.dot`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.dot.html#scipy.sparse.csr_matrix.dot)
- [ ] <a id="sparse-csr-matrix-eliminate-zeros"></a>[`scipy.sparse.csr_matrix.eliminate_zeros`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.eliminate_zeros.html#scipy.sparse.csr_matrix.eliminate_zeros) Check the stored size and index pointers after removing explicit zeros.
- [ ] <a id="sparse-csr-matrix-expm1"></a>[`scipy.sparse.csr_matrix.expm1`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.expm1.html#scipy.sparse.csr_matrix.expm1)
- [ ] <a id="sparse-csr-matrix-floor"></a>[`scipy.sparse.csr_matrix.floor`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.floor.html#scipy.sparse.csr_matrix.floor)
- [ ] <a id="sparse-csr-matrix-geth"></a>[`scipy.sparse.csr_matrix.getH`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.getH.html#scipy.sparse.csr_matrix.getH)
- [ ] <a id="sparse-csr-matrix-get-shape"></a>[`scipy.sparse.csr_matrix.get_shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.get_shape.html#scipy.sparse.csr_matrix.get_shape)
- [ ] <a id="sparse-csr-matrix-getcol"></a>[`scipy.sparse.csr_matrix.getcol`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.getcol.html#scipy.sparse.csr_matrix.getcol)
- [ ] <a id="sparse-csr-matrix-getformat"></a>[`scipy.sparse.csr_matrix.getformat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.getformat.html#scipy.sparse.csr_matrix.getformat)
- [ ] <a id="sparse-csr-matrix-getmaxprint"></a>[`scipy.sparse.csr_matrix.getmaxprint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.getmaxprint.html#scipy.sparse.csr_matrix.getmaxprint)
- [ ] <a id="sparse-csr-matrix-getnnz"></a>[`scipy.sparse.csr_matrix.getnnz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.getnnz.html#scipy.sparse.csr_matrix.getnnz)
- [ ] <a id="sparse-csr-matrix-getrow"></a>[`scipy.sparse.csr_matrix.getrow`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.getrow.html#scipy.sparse.csr_matrix.getrow)
- [ ] <a id="sparse-csr-matrix-log1p"></a>[`scipy.sparse.csr_matrix.log1p`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.log1p.html#scipy.sparse.csr_matrix.log1p)
- [ ] <a id="sparse-csr-matrix-max"></a>[`scipy.sparse.csr_matrix.max`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.max.html#scipy.sparse.csr_matrix.max) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-max-axis-1)
- [ ] <a id="sparse-csr-matrix-maximum"></a>[`scipy.sparse.csr_matrix.maximum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.maximum.html#scipy.sparse.csr_matrix.maximum)
- [ ] <a id="sparse-csr-matrix-mean"></a>[`scipy.sparse.csr_matrix.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.mean.html#scipy.sparse.csr_matrix.mean) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-mean-axis-1)
- [ ] <a id="sparse-csr-matrix-min"></a>[`scipy.sparse.csr_matrix.min`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.min.html#scipy.sparse.csr_matrix.min) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-min-axis-1)
- [ ] <a id="sparse-csr-matrix-minimum"></a>[`scipy.sparse.csr_matrix.minimum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.minimum.html#scipy.sparse.csr_matrix.minimum)
- [ ] <a id="sparse-csr-matrix-multiply"></a>[`scipy.sparse.csr_matrix.multiply`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.multiply.html#scipy.sparse.csr_matrix.multiply)
- [ ] <a id="sparse-csr-matrix-nanmax"></a>[`scipy.sparse.csr_matrix.nanmax`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.nanmax.html#scipy.sparse.csr_matrix.nanmax) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-nanmax-axis-1)
- [ ] <a id="sparse-csr-matrix-nanmin"></a>[`scipy.sparse.csr_matrix.nanmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.nanmin.html#scipy.sparse.csr_matrix.nanmin) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-nanmin-axis-1)
- [ ] <a id="sparse-csr-matrix-nonzero"></a>[`scipy.sparse.csr_matrix.nonzero`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.nonzero.html#scipy.sparse.csr_matrix.nonzero)
- [ ] <a id="sparse-csr-matrix-power"></a>[`scipy.sparse.csr_matrix.power`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.power.html#scipy.sparse.csr_matrix.power)
- [ ] <a id="sparse-csr-matrix-prune"></a>[`scipy.sparse.csr_matrix.prune`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.prune.html#scipy.sparse.csr_matrix.prune)
- [ ] <a id="sparse-csr-matrix-rad2deg"></a>[`scipy.sparse.csr_matrix.rad2deg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.rad2deg.html#scipy.sparse.csr_matrix.rad2deg)
- [ ] <a id="sparse-csr-matrix-reshape"></a>[`scipy.sparse.csr_matrix.reshape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.reshape.html#scipy.sparse.csr_matrix.reshape) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-reshape-order-c)
- [ ] <a id="sparse-csr-matrix-resize"></a>[`scipy.sparse.csr_matrix.resize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.resize.html#scipy.sparse.csr_matrix.resize)
- [ ] <a id="sparse-csr-matrix-rint"></a>[`scipy.sparse.csr_matrix.rint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.rint.html#scipy.sparse.csr_matrix.rint)
- [ ] <a id="sparse-csr-matrix-set-shape"></a>[`scipy.sparse.csr_matrix.set_shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.set_shape.html#scipy.sparse.csr_matrix.set_shape)
- [ ] <a id="sparse-csr-matrix-setdiag"></a>[`scipy.sparse.csr_matrix.setdiag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.setdiag.html#scipy.sparse.csr_matrix.setdiag)
- [ ] <a id="sparse-csr-matrix-sign"></a>[`scipy.sparse.csr_matrix.sign`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sign.html#scipy.sparse.csr_matrix.sign)
- [ ] <a id="sparse-csr-matrix-sin"></a>[`scipy.sparse.csr_matrix.sin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sin.html#scipy.sparse.csr_matrix.sin)
- [ ] <a id="sparse-csr-matrix-sinh"></a>[`scipy.sparse.csr_matrix.sinh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sinh.html#scipy.sparse.csr_matrix.sinh)
- [ ] <a id="sparse-csr-matrix-sort-indices"></a>[`scipy.sparse.csr_matrix.sort_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sort_indices.html#scipy.sparse.csr_matrix.sort_indices) Verify index order and corresponding data permutation in each segment.
- [ ] <a id="sparse-csr-matrix-sorted-indices"></a>[`scipy.sparse.csr_matrix.sorted_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sorted_indices.html#scipy.sparse.csr_matrix.sorted_indices)
- [ ] <a id="sparse-csr-matrix-sqrt"></a>[`scipy.sparse.csr_matrix.sqrt`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sqrt.html#scipy.sparse.csr_matrix.sqrt)
- [ ] <a id="sparse-csr-matrix-sum"></a>[`scipy.sparse.csr_matrix.sum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sum.html#scipy.sparse.csr_matrix.sum) [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-sum-axis-1)
- [ ] <a id="sparse-csr-matrix-sum-duplicates"></a>[`scipy.sparse.csr_matrix.sum_duplicates`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.sum_duplicates.html#scipy.sparse.csr_matrix.sum_duplicates) Compare dense values before and after consolidation. Inspect index order and canonical flags.
- [ ] <a id="sparse-csr-matrix-tan"></a>[`scipy.sparse.csr_matrix.tan`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tan.html#scipy.sparse.csr_matrix.tan)
- [ ] <a id="sparse-csr-matrix-tanh"></a>[`scipy.sparse.csr_matrix.tanh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tanh.html#scipy.sparse.csr_matrix.tanh)
- [ ] <a id="sparse-csr-matrix-toarray"></a>[`scipy.sparse.csr_matrix.toarray`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.toarray.html#scipy.sparse.csr_matrix.toarray) Compare with coordinate accumulation. Test output order and any supplied buffer. [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-toarray-order-c)
- [ ] <a id="sparse-csr-matrix-tobsr"></a>[`scipy.sparse.csr_matrix.tobsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tobsr.html#scipy.sparse.csr_matrix.tobsr) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-tocoo"></a>[`scipy.sparse.csr_matrix.tocoo`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tocoo.html#scipy.sparse.csr_matrix.tocoo) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-tocsc"></a>[`scipy.sparse.csr_matrix.tocsc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tocsc.html#scipy.sparse.csr_matrix.tocsc) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-tocsr"></a>[`scipy.sparse.csr_matrix.tocsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tocsr.html#scipy.sparse.csr_matrix.tocsr) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-todense"></a>[`scipy.sparse.csr_matrix.todense`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.todense.html#scipy.sparse.csr_matrix.todense) Inspect container, dimensions and dtype after materialization. [Options](../../interfaces/modes/sparse.md#sparse-csr-matrix-todense-order-c)
- [ ] <a id="sparse-csr-matrix-todia"></a>[`scipy.sparse.csr_matrix.todia`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.todia.html#scipy.sparse.csr_matrix.todia) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-todok"></a>[`scipy.sparse.csr_matrix.todok`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.todok.html#scipy.sparse.csr_matrix.todok) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-tolil"></a>[`scipy.sparse.csr_matrix.tolil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.tolil.html#scipy.sparse.csr_matrix.tolil) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csr-matrix-trace"></a>[`scipy.sparse.csr_matrix.trace`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.trace.html#scipy.sparse.csr_matrix.trace)
- [ ] <a id="sparse-csr-matrix-transpose"></a>[`scipy.sparse.csr_matrix.transpose`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.transpose.html#scipy.sparse.csr_matrix.transpose)
- [ ] <a id="sparse-csr-matrix-trunc"></a>[`scipy.sparse.csr_matrix.trunc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.trunc.html#scipy.sparse.csr_matrix.trunc)
- [ ] <a id="sparse-csr-matrix-add"></a>[`scipy.sparse.csr_matrix.__add__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__add__.html#scipy.sparse.csr_matrix.__add__)
- [ ] <a id="sparse-csr-matrix-getitem"></a>[`scipy.sparse.csr_matrix.__getitem__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__getitem__.html#scipy.sparse.csr_matrix.__getitem__) Compare scalar, slice, boolean and paired indices with a dense oracle and check return rank.
- [ ] <a id="sparse-csr-matrix-matmul"></a>[`scipy.sparse.csr_matrix.__matmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__matmul__.html#scipy.sparse.csr_matrix.__matmul__) Check contraction dimensions, dtype and output type against dense multiplication.
- [ ] <a id="sparse-csr-matrix-rmatmul"></a>[`scipy.sparse.csr_matrix.__rmatmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__rmatmul__.html#scipy.sparse.csr_matrix.__rmatmul__)
- [ ] <a id="sparse-csr-matrix-rmul"></a>[`scipy.sparse.csr_matrix.__rmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__rmul__.html#scipy.sparse.csr_matrix.__rmul__)
- [ ] <a id="sparse-csr-matrix-truediv"></a>[`scipy.sparse.csr_matrix.__truediv__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.__truediv__.html#scipy.sparse.csr_matrix.__truediv__)
- [ ] <a id="sparse-csr-matrix-imag"></a>[`scipy.sparse.csr_matrix.imag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.imag.html#scipy.sparse.csr_matrix.imag)
- [ ] <a id="sparse-csr-matrix-real"></a>[`scipy.sparse.csr_matrix.real`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.real.html#scipy.sparse.csr_matrix.real)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="sparse-csr-matrix-maxprint"></a>[`scipy.sparse.csr_matrix.maxprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L147)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="sparse-csr-matrix-abs"></a>[`scipy.sparse.csr_matrix.__abs__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L37)
- [ ] <a id="sparse-csr-matrix-array-priority"></a>[`scipy.sparse.csr_matrix.__array_priority__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L90)
- [ ] <a id="sparse-csr-matrix-bool"></a>[`scipy.sparse.csr_matrix.__bool__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L457)
- [ ] <a id="sparse-csr-matrix-class-getitem"></a>[`scipy.sparse.csr_matrix.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L159)
- [ ] <a id="sparse-csr-matrix-eq"></a>[`scipy.sparse.csr_matrix.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L787)
- [ ] <a id="sparse-csr-matrix-ge"></a>[`scipy.sparse.csr_matrix.__ge__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L802)
- [ ] <a id="sparse-csr-matrix-gt"></a>[`scipy.sparse.csr_matrix.__gt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L796)
- [ ] <a id="sparse-csr-matrix-iadd"></a>[`scipy.sparse.csr_matrix.__iadd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1084)
- [ ] <a id="sparse-csr-matrix-imul"></a>[`scipy.sparse.csr_matrix.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L55)
- [ ] <a id="sparse-csr-matrix-init"></a>[`scipy.sparse.csr_matrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L30)
- [ ] <a id="sparse-csr-matrix-isub"></a>[`scipy.sparse.csr_matrix.__isub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1087)
- [ ] <a id="sparse-csr-matrix-iter"></a>[`scipy.sparse.csr_matrix.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csr.py#L143)
- [ ] <a id="sparse-csr-matrix-itruediv"></a>[`scipy.sparse.csr_matrix.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L61)
- [ ] <a id="sparse-csr-matrix-le"></a>[`scipy.sparse.csr_matrix.__le__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L799)
- [ ] <a id="sparse-csr-matrix-lt"></a>[`scipy.sparse.csr_matrix.__lt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L793)
- [ ] <a id="sparse-csr-matrix-ne"></a>[`scipy.sparse.csr_matrix.__ne__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L790)
- [ ] <a id="sparse-csr-matrix-neg"></a>[`scipy.sparse.csr_matrix.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L49)
- [ ] <a id="sparse-csr-matrix-radd"></a>[`scipy.sparse.csr_matrix.__radd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L844)
- [ ] <a id="sparse-csr-matrix-repr"></a>[`scipy.sparse.csr_matrix.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L423)
- [ ] <a id="sparse-csr-matrix-round"></a>[`scipy.sparse.csr_matrix.__round__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L40)
- [ ] <a id="sparse-csr-matrix-rsub"></a>[`scipy.sparse.csr_matrix.__rsub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L863)
- [ ] <a id="sparse-csr-matrix-rtruediv"></a>[`scipy.sparse.csr_matrix.__rtruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1077)
- [ ] <a id="sparse-csr-matrix-setitem"></a>[`scipy.sparse.csr_matrix.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L127) Check repeated indices, broadcast assignment and structural insertion.
- [ ] <a id="sparse-csr-matrix-str"></a>[`scipy.sparse.csr_matrix.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L431)
- [ ] <a id="sparse-csr-matrix-sub"></a>[`scipy.sparse.csr_matrix.__sub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L847)
