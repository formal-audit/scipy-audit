# `spatial`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`spatial/__init__.py`](#file-scipy-spatial-__init__-py) · [`spatial/_ckdtree.pyx`](#file-scipy-spatial-_ckdtree-pyx) · [`spatial/_geometric_slerp.py`](#file-scipy-spatial-_geometric_slerp-py) · [`spatial/_hausdorff.pyx`](#file-scipy-spatial-_hausdorff-pyx) · [`spatial/_kdtree.py`](#file-scipy-spatial-_kdtree-py) · [`spatial/_plotutils.py`](#file-scipy-spatial-_plotutils-py)

[`spatial/_procrustes.py`](#file-scipy-spatial-_procrustes-py) · [`spatial/_qhull.pxd`](#file-scipy-spatial-_qhull-pxd) · [`spatial/_qhull.pyi`](#file-scipy-spatial-_qhull-pyi) · [`spatial/_qhull.pyx`](#file-scipy-spatial-_qhull-pyx) · [`spatial/_spherical_voronoi.py`](#file-scipy-spatial-_spherical_voronoi-py) · [`spatial/_voronoi.pyi`](#file-scipy-spatial-_voronoi-pyi)

[`spatial/_voronoi.pyx`](#file-scipy-spatial-_voronoi-pyx) · [`spatial/ckdtree.py`](#file-scipy-spatial-ckdtree-py) · [`spatial/distance.py`](#file-scipy-spatial-distance-py) · [`spatial/distance.pyi`](#file-scipy-spatial-distance-pyi) · [`spatial/kdtree.py`](#file-scipy-spatial-kdtree-py) · [`spatial/qhull.py`](#file-scipy-spatial-qhull-py)

[`spatial/qhull_misc.c`](#file-scipy-spatial-qhull_misc-c) · [`spatial/qhull_misc.h`](#file-scipy-spatial-qhull_misc-h) · [`spatial/setlist.pxd`](#file-scipy-spatial-setlist-pxd)

<a id="file-scipy-spatial-__init__-py"></a>

## [`scipy/spatial/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-spatial-_ckdtree-pyx"></a>

## [`scipy/spatial/_ckdtree.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx)

- [ ] <a id="scipy-spatial-_ckdtree-pyx-l159-coo-entries"></a>[`coo_entries`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L159) · `class` · L159
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l165-coo-entries-cinit"></a>[`coo_entries.__cinit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L165) · `cython` · L165
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l168-coo-entries-init"></a>[`coo_entries.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L168) · `cython` · L168
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l171-coo-entries-dealloc"></a>[`coo_entries.__dealloc__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L171) · `cython` · L171
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l180-coo-entries-ndarray"></a>[`coo_entries.ndarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L180) · `cython` · L180
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l204-coo-entries-dict"></a>[`coo_entries.dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L204) · `cython` · L204
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l223-coo-entries-coo-array"></a>[`coo_entries.coo_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L223) · `cython` · L223
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l229-coo-entries-dok-array"></a>[`coo_entries.dok_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L229) · `cython` · L229
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l232-coo-entries-coo-matrix"></a>[`coo_entries.coo_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L232) · `cython` · L232
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l238-coo-entries-dok-matrix"></a>[`coo_entries.dok_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L238) · `cython` · L238
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l245-ordered-pairs"></a>[`ordered_pairs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L245) · `class` · L245
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l251-ordered-pairs-cinit"></a>[`ordered_pairs.__cinit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L251) · `cython` · L251
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l254-ordered-pairs-init"></a>[`ordered_pairs.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L254) · `cython` · L254
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l257-ordered-pairs-dealloc"></a>[`ordered_pairs.__dealloc__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L257) · `cython` · L257
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l264-ordered-pairs-ndarray"></a>[`ordered_pairs.ndarray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L264) · `cython` · L264
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l286-ordered-pairs-set"></a>[`ordered_pairs.set`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L286) · `cython` · L286
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l305-ckdtreenode"></a>[`cKDTreeNode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L305) · `class` · L305
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l353-ckdtreenode-setup"></a>[`cKDTreeNode._setup`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L353) · `cython` · L353
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l376-ckdtreenode-data-points"></a>[`cKDTreeNode.data_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L376) · `property` · L376
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l377-ckdtreenode-data-points-get"></a>[`cKDTreeNode.data_points.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L377) · `cython` · L377
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l380-ckdtreenode-indices"></a>[`cKDTreeNode.indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L380) · `property` · L380
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l381-ckdtreenode-indices-get"></a>[`cKDTreeNode.indices.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L381) · `cython` · L381
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l388-get-num-workers"></a>[`get_num_workers`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L388) · `cython` · L388
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l411-init-pytree"></a>[`init_pytree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L411) · `cython` · L411
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l421-ckdtree"></a>[`cKDTree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L421) · `class` · L421
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l538-ckdtree-n"></a>[`cKDTree.n`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L538) · `property` · L538
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l539-ckdtree-n-get"></a>[`cKDTree.n.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L539) · `cython` · L539
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l541-ckdtree-m"></a>[`cKDTree.m`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L541) · `property` · L541
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l542-ckdtree-m-get"></a>[`cKDTree.m.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L542) · `cython` · L542
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l544-ckdtree-leafsize"></a>[`cKDTree.leafsize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L544) · `property` · L544
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l545-ckdtree-leafsize-get"></a>[`cKDTree.leafsize.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L545) · `cython` · L545
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l547-ckdtree-size"></a>[`cKDTree.size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L547) · `property` · L547
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l548-ckdtree-size-get"></a>[`cKDTree.size.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L548) · `cython` · L548
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l550-ckdtree-tree"></a>[`cKDTree.tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L550) · `property` · L550
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l552-ckdtree-tree-get"></a>[`cKDTree.tree.__get__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L552) · `cython` · L552
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l559-ckdtree-cinit"></a>[`cKDTree.__cinit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L559) · `cython` · L559
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l563-ckdtree-init"></a>[`cKDTree.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L563) · `cython` · L563
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l646-ckdtree-pre-init"></a>[`cKDTree._pre_init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L646) · `cython` · L646
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l661-ckdtree-post-init"></a>[`cKDTree._post_init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L661) · `cython` · L661
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l672-ckdtree-post-init-traverse"></a>[`cKDTree._post_init_traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L672) · `cython` · L672
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l686-ckdtree-dealloc"></a>[`cKDTree.__dealloc__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L686) · `cython` · L686
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l696-ckdtree-query"></a>[`cKDTree.query`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L696) · `cython` · L696
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l850-ckdtree-query-thread-func"></a>[`cKDTree.query._thread_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L850) · `cython` · L850
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l879-ckdtree-query-ball-point"></a>[`cKDTree.query_ball_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L879) · `cython` · L879
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l990-ckdtree-query-ball-point-thread-func"></a>[`cKDTree.query_ball_point._thread_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L990) · `cython` · L990
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1031-ckdtree-query-ball-tree"></a>[`cKDTree.query_ball_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1031) · `cython` · L1031
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1124-ckdtree-query-pairs"></a>[`cKDTree.query_pairs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1124) · `cython` · L1124
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1188-ckdtree-build-weights"></a>[`cKDTree._build_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1188) · `cython` · L1188
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1236-ckdtree-count-neighbors"></a>[`cKDTree.count_neighbors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1236) · `cython` · L1236
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1495-ckdtree-sparse-distance-matrix"></a>[`cKDTree.sparse_distance_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1495) · `cython` · L1495
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1604-ckdtree-getstate"></a>[`cKDTree.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1604) · `cython` · L1604
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1616-ckdtree-setstate"></a>[`cKDTree.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1616) · `cython` · L1616
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1641-run-threads"></a>[`_run_threads`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1641) · `cython` · L1641
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1659-num-points"></a>[`num_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1659) · `cython` · L1659
- [ ] <a id="scipy-spatial-_ckdtree-pyx-l1675-broadcast-contiguous"></a>[`broadcast_contiguous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_ckdtree.pyx#L1675) · `cython` · L1675

<a id="file-scipy-spatial-_geometric_slerp-py"></a>

## [`scipy/spatial/_geometric_slerp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_geometric_slerp.py)

- [ ] <a id="scipy-spatial-_geometric_slerp-py-l13-geometric-slerp"></a>[`_geometric_slerp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_geometric_slerp.py#L13) · `function` · L13
- [ ] <a id="scipy-spatial-_geometric_slerp-py-l33-geometric-slerp"></a>[`geometric_slerp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_geometric_slerp.py#L33) · `function` · L33

<a id="file-scipy-spatial-_hausdorff-pyx"></a>

## [`scipy/spatial/_hausdorff.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_hausdorff.pyx)

- [ ] <a id="scipy-spatial-_hausdorff-pyx-l24-directed-hausdorff"></a>[`directed_hausdorff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_hausdorff.pyx#L24) · `cython` · L24

<a id="file-scipy-spatial-_kdtree-py"></a>

## [`scipy/spatial/_kdtree.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py)

- [ ] <a id="scipy-spatial-_kdtree-py-l17-minkowski-distance-p"></a>[`minkowski_distance_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L17) · `function` · L17
- [ ] <a id="scipy-spatial-_kdtree-py-l79-minkowski-distance"></a>[`minkowski_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L79) · `function` · L79
- [ ] <a id="scipy-spatial-_kdtree-py-l123-rectangle"></a>[`Rectangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L123) · `class` · L123
- [ ] <a id="scipy-spatial-_kdtree-py-l149-rectangle-init"></a>[`Rectangle.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L149) · `method` · L149
- [ ] <a id="scipy-spatial-_kdtree-py-l155-rectangle-repr"></a>[`Rectangle.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L155) · `method` · L155
- [ ] <a id="scipy-spatial-_kdtree-py-l158-rectangle-volume"></a>[`Rectangle.volume`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L158) · `method` · L158
- [ ] <a id="scipy-spatial-_kdtree-py-l168-rectangle-split"></a>[`Rectangle.split`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L168) · `method` · L168
- [ ] <a id="scipy-spatial-_kdtree-py-l197-rectangle-min-distance-point"></a>[`Rectangle.min_distance_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L197) · `method` · L197
- [ ] <a id="scipy-spatial-_kdtree-py-l217-rectangle-max-distance-point"></a>[`Rectangle.max_distance_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L217) · `method` · L217
- [ ] <a id="scipy-spatial-_kdtree-py-l236-rectangle-min-distance-rectangle"></a>[`Rectangle.min_distance_rectangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L236) · `method` · L236
- [ ] <a id="scipy-spatial-_kdtree-py-l256-rectangle-max-distance-rectangle"></a>[`Rectangle.max_distance_rectangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L256) · `method` · L256
- [ ] <a id="scipy-spatial-_kdtree-py-l276-kdtree"></a>[`KDTree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L276) · `class` · L276
- [ ] <a id="scipy-spatial-_kdtree-py-l369-kdtree-node"></a>[`KDTree.node`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L369) · `class` · L369
- [ ] <a id="scipy-spatial-_kdtree-py-l371-kdtree-node-create"></a>[`KDTree.node._create`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L371) · `method` · L371
- [ ] <a id="scipy-spatial-_kdtree-py-l380-kdtree-node-init"></a>[`KDTree.node.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L380) · `method` · L380
- [ ] <a id="scipy-spatial-_kdtree-py-l385-kdtree-node-lt"></a>[`KDTree.node.__lt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L385) · `method` · L385
- [ ] <a id="scipy-spatial-_kdtree-py-l388-kdtree-node-gt"></a>[`KDTree.node.__gt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L388) · `method` · L388
- [ ] <a id="scipy-spatial-_kdtree-py-l391-kdtree-node-le"></a>[`KDTree.node.__le__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L391) · `method` · L391
- [ ] <a id="scipy-spatial-_kdtree-py-l394-kdtree-node-ge"></a>[`KDTree.node.__ge__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L394) · `method` · L394
- [ ] <a id="scipy-spatial-_kdtree-py-l397-kdtree-node-eq"></a>[`KDTree.node.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L397) · `method` · L397
- [ ] <a id="scipy-spatial-_kdtree-py-l400-kdtree-leafnode"></a>[`KDTree.leafnode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L400) · `class` · L400
- [ ] <a id="scipy-spatial-_kdtree-py-l402-kdtree-leafnode-idx"></a>[`KDTree.leafnode.idx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L402) · `method` · L402
- [ ] <a id="scipy-spatial-_kdtree-py-l406-kdtree-leafnode-children"></a>[`KDTree.leafnode.children`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L406) · `method` · L406
- [ ] <a id="scipy-spatial-_kdtree-py-l409-kdtree-innernode"></a>[`KDTree.innernode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L409) · `class` · L409
- [ ] <a id="scipy-spatial-_kdtree-py-l410-kdtree-innernode-init"></a>[`KDTree.innernode.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L410) · `method` · L410
- [ ] <a id="scipy-spatial-_kdtree-py-l417-kdtree-innernode-split-dim"></a>[`KDTree.innernode.split_dim`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L417) · `method` · L417
- [ ] <a id="scipy-spatial-_kdtree-py-l421-kdtree-innernode-split"></a>[`KDTree.innernode.split`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L421) · `method` · L421
- [ ] <a id="scipy-spatial-_kdtree-py-l425-kdtree-innernode-children"></a>[`KDTree.innernode.children`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L425) · `method` · L425
- [ ] <a id="scipy-spatial-_kdtree-py-l429-kdtree-tree"></a>[`KDTree.tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L429) · `method` · L429
- [ ] <a id="scipy-spatial-_kdtree-py-l435-kdtree-init"></a>[`KDTree.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L435) · `method` · L435
- [ ] <a id="scipy-spatial-_kdtree-py-l445-kdtree-query"></a>[`KDTree.query`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L445) · `method` · L445
- [ ] <a id="scipy-spatial-_kdtree-py-l562-kdtree-query-ball-point"></a>[`KDTree.query_ball_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L562) · `method` · L562
- [ ] <a id="scipy-spatial-_kdtree-py-l639-kdtree-query-ball-tree"></a>[`KDTree.query_ball_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L639) · `method` · L639
- [ ] <a id="scipy-spatial-_kdtree-py-l690-kdtree-query-pairs"></a>[`KDTree.query_pairs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L690) · `method` · L690
- [ ] <a id="scipy-spatial-_kdtree-py-l738-kdtree-count-neighbors"></a>[`KDTree.count_neighbors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L738) · `method` · L738
- [ ] <a id="scipy-spatial-_kdtree-py-l886-kdtree-sparse-distance-matrix"></a>[`KDTree.sparse_distance_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L886) · `method` · L886
- [ ] <a id="scipy-spatial-_kdtree-py-l962-distance-matrix"></a>[`distance_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L962) · `function` · L962

<a id="file-scipy-spatial-_plotutils-py"></a>

## [`scipy/spatial/_plotutils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_plotutils.py)

- [ ] <a id="scipy-spatial-_plotutils-py-l6-get-axes"></a>[`_get_axes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_plotutils.py#L6) · `function` · L6
- [ ] <a id="scipy-spatial-_plotutils-py-l12-adjust-bounds"></a>[`_adjust_bounds`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_plotutils.py#L12) · `function` · L12
- [ ] <a id="scipy-spatial-_plotutils-py-l20-delaunay-plot-2d"></a>[`delaunay_plot_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_plotutils.py#L20) · `function` · L20
- [ ] <a id="scipy-spatial-_plotutils-py-l78-convex-hull-plot-2d"></a>[`convex_hull_plot_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_plotutils.py#L78) · `function` · L78
- [ ] <a id="scipy-spatial-_plotutils-py-l138-voronoi-plot-2d"></a>[`voronoi_plot_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_plotutils.py#L138) · `function` · L138

<a id="file-scipy-spatial-_procrustes-py"></a>

## [`scipy/spatial/_procrustes.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_procrustes.py)

- [ ] <a id="scipy-spatial-_procrustes-py-l15-procrustes"></a>[`procrustes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_procrustes.py#L15) · `function` · L15

<a id="file-scipy-spatial-_qhull-pxd"></a>

## [`scipy/spatial/_qhull.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-spatial-_qhull-pyi"></a>

## [`scipy/spatial/_qhull.pyi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi)

- [ ] <a id="scipy-spatial-_qhull-pyi-l10-qhullerror"></a>[`QhullError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L10) · `stub` · L10
- [ ] <a id="scipy-spatial-_qhull-pyi-l14-qhull"></a>[`_Qhull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L14) · `stub` · L14
- [ ] <a id="scipy-spatial-_qhull-pyi-l17-qhull-ndim"></a>[`_Qhull.ndim`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L17) · `stub` · L17
- [ ] <a id="scipy-spatial-_qhull-pyi-l22-qhull-init"></a>[`_Qhull.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L22) · `stub` · L22
- [ ] <a id="scipy-spatial-_qhull-pyi-l32-qhull-check-active"></a>[`_Qhull.check_active`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L32) · `stub` · L32
- [ ] <a id="scipy-spatial-_qhull-pyi-l33-qhull-close"></a>[`_Qhull.close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L33) · `stub` · L33
- [ ] <a id="scipy-spatial-_qhull-pyi-l34-qhull-get-points"></a>[`_Qhull.get_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L34) · `stub` · L34
- [ ] <a id="scipy-spatial-_qhull-pyi-l35-qhull-add-points"></a>[`_Qhull.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L35) · `stub` · L35
- [ ] <a id="scipy-spatial-_qhull-pyi-l40-qhull-get-paraboloid-shift-scale"></a>[`_Qhull.get_paraboloid_shift_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L40) · `stub` · L40
- [ ] <a id="scipy-spatial-_qhull-pyi-l41-qhull-volume-area"></a>[`_Qhull.volume_area`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L41) · `stub` · L41
- [ ] <a id="scipy-spatial-_qhull-pyi-l42-qhull-triangulate"></a>[`_Qhull.triangulate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L42) · `stub` · L42
- [ ] <a id="scipy-spatial-_qhull-pyi-l43-qhull-get-simplex-facet-array"></a>[`_Qhull.get_simplex_facet_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L43) · `stub` · L43
- [ ] <a id="scipy-spatial-_qhull-pyi-l50-qhull-get-hull-points"></a>[`_Qhull.get_hull_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L50) · `stub` · L50
- [ ] <a id="scipy-spatial-_qhull-pyi-l51-qhull-get-hull-facets"></a>[`_Qhull.get_hull_facets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L51) · `stub` · L51
- [ ] <a id="scipy-spatial-_qhull-pyi-l55-qhull-get-voronoi-diagram"></a>[`_Qhull.get_voronoi_diagram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L55) · `stub` · L55
- [ ] <a id="scipy-spatial-_qhull-pyi-l62-qhull-get-extremes-2d"></a>[`_Qhull.get_extremes_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L62) · `stub` · L62
- [ ] <a id="scipy-spatial-_qhull-pyi-l64-get-barycentric-transforms"></a>[`_get_barycentric_transforms`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L64) · `stub` · L64
- [ ] <a id="scipy-spatial-_qhull-pyi-l70-qhulluser"></a>[`_QhullUser`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L70) · `stub` · L70
- [ ] <a id="scipy-spatial-_qhull-pyi-l76-qhulluser-init"></a>[`_QhullUser.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L76) · `stub` · L76
- [ ] <a id="scipy-spatial-_qhull-pyi-l77-qhulluser-close"></a>[`_QhullUser.close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L77) · `stub` · L77
- [ ] <a id="scipy-spatial-_qhull-pyi-l78-qhulluser-update"></a>[`_QhullUser._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L78) · `stub` · L78
- [ ] <a id="scipy-spatial-_qhull-pyi-l79-qhulluser-add-points"></a>[`_QhullUser._add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L79) · `stub` · L79
- [ ] <a id="scipy-spatial-_qhull-pyi-l86-delaunay"></a>[`Delaunay`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L86) · `stub` · L86
- [ ] <a id="scipy-spatial-_qhull-pyi-l98-delaunay-init"></a>[`Delaunay.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L98) · `stub` · L98
- [ ] <a id="scipy-spatial-_qhull-pyi-l105-delaunay-update"></a>[`Delaunay._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L105) · `stub` · L105
- [ ] <a id="scipy-spatial-_qhull-pyi-l106-delaunay-add-points"></a>[`Delaunay.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L106) · `stub` · L106
- [ ] <a id="scipy-spatial-_qhull-pyi-l112-delaunay-points"></a>[`Delaunay.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L112) · `stub` · L112
- [ ] <a id="scipy-spatial-_qhull-pyi-l114-delaunay-transform"></a>[`Delaunay.transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L114) · `stub` · L114
- [ ] <a id="scipy-spatial-_qhull-pyi-l116-delaunay-vertex-to-simplex"></a>[`Delaunay.vertex_to_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L116) · `stub` · L116
- [ ] <a id="scipy-spatial-_qhull-pyi-l118-delaunay-vertex-neighbor-vertices"></a>[`Delaunay.vertex_neighbor_vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L118) · `stub` · L118
- [ ] <a id="scipy-spatial-_qhull-pyi-l123-delaunay-convex-hull"></a>[`Delaunay.convex_hull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L123) · `stub` · L123
- [ ] <a id="scipy-spatial-_qhull-pyi-l124-delaunay-find-simplex"></a>[`Delaunay.find_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L124) · `stub` · L124
- [ ] <a id="scipy-spatial-_qhull-pyi-l130-delaunay-plane-distance"></a>[`Delaunay.plane_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L130) · `stub` · L130
- [ ] <a id="scipy-spatial-_qhull-pyi-l131-delaunay-lift-points"></a>[`Delaunay.lift_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L131) · `stub` · L131
- [ ] <a id="scipy-spatial-_qhull-pyi-l133-tsearch"></a>[`tsearch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L133) · `stub` · L133
- [ ] <a id="scipy-spatial-_qhull-pyi-l134-copy-docstr"></a>[`_copy_docstr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L134) · `stub` · L134
- [ ] <a id="scipy-spatial-_qhull-pyi-l136-convexhull"></a>[`ConvexHull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L136) · `stub` · L136
- [ ] <a id="scipy-spatial-_qhull-pyi-l146-convexhull-init"></a>[`ConvexHull.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L146) · `stub` · L146
- [ ] <a id="scipy-spatial-_qhull-pyi-l152-convexhull-update"></a>[`ConvexHull._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L152) · `stub` · L152
- [ ] <a id="scipy-spatial-_qhull-pyi-l153-convexhull-add-points"></a>[`ConvexHull.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L153) · `stub` · L153
- [ ] <a id="scipy-spatial-_qhull-pyi-l156-convexhull-points"></a>[`ConvexHull.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L156) · `stub` · L156
- [ ] <a id="scipy-spatial-_qhull-pyi-l158-convexhull-vertices"></a>[`ConvexHull.vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L158) · `stub` · L158
- [ ] <a id="scipy-spatial-_qhull-pyi-l160-voronoi"></a>[`Voronoi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L160) · `stub` · L160
- [ ] <a id="scipy-spatial-_qhull-pyi-l168-voronoi-init"></a>[`Voronoi.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L168) · `stub` · L168
- [ ] <a id="scipy-spatial-_qhull-pyi-l175-voronoi-update"></a>[`Voronoi._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L175) · `stub` · L175
- [ ] <a id="scipy-spatial-_qhull-pyi-l176-voronoi-add-points"></a>[`Voronoi.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L176) · `stub` · L176
- [ ] <a id="scipy-spatial-_qhull-pyi-l182-voronoi-points"></a>[`Voronoi.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L182) · `stub` · L182
- [ ] <a id="scipy-spatial-_qhull-pyi-l184-voronoi-ridge-dict"></a>[`Voronoi.ridge_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L184) · `stub` · L184
- [ ] <a id="scipy-spatial-_qhull-pyi-l186-halfspaceintersection"></a>[`HalfspaceIntersection`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L186) · `stub` · L186
- [ ] <a id="scipy-spatial-_qhull-pyi-l197-halfspaceintersection-init"></a>[`HalfspaceIntersection.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L197) · `stub` · L197
- [ ] <a id="scipy-spatial-_qhull-pyi-l204-halfspaceintersection-update"></a>[`HalfspaceIntersection._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L204) · `stub` · L204
- [ ] <a id="scipy-spatial-_qhull-pyi-l205-halfspaceintersection-add-halfspaces"></a>[`HalfspaceIntersection.add_halfspaces`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L205) · `stub` · L205
- [ ] <a id="scipy-spatial-_qhull-pyi-l211-halfspaceintersection-halfspaces"></a>[`HalfspaceIntersection.halfspaces`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L211) · `stub` · L211
- [ ] <a id="scipy-spatial-_qhull-pyi-l213-halfspaceintersection-dual-vertices"></a>[`HalfspaceIntersection.dual_vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyi#L213) · `stub` · L213

<a id="file-scipy-spatial-_qhull-pyx"></a>

## [`scipy/spatial/_qhull.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx)

- [ ] <a id="scipy-spatial-_qhull-pyx-l222-qhullerror"></a>[`QhullError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L222) · `class` · L222
- [ ] <a id="scipy-spatial-_qhull-pyx-l230-qhull"></a>[`_Qhull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L230) · `class` · L230
- [ ] <a id="scipy-spatial-_qhull-pyx-l256-qhull-init"></a>[`_Qhull.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L256) · `cython` · L256
- [ ] <a id="scipy-spatial-_qhull-pyx-l359-qhull-acquire-lock"></a>[`_Qhull.acquire_lock`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L359) · `cython` · L359
- [ ] <a id="scipy-spatial-_qhull-pyx-l363-qhull-release-lock"></a>[`_Qhull.release_lock`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L363) · `cython` · L363
- [ ] <a id="scipy-spatial-_qhull-pyx-l366-qhull-check-active"></a>[`_Qhull.check_active`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L366) · `cython` · L366
- [ ] <a id="scipy-spatial-_qhull-pyx-l370-qhull-dealloc"></a>[`_Qhull.__dealloc__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L370) · `cython` · L370
- [ ] <a id="scipy-spatial-_qhull-pyx-l394-qhull-close"></a>[`_Qhull.close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L394) · `cython` · L394
- [ ] <a id="scipy-spatial-_qhull-pyx-l424-qhull-get-points"></a>[`_Qhull.get_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L424) · `cython` · L424
- [ ] <a id="scipy-spatial-_qhull-pyx-l433-qhull-add-points"></a>[`_Qhull.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L433) · `cython` · L433
- [ ] <a id="scipy-spatial-_qhull-pyx-l509-qhull-get-paraboloid-shift-scale"></a>[`_Qhull.get_paraboloid_shift_scale`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L509) · `cython` · L509
- [ ] <a id="scipy-spatial-_qhull-pyx-l530-qhull-volume-area"></a>[`_Qhull.volume_area`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L530) · `cython` · L530
- [ ] <a id="scipy-spatial-_qhull-pyx-l550-qhull-triangulate"></a>[`_Qhull.triangulate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L550) · `cython` · L550
- [ ] <a id="scipy-spatial-_qhull-pyx-l561-qhull-get-simplex-facet-array"></a>[`_Qhull.get_simplex_facet_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L561) · `cython` · L561
- [ ] <a id="scipy-spatial-_qhull-pyx-l717-qhull-get-hull-points"></a>[`_Qhull.get_hull_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L717) · `cython` · L717
- [ ] <a id="scipy-spatial-_qhull-pyx-l763-qhull-get-hull-facets"></a>[`_Qhull.get_hull_facets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L763) · `cython` · L763
- [ ] <a id="scipy-spatial-_qhull-pyx-l827-qhull-get-voronoi-diagram"></a>[`_Qhull.get_voronoi_diagram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L827) · `cython` · L827
- [ ] <a id="scipy-spatial-_qhull-pyx-l971-qhull-get-extremes-2d"></a>[`_Qhull.get_extremes_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L971) · `cython` · L971
- [ ] <a id="scipy-spatial-_qhull-pyx-l1049-visit-voronoi"></a>[`_visit_voronoi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1049) · `cython` · L1049
- [ ] <a id="scipy-spatial-_qhull-pyx-l1086-qh-order-vertexneighbors-nd"></a>[`qh_order_vertexneighbors_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1086) · `cython` · L1086
- [ ] <a id="scipy-spatial-_qhull-pyx-l1098-get-barycentric-transforms"></a>[`_get_barycentric_transforms`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1098) · `cython` · L1098
- [ ] <a id="scipy-spatial-_qhull-pyx-l1201-matrix-norm1"></a>[`_matrix_norm1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1201) · `cython` · L1201
- [ ] <a id="scipy-spatial-_qhull-pyx-l1216-barycentric-inside"></a>[`_barycentric_inside`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1216) · `cython` · L1216
- [ ] <a id="scipy-spatial-_qhull-pyx-l1238-barycentric-coordinate-single"></a>[`_barycentric_coordinate_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1238) · `cython` · L1238
- [ ] <a id="scipy-spatial-_qhull-pyx-l1258-barycentric-coordinates"></a>[`_barycentric_coordinates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1258) · `cython` · L1258
- [ ] <a id="scipy-spatial-_qhull-pyx-l1277-lift-point"></a>[`_lift_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1277) · `cython` · L1277
- [ ] <a id="scipy-spatial-_qhull-pyx-l1286-distplane"></a>[`_distplane`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1286) · `cython` · L1286
- [ ] <a id="scipy-spatial-_qhull-pyx-l1302-is-point-fully-outside"></a>[`_is_point_fully_outside`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1302) · `cython` · L1302
- [ ] <a id="scipy-spatial-_qhull-pyx-l1315-find-simplex-bruteforce"></a>[`_find_simplex_bruteforce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1315) · `cython` · L1315
- [ ] <a id="scipy-spatial-_qhull-pyx-l1373-find-simplex-directed"></a>[`_find_simplex_directed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1373) · `cython` · L1373
- [ ] <a id="scipy-spatial-_qhull-pyx-l1474-find-simplex"></a>[`_find_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1474) · `cython` · L1474
- [ ] <a id="scipy-spatial-_qhull-pyx-l1590-qhulluser"></a>[`_QhullUser`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1590) · `class` · L1590
- [ ] <a id="scipy-spatial-_qhull-pyx-l1597-qhulluser-init"></a>[`_QhullUser.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1597) · `cython` · L1597
- [ ] <a id="scipy-spatial-_qhull-pyx-l1608-qhulluser-close"></a>[`_QhullUser.close`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1608) · `cython` · L1608
- [ ] <a id="scipy-spatial-_qhull-pyx-l1622-qhulluser-del"></a>[`_QhullUser.__del__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1622) · `cython` · L1622
- [ ] <a id="scipy-spatial-_qhull-pyx-l1625-qhulluser-update"></a>[`_QhullUser._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1625) · `cython` · L1625
- [ ] <a id="scipy-spatial-_qhull-pyx-l1632-qhulluser-add-points"></a>[`_QhullUser._add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1632) · `cython` · L1632
- [ ] <a id="scipy-spatial-_qhull-pyx-l1684-delaunay"></a>[`Delaunay`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1684) · `class` · L1684
- [ ] <a id="scipy-spatial-_qhull-pyx-l1870-delaunay-init"></a>[`Delaunay.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1870) · `cython` · L1870
- [ ] <a id="scipy-spatial-_qhull-pyx-l1895-delaunay-update"></a>[`Delaunay._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1895) · `cython` · L1895
- [ ] <a id="scipy-spatial-_qhull-pyx-l1911-delaunay-add-points"></a>[`Delaunay.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1911) · `cython` · L1911
- [ ] <a id="scipy-spatial-_qhull-pyx-l1914-delaunay-points"></a>[`Delaunay.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1914) · `cython` · L1914
- [ ] <a id="scipy-spatial-_qhull-pyx-l1918-delaunay-transform"></a>[`Delaunay.transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1918) · `cython` · L1918
- [ ] <a id="scipy-spatial-_qhull-pyx-l1942-delaunay-vertex-to-simplex"></a>[`Delaunay.vertex_to_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1942) · `cython` · L1942
- [ ] <a id="scipy-spatial-_qhull-pyx-l1977-delaunay-vertex-neighbor-vertices"></a>[`Delaunay.vertex_neighbor_vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L1977) · `cython` · L1977
- [ ] <a id="scipy-spatial-_qhull-pyx-l2017-delaunay-convex-hull"></a>[`Delaunay.convex_hull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2017) · `cython` · L2017
- [ ] <a id="scipy-spatial-_qhull-pyx-l2074-delaunay-find-simplex"></a>[`Delaunay.find_simplex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2074) · `cython` · L2074
- [ ] <a id="scipy-spatial-_qhull-pyx-l2155-delaunay-plane-distance"></a>[`Delaunay.plane_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2155) · `cython` · L2155
- [ ] <a id="scipy-spatial-_qhull-pyx-l2191-delaunay-lift-points"></a>[`Delaunay.lift_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2191) · `cython` · L2191
- [ ] <a id="scipy-spatial-_qhull-pyx-l2206-tsearch"></a>[`tsearch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2206) · `cython` · L2206
- [ ] <a id="scipy-spatial-_qhull-pyx-l2268-copy-docstr"></a>[`_copy_docstr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2268) · `cython` · L2268
- [ ] <a id="scipy-spatial-_qhull-pyx-l2281-get-delaunay-info"></a>[`_get_delaunay_info`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2281) · `cython` · L2281
- [ ] <a id="scipy-spatial-_qhull-pyx-l2332-convexhull"></a>[`ConvexHull`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2332) · `class` · L2332
- [ ] <a id="scipy-spatial-_qhull-pyx-l2486-convexhull-init"></a>[`ConvexHull.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2486) · `cython` · L2486
- [ ] <a id="scipy-spatial-_qhull-pyx-l2503-convexhull-update"></a>[`ConvexHull._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2503) · `cython` · L2503
- [ ] <a id="scipy-spatial-_qhull-pyx-l2536-convexhull-add-points"></a>[`ConvexHull.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2536) · `cython` · L2536
- [ ] <a id="scipy-spatial-_qhull-pyx-l2539-convexhull-points"></a>[`ConvexHull.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2539) · `cython` · L2539
- [ ] <a id="scipy-spatial-_qhull-pyx-l2543-convexhull-vertices"></a>[`ConvexHull.vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2543) · `cython` · L2543
- [ ] <a id="scipy-spatial-_qhull-pyx-l2555-voronoi"></a>[`Voronoi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2555) · `class` · L2555
- [ ] <a id="scipy-spatial-_qhull-pyx-l2668-voronoi-init"></a>[`Voronoi.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2668) · `cython` · L2668
- [ ] <a id="scipy-spatial-_qhull-pyx-l2693-voronoi-update"></a>[`Voronoi._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2693) · `cython` · L2693
- [ ] <a id="scipy-spatial-_qhull-pyx-l2702-voronoi-add-points"></a>[`Voronoi.add_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2702) · `cython` · L2702
- [ ] <a id="scipy-spatial-_qhull-pyx-l2705-voronoi-points"></a>[`Voronoi.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2705) · `cython` · L2705
- [ ] <a id="scipy-spatial-_qhull-pyx-l2709-voronoi-ridge-dict"></a>[`Voronoi.ridge_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2709) · `cython` · L2709
- [ ] <a id="scipy-spatial-_qhull-pyx-l2723-halfspaceintersection"></a>[`HalfspaceIntersection`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2723) · `class` · L2723
- [ ] <a id="scipy-spatial-_qhull-pyx-l2865-halfspaceintersection-init"></a>[`HalfspaceIntersection.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2865) · `cython` · L2865
- [ ] <a id="scipy-spatial-_qhull-pyx-l2891-halfspaceintersection-update"></a>[`HalfspaceIntersection._update`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2891) · `cython` · L2891
- [ ] <a id="scipy-spatial-_qhull-pyx-l2910-halfspaceintersection-add-halfspaces"></a>[`HalfspaceIntersection.add_halfspaces`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2910) · `cython` · L2910
- [ ] <a id="scipy-spatial-_qhull-pyx-l2962-halfspaceintersection-halfspaces"></a>[`HalfspaceIntersection.halfspaces`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2962) · `cython` · L2962
- [ ] <a id="scipy-spatial-_qhull-pyx-l2966-halfspaceintersection-dual-vertices"></a>[`HalfspaceIntersection.dual_vertices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2966) · `cython` · L2966

<a id="file-scipy-spatial-_spherical_voronoi-py"></a>

## [`scipy/spatial/_spherical_voronoi.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py)

- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l22-calculate-solid-angles"></a>[`calculate_solid_angles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L22) · `function` · L22
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l36-sphericalvoronoi"></a>[`SphericalVoronoi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L36) · `class` · L36
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l167-sphericalvoronoi-init"></a>[`SphericalVoronoi.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L167) · `method` · L167
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l198-sphericalvoronoi-calc-vertices-regions"></a>[`SphericalVoronoi._calc_vertices_regions`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L198) · `method` · L198
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l231-sphericalvoronoi-sort-vertices-of-regions"></a>[`SphericalVoronoi.sort_vertices_of_regions`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L231) · `method` · L231
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l263-sphericalvoronoi-calculate-areas-3d"></a>[`SphericalVoronoi._calculate_areas_3d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L263) · `method` · L263
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l301-sphericalvoronoi-calculate-areas-2d"></a>[`SphericalVoronoi._calculate_areas_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L301) · `method` · L301
- [ ] <a id="scipy-spatial-_spherical_voronoi-py-l318-sphericalvoronoi-calculate-areas"></a>[`SphericalVoronoi.calculate_areas`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_spherical_voronoi.py#L318) · `method` · L318

<a id="file-scipy-spatial-_voronoi-pyi"></a>

## [`scipy/spatial/_voronoi.pyi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_voronoi.pyi)

- [ ] <a id="scipy-spatial-_voronoi-pyi-l4-sort-vertices-of-regions"></a>[`sort_vertices_of_regions`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_voronoi.pyi#L4) · `stub` · L4

<a id="file-scipy-spatial-_voronoi-pyx"></a>

## [`scipy/spatial/_voronoi.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_voronoi.pyx)

- [ ] <a id="scipy-spatial-_voronoi-pyx-l22-sort-vertices-of-regions"></a>[`sort_vertices_of_regions`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_voronoi.pyx#L22) · `cython` · L22

<a id="file-scipy-spatial-ckdtree-py"></a>

## [`scipy/spatial/ckdtree.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree.py)

- [ ] <a id="scipy-spatial-ckdtree-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree.py#L11) · `function` · L11
- [ ] <a id="scipy-spatial-ckdtree-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree.py#L15) · `function` · L15

<a id="file-scipy-spatial-distance-py"></a>

## [`scipy/spatial/distance.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py)

- [ ] <a id="scipy-spatial-distance-py-l120-copy-array-if-base-present"></a>[`_copy_array_if_base_present`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L120) · `function` · L120
- [ ] <a id="scipy-spatial-distance-py-l127-correlation-cdist-wrap"></a>[`_correlation_cdist_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L127) · `function` · L127
- [ ] <a id="scipy-spatial-distance-py-l133-correlation-pdist-wrap"></a>[`_correlation_pdist_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L133) · `function` · L133
- [ ] <a id="scipy-spatial-distance-py-l138-convert-to-type"></a>[`_convert_to_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L138) · `function` · L138
- [ ] <a id="scipy-spatial-distance-py-l142-nbool-correspond-all"></a>[`_nbool_correspond_all`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L142) · `function` · L142
- [ ] <a id="scipy-spatial-distance-py-l166-nbool-correspond-ft-tf"></a>[`_nbool_correspond_ft_tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L166) · `function` · L166
- [ ] <a id="scipy-spatial-distance-py-l186-validate-cdist-input"></a>[`_validate_cdist_input`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L186) · `function` · L186
- [ ] <a id="scipy-spatial-distance-py-l202-validate-weight-with-size"></a>[`_validate_weight_with_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L202) · `function` · L202
- [ ] <a id="scipy-spatial-distance-py-l215-validate-hamming-kwargs"></a>[`_validate_hamming_kwargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L215) · `function` · L215
- [ ] <a id="scipy-spatial-distance-py-l226-validate-mahalanobis-kwargs"></a>[`_validate_mahalanobis_kwargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L226) · `function` · L226
- [ ] <a id="scipy-spatial-distance-py-l244-validate-minkowski-kwargs"></a>[`_validate_minkowski_kwargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L244) · `function` · L244
- [ ] <a id="scipy-spatial-distance-py-l255-validate-pdist-input"></a>[`_validate_pdist_input`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L255) · `function` · L255
- [ ] <a id="scipy-spatial-distance-py-l270-validate-seuclidean-kwargs"></a>[`_validate_seuclidean_kwargs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L270) · `function` · L270
- [ ] <a id="scipy-spatial-distance-py-l289-validate-vector"></a>[`_validate_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L289) · `function` · L289
- [ ] <a id="scipy-spatial-distance-py-l297-validate-weights"></a>[`_validate_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L297) · `function` · L297
- [ ] <a id="scipy-spatial-distance-py-l305-directed-hausdorff"></a>[`directed_hausdorff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L305) · `function` · L305
- [ ] <a id="scipy-spatial-distance-py-l433-minkowski"></a>[`minkowski`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L433) · `function` · L433
- [ ] <a id="scipy-spatial-distance-py-l504-euclidean"></a>[`euclidean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L504) · `function` · L504
- [ ] <a id="scipy-spatial-distance-py-l543-sqeuclidean"></a>[`sqeuclidean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L543) · `function` · L543
- [ ] <a id="scipy-spatial-distance-py-l595-correlation"></a>[`correlation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L595) · `function` · L595
- [ ] <a id="scipy-spatial-distance-py-l675-cosine"></a>[`cosine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L675) · `function` · L675
- [ ] <a id="scipy-spatial-distance-py-l720-hamming"></a>[`hamming`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L720) · `function` · L720
- [ ] <a id="scipy-spatial-distance-py-l778-jaccard"></a>[`jaccard`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L778) · `function` · L778
- [ ] <a id="scipy-spatial-distance-py-l900-seuclidean"></a>[`seuclidean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L900) · `function` · L900
- [ ] <a id="scipy-spatial-distance-py-l948-cityblock"></a>[`cityblock`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L948) · `function` · L948
- [ ] <a id="scipy-spatial-distance-py-l994-mahalanobis"></a>[`mahalanobis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L994) · `function` · L994
- [ ] <a id="scipy-spatial-distance-py-l1041-chebyshev"></a>[`chebyshev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1041) · `function` · L1041
- [ ] <a id="scipy-spatial-distance-py-l1102-braycurtis"></a>[`braycurtis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1102) · `function` · L1102
- [ ] <a id="scipy-spatial-distance-py-l1150-canberra"></a>[`canberra`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1150) · `function` · L1150
- [ ] <a id="scipy-spatial-distance-py-l1205-jensenshannon"></a>[`jensenshannon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1205) · `function` · L1205
- [ ] <a id="scipy-spatial-distance-py-l1293-yule"></a>[`yule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1293) · `function` · L1293
- [ ] <a id="scipy-spatial-distance-py-l1343-dice"></a>[`dice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1343) · `function` · L1343
- [ ] <a id="scipy-spatial-distance-py-l1408-rogerstanimoto"></a>[`rogerstanimoto`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1408) · `function` · L1408
- [ ] <a id="scipy-spatial-distance-py-l1458-russellrao"></a>[`russellrao`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1458) · `function` · L1458
- [ ] <a id="scipy-spatial-distance-py-l1515-sokalsneath"></a>[`sokalsneath`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1515) · `function` · L1515
- [ ] <a id="scipy-spatial-distance-py-l1584-cdistmetricwrapper"></a>[`CDistMetricWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1584) · `class` · L1584
- [ ] <a id="scipy-spatial-distance-py-l1587-cdistmetricwrapper-call"></a>[`CDistMetricWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1587) · `method` · L1587
- [ ] <a id="scipy-spatial-distance-py-l1611-pdistmetricwrapper"></a>[`PDistMetricWrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1611) · `class` · L1611
- [ ] <a id="scipy-spatial-distance-py-l1614-pdistmetricwrapper-call"></a>[`PDistMetricWrapper.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1614) · `method` · L1614
- [ ] <a id="scipy-spatial-distance-py-l1636-metricinfo"></a>[`MetricInfo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1636) · `class` · L1636
- [ ] <a id="scipy-spatial-distance-py-l1653-metricinfo-default-factory-lambda"></a>[`MetricInfo.default_factory=<lambda>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1653) · `lambda` · L1653
- [ ] <a id="scipy-spatial-distance-py-l1816-pdist"></a>[`pdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L1816) · `function` · L1816
- [ ] <a id="scipy-spatial-distance-py-l2110-np-pdist"></a>[`_np_pdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2110) · `function` · L2110
- [ ] <a id="scipy-spatial-distance-py-l2154-squareform"></a>[`squareform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2154) · `function` · L2154
- [ ] <a id="scipy-spatial-distance-py-l2307-is-valid-dm"></a>[`is_valid_dm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2307) · `function` · L2307
- [ ] <a id="scipy-spatial-distance-py-l2434-is-valid-y"></a>[`is_valid_y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2434) · `function` · L2434
- [ ] <a id="scipy-spatial-distance-py-l2503-num-obs-dm"></a>[`num_obs_dm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2503) · `function` · L2503
- [ ] <a id="scipy-spatial-distance-py-l2533-num-obs-y"></a>[`num_obs_y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2533) · `function` · L2533
- [ ] <a id="scipy-spatial-distance-py-l2571-prepare-out-argument"></a>[`_prepare_out_argument`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2571) · `function` · L2571
- [ ] <a id="scipy-spatial-distance-py-l2584-pdist-callable"></a>[`_pdist_callable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2584) · `function` · L2584
- [ ] <a id="scipy-spatial-distance-py-l2596-cdist-callable"></a>[`_cdist_callable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2596) · `function` · L2596
- [ ] <a id="scipy-spatial-distance-py-l2606-cdist"></a>[`cdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.py#L2606) · `function` · L2606

<a id="file-scipy-spatial-distance-pyi"></a>

## [`scipy/spatial/distance.pyi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi)

- [ ] <a id="scipy-spatial-distance-pyi-l10-metriccallback1"></a>[`_MetricCallback1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L10) · `stub` · L10
- [ ] <a id="scipy-spatial-distance-pyi-l11-metriccallback1-call"></a>[`_MetricCallback1.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L11) · `stub` · L11
- [ ] <a id="scipy-spatial-distance-pyi-l15-metriccallback2"></a>[`_MetricCallback2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L15) · `stub` · L15
- [ ] <a id="scipy-spatial-distance-pyi-l16-metriccallback2-call"></a>[`_MetricCallback2.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L16) · `stub` · L16
- [ ] <a id="scipy-spatial-distance-pyi-l48-braycurtis"></a>[`braycurtis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L48) · `stub` · L48
- [ ] <a id="scipy-spatial-distance-pyi-l52-canberra"></a>[`canberra`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L52) · `stub` · L52
- [ ] <a id="scipy-spatial-distance-pyi-l59-cdist"></a>[`cdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L59) · `stub` · L59
- [ ] <a id="scipy-spatial-distance-pyi-l71-cdist"></a>[`cdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L71) · `stub` · L71
- [ ] <a id="scipy-spatial-distance-pyi-l82-chebyshev"></a>[`chebyshev`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L82) · `stub` · L82
- [ ] <a id="scipy-spatial-distance-pyi-l88-cityblock"></a>[`cityblock`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L88) · `stub` · L88
- [ ] <a id="scipy-spatial-distance-pyi-l92-correlation"></a>[`correlation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L92) · `stub` · L92
- [ ] <a id="scipy-spatial-distance-pyi-l96-cosine"></a>[`cosine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L96) · `stub` · L96
- [ ] <a id="scipy-spatial-distance-pyi-l100-dice"></a>[`dice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L100) · `stub` · L100
- [ ] <a id="scipy-spatial-distance-pyi-l104-directed-hausdorff"></a>[`directed_hausdorff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L104) · `stub` · L104
- [ ] <a id="scipy-spatial-distance-pyi-l108-euclidean"></a>[`euclidean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L108) · `stub` · L108
- [ ] <a id="scipy-spatial-distance-pyi-l112-hamming"></a>[`hamming`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L112) · `stub` · L112
- [ ] <a id="scipy-spatial-distance-pyi-l116-is-valid-dm"></a>[`is_valid_dm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L116) · `stub` · L116
- [ ] <a id="scipy-spatial-distance-pyi-l124-is-valid-y"></a>[`is_valid_y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L124) · `stub` · L124
- [ ] <a id="scipy-spatial-distance-pyi-l131-jaccard"></a>[`jaccard`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L131) · `stub` · L131
- [ ] <a id="scipy-spatial-distance-pyi-l135-jensenshannon"></a>[`jensenshannon`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L135) · `stub` · L135
- [ ] <a id="scipy-spatial-distance-pyi-l139-mahalanobis"></a>[`mahalanobis`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L139) · `stub` · L139
- [ ] <a id="scipy-spatial-distance-pyi-l143-minkowski"></a>[`minkowski`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L143) · `stub` · L143
- [ ] <a id="scipy-spatial-distance-pyi-l147-num-obs-dm"></a>[`num_obs_dm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L147) · `stub` · L147
- [ ] <a id="scipy-spatial-distance-pyi-l149-num-obs-y"></a>[`num_obs_y`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L149) · `stub` · L149
- [ ] <a id="scipy-spatial-distance-pyi-l153-pdist"></a>[`pdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L153) · `stub` · L153
- [ ] <a id="scipy-spatial-distance-pyi-l164-pdist"></a>[`pdist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L164) · `stub` · L164
- [ ] <a id="scipy-spatial-distance-pyi-l172-seuclidean"></a>[`seuclidean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L172) · `stub` · L172
- [ ] <a id="scipy-spatial-distance-pyi-l176-sokalsneath"></a>[`sokalsneath`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L176) · `stub` · L176
- [ ] <a id="scipy-spatial-distance-pyi-l180-sqeuclidean"></a>[`sqeuclidean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L180) · `stub` · L180
- [ ] <a id="scipy-spatial-distance-pyi-l184-squareform"></a>[`squareform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L184) · `stub` · L184
- [ ] <a id="scipy-spatial-distance-pyi-l190-rogerstanimoto"></a>[`rogerstanimoto`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L190) · `stub` · L190
- [ ] <a id="scipy-spatial-distance-pyi-l194-russellrao"></a>[`russellrao`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L194) · `stub` · L194
- [ ] <a id="scipy-spatial-distance-pyi-l198-yule"></a>[`yule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/distance.pyi#L198) · `stub` · L198

<a id="file-scipy-spatial-kdtree-py"></a>

## [`scipy/spatial/kdtree.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/kdtree.py)

- [ ] <a id="scipy-spatial-kdtree-py-l18-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/kdtree.py#L18) · `function` · L18
- [ ] <a id="scipy-spatial-kdtree-py-l22-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/kdtree.py#L22) · `function` · L22

<a id="file-scipy-spatial-qhull-py"></a>

## [`scipy/spatial/qhull.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull.py)

- [ ] <a id="scipy-spatial-qhull-py-l18-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull.py#L18) · `function` · L18
- [ ] <a id="scipy-spatial-qhull-py-l22-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull.py#L22) · `function` · L22

<a id="file-scipy-spatial-qhull_misc-c"></a>

## [`scipy/spatial/qhull_misc.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull_misc.c)

- [ ] <a id="scipy-spatial-qhull_misc-c-l8-qh-new-qhull-scipy"></a>[`qh_new_qhull_scipy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull_misc.c#L8) · `c` · L8

<a id="file-scipy-spatial-qhull_misc-h"></a>

## [`scipy/spatial/qhull_misc.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull_misc.h)

- [ ] <a id="scipy-spatial-qhull_misc-h-l10-qhull-misc-lib-check"></a>[`qhull_misc_lib_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/qhull_misc.h#L10) · `macro` · L10

<a id="file-scipy-spatial-setlist-pxd"></a>

## [`scipy/spatial/setlist.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/setlist.pxd)

- [ ] <a id="scipy-spatial-setlist-pxd-l23-init"></a>[`init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/setlist.pxd#L23) · `cython` · L23
- [ ] <a id="scipy-spatial-setlist-pxd-l60-free"></a>[`free`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/setlist.pxd#L60) · `cython` · L60
- [ ] <a id="scipy-spatial-setlist-pxd-l76-add"></a>[`add`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/setlist.pxd#L76) · `cython` · L76
- [ ] <a id="scipy-spatial-setlist-pxd-l104-tocsr"></a>[`tocsr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/setlist.pxd#L104) · `cython` · L104
