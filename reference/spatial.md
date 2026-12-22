# Spatial algorithms and data structures (scipy.spatial)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/spatial.html) · [Audit guide](../guide.md)

[`scipy.spatial.distance`](spatial.distance.md) · [`scipy.spatial.transform`](spatial.transform.md)

Check coordinate axes, metrics and geometry on points with known distances. Distinguish exact degeneracy from numerical tolerance.

[Import paths](#section-import-paths) · [Nearest-neighbor queries](#section-nearest-neighbor-queries) · [Delaunay triangulation, convex hulls, and Voronoi diagrams](#section-delaunay-triangulation-convex-hulls-and-voronoi-diagrams) · [Plotting helpers](#section-plotting-helpers) · [Miscellaneous Functions](#section-miscellaneous-functions) · [Warnings / Errors used in scipy.spatial](#section-warnings-errors-used-in-scipy-spatial)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="spatial"></a>[`scipy.spatial`](https://docs.scipy.org/doc/scipy-1.18.0/reference/spatial.html#module-scipy.spatial)

<a id="section-nearest-neighbor-queries"></a>

## Nearest-neighbor queries

- [ ] <a id="spatial-kdtree"></a>[`scipy.spatial.KDTree`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.KDTree.html#scipy.spatial.KDTree) Compare search results with a full distance matrix, including ties, missing neighbors, periodic bounds and approximation guarantees. [Members](../objects/spatial/KDTree.md)
- [ ] <a id="spatial-ckdtree"></a>[`scipy.spatial.cKDTree`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.cKDTree.html#scipy.spatial.cKDTree) Compare search results with a full distance matrix, including ties, missing neighbors, periodic bounds and approximation guarantees. [Members](../objects/spatial/cKDTree.md)
- [ ] <a id="spatial-rectangle"></a>[`scipy.spatial.Rectangle`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.Rectangle.html#scipy.spatial.Rectangle) Check containment, split bounds and extremal point distances against the rectangle corners and projections. [Members](../objects/spatial/Rectangle.md)

<a id="section-delaunay-triangulation-convex-hulls-and-voronoi-diagrams"></a>

## Delaunay triangulation, convex hulls, and Voronoi diagrams

- [ ] <a id="spatial-delaunay"></a>[`scipy.spatial.Delaunay`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.Delaunay.html#scipy.spatial.Delaunay) Check simplex orientation, adjacency, barycentric coordinates and the empty circumsphere condition. [Members](../objects/spatial/Delaunay.md)
- [ ] <a id="spatial-convexhull"></a>[`scipy.spatial.ConvexHull`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.ConvexHull.html#scipy.spatial.ConvexHull) Verify facet equations on every input point and compare area and volume on a known polytope. [Members](../objects/spatial/ConvexHull.md)
- [ ] <a id="spatial-voronoi"></a>[`scipy.spatial.Voronoi`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.Voronoi.html#scipy.spatial.Voronoi) Compare region membership with nearest-site distance and trace unbounded ridges and duplicate points. [Members](../objects/spatial/Voronoi.md)
- [ ] <a id="spatial-sphericalvoronoi"></a>[`scipy.spatial.SphericalVoronoi`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.SphericalVoronoi.html#scipy.spatial.SphericalVoronoi) Check radius, cyclic ordering, equal vertex distances and the sum of region areas. [Members](../objects/spatial/SphericalVoronoi.md)
- [ ] <a id="spatial-halfspaceintersection"></a>[`scipy.spatial.HalfspaceIntersection`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.HalfspaceIntersection.html#scipy.spatial.HalfspaceIntersection) Substitute every vertex in the inequalities and check feasibility and active constraints. [Members](../objects/spatial/HalfspaceIntersection.md)

<a id="section-plotting-helpers"></a>

## Plotting helpers

- [ ] <a id="spatial-delaunay-plot-2d"></a>[`scipy.spatial.delaunay_plot_2d`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.delaunay_plot_2d.html#scipy.spatial.delaunay_plot_2d) Match plotted segments and markers to the geometric object. Check unbounded rays and supplied axes.
- [ ] <a id="spatial-convex-hull-plot-2d"></a>[`scipy.spatial.convex_hull_plot_2d`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.convex_hull_plot_2d.html#scipy.spatial.convex_hull_plot_2d) Match plotted segments and markers to the geometric object. Check unbounded rays and supplied axes.
- [ ] <a id="spatial-voronoi-plot-2d"></a>[`scipy.spatial.voronoi_plot_2d`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.voronoi_plot_2d.html#scipy.spatial.voronoi_plot_2d) Match plotted segments and markers to the geometric object. Check unbounded rays and supplied axes. [Inputs](../interfaces/inputs.md#spatial-voronoi-plot-2d-show-points)

<a id="section-miscellaneous-functions"></a>

## Miscellaneous Functions

- [ ] <a id="spatial-tsearch"></a>[`scipy.spatial.tsearch`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.tsearch.html#scipy.spatial.tsearch) Reconstruct the selected simplex using barycentric coordinates. Check faces and exterior points. [Array API](../interfaces/dispatch.md#spatial-tsearch-array-api)
- [ ] <a id="spatial-distance-matrix"></a>[`scipy.spatial.distance_matrix`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance_matrix.html#scipy.spatial.distance_matrix) Compare with explicit coordinate differences. Vary the norm order, broadcast shapes and memory threshold where supported. [Array API](../interfaces/dispatch.md#spatial-distance-matrix-array-api)
- [ ] <a id="spatial-minkowski-distance"></a>[`scipy.spatial.minkowski_distance`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.minkowski_distance.html#scipy.spatial.minkowski_distance) Compare with explicit coordinate differences. Vary the norm order, broadcast shapes and memory threshold where supported. [Array API](../interfaces/dispatch.md#spatial-minkowski-distance-array-api)
- [ ] <a id="spatial-minkowski-distance-p"></a>[`scipy.spatial.minkowski_distance_p`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.minkowski_distance_p.html#scipy.spatial.minkowski_distance_p) Compare with explicit coordinate differences. Vary the norm order, broadcast shapes and memory threshold where supported. [Array API](../interfaces/dispatch.md#spatial-minkowski-distance-p-array-api)
- [ ] <a id="spatial-procrustes"></a>[`scipy.spatial.procrustes`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.procrustes.html#scipy.spatial.procrustes) Verify centering, scale, orthogonal alignment and the sum of squared residuals. [Results](../interfaces/results/spatial.md#spatial-procrustes-result-0)
- [ ] <a id="spatial-geometric-slerp"></a>[`scipy.spatial.geometric_slerp`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.geometric_slerp.html#scipy.spatial.geometric_slerp) Check endpoint reproduction, constant radius and angular increments near coincident and antipodal points.

<a id="section-warnings-errors-used-in-scipy-spatial"></a>

## Warnings / Errors used in scipy.spatial

- [ ] <a id="spatial-qhullerror"></a>[`scipy.spatial.QhullError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.QhullError.html#scipy.spatial.QhullError) Exercise degenerate inputs and verify which geometry and option failures surface through the exception. [Members](../objects/spatial/QhullError.md)
