# Sparse arrays (scipy.sparse)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/sparse.html) · [Audit guide](../guide.md)

[`scipy.sparse.linalg`](sparse.linalg.md) · [`scipy.sparse.csgraph`](sparse.csgraph.md) · [Sparse matrices](sparse.spmatrix_api.md)

Use a dense oracle on small shapes. Check explicit zeros, duplicate indices, index width and whether an operation preserves sparsity.

[Import paths](#section-import-paths) · [Sparse array classes](#section-sparse-array-classes) · [Warnings](#section-warnings)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="sparse"></a>[`scipy.sparse`](https://docs.scipy.org/doc/scipy-1.18.0/reference/sparse.html#module-scipy.sparse)

<a id="section-sparse-array-classes"></a>

## Sparse array classes

- [ ] <a id="sparse-bsr-array"></a>[`scipy.sparse.bsr_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_array.html#scipy.sparse.bsr_array) Reconstruct each stored block and inspect partial block rejection, duplicate blocks and explicit zeros. [Members](../objects/sparse/bsr_array.md)
- [ ] <a id="sparse-coo-array"></a>[`scipy.sparse.coo_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.coo_array.html#scipy.sparse.coo_array) Accumulate repeated coordinates into a dense oracle and check coalescing, sorting and coordinate bounds. [Members](../objects/sparse/coo_array.md)
- [ ] <a id="sparse-csc-array"></a>[`scipy.sparse.csc_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array) Check pointer monotonicity, terminal offset, sorted indices and duplicate handling along the compressed axis. [Members](../objects/sparse/csc_array.md)
- [ ] <a id="sparse-csr-array"></a>[`scipy.sparse.csr_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array) Check pointer monotonicity, terminal offset, sorted indices and duplicate handling along the compressed axis. [Members](../objects/sparse/csr_array.md)
- [ ] <a id="sparse-dia-array"></a>[`scipy.sparse.dia_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.dia_array.html#scipy.sparse.dia_array) Align diagonals by offset and check which padding values are ignored on rectangular shapes. [Members](../objects/sparse/dia_array.md)
- [ ] <a id="sparse-dok-array"></a>[`scipy.sparse.dok_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.dok_array.html#scipy.sparse.dok_array) Compare mapping operations and indexed assignment. Track stored keys when a value becomes zero. [Members](../objects/sparse/dok_array.md)
- [ ] <a id="sparse-lil-array"></a>[`scipy.sparse.lil_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.lil_array.html#scipy.sparse.lil_array) Check per-row index order, replacement and whether slicing preserves or copies storage. [Members](../objects/sparse/lil_array.md)
- [ ] <a id="sparse-sparray"></a>[`scipy.sparse.sparray`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray) Compare indexing, multiplication, reductions and dimensionality across storage formats and container types. [Members](../objects/sparse/sparray.md)

### Building sparse arrays

- [ ] <a id="sparse-diags-array"></a>[`scipy.sparse.diags_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.diags_array.html#scipy.sparse.diags_array) Place each diagonal in a rectangular dense reference and distinguish padded from unpadded inputs. [Options](../interfaces/modes/sparse.md#sparse-diags-array-format-csc)
- [ ] <a id="sparse-eye-array"></a>[`scipy.sparse.eye_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.eye_array.html#scipy.sparse.eye_array) Check positive and negative offsets, rectangular shapes and the requested output format. [Options](../interfaces/modes/sparse.md#sparse-eye-array-format-csr)
- [ ] <a id="sparse-random-array"></a>[`scipy.sparse.random_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.random_array.html#scipy.sparse.random_array) Check the sampling population, density rounding, data generator and reproducibility with a supplied random stream. [Options](../interfaces/modes/sparse.md#sparse-random-array-rng-none) · [Forms](../interfaces/variants.md#sparse-random-array-data-sampler-callback)
- [ ] <a id="sparse-block-array"></a>[`scipy.sparse.block_array`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.block_array.html#scipy.sparse.block_array) Compare block placements, inferred empty shapes and result type with a dense assembly. [Options](../interfaces/modes/sparse.md#sparse-block-array-format-bsr)

### Combining arrays

- [ ] <a id="sparse-kron"></a>[`scipy.sparse.kron`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.kron.html#scipy.sparse.kron) Expand small factors explicitly to check index ordering, identity dimensions and output format. [Options](../interfaces/modes/sparse.md#sparse-kron-format-bsr)
- [ ] <a id="sparse-kronsum"></a>[`scipy.sparse.kronsum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.kronsum.html#scipy.sparse.kronsum) Expand small factors explicitly to check index ordering, identity dimensions and output format.
- [ ] <a id="sparse-block-diag"></a>[`scipy.sparse.block_diag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.block_diag.html#scipy.sparse.block_diag) Compare block placements, inferred empty shapes and result type with a dense assembly.
- [ ] <a id="sparse-tril"></a>[`scipy.sparse.tril`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.tril.html#scipy.sparse.tril) Compare the selected coordinates with the offset inequality, including duplicate entries. [Options](../interfaces/modes/sparse.md#sparse-tril-format-csr)
- [ ] <a id="sparse-triu"></a>[`scipy.sparse.triu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.triu.html#scipy.sparse.triu) Compare the selected coordinates with the offset inequality, including duplicate entries. [Options](../interfaces/modes/sparse.md#sparse-triu-format-csr)
- [ ] <a id="sparse-hstack"></a>[`scipy.sparse.hstack`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.hstack.html#scipy.sparse.hstack) Check offsets across unequal blocks, shape compatibility and promotion of formats and dtypes.
- [ ] <a id="sparse-vstack"></a>[`scipy.sparse.vstack`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.vstack.html#scipy.sparse.vstack) Check offsets across unequal blocks, shape compatibility and promotion of formats and dtypes.

### Manipulating arrays

- [ ] <a id="sparse-matrix-transpose"></a>[`scipy.sparse.matrix_transpose`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.matrix_transpose.html#scipy.sparse.matrix_transpose) Permute coordinates by hand and check negative axes, dimensionality and any shared storage.
- [ ] <a id="sparse-swapaxes"></a>[`scipy.sparse.swapaxes`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.swapaxes.html#scipy.sparse.swapaxes) Permute coordinates by hand and check negative axes, dimensionality and any shared storage.
- [ ] <a id="sparse-expand-dims"></a>[`scipy.sparse.expand_dims`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.expand_dims.html#scipy.sparse.expand_dims) Permute coordinates by hand and check negative axes, dimensionality and any shared storage.
- [ ] <a id="sparse-permute-dims"></a>[`scipy.sparse.permute_dims`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.permute_dims.html#scipy.sparse.permute_dims) Permute coordinates by hand and check negative axes, dimensionality and any shared storage.

### Sparse tools

- [ ] <a id="sparse-save-npz"></a>[`scipy.sparse.save_npz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.save_npz.html#scipy.sparse.save_npz) Round trip each format and inspect the stored shape, format identifier, index width and array or matrix marker. [Format](../interfaces/files.md#sparse-save-npz-npz-coo-array)
- [ ] <a id="sparse-load-npz"></a>[`scipy.sparse.load_npz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.load_npz.html#scipy.sparse.load_npz) Round trip each format and inspect the stored shape, format identifier, index width and array or matrix marker. [Format](../interfaces/files.md#sparse-load-npz-npz-coo-array)
- [ ] <a id="sparse-find"></a>[`scipy.sparse.find`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.find.html#scipy.sparse.find) Compare reported coordinates and values with the dense result after duplicate cancellation. [Results](../interfaces/results/sparse.md#sparse-find-result-0)
- [ ] <a id="sparse-get-index-dtype"></a>[`scipy.sparse.get_index_dtype`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.get_index_dtype.html#scipy.sparse.get_index_dtype) Check shape bounds and actual index contents at integer limits without allocating a dense matrix.
- [ ] <a id="sparse-safely-cast-index-arrays"></a>[`scipy.sparse.safely_cast_index_arrays`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.safely_cast_index_arrays.html#scipy.sparse.safely_cast_index_arrays) Check shape bounds and actual index contents at integer limits without allocating a dense matrix.

### Identifying sparse arrays

- [ ] <a id="sparse-issparse"></a>[`scipy.sparse.issparse`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.issparse.html#scipy.sparse.issparse) Exercise sparse arrays, matrices, subclasses and dense lookalikes.
- [ ] <a id="sparse-isspmatrix"></a>[`scipy.sparse.isspmatrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix.html#scipy.sparse.isspmatrix) Exercise sparse arrays, matrices, subclasses and dense lookalikes.

<a id="section-warnings"></a>

## Warnings

- [ ] <a id="sparse-sparseefficiencywarning"></a>[`scipy.sparse.SparseEfficiencyWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.SparseEfficiencyWarning.html#scipy.sparse.SparseEfficiencyWarning) Check warning categories and filters on the operation that emits the diagnostic. [Members](../objects/sparse/SparseEfficiencyWarning.md)
- [ ] <a id="sparse-sparsewarning"></a>[`scipy.sparse.SparseWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.SparseWarning.html#scipy.sparse.SparseWarning) Check warning categories and filters on the operation that emits the diagnostic. [Members](../objects/sparse/SparseWarning.md)
