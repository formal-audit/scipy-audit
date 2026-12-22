"""Construct representative public classes and inspect the returned instance surfaces."""

from __future__ import annotations

import ctypes
import io as streams
import tempfile
import warnings

import numpy as np
import scipy as sp


def general():
    from scipy import integrate as it
    from scipy.cluster.hierarchy import ClusterNode, DisjointSet

    func = ctypes.CFUNCTYPE(ctypes.c_double, ctypes.c_double)(lambda t: t)
    yield sp.LowLevelCallable, sp.LowLevelCallable(func)
    yield ClusterNode, ClusterNode(0)
    yield DisjointSet, DisjointSet([1, 2])

    def decay(t, y):
        return -y

    for solver in (it.RK23, it.RK45, it.DOP853, it.Radau, it.BDF, it.LSODA):
        obj = solver(decay, 0.0, [1.0], 1.0)
        obj.step()
        yield solver, obj
    base = it.RK45(decay, 0.0, [1.0], 1.0)
    yield it.OdeSolver, base
    base.step()
    dense = base.dense_output()
    yield it.DenseOutput, dense
    yield it.OdeSolution, it.OdeSolution([0.0, base.t], [dense])
    for cls in (it.ode, it.complex_ode):
        yield cls, cls(decay).set_initial_value([1.0], 0.0)
    yield sp.special.errstate, sp.special.errstate(all="ignore")


def interpolants():
    from scipy import interpolate as ip

    x = np.linspace(0.0, 2.0, 12)
    y = np.sin(x)
    for cls in (
        ip.CubicSpline,
        ip.PchipInterpolator,
        ip.Akima1DInterpolator,
        ip.FloaterHormannInterpolator,
        ip.KroghInterpolator,
        ip.AAA,
        ip.UnivariateSpline,
        ip.InterpolatedUnivariateSpline,
        ip.Rbf,
        ip.interp1d,
    ):
        yield cls, cls(x, y)
    yield ip.BarycentricInterpolator, ip.BarycentricInterpolator(x, y, rng=88)
    yield ip.CubicHermiteSpline, ip.CubicHermiteSpline(x, y, np.cos(x))
    yield ip.LSQUnivariateSpline, ip.LSQUnivariateSpline(x, y, [0.7, 1.4])
    for cls in (ip.PPoly, ip.BPoly):
        yield cls, cls(np.ones((3, 11)), x)
    yield ip.NdPPoly, ip.NdPPoly(np.ones((2, 2, 11, 11)), (x, x))
    spline = ip.make_interp_spline(x, y)
    yield ip.BSpline, spline
    yield ip.NdBSpline, ip.NdBSpline((spline.t,), spline.c, (spline.k,))
    points = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [0.8, 0.9], [0.4, 0.3]])
    for cls in (
        ip.LinearNDInterpolator,
        ip.NearestNDInterpolator,
        ip.CloughTocher2DInterpolator,
        ip.RBFInterpolator,
    ):
        yield cls, cls(points, points[:, 1])
    grid = x[:, None] + y[None, :]
    yield ip.RegularGridInterpolator, ip.RegularGridInterpolator((x, x), grid)
    xx, yy = np.meshgrid(x, x, indexing="ij")
    gridargs = (xx.ravel(), yy.ravel(), grid.ravel())
    yield ip.BivariateSpline, ip.RectBivariateSpline(x, x, grid)
    yield ip.RectBivariateSpline, ip.RectBivariateSpline(x, x, grid)
    yield ip.SmoothBivariateSpline, ip.SmoothBivariateSpline(*gridargs)
    yield (
        ip.LSQBivariateSpline,
        ip.LSQBivariateSpline(*gridargs, [0.7, 1.4], [0.7, 1.4]),
    )
    theta = np.linspace(0.07, np.pi - 0.07, 15)
    phi = np.linspace(0.04, 2 * np.pi - 0.04, 20)
    a, b = np.meshgrid(theta, phi, indexing="ij")
    u = np.sin(a) * np.cos(b)
    sphere = (a.ravel(), b.ravel(), u.ravel())
    yield ip.RectSphereBivariateSpline, ip.RectSphereBivariateSpline(theta, phi, u)
    yield (
        ip.SmoothSphereBivariateSpline,
        ip.SmoothSphereBivariateSpline(*sphere, s=u.size),
    )
    yield (
        ip.LSQSphereBivariateSpline,
        ip.LSQSphereBivariateSpline(*sphere, theta[2::4], phi[2::4]),
    )
    try:
        ip.interp2d(x, x, grid)
    except NotImplementedError:
        yield ip.interp2d, None
    else:
        raise ValueError("Unexpected interp2d behavior")


def files():
    from scipy import io
    from scipy.io import arff, matlab

    with tempfile.TemporaryFile() as handle:
        yield io.FortranFile, io.FortranFile(handle, "w")
    with io.netcdf_file(streams.BytesIO(), "w") as f:
        f.createDimension("x", 4)
        data = f.createVariable("v", "f", ("x",))
        data[:] = np.arange(4.0)
        yield io.netcdf_file, f
        yield io.netcdf_variable, data
    table = "@RELATION sample\n@ATTRIBUTE value NUMERIC\n@DATA\n1\n"
    yield arff.MetaData, arff.loadarff(streams.StringIO(table))[1]
    yield matlab.mat_struct, matlab.mat_struct()
    for cls in (matlab.MatlabObject, matlab.MatlabFunction, matlab.MatlabOpaque):
        yield cls, cls(np.zeros(1, dtype=object))


def models():
    from scipy import odr, signal
    from scipy import optimize as opt

    t = np.arange(6, dtype=float)
    y = t * 2 + 1

    def model(p, x):
        return p[0] * x + p[1]

    data = odr.Data(t, y)
    fit = odr.Model(model)
    engine = odr.ODR(data, fit, beta0=[1.5, 0.2])
    yield odr.Data, data
    yield odr.RealData, odr.RealData(t, y, sy=np.ones_like(t))
    yield odr.Model, fit
    yield odr.ODR, engine
    yield odr.Output, engine.run()
    yield opt.OptimizeResult, opt.OptimizeResult()
    yield opt.NonlinearConstraint, opt.NonlinearConstraint(np.sin, 0.0, 1.0)
    yield opt.LinearConstraint, opt.LinearConstraint(np.eye(2), 0.0, 1.0)
    yield opt.Bounds, opt.Bounds(0.0, 1.0)
    for cls in (opt.BFGS, opt.SR1):
        h = cls()
        h.initialize(2, "hess")
        yield cls, h
    yield opt.HessianUpdateStrategy, opt.BFGS()
    yield opt.BroydenFirst, opt.BroydenFirst()
    yield opt.InverseJacobian, opt.InverseJacobian(opt.BroydenFirst())
    yield opt.KrylovJacobian, opt.KrylovJacobian()
    yield opt.RootResults, opt.root_scalar(lambda x: x * x - 2, bracket=[1.0, 2.0])
    yield opt.LbfgsInvHessProduct, opt.LbfgsInvHessProduct(np.eye(2), np.eye(2))
    yield signal.lti, signal.lti([1.0], [1.0, 2.0])
    yield signal.dlti, signal.dlti([1.0], [1.0, 2.0])
    for opts in ({}, {"dt": 0.1}):
        yield (
            signal.StateSpace,
            signal.StateSpace([[-1.0]], [[1.0]], [[2.0]], [[0.0]], **opts),
        )
        yield (
            signal.TransferFunction,
            signal.TransferFunction([1.0], [1.0, 2.0], **opts),
        )
        yield signal.ZerosPolesGain, signal.ZerosPolesGain([], [-2.0], 1.0, **opts)
    yield signal.ShortTimeFFT, signal.ShortTimeFFT(np.ones(8), 4, 100.0)
    yield signal.CZT, signal.CZT(8)
    yield signal.ZoomFFT, signal.ZoomFFT(8, [0.0, 1.0])


def arrays():
    from scipy import sparse, spatial
    from scipy.spatial.transform import RigidTransform, Rotation, RotationSpline, Slerp

    for kind in ("array", "matrix"):
        for fmt in ("coo", "csc", "csr", "bsr", "dia", "dok", "lil"):
            cls = getattr(sparse, fmt + "_" + kind)
            yield cls, cls(np.eye(3))
    yield sparse.sparray, sparse.coo_array(np.eye(2))
    yield sparse.spmatrix, sparse.csr_matrix(np.eye(2))
    la = sparse.linalg
    yield (
        la.LinearOperator,
        la.LinearOperator((2, 2), matvec=lambda x: 2 * x, dtype=float),
    )
    yield la.SuperLU, la.splu(sparse.csc_array(np.eye(3)))
    yield la.LaplacianNd, la.LaplacianNd((3, 4))
    xy = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [0.9, 0.9], [0.25, 0.5]])
    for cls in (
        spatial.KDTree,
        spatial.cKDTree,
        spatial.Delaunay,
        spatial.Voronoi,
        spatial.ConvexHull,
    ):
        yield cls, cls(xy)
    yield spatial.Rectangle, spatial.Rectangle([1.0, 1.0], [0.0, 0.0])
    yield (
        spatial.SphericalVoronoi,
        spatial.SphericalVoronoi(np.vstack((np.eye(3), -np.eye(3)))),
    )
    axes = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, 0.0], [0.0, -1.0]])
    yield (
        spatial.HalfspaceIntersection,
        spatial.HalfspaceIntersection(np.c_[axes, -np.ones(4)], np.zeros(2)),
    )
    rotation = Rotation.from_rotvec(np.eye(3))
    yield Rotation, rotation
    yield RigidTransform, RigidTransform.from_rotation(rotation)
    yield Slerp, Slerp([0.0, 1.0, 2.0], rotation)
    yield RotationSpline, RotationSpline([0.0, 1.0, 2.0], rotation)


def probability():
    from scipy import stats as st
    from scipy.stats import _result_classes as types
    from scipy.stats import qmc
    from scipy.stats import sampling as sam

    yield st.rv_continuous, st.rv_continuous(name="density", shapes="a")
    yield st.rv_discrete, st.rv_discrete(name="mass", shapes="a")
    yield (
        st.rv_histogram,
        st.rv_histogram((np.array([2, 3]), np.array([0.0, 1.0, 2.0]))),
    )
    yield st.CensoredData, st.CensoredData(uncensored=[0.0, 1.0], right=[2.0])
    yield st.Covariance, st.Covariance.from_diagonal([1.0, 2.0])
    for cls in (st.MonteCarloMethod, st.PermutationMethod, st.BootstrapMethod):
        yield cls, cls()
    yield st.Normal, st.Normal(mu=0.0, sigma=1.0)
    yield st.Logistic, st.Logistic()
    yield st.Uniform, st.Uniform(a=-1.0, b=1.0)
    yield st.Binomial, st.Binomial(n=4, p=0.25)
    yield st.Mixture, st.Mixture([st.Normal(), st.Uniform(a=-1.0, b=1.0)])
    x = np.array([0.5, 0.7, 1.2, 1.9])
    y = np.array([2.0, 2.1, 3.2, 3.4])
    yield st.gaussian_kde, st.gaussian_kde(x)
    yield qmc.QMCEngine, qmc.Halton(2, rng=1)
    for cls in (qmc.Sobol, qmc.Halton, qmc.LatinHypercube, qmc.PoissonDisk):
        yield cls, cls(2, rng=1)
    yield qmc.MultinomialQMC, qmc.MultinomialQMC([0.2, 0.8], 10, rng=42)
    yield qmc.MultivariateNormalQMC, qmc.MultivariateNormalQMC([0.0, 0.0], rng=42)

    class Bell:
        @staticmethod
        def pdf(t):
            return np.exp(-t * t / 2.0)

        @staticmethod
        def dpdf(t):
            return -t * np.exp(-t * t / 2.0)

    yield (
        sam.NumericalInverseHermite,
        sam.NumericalInverseHermite(st.norm(), random_state=3),
    )
    yield (
        sam.NumericalInversePolynomial,
        sam.NumericalInversePolynomial(st.norm(), random_state=3),
    )
    yield (
        sam.TransformedDensityRejection,
        sam.TransformedDensityRejection(Bell(), random_state=3),
    )
    yield (
        sam.SimpleRatioUniforms,
        sam.SimpleRatioUniforms(st.norm(), mode=0.0, random_state=3),
    )
    yield (
        sam.RatioUniforms,
        sam.RatioUniforms(Bell.pdf, umax=1.0, vmin=-1.0, vmax=1.0, random_state=3),
    )
    for cls in (sam.DiscreteAliasUrn, sam.DiscreteGuideTable):
        yield cls, cls([0.25, 0.75], random_state=3)
    yield (
        sam.FastGeneratorInversion,
        sam.FastGeneratorInversion(st.norm(), random_state=3),
    )
    yield types.RelativeRiskResult, st.contingency.relative_risk(1, 4, 2, 4)
    yield types.BinomTestResult, st.binomtest(2, 5)
    yield types.TukeyHSDResult, st.tukey_hsd(x, y)
    yield types.DunnettResult, st.dunnett(y, control=x, rng=42)
    yield types.PearsonRResult, st.pearsonr(x, y)
    yield (
        types.FitResult,
        st.fit(st.norm, x, bounds={"loc": (0.0, 0.0), "scale": (1.0, 1.0)}),
    )
    yield types.OddsRatioResult, st.contingency.odds_ratio([[2, 3], [4, 5]])
    yield types.TtestResult, st.ttest_ind(x, y)
    yield types.ECDFResult, st.ecdf(x)
    yield types.EmpiricalDistributionFunction, st.ecdf(x).cdf


def samples():
    for section in (general, interpolants, files, models, arrays, probability):
        probe = section()
        for cls, instance in probe:
            if instance is not None and not isinstance(instance, cls):
                raise TypeError((cls, type(instance)))
            yield (
                cls,
                instance,
                "examples/instances.py#L" + str(probe.gi_frame.f_lineno),
            )


if __name__ == "__main__":
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        for cls, instance, where in samples():
            print(
                cls.__name__,
                type(instance).__name__
                if instance is not None
                else "NotImplementedError",
                where,
            )
