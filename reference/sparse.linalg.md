# Sparse linear algebra (scipy.sparse.linalg)

[All topics](../README.md) · [`scipy.sparse`](sparse.md#sparse) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/sparse.linalg.html) · [Audit guide](../guide.md)

Verify the linear action before inspecting the solver. Compare true and reported residuals, convergence codes and preconditioner assumptions.

[Import paths](#section-import-paths) · [Abstract linear operators](#section-abstract-linear-operators) · [Matrix Operations](#section-matrix-operations) · [Matrix norms](#section-matrix-norms) · [Solving linear problems](#section-solving-linear-problems) · [Matrix factorizations](#section-matrix-factorizations) · [Sparse arrays with structure](#section-sparse-arrays-with-structure) · [Exceptions](#section-exceptions)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="sparse-linalg"></a>[`scipy.sparse.linalg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/sparse.linalg.html#module-scipy.sparse.linalg)

<a id="section-abstract-linear-operators"></a>

## Abstract linear operators

- [ ] <a id="sparse-linalg-linearoperator"></a>[`scipy.sparse.linalg.LinearOperator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.LinearOperator.html#scipy.sparse.linalg.LinearOperator) Compare matrix and vector actions, dtype inference and the adjoint inner product identity. [Members](../objects/sparse.linalg/LinearOperator.md) · [Array API](../interfaces/dispatch.md#sparse-linalg-linearoperator-array-api) · [Protocols](../interfaces/protocols.md#sparse-linalg-linearoperator-matvec) · [Forms](../interfaces/variants.md#sparse-linalg-linearoperator-matmat-callback)
- [ ] <a id="sparse-linalg-aslinearoperator"></a>[`scipy.sparse.linalg.aslinearoperator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.aslinearoperator.html#scipy.sparse.linalg.aslinearoperator) Compare matrix and vector actions, dtype inference and the adjoint inner product identity. [Array API](../interfaces/dispatch.md#sparse-linalg-aslinearoperator-array-api) · [Protocols](../interfaces/protocols.md#sparse-linalg-aslinearoperator-a-shape)

<a id="section-matrix-operations"></a>

## Matrix Operations

- [ ] <a id="sparse-linalg-inv"></a>[`scipy.sparse.linalg.inv`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.inv.html#scipy.sparse.linalg.inv) Check products in both orders on a small nonsingular input and inspect fill-in.
- [ ] <a id="sparse-linalg-expm"></a>[`scipy.sparse.linalg.expm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.expm.html#scipy.sparse.linalg.expm) Compare the action with a dense reference on diagonal and nonnormal matrices. Vary the right-hand sides.
- [ ] <a id="sparse-linalg-expm-multiply"></a>[`scipy.sparse.linalg.expm_multiply`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.expm_multiply.html#scipy.sparse.linalg.expm_multiply) Compare the action with a dense reference on diagonal and nonnormal matrices. Vary the right-hand sides. [Forms](../interfaces/variants.md#sparse-linalg-expm-multiply-a-callback)
- [ ] <a id="sparse-linalg-funm-multiply-krylov"></a>[`scipy.sparse.linalg.funm_multiply_krylov`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.funm_multiply_krylov.html#scipy.sparse.linalg.funm_multiply_krylov) Compare the action with a dense reference on diagonal and nonnormal matrices. Vary the right-hand sides. [Options](../interfaces/modes/sparse.md#sparse-linalg-funm-multiply-krylov-assume-a-gen) · [Forms](../interfaces/variants.md#sparse-linalg-funm-multiply-krylov-a-callback)
- [ ] <a id="sparse-linalg-matrix-power"></a>[`scipy.sparse.linalg.matrix_power`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.matrix_power.html#scipy.sparse.linalg.matrix_power) Compare integer powers with repeated products and check the zero exponent and shape rules.

<a id="section-matrix-norms"></a>

## Matrix norms

- [ ] <a id="sparse-linalg-norm"></a>[`scipy.sparse.linalg.norm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.norm.html#scipy.sparse.linalg.norm) Compare with exact dense norms on small shapes. Check the estimate direction and any witness vectors. [Options](../interfaces/modes/sparse.md#sparse-linalg-norm-axis-none)
- [ ] <a id="sparse-linalg-onenormest"></a>[`scipy.sparse.linalg.onenormest`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.onenormest.html#scipy.sparse.linalg.onenormest) Compare with exact dense norms on small shapes. Check the estimate direction and any witness vectors. [Results](../interfaces/results/sparse.md#sparse-linalg-onenormest-result-0) · [Forms](../interfaces/variants.md#sparse-linalg-onenormest-a-callback)

<a id="section-solving-linear-problems"></a>

## Solving linear problems

### Direct methods

- [ ] <a id="sparse-linalg-spsolve"></a>[`scipy.sparse.linalg.spsolve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.spsolve.html#scipy.sparse.linalg.spsolve) Substitute each solution in the original system, including permuted, multiple and repeated right-hand sides. [Options](../interfaces/modes/sparse.md#sparse-linalg-spsolve-permc-spec-colamd)
- [ ] <a id="sparse-linalg-spsolve-triangular"></a>[`scipy.sparse.linalg.spsolve_triangular`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.spsolve_triangular.html#scipy.sparse.linalg.spsolve_triangular) Substitute each solution in the original system, including permuted, multiple and repeated right-hand sides.
- [ ] <a id="sparse-linalg-is-sptriangular"></a>[`scipy.sparse.linalg.is_sptriangular`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.is_sptriangular.html#scipy.sparse.linalg.is_sptriangular) Inspect occupied diagonals and vary explicit zeros, ordering and sparse format.
- [ ] <a id="sparse-linalg-spbandwidth"></a>[`scipy.sparse.linalg.spbandwidth`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.spbandwidth.html#scipy.sparse.linalg.spbandwidth) Inspect occupied diagonals and vary explicit zeros, ordering and sparse format.
- [ ] <a id="sparse-linalg-factorized"></a>[`scipy.sparse.linalg.factorized`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.factorized.html#scipy.sparse.linalg.factorized) Substitute each solution in the original system, including permuted, multiple and repeated right-hand sides.
- [ ] <a id="sparse-linalg-matrixrankwarning"></a>[`scipy.sparse.linalg.MatrixRankWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.MatrixRankWarning.html#scipy.sparse.linalg.MatrixRankWarning) Trace singular input through the selected solver. Check warning class and returned values. [Members](../objects/sparse.linalg/MatrixRankWarning.md)
- [ ] <a id="sparse-linalg-use-solver"></a>[`scipy.sparse.linalg.use_solver`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.use_solver.html#scipy.sparse.linalg.use_solver) Verify backend selection, index restrictions and the effect on subsequent solves. [Inputs](../interfaces/inputs.md#sparse-linalg-use-solver-useumfpack)

### Iterative methods

- [ ] <a id="sparse-linalg-bicg"></a>[`scipy.sparse.linalg.bicg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.bicg.html#scipy.sparse.linalg.bicg) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-bicg-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-bicg-a-callback)
- [ ] <a id="sparse-linalg-bicgstab"></a>[`scipy.sparse.linalg.bicgstab`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.bicgstab.html#scipy.sparse.linalg.bicgstab) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-bicgstab-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-bicgstab-a-callback)
- [ ] <a id="sparse-linalg-cg"></a>[`scipy.sparse.linalg.cg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.cg.html#scipy.sparse.linalg.cg) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-cg-array-api) · [Results](../interfaces/results/sparse.md#sparse-linalg-cg-result-0) · [Forms](../interfaces/variants.md#sparse-linalg-cg-a-callback)
- [ ] <a id="sparse-linalg-cgs"></a>[`scipy.sparse.linalg.cgs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.cgs.html#scipy.sparse.linalg.cgs) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-cgs-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-cgs-a-callback)
- [ ] <a id="sparse-linalg-gmres"></a>[`scipy.sparse.linalg.gmres`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.gmres.html#scipy.sparse.linalg.gmres) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-gmres-array-api) · [Options](../interfaces/modes/sparse.md#sparse-linalg-gmres-callback-type-legacy) · [Forms](../interfaces/variants.md#sparse-linalg-gmres-a-callback)
- [ ] <a id="sparse-linalg-lgmres"></a>[`scipy.sparse.linalg.lgmres`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.lgmres.html#scipy.sparse.linalg.lgmres) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-lgmres-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-lgmres-a-callback)
- [ ] <a id="sparse-linalg-minres"></a>[`scipy.sparse.linalg.minres`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.minres.html#scipy.sparse.linalg.minres) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-minres-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-minres-a-callback)
- [ ] <a id="sparse-linalg-qmr"></a>[`scipy.sparse.linalg.qmr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.qmr.html#scipy.sparse.linalg.qmr) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-qmr-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-qmr-a-callback)
- [ ] <a id="sparse-linalg-gcrotmk"></a>[`scipy.sparse.linalg.gcrotmk`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.gcrotmk.html#scipy.sparse.linalg.gcrotmk) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-gcrotmk-array-api) · [Options](../interfaces/modes/sparse.md#sparse-linalg-gcrotmk-truncate-oldest) · [Forms](../interfaces/variants.md#sparse-linalg-gcrotmk-a-callback)
- [ ] <a id="sparse-linalg-tfqmr"></a>[`scipy.sparse.linalg.tfqmr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.tfqmr.html#scipy.sparse.linalg.tfqmr) Compare the true residual with the stopping rule. Check matrix assumptions, preconditioner, callbacks and breakdown codes. [Array API](../interfaces/dispatch.md#sparse-linalg-tfqmr-array-api) · [Forms](../interfaces/variants.md#sparse-linalg-tfqmr-a-callback)

### Least squares

- [ ] <a id="sparse-linalg-lsqr"></a>[`scipy.sparse.linalg.lsqr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.lsqr.html#scipy.sparse.linalg.lsqr) Check residual and normal-equation norms for inconsistent and damped systems. Match termination codes to the estimates. [Results](../interfaces/results/sparse.md#sparse-linalg-lsqr-result-0) · [Forms](../interfaces/variants.md#sparse-linalg-lsqr-a-callback)
- [ ] <a id="sparse-linalg-lsmr"></a>[`scipy.sparse.linalg.lsmr`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.lsmr.html#scipy.sparse.linalg.lsmr) Check residual and normal-equation norms for inconsistent and damped systems. Match termination codes to the estimates. [Results](../interfaces/results/sparse.md#sparse-linalg-lsmr-result-0) · [Forms](../interfaces/variants.md#sparse-linalg-lsmr-a-callback)

<a id="section-matrix-factorizations"></a>

## Matrix factorizations

### Eigenvalues

- [ ] <a id="sparse-linalg-eigs"></a>[`scipy.sparse.linalg.eigs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.eigs.html#scipy.sparse.linalg.eigs) Verify eigenpair residuals and normalization in the appropriate inner product. Test clustered spectra and selection rules. [Options](../interfaces/modes/sparse.md#sparse-linalg-eigs-oppart-i) · [Forms](../interfaces/variants.md#sparse-linalg-eigs-a-callback)
- [ ] <a id="sparse-linalg-eigsh"></a>[`scipy.sparse.linalg.eigsh`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.eigsh.html#scipy.sparse.linalg.eigsh) Verify eigenpair residuals and normalization in the appropriate inner product. Test clustered spectra and selection rules. [Options](../interfaces/modes/sparse.md#sparse-linalg-eigsh-mode-buckling) · [Results](../interfaces/results/sparse.md#sparse-linalg-eigsh-result-0) · [Forms](../interfaces/variants.md#sparse-linalg-eigsh-a-callback)
- [ ] <a id="sparse-linalg-lobpcg"></a>[`scipy.sparse.linalg.lobpcg`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.lobpcg.html#scipy.sparse.linalg.lobpcg) Verify eigenpair residuals and normalization in the appropriate inner product. Test clustered spectra and selection rules. [Forms](../interfaces/variants.md#sparse-linalg-lobpcg-a-callback)

### Singular values

- [ ] <a id="sparse-linalg-svds"></a>[`scipy.sparse.linalg.svds`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.svds.html#scipy.sparse.linalg.svds) Check both singular vector equations and orthogonality. Compare subspaces for repeated values. [Options](../interfaces/modes/sparse.md#sparse-linalg-svds-return-singular-vectors-false) · [Results](../interfaces/results/sparse.md#sparse-linalg-svds-result-0) · [Methods](../interfaces/solvers.md#sparse-linalg-svds-solver-arpack) · [Forms](../interfaces/variants.md#sparse-linalg-svds-a-callback)

### LU factorizations

- [ ] <a id="sparse-linalg-splu"></a>[`scipy.sparse.linalg.splu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.splu.html#scipy.sparse.linalg.splu) Reconstruct the permuted factors and check solves, transposes, drop rules and singularity handling. [Options](../interfaces/modes/sparse.md#sparse-linalg-splu-permc-spec-colamd)
- [ ] <a id="sparse-linalg-spilu"></a>[`scipy.sparse.linalg.spilu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.spilu.html#scipy.sparse.linalg.spilu) Reconstruct the permuted factors and check solves, transposes, drop rules and singularity handling. [Options](../interfaces/modes/sparse.md#sparse-linalg-spilu-permc-spec-colamd)
- [ ] <a id="sparse-linalg-superlu"></a>[`scipy.sparse.linalg.SuperLU`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.SuperLU.html#scipy.sparse.linalg.SuperLU) Reconstruct the permuted factors and check solves, transposes, drop rules and singularity handling. [Members](../objects/sparse.linalg/SuperLU.md)

<a id="section-sparse-arrays-with-structure"></a>

## Sparse arrays with structure

- [ ] <a id="sparse-linalg-laplaciannd"></a>[`scipy.sparse.linalg.LaplacianNd`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.LaplacianNd.html#scipy.sparse.linalg.LaplacianNd) Compare interior and boundary rows with the grid stencil and verify the known constant modes. [Members](../objects/sparse.linalg/LaplacianNd.md) · [Options](../interfaces/modes/sparse.md#sparse-linalg-laplaciannd-boundary-conditions-dirichlet)

<a id="section-exceptions"></a>

## Exceptions

- [ ] <a id="sparse-linalg-arpacknoconvergence"></a>[`scipy.sparse.linalg.ArpackNoConvergence`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.ArpackNoConvergence.html#scipy.sparse.linalg.ArpackNoConvergence) Match the driver status to the exception and verify any converged eigenpairs it carries. [Members](../objects/sparse.linalg/ArpackNoConvergence.md)
- [ ] <a id="sparse-linalg-arpackerror"></a>[`scipy.sparse.linalg.ArpackError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.sparse.linalg.ArpackError.html#scipy.sparse.linalg.ArpackError) Match the driver status to the exception and verify any converged eigenpairs it carries. [Members](../objects/sparse.linalg/ArpackError.md)
