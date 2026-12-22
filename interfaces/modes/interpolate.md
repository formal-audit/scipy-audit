# Parameter choices for `scipy.interpolate`

[All topics](../../README.md) · [Audit guide](../../guide.md)

[Choices by topic](README.md) · [Evidence](../choices.csv) · [Comparison sites](../comparisons.csv)

A value from an implementation comparison may be internal or rejected. Check the surrounding branch and the public documentation before treating it as accepted input.

[scipy.interpolate.Akima1DInterpolator](#section-interpolate-akima1dinterpolator) · [scipy.interpolate.Akima1DInterpolator.__call__](#section-interpolate-akima1dinterpolator-call) · [scipy.interpolate.Akima1DInterpolator.__init__](#section-interpolate-akima1dinterpolator-init) · [scipy.interpolate.Akima1DInterpolator.integrate](#section-interpolate-akima1dinterpolator-integrate) · [scipy.interpolate.Akima1DInterpolator.roots](#section-interpolate-akima1dinterpolator-roots) · [scipy.interpolate.Akima1DInterpolator.solve](#section-interpolate-akima1dinterpolator-solve) · [scipy.interpolate.BPoly](#section-interpolate-bpoly) · [scipy.interpolate.BPoly.__call__](#section-interpolate-bpoly-call) · [scipy.interpolate.BPoly.integrate](#section-interpolate-bpoly-integrate) · [scipy.interpolate.BarycentricInterpolator](#section-interpolate-barycentricinterpolator) · [scipy.interpolate.CubicHermiteSpline](#section-interpolate-cubichermitespline) · [scipy.interpolate.CubicHermiteSpline.__call__](#section-interpolate-cubichermitespline-call) · [scipy.interpolate.CubicHermiteSpline.integrate](#section-interpolate-cubichermitespline-integrate) · [scipy.interpolate.CubicHermiteSpline.roots](#section-interpolate-cubichermitespline-roots) · [scipy.interpolate.CubicHermiteSpline.solve](#section-interpolate-cubichermitespline-solve) · [scipy.interpolate.CubicSpline](#section-interpolate-cubicspline) · [scipy.interpolate.CubicSpline.__call__](#section-interpolate-cubicspline-call) · [scipy.interpolate.CubicSpline.integrate](#section-interpolate-cubicspline-integrate) · [scipy.interpolate.CubicSpline.roots](#section-interpolate-cubicspline-roots) · [scipy.interpolate.CubicSpline.solve](#section-interpolate-cubicspline-solve) · [scipy.interpolate.InterpolatedUnivariateSpline](#section-interpolate-interpolatedunivariatespline) · [scipy.interpolate.InterpolatedUnivariateSpline.__call__](#section-interpolate-interpolatedunivariatespline-call) · [scipy.interpolate.LSQUnivariateSpline](#section-interpolate-lsqunivariatespline) · [scipy.interpolate.LSQUnivariateSpline.__call__](#section-interpolate-lsqunivariatespline-call) · [scipy.interpolate.PPoly](#section-interpolate-ppoly) · [scipy.interpolate.PPoly.__call__](#section-interpolate-ppoly-call) · [scipy.interpolate.PPoly.integrate](#section-interpolate-ppoly-integrate) · [scipy.interpolate.PPoly.roots](#section-interpolate-ppoly-roots) · [scipy.interpolate.PPoly.solve](#section-interpolate-ppoly-solve) · [scipy.interpolate.PchipInterpolator](#section-interpolate-pchipinterpolator) · [scipy.interpolate.PchipInterpolator.__call__](#section-interpolate-pchipinterpolator-call) · [scipy.interpolate.PchipInterpolator.integrate](#section-interpolate-pchipinterpolator-integrate) · [scipy.interpolate.PchipInterpolator.roots](#section-interpolate-pchipinterpolator-roots) · [scipy.interpolate.PchipInterpolator.solve](#section-interpolate-pchipinterpolator-solve) · [scipy.interpolate.RBFInterpolator](#section-interpolate-rbfinterpolator) · [scipy.interpolate.RegularGridInterpolator.__call__](#section-interpolate-regulargridinterpolator-call) · [scipy.interpolate.UnivariateSpline](#section-interpolate-univariatespline) · [scipy.interpolate.UnivariateSpline.__call__](#section-interpolate-univariatespline-call) · [scipy.interpolate.generate_knots](#section-interpolate-generate-knots) · [scipy.interpolate.griddata](#section-interpolate-griddata) · [scipy.interpolate.interp1d](#section-interpolate-interp1d) · [scipy.interpolate.interp1d.__init__](#section-interpolate-interp1d-init) · [scipy.interpolate.interpn](#section-interpolate-interpn) · [scipy.interpolate.make_interp_spline](#section-interpolate-make-interp-spline) · [scipy.interpolate.make_lsq_spline](#section-interpolate-make-lsq-spline) · [scipy.interpolate.make_splprep](#section-interpolate-make-splprep) · [scipy.interpolate.make_splrep](#section-interpolate-make-splrep) · [scipy.interpolate.splev](#section-interpolate-splev) · [scipy.interpolate.splrep](#section-interpolate-splrep)

<a id="section-interpolate-akima1dinterpolator"></a>

## [`scipy.interpolate.Akima1DInterpolator`](../../reference/interpolate.md#interpolate-akima1dinterpolator)

- [ ] <a id="interpolate-akima1dinterpolator-extrapolate-none"></a>[`scipy.interpolate.Akima1DInterpolator(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.html#scipy.interpolate.Akima1DInterpolator) · declaration
- [ ] <a id="interpolate-akima1dinterpolator-extrapolate-periodic"></a>[`scipy.interpolate.Akima1DInterpolator(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.html#scipy.interpolate.Akima1DInterpolator) · declaration
- [ ] <a id="interpolate-akima1dinterpolator-method-akima"></a>[`scipy.interpolate.Akima1DInterpolator(method='akima')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.html#scipy.interpolate.Akima1DInterpolator) · comparison · declaration · typing
- [ ] <a id="interpolate-akima1dinterpolator-method-makima"></a>[`scipy.interpolate.Akima1DInterpolator(method='makima')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.html#scipy.interpolate.Akima1DInterpolator) · comparison · declaration · typing

<a id="section-interpolate-akima1dinterpolator-call"></a>

## [`scipy.interpolate.Akima1DInterpolator.__call__`](../../objects/interpolate/Akima1DInterpolator.md#interpolate-akima1dinterpolator-call)

- [ ] <a id="interpolate-akima1dinterpolator-call-extrapolate-none"></a>[`scipy.interpolate.Akima1DInterpolator.__call__(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.__call__.html#scipy.interpolate.Akima1DInterpolator.__call__) · declaration
- [ ] <a id="interpolate-akima1dinterpolator-call-extrapolate-periodic"></a>[`scipy.interpolate.Akima1DInterpolator.__call__(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.__call__.html#scipy.interpolate.Akima1DInterpolator.__call__) · declaration

<a id="section-interpolate-akima1dinterpolator-init"></a>

## [`scipy.interpolate.Akima1DInterpolator.__init__`](../../objects/interpolate/Akima1DInterpolator.md#interpolate-akima1dinterpolator-init)

- [ ] <a id="interpolate-akima1dinterpolator-init-method-akima"></a>[`scipy.interpolate.Akima1DInterpolator.__init__(method='akima')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L524) · comparison · typing
- [ ] <a id="interpolate-akima1dinterpolator-init-method-makima"></a>[`scipy.interpolate.Akima1DInterpolator.__init__(method='makima')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L524) · comparison · typing

<a id="section-interpolate-akima1dinterpolator-integrate"></a>

## [`scipy.interpolate.Akima1DInterpolator.integrate`](../../objects/interpolate/Akima1DInterpolator.md#interpolate-akima1dinterpolator-integrate)

- [ ] <a id="interpolate-akima1dinterpolator-integrate-extrapolate-none"></a>[`scipy.interpolate.Akima1DInterpolator.integrate(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.integrate.html#scipy.interpolate.Akima1DInterpolator.integrate) · declaration
- [ ] <a id="interpolate-akima1dinterpolator-integrate-extrapolate-periodic"></a>[`scipy.interpolate.Akima1DInterpolator.integrate(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.integrate.html#scipy.interpolate.Akima1DInterpolator.integrate) · declaration

<a id="section-interpolate-akima1dinterpolator-roots"></a>

## [`scipy.interpolate.Akima1DInterpolator.roots`](../../objects/interpolate/Akima1DInterpolator.md#interpolate-akima1dinterpolator-roots)

- [ ] <a id="interpolate-akima1dinterpolator-roots-extrapolate-none"></a>[`scipy.interpolate.Akima1DInterpolator.roots(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.roots.html#scipy.interpolate.Akima1DInterpolator.roots) · declaration
- [ ] <a id="interpolate-akima1dinterpolator-roots-extrapolate-periodic"></a>[`scipy.interpolate.Akima1DInterpolator.roots(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.roots.html#scipy.interpolate.Akima1DInterpolator.roots) · declaration

<a id="section-interpolate-akima1dinterpolator-solve"></a>

## [`scipy.interpolate.Akima1DInterpolator.solve`](../../objects/interpolate/Akima1DInterpolator.md#interpolate-akima1dinterpolator-solve)

- [ ] <a id="interpolate-akima1dinterpolator-solve-extrapolate-none"></a>[`scipy.interpolate.Akima1DInterpolator.solve(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.solve.html#scipy.interpolate.Akima1DInterpolator.solve) · declaration
- [ ] <a id="interpolate-akima1dinterpolator-solve-extrapolate-periodic"></a>[`scipy.interpolate.Akima1DInterpolator.solve(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.Akima1DInterpolator.solve.html#scipy.interpolate.Akima1DInterpolator.solve) · declaration

<a id="section-interpolate-bpoly"></a>

## [`scipy.interpolate.BPoly`](../../reference/interpolate.md#interpolate-bpoly)

- [ ] <a id="interpolate-bpoly-extrapolate-none"></a>[`scipy.interpolate.BPoly(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.html#scipy.interpolate.BPoly) · declaration
- [ ] <a id="interpolate-bpoly-extrapolate-periodic"></a>[`scipy.interpolate.BPoly(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.html#scipy.interpolate.BPoly) · declaration

<a id="section-interpolate-bpoly-call"></a>

## [`scipy.interpolate.BPoly.__call__`](../../objects/interpolate/BPoly.md#interpolate-bpoly-call)

- [ ] <a id="interpolate-bpoly-call-extrapolate-none"></a>[`scipy.interpolate.BPoly.__call__(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.__call__.html#scipy.interpolate.BPoly.__call__) · declaration
- [ ] <a id="interpolate-bpoly-call-extrapolate-periodic"></a>[`scipy.interpolate.BPoly.__call__(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.__call__.html#scipy.interpolate.BPoly.__call__) · declaration

<a id="section-interpolate-bpoly-integrate"></a>

## [`scipy.interpolate.BPoly.integrate`](../../objects/interpolate/BPoly.md#interpolate-bpoly-integrate)

- [ ] <a id="interpolate-bpoly-integrate-extrapolate-none"></a>[`scipy.interpolate.BPoly.integrate(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.integrate.html#scipy.interpolate.BPoly.integrate) · declaration
- [ ] <a id="interpolate-bpoly-integrate-extrapolate-periodic"></a>[`scipy.interpolate.BPoly.integrate(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BPoly.integrate.html#scipy.interpolate.BPoly.integrate) · declaration

<a id="section-interpolate-barycentricinterpolator"></a>

## [`scipy.interpolate.BarycentricInterpolator`](../../reference/interpolate.md#interpolate-barycentricinterpolator)

- [ ] <a id="interpolate-barycentricinterpolator-rng-none"></a>[`scipy.interpolate.BarycentricInterpolator(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.BarycentricInterpolator.html#scipy.interpolate.BarycentricInterpolator) · declaration

<a id="section-interpolate-cubichermitespline"></a>

## [`scipy.interpolate.CubicHermiteSpline`](../../reference/interpolate.md#interpolate-cubichermitespline)

- [ ] <a id="interpolate-cubichermitespline-extrapolate-none"></a>[`scipy.interpolate.CubicHermiteSpline(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.html#scipy.interpolate.CubicHermiteSpline) · declaration
- [ ] <a id="interpolate-cubichermitespline-extrapolate-periodic"></a>[`scipy.interpolate.CubicHermiteSpline(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.html#scipy.interpolate.CubicHermiteSpline) · declaration

<a id="section-interpolate-cubichermitespline-call"></a>

## [`scipy.interpolate.CubicHermiteSpline.__call__`](../../objects/interpolate/CubicHermiteSpline.md#interpolate-cubichermitespline-call)

- [ ] <a id="interpolate-cubichermitespline-call-extrapolate-none"></a>[`scipy.interpolate.CubicHermiteSpline.__call__(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.__call__.html#scipy.interpolate.CubicHermiteSpline.__call__) · declaration
- [ ] <a id="interpolate-cubichermitespline-call-extrapolate-periodic"></a>[`scipy.interpolate.CubicHermiteSpline.__call__(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.__call__.html#scipy.interpolate.CubicHermiteSpline.__call__) · declaration

<a id="section-interpolate-cubichermitespline-integrate"></a>

## [`scipy.interpolate.CubicHermiteSpline.integrate`](../../objects/interpolate/CubicHermiteSpline.md#interpolate-cubichermitespline-integrate)

- [ ] <a id="interpolate-cubichermitespline-integrate-extrapolate-none"></a>[`scipy.interpolate.CubicHermiteSpline.integrate(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.integrate.html#scipy.interpolate.CubicHermiteSpline.integrate) · declaration
- [ ] <a id="interpolate-cubichermitespline-integrate-extrapolate-periodic"></a>[`scipy.interpolate.CubicHermiteSpline.integrate(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.integrate.html#scipy.interpolate.CubicHermiteSpline.integrate) · declaration

<a id="section-interpolate-cubichermitespline-roots"></a>

## [`scipy.interpolate.CubicHermiteSpline.roots`](../../objects/interpolate/CubicHermiteSpline.md#interpolate-cubichermitespline-roots)

- [ ] <a id="interpolate-cubichermitespline-roots-extrapolate-none"></a>[`scipy.interpolate.CubicHermiteSpline.roots(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.roots.html#scipy.interpolate.CubicHermiteSpline.roots) · declaration
- [ ] <a id="interpolate-cubichermitespline-roots-extrapolate-periodic"></a>[`scipy.interpolate.CubicHermiteSpline.roots(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.roots.html#scipy.interpolate.CubicHermiteSpline.roots) · declaration

<a id="section-interpolate-cubichermitespline-solve"></a>

## [`scipy.interpolate.CubicHermiteSpline.solve`](../../objects/interpolate/CubicHermiteSpline.md#interpolate-cubichermitespline-solve)

- [ ] <a id="interpolate-cubichermitespline-solve-extrapolate-none"></a>[`scipy.interpolate.CubicHermiteSpline.solve(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.solve.html#scipy.interpolate.CubicHermiteSpline.solve) · declaration
- [ ] <a id="interpolate-cubichermitespline-solve-extrapolate-periodic"></a>[`scipy.interpolate.CubicHermiteSpline.solve(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicHermiteSpline.solve.html#scipy.interpolate.CubicHermiteSpline.solve) · declaration

<a id="section-interpolate-cubicspline"></a>

## [`scipy.interpolate.CubicSpline`](../../reference/interpolate.md#interpolate-cubicspline)

- [ ] <a id="interpolate-cubicspline-bc-type-clamped"></a>[`scipy.interpolate.CubicSpline(bc_type='clamped')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) · list
- [ ] <a id="interpolate-cubicspline-bc-type-natural"></a>[`scipy.interpolate.CubicSpline(bc_type='natural')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) · list
- [ ] <a id="interpolate-cubicspline-bc-type-not-a-knot"></a>[`scipy.interpolate.CubicSpline(bc_type='not-a-knot')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) · list
- [ ] <a id="interpolate-cubicspline-bc-type-periodic"></a>[`scipy.interpolate.CubicSpline(bc_type='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) · condition · list
- [ ] <a id="interpolate-cubicspline-extrapolate-none"></a>[`scipy.interpolate.CubicSpline(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) · declaration
- [ ] <a id="interpolate-cubicspline-extrapolate-periodic"></a>[`scipy.interpolate.CubicSpline(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline) · declaration

<a id="section-interpolate-cubicspline-call"></a>

## [`scipy.interpolate.CubicSpline.__call__`](../../objects/interpolate/CubicSpline.md#interpolate-cubicspline-call)

- [ ] <a id="interpolate-cubicspline-call-extrapolate-none"></a>[`scipy.interpolate.CubicSpline.__call__(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.__call__.html#scipy.interpolate.CubicSpline.__call__) · declaration
- [ ] <a id="interpolate-cubicspline-call-extrapolate-periodic"></a>[`scipy.interpolate.CubicSpline.__call__(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.__call__.html#scipy.interpolate.CubicSpline.__call__) · declaration

<a id="section-interpolate-cubicspline-integrate"></a>

## [`scipy.interpolate.CubicSpline.integrate`](../../objects/interpolate/CubicSpline.md#interpolate-cubicspline-integrate)

- [ ] <a id="interpolate-cubicspline-integrate-extrapolate-none"></a>[`scipy.interpolate.CubicSpline.integrate(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.integrate.html#scipy.interpolate.CubicSpline.integrate) · declaration
- [ ] <a id="interpolate-cubicspline-integrate-extrapolate-periodic"></a>[`scipy.interpolate.CubicSpline.integrate(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.integrate.html#scipy.interpolate.CubicSpline.integrate) · declaration

<a id="section-interpolate-cubicspline-roots"></a>

## [`scipy.interpolate.CubicSpline.roots`](../../objects/interpolate/CubicSpline.md#interpolate-cubicspline-roots)

- [ ] <a id="interpolate-cubicspline-roots-extrapolate-none"></a>[`scipy.interpolate.CubicSpline.roots(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.roots.html#scipy.interpolate.CubicSpline.roots) · declaration
- [ ] <a id="interpolate-cubicspline-roots-extrapolate-periodic"></a>[`scipy.interpolate.CubicSpline.roots(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.roots.html#scipy.interpolate.CubicSpline.roots) · declaration

<a id="section-interpolate-cubicspline-solve"></a>

## [`scipy.interpolate.CubicSpline.solve`](../../objects/interpolate/CubicSpline.md#interpolate-cubicspline-solve)

- [ ] <a id="interpolate-cubicspline-solve-extrapolate-none"></a>[`scipy.interpolate.CubicSpline.solve(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.solve.html#scipy.interpolate.CubicSpline.solve) · declaration
- [ ] <a id="interpolate-cubicspline-solve-extrapolate-periodic"></a>[`scipy.interpolate.CubicSpline.solve(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.CubicSpline.solve.html#scipy.interpolate.CubicSpline.solve) · declaration

<a id="section-interpolate-interpolatedunivariatespline"></a>

## [`scipy.interpolate.InterpolatedUnivariateSpline`](../../reference/interpolate.md#interpolate-interpolatedunivariatespline)

- [ ] <a id="interpolate-interpolatedunivariatespline-ext-0"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-1"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-2"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-3"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-const"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext='const')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-extrapolate"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-raise"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-ext-zeros"></a>[`scipy.interpolate.InterpolatedUnivariateSpline(ext='zeros')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.html#scipy.interpolate.InterpolatedUnivariateSpline) · list

<a id="section-interpolate-interpolatedunivariatespline-call"></a>

## [`scipy.interpolate.InterpolatedUnivariateSpline.__call__`](../../objects/interpolate/InterpolatedUnivariateSpline.md#interpolate-interpolatedunivariatespline-call)

- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-0"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-1"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-2"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-3"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-const"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext='const')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-extrapolate"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-raise"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-interpolatedunivariatespline-call-ext-zeros"></a>[`scipy.interpolate.InterpolatedUnivariateSpline.__call__(ext='zeros')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.InterpolatedUnivariateSpline.__call__.html#scipy.interpolate.InterpolatedUnivariateSpline.__call__) · list

<a id="section-interpolate-lsqunivariatespline"></a>

## [`scipy.interpolate.LSQUnivariateSpline`](../../reference/interpolate.md#interpolate-lsqunivariatespline)

- [ ] <a id="interpolate-lsqunivariatespline-ext-0"></a>[`scipy.interpolate.LSQUnivariateSpline(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-1"></a>[`scipy.interpolate.LSQUnivariateSpline(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-2"></a>[`scipy.interpolate.LSQUnivariateSpline(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-3"></a>[`scipy.interpolate.LSQUnivariateSpline(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-const"></a>[`scipy.interpolate.LSQUnivariateSpline(ext='const')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-extrapolate"></a>[`scipy.interpolate.LSQUnivariateSpline(ext='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-raise"></a>[`scipy.interpolate.LSQUnivariateSpline(ext='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list
- [ ] <a id="interpolate-lsqunivariatespline-ext-zeros"></a>[`scipy.interpolate.LSQUnivariateSpline(ext='zeros')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.html#scipy.interpolate.LSQUnivariateSpline) · list

<a id="section-interpolate-lsqunivariatespline-call"></a>

## [`scipy.interpolate.LSQUnivariateSpline.__call__`](../../objects/interpolate/LSQUnivariateSpline.md#interpolate-lsqunivariatespline-call)

- [ ] <a id="interpolate-lsqunivariatespline-call-ext-0"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-1"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-2"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-3"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-const"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext='const')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-extrapolate"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-raise"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list
- [ ] <a id="interpolate-lsqunivariatespline-call-ext-zeros"></a>[`scipy.interpolate.LSQUnivariateSpline.__call__(ext='zeros')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.LSQUnivariateSpline.__call__.html#scipy.interpolate.LSQUnivariateSpline.__call__) · list

<a id="section-interpolate-ppoly"></a>

## [`scipy.interpolate.PPoly`](../../reference/interpolate.md#interpolate-ppoly)

- [ ] <a id="interpolate-ppoly-extrapolate-none"></a>[`scipy.interpolate.PPoly(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.html#scipy.interpolate.PPoly) · declaration
- [ ] <a id="interpolate-ppoly-extrapolate-periodic"></a>[`scipy.interpolate.PPoly(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.html#scipy.interpolate.PPoly) · declaration

<a id="section-interpolate-ppoly-call"></a>

## [`scipy.interpolate.PPoly.__call__`](../../objects/interpolate/PPoly.md#interpolate-ppoly-call)

- [ ] <a id="interpolate-ppoly-call-extrapolate-none"></a>[`scipy.interpolate.PPoly.__call__(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.__call__.html#scipy.interpolate.PPoly.__call__) · declaration
- [ ] <a id="interpolate-ppoly-call-extrapolate-periodic"></a>[`scipy.interpolate.PPoly.__call__(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.__call__.html#scipy.interpolate.PPoly.__call__) · declaration

<a id="section-interpolate-ppoly-integrate"></a>

## [`scipy.interpolate.PPoly.integrate`](../../objects/interpolate/PPoly.md#interpolate-ppoly-integrate)

- [ ] <a id="interpolate-ppoly-integrate-extrapolate-none"></a>[`scipy.interpolate.PPoly.integrate(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.integrate.html#scipy.interpolate.PPoly.integrate) · declaration
- [ ] <a id="interpolate-ppoly-integrate-extrapolate-periodic"></a>[`scipy.interpolate.PPoly.integrate(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.integrate.html#scipy.interpolate.PPoly.integrate) · declaration

<a id="section-interpolate-ppoly-roots"></a>

## [`scipy.interpolate.PPoly.roots`](../../objects/interpolate/PPoly.md#interpolate-ppoly-roots)

- [ ] <a id="interpolate-ppoly-roots-extrapolate-none"></a>[`scipy.interpolate.PPoly.roots(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.roots.html#scipy.interpolate.PPoly.roots) · declaration
- [ ] <a id="interpolate-ppoly-roots-extrapolate-periodic"></a>[`scipy.interpolate.PPoly.roots(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.roots.html#scipy.interpolate.PPoly.roots) · declaration

<a id="section-interpolate-ppoly-solve"></a>

## [`scipy.interpolate.PPoly.solve`](../../objects/interpolate/PPoly.md#interpolate-ppoly-solve)

- [ ] <a id="interpolate-ppoly-solve-extrapolate-none"></a>[`scipy.interpolate.PPoly.solve(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.solve.html#scipy.interpolate.PPoly.solve) · declaration
- [ ] <a id="interpolate-ppoly-solve-extrapolate-periodic"></a>[`scipy.interpolate.PPoly.solve(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PPoly.solve.html#scipy.interpolate.PPoly.solve) · declaration

<a id="section-interpolate-pchipinterpolator"></a>

## [`scipy.interpolate.PchipInterpolator`](../../reference/interpolate.md#interpolate-pchipinterpolator)

- [ ] <a id="interpolate-pchipinterpolator-extrapolate-none"></a>[`scipy.interpolate.PchipInterpolator(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.html#scipy.interpolate.PchipInterpolator) · declaration
- [ ] <a id="interpolate-pchipinterpolator-extrapolate-periodic"></a>[`scipy.interpolate.PchipInterpolator(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.html#scipy.interpolate.PchipInterpolator) · declaration

<a id="section-interpolate-pchipinterpolator-call"></a>

## [`scipy.interpolate.PchipInterpolator.__call__`](../../objects/interpolate/PchipInterpolator.md#interpolate-pchipinterpolator-call)

- [ ] <a id="interpolate-pchipinterpolator-call-extrapolate-none"></a>[`scipy.interpolate.PchipInterpolator.__call__(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.__call__.html#scipy.interpolate.PchipInterpolator.__call__) · declaration
- [ ] <a id="interpolate-pchipinterpolator-call-extrapolate-periodic"></a>[`scipy.interpolate.PchipInterpolator.__call__(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.__call__.html#scipy.interpolate.PchipInterpolator.__call__) · declaration

<a id="section-interpolate-pchipinterpolator-integrate"></a>

## [`scipy.interpolate.PchipInterpolator.integrate`](../../objects/interpolate/PchipInterpolator.md#interpolate-pchipinterpolator-integrate)

- [ ] <a id="interpolate-pchipinterpolator-integrate-extrapolate-none"></a>[`scipy.interpolate.PchipInterpolator.integrate(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.integrate.html#scipy.interpolate.PchipInterpolator.integrate) · declaration
- [ ] <a id="interpolate-pchipinterpolator-integrate-extrapolate-periodic"></a>[`scipy.interpolate.PchipInterpolator.integrate(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.integrate.html#scipy.interpolate.PchipInterpolator.integrate) · declaration

<a id="section-interpolate-pchipinterpolator-roots"></a>

## [`scipy.interpolate.PchipInterpolator.roots`](../../objects/interpolate/PchipInterpolator.md#interpolate-pchipinterpolator-roots)

- [ ] <a id="interpolate-pchipinterpolator-roots-extrapolate-none"></a>[`scipy.interpolate.PchipInterpolator.roots(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.roots.html#scipy.interpolate.PchipInterpolator.roots) · declaration
- [ ] <a id="interpolate-pchipinterpolator-roots-extrapolate-periodic"></a>[`scipy.interpolate.PchipInterpolator.roots(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.roots.html#scipy.interpolate.PchipInterpolator.roots) · declaration

<a id="section-interpolate-pchipinterpolator-solve"></a>

## [`scipy.interpolate.PchipInterpolator.solve`](../../objects/interpolate/PchipInterpolator.md#interpolate-pchipinterpolator-solve)

- [ ] <a id="interpolate-pchipinterpolator-solve-extrapolate-none"></a>[`scipy.interpolate.PchipInterpolator.solve(extrapolate=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.solve.html#scipy.interpolate.PchipInterpolator.solve) · declaration
- [ ] <a id="interpolate-pchipinterpolator-solve-extrapolate-periodic"></a>[`scipy.interpolate.PchipInterpolator.solve(extrapolate='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.PchipInterpolator.solve.html#scipy.interpolate.PchipInterpolator.solve) · declaration

<a id="section-interpolate-rbfinterpolator"></a>

## [`scipy.interpolate.RBFInterpolator`](../../reference/interpolate.md#interpolate-rbfinterpolator)

- [ ] <a id="interpolate-rbfinterpolator-kernel-cubic"></a>[`scipy.interpolate.RBFInterpolator(kernel='cubic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-gaussian"></a>[`scipy.interpolate.RBFInterpolator(kernel='gaussian')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-inverse-multiquadric"></a>[`scipy.interpolate.RBFInterpolator(kernel='inverse_multiquadric')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-inverse-quadratic"></a>[`scipy.interpolate.RBFInterpolator(kernel='inverse_quadratic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-linear"></a>[`scipy.interpolate.RBFInterpolator(kernel='linear')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · condition · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-multiquadric"></a>[`scipy.interpolate.RBFInterpolator(kernel='multiquadric')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-quintic"></a>[`scipy.interpolate.RBFInterpolator(kernel='quintic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list
- [ ] <a id="interpolate-rbfinterpolator-kernel-thin-plate-spline"></a>[`scipy.interpolate.RBFInterpolator(kernel='thin_plate_spline')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.RBFInterpolator.html#scipy.interpolate.RBFInterpolator) · list

<a id="section-interpolate-regulargridinterpolator-call"></a>

## [`scipy.interpolate.RegularGridInterpolator.__call__`](../../objects/interpolate/RegularGridInterpolator.md#interpolate-regulargridinterpolator-call)

- [ ] <a id="interpolate-regulargridinterpolator-call-method-linear"></a>[`scipy.interpolate.RegularGridInterpolator.__call__(method='linear')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L448) · comparison · Implementation spelling
- [ ] <a id="interpolate-regulargridinterpolator-call-method-nearest"></a>[`scipy.interpolate.RegularGridInterpolator.__call__(method='nearest')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L465) · comparison · Implementation spelling

<a id="section-interpolate-univariatespline"></a>

## [`scipy.interpolate.UnivariateSpline`](../../reference/interpolate.md#interpolate-univariatespline)

- [ ] <a id="interpolate-univariatespline-ext-0"></a>[`scipy.interpolate.UnivariateSpline(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-1"></a>[`scipy.interpolate.UnivariateSpline(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-2"></a>[`scipy.interpolate.UnivariateSpline(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-3"></a>[`scipy.interpolate.UnivariateSpline(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-const"></a>[`scipy.interpolate.UnivariateSpline(ext='const')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-extrapolate"></a>[`scipy.interpolate.UnivariateSpline(ext='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-raise"></a>[`scipy.interpolate.UnivariateSpline(ext='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list
- [ ] <a id="interpolate-univariatespline-ext-zeros"></a>[`scipy.interpolate.UnivariateSpline(ext='zeros')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.html#scipy.interpolate.UnivariateSpline) · list

<a id="section-interpolate-univariatespline-call"></a>

## [`scipy.interpolate.UnivariateSpline.__call__`](../../objects/interpolate/UnivariateSpline.md#interpolate-univariatespline-call)

- [ ] <a id="interpolate-univariatespline-call-ext-0"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-1"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-2"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-3"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-const"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext='const')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-extrapolate"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-raise"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext='raise')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list
- [ ] <a id="interpolate-univariatespline-call-ext-zeros"></a>[`scipy.interpolate.UnivariateSpline.__call__(ext='zeros')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.UnivariateSpline.__call__.html#scipy.interpolate.UnivariateSpline.__call__) · list

<a id="section-interpolate-generate-knots"></a>

## [`scipy.interpolate.generate_knots`](../../reference/interpolate.md#interpolate-generate-knots)

- [ ] <a id="interpolate-generate-knots-bc-type-not-a-knot"></a>[`scipy.interpolate.generate_knots(bc_type='not-a-knot')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.generate_knots.html#scipy.interpolate.generate_knots) · list
- [ ] <a id="interpolate-generate-knots-bc-type-periodic"></a>[`scipy.interpolate.generate_knots(bc_type='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.generate_knots.html#scipy.interpolate.generate_knots) · comparison · list

<a id="section-interpolate-griddata"></a>

## [`scipy.interpolate.griddata`](../../reference/interpolate.md#interpolate-griddata)

- [ ] <a id="interpolate-griddata-method-cubic"></a>[`scipy.interpolate.griddata(method='cubic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.griddata.html#scipy.interpolate.griddata) · comparison · declaration
- [ ] <a id="interpolate-griddata-method-linear"></a>[`scipy.interpolate.griddata(method='linear')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.griddata.html#scipy.interpolate.griddata) · comparison · declaration · list
- [ ] <a id="interpolate-griddata-method-nearest"></a>[`scipy.interpolate.griddata(method='nearest')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.griddata.html#scipy.interpolate.griddata) · comparison · declaration · list

<a id="section-interpolate-interp1d"></a>

## [`scipy.interpolate.interp1d`](../../reference/interpolate.md#interpolate-interp1d)

- [ ] <a id="interpolate-interp1d-fill-value-extrapolate"></a>[`scipy.interpolate.interp1d(fill_value='extrapolate')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · condition
- [ ] <a id="interpolate-interp1d-kind-cubic"></a>[`scipy.interpolate.interp1d(kind='cubic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-linear"></a>[`scipy.interpolate.interp1d(kind='linear')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-nearest"></a>[`scipy.interpolate.interp1d(kind='nearest')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-nearest-up"></a>[`scipy.interpolate.interp1d(kind='nearest-up')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-next"></a>[`scipy.interpolate.interp1d(kind='next')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-previous"></a>[`scipy.interpolate.interp1d(kind='previous')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-quadratic"></a>[`scipy.interpolate.interp1d(kind='quadratic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-slinear"></a>[`scipy.interpolate.interp1d(kind='slinear')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description
- [ ] <a id="interpolate-interp1d-kind-zero"></a>[`scipy.interpolate.interp1d(kind='zero')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.interp1d.html#scipy.interpolate.interp1d) · comparison · description

<a id="section-interpolate-interp1d-init"></a>

## [`scipy.interpolate.interp1d.__init__`](../../objects/interpolate/interp1d.md#interpolate-interp1d-init)

- [ ] <a id="interpolate-interp1d-init-kind-cubic"></a>[`scipy.interpolate.interp1d.__init__(kind='cubic')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L312) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-linear"></a>[`scipy.interpolate.interp1d.__init__(kind='linear')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L354) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-nearest"></a>[`scipy.interpolate.interp1d.__init__(kind='nearest')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L358) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-nearest-up"></a>[`scipy.interpolate.interp1d.__init__(kind='nearest-up')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L366) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-next"></a>[`scipy.interpolate.interp1d.__init__(kind='next')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L385) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-previous"></a>[`scipy.interpolate.interp1d.__init__(kind='previous')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L374) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-quadratic"></a>[`scipy.interpolate.interp1d.__init__(kind='quadratic')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L312) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-slinear"></a>[`scipy.interpolate.interp1d.__init__(kind='slinear')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L312) · comparison · Implementation spelling
- [ ] <a id="interpolate-interp1d-init-kind-zero"></a>[`scipy.interpolate.interp1d.__init__(kind='zero')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L312) · comparison · Implementation spelling

<a id="section-interpolate-interpn"></a>

## [`scipy.interpolate.interpn`](../../reference/interpolate.md#interpolate-interpn)

- [ ] <a id="interpolate-interpn-method-cubic"></a>[`scipy.interpolate.interpn(method='cubic')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-cubic-legacy"></a>[`scipy.interpolate.interpn(method='cubic_legacy')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-linear"></a>[`scipy.interpolate.interpn(method='linear')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-nearest"></a>[`scipy.interpolate.interpn(method='nearest')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-pchip"></a>[`scipy.interpolate.interpn(method='pchip')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-quintic"></a>[`scipy.interpolate.interpn(method='quintic')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-quintic-legacy"></a>[`scipy.interpolate.interpn(method='quintic_legacy')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-slinear"></a>[`scipy.interpolate.interpn(method='slinear')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-slinear-legacy"></a>[`scipy.interpolate.interpn(method='slinear_legacy')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L785) · comparison · Implementation spelling
- [ ] <a id="interpolate-interpn-method-splinef2d"></a>[`scipy.interpolate.interpn(method='splinef2d')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L836) · comparison · Implementation spelling

<a id="section-interpolate-make-interp-spline"></a>

## [`scipy.interpolate.make_interp_spline`](../../reference/interpolate.md#interpolate-make-interp-spline)

- [ ] <a id="interpolate-make-interp-spline-bc-type-clamped"></a>[`scipy.interpolate.make_interp_spline(bc_type='clamped')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_interp_spline.html#scipy.interpolate.make_interp_spline) · list
- [ ] <a id="interpolate-make-interp-spline-bc-type-natural"></a>[`scipy.interpolate.make_interp_spline(bc_type='natural')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_interp_spline.html#scipy.interpolate.make_interp_spline) · list
- [ ] <a id="interpolate-make-interp-spline-bc-type-not-a-knot"></a>[`scipy.interpolate.make_interp_spline(bc_type='not-a-knot')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_interp_spline.html#scipy.interpolate.make_interp_spline) · comparison · list
- [ ] <a id="interpolate-make-interp-spline-bc-type-periodic"></a>[`scipy.interpolate.make_interp_spline(bc_type='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_interp_spline.html#scipy.interpolate.make_interp_spline) · comparison · list

<a id="section-interpolate-make-lsq-spline"></a>

## [`scipy.interpolate.make_lsq_spline`](../../reference/interpolate.md#interpolate-make-lsq-spline)

- [ ] <a id="interpolate-make-lsq-spline-method-norm-eq"></a>[`scipy.interpolate.make_lsq_spline(method='norm-eq')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_lsq_spline.html#scipy.interpolate.make_lsq_spline) · comparison · description
- [ ] <a id="interpolate-make-lsq-spline-method-qr"></a>[`scipy.interpolate.make_lsq_spline(method='qr')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_lsq_spline.html#scipy.interpolate.make_lsq_spline) · comparison · description

<a id="section-interpolate-make-splprep"></a>

## [`scipy.interpolate.make_splprep`](../../reference/interpolate.md#interpolate-make-splprep)

- [ ] <a id="interpolate-make-splprep-bc-type-not-a-knot"></a>[`scipy.interpolate.make_splprep(bc_type='not-a-knot')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_splprep.html#scipy.interpolate.make_splprep) · list
- [ ] <a id="interpolate-make-splprep-bc-type-periodic"></a>[`scipy.interpolate.make_splprep(bc_type='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_splprep.html#scipy.interpolate.make_splprep) · comparison · list

<a id="section-interpolate-make-splrep"></a>

## [`scipy.interpolate.make_splrep`](../../reference/interpolate.md#interpolate-make-splrep)

- [ ] <a id="interpolate-make-splrep-bc-type-not-a-knot"></a>[`scipy.interpolate.make_splrep(bc_type='not-a-knot')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_splrep.html#scipy.interpolate.make_splrep) · list
- [ ] <a id="interpolate-make-splrep-bc-type-periodic"></a>[`scipy.interpolate.make_splrep(bc_type='periodic')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.make_splrep.html#scipy.interpolate.make_splrep) · comparison · list

<a id="section-interpolate-splev"></a>

## [`scipy.interpolate.splev`](../../reference/interpolate.md#interpolate-splev)

- [ ] <a id="interpolate-splev-ext-0"></a>[`scipy.interpolate.splev(ext=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splev.html#scipy.interpolate.splev) · list
- [ ] <a id="interpolate-splev-ext-1"></a>[`scipy.interpolate.splev(ext=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splev.html#scipy.interpolate.splev) · list
- [ ] <a id="interpolate-splev-ext-2"></a>[`scipy.interpolate.splev(ext=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splev.html#scipy.interpolate.splev) · list
- [ ] <a id="interpolate-splev-ext-3"></a>[`scipy.interpolate.splev(ext=3)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splev.html#scipy.interpolate.splev) · list

<a id="section-interpolate-splrep"></a>

## [`scipy.interpolate.splrep`](../../reference/interpolate.md#interpolate-splrep)

- [ ] <a id="interpolate-splrep-task-1"></a>[`scipy.interpolate.splrep(task=-1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splrep.html#scipy.interpolate.splrep) · declaration
- [ ] <a id="interpolate-splrep-task-0"></a>[`scipy.interpolate.splrep(task=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splrep.html#scipy.interpolate.splrep) · declaration
- [ ] <a id="interpolate-splrep-task-1-5e8e8b99"></a>[`scipy.interpolate.splrep(task=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.interpolate.splrep.html#scipy.interpolate.splrep) · declaration
