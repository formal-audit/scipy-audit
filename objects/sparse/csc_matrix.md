# `scipy.sparse.csc_matrix`

[All topics](../../README.md) · [`scipy.sparse.csc_matrix`](../../reference/sparse.spmatrix_api.md#sparse-csc-matrix) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix) · [Audit guide](../../guide.md)

[Object index](../README.md)

Repeat applicable operations with an empty dimension, duplicate entries, explicit zeros and noncanonical storage. Check whether the returned object shares data or indices.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="sparse-csc-matrix-data"></a>[`scipy.sparse.csc_matrix.data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L51)
- [ ] <a id="sparse-csc-matrix-indices"></a>[`scipy.sparse.csc_matrix.indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L52) Check bounds, width and ordering against the compressed axis.
- [ ] <a id="sparse-csc-matrix-indptr"></a>[`scipy.sparse.csc_matrix.indptr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L53) Check monotonicity, empty segments and terminal offset.
- [ ] <a id="sparse-csc-matrix-has-sorted-indices"></a>[`scipy.sparse.csc_matrix.has_sorted_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.has_sorted_indices.html#scipy.sparse.csc_matrix.has_sorted_indices)
- [ ] <a id="sparse-csc-matrix-has-canonical-format"></a>[`scipy.sparse.csc_matrix.has_canonical_format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.has_canonical_format.html#scipy.sparse.csc_matrix.has_canonical_format) Check whether sortedness and duplicate flags reflect structural edits.
- [ ] <a id="sparse-csc-matrix-dtype"></a>[`scipy.sparse.csc_matrix.dtype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.dtype.html#scipy.sparse.csc_matrix.dtype)
- [ ] <a id="sparse-csc-matrix-shape"></a>[`scipy.sparse.csc_matrix.shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.shape.html#scipy.sparse.csc_matrix.shape)
- [ ] <a id="sparse-csc-matrix-ndim"></a>[`scipy.sparse.csc_matrix.ndim`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.ndim.html#scipy.sparse.csc_matrix.ndim)
- [ ] <a id="sparse-csc-matrix-format"></a>[`scipy.sparse.csc_matrix.format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.format.html#scipy.sparse.csc_matrix.format)
- [ ] <a id="sparse-csc-matrix-nnz"></a>[`scipy.sparse.csc_matrix.nnz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.nnz.html#scipy.sparse.csc_matrix.nnz) Count stored positions including explicit zeros and duplicates.
- [ ] <a id="sparse-csc-matrix-size"></a>[`scipy.sparse.csc_matrix.size`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.size.html#scipy.sparse.csc_matrix.size)
- [ ] <a id="sparse-csc-matrix-t"></a>[`scipy.sparse.csc_matrix.T`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.T.html#scipy.sparse.csc_matrix.T)
- [ ] <a id="sparse-csc-matrix-mt"></a>[`scipy.sparse.csc_matrix.mT`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.mT.html#scipy.sparse.csc_matrix.mT)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="sparse-csc-matrix-len"></a>[`scipy.sparse.csc_matrix.__len__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__len__.html#scipy.sparse.csc_matrix.__len__)
- [ ] <a id="sparse-csc-matrix-mul"></a>[`scipy.sparse.csc_matrix.__mul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__mul__.html#scipy.sparse.csc_matrix.__mul__) Check whether the operands select entrywise or matrix multiplication.
- [ ] <a id="sparse-csc-matrix-pow"></a>[`scipy.sparse.csc_matrix.__pow__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__pow__.html#scipy.sparse.csc_matrix.__pow__)
- [ ] <a id="sparse-csc-matrix-arcsin"></a>[`scipy.sparse.csc_matrix.arcsin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.arcsin.html#scipy.sparse.csc_matrix.arcsin)
- [ ] <a id="sparse-csc-matrix-arcsinh"></a>[`scipy.sparse.csc_matrix.arcsinh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.arcsinh.html#scipy.sparse.csc_matrix.arcsinh)
- [ ] <a id="sparse-csc-matrix-arctan"></a>[`scipy.sparse.csc_matrix.arctan`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.arctan.html#scipy.sparse.csc_matrix.arctan)
- [ ] <a id="sparse-csc-matrix-arctanh"></a>[`scipy.sparse.csc_matrix.arctanh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.arctanh.html#scipy.sparse.csc_matrix.arctanh)
- [ ] <a id="sparse-csc-matrix-argmax"></a>[`scipy.sparse.csc_matrix.argmax`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.argmax.html#scipy.sparse.csc_matrix.argmax) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-argmax-axis-1)
- [ ] <a id="sparse-csc-matrix-argmin"></a>[`scipy.sparse.csc_matrix.argmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.argmin.html#scipy.sparse.csc_matrix.argmin) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-argmin-axis-1)
- [ ] <a id="sparse-csc-matrix-asformat"></a>[`scipy.sparse.csc_matrix.asformat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.asformat.html#scipy.sparse.csc_matrix.asformat) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-asformat-format-none) · [Formats](../../interfaces/sparse-formats.md#sparse-csc-matrix-asformat-format-bsr)
- [ ] <a id="sparse-csc-matrix-asfptype"></a>[`scipy.sparse.csc_matrix.asfptype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.asfptype.html#scipy.sparse.csc_matrix.asfptype)
- [ ] <a id="sparse-csc-matrix-astype"></a>[`scipy.sparse.csc_matrix.astype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.astype.html#scipy.sparse.csc_matrix.astype) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-astype-casting-equiv)
- [ ] <a id="sparse-csc-matrix-ceil"></a>[`scipy.sparse.csc_matrix.ceil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.ceil.html#scipy.sparse.csc_matrix.ceil)
- [ ] <a id="sparse-csc-matrix-check-format"></a>[`scipy.sparse.csc_matrix.check_format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.check_format.html#scipy.sparse.csc_matrix.check_format)
- [ ] <a id="sparse-csc-matrix-conj"></a>[`scipy.sparse.csc_matrix.conj`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.conj.html#scipy.sparse.csc_matrix.conj)
- [ ] <a id="sparse-csc-matrix-conjugate"></a>[`scipy.sparse.csc_matrix.conjugate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.conjugate.html#scipy.sparse.csc_matrix.conjugate)
- [ ] <a id="sparse-csc-matrix-copy"></a>[`scipy.sparse.csc_matrix.copy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.copy.html#scipy.sparse.csc_matrix.copy)
- [ ] <a id="sparse-csc-matrix-count-nonzero"></a>[`scipy.sparse.csc_matrix.count_nonzero`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.count_nonzero.html#scipy.sparse.csc_matrix.count_nonzero) Compare with dense nonzero counts after duplicate cancellation. [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-count-nonzero-axis-1)
- [ ] <a id="sparse-csc-matrix-deg2rad"></a>[`scipy.sparse.csc_matrix.deg2rad`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.deg2rad.html#scipy.sparse.csc_matrix.deg2rad)
- [ ] <a id="sparse-csc-matrix-diagonal"></a>[`scipy.sparse.csc_matrix.diagonal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.diagonal.html#scipy.sparse.csc_matrix.diagonal)
- [ ] <a id="sparse-csc-matrix-dot"></a>[`scipy.sparse.csc_matrix.dot`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.dot.html#scipy.sparse.csc_matrix.dot)
- [ ] <a id="sparse-csc-matrix-eliminate-zeros"></a>[`scipy.sparse.csc_matrix.eliminate_zeros`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.eliminate_zeros.html#scipy.sparse.csc_matrix.eliminate_zeros) Check the stored size and index pointers after removing explicit zeros.
- [ ] <a id="sparse-csc-matrix-expm1"></a>[`scipy.sparse.csc_matrix.expm1`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.expm1.html#scipy.sparse.csc_matrix.expm1)
- [ ] <a id="sparse-csc-matrix-floor"></a>[`scipy.sparse.csc_matrix.floor`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.floor.html#scipy.sparse.csc_matrix.floor)
- [ ] <a id="sparse-csc-matrix-geth"></a>[`scipy.sparse.csc_matrix.getH`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.getH.html#scipy.sparse.csc_matrix.getH)
- [ ] <a id="sparse-csc-matrix-get-shape"></a>[`scipy.sparse.csc_matrix.get_shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.get_shape.html#scipy.sparse.csc_matrix.get_shape)
- [ ] <a id="sparse-csc-matrix-getcol"></a>[`scipy.sparse.csc_matrix.getcol`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.getcol.html#scipy.sparse.csc_matrix.getcol)
- [ ] <a id="sparse-csc-matrix-getformat"></a>[`scipy.sparse.csc_matrix.getformat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.getformat.html#scipy.sparse.csc_matrix.getformat)
- [ ] <a id="sparse-csc-matrix-getmaxprint"></a>[`scipy.sparse.csc_matrix.getmaxprint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.getmaxprint.html#scipy.sparse.csc_matrix.getmaxprint)
- [ ] <a id="sparse-csc-matrix-getnnz"></a>[`scipy.sparse.csc_matrix.getnnz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.getnnz.html#scipy.sparse.csc_matrix.getnnz)
- [ ] <a id="sparse-csc-matrix-getrow"></a>[`scipy.sparse.csc_matrix.getrow`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.getrow.html#scipy.sparse.csc_matrix.getrow)
- [ ] <a id="sparse-csc-matrix-log1p"></a>[`scipy.sparse.csc_matrix.log1p`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.log1p.html#scipy.sparse.csc_matrix.log1p)
- [ ] <a id="sparse-csc-matrix-max"></a>[`scipy.sparse.csc_matrix.max`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.max.html#scipy.sparse.csc_matrix.max) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-max-axis-1)
- [ ] <a id="sparse-csc-matrix-maximum"></a>[`scipy.sparse.csc_matrix.maximum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.maximum.html#scipy.sparse.csc_matrix.maximum)
- [ ] <a id="sparse-csc-matrix-mean"></a>[`scipy.sparse.csc_matrix.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.mean.html#scipy.sparse.csc_matrix.mean) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-mean-axis-1)
- [ ] <a id="sparse-csc-matrix-min"></a>[`scipy.sparse.csc_matrix.min`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.min.html#scipy.sparse.csc_matrix.min) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-min-axis-1)
- [ ] <a id="sparse-csc-matrix-minimum"></a>[`scipy.sparse.csc_matrix.minimum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.minimum.html#scipy.sparse.csc_matrix.minimum)
- [ ] <a id="sparse-csc-matrix-multiply"></a>[`scipy.sparse.csc_matrix.multiply`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.multiply.html#scipy.sparse.csc_matrix.multiply)
- [ ] <a id="sparse-csc-matrix-nanmax"></a>[`scipy.sparse.csc_matrix.nanmax`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.nanmax.html#scipy.sparse.csc_matrix.nanmax) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-nanmax-axis-1)
- [ ] <a id="sparse-csc-matrix-nanmin"></a>[`scipy.sparse.csc_matrix.nanmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.nanmin.html#scipy.sparse.csc_matrix.nanmin) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-nanmin-axis-1)
- [ ] <a id="sparse-csc-matrix-nonzero"></a>[`scipy.sparse.csc_matrix.nonzero`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.nonzero.html#scipy.sparse.csc_matrix.nonzero)
- [ ] <a id="sparse-csc-matrix-power"></a>[`scipy.sparse.csc_matrix.power`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.power.html#scipy.sparse.csc_matrix.power)
- [ ] <a id="sparse-csc-matrix-prune"></a>[`scipy.sparse.csc_matrix.prune`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.prune.html#scipy.sparse.csc_matrix.prune)
- [ ] <a id="sparse-csc-matrix-rad2deg"></a>[`scipy.sparse.csc_matrix.rad2deg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.rad2deg.html#scipy.sparse.csc_matrix.rad2deg)
- [ ] <a id="sparse-csc-matrix-reshape"></a>[`scipy.sparse.csc_matrix.reshape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.reshape.html#scipy.sparse.csc_matrix.reshape) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-reshape-order-c)
- [ ] <a id="sparse-csc-matrix-resize"></a>[`scipy.sparse.csc_matrix.resize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.resize.html#scipy.sparse.csc_matrix.resize)
- [ ] <a id="sparse-csc-matrix-rint"></a>[`scipy.sparse.csc_matrix.rint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.rint.html#scipy.sparse.csc_matrix.rint)
- [ ] <a id="sparse-csc-matrix-set-shape"></a>[`scipy.sparse.csc_matrix.set_shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.set_shape.html#scipy.sparse.csc_matrix.set_shape)
- [ ] <a id="sparse-csc-matrix-setdiag"></a>[`scipy.sparse.csc_matrix.setdiag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.setdiag.html#scipy.sparse.csc_matrix.setdiag)
- [ ] <a id="sparse-csc-matrix-sign"></a>[`scipy.sparse.csc_matrix.sign`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sign.html#scipy.sparse.csc_matrix.sign)
- [ ] <a id="sparse-csc-matrix-sin"></a>[`scipy.sparse.csc_matrix.sin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sin.html#scipy.sparse.csc_matrix.sin)
- [ ] <a id="sparse-csc-matrix-sinh"></a>[`scipy.sparse.csc_matrix.sinh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sinh.html#scipy.sparse.csc_matrix.sinh)
- [ ] <a id="sparse-csc-matrix-sort-indices"></a>[`scipy.sparse.csc_matrix.sort_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sort_indices.html#scipy.sparse.csc_matrix.sort_indices) Verify index order and corresponding data permutation in each segment.
- [ ] <a id="sparse-csc-matrix-sorted-indices"></a>[`scipy.sparse.csc_matrix.sorted_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sorted_indices.html#scipy.sparse.csc_matrix.sorted_indices)
- [ ] <a id="sparse-csc-matrix-sqrt"></a>[`scipy.sparse.csc_matrix.sqrt`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sqrt.html#scipy.sparse.csc_matrix.sqrt)
- [ ] <a id="sparse-csc-matrix-sum"></a>[`scipy.sparse.csc_matrix.sum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sum.html#scipy.sparse.csc_matrix.sum) [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-sum-axis-1)
- [ ] <a id="sparse-csc-matrix-sum-duplicates"></a>[`scipy.sparse.csc_matrix.sum_duplicates`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.sum_duplicates.html#scipy.sparse.csc_matrix.sum_duplicates) Compare dense values before and after consolidation. Inspect index order and canonical flags.
- [ ] <a id="sparse-csc-matrix-tan"></a>[`scipy.sparse.csc_matrix.tan`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tan.html#scipy.sparse.csc_matrix.tan)
- [ ] <a id="sparse-csc-matrix-tanh"></a>[`scipy.sparse.csc_matrix.tanh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tanh.html#scipy.sparse.csc_matrix.tanh)
- [ ] <a id="sparse-csc-matrix-toarray"></a>[`scipy.sparse.csc_matrix.toarray`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.toarray.html#scipy.sparse.csc_matrix.toarray) Compare with coordinate accumulation. Test output order and any supplied buffer. [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-toarray-order-c)
- [ ] <a id="sparse-csc-matrix-tobsr"></a>[`scipy.sparse.csc_matrix.tobsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tobsr.html#scipy.sparse.csc_matrix.tobsr) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-tocoo"></a>[`scipy.sparse.csc_matrix.tocoo`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tocoo.html#scipy.sparse.csc_matrix.tocoo) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-tocsc"></a>[`scipy.sparse.csc_matrix.tocsc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tocsc.html#scipy.sparse.csc_matrix.tocsc) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-tocsr"></a>[`scipy.sparse.csc_matrix.tocsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tocsr.html#scipy.sparse.csc_matrix.tocsr) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-todense"></a>[`scipy.sparse.csc_matrix.todense`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.todense.html#scipy.sparse.csc_matrix.todense) Inspect container, dimensions and dtype after materialization. [Options](../../interfaces/modes/sparse.md#sparse-csc-matrix-todense-order-c)
- [ ] <a id="sparse-csc-matrix-todia"></a>[`scipy.sparse.csc_matrix.todia`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.todia.html#scipy.sparse.csc_matrix.todia) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-todok"></a>[`scipy.sparse.csc_matrix.todok`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.todok.html#scipy.sparse.csc_matrix.todok) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-tolil"></a>[`scipy.sparse.csc_matrix.tolil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.tolil.html#scipy.sparse.csc_matrix.tolil) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-csc-matrix-trace"></a>[`scipy.sparse.csc_matrix.trace`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.trace.html#scipy.sparse.csc_matrix.trace)
- [ ] <a id="sparse-csc-matrix-transpose"></a>[`scipy.sparse.csc_matrix.transpose`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.transpose.html#scipy.sparse.csc_matrix.transpose)
- [ ] <a id="sparse-csc-matrix-trunc"></a>[`scipy.sparse.csc_matrix.trunc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.trunc.html#scipy.sparse.csc_matrix.trunc)
- [ ] <a id="sparse-csc-matrix-add"></a>[`scipy.sparse.csc_matrix.__add__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__add__.html#scipy.sparse.csc_matrix.__add__)
- [ ] <a id="sparse-csc-matrix-getitem"></a>[`scipy.sparse.csc_matrix.__getitem__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__getitem__.html#scipy.sparse.csc_matrix.__getitem__) Compare scalar, slice, boolean and paired indices with a dense oracle and check return rank.
- [ ] <a id="sparse-csc-matrix-matmul"></a>[`scipy.sparse.csc_matrix.__matmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__matmul__.html#scipy.sparse.csc_matrix.__matmul__) Check contraction dimensions, dtype and output type against dense multiplication.
- [ ] <a id="sparse-csc-matrix-rmatmul"></a>[`scipy.sparse.csc_matrix.__rmatmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__rmatmul__.html#scipy.sparse.csc_matrix.__rmatmul__)
- [ ] <a id="sparse-csc-matrix-rmul"></a>[`scipy.sparse.csc_matrix.__rmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__rmul__.html#scipy.sparse.csc_matrix.__rmul__)
- [ ] <a id="sparse-csc-matrix-truediv"></a>[`scipy.sparse.csc_matrix.__truediv__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.__truediv__.html#scipy.sparse.csc_matrix.__truediv__)
- [ ] <a id="sparse-csc-matrix-imag"></a>[`scipy.sparse.csc_matrix.imag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.imag.html#scipy.sparse.csc_matrix.imag)
- [ ] <a id="sparse-csc-matrix-real"></a>[`scipy.sparse.csc_matrix.real`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.real.html#scipy.sparse.csc_matrix.real)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="sparse-csc-matrix-maxprint"></a>[`scipy.sparse.csc_matrix.maxprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L147)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="sparse-csc-matrix-abs"></a>[`scipy.sparse.csc_matrix.__abs__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L37)
- [ ] <a id="sparse-csc-matrix-array-priority"></a>[`scipy.sparse.csc_matrix.__array_priority__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L90)
- [ ] <a id="sparse-csc-matrix-bool"></a>[`scipy.sparse.csc_matrix.__bool__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L457)
- [ ] <a id="sparse-csc-matrix-class-getitem"></a>[`scipy.sparse.csc_matrix.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L159)
- [ ] <a id="sparse-csc-matrix-eq"></a>[`scipy.sparse.csc_matrix.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L787)
- [ ] <a id="sparse-csc-matrix-ge"></a>[`scipy.sparse.csc_matrix.__ge__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L802)
- [ ] <a id="sparse-csc-matrix-gt"></a>[`scipy.sparse.csc_matrix.__gt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L796)
- [ ] <a id="sparse-csc-matrix-iadd"></a>[`scipy.sparse.csc_matrix.__iadd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1084)
- [ ] <a id="sparse-csc-matrix-imul"></a>[`scipy.sparse.csc_matrix.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L55)
- [ ] <a id="sparse-csc-matrix-init"></a>[`scipy.sparse.csc_matrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_compressed.py#L30)
- [ ] <a id="sparse-csc-matrix-isub"></a>[`scipy.sparse.csc_matrix.__isub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1087)
- [ ] <a id="sparse-csc-matrix-iter"></a>[`scipy.sparse.csc_matrix.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_csc.py#L33)
- [ ] <a id="sparse-csc-matrix-itruediv"></a>[`scipy.sparse.csc_matrix.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L61)
- [ ] <a id="sparse-csc-matrix-le"></a>[`scipy.sparse.csc_matrix.__le__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L799)
- [ ] <a id="sparse-csc-matrix-lt"></a>[`scipy.sparse.csc_matrix.__lt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L793)
- [ ] <a id="sparse-csc-matrix-ne"></a>[`scipy.sparse.csc_matrix.__ne__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L790)
- [ ] <a id="sparse-csc-matrix-neg"></a>[`scipy.sparse.csc_matrix.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L49)
- [ ] <a id="sparse-csc-matrix-radd"></a>[`scipy.sparse.csc_matrix.__radd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L844)
- [ ] <a id="sparse-csc-matrix-repr"></a>[`scipy.sparse.csc_matrix.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L423)
- [ ] <a id="sparse-csc-matrix-round"></a>[`scipy.sparse.csc_matrix.__round__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L40)
- [ ] <a id="sparse-csc-matrix-rsub"></a>[`scipy.sparse.csc_matrix.__rsub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L863)
- [ ] <a id="sparse-csc-matrix-rtruediv"></a>[`scipy.sparse.csc_matrix.__rtruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1077)
- [ ] <a id="sparse-csc-matrix-setitem"></a>[`scipy.sparse.csc_matrix.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_index.py#L127) Check repeated indices, broadcast assignment and structural insertion.
- [ ] <a id="sparse-csc-matrix-str"></a>[`scipy.sparse.csc_matrix.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L431)
- [ ] <a id="sparse-csc-matrix-sub"></a>[`scipy.sparse.csc_matrix.__sub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L847)
