# Interpolation (scipy.interpolate)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/interpolate.html) · [Audit guide](../guide.md)

Check reproduction at nodes and continuity across knots separately from behavior outside the data domain.

[Import paths](#section-import-paths) · [Univariate interpolation](#section-univariate-interpolation) · [Multivariate interpolation](#section-multivariate-interpolation) · [1-D spline smoothing and approximation](#section-1-d-spline-smoothing-and-approximation) · [Rational Approximation](#section-rational-approximation) · [Interfaces to FITPACK routines for 1D and 2D spline fitting](#section-interfaces-to-fitpack-routines-for-1d-and-2d-spline-fitting) · [Additional tools](#section-additional-tools)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="interpolate"></a>[`scipy.interpolate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/interpolate.html#module-scipy.interpolate)

<a id="section-univariate-interpolation"></a>

## Univariate interpolation

### Interpolators

- [ ] <a id="interpolate-make-interp-spline"></a>[`scipy.interpolate.make_interp_spline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_interp_spline.html#scipy.interpolate.make_interp_spline) Check knot multiplicities, endpoint derivative constraints and interpolation along a nonleading axis. [Array API](../interfaces/dispatch.md#interpolate-make-interp-spline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-make-interp-spline-bc-type-clamped) · [Results](../interfaces/results/interpolate.md#interpolate-make-interp-spline-result-antiderivative)
- [ ] <a id="interpolate-cubicspline"></a>[`scipy.interpolate.CubicSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) Match values and derivatives at knots under each boundary condition. [Members](../objects/interpolate/CubicSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-cubicspline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-cubicspline-bc-type-clamped)
- [ ] <a id="interpolate-pchipinterpolator"></a>[`scipy.interpolate.PchipInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.html#scipy.interpolate.PchipInterpolator) Check monotonicity and endpoint slopes on adjacent flat and steep intervals. [Members](../objects/interpolate/PchipInterpolator.md) · [Array API](../interfaces/dispatch.md#interpolate-pchipinterpolator-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-pchipinterpolator-extrapolate-none)
- [ ] <a id="interpolate-akima1dinterpolator"></a>[`scipy.interpolate.Akima1DInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.html#scipy.interpolate.Akima1DInterpolator) Recompute slope weights near repeated slopes and compare the interpolation modes. [Members](../objects/interpolate/Akima1DInterpolator.md) · [Array API](../interfaces/dispatch.md#interpolate-akima1dinterpolator-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-akima1dinterpolator-extrapolate-none)
- [ ] <a id="interpolate-floaterhormanninterpolator"></a>[`scipy.interpolate.FloaterHormannInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.FloaterHormannInterpolator.html#scipy.interpolate.FloaterHormannInterpolator) Check exact nodes, local polynomial reproduction and removable singularities. [Members](../objects/interpolate/FloaterHormannInterpolator.md)
- [ ] <a id="interpolate-barycentricinterpolator"></a>[`scipy.interpolate.BarycentricInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BarycentricInterpolator.html#scipy.interpolate.BarycentricInterpolator) Verify node values and derivatives after reordering nodes and updating ordinates. [Members](../objects/interpolate/BarycentricInterpolator.md) · [Options](../interfaces/modes/interpolate.md#interpolate-barycentricinterpolator-rng-none)
- [ ] <a id="interpolate-kroghinterpolator"></a>[`scipy.interpolate.KroghInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.KroghInterpolator.html#scipy.interpolate.KroghInterpolator) Match derivative constraints encoded by repeated abscissae. [Members](../objects/interpolate/KroghInterpolator.md)
- [ ] <a id="interpolate-cubichermitespline"></a>[`scipy.interpolate.CubicHermiteSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.html#scipy.interpolate.CubicHermiteSpline) Evaluate both endpoint values and derivatives on each interval. [Members](../objects/interpolate/CubicHermiteSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-cubichermitespline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-cubichermitespline-extrapolate-none)

### Polynomial and spline classes

- [ ] <a id="interpolate-ppoly"></a>[`scipy.interpolate.PPoly`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.html#scipy.interpolate.PPoly) Compare equivalent polynomial bases, coefficient ordering and endpoint ownership. [Members](../objects/interpolate/PPoly.md) · [Array API](../interfaces/dispatch.md#interpolate-ppoly-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-ppoly-extrapolate-none)
- [ ] <a id="interpolate-bpoly"></a>[`scipy.interpolate.BPoly`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.html#scipy.interpolate.BPoly) Compare equivalent polynomial bases, coefficient ordering and endpoint ownership. [Members](../objects/interpolate/BPoly.md) · [Array API](../interfaces/dispatch.md#interpolate-bpoly-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-bpoly-extrapolate-none)
- [ ] <a id="interpolate-bspline"></a>[`scipy.interpolate.BSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BSpline.html#scipy.interpolate.BSpline) Verify support, partition of unity, boundary extrapolation and the integral of each basis function. [Members](../objects/interpolate/BSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-bspline-array-api)

<a id="section-multivariate-interpolation"></a>

## Multivariate interpolation

### Scattered data

- [ ] <a id="interpolate-linearndinterpolator"></a>[`scipy.interpolate.LinearNDInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LinearNDInterpolator.html#scipy.interpolate.LinearNDInterpolator) Reconstruct values with simplex coordinates and check the convex hull boundary. [Members](../objects/interpolate/LinearNDInterpolator.md)
- [ ] <a id="interpolate-nearestndinterpolator"></a>[`scipy.interpolate.NearestNDInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.NearestNDInterpolator.html#scipy.interpolate.NearestNDInterpolator) Compare nearest samples with exhaustive distances and test rescaling and ties. [Members](../objects/interpolate/NearestNDInterpolator.md)
- [ ] <a id="interpolate-cloughtocher2dinterpolator"></a>[`scipy.interpolate.CloughTocher2DInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CloughTocher2DInterpolator.html#scipy.interpolate.CloughTocher2DInterpolator) Compare gradients across triangle edges and exercise convergence controls. [Members](../objects/interpolate/CloughTocher2DInterpolator.md)
- [ ] <a id="interpolate-rbfinterpolator"></a>[`scipy.interpolate.RBFInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) Check interpolation at centers, polynomial reproduction and the influence of smoothing and scale. [Members](../objects/interpolate/RBFInterpolator.md) · [Array API](../interfaces/dispatch.md#interpolate-rbfinterpolator-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-rbfinterpolator-kernel-cubic)

### Regular grids

- [ ] <a id="interpolate-regulargridinterpolator"></a>[`scipy.interpolate.RegularGridInterpolator`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RegularGridInterpolator.html#scipy.interpolate.RegularGridInterpolator) Verify coordinate order, descending grids, singleton axes and out-of-bounds handling. [Members](../objects/interpolate/RegularGridInterpolator.md) · [Array API](../interfaces/dispatch.md#interpolate-regulargridinterpolator-array-api) · [Forms](../interfaces/variants.md#interpolate-regulargridinterpolator-solver-callback)

### Tensor products

- [ ] <a id="interpolate-ndppoly"></a>[`scipy.interpolate.NdPPoly`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.NdPPoly.html#scipy.interpolate.NdPPoly) Evaluate a tensor product by independent axis contractions and check mixed derivatives. [Members](../objects/interpolate/NdPPoly.md)
- [ ] <a id="interpolate-ndbspline"></a>[`scipy.interpolate.NdBSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.NdBSpline.html#scipy.interpolate.NdBSpline) Evaluate a tensor product by independent axis contractions and check mixed derivatives. [Members](../objects/interpolate/NdBSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-ndbspline-array-api)

<a id="section-1-d-spline-smoothing-and-approximation"></a>

## 1-D spline smoothing and approximation

- [ ] <a id="interpolate-make-lsq-spline"></a>[`scipy.interpolate.make_lsq_spline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_lsq_spline.html#scipy.interpolate.make_lsq_spline) Compare weighted residuals with a direct least-squares solve on the basis matrix. [Array API](../interfaces/dispatch.md#interpolate-make-lsq-spline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-make-lsq-spline-method-norm-eq)
- [ ] <a id="interpolate-make-smoothing-spline"></a>[`scipy.interpolate.make_smoothing_spline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_smoothing_spline.html#scipy.interpolate.make_smoothing_spline) Compare data misfit and roughness under explicit and selected regularization. [Array API](../interfaces/dispatch.md#interpolate-make-smoothing-spline-array-api)
- [ ] <a id="interpolate-make-splrep"></a>[`scipy.interpolate.make_splrep`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_splrep.html#scipy.interpolate.make_splrep) Check the smoothing bound, knot selection and endpoint behavior for scalar and parametric fits. [Array API](../interfaces/dispatch.md#interpolate-make-splrep-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-make-splrep-bc-type-not-a-knot)
- [ ] <a id="interpolate-make-splprep"></a>[`scipy.interpolate.make_splprep`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_splprep.html#scipy.interpolate.make_splprep) Check the smoothing bound, knot selection and endpoint behavior for scalar and parametric fits. [Array API](../interfaces/dispatch.md#interpolate-make-splprep-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-make-splprep-bc-type-not-a-knot) · [Results](../interfaces/results/interpolate.md#interpolate-make-splprep-result-0)
- [ ] <a id="interpolate-generate-knots"></a>[`scipy.interpolate.generate_knots`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.generate_knots.html#scipy.interpolate.generate_knots) Verify knot ordering, multiplicity, insertion location and the stopping criterion. [Array API](../interfaces/dispatch.md#interpolate-generate-knots-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-generate-knots-bc-type-not-a-knot)

<a id="section-rational-approximation"></a>

## Rational Approximation

- [ ] <a id="interpolate-aaa"></a>[`scipy.interpolate.AAA`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.AAA.html#scipy.interpolate.AAA) Inspect support points and residuals. Check pole, residue and zero consistency. [Members](../objects/interpolate/AAA.md)

<a id="section-interfaces-to-fitpack-routines-for-1d-and-2d-spline-fitting"></a>

## Interfaces to FITPACK routines for 1D and 2D spline fitting

### 1D FITPACK splines

#### Knot and coefficient tuples

- [ ] <a id="interpolate-splrep"></a>[`scipy.interpolate.splrep`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splrep.html#scipy.interpolate.splrep) Reconcile knot and coefficient lengths with the degree and full-output diagnostics. [Array API](../interfaces/dispatch.md#interpolate-splrep-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-splrep-task-1) · [Results](../interfaces/results/interpolate.md#interpolate-splrep-result-0)
- [ ] <a id="interpolate-splprep"></a>[`scipy.interpolate.splprep`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splprep.html#scipy.interpolate.splprep) Reconcile knot and coefficient lengths with the degree and full-output diagnostics. [Array API](../interfaces/dispatch.md#interpolate-splprep-array-api) · [Results](../interfaces/results/interpolate.md#interpolate-splprep-result-0)
- [ ] <a id="interpolate-splev"></a>[`scipy.interpolate.splev`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splev.html#scipy.interpolate.splev) Evaluate derivative orders at knots and across extrapolation boundaries. [Array API](../interfaces/dispatch.md#interpolate-splev-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-splev-ext-0)
- [ ] <a id="interpolate-splint"></a>[`scipy.interpolate.splint`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splint.html#scipy.interpolate.splint) Compare against the corresponding antiderivative difference, including reversed limits. [Array API](../interfaces/dispatch.md#interpolate-splint-array-api)
- [ ] <a id="interpolate-sproot"></a>[`scipy.interpolate.sproot`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.sproot.html#scipy.interpolate.sproot) Substitute reported roots and check roots at knots and interval endpoints. [Array API](../interfaces/dispatch.md#interpolate-sproot-array-api)
- [ ] <a id="interpolate-spalde"></a>[`scipy.interpolate.spalde`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.spalde.html#scipy.interpolate.spalde) Evaluate derivative orders at knots and across extrapolation boundaries. [Array API](../interfaces/dispatch.md#interpolate-spalde-array-api)
- [ ] <a id="interpolate-splder"></a>[`scipy.interpolate.splder`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splder.html#scipy.interpolate.splder) Track the effect on degree, knot multiplicities and integration constants. [Array API](../interfaces/dispatch.md#interpolate-splder-array-api)
- [ ] <a id="interpolate-splantider"></a>[`scipy.interpolate.splantider`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splantider.html#scipy.interpolate.splantider) Track the effect on degree, knot multiplicities and integration constants. [Array API](../interfaces/dispatch.md#interpolate-splantider-array-api)
- [ ] <a id="interpolate-insert"></a>[`scipy.interpolate.insert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.insert.html#scipy.interpolate.insert) Check that knot insertion preserves values and valid derivatives on both sides. [Array API](../interfaces/dispatch.md#interpolate-insert-array-api)

#### Spline objects

- [ ] <a id="interpolate-univariatespline"></a>[`scipy.interpolate.UnivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) Verify input ordering, smoothing residuals and behavior beyond the fitted interval. [Members](../objects/interpolate/UnivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-univariatespline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-univariatespline-ext-0)
- [ ] <a id="interpolate-interpolatedunivariatespline"></a>[`scipy.interpolate.InterpolatedUnivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) Verify input ordering, smoothing residuals and behavior beyond the fitted interval. [Members](../objects/interpolate/InterpolatedUnivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-interpolatedunivariatespline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-interpolatedunivariatespline-ext-0)
- [ ] <a id="interpolate-lsqunivariatespline"></a>[`scipy.interpolate.LSQUnivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) Compare weighted residuals with a direct least-squares solve on the basis matrix. [Members](../objects/interpolate/LSQUnivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-lsqunivariatespline-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-lsqunivariatespline-ext-0)

### 2D FITPACK splines

#### Grid and scattered data

- [ ] <a id="interpolate-rectbivariatespline"></a>[`scipy.interpolate.RectBivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RectBivariateSpline.html#scipy.interpolate.RectBivariateSpline) Compare grid and paired-coordinate evaluation and verify axis orientation. [Members](../objects/interpolate/RectBivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-rectbivariatespline-array-api)
- [ ] <a id="interpolate-rectspherebivariatespline"></a>[`scipy.interpolate.RectSphereBivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RectSphereBivariateSpline.html#scipy.interpolate.RectSphereBivariateSpline) Check periodicity at the longitude seam and continuity at the poles. [Members](../objects/interpolate/RectSphereBivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-rectspherebivariatespline-array-api)

#### Base class

- [ ] <a id="interpolate-bivariatespline"></a>[`scipy.interpolate.BivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BivariateSpline.html#scipy.interpolate.BivariateSpline) Compare tensor-product evaluation, partial derivatives and integral limits. [Members](../objects/interpolate/BivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-bivariatespline-array-api)
- [ ] <a id="interpolate-smoothbivariatespline"></a>[`scipy.interpolate.SmoothBivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.SmoothBivariateSpline.html#scipy.interpolate.SmoothBivariateSpline) Check weighted residuals and fitted surface continuity at patch boundaries. [Members](../objects/interpolate/SmoothBivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-smoothbivariatespline-array-api)
- [ ] <a id="interpolate-smoothspherebivariatespline"></a>[`scipy.interpolate.SmoothSphereBivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.SmoothSphereBivariateSpline.html#scipy.interpolate.SmoothSphereBivariateSpline) Check weighted residuals and fitted surface continuity at patch boundaries. [Members](../objects/interpolate/SmoothSphereBivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-smoothspherebivariatespline-array-api)
- [ ] <a id="interpolate-lsqbivariatespline"></a>[`scipy.interpolate.LSQBivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQBivariateSpline.html#scipy.interpolate.LSQBivariateSpline) Verify interior knot constraints and inspect rank-deficient fits. [Members](../objects/interpolate/LSQBivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-lsqbivariatespline-array-api)
- [ ] <a id="interpolate-lsqspherebivariatespline"></a>[`scipy.interpolate.LSQSphereBivariateSpline`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQSphereBivariateSpline.html#scipy.interpolate.LSQSphereBivariateSpline) Verify interior knot constraints and inspect rank-deficient fits. [Members](../objects/interpolate/LSQSphereBivariateSpline.md) · [Array API](../interfaces/dispatch.md#interpolate-lsqspherebivariatespline-array-api)

#### Bivariate spline tuples

- [ ] <a id="interpolate-bisplrep"></a>[`scipy.interpolate.bisplrep`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.bisplrep.html#scipy.interpolate.bisplrep) Check coefficient flattening and derivative ordering against direct tensor products. [Array API](../interfaces/dispatch.md#interpolate-bisplrep-array-api)
- [ ] <a id="interpolate-bisplev"></a>[`scipy.interpolate.bisplev`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.bisplev.html#scipy.interpolate.bisplev) Check coefficient flattening and derivative ordering against direct tensor products. [Array API](../interfaces/dispatch.md#interpolate-bisplev-array-api)

<a id="section-additional-tools"></a>

## Additional tools

- [ ] <a id="interpolate-lagrange"></a>[`scipy.interpolate.lagrange`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.lagrange.html#scipy.interpolate.lagrange) Substitute each node and compare the coefficient order with polynomial evaluation. [Array API](../interfaces/dispatch.md#interpolate-lagrange-array-api)
- [ ] <a id="interpolate-approximate-taylor-polynomial"></a>[`scipy.interpolate.approximate_taylor_polynomial`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.approximate_taylor_polynomial.html#scipy.interpolate.approximate_taylor_polynomial) Verify the expansion center, derivative scaling and sensitivity to the fitting interval. [Array API](../interfaces/dispatch.md#interpolate-approximate-taylor-polynomial-array-api) · [Forms](../interfaces/variants.md#interpolate-approximate-taylor-polynomial-f-callback)
- [ ] <a id="interpolate-pade"></a>[`scipy.interpolate.pade`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.pade.html#scipy.interpolate.pade) Multiply the approximant by its denominator and compare the requested Taylor coefficients. [Array API](../interfaces/dispatch.md#interpolate-pade-array-api) · [Results](../interfaces/results/interpolate.md#interpolate-pade-result-0)
- [ ] <a id="interpolate-interpn"></a>[`scipy.interpolate.interpn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interpn.html#scipy.interpolate.interpn) Verify coordinate order, descending grids, singleton axes and out-of-bounds handling. [Options](../interfaces/modes/interpolate.md#interpolate-interpn-method-cubic)
- [ ] <a id="interpolate-griddata"></a>[`scipy.interpolate.griddata`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.griddata.html#scipy.interpolate.griddata) Compare the selected interpolator and verify fill behavior outside the data hull. [Options](../interfaces/modes/interpolate.md#interpolate-griddata-method-cubic)
- [ ] <a id="interpolate-barycentric-interpolate"></a>[`scipy.interpolate.barycentric_interpolate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.barycentric_interpolate.html#scipy.interpolate.barycentric_interpolate) Verify node values and derivatives after reordering nodes and updating ordinates.
- [ ] <a id="interpolate-krogh-interpolate"></a>[`scipy.interpolate.krogh_interpolate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.krogh_interpolate.html#scipy.interpolate.krogh_interpolate) Match derivative constraints encoded by repeated abscissae.
- [ ] <a id="interpolate-pchip-interpolate"></a>[`scipy.interpolate.pchip_interpolate`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.pchip_interpolate.html#scipy.interpolate.pchip_interpolate) Check monotonicity and endpoint slopes on adjacent flat and steep intervals.
- [ ] <a id="interpolate-rbf"></a>[`scipy.interpolate.Rbf`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Rbf.html#scipy.interpolate.Rbf) Check interpolation at centers, polynomial reproduction and the influence of smoothing and scale. [Members](../objects/interpolate/Rbf.md) · [Array API](../interfaces/dispatch.md#interpolate-rbf-array-api) · [Forms](../interfaces/variants.md#interpolate-rbf-function-callback)
- [ ] <a id="interpolate-interp1d"></a>[`scipy.interpolate.interp1d`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) Check sorting, axis alignment and asymmetric endpoint fills. [Members](../objects/interpolate/interp1d.md) · [Array API](../interfaces/dispatch.md#interpolate-interp1d-array-api) · [Options](../interfaces/modes/interpolate.md#interpolate-interp1d-fill-value-extrapolate)
- [ ] <a id="interpolate-interp2d"></a>[`scipy.interpolate.interp2d`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp2d.html#scipy.interpolate.interp2d) Verify that construction raises `NotImplementedError` and check the guidance in the exception. [Members](../objects/interpolate/interp2d.md)
