# Parameter choices for `scipy.spatial`

[All topics](../../README.md) · [Audit guide](../../guide.md)

[Choices by topic](README.md) · [Evidence](../choices.csv) · [Comparison sites](../comparisons.csv)

A value from an implementation comparison may be internal or rejected. Check the surrounding branch and the public documentation before treating it as accepted input.

[scipy.spatial.KDTree.query_pairs](#section-spatial-kdtree-query-pairs) · [scipy.spatial.KDTree.sparse_distance_matrix](#section-spatial-kdtree-sparse-distance-matrix) · [scipy.spatial.cKDTree.query_pairs](#section-spatial-ckdtree-query-pairs) · [scipy.spatial.cKDTree.sparse_distance_matrix](#section-spatial-ckdtree-sparse-distance-matrix) · [scipy.spatial.distance.squareform](#section-spatial-distance-squareform) · [scipy.spatial.transform.Rotation.create_group](#section-spatial-transform-rotation-create-group) · [scipy.spatial.transform.Rotation.random](#section-spatial-transform-rotation-random) · [scipy.spatial.transform.RotationSpline.__call__](#section-spatial-transform-rotationspline-call)

<a id="section-spatial-kdtree-query-pairs"></a>

## [`scipy.spatial.KDTree.query_pairs`](../../objects/spatial/KDTree.md#spatial-kdtree-query-pairs)

- [ ] <a id="spatial-kdtree-query-pairs-output-type-ndarray"></a>[`scipy.spatial.KDTree.query_pairs(output_type='ndarray')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.KDTree.query_pairs.html#scipy.spatial.KDTree.query_pairs) · condition

<a id="section-spatial-kdtree-sparse-distance-matrix"></a>

## [`scipy.spatial.KDTree.sparse_distance_matrix`](../../objects/spatial/KDTree.md#spatial-kdtree-sparse-distance-matrix)

- [ ] <a id="spatial-kdtree-sparse-distance-matrix-output-type-ndarray"></a>[`scipy.spatial.KDTree.sparse_distance_matrix(output_type='ndarray')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.KDTree.sparse_distance_matrix.html#scipy.spatial.KDTree.sparse_distance_matrix) · condition

<a id="section-spatial-ckdtree-query-pairs"></a>

## [`scipy.spatial.cKDTree.query_pairs`](../../objects/spatial/cKDTree.md#spatial-ckdtree-query-pairs)

- [ ] <a id="spatial-ckdtree-query-pairs-output-type-ndarray"></a>[`scipy.spatial.cKDTree.query_pairs(output_type='ndarray')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.cKDTree.query_pairs.html#scipy.spatial.cKDTree.query_pairs) · condition

<a id="section-spatial-ckdtree-sparse-distance-matrix"></a>

## [`scipy.spatial.cKDTree.sparse_distance_matrix`](../../objects/spatial/cKDTree.md#spatial-ckdtree-sparse-distance-matrix)

- [ ] <a id="spatial-ckdtree-sparse-distance-matrix-output-type-ndarray"></a>[`scipy.spatial.cKDTree.sparse_distance_matrix(output_type='ndarray')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.cKDTree.sparse_distance_matrix.html#scipy.spatial.cKDTree.sparse_distance_matrix) · condition

<a id="section-spatial-distance-squareform"></a>

## [`scipy.spatial.distance.squareform`](../../reference/spatial.distance.md#spatial-distance-squareform)

- [ ] <a id="spatial-distance-squareform-force-no"></a>[`scipy.spatial.distance.squareform(force='no')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L184) · typing
- [ ] <a id="spatial-distance-squareform-force-tomatrix"></a>[`scipy.spatial.distance.squareform(force='tomatrix')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L184) · comparison · typing
- [ ] <a id="spatial-distance-squareform-force-tovector"></a>[`scipy.spatial.distance.squareform(force='tovector')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L184) · comparison · typing

<a id="section-spatial-transform-rotation-create-group"></a>

## [`scipy.spatial.transform.Rotation.create_group`](../../objects/spatial.transform/Rotation.md#spatial-transform-rotation-create-group)

- [ ] <a id="spatial-transform-rotation-create-group-axis-x"></a>[`scipy.spatial.transform.Rotation.create_group(axis='X')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-axis-y"></a>[`scipy.spatial.transform.Rotation.create_group(axis='Y')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-axis-z"></a>[`scipy.spatial.transform.Rotation.create_group(axis='Z')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-group-cn"></a>[`scipy.spatial.transform.Rotation.create_group(group='Cn')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-group-dn"></a>[`scipy.spatial.transform.Rotation.create_group(group='Dn')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-group-i"></a>[`scipy.spatial.transform.Rotation.create_group(group='I')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-group-o"></a>[`scipy.spatial.transform.Rotation.create_group(group='O')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description
- [ ] <a id="spatial-transform-rotation-create-group-group-t"></a>[`scipy.spatial.transform.Rotation.create_group(group='T')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.create_group.html#scipy.spatial.transform.Rotation.create_group) · description

<a id="section-spatial-transform-rotation-random"></a>

## [`scipy.spatial.transform.Rotation.random`](../../objects/spatial.transform/Rotation.md#spatial-transform-rotation-random)

- [ ] <a id="spatial-transform-rotation-random-rng-none"></a>[`scipy.spatial.transform.Rotation.random(rng=None)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.Rotation.random.html#scipy.spatial.transform.Rotation.random) · declaration

<a id="section-spatial-transform-rotationspline-call"></a>

## [`scipy.spatial.transform.RotationSpline.__call__`](../../objects/spatial.transform/RotationSpline.md#spatial-transform-rotationspline-call)

- [ ] <a id="spatial-transform-rotationspline-call-order-0"></a>[`scipy.spatial.transform.RotationSpline.__call__(order=0)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.RotationSpline.__call__.html#scipy.spatial.transform.RotationSpline.__call__) · declaration
- [ ] <a id="spatial-transform-rotationspline-call-order-1"></a>[`scipy.spatial.transform.RotationSpline.__call__(order=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.RotationSpline.__call__.html#scipy.spatial.transform.RotationSpline.__call__) · declaration
- [ ] <a id="spatial-transform-rotationspline-call-order-2"></a>[`scipy.spatial.transform.RotationSpline.__call__(order=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.transform.RotationSpline.__call__.html#scipy.spatial.transform.RotationSpline.__call__) · declaration
