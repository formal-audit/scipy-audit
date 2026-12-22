# Sparse matrices (scipy.sparse)

[All topics](../README.md) · [`scipy.sparse`](sparse.md#sparse) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/sparse.spmatrix_api.html) · [Audit guide](../guide.md)

[Sparse arrays](sparse.md)

Check matrix multiplication, dimensionality and reduction shapes for matrix inputs. Compare the corresponding sparse array operations.

<a id="section-sparse-matrix-classes"></a>

## Sparse matrix classes

- [ ] <a id="sparse-bsr-matrix"></a>[`scipy.sparse.bsr_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bsr_matrix.html#scipy.sparse.bsr_matrix) Reconstruct each stored block and inspect partial block rejection, duplicate blocks and explicit zeros. [Members](../objects/sparse/bsr_matrix.md)
- [ ] <a id="sparse-coo-matrix"></a>[`scipy.sparse.coo_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.coo_matrix.html#scipy.sparse.coo_matrix) Accumulate repeated coordinates into a dense oracle and check coalescing, sorting and coordinate bounds. [Members](../objects/sparse/coo_matrix.md)
- [ ] <a id="sparse-csc-matrix"></a>[`scipy.sparse.csc_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix) Check pointer monotonicity, terminal offset, sorted indices and duplicate handling along the compressed axis. [Members](../objects/sparse/csc_matrix.md)
- [ ] <a id="sparse-csr-matrix"></a>[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix) Check pointer monotonicity, terminal offset, sorted indices and duplicate handling along the compressed axis. [Members](../objects/sparse/csr_matrix.md)
- [ ] <a id="sparse-dia-matrix"></a>[`scipy.sparse.dia_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.dia_matrix.html#scipy.sparse.dia_matrix) Align diagonals by offset and check which padding values are ignored on rectangular shapes. [Members](../objects/sparse/dia_matrix.md)
- [ ] <a id="sparse-dok-matrix"></a>[`scipy.sparse.dok_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.dok_matrix.html#scipy.sparse.dok_matrix) Compare mapping operations and indexed assignment. Track stored keys when a value becomes zero. [Members](../objects/sparse/dok_matrix.md)
- [ ] <a id="sparse-lil-matrix"></a>[`scipy.sparse.lil_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.lil_matrix.html#scipy.sparse.lil_matrix) Check per-row index order, replacement and whether slicing preserves or copies storage. [Members](../objects/sparse/lil_matrix.md)
- [ ] <a id="sparse-spmatrix"></a>[`scipy.sparse.spmatrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix) Compare indexing, multiplication, reductions and dimensionality across storage formats and container types. [Members](../objects/sparse/spmatrix.md)

### Building sparse matrices

- [ ] <a id="sparse-eye"></a>[`scipy.sparse.eye`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.eye.html#scipy.sparse.eye) Check positive and negative offsets, rectangular shapes and the requested output format. [Options](../interfaces/modes/sparse.md#sparse-eye-format-csr)
- [ ] <a id="sparse-identity"></a>[`scipy.sparse.identity`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.identity.html#scipy.sparse.identity) Check positive and negative offsets, rectangular shapes and the requested output format. [Options](../interfaces/modes/sparse.md#sparse-identity-format-csr)
- [ ] <a id="sparse-diags"></a>[`scipy.sparse.diags`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.diags.html#scipy.sparse.diags) Place each diagonal in a rectangular dense reference and distinguish padded from unpadded inputs. [Options](../interfaces/modes/sparse.md#sparse-diags-format-csc)
- [ ] <a id="sparse-spdiags"></a>[`scipy.sparse.spdiags`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.spdiags.html#scipy.sparse.spdiags) Place each diagonal in a rectangular dense reference and distinguish padded from unpadded inputs.
- [ ] <a id="sparse-bmat"></a>[`scipy.sparse.bmat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.bmat.html#scipy.sparse.bmat) Compare block placements, inferred empty shapes and result type with a dense assembly. [Options](../interfaces/modes/sparse.md#sparse-bmat-format-bsr)
- [ ] <a id="sparse-random"></a>[`scipy.sparse.random`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.random.html#scipy.sparse.random) Check the sampling population, density rounding, data generator and reproducibility with a supplied random stream. [Options](../interfaces/modes/sparse.md#sparse-random-rng-none) · [Forms](../interfaces/variants.md#sparse-random-data-rvs-callback)
- [ ] <a id="sparse-rand"></a>[`scipy.sparse.rand`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.rand.html#scipy.sparse.rand) Check the sampling population, density rounding, data generator and reproducibility with a supplied random stream. [Options](../interfaces/modes/sparse.md#sparse-rand-rng-none)

### Identifying sparse matrices

- [`scipy.sparse.issparse`](sparse.md#sparse-issparse)
- [`scipy.sparse.isspmatrix`](sparse.md#sparse-isspmatrix)
- [ ] <a id="sparse-isspmatrix-csc"></a>[`scipy.sparse.isspmatrix_csc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_csc.html#scipy.sparse.isspmatrix_csc) Compare the named matrix format with the corresponding array, a different format and a subclass.
- [ ] <a id="sparse-isspmatrix-csr"></a>[`scipy.sparse.isspmatrix_csr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_csr.html#scipy.sparse.isspmatrix_csr) Compare the named matrix format with the corresponding array, a different format and a subclass.
- [ ] <a id="sparse-isspmatrix-bsr"></a>[`scipy.sparse.isspmatrix_bsr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_bsr.html#scipy.sparse.isspmatrix_bsr) Compare the named matrix format with the corresponding array, a different format and a subclass.
- [ ] <a id="sparse-isspmatrix-lil"></a>[`scipy.sparse.isspmatrix_lil`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_lil.html#scipy.sparse.isspmatrix_lil) Compare the named matrix format with the corresponding array, a different format and a subclass.
- [ ] <a id="sparse-isspmatrix-dok"></a>[`scipy.sparse.isspmatrix_dok`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_dok.html#scipy.sparse.isspmatrix_dok) Compare the named matrix format with the corresponding array, a different format and a subclass.
- [ ] <a id="sparse-isspmatrix-coo"></a>[`scipy.sparse.isspmatrix_coo`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_coo.html#scipy.sparse.isspmatrix_coo) Compare the named matrix format with the corresponding array, a different format and a subclass.
- [ ] <a id="sparse-isspmatrix-dia"></a>[`scipy.sparse.isspmatrix_dia`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.isspmatrix_dia.html#scipy.sparse.isspmatrix_dia) Compare the named matrix format with the corresponding array, a different format and a subclass.
