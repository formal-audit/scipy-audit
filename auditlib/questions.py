"""Behavioral checks organized by SciPy namespace and callable."""

from __future__ import annotations

import inspect
from pathlib import Path

from .distributions import MULTIVARIATE


def _questions():
    result = {}
    for line in (
        Path(__file__).with_suffix(".txt").read_text(encoding="utf-8").splitlines()
    ):
        if not line:
            continue
        if line.startswith("["):
            module = line.strip("[]")
            prefix = "scipy." if module == "scipy" else f"scipy.{module}."
        else:
            names, prompt = line.split(" | ")
            for name in names.split():
                key = prefix + name
                if key in result or not prompt:
                    raise ValueError(key)
                result[key] = prompt
    return result


QUESTIONS = _questions()

GUIDE = {
    "main_namespace": "Start with import behavior in a clean interpreter. Separate lazy submodules from objects supplied directly by the top-level package.",
    "cluster": "Follow points from observations to group assignments. Compare partitions independently of numeric label order.",
    "cluster.hierarchy": "Keep condensed distances, original observations and linkage matrices separate. Check the interpretation of a cluster identifier at each merge.",
    "cluster.vq": "Use a small code book with ties, empty cells and a constant dimension. Trace which axis represents observations.",
    "constants": "Check dimensions, SI conversions and the source precision behind each value. The database checklist covers keys, aliases and warnings.",
    "datasets": "Check a cold cache, an intact local copy and a failed download. Verify array shape, dtype, provenance and cache selection.",
    "differentiate": "Use polynomials with known derivatives. Trace evaluation points, vectorization axes, error estimates, status and evaluation counts.",
    "fft": "Fix transform sign, lengths and normalization before comparing with a direct sum. Exercise real and complex storage, workers and backend selection.",
    "fftpack": "Check packed real coordinates, endpoint weights and normalization against the defining transform for the requested length.",
    "integrate": "Use known integrals and trajectories to check convergence. Verify the units of each tolerance, diagnostics and callback arguments.",
    "interpolate": "Check reproduction at nodes and continuity across knots separately from behavior outside the data domain.",
    "io": "Use small hand-built files and independent readers. Check byte order, dtype, shape, stream position and ownership on success and failure.",
    "io.matlab": "Check shape and class mappings for numeric, character, cell, struct and sparse data. Record MAT version and reader flags.",
    "linalg": "Record array shape, structure assumptions, batch axes, dtype and storage order. Compare residuals at the scale of the input.",
    "linalg.interpolative": "Check selected indices, rank and reconstruction quality under controlled sampling. Separate absolute and relative error criteria.",
    "linalg.blas": "Select the precision and real or complex family. Verify strides, storage, transpose flags and whether an overwrite actually shares memory.",
    "linalg.lapack": "Follow driver selection through workspace queries, factorization, pivot conventions and the returned status. Compare integer widths across builds.",
    "linalg.cython_blas": "Check the installed declaration, provider capsule, scalar return convention and strides. Verify the integer ABI before calling a pointer.",
    "linalg.cython_lapack": "Check the installed declaration and provider capsule against the selected ABI. Verify leading dimensions, workspaces and status pointers.",
    "ndimage": "Work on labeled coordinates with an asymmetric footprint. Distinguish border extension, origin, channel axes and output dtype.",
    "odr": "This deprecated interface requires a Fortran build. Trace the parameter and observation errors separately through model callbacks and fit diagnostics.",
    "optimize": "Check objective, derivative and constraint conventions. Recompute the stopping test using the returned point and inspect failure results.",
    "optimize.elementwise": "Check broadcasting and per-element active masks. Mix convergent and invalid brackets in a batch and compare with scalar calls.",
    "optimize.cython_optimize": "Trace the callback, user data and result structure through the re-exported Cython entry point. Check iteration limits and error codes.",
    "signal": "Track sample times, frequency units and normalization through each transformation. Include boundaries and a known impulse response.",
    "signal.windows": "Check zero, singleton, odd and even lengths. Distinguish tapers for filter design from periodic windows for spectral analysis.",
    "sparse": "Use a dense oracle on small shapes. Check explicit zeros, duplicate indices, index width and whether an operation preserves sparsity.",
    "sparse.spmatrix_api": "Check matrix multiplication, dimensionality and reduction shapes for matrix inputs. Compare the corresponding sparse array operations.",
    "sparse.linalg": "Verify the linear action before inspecting the solver. Compare true and reported residuals, convergence codes and preconditioner assumptions.",
    "sparse.csgraph": "Start with weighted, disconnected and directed graphs. Trace the representations of null edges, zero weights, infinities and predecessors.",
    "spatial": "Check coordinate axes, metrics and geometry on points with known distances. Distinguish exact degeneracy from numerical tolerance.",
    "spatial.distance": "Check metric-specific domains and parameters. Compare direct, condensed and rectangular evaluations on the same observations.",
    "spatial.transform": "Fix the coordinate frames, handedness, active or passive convention and composition order. Test both single and stacked transformations.",
    "special": "Choose a defining identity and an independent reference calculation. Inspect singularities, cuts, scaling, exceptional values and each numerical loop.",
    "special.cython_special": "Compare typed scalar specializations with the matching Python operation. Check each output pointer, complex branch and exception convention.",
    "stats": "Identify the sample unit, distributional assumptions, tail convention and result fields. Exercise ties, missing observations and vectorized samples.",
    "stats.contingency": "Write out the table and label its axes. Track retained margins, conditioning, zero cells and the orientation of comparisons.",
    "stats.distributions": "Check each import spelling against its primary object in `scipy.stats`. Follow the primary link for generator and frozen methods.",
    "stats.mstats": "Check masks before and after every operation. Compare with explicit deletion under the function’s pairing and axis rules.",
    "stats.qmc": "Record the construction, scrambling and continuation rules. Separate point set quality from accuracy of a particular integrand.",
    "stats._result_classes": "Construct each result through its producing function. Verify fields, tuple positions, follow-up methods and retained sample data.",
    "stats.sampling": "Check distribution callbacks, setup costs, support, stream ownership and the relation between a generator and the target law.",
}


def topic_intro(key):
    return GUIDE[key]


RANDOM_VARIABLE = {
    "pdf": "Check density normalization, scaling and values on and beyond the support.",
    "logpdf": "Compare with the density on the overlap and a direct log expression in the tails.",
    "pmf": "Sum over the support and probe points outside the admissible lattice.",
    "logpmf": "Check impossible outcomes and compare with a direct log probability.",
    "cdf": "Check monotonicity, support endpoints and inclusion of mass at the evaluation point.",
    "logcdf": "Compare in log space near the lower tail, including zero probability.",
    "sf": "Compare the upper tail with direct integration or summation and check strict inequalities.",
    "logsf": "Check tail accuracy when the ordinary survival probability underflows.",
    "ppf": "Check inverse probabilities at the endpoints. Use the generalized inverse inequality for jumps.",
    "isf": "Check upper-tail inversion, rounding at jumps and endpoint conventions.",
    "rvs": "Check sample and parameter shapes, the admissible support and reproducibility from a fixed stream.",
    "random_state": "Check ownership of a supplied generator and state advancement across calls.",
    "expect": "Compare unconditional and conditional expectations on a bounded interval. Check mass normalization.",
    "fit": "Evaluate the objective at the estimate and verify fixed parameters and support constraints.",
    "fit_loc_scale": "Check recovered location and scale against the first moments when they exist.",
    "stats": "Check selected moments, return order and undefined or divergent moments.",
    "moment": "Compare low orders against direct expectations and check the centering convention.",
    "var": "Compare with the second centered moment and check divergence at the existence boundary.",
    "std": "Compare with the square root of the variance and verify scaling.",
    "median": "Check the quantile convention at half probability, including ties or plateaus.",
    "mean": "Compare with a direct expectation and test parameters near moment boundaries.",
    "interval": "Check coverage and equal-tail probabilities, allowing for jumps at the limits.",
    "entropy": "Evaluate the expected negative log density or mass with the correct reference measure.",
    "support": "Trace parameter-dependent endpoints and the effects of location and scale.",
    "freeze": "Compare the bound methods with direct calls and inspect stored parameters.",
    "confidence_interval": "Check the confidence level, alternative and limiting bounds against the original test.",
}
SPARSE = {
    "sum_duplicates": "Compare dense values before and after consolidation. Inspect index order and canonical flags.",
    "eliminate_zeros": "Check the stored size and index pointers after removing explicit zeros.",
    "sort_indices": "Verify index order and corresponding data permutation in each segment.",
    "toarray": "Compare with coordinate accumulation. Test output order and any supplied buffer.",
    "todense": "Inspect container, dimensions and dtype after materialization.",
    "nnz": "Count stored positions including explicit zeros and duplicates.",
    "count_nonzero": "Compare with dense nonzero counts after duplicate cancellation.",
    "has_canonical_format": "Check whether sortedness and duplicate flags reflect structural edits.",
    "indices": "Check bounds, width and ordering against the compressed axis.",
    "indptr": "Check monotonicity, empty segments and terminal offset.",
    "__getitem__": "Compare scalar, slice, boolean and paired indices with a dense oracle and check return rank.",
    "__setitem__": "Check repeated indices, broadcast assignment and structural insertion.",
    "__matmul__": "Check contraction dimensions, dtype and output type against dense multiplication.",
    "__mul__": "Check whether the operands select entrywise or matrix multiplication.",
}
MULTI = {
    "multivariate_normal": "Check covariance rank, pseudo-determinant and density off the supporting subspace.",
    "multivariate_t": "Check degrees of freedom, shape rank and the limiting Gaussian law.",
    "matrix_normal": "Compare vectorization order and the implied Kronecker covariance.",
    "matrix_t": "Check row and column scale factors, degrees of freedom and matrix-shaped samples.",
    "dirichlet": "Check simplex normalization and the axis convention for density versus sampling.",
    "dirichlet_multinomial": "Sum admissible count probabilities and verify the fixed total in the moments.",
    "multinomial": "Check probability normalization, the count total and the singular covariance.",
    "multivariate_hypergeom": "Check sampling without replacement, category limits and total draws.",
    "wishart": "Check symmetry, positive definiteness, scale and the degrees-of-freedom threshold.",
    "invwishart": "Compare with the inverse of a Wishart draw under the corresponding scale convention.",
    "special_ortho_group": "Check orthogonality, determinant sign and invariance under rotations.",
    "ortho_group": "Check orthogonality, determinant signs and invariance under reflections.",
    "unitary_group": "Check the conjugate-transpose identity and phase invariance.",
    "random_correlation": "Check the prescribed spectrum, unit diagonal and positive semidefiniteness.",
    "normal_inverse_gamma": "Verify joint normalization and the conditional normal variance.",
    "random_table": "Check fixed margins, feasible cells and allocation probabilities.",
    "uniform_direction": "Check vector length, rotational symmetry and sample axes.",
    "vonmises_fisher": "Check the unit direction, concentration and angular concentration of samples.",
}


def object_intro(c, e):
    if e.kind == "distribution":
        obj = e.obj
        if e.leaf in MULTIVARIATE:
            sig = inspect.signature(obj.__call__)
            note = MULTI[e.leaf]
        else:
            sig = inspect.signature(obj._parse_args)
            note = "Check parameter domains, support endpoints and broadcast shape."
        return f"Bind parameters with `{e.symbol}{sig}`. {note} Compare the generator with the frozen object at the same parameters."
    if e.module == "scipy.sparse" and (
        e.leaf in {"sparray", "spmatrix"} or e.leaf.endswith(("_array", "_matrix"))
    ):
        return "Repeat applicable operations with an empty dimension, duplicate entries, explicit zeros and noncanonical storage. Check whether the returned object shares data or indices."
    if e.kind in {"class", "runner", "model", "exception"}:
        return QUESTIONS.get(e.symbol, "")
    return ""


def distribution_check(e):
    if e.leaf in MULTIVARIATE:
        return MULTI[e.leaf]
    shapes = getattr(e.obj, "shapes", "")
    args = ("Vary `" + shapes + "`. ") if shapes else ""
    if hasattr(e.obj, "pmf"):
        return args + "Check lattice support, total mass and inversion at jumps."
    return (
        args + "Check support, normalization and both tails after shifting and scaling."
    )


def question(c, e):
    if e.alias or not e.public or e.kind == "module" or "unresolved" in e.origins:
        return ""
    if e.symbol in QUESTIONS:
        return QUESTIONS[e.symbol]
    if e.owner:
        if e.kind == "instance":
            return (
                "Compare binding, stored arguments and random state with direct calls."
            )
        if e.module == "scipy.sparse":
            if e.leaf in (
                "tocoo",
                "tocsr",
                "tocsc",
                "todia",
                "todok",
                "tolil",
                "tobsr",
            ):
                return "Check values, format and copy behavior after conversion."
            return SPARSE.get(e.leaf, "")
        if e.module.startswith("scipy.stats"):
            return RANDOM_VARIABLE.get(e.leaf, "")
        return ""
    if e.kind == "distribution":
        return distribution_check(e)
    if e.module == "scipy.stats.mstats":
        return QUESTIONS["scipy.stats." + e.leaf]
    if (
        e.kind == "data"
        and e.module == "scipy.constants"
        and type(e.obj) in (int, float)
    ):
        return f"`{e.obj!r}`"
    if (
        e.kind
        in (
            "function",
            "class",
            "runner",
            "exception",
            "model",
            "multiufunc",
            "multimethod",
            "ufunc",
        )
        and "cimport" not in e.origins
    ):
        raise ValueError(f"No question for {e.symbol}")
    return ""
