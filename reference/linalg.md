# Linear algebra (scipy.linalg)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/linalg.html) · [Audit guide](../guide.md)

[`scipy.linalg.blas`](linalg.blas.md) · [`scipy.linalg.cython_blas`](linalg.cython_blas.md) · [`scipy.linalg.lapack`](linalg.lapack.md) · [`scipy.linalg.cython_lapack`](linalg.cython_lapack.md) · [`scipy.linalg.interpolative`](linalg.interpolative.md)

Record array shape, structure assumptions, batch axes, dtype and storage order. Compare residuals at the scale of the input.

[Import paths](#section-import-paths) · [Basics](#section-basics) · [Eigenvalue Problems](#section-eigenvalue-problems) · [Decompositions](#section-decompositions) · [Matrix Functions](#section-matrix-functions) · [Matrix Equation Solvers](#section-matrix-equation-solvers) · [Sketches and Random Projections](#section-sketches-and-random-projections) · [Special Matrices](#section-special-matrices) · [Low-level routines](#section-low-level-routines) · [Re-exports and aliases](#section-re-exports-and-aliases)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="linalg"></a>[`scipy.linalg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/linalg.html#module-scipy.linalg)

<a id="section-basics"></a>

## Basics

- [ ] <a id="linalg-inv"></a>[`scipy.linalg.inv`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.inv.html#scipy.linalg.inv) Check both matrix products against the identity and compare residuals with the condition estimate. [Options](../interfaces/modes/linalg.md#linalg-inv-lower-her)
- [ ] <a id="linalg-solve"></a>[`scipy.linalg.solve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve.html#scipy.linalg.solve) Substitute the solution in the original system. Compare structure hints, batch axes and vector or matrix right-hand sides. [Options](../interfaces/modes/linalg.md#linalg-solve-lower-her)
- [ ] <a id="linalg-solve-banded"></a>[`scipy.linalg.solve_banded`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_banded.html#scipy.linalg.solve_banded) Expand the stored diagonals explicitly and check residuals for asymmetric bandwidths.
- [ ] <a id="linalg-solveh-banded"></a>[`scipy.linalg.solveh_banded`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solveh_banded.html#scipy.linalg.solveh_banded) Expand the stored diagonals explicitly and check residuals for asymmetric bandwidths.
- [ ] <a id="linalg-solve-circulant"></a>[`scipy.linalg.solve_circulant`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_circulant.html#scipy.linalg.solve_circulant) Compare with the dense system and examine the singular-frequency policy. [Options](../interfaces/modes/linalg.md#linalg-solve-circulant-singular-lstsq)
- [ ] <a id="linalg-solve-triangular"></a>[`scipy.linalg.solve_triangular`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_triangular.html#scipy.linalg.solve_triangular) Change triangle, transpose and unit-diagonal flags while varying only the ignored entries. [Options](../interfaces/modes/linalg.md#linalg-solve-triangular-trans-0)
- [ ] <a id="linalg-solve-toeplitz"></a>[`scipy.linalg.solve_toeplitz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_toeplitz.html#scipy.linalg.solve_toeplitz) Construct the dense matrix from its first column and row, including conjugate defaults.
- [ ] <a id="linalg-matmul-toeplitz"></a>[`scipy.linalg.matmul_toeplitz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.matmul_toeplitz.html#scipy.linalg.matmul_toeplitz) Construct the dense matrix from its first column and row, including conjugate defaults.
- [ ] <a id="linalg-det"></a>[`scipy.linalg.det`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.det.html#scipy.linalg.det) Compare with the diagonal product and permutation parity of an LU factorization.
- [ ] <a id="linalg-norm"></a>[`scipy.linalg.norm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.norm.html#scipy.linalg.norm) Check the reduction axes and compare induced matrix norms with vector norms on the same data. [Options](../interfaces/modes/linalg.md#linalg-norm-axis-none)
- [ ] <a id="linalg-lstsq"></a>[`scipy.linalg.lstsq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.lstsq.html#scipy.linalg.lstsq) Compare normal-equation residuals, numerical rank and the residual array in underdetermined cases. [Options](../interfaces/modes/linalg.md#linalg-lstsq-lapack-driver-gelsd) · [Results](../interfaces/results/linalg.md#linalg-lstsq-result-0)
- [ ] <a id="linalg-pinv"></a>[`scipy.linalg.pinv`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.pinv.html#scipy.linalg.pinv) Check the Moore-Penrose identities on singular inputs and inspect the rank threshold.
- [ ] <a id="linalg-pinvh"></a>[`scipy.linalg.pinvh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.pinvh.html#scipy.linalg.pinvh) Check the Moore-Penrose identities on singular inputs and inspect the rank threshold.
- [ ] <a id="linalg-khatri-rao"></a>[`scipy.linalg.khatri_rao`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.khatri_rao.html#scipy.linalg.khatri_rao) Compare every output column with the Kronecker product of the corresponding input columns.
- [ ] <a id="linalg-orthogonal-procrustes"></a>[`scipy.linalg.orthogonal_procrustes`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.orthogonal_procrustes.html#scipy.linalg.orthogonal_procrustes) Verify orthogonality and the optimal residual against a singular value decomposition. [Array API](../interfaces/dispatch.md#linalg-orthogonal-procrustes-array-api)
- [ ] <a id="linalg-matrix-balance"></a>[`scipy.linalg.matrix_balance`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.matrix_balance.html#scipy.linalg.matrix_balance) Undo the scaling and permutations to recover the input and check isolated rows.
- [ ] <a id="linalg-subspace-angles"></a>[`scipy.linalg.subspace_angles`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.subspace_angles.html#scipy.linalg.subspace_angles) Compare principal angles with the singular values of the cross-Gram matrix.
- [ ] <a id="linalg-bandwidth"></a>[`scipy.linalg.bandwidth`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.bandwidth.html#scipy.linalg.bandwidth) Find the furthest nonzero diagonals in rectangular and all-zero matrices.
- [ ] <a id="linalg-issymmetric"></a>[`scipy.linalg.issymmetric`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.issymmetric.html#scipy.linalg.issymmetric) Vary complex conjugation, diagonal entries and tolerance thresholds independently.
- [ ] <a id="linalg-ishermitian"></a>[`scipy.linalg.ishermitian`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.ishermitian.html#scipy.linalg.ishermitian) Vary complex conjugation, diagonal entries and tolerance thresholds independently.
- [ ] <a id="linalg-linalgerror"></a>[`scipy.linalg.LinAlgError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.LinAlgError.html#scipy.linalg.LinAlgError) Distinguish solver failure from a returned result accompanied by a conditioning warning. [Members](../objects/linalg/LinAlgError.md)
- [ ] <a id="linalg-linalgwarning"></a>[`scipy.linalg.LinAlgWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.LinAlgWarning.html#scipy.linalg.LinAlgWarning) Distinguish solver failure from a returned result accompanied by a conditioning warning. [Members](../objects/linalg/LinAlgWarning.md)

<a id="section-eigenvalue-problems"></a>

## Eigenvalue Problems

- [ ] <a id="linalg-eig"></a>[`scipy.linalg.eig`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eig.html#scipy.linalg.eig) Check ordinary and generalized eigenvalue residuals, including homogeneous pairs when the second matrix is singular. [Results](../interfaces/results/linalg.md#linalg-eig-result-0)
- [ ] <a id="linalg-eigvals"></a>[`scipy.linalg.eigvals`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eigvals.html#scipy.linalg.eigvals) Check ordinary and generalized eigenvalue residuals, including homogeneous pairs when the second matrix is singular.
- [ ] <a id="linalg-eigh"></a>[`scipy.linalg.eigh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eigh.html#scipy.linalg.eigh) Verify the selected triangle, spectral subset and normalization under the chosen generalized problem type. [Options](../interfaces/modes/linalg.md#linalg-eigh-driver-ev) · [Results](../interfaces/results/linalg.md#linalg-eigh-result-0)
- [ ] <a id="linalg-eigvalsh"></a>[`scipy.linalg.eigvalsh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eigvalsh.html#scipy.linalg.eigvalsh) Verify the selected triangle, spectral subset and normalization under the chosen generalized problem type.
- [ ] <a id="linalg-eig-banded"></a>[`scipy.linalg.eig_banded`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eig_banded.html#scipy.linalg.eig_banded) Compare upper and lower band storage against the same dense Hermitian problem. [Options](../interfaces/modes/linalg.md#linalg-eig-banded-select-a)
- [ ] <a id="linalg-eigvals-banded"></a>[`scipy.linalg.eigvals_banded`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eigvals_banded.html#scipy.linalg.eigvals_banded) Compare upper and lower band storage against the same dense Hermitian problem. [Options](../interfaces/modes/linalg.md#linalg-eigvals-banded-select-a)
- [ ] <a id="linalg-eigh-tridiagonal"></a>[`scipy.linalg.eigh_tridiagonal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eigh_tridiagonal.html#scipy.linalg.eigh_tridiagonal) Reconstruct the tridiagonal matrix and check index and value interval endpoints. [Options](../interfaces/modes/linalg.md#linalg-eigh-tridiagonal-lapack-driver-auto)
- [ ] <a id="linalg-eigvalsh-tridiagonal"></a>[`scipy.linalg.eigvalsh_tridiagonal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.eigvalsh_tridiagonal.html#scipy.linalg.eigvalsh_tridiagonal) Reconstruct the tridiagonal matrix and check index and value interval endpoints. [Options](../interfaces/modes/linalg.md#linalg-eigvalsh-tridiagonal-lapack-driver-stebz)

<a id="section-decompositions"></a>

## Decompositions

- [ ] <a id="linalg-lu"></a>[`scipy.linalg.lu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.lu.html#scipy.linalg.lu) Replay pivot swaps in order and compare the reconstructed matrix and transposed solves. [Results](../interfaces/results/linalg.md#linalg-lu-result-0)
- [ ] <a id="linalg-lu-factor"></a>[`scipy.linalg.lu_factor`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.lu_factor.html#scipy.linalg.lu_factor) Replay pivot swaps in order and compare the reconstructed matrix and transposed solves. [Results](../interfaces/results/linalg.md#linalg-lu-factor-result-0)
- [ ] <a id="linalg-lu-solve"></a>[`scipy.linalg.lu_solve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.lu_solve.html#scipy.linalg.lu_solve) Replay pivot swaps in order and compare the reconstructed matrix and transposed solves. [Options](../interfaces/modes/linalg.md#linalg-lu-solve-trans-0)
- [ ] <a id="linalg-svd"></a>[`scipy.linalg.svd`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.svd.html#scipy.linalg.svd) Check reconstruction, singular value order and full versus reduced dimensions on a rectangular matrix. [Options](../interfaces/modes/linalg.md#linalg-svd-lapack-driver-gesdd) · [Results](../interfaces/results/linalg.md#linalg-svd-result-0)
- [ ] <a id="linalg-svdvals"></a>[`scipy.linalg.svdvals`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.svdvals.html#scipy.linalg.svdvals) Check reconstruction, singular value order and full versus reduced dimensions on a rectangular matrix.
- [ ] <a id="linalg-diagsvd"></a>[`scipy.linalg.diagsvd`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.diagsvd.html#scipy.linalg.diagsvd) Check reconstruction, singular value order and full versus reduced dimensions on a rectangular matrix.
- [ ] <a id="linalg-orth"></a>[`scipy.linalg.orth`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.orth.html#scipy.linalg.orth) Test orthonormality, the defining subspace property and rank decisions at the cutoff.
- [ ] <a id="linalg-null-space"></a>[`scipy.linalg.null_space`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.null_space.html#scipy.linalg.null_space) Test orthonormality, the defining subspace property and rank decisions at the cutoff. [Options](../interfaces/modes/linalg.md#linalg-null-space-lapack-driver-gesdd)
- [ ] <a id="linalg-ldl"></a>[`scipy.linalg.ldl`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.ldl.html#scipy.linalg.ldl) Reconstruct with the correct transpose or adjoint and verify the permutation of the triangular factor.
- [ ] <a id="linalg-cholesky"></a>[`scipy.linalg.cholesky`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cholesky.html#scipy.linalg.cholesky) Reconstruct the chosen triangle and identify the failure index for a nonpositive pivot.
- [ ] <a id="linalg-cholesky-banded"></a>[`scipy.linalg.cholesky_banded`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cholesky_banded.html#scipy.linalg.cholesky_banded) Reconstruct the chosen triangle and identify the failure index for a nonpositive pivot.
- [ ] <a id="linalg-cho-factor"></a>[`scipy.linalg.cho_factor`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cho_factor.html#scipy.linalg.cho_factor) Reconstruct the chosen triangle and identify the failure index for a nonpositive pivot. [Results](../interfaces/results/linalg.md#linalg-cho-factor-result-0)
- [ ] <a id="linalg-cho-solve"></a>[`scipy.linalg.cho_solve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cho_solve.html#scipy.linalg.cho_solve) Substitute the solution in the system reconstructed from the supplied factor.
- [ ] <a id="linalg-cho-solve-banded"></a>[`scipy.linalg.cho_solve_banded`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cho_solve_banded.html#scipy.linalg.cho_solve_banded) Substitute the solution in the system reconstructed from the supplied factor.
- [ ] <a id="linalg-polar"></a>[`scipy.linalg.polar`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.polar.html#scipy.linalg.polar) Check the isometry and positive semidefinite factor for left and right decompositions. [Options](../interfaces/modes/linalg.md#linalg-polar-side-left) · [Results](../interfaces/results/linalg.md#linalg-polar-result-0)
- [ ] <a id="linalg-qr"></a>[`scipy.linalg.qr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.qr.html#scipy.linalg.qr) Test reconstruction, pivot order and multiplication by the implicit orthogonal factor. [Options](../interfaces/modes/linalg.md#linalg-qr-mode-economic) · [Results](../interfaces/results/linalg.md#linalg-qr-result-0)
- [ ] <a id="linalg-qr-multiply"></a>[`scipy.linalg.qr_multiply`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.qr_multiply.html#scipy.linalg.qr_multiply) Test reconstruction, pivot order and multiplication by the implicit orthogonal factor. [Options](../interfaces/modes/linalg.md#linalg-qr-multiply-mode-left)
- [ ] <a id="linalg-qr-update"></a>[`scipy.linalg.qr_update`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.qr_update.html#scipy.linalg.qr_update) Compare the updated factors with the specified modification of the original matrix.
- [ ] <a id="linalg-qr-delete"></a>[`scipy.linalg.qr_delete`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.qr_delete.html#scipy.linalg.qr_delete) Compare the updated factors with the specified modification of the original matrix. [Options](../interfaces/modes/linalg.md#linalg-qr-delete-which-col)
- [ ] <a id="linalg-qr-insert"></a>[`scipy.linalg.qr_insert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.qr_insert.html#scipy.linalg.qr_insert) Compare the updated factors with the specified modification of the original matrix. [Options](../interfaces/modes/linalg.md#linalg-qr-insert-which-col)
- [ ] <a id="linalg-rq"></a>[`scipy.linalg.rq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.rq.html#scipy.linalg.rq) Check the order of factors and trapezoidal placement in wide and tall cases. [Options](../interfaces/modes/linalg.md#linalg-rq-mode-economic)
- [ ] <a id="linalg-qz"></a>[`scipy.linalg.qz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.qz.html#scipy.linalg.qz) Reconstruct both matrices and verify that selected generalized eigenvalues occupy the requested block. [Options](../interfaces/modes/linalg.md#linalg-qz-output-complex) · [Results](../interfaces/results/linalg.md#linalg-qz-result-0) · [Forms](../interfaces/variants.md#linalg-qz-sort-callback)
- [ ] <a id="linalg-ordqz"></a>[`scipy.linalg.ordqz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.ordqz.html#scipy.linalg.ordqz) Reconstruct both matrices and verify that selected generalized eigenvalues occupy the requested block. [Options](../interfaces/modes/linalg.md#linalg-ordqz-output-complex) · [Results](../interfaces/results/linalg.md#linalg-ordqz-result-0) · [Forms](../interfaces/variants.md#linalg-ordqz-sort-callback)
- [ ] <a id="linalg-schur"></a>[`scipy.linalg.schur`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.schur.html#scipy.linalg.schur) Check unitary similarity, conjugate-pair blocks and the eigenvalue ordering. [Options](../interfaces/modes/linalg.md#linalg-schur-output-c) · [Results](../interfaces/results/linalg.md#linalg-schur-result-0) · [Forms](../interfaces/variants.md#linalg-schur-sort-callback)
- [ ] <a id="linalg-rsf2csf"></a>[`scipy.linalg.rsf2csf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.rsf2csf.html#scipy.linalg.rsf2csf) Check unitary similarity, conjugate-pair blocks and the eigenvalue ordering.
- [ ] <a id="linalg-hessenberg"></a>[`scipy.linalg.hessenberg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.hessenberg.html#scipy.linalg.hessenberg) Verify similarity and the entries below the first subdiagonal.
- [ ] <a id="linalg-cdf2rdf"></a>[`scipy.linalg.cdf2rdf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cdf2rdf.html#scipy.linalg.cdf2rdf) Match conjugate pairs to real invariant blocks and verify the real eigenvector relation.
- [ ] <a id="linalg-cossin"></a>[`scipy.linalg.cossin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cossin.html#scipy.linalg.cossin) Reconstruct a partitioned unitary matrix and check block sizes and sign conventions.

<a id="section-matrix-functions"></a>

## Matrix Functions

- [ ] <a id="linalg-expm"></a>[`scipy.linalg.expm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.expm.html#scipy.linalg.expm) Compare with a finite series on nilpotent matrices and verify the semigroup law for a common generator.
- [ ] <a id="linalg-logm"></a>[`scipy.linalg.logm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.logm.html#scipy.linalg.logm) Check the branch choice and the residual after exponentiating the result.
- [ ] <a id="linalg-cosm"></a>[`scipy.linalg.cosm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.cosm.html#scipy.linalg.cosm) Test the defining exponential identities and behavior near a singular cosine.
- [ ] <a id="linalg-sinm"></a>[`scipy.linalg.sinm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.sinm.html#scipy.linalg.sinm) Test the defining exponential identities and behavior near a singular cosine.
- [ ] <a id="linalg-tanm"></a>[`scipy.linalg.tanm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.tanm.html#scipy.linalg.tanm) Test the defining exponential identities and behavior near a singular cosine.
- [ ] <a id="linalg-coshm"></a>[`scipy.linalg.coshm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.coshm.html#scipy.linalg.coshm) Compare with sums, differences and linear solves formed from matrix exponentials.
- [ ] <a id="linalg-sinhm"></a>[`scipy.linalg.sinhm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.sinhm.html#scipy.linalg.sinhm) Compare with sums, differences and linear solves formed from matrix exponentials.
- [ ] <a id="linalg-tanhm"></a>[`scipy.linalg.tanhm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.tanhm.html#scipy.linalg.tanhm) Compare with sums, differences and linear solves formed from matrix exponentials.
- [ ] <a id="linalg-signm"></a>[`scipy.linalg.signm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.signm.html#scipy.linalg.signm) Check the involution and the invariant subspaces on either side of the imaginary axis.
- [ ] <a id="linalg-sqrtm"></a>[`scipy.linalg.sqrtm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.sqrtm.html#scipy.linalg.sqrtm) Square the result and measure a scaled residual, including inputs requiring complex arithmetic.
- [ ] <a id="linalg-funm"></a>[`scipy.linalg.funm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.funm.html#scipy.linalg.funm) Check polynomial functions on triangular matrices and probe repeated eigenvalues. [Forms](../interfaces/variants.md#linalg-funm-func-callback)
- [ ] <a id="linalg-expm-frechet"></a>[`scipy.linalg.expm_frechet`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.expm_frechet.html#scipy.linalg.expm_frechet) Compare directional changes with a block exponential and check the reported relative conditioning. [Options](../interfaces/modes/linalg.md#linalg-expm-frechet-method-sps)
- [ ] <a id="linalg-expm-cond"></a>[`scipy.linalg.expm_cond`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.expm_cond.html#scipy.linalg.expm_cond) Compare directional changes with a block exponential and check the reported relative conditioning.
- [ ] <a id="linalg-fractional-matrix-power"></a>[`scipy.linalg.fractional_matrix_power`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.fractional_matrix_power.html#scipy.linalg.fractional_matrix_power) Verify branch selection and consistency with integer powers on diagonalizable examples.

<a id="section-matrix-equation-solvers"></a>

## Matrix Equation Solvers

- [ ] <a id="linalg-solve-sylvester"></a>[`scipy.linalg.solve_sylvester`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_sylvester.html#scipy.linalg.solve_sylvester) Substitute the solution and examine nearly coincident spectra with opposite signs.
- [ ] <a id="linalg-solve-continuous-are"></a>[`scipy.linalg.solve_continuous_are`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_continuous_are.html#scipy.linalg.solve_continuous_are) Check the Riccati residual, Hermitian symmetry and stability of the resulting feedback system.
- [ ] <a id="linalg-solve-discrete-are"></a>[`scipy.linalg.solve_discrete_are`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_discrete_are.html#scipy.linalg.solve_discrete_are) Check the Riccati residual, Hermitian symmetry and stability of the resulting feedback system.
- [ ] <a id="linalg-solve-continuous-lyapunov"></a>[`scipy.linalg.solve_continuous_lyapunov`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_continuous_lyapunov.html#scipy.linalg.solve_continuous_lyapunov) Substitute the solution with the correct sign of the forcing term and compare generalized stability cases.
- [ ] <a id="linalg-solve-discrete-lyapunov"></a>[`scipy.linalg.solve_discrete_lyapunov`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.solve_discrete_lyapunov.html#scipy.linalg.solve_discrete_lyapunov) Substitute the solution with the correct sign of the forcing term and compare generalized stability cases. [Options](../interfaces/modes/linalg.md#linalg-solve-discrete-lyapunov-method-bilinear)

<a id="section-sketches-and-random-projections"></a>

## Sketches and Random Projections

- [ ] <a id="linalg-clarkson-woodruff-transform"></a>[`scipy.linalg.clarkson_woodruff_transform`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.clarkson_woodruff_transform.html#scipy.linalg.clarkson_woodruff_transform) Trace the seeded bucket and sign assignment for each input row. [Options](../interfaces/modes/linalg.md#linalg-clarkson-woodruff-transform-rng-none)

<a id="section-special-matrices"></a>

## Special Matrices

- [ ] <a id="linalg-block-diag"></a>[`scipy.linalg.block_diag`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.block_diag.html#scipy.linalg.block_diag) Check diagonal offsets and batch broadcasting for rectangular and empty blocks. [Array API](../interfaces/dispatch.md#linalg-block-diag-array-api)
- [ ] <a id="linalg-circulant"></a>[`scipy.linalg.circulant`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.circulant.html#scipy.linalg.circulant) Derive every index from the defining vectors and verify the shared corner convention.
- [ ] <a id="linalg-companion"></a>[`scipy.linalg.companion`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.companion.html#scipy.linalg.companion) Compare the characteristic polynomial with the normalized input coefficients.
- [ ] <a id="linalg-convolution-matrix"></a>[`scipy.linalg.convolution_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.convolution_matrix.html#scipy.linalg.convolution_matrix) Compare matrix-vector multiplication with direct convolution in each output mode. [Options](../interfaces/modes/linalg.md#linalg-convolution-matrix-mode-full)
- [ ] <a id="linalg-dft"></a>[`scipy.linalg.dft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.dft.html#scipy.linalg.dft) Verify the sign and normalization by transforming basis vectors. [Options](../interfaces/modes/linalg.md#linalg-dft-scale-n)
- [ ] <a id="linalg-fiedler"></a>[`scipy.linalg.fiedler`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.fiedler.html#scipy.linalg.fiedler) Compare entries with pairwise absolute differences and verify symmetry. [Array API](../interfaces/dispatch.md#linalg-fiedler-array-api)
- [ ] <a id="linalg-fiedler-companion"></a>[`scipy.linalg.fiedler_companion`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.fiedler_companion.html#scipy.linalg.fiedler_companion) Compare the characteristic polynomial with the normalized input coefficients.
- [ ] <a id="linalg-hadamard"></a>[`scipy.linalg.hadamard`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.hadamard.html#scipy.linalg.hadamard) Check row norms and orthogonality under the size and normalization conventions.
- [ ] <a id="linalg-hankel"></a>[`scipy.linalg.hankel`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.hankel.html#scipy.linalg.hankel) Derive every index from the defining vectors and verify the shared corner convention.
- [ ] <a id="linalg-helmert"></a>[`scipy.linalg.helmert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.helmert.html#scipy.linalg.helmert) Check row norms and orthogonality under the size and normalization conventions.
- [ ] <a id="linalg-hilbert"></a>[`scipy.linalg.hilbert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.hilbert.html#scipy.linalg.hilbert) Compare the entries with exact formulas on small orders and multiply by the matching inverse.
- [ ] <a id="linalg-invhilbert"></a>[`scipy.linalg.invhilbert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.invhilbert.html#scipy.linalg.invhilbert) Compare the entries with exact formulas on small orders and multiply by the matching inverse.
- [ ] <a id="linalg-leslie"></a>[`scipy.linalg.leslie`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.leslie.html#scipy.linalg.leslie) Verify the survival and fertility placement by advancing a population vector.
- [ ] <a id="linalg-pascal"></a>[`scipy.linalg.pascal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.pascal.html#scipy.linalg.pascal) Compare the entries with exact formulas on small orders and multiply by the matching inverse. [Options](../interfaces/modes/linalg.md#linalg-pascal-kind-lower)
- [ ] <a id="linalg-invpascal"></a>[`scipy.linalg.invpascal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.invpascal.html#scipy.linalg.invpascal) Compare the entries with exact formulas on small orders and multiply by the matching inverse. [Options](../interfaces/modes/linalg.md#linalg-invpascal-kind-lower)
- [ ] <a id="linalg-toeplitz"></a>[`scipy.linalg.toeplitz`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.toeplitz.html#scipy.linalg.toeplitz) Derive every index from the defining vectors and verify the shared corner convention.

<a id="section-low-level-routines"></a>

## Low-level routines

- [ ] <a id="linalg-get-blas-funcs"></a>[`scipy.linalg.get_blas_funcs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.get_blas_funcs.html#scipy.linalg.get_blas_funcs) Trace dtype selection, memory order, integer ABI and alias resolution through the selected wrapper. [Options](../interfaces/modes/linalg.md#linalg-get-blas-funcs-ilp64-false)
- [ ] <a id="linalg-get-lapack-funcs"></a>[`scipy.linalg.get_lapack_funcs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.get_lapack_funcs.html#scipy.linalg.get_lapack_funcs) Trace dtype selection, memory order, integer ABI and alias resolution through the selected wrapper. [Options](../interfaces/modes/linalg.md#linalg-get-lapack-funcs-ilp64-false)
- [ ] <a id="linalg-find-best-blas-type"></a>[`scipy.linalg.find_best_blas_type`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.linalg.find_best_blas_type.html#scipy.linalg.find_best_blas_type) Trace dtype selection, memory order, integer ABI and alias resolution through the selected wrapper.

<a id="section-re-exports-and-aliases"></a>

## Re-exports and aliases

- [ ] <a id="linalg-solve-lyapunov"></a>[`scipy.linalg.solve_lyapunov`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_solvers.py#L117) Alias of [`scipy.linalg.solve_continuous_lyapunov`](linalg.md#linalg-solve-continuous-lyapunov).
