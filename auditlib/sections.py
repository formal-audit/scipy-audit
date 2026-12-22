"""Section labels for separate reference tables sharing the same Sphinx heading."""

GROUPS = {
    "cluster.hierarchy": {
        "fcluster": "Flat clusters",
        "linkage": "Agglomerative clustering",
        "cophenet": "Hierarchy statistics",
        "dendrogram": "Dendrograms",
        "ClusterNode": "Tree representation",
        "is_valid_im": "Validation",
        "set_link_color_palette": "Plot settings",
        "DisjointSet": "Disjoint sets",
        "ClusterWarning": "Warnings",
    },
    "cluster.vq": {"whiten": "Vectors and code books", "ClusterError": "Exceptions"},
    "interpolate": {
        "make_interp_spline": "Interpolators",
        "PPoly": "Polynomial and spline classes",
        "LinearNDInterpolator": "Scattered data",
        "RegularGridInterpolator": "Regular grids",
        "NdPPoly": "Tensor products",
        "splrep": "Knot and coefficient tuples",
        "UnivariateSpline": "Spline objects",
        "RectBivariateSpline": "Grid and scattered data",
        "BivariateSpline": "Base class",
        "bisplrep": "Bivariate spline tuples",
    },
    "io.matlab": {
        "matfile_version": "File version",
        "MatlabObject": "MATLAB types and diagnostics",
        "loadmat": "Reading and writing",
    },
    "optimize": {
        "minimize": "Drivers",
        "NonlinearConstraint": "Constraints",
        "Bounds": "Variable bounds",
        "BFGS": "Hessian updates",
        "root_scalar": "Scalar roots",
        "fixed_point": "Fixed points",
        "milp": "Programming solvers",
        "linprog_verbose_callback": "Callbacks",
        "fmin": "Unconstrained methods",
        "fmin_l_bfgs_b": "Constrained methods",
        "fminbound": "Scalar methods",
        "fsolve": "Systems of equations",
        "newton_krylov": "Inexact Newton methods",
        "excitingmixing": "Jacobian approximations",
    },
    "signal": {
        "bilinear": "Filter transformations",
        "abcd_normalize": "Systems and representations",
    },
    "sparse.csgraph": {
        "connected_components": "Graph algorithms",
        "construct_dist_matrix": "Graph representations",
    },
    "sparse.linalg": {
        "spsolve": "Direct methods",
        "bicg": "Iterative methods",
        "lsqr": "Least squares",
        "eigs": "Eigenvalues",
        "svds": "Singular values",
        "splu": "LU factorizations",
    },
    "spatial.distance": {
        "pdist": "Distances and representations",
        "is_valid_dm": "Validation and size",
        "braycurtis": "Numeric vectors",
        "dice": "Boolean vectors",
    },
    "special": {
        "jv": "Orders and arguments",
        "lmbda": "Sequences",
        "erf": "Values and inverses",
        "erf_zeros": "Zeros",
        "legendre_p": "Values and derivatives",
        "lpmv": "Associated functions",
        "assoc_laguerre": "Polynomial values",
        "roots_legendre": "Quadrature nodes and weights",
        "legendre": "Polynomial objects",
        "pbdv": "Values and derivatives",
        "pbdv_seq": "Sequences",
        "mathieu_a": "Characteristic values",
        "mathieu_even_coef": "Series coefficients",
        "mathieu_cem": "Functions and derivatives",
        "pro_ang1": "Direct evaluation",
        "pro_ang1_cv": "Supplied characteristic values",
        "kelvin": "Values and derivatives",
        "ber_zeros": "Zeros",
    },
    "stats": {
        "alpha": "Families",
        "CensoredData": "Censored observations",
        "multivariate_normal": "Families",
        "Covariance": "Covariance models",
        "quantile": "Quantiles and frequencies",
        "binned_statistic": "Binned statistics",
        "ttest_1samp": "Single samples",
        "ttest_rel": "Paired samples",
        "linregress": "Association",
        "chi2_contingency": "Contingency tables",
        "ttest_ind_from_stats": "Sample comparisons",
        "f_oneway": "Group comparisons",
        "monte_carlo_test": "Tests and estimates",
        "MonteCarloMethod": "Resampling configurations",
    },
}

HEADINGS = {
    "Old API": "odeint and integrator objects",
    "Legacy functions": "Individual solver interfaces",
}


def subdivisions(chapter, headings, first):
    parts = tuple(HEADINGS.get(k, k) for k in headings)
    extra = GROUPS.get(chapter, {}).get(first)
    return parts + ((extra,) if extra and extra not in parts else ())
