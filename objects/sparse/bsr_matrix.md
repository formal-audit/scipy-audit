# `scipy.sparse.bsr_matrix`

[All topics](../../README.md) · [`scipy.sparse.bsr_matrix`](../../reference/sparse.spmatrix_api.md#sparse-bsr-matrix) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.html#scipy.sparse.bsr_matrix) · [Audit guide](../../guide.md)

[Object index](../README.md)

Repeat applicable operations with an empty dimension, duplicate entries, explicit zeros and noncanonical storage. Check whether the returned object shares data or indices.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Attributes and properties](#section-attributes-and-properties) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="sparse-bsr-matrix-data"></a>[`scipy.sparse.bsr_matrix.data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L52)
- [ ] <a id="sparse-bsr-matrix-indices"></a>[`scipy.sparse.bsr_matrix.indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L61) Check bounds, width and ordering against the compressed axis.
- [ ] <a id="sparse-bsr-matrix-indptr"></a>[`scipy.sparse.bsr_matrix.indptr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L62) Check monotonicity, empty segments and terminal offset.
- [ ] <a id="sparse-bsr-matrix-blocksize"></a>[`scipy.sparse.bsr_matrix.blocksize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.blocksize.html#scipy.sparse.bsr_matrix.blocksize)
- [ ] <a id="sparse-bsr-matrix-has-sorted-indices"></a>[`scipy.sparse.bsr_matrix.has_sorted_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.has_sorted_indices.html#scipy.sparse.bsr_matrix.has_sorted_indices)
- [ ] <a id="sparse-bsr-matrix-has-canonical-format"></a>[`scipy.sparse.bsr_matrix.has_canonical_format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.has_canonical_format.html#scipy.sparse.bsr_matrix.has_canonical_format) Check whether sortedness and duplicate flags reflect structural edits.
- [ ] <a id="sparse-bsr-matrix-dtype"></a>[`scipy.sparse.bsr_matrix.dtype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.dtype.html#scipy.sparse.bsr_matrix.dtype)
- [ ] <a id="sparse-bsr-matrix-shape"></a>[`scipy.sparse.bsr_matrix.shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.shape.html#scipy.sparse.bsr_matrix.shape)
- [ ] <a id="sparse-bsr-matrix-ndim"></a>[`scipy.sparse.bsr_matrix.ndim`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.ndim.html#scipy.sparse.bsr_matrix.ndim)
- [ ] <a id="sparse-bsr-matrix-format"></a>[`scipy.sparse.bsr_matrix.format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.format.html#scipy.sparse.bsr_matrix.format)
- [ ] <a id="sparse-bsr-matrix-nnz"></a>[`scipy.sparse.bsr_matrix.nnz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.nnz.html#scipy.sparse.bsr_matrix.nnz) Count stored positions including explicit zeros and duplicates.
- [ ] <a id="sparse-bsr-matrix-size"></a>[`scipy.sparse.bsr_matrix.size`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.size.html#scipy.sparse.bsr_matrix.size)
- [ ] <a id="sparse-bsr-matrix-t"></a>[`scipy.sparse.bsr_matrix.T`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.T.html#scipy.sparse.bsr_matrix.T)
- [ ] <a id="sparse-bsr-matrix-mt"></a>[`scipy.sparse.bsr_matrix.mT`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.mT.html#scipy.sparse.bsr_matrix.mT)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="sparse-bsr-matrix-len"></a>[`scipy.sparse.bsr_matrix.__len__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__len__.html#scipy.sparse.bsr_matrix.__len__)
- [ ] <a id="sparse-bsr-matrix-mul"></a>[`scipy.sparse.bsr_matrix.__mul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__mul__.html#scipy.sparse.bsr_matrix.__mul__) Check whether the operands select entrywise or matrix multiplication.
- [ ] <a id="sparse-bsr-matrix-pow"></a>[`scipy.sparse.bsr_matrix.__pow__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__pow__.html#scipy.sparse.bsr_matrix.__pow__)
- [ ] <a id="sparse-bsr-matrix-arcsin"></a>[`scipy.sparse.bsr_matrix.arcsin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.arcsin.html#scipy.sparse.bsr_matrix.arcsin)
- [ ] <a id="sparse-bsr-matrix-arcsinh"></a>[`scipy.sparse.bsr_matrix.arcsinh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.arcsinh.html#scipy.sparse.bsr_matrix.arcsinh)
- [ ] <a id="sparse-bsr-matrix-arctan"></a>[`scipy.sparse.bsr_matrix.arctan`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.arctan.html#scipy.sparse.bsr_matrix.arctan)
- [ ] <a id="sparse-bsr-matrix-arctanh"></a>[`scipy.sparse.bsr_matrix.arctanh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.arctanh.html#scipy.sparse.bsr_matrix.arctanh)
- [ ] <a id="sparse-bsr-matrix-argmax"></a>[`scipy.sparse.bsr_matrix.argmax`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.argmax.html#scipy.sparse.bsr_matrix.argmax) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-argmax-axis-1)
- [ ] <a id="sparse-bsr-matrix-argmin"></a>[`scipy.sparse.bsr_matrix.argmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.argmin.html#scipy.sparse.bsr_matrix.argmin) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-argmin-axis-1)
- [ ] <a id="sparse-bsr-matrix-asformat"></a>[`scipy.sparse.bsr_matrix.asformat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.asformat.html#scipy.sparse.bsr_matrix.asformat) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-asformat-format-none) · [Formats](../../interfaces/sparse-formats.md#sparse-bsr-matrix-asformat-format-bsr)
- [ ] <a id="sparse-bsr-matrix-asfptype"></a>[`scipy.sparse.bsr_matrix.asfptype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.asfptype.html#scipy.sparse.bsr_matrix.asfptype)
- [ ] <a id="sparse-bsr-matrix-astype"></a>[`scipy.sparse.bsr_matrix.astype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.astype.html#scipy.sparse.bsr_matrix.astype) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-astype-casting-equiv)
- [ ] <a id="sparse-bsr-matrix-ceil"></a>[`scipy.sparse.bsr_matrix.ceil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.ceil.html#scipy.sparse.bsr_matrix.ceil)
- [ ] <a id="sparse-bsr-matrix-check-format"></a>[`scipy.sparse.bsr_matrix.check_format`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.check_format.html#scipy.sparse.bsr_matrix.check_format)
- [ ] <a id="sparse-bsr-matrix-conj"></a>[`scipy.sparse.bsr_matrix.conj`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.conj.html#scipy.sparse.bsr_matrix.conj)
- [ ] <a id="sparse-bsr-matrix-conjugate"></a>[`scipy.sparse.bsr_matrix.conjugate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.conjugate.html#scipy.sparse.bsr_matrix.conjugate)
- [ ] <a id="sparse-bsr-matrix-copy"></a>[`scipy.sparse.bsr_matrix.copy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.copy.html#scipy.sparse.bsr_matrix.copy)
- [ ] <a id="sparse-bsr-matrix-count-nonzero"></a>[`scipy.sparse.bsr_matrix.count_nonzero`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.count_nonzero.html#scipy.sparse.bsr_matrix.count_nonzero) Compare with dense nonzero counts after duplicate cancellation. [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-count-nonzero-axis-1)
- [ ] <a id="sparse-bsr-matrix-deg2rad"></a>[`scipy.sparse.bsr_matrix.deg2rad`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.deg2rad.html#scipy.sparse.bsr_matrix.deg2rad)
- [ ] <a id="sparse-bsr-matrix-diagonal"></a>[`scipy.sparse.bsr_matrix.diagonal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.diagonal.html#scipy.sparse.bsr_matrix.diagonal)
- [ ] <a id="sparse-bsr-matrix-dot"></a>[`scipy.sparse.bsr_matrix.dot`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.dot.html#scipy.sparse.bsr_matrix.dot)
- [ ] <a id="sparse-bsr-matrix-eliminate-zeros"></a>[`scipy.sparse.bsr_matrix.eliminate_zeros`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.eliminate_zeros.html#scipy.sparse.bsr_matrix.eliminate_zeros) Check the stored size and index pointers after removing explicit zeros.
- [ ] <a id="sparse-bsr-matrix-expm1"></a>[`scipy.sparse.bsr_matrix.expm1`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.expm1.html#scipy.sparse.bsr_matrix.expm1)
- [ ] <a id="sparse-bsr-matrix-floor"></a>[`scipy.sparse.bsr_matrix.floor`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.floor.html#scipy.sparse.bsr_matrix.floor)
- [ ] <a id="sparse-bsr-matrix-geth"></a>[`scipy.sparse.bsr_matrix.getH`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.getH.html#scipy.sparse.bsr_matrix.getH)
- [ ] <a id="sparse-bsr-matrix-get-shape"></a>[`scipy.sparse.bsr_matrix.get_shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.get_shape.html#scipy.sparse.bsr_matrix.get_shape)
- [ ] <a id="sparse-bsr-matrix-getcol"></a>[`scipy.sparse.bsr_matrix.getcol`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.getcol.html#scipy.sparse.bsr_matrix.getcol)
- [ ] <a id="sparse-bsr-matrix-getformat"></a>[`scipy.sparse.bsr_matrix.getformat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.getformat.html#scipy.sparse.bsr_matrix.getformat)
- [ ] <a id="sparse-bsr-matrix-getmaxprint"></a>[`scipy.sparse.bsr_matrix.getmaxprint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.getmaxprint.html#scipy.sparse.bsr_matrix.getmaxprint)
- [ ] <a id="sparse-bsr-matrix-getnnz"></a>[`scipy.sparse.bsr_matrix.getnnz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.getnnz.html#scipy.sparse.bsr_matrix.getnnz)
- [ ] <a id="sparse-bsr-matrix-getrow"></a>[`scipy.sparse.bsr_matrix.getrow`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.getrow.html#scipy.sparse.bsr_matrix.getrow)
- [ ] <a id="sparse-bsr-matrix-log1p"></a>[`scipy.sparse.bsr_matrix.log1p`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.log1p.html#scipy.sparse.bsr_matrix.log1p)
- [ ] <a id="sparse-bsr-matrix-max"></a>[`scipy.sparse.bsr_matrix.max`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.max.html#scipy.sparse.bsr_matrix.max) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-max-axis-1)
- [ ] <a id="sparse-bsr-matrix-maximum"></a>[`scipy.sparse.bsr_matrix.maximum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.maximum.html#scipy.sparse.bsr_matrix.maximum)
- [ ] <a id="sparse-bsr-matrix-mean"></a>[`scipy.sparse.bsr_matrix.mean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.mean.html#scipy.sparse.bsr_matrix.mean) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-mean-axis-1)
- [ ] <a id="sparse-bsr-matrix-min"></a>[`scipy.sparse.bsr_matrix.min`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.min.html#scipy.sparse.bsr_matrix.min) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-min-axis-1)
- [ ] <a id="sparse-bsr-matrix-minimum"></a>[`scipy.sparse.bsr_matrix.minimum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.minimum.html#scipy.sparse.bsr_matrix.minimum)
- [ ] <a id="sparse-bsr-matrix-multiply"></a>[`scipy.sparse.bsr_matrix.multiply`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.multiply.html#scipy.sparse.bsr_matrix.multiply)
- [ ] <a id="sparse-bsr-matrix-nanmax"></a>[`scipy.sparse.bsr_matrix.nanmax`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.nanmax.html#scipy.sparse.bsr_matrix.nanmax) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-nanmax-axis-1)
- [ ] <a id="sparse-bsr-matrix-nanmin"></a>[`scipy.sparse.bsr_matrix.nanmin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.nanmin.html#scipy.sparse.bsr_matrix.nanmin) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-nanmin-axis-1)
- [ ] <a id="sparse-bsr-matrix-nonzero"></a>[`scipy.sparse.bsr_matrix.nonzero`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.nonzero.html#scipy.sparse.bsr_matrix.nonzero)
- [ ] <a id="sparse-bsr-matrix-power"></a>[`scipy.sparse.bsr_matrix.power`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.power.html#scipy.sparse.bsr_matrix.power)
- [ ] <a id="sparse-bsr-matrix-prune"></a>[`scipy.sparse.bsr_matrix.prune`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.prune.html#scipy.sparse.bsr_matrix.prune)
- [ ] <a id="sparse-bsr-matrix-rad2deg"></a>[`scipy.sparse.bsr_matrix.rad2deg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.rad2deg.html#scipy.sparse.bsr_matrix.rad2deg)
- [ ] <a id="sparse-bsr-matrix-reshape"></a>[`scipy.sparse.bsr_matrix.reshape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.reshape.html#scipy.sparse.bsr_matrix.reshape) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-reshape-order-c)
- [ ] <a id="sparse-bsr-matrix-resize"></a>[`scipy.sparse.bsr_matrix.resize`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.resize.html#scipy.sparse.bsr_matrix.resize)
- [ ] <a id="sparse-bsr-matrix-rint"></a>[`scipy.sparse.bsr_matrix.rint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.rint.html#scipy.sparse.bsr_matrix.rint)
- [ ] <a id="sparse-bsr-matrix-set-shape"></a>[`scipy.sparse.bsr_matrix.set_shape`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.set_shape.html#scipy.sparse.bsr_matrix.set_shape)
- [ ] <a id="sparse-bsr-matrix-setdiag"></a>[`scipy.sparse.bsr_matrix.setdiag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.setdiag.html#scipy.sparse.bsr_matrix.setdiag)
- [ ] <a id="sparse-bsr-matrix-sign"></a>[`scipy.sparse.bsr_matrix.sign`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sign.html#scipy.sparse.bsr_matrix.sign)
- [ ] <a id="sparse-bsr-matrix-sin"></a>[`scipy.sparse.bsr_matrix.sin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sin.html#scipy.sparse.bsr_matrix.sin)
- [ ] <a id="sparse-bsr-matrix-sinh"></a>[`scipy.sparse.bsr_matrix.sinh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sinh.html#scipy.sparse.bsr_matrix.sinh)
- [ ] <a id="sparse-bsr-matrix-sort-indices"></a>[`scipy.sparse.bsr_matrix.sort_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sort_indices.html#scipy.sparse.bsr_matrix.sort_indices) Verify index order and corresponding data permutation in each segment.
- [ ] <a id="sparse-bsr-matrix-sorted-indices"></a>[`scipy.sparse.bsr_matrix.sorted_indices`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sorted_indices.html#scipy.sparse.bsr_matrix.sorted_indices)
- [ ] <a id="sparse-bsr-matrix-sqrt"></a>[`scipy.sparse.bsr_matrix.sqrt`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sqrt.html#scipy.sparse.bsr_matrix.sqrt)
- [ ] <a id="sparse-bsr-matrix-sum"></a>[`scipy.sparse.bsr_matrix.sum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sum.html#scipy.sparse.bsr_matrix.sum) [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-sum-axis-1)
- [ ] <a id="sparse-bsr-matrix-sum-duplicates"></a>[`scipy.sparse.bsr_matrix.sum_duplicates`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.sum_duplicates.html#scipy.sparse.bsr_matrix.sum_duplicates) Compare dense values before and after consolidation. Inspect index order and canonical flags.
- [ ] <a id="sparse-bsr-matrix-tan"></a>[`scipy.sparse.bsr_matrix.tan`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tan.html#scipy.sparse.bsr_matrix.tan)
- [ ] <a id="sparse-bsr-matrix-tanh"></a>[`scipy.sparse.bsr_matrix.tanh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tanh.html#scipy.sparse.bsr_matrix.tanh)
- [ ] <a id="sparse-bsr-matrix-toarray"></a>[`scipy.sparse.bsr_matrix.toarray`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.toarray.html#scipy.sparse.bsr_matrix.toarray) Compare with coordinate accumulation. Test output order and any supplied buffer. [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-toarray-order-c)
- [ ] <a id="sparse-bsr-matrix-tobsr"></a>[`scipy.sparse.bsr_matrix.tobsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tobsr.html#scipy.sparse.bsr_matrix.tobsr) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-tocoo"></a>[`scipy.sparse.bsr_matrix.tocoo`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tocoo.html#scipy.sparse.bsr_matrix.tocoo) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-tocsc"></a>[`scipy.sparse.bsr_matrix.tocsc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tocsc.html#scipy.sparse.bsr_matrix.tocsc) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-tocsr"></a>[`scipy.sparse.bsr_matrix.tocsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tocsr.html#scipy.sparse.bsr_matrix.tocsr) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-todense"></a>[`scipy.sparse.bsr_matrix.todense`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.todense.html#scipy.sparse.bsr_matrix.todense) Inspect container, dimensions and dtype after materialization. [Options](../../interfaces/modes/sparse.md#sparse-bsr-matrix-todense-order-c)
- [ ] <a id="sparse-bsr-matrix-todia"></a>[`scipy.sparse.bsr_matrix.todia`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.todia.html#scipy.sparse.bsr_matrix.todia) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-todok"></a>[`scipy.sparse.bsr_matrix.todok`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.todok.html#scipy.sparse.bsr_matrix.todok) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-tolil"></a>[`scipy.sparse.bsr_matrix.tolil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.tolil.html#scipy.sparse.bsr_matrix.tolil) Check values, format and copy behavior after conversion.
- [ ] <a id="sparse-bsr-matrix-trace"></a>[`scipy.sparse.bsr_matrix.trace`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.trace.html#scipy.sparse.bsr_matrix.trace)
- [ ] <a id="sparse-bsr-matrix-transpose"></a>[`scipy.sparse.bsr_matrix.transpose`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.transpose.html#scipy.sparse.bsr_matrix.transpose)
- [ ] <a id="sparse-bsr-matrix-trunc"></a>[`scipy.sparse.bsr_matrix.trunc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.trunc.html#scipy.sparse.bsr_matrix.trunc)
- [ ] <a id="sparse-bsr-matrix-add"></a>[`scipy.sparse.bsr_matrix.__add__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__add__.html#scipy.sparse.bsr_matrix.__add__)
- [ ] <a id="sparse-bsr-matrix-getitem"></a>[`scipy.sparse.bsr_matrix.__getitem__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__getitem__.html#scipy.sparse.bsr_matrix.__getitem__) Compare scalar, slice, boolean and paired indices with a dense oracle and check return rank.
- [ ] <a id="sparse-bsr-matrix-matmul"></a>[`scipy.sparse.bsr_matrix.__matmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__matmul__.html#scipy.sparse.bsr_matrix.__matmul__) Check contraction dimensions, dtype and output type against dense multiplication.
- [ ] <a id="sparse-bsr-matrix-rmatmul"></a>[`scipy.sparse.bsr_matrix.__rmatmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__rmatmul__.html#scipy.sparse.bsr_matrix.__rmatmul__)
- [ ] <a id="sparse-bsr-matrix-rmul"></a>[`scipy.sparse.bsr_matrix.__rmul__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__rmul__.html#scipy.sparse.bsr_matrix.__rmul__)
- [ ] <a id="sparse-bsr-matrix-truediv"></a>[`scipy.sparse.bsr_matrix.__truediv__`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.__truediv__.html#scipy.sparse.bsr_matrix.__truediv__)
- [ ] <a id="sparse-bsr-matrix-imag"></a>[`scipy.sparse.bsr_matrix.imag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.imag.html#scipy.sparse.bsr_matrix.imag)
- [ ] <a id="sparse-bsr-matrix-real"></a>[`scipy.sparse.bsr_matrix.real`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.real.html#scipy.sparse.bsr_matrix.real)

<a id="section-attributes-and-properties"></a>

## Attributes and properties

- [ ] <a id="sparse-bsr-matrix-maxprint"></a>[`scipy.sparse.bsr_matrix.maxprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L147)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="sparse-bsr-matrix-abs"></a>[`scipy.sparse.bsr_matrix.__abs__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L37)
- [ ] <a id="sparse-bsr-matrix-array-priority"></a>[`scipy.sparse.bsr_matrix.__array_priority__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L90)
- [ ] <a id="sparse-bsr-matrix-bool"></a>[`scipy.sparse.bsr_matrix.__bool__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L457)
- [ ] <a id="sparse-bsr-matrix-class-getitem"></a>[`scipy.sparse.bsr_matrix.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix.py#L159)
- [ ] <a id="sparse-bsr-matrix-eq"></a>[`scipy.sparse.bsr_matrix.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L787)
- [ ] <a id="sparse-bsr-matrix-ge"></a>[`scipy.sparse.bsr_matrix.__ge__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L802)
- [ ] <a id="sparse-bsr-matrix-gt"></a>[`scipy.sparse.bsr_matrix.__gt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L796)
- [ ] <a id="sparse-bsr-matrix-iadd"></a>[`scipy.sparse.bsr_matrix.__iadd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1084)
- [ ] <a id="sparse-bsr-matrix-imul"></a>[`scipy.sparse.bsr_matrix.__imul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L55)
- [ ] <a id="sparse-bsr-matrix-init"></a>[`scipy.sparse.bsr_matrix.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L27)
- [ ] <a id="sparse-bsr-matrix-isub"></a>[`scipy.sparse.bsr_matrix.__isub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1087)
- [ ] <a id="sparse-bsr-matrix-iter"></a>[`scipy.sparse.bsr_matrix.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L289)
- [ ] <a id="sparse-bsr-matrix-itruediv"></a>[`scipy.sparse.bsr_matrix.__itruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L61)
- [ ] <a id="sparse-bsr-matrix-le"></a>[`scipy.sparse.bsr_matrix.__le__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L799)
- [ ] <a id="sparse-bsr-matrix-lt"></a>[`scipy.sparse.bsr_matrix.__lt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L793)
- [ ] <a id="sparse-bsr-matrix-ne"></a>[`scipy.sparse.bsr_matrix.__ne__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L790)
- [ ] <a id="sparse-bsr-matrix-neg"></a>[`scipy.sparse.bsr_matrix.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L49)
- [ ] <a id="sparse-bsr-matrix-radd"></a>[`scipy.sparse.bsr_matrix.__radd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L844)
- [ ] <a id="sparse-bsr-matrix-repr"></a>[`scipy.sparse.bsr_matrix.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L233)
- [ ] <a id="sparse-bsr-matrix-round"></a>[`scipy.sparse.bsr_matrix.__round__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_data.py#L40)
- [ ] <a id="sparse-bsr-matrix-rsub"></a>[`scipy.sparse.bsr_matrix.__rsub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L863)
- [ ] <a id="sparse-bsr-matrix-rtruediv"></a>[`scipy.sparse.bsr_matrix.__rtruediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L1077)
- [ ] <a id="sparse-bsr-matrix-setitem"></a>[`scipy.sparse.bsr_matrix.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_bsr.py#L263) Check repeated indices, broadcast assignment and structural insertion.
- [ ] <a id="sparse-bsr-matrix-str"></a>[`scipy.sparse.bsr_matrix.__str__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L431)
- [ ] <a id="sparse-bsr-matrix-sub"></a>[`scipy.sparse.bsr_matrix.__sub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_base.py#L847)
