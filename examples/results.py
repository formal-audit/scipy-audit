"""Small deterministic calls illustrating named fields, positions and result methods."""

from __future__ import annotations

from typing import ClassVar

import numpy as np
import scipy as sp
from scipy import stats as st


def statistics():
    x = np.array(
        [
            0.7,
            3.0,
            2.1,
            4.3,
            6.2,
            7.1,
            5.2,
            3.8,
            9.1,
            2.8,
            6.4,
            5.9,
            8.3,
            9.6,
            2.7,
            4.7,
            5.7,
            6.5,
            8.1,
            7.2,
        ]
    )
    y = np.array(
        [
            3.0,
            5.3,
            2.0,
            7.2,
            3.1,
            5.1,
            1.8,
            4.7,
            1.0,
            8.0,
            3.3,
            6.1,
            7.4,
            4.9,
            6.3,
            5.3,
            2.3,
            5.2,
            6.9,
            9.8,
        ]
    )
    z = np.roll(x, 3)
    frozen = st.norm(5, 2)
    tab = np.array([[5, 8], [2, 9]])
    rng = np.random.default_rng(1234)
    basic = {
        "describe": (x,),
        "mode": (x,),
        "skewtest": (x,),
        "kurtosistest": (x,),
        "normaltest": (x,),
        "jarque_bera": (x,),
        "f_oneway": (x, y),
        "alexandergovern": (x, y),
        "kruskal": (x, y),
        "friedmanchisquare": (x, y, z),
        "brunnermunzel": (x, y),
        "chatterjeexi": (x, y),
        "spearmanr": (x, y),
        "pointbiserialr": (x > 5, y),
        "kendalltau": (x, y),
        "weightedtau": (x, y),
        "linregress": (x, y),
        "ttest_1samp": (x, 4.0),
        "ttest_ind": (x, y),
        "ttest_rel": (x, y),
        "ttest_ind_from_stats": (5.0, 2.0, 10, 4.0, 2.0, 12),
        "ks_1samp": (x, frozen.cdf),
        "ks_2samp": (x, y),
        "kstest": (x, frozen.cdf),
        "ranksums": (x, y),
        "mannwhitneyu": (x, y),
        "wilcoxon": (x, y),
        "shapiro": (x,),
        "anderson": (x,),
        "anderson_ksamp": ([x, y],),
        "ansari": (x, y),
        "bartlett": (x, y),
        "fligner": (x, y),
        "levene": (x, y),
        "median_test": (x, y),
        "mood": (x, y),
        "siegelslopes": (x, y),
        "theilslopes": (x, y),
        "epps_singleton_2samp": (x, y),
        "cramervonmises": (x, frozen.cdf),
        "cramervonmises_2samp": (x, y),
        "barnard_exact": (tab,),
        "boschloo_exact": (tab,),
        "somersd": (x, y),
        "page_trend_test": (np.stack((x, y, z), axis=-1),),
        "fisher_exact": (tab,),
        "power_divergence": ([1, 2, 3],),
        "chisquare": ([1, 2, 3],),
        "combine_pvalues": ([0.1, 0.3, 0.5],),
        "quantile_test": (x,),
        "sigmaclip": (x,),
        "cumfreq": (x,),
        "relfreq": (x,),
        "bayes_mvs": (x,),
        "directional_stats": (np.column_stack((x, y)),),
        "spearmanrho": (x, y),
        "bws_test": (x[:4], y[:5]),
        "chi2_contingency": (tab,),
        "binned_statistic": (x, y),
        "binned_statistic_2d": (x, y, z),
        "binned_statistic_dd": (np.stack([x, y], axis=1), z),
        "logrank": (x, y),
        "ecdf": (x,),
        "binomtest": (5, 12),
        "tukey_hsd": (x, y, z),
        "contingency.crosstab": (x > 5, y > 5),
        "contingency.chi2_contingency": (tab,),
        "contingency.odds_ratio": (tab,),
        "contingency.relative_risk": (3, 9, 1, 11),
    }
    for name, args in basic.items():
        obj = st
        for leaf in name.split("."):
            obj = getattr(obj, leaf)
        yield "stats." + name, "default", obj(*args)
    yield "stats.anderson", "interpolate", st.anderson(x, method="interpolate")
    yield "stats.mannwhitneyu", "asymptotic", st.mannwhitneyu(x, y, method="asymptotic")
    yield "stats.wilcoxon", "asymptotic", st.wilcoxon(x, y, method="asymptotic")
    for name in ("pearsonr", "ttest_ind", "ttest_rel"):
        res = getattr(st, name)(x, y)
        if name == "pearsonr":
            yield "stats.pearsonr", "default", res
        yield "stats." + name, "confidence_interval()", res.confidence_interval()
    yield "stats.binomtest", "proportion_ci()", st.binomtest(5, 12).proportion_ci()
    yield "stats.ttest_ind", "unequal variances", st.ttest_ind(x, y, equal_var=False)
    yield (
        "stats.ecdf",
        "cdf.confidence_interval()",
        st.ecdf(x).cdf.confidence_interval(),
    )
    yield "stats.dunnett", "control", st.dunnett(y, z, control=x, rng=42)
    yield "stats.bootstrap", "mean", st.bootstrap((x,), np.mean, n_resamples=49, rng=42)
    yield (
        "stats.permutation_test",
        "independent",
        st.permutation_test(
            (x, y), lambda a, b: np.mean(a) - np.mean(b), n_resamples=29, rng=42
        ),
    )
    yield (
        "stats.monte_carlo_test",
        "mean",
        st.monte_carlo_test(x, rng.normal, np.mean, n_resamples=31),
    )
    yield (
        "stats.power",
        "one sample",
        st.power(
            lambda sample: st.ttest_1samp(sample, 0).pvalue,
            rng.normal,
            10,
            vectorized=False,
            n_resamples=11,
        ),
    )
    yield (
        "stats.multiscale_graphcorr",
        "matrix inputs",
        st.multiscale_graphcorr(x[:, None], y[:, None], reps=8, random_state=42),
    )
    yield "stats.fit", "normal", st.fit(st.norm, x)
    yield (
        "stats.goodness_of_fit",
        "normal",
        st.goodness_of_fit(st.norm, x, n_mc_samples=15, rng=42),
    )
    result = st.sobol_indices(
        func=lambda u: u[0] + u[1], n=32, dists=[st.norm(), st.uniform()], rng=42
    )
    yield "stats.sobol_indices", "additive function", result
    yield "stats.sobol_indices", "bootstrap()", result.bootstrap(n_resamples=29)
    m = st.mstats
    mx = np.ma.asarray(x)
    for name, args in {
        "describe": (mx,),
        "chisquare": (mx,),
        "mode": (mx,),
        "brunnermunzel": (mx, y),
        "f_oneway": (mx, y),
        "friedmanchisquare": (mx, y, z),
        "kruskal": (mx, y),
        "kurtosistest": (mx,),
        "skewtest": (mx,),
        "normaltest": (mx,),
        "mannwhitneyu": (mx, y),
        "pointbiserialr": (x > 5, y),
        "sen_seasonal_slopes": (np.column_stack((mx, y)),),
        "ttest_1samp": (mx, 4.0),
        "ttest_ind": (mx, y),
        "ttest_rel": (mx, y),
        "linregress": (mx, y),
        "pearsonr": (mx, y),
        "spearmanr": (mx, y),
        "kendalltau": (mx, y),
        "theilslopes": (mx, y),
        "siegelslopes": (mx, y),
    }.items():
        yield "stats.mstats." + name, "masked input", getattr(m, name)(*args)


def optimization():
    from scipy import optimize as opt
    from scipy.optimize import elementwise as el

    def objective(x):
        return np.dot(x, x)

    def gradient(x):
        return 2 * x

    def hessian(x):
        return 2 * np.eye(len(x))

    def roots(x):
        return x**2 - 2

    start = np.array([1.0, -0.5])
    limits = [(-3.0, 3.0)] * 2
    for method in (
        "Nelder-Mead",
        "Powell",
        "CG",
        "BFGS",
        "Newton-CG",
        "L-BFGS-B",
        "TNC",
        "COBYLA",
        "COBYQA",
        "SLSQP",
        "trust-constr",
        "dogleg",
        "trust-ncg",
        "trust-exact",
        "trust-krylov",
    ):
        kw = {}
        if method not in ("Nelder-Mead", "Powell", "COBYLA", "COBYQA"):
            kw["jac"] = gradient
        if method.startswith("trust") or method in ("Newton-CG", "dogleg"):
            kw["hess"] = hessian
        yield (
            "optimize.minimize",
            method,
            opt.minimize(objective, start, method=method, **kw),
        )
    for method in ("brent", "bounded", "golden"):
        kw = {"bounds": (-1, 1)} if method == "bounded" else {}
        yield (
            "optimize.minimize_scalar",
            method,
            opt.minimize_scalar(lambda t: (t - 0.25) ** 2, method=method, **kw),
        )
    for method in (
        "hybr",
        "lm",
        "broyden1",
        "broyden2",
        "anderson",
        "linearmixing",
        "diagbroyden",
        "excitingmixing",
        "krylov",
        "df-sane",
    ):
        yield (
            "optimize.root",
            method,
            opt.root(lambda arr: np.array([2.0, 3.0]) - arr, start, method=method),
        )
    for method in (
        "bisect",
        "brentq",
        "brenth",
        "ridder",
        "toms748",
        "secant",
        "newton",
        "halley",
    ):
        kw = {"bracket": (0.0, 2.0)}
        if method in ("secant", "newton", "halley"):
            kw = {"x0": 1.5}
        if method == "secant":
            kw["x1"] = 1.0
        if method in ("newton", "halley"):
            kw["fprime"] = lambda x: 2 * x
        if method == "halley":
            kw["fprime2"] = lambda x: 2.0
        yield (
            "optimize.root_scalar",
            method,
            opt.root_scalar(roots, method=method, **kw),
        )
    for name in ("bisect", "brentq", "brenth", "ridder", "toms748"):
        yield (
            "optimize." + name,
            "full_output",
            getattr(opt, name)(roots, 0.0, 2.0, full_output=True),
        )
    yield "optimize.newton", "full_output", opt.newton(roots, 1.0, full_output=True)
    yield (
        "optimize.newton",
        "array full_output",
        opt.newton(roots, np.array([1.0, 2.0]), full_output=True),
    )
    yield (
        "optimize.curve_fit",
        "full_output",
        opt.curve_fit(
            lambda x, a, b: a * x + b,
            np.arange(4.0),
            [1.0, 2.0, 3.0, 4.0],
            full_output=True,
        ),
    )
    yield "optimize.fsolve", "full_output", opt.fsolve(roots, [1.0], full_output=True)
    yield (
        "optimize.fsolve",
        "Jacobian",
        opt.fsolve(roots, [1.0], fprime=lambda x: np.diag(2 * x), full_output=True),
    )
    yield "optimize.leastsq", "full_output", opt.leastsq(roots, [1.0], full_output=True)
    for method in ("trf", "dogbox", "lm"):
        yield (
            "optimize.least_squares",
            method,
            opt.least_squares(roots, [1.0], method=method),
        )
    for method in ("trf", "bvls"):
        yield (
            "optimize.lsq_linear",
            method,
            opt.lsq_linear(np.eye(2), [2.0, -3.0], bounds=(0.0, 1.0), method=method),
        )
    yield (
        "optimize.isotonic_regression",
        "increasing",
        opt.isotonic_regression([3.0, 2.0, 4.0]),
    )
    cost = np.array([1.0, 2.0])
    for method in (
        "highs",
        "highs-ds",
        "highs-ipm",
        "interior-point",
        "simplex",
        "revised simplex",
    ):
        yield (
            "optimize.linprog",
            method,
            opt.linprog(cost, A_ub=[[-1.0, -1.0]], b_ub=[-1.0], method=method),
        )
    yield "optimize.milp", "integrality", opt.milp(cost, integrality=[1, 1])
    for method in ("faq", "2opt"):
        yield (
            "optimize.quadratic_assignment",
            method,
            opt.quadratic_assignment(
                np.eye(3),
                np.eye(3),
                method=method,
                options={"rng": np.random.default_rng(12)},
            ),
        )
    yield "optimize.nnls", "nonnegative", opt.nnls(np.eye(2), start)
    yield (
        "optimize.linear_sum_assignment",
        "square",
        opt.linear_sum_assignment(np.eye(3)),
    )
    yield (
        "optimize.basinhopping",
        "seeded",
        opt.basinhopping(objective, start, niter=2, rng=123),
    )
    yield (
        "optimize.differential_evolution",
        "seeded",
        opt.differential_evolution(objective, limits, rng=11, maxiter=4, popsize=4),
    )
    yield "optimize.direct", "bounded", opt.direct(objective, limits, maxiter=5)
    yield (
        "optimize.dual_annealing",
        "seeded",
        opt.dual_annealing(objective, limits, maxiter=2, rng=12),
    )
    yield "optimize.shgo", "simplicial", opt.shgo(objective, limits, n=16)
    yield (
        "optimize.fmin_l_bfgs_b",
        "gradient",
        opt.fmin_l_bfgs_b(objective, start, fprime=gradient),
    )
    yield (
        "optimize.elementwise.bracket_root",
        "monotone",
        el.bracket_root(lambda x: x - 2, 0.0),
    )
    yield (
        "optimize.elementwise.bracket_minimum",
        "quadratic",
        el.bracket_minimum(lambda x: x**2, 1.0),
    )
    yield "optimize.elementwise.find_root", "bracket", el.find_root(roots, (1.0, 2.0))
    yield (
        "optimize.elementwise.find_minimum",
        "bracket",
        el.find_minimum(lambda x: x * x, (-1.0, 0.0, 1.0)),
    )


def calculus():
    from scipy import odr

    t = np.arange(6, dtype=float)
    y = 2 * t + 1 + np.array([0.0, 0.02, -0.01, 0.01, 0.0, -0.01])

    def line(p, x):
        return p[0] * x + p[1]

    model = odr.Model(line)
    fit = odr.ODR(odr.Data(t, y), model, beta0=[1.0, 0.0])
    yield "odr.ODR.run", "linear", fit.run()
    yield "odr.odr", "full output", odr.odr(line, [1.0, 0.0], y, t, full_output=1)
    from scipy import differentiate as diff
    from scipy import integrate as it

    for solver in (it.RK23, it.RK45, it.DOP853, it.Radau, it.BDF, it.LSODA):
        stepper = solver(lambda t, y: -y, 0.0, [1.0], 1.0)
        stepper.step()
        yield (
            "integrate." + solver.__name__ + ".dense_output",
            "decay",
            stepper.dense_output(),
        )
    x = np.linspace(0, 1, 10)
    yield "differentiate.derivative", "scalar", diff.derivative(np.sin, 1.0)
    yield (
        "differentiate.jacobian",
        "vector",
        diff.jacobian(lambda v: v**2, np.array([1.0, 2.0])),
    )
    yield (
        "differentiate.hessian",
        "quadratic",
        diff.hessian(lambda v: np.sum(v * v, axis=0), np.array([1.0, 2.0])),
    )
    yield "integrate.quad", "full_output", it.quad(np.sin, 0.0, 1.0, full_output=True)
    yield (
        "integrate.quad",
        "subdivision limit",
        it.quad(np.sin, 0.0, 1.0, limit=1, full_output=True),
    )
    yield (
        "integrate.quad",
        "cycle limit",
        it.quad(
            lambda x: 1 / (1 + x * x),
            0.0,
            np.inf,
            weight="cos",
            wvar=1.0,
            limlst=3,
            full_output=True,
        ),
    )
    yield (
        "integrate.quad",
        "breakpoint",
        it.quad(np.sin, 0.0, 1.0, points=[0.5], full_output=True),
    )
    yield (
        "integrate.quad",
        "finite cosine",
        it.quad(np.exp, 0.0, 1.0, weight="cos", wvar=2.0, full_output=True),
    )
    yield (
        "integrate.quad",
        "infinite sine",
        it.quad(
            lambda x: np.exp(-x), 0.0, np.inf, weight="sin", wvar=1.0, full_output=True
        ),
    )
    yield (
        "integrate.quad",
        "complex",
        it.quad(lambda t: np.exp(1j * t), 0, 1, complex_func=True, full_output=True),
    )
    yield (
        "integrate.quad_vec",
        "full_output",
        it.quad_vec(lambda t: np.array([t, t * t]), 0.0, 1.0, full_output=True),
    )
    yield (
        "integrate.nquad",
        "full_output",
        it.nquad(lambda a, b: a + b, [(0.0, 1.0), (0.0, 1.0)], full_output=True),
    )
    yield "integrate.tanhsinh", "finite", it.tanhsinh(np.sin, 0.0, 1.0)
    yield "integrate.nsum", "finite", it.nsum(lambda t: 1 / t, 1.0, 12.0)
    yield (
        "integrate.cubature",
        "rectangle",
        it.cubature(lambda u: np.sum(u * u, axis=-1), [0.0, 0.0], [1.0, 1.0]),
    )
    yield (
        "integrate.qmc_quad",
        "finite",
        it.qmc_quad(
            lambda t: np.sum(t * t, axis=0),
            [0.0, 0.0],
            [1.0, 1.0],
            n_points=32,
            qrng=st.qmc.Halton(2, rng=12),
        ),
    )
    for method in ("RK23", "RK45", "DOP853", "BDF", "Radau", "LSODA"):
        yield (
            "integrate.solve_ivp",
            method,
            it.solve_ivp(
                lambda t, y: -y,
                (0.0, 1.0),
                [1.0],
                method=method,
                dense_output=True,
                events=lambda t, y: y[0] - 0.5,
            ),
        )
    yield (
        "integrate.odeint",
        "full_output",
        it.odeint(lambda y, t: -y, 1.0, x, full_output=True),
    )
    yield (
        "integrate.solve_bvp",
        "constant",
        it.solve_bvp(
            lambda x, y: np.zeros_like(y),
            lambda first, last: first - 1,
            x,
            np.ones((1, len(x))),
        ),
    )


def matrices():
    from scipy import linalg as la
    from scipy import sparse
    from scipy.sparse import csgraph as graph
    from scipy.sparse import linalg as sla

    a = np.array([[5.0, 1.0], [1.0, 4.0]])
    b = np.array([1.0, 3.0])
    yield "linalg.lu_factor", "pivot", la.lu_factor(a)
    yield "linalg.lu", "default", la.lu(a)
    yield "linalg.cho_factor", "upper", la.cho_factor(a)
    yield (
        "linalg.lstsq",
        "overdetermined",
        la.lstsq(np.vstack([a, [0.0, 1.0]]), [1.0, 3.0, 4.0]),
    )
    yield "linalg.eig", "left and right", la.eig(a, left=True, right=True)
    yield "linalg.eigh", "Hermitian", la.eigh(a)
    yield "linalg.qr", "pivoting", la.qr(a, pivoting=True)
    yield "linalg.qz", "real", la.qz(a, np.eye(2))
    yield "linalg.ordqz", "sorting", la.ordqz(a, np.eye(2))
    yield "linalg.polar", "unitary factor", la.polar(a)
    yield "linalg.svd", "full matrices", la.svd(a)
    yield "linalg.schur", "sorting", la.schur(a, sort="rhp")
    yield "linalg.lapack.dgesv", "real", la.lapack.dgesv(a, b[:, None])
    yield (
        "linalg.lapack.zgesv",
        "complex",
        la.lapack.zgesv(a.astype(complex), b[:, None].astype(complex)),
    )
    yield "linalg.blas.drotg", "real", la.blas.drotg(3.0, 4.0)
    yield "linalg.blas.zrotg", "complex", la.blas.zrotg(3.0 + 1j, 4.0 - 2j)
    g = sparse.csr_array([[0, 3, 1], [0, 0, 4], [1, 0, 0]], dtype=np.int32)
    c = sparse.csc_array(a)
    for method in ("dinic", "edmonds_karp"):
        yield (
            "sparse.csgraph.maximum_flow",
            method,
            graph.maximum_flow(g, 0, 2, method=method),
        )
    for name in (
        "shortest_path",
        "bellman_ford",
        "floyd_warshall",
        "johnson",
        "dijkstra",
    ):
        yield (
            "sparse.csgraph." + name,
            "predecessors",
            getattr(graph, name)(g, return_predecessors=True),
        )
    yield (
        "sparse.csgraph.yen",
        "predecessors",
        graph.yen(g, 0, 2, 2, return_predecessors=True),
    )
    yield (
        "sparse.csgraph.dijkstra",
        "minimum distance",
        graph.dijkstra(g, indices=[0, 1], min_only=True, return_predecessors=True),
    )
    yield "sparse.csgraph.connected_components", "labels", graph.connected_components(g)
    yield (
        "sparse.csgraph.laplacian",
        "linear operator",
        graph.laplacian(g, return_diag=True, form="lo"),
    )
    yield "sparse.linalg.splu", "CSC", sla.splu(c)
    yield "sparse.linalg.spilu", "CSC", sla.spilu(c)
    yield "sparse.linalg.cg", "positive definite", sla.cg(c, b)
    yield "sparse.linalg.lsqr", "variance", sla.lsqr(c, b, calc_var=True)
    yield "sparse.linalg.lsmr", "default", sla.lsmr(c, b)
    yield "sparse.linalg.eigsh", "symmetric", sla.eigsh(c, k=1, v0=np.ones(2))
    for method in ("arpack", "lobpcg", "propack"):
        matrix = sparse.diags_array(np.arange(1.0, 12.0))
        yield (
            "sparse.linalg.svds",
            method,
            sla.svds(matrix, k=1, solver=method, rng=123, maxiter=60),
        )
    yield (
        "sparse.linalg.onenormest",
        "witnesses",
        sla.onenormest(c, t=1, compute_v=True, compute_w=True),
    )
    yield "sparse.find", "indices and values", sparse.find(c)


def geometry():
    from scipy import cluster, signal, spatial
    from scipy import interpolate as ip
    from scipy import ndimage as nd
    from scipy.spatial.transform import Rotation

    yield (
        "signal.whittaker_henderson",
        "fixed penalty",
        signal.whittaker_henderson(np.arange(12.0), lamb=1.0),
    )

    p = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.4, 0.3]])
    v = np.arange(len(p), dtype=float)
    h = cluster.hierarchy
    tree = h.linkage(p)
    yield "cluster.hierarchy.dendrogram", "no_plot", h.dendrogram(tree, no_plot=True)
    yield "cluster.hierarchy.to_tree", "rd", h.to_tree(tree, rd=True)
    yield (
        "cluster.hierarchy.cophenet",
        "distances",
        h.cophenet(tree, spatial.distance.pdist(p)),
    )
    yield "cluster.vq.vq", "centers", cluster.vq.vq(p, p[:2])
    yield "cluster.vq.kmeans2", "matrix", cluster.vq.kmeans2(p, p[:2], minit="matrix")
    yield "spatial.procrustes", "identity", spatial.procrustes(p, p)
    yield (
        "spatial.distance.directed_hausdorff",
        "seeded",
        spatial.distance.directed_hausdorff(p, p, rng=0),
    )
    yield (
        "spatial.transform.Rotation.align_vectors",
        "sensitivity",
        Rotation.align_vectors(np.eye(3), np.eye(3), return_sensitivity=True),
    )
    yield "spatial.KDTree.query", "neighbors", spatial.KDTree(p).query(p, k=2)
    yield "spatial.cKDTree.query", "neighbors", spatial.cKDTree(p).query(p, k=2)
    yield "interpolate.splrep", "full_output", ip.splrep(v, v * v, full_output=True)
    yield "interpolate.splprep", "full_output", ip.splprep(p.T, full_output=True)
    yield "interpolate.make_splprep", "parametric", ip.make_splprep(p.T)
    yield "interpolate.pade", "rational", ip.pade([1.0, 1.0, 0.5, 1 / 6], 1)
    yield (
        "interpolate.BSpline.design_matrix",
        "open knots",
        ip.BSpline.design_matrix(v, [0, 0, 0, 2, 4, 4, 4], 2),
    )
    yield "ndimage.label", "components", nd.label(p)
    yield (
        "ndimage.distance_transform_edt",
        "indices",
        nd.distance_transform_edt(p, return_indices=True),
    )
    yield "ndimage.extrema", "coordinates", nd.extrema(p)
    yield (
        "signal.find_peaks",
        "open intervals",
        signal.find_peaks(
            [0.0, 1.0, 0.0, 2.0, 2.0, 0.0],
            height=(None, None),
            threshold=(None, None),
            prominence=(None, None),
            width=(None, None),
            plateau_size=(None, None),
        ),
    )
    yield (
        "signal.place_poles",
        "real",
        signal.place_poles(
            np.array([[0.0, 1.0], [0.0, 0.0]]), np.array([[0.0], [1.0]]), [-1.0, -2.0]
        ),
    )
    yield "signal.welch", "default", signal.welch(v, nperseg=4)
    yield "signal.stft", "complex output", signal.stft(v, nperseg=4)
    yield "signal.freqz", "transfer function", signal.freqz([1.0, 2.0])
    yield (
        "signal.iirfilter",
        "zeros poles gain",
        signal.iirfilter(2, 0.2, btype="lowpass", output="zpk"),
    )
    yield (
        "signal.cont2discrete",
        "state space",
        signal.cont2discrete(
            (np.eye(2), np.ones((2, 1)), np.ones((1, 2)), np.zeros((1, 1))), 0.1
        ),
    )
    yield (
        "signal.TransferFunction",
        "continuous",
        signal.TransferFunction([1.0], [1.0, 2.0]),
    )
    yield (
        "signal.TransferFunction",
        "discrete",
        signal.TransferFunction([1.0], [1.0, 2.0], dt=0.1),
    )


def objects():
    import io as streams

    from scipy import interpolate, io, optimize, spatial, special
    from scipy.io import arff, wavfile
    from scipy.spatial.transform import RigidTransform, Rotation
    from scipy.stats import sampling

    t = np.arange(6.0)
    data = np.sin(t)
    for name, factory, kwargs in (
        ("Normal", st.Normal, {"mu": 0.0, "sigma": 1.0}),
        ("Uniform", st.Uniform, {"a": 0.0, "b": 1.0}),
        ("Binomial", st.Binomial, {"n": 5, "p": 0.4}),
        ("Logistic", st.Logistic, {}),
    ):
        yield "stats." + name, "parameters", factory(**kwargs)
    X = st.Normal()
    yield "stats.exp", "normal", st.exp(X)
    yield "stats.log", "positive", st.log(st.Uniform(a=1.0, b=2.0))
    yield "stats.abs", "normal", st.abs(X)
    yield "stats.truncate", "finite support", st.truncate(X, -1.0, 1.0)
    yield "stats.order_statistic", "central", st.order_statistic(X, r=3, n=5)
    yield "stats.Mixture", "uniform weights", st.Mixture([X, st.Uniform(a=0.0, b=1.0)])
    yield "stats.make_distribution", "normal", st.make_distribution(st.norm)
    yield "stats.make_distribution", "gamma", st.make_distribution(st.gamma)

    class UnitInterval:
        __make_distribution_version__ = "1.16.0"
        parameters: ClassVar[dict] = {}
        support = (0.0, 1.0)

        def pdf(self, x):
            return np.ones_like(x)

        def cdf(self, x):
            return x

    custom = st.make_distribution(UnitInterval())
    instance = custom()
    np.testing.assert_allclose(instance.cdf([0.25, 0.75]), [0.25, 0.75])
    yield "stats.make_distribution", "custom", custom
    yield (
        "stats.sampling.FastGeneratorInversion",
        "normal",
        sampling.FastGeneratorInversion(st.norm(), random_state=123),
    )
    yield "stats.gaussian_kde", "sample", st.gaussian_kde(t)
    yield (
        "stats.Covariance.from_diagonal",
        "diagonal",
        st.Covariance.from_diagonal(np.ones(2)),
    )
    yield "stats.qmc.Sobol", "unscrambled", st.qmc.Sobol(d=2, scramble=False)
    yield (
        "interpolate.CubicSpline",
        "natural",
        interpolate.CubicSpline(t, data, bc_type="natural"),
    )
    yield (
        "interpolate.PchipInterpolator",
        "grid",
        interpolate.PchipInterpolator(t, data),
    )
    yield (
        "interpolate.make_interp_spline",
        "grid",
        interpolate.make_interp_spline(t, data),
    )
    yield "interpolate.UnivariateSpline", "grid", interpolate.UnivariateSpline(t, data)
    yield (
        "interpolate.RegularGridInterpolator",
        "linear",
        interpolate.RegularGridInterpolator((t,), data),
    )
    yield (
        "interpolate.BarycentricInterpolator",
        "polynomial",
        interpolate.BarycentricInterpolator(t, data, rng=123),
    )
    yield "interpolate.AAA", "real", interpolate.AAA(t, data)
    yield (
        "special.roots_legendre",
        "weights and sum",
        special.roots_legendre(4, mu=True),
    )
    yield "special.legendre", "degree", special.legendre(3)
    yield "special.airy", "scalar", special.airy(1.0)
    yield "special.sph_harm_y", "gradient", special.sph_harm_y(1, 0, 0.4, 0.5, diff_n=1)
    yield "special.sph_harm_y", "Hessian", special.sph_harm_y(1, 0, 0.4, 0.5, diff_n=2)
    pts = np.array([[0.0, 0.0], [1.0, 0.1], [0.0, 1.0], [1.0, 1.0], [0.4, 0.3]])
    for cls in (
        spatial.Delaunay,
        spatial.Voronoi,
        spatial.ConvexHull,
        spatial.cKDTree,
        spatial.KDTree,
    ):
        yield "spatial." + cls.__name__, "planar", cls(pts)
    yield (
        "spatial.HalfspaceIntersection",
        "square",
        spatial.HalfspaceIntersection(
            np.column_stack([np.vstack([np.eye(2), -np.eye(2)]), -np.ones(4)]),
            np.zeros(2),
        ),
    )
    yield (
        "spatial.SphericalVoronoi",
        "octahedron",
        spatial.SphericalVoronoi(np.vstack([np.eye(3), -np.eye(3)])),
    )
    yield "spatial.transform.Rotation.identity", "scalar", Rotation.identity()
    yield (
        "spatial.transform.RigidTransform.identity",
        "scalar",
        RigidTransform.identity(),
    )
    yield "optimize.Bounds", "interval", optimize.Bounds([-1.0], [1.0])
    yield (
        "optimize.LinearConstraint",
        "dense",
        optimize.LinearConstraint([[1.0]], [-1.0], [1.0]),
    )
    yield (
        "optimize.NonlinearConstraint",
        "square",
        optimize.NonlinearConstraint(np.square, 0.0, 1.0),
    )
    yield (
        "io.arff.loadarff",
        "text",
        arff.loadarff(
            streams.StringIO("@RELATION demo\n@ATTRIBUTE size NUMERIC\n@DATA\n1\n2\n")
        ),
    )
    wave = streams.BytesIO()
    wavfile.write(wave, 8000, np.arange(5, dtype=np.int16))
    wave.seek(0)
    yield "io.wavfile.read", "PCM", wavfile.read(wave)
    array = streams.BytesIO()
    io.savemat(array, {"x": t})
    array.seek(0)
    yield "io.loadmat", "MAT v5", io.loadmat(array)
    array.seek(0)
    yield "io.whosmat", "MAT v5", io.whosmat(array)
    mkt = streams.BytesIO()
    io.mmwrite(mkt, np.eye(2))
    mkt.seek(0)
    yield "io.mminfo", "Matrix Market", io.mminfo(mkt)
    yield "show_config", "dicts", sp.show_config(mode="dicts")


def calls():
    for group in (statistics, optimization, calculus, matrices, geometry, objects):
        yield from group()


if __name__ == "__main__":
    for symbol, case, value in calls():
        print("scipy." + symbol, case, type(value).__name__)
