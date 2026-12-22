# `spatial.ckdtree`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`spatial/ckdtree/src/build.cxx`](#file-scipy-spatial-ckdtree-src-build-cxx) · [`spatial/ckdtree/src/ckdtree_decl.h`](#file-scipy-spatial-ckdtree-src-ckdtree_decl-h) · [`spatial/ckdtree/src/coo_entries.h`](#file-scipy-spatial-ckdtree-src-coo_entries-h) · [`spatial/ckdtree/src/count_neighbors.cxx`](#file-scipy-spatial-ckdtree-src-count_neighbors-cxx) · [`spatial/ckdtree/src/distance.h`](#file-scipy-spatial-ckdtree-src-distance-h) · [`spatial/ckdtree/src/distance_base.h`](#file-scipy-spatial-ckdtree-src-distance_base-h)

[`spatial/ckdtree/src/ordered_pair.h`](#file-scipy-spatial-ckdtree-src-ordered_pair-h) · [`spatial/ckdtree/src/query.cxx`](#file-scipy-spatial-ckdtree-src-query-cxx) · [`spatial/ckdtree/src/query_ball_point.cxx`](#file-scipy-spatial-ckdtree-src-query_ball_point-cxx) · [`spatial/ckdtree/src/query_ball_tree.cxx`](#file-scipy-spatial-ckdtree-src-query_ball_tree-cxx) · [`spatial/ckdtree/src/query_pairs.cxx`](#file-scipy-spatial-ckdtree-src-query_pairs-cxx) · [`spatial/ckdtree/src/rectangle.h`](#file-scipy-spatial-ckdtree-src-rectangle-h)

[`spatial/ckdtree/src/sparse_distances.cxx`](#file-scipy-spatial-ckdtree-src-sparse_distances-cxx)

<a id="file-scipy-spatial-ckdtree-src-build-cxx"></a>

## [`scipy/spatial/ckdtree/src/build.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/build.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-build-cxx-l20-tree-buffer-root"></a>[`tree_buffer_root`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/build.cxx#L20) · `macro` · L20
- [ ] <a id="scipy-spatial-ckdtree-src-build-cxx-l22-build"></a>[`build`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/build.cxx#L22) · `cpp` · L22
- [ ] <a id="scipy-spatial-ckdtree-src-build-cxx-l200-build-ckdtree"></a>[`build_ckdtree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/build.cxx#L200) · `cpp` · L200
- [ ] <a id="scipy-spatial-ckdtree-src-build-cxx-l208-add-weights"></a>[`add_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/build.cxx#L208) · `cpp` · L208
- [ ] <a id="scipy-spatial-ckdtree-src-build-cxx-l244-build-weights"></a>[`build_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/build.cxx#L244) · `cpp` · L244

<a id="file-scipy-spatial-ckdtree-src-ckdtree_decl-h"></a>

## [`scipy/spatial/ckdtree/src/ckdtree_decl.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/ckdtree_decl.h)

- [ ] <a id="scipy-spatial-ckdtree-src-ckdtree_decl-h-l12-ckdtree-fmin"></a>[`ckdtree_fmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/ckdtree_decl.h#L12) · `macro` · L12
- [ ] <a id="scipy-spatial-ckdtree-src-ckdtree_decl-h-l13-ckdtree-fmax"></a>[`ckdtree_fmax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/ckdtree_decl.h#L13) · `macro` · L13
- [ ] <a id="scipy-spatial-ckdtree-src-ckdtree_decl-h-l14-ckdtree-fabs"></a>[`ckdtree_fabs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/ckdtree_decl.h#L14) · `macro` · L14

<a id="file-scipy-spatial-ckdtree-src-coo_entries-h"></a>

## [`scipy/spatial/ckdtree/src/coo_entries.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/coo_entries.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-spatial-ckdtree-src-count_neighbors-cxx"></a>

## [`scipy/spatial/ckdtree/src/count_neighbors.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l31-traverse"></a>[`traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L31) · `cpp` · L31
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l180-count-neighbors"></a>[`count_neighbors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L180) · `cpp` · L180
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l188-handle"></a>[`HANDLE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L188) · `macro` · L188
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l215-unweighted-get-weight"></a>[`Unweighted::get_weight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L215) · `cpp` · L215
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l220-unweighted-get-weight"></a>[`Unweighted::get_weight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L220) · `cpp` · L220
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l228-count-neighbors-unweighted"></a>[`count_neighbors_unweighted`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L228) · `cpp` · L228
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l248-weighted-get-weight"></a>[`Weighted::get_weight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L248) · `cpp` · L248
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l255-weighted-get-weight"></a>[`Weighted::get_weight`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L255) · `cpp` · L255
- [ ] <a id="scipy-spatial-ckdtree-src-count_neighbors-cxx-l262-count-neighbors-weighted"></a>[`count_neighbors_weighted`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/count_neighbors.cxx#L262) · `cpp` · L262

<a id="file-scipy-spatial-ckdtree-src-distance-h"></a>

## [`scipy/spatial/ckdtree/src/distance.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h)

- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l5-plaindist1d-side-distance-from-min-max"></a>[`PlainDist1D::side_distance_from_min_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L5) · `cpp` · L5
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l23-plaindist1d-interval-interval"></a>[`PlainDist1D::interval_interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L23) · `cpp` · L23
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l38-plaindist1d-point-point"></a>[`PlainDist1D::point_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L38) · `cpp` · L38
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l55-sqeuclidean-distance-double"></a>[`sqeuclidean_distance_double`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L55) · `cpp` · L55
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l86-minkowskidistp2-point-point-p"></a>[`MinkowskiDistP2::point_point_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L86) · `cpp` · L86
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l97-boxdist1d-interval-interval-1d"></a>[`BoxDist1D::_interval_interval_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L97) · `cpp` · L97
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l174-boxdist1d-interval-interval"></a>[`BoxDist1D::interval_interval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L174) · `cpp` · L174
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l188-boxdist1d-point-point"></a>[`BoxDist1D::point_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L188) · `cpp` · L188
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l199-boxdist1d-wrap-position"></a>[`BoxDist1D::wrap_position`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L199) · `cpp` · L199
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l211-boxdist1d-side-distance-from-min-max"></a>[`BoxDist1D::side_distance_from_min_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L211) · `cpp` · L211
- [ ] <a id="scipy-spatial-ckdtree-src-distance-h-l261-boxdist1d-wrap-distance"></a>[`BoxDist1D::wrap_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance.h#L261) · `cpp` · L261

<a id="file-scipy-spatial-ckdtree-src-distance_base-h"></a>

## [`scipy/spatial/ckdtree/src/distance_base.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h)

- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l7-baseminkowskidistpp-interval-interval-p"></a>[`BaseMinkowskiDistPp::interval_interval_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L7) · `cpp` · L7
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l21-baseminkowskidistpp-rect-rect-p"></a>[`BaseMinkowskiDistPp::rect_rect_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L21) · `cpp` · L21
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l39-baseminkowskidistpp-point-point-p"></a>[`BaseMinkowskiDistPp::point_point_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L39) · `cpp` · L39
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l65-baseminkowskidistpp-distance-p"></a>[`BaseMinkowskiDistPp::distance_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L65) · `cpp` · L65
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l75-baseminkowskidistp1-interval-interval-p"></a>[`BaseMinkowskiDistP1::interval_interval_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L75) · `cpp` · L75
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l87-baseminkowskidistp1-rect-rect-p"></a>[`BaseMinkowskiDistP1::rect_rect_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L87) · `cpp` · L87
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l105-baseminkowskidistp1-point-point-p"></a>[`BaseMinkowskiDistP1::point_point_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L105) · `cpp` · L105
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l122-baseminkowskidistp1-distance-p"></a>[`BaseMinkowskiDistP1::distance_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L122) · `cpp` · L122
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l131-baseminkowskidistpinf-interval-interval-p"></a>[`BaseMinkowskiDistPinf::interval_interval_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L131) · `cpp` · L131
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l140-baseminkowskidistpinf-rect-rect-p"></a>[`BaseMinkowskiDistPinf::rect_rect_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L140) · `cpp` · L140
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l158-baseminkowskidistpinf-point-point-p"></a>[`BaseMinkowskiDistPinf::point_point_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L158) · `cpp` · L158
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l174-baseminkowskidistpinf-distance-p"></a>[`BaseMinkowskiDistPinf::distance_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L174) · `cpp` · L174
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l183-baseminkowskidistp2-interval-interval-p"></a>[`BaseMinkowskiDistP2::interval_interval_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L183) · `cpp` · L183
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l197-baseminkowskidistp2-rect-rect-p"></a>[`BaseMinkowskiDistP2::rect_rect_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L197) · `cpp` · L197
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l216-baseminkowskidistp2-point-point-p"></a>[`BaseMinkowskiDistP2::point_point_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L216) · `cpp` · L216
- [ ] <a id="scipy-spatial-ckdtree-src-distance_base-h-l234-baseminkowskidistp2-distance-p"></a>[`BaseMinkowskiDistP2::distance_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/distance_base.h#L234) · `cpp` · L234

<a id="file-scipy-spatial-ckdtree-src-ordered_pair-h"></a>

## [`scipy/spatial/ckdtree/src/ordered_pair.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/ordered_pair.h)

- [ ] <a id="scipy-spatial-ckdtree-src-ordered_pair-h-l12-add-ordered-pair"></a>[`add_ordered_pair`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/ordered_pair.h#L12) · `cpp` · L12

<a id="file-scipy-spatial-ckdtree-src-query-cxx"></a>

## [`scipy/spatial/ckdtree/src/query.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l38-heap-heap"></a>[`heap::heap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L38) · `cpp` · L38
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l43-heap-push"></a>[`heap::push`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L43) · `cpp` · L43
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l61-heap-peek"></a>[`heap::peek`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L61) · `cpp` · L61
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l63-heap-remove"></a>[`heap::remove`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L63) · `cpp` · L63
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l93-heap-pop"></a>[`heap::pop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L93) · `cpp` · L93
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l112-nodeinfo-side-distances"></a>[`nodeinfo::side_distances`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L112) · `cpp` · L112
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l117-nodeinfo-maxes"></a>[`nodeinfo::maxes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L117) · `cpp` · L117
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l120-nodeinfo-mins"></a>[`nodeinfo::mins`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L120) · `cpp` · L120
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l124-nodeinfo-init-box"></a>[`nodeinfo::init_box`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L124) · `cpp` · L124
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l129-nodeinfo-init-plain"></a>[`nodeinfo::init_plain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L129) · `cpp` · L129
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l135-nodeinfo-update-side-distance"></a>[`nodeinfo::update_side_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L135) · `cpp` · L135
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l160-nodeinfo-pool-nodeinfo-pool"></a>[`nodeinfo_pool::nodeinfo_pool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L160) · `cpp` · L160
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l170-nodeinfo-pool-nodeinfo-pool"></a>[`nodeinfo_pool::~nodeinfo_pool`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L170) · `cpp` · L170
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l175-nodeinfo-pool-allocate"></a>[`nodeinfo_pool::allocate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L175) · `cpp` · L175
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l193-query-single-point"></a>[`query_single_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L193) · `cpp` · L193
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l463-query-knn"></a>[`query_knn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L463) · `cpp` · L463
- [ ] <a id="scipy-spatial-ckdtree-src-query-cxx-l476-handle"></a>[`HANDLE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query.cxx#L476) · `macro` · L476

<a id="file-scipy-spatial-ckdtree-src-query_ball_point-cxx"></a>

## [`scipy/spatial/ckdtree/src/query_ball_point.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_point.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_point-cxx-l18-traverse-no-checking"></a>[`traverse_no_checking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_point.cxx#L18) · `cpp` · L18
- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_point-cxx-l47-traverse-checking"></a>[`traverse_checking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_point.cxx#L47) · `cpp` · L47
- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_point-cxx-l102-query-ball-point"></a>[`query_ball_point`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_point.cxx#L102) · `cpp` · L102
- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_point-cxx-l110-handle"></a>[`HANDLE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_point.cxx#L110) · `macro` · L110

<a id="file-scipy-spatial-ckdtree-src-query_ball_tree-cxx"></a>

## [`scipy/spatial/ckdtree/src/query_ball_tree.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_tree.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_tree-cxx-l18-traverse-no-checking"></a>[`traverse_no_checking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_tree.cxx#L18) · `cpp` · L18
- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_tree-cxx-l58-traverse-checking"></a>[`traverse_checking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_tree.cxx#L58) · `cpp` · L58
- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_tree-cxx-l166-query-ball-tree"></a>[`query_ball_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_tree.cxx#L166) · `cpp` · L166
- [ ] <a id="scipy-spatial-ckdtree-src-query_ball_tree-cxx-l172-handle"></a>[`HANDLE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_ball_tree.cxx#L172) · `macro` · L172

<a id="file-scipy-spatial-ckdtree-src-query_pairs-cxx"></a>

## [`scipy/spatial/ckdtree/src/query_pairs.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_pairs.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-query_pairs-cxx-l18-traverse-no-checking"></a>[`traverse_no_checking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_pairs.cxx#L18) · `cpp` · L18
- [ ] <a id="scipy-spatial-ckdtree-src-query_pairs-cxx-l76-traverse-checking"></a>[`traverse_checking`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_pairs.cxx#L76) · `cpp` · L76
- [ ] <a id="scipy-spatial-ckdtree-src-query_pairs-cxx-l188-query-pairs"></a>[`query_pairs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_pairs.cxx#L188) · `cpp` · L188
- [ ] <a id="scipy-spatial-ckdtree-src-query_pairs-cxx-l194-handle"></a>[`HANDLE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/query_pairs.cxx#L194) · `macro` · L194

<a id="file-scipy-spatial-ckdtree-src-rectangle-h"></a>

## [`scipy/spatial/ckdtree/src/rectangle.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h)

- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l24-rectangle-maxes"></a>[`Rectangle::maxes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L24) · `cpp` · L24
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l25-rectangle-mins"></a>[`Rectangle::mins`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L25) · `cpp` · L25
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l27-rectangle-rectangle"></a>[`Rectangle::Rectangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L27) · `cpp` · L27
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l37-rectangle-rectangle"></a>[`Rectangle::Rectangle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L37) · `cpp` · L37
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l111-rectrectdistancetracker-resize-stack"></a>[`RectRectDistanceTracker::_resize_stack`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L111) · `cpp` · L111
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l117-rectrectdistancetracker-rectrectdistancetracker-minmaxdist"></a>[`RectRectDistanceTracker::RectRectDistanceTracker<MinMaxDist>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L117) · `compiled` · L117
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l117-rectrectdistancetracker-rectrectdistancetracker"></a>[`RectRectDistanceTracker::RectRectDistanceTracker`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L117) · `cpp` · L117
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l166-rectrectdistancetracker-push"></a>[`RectRectDistanceTracker::push`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L166) · `cpp` · L166
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l223-rectrectdistancetracker-push-less-of"></a>[`RectRectDistanceTracker::push_less_of`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L223) · `cpp` · L223
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l228-rectrectdistancetracker-push-greater-of"></a>[`RectRectDistanceTracker::push_greater_of`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L228) · `cpp` · L228
- [ ] <a id="scipy-spatial-ckdtree-src-rectangle-h-l233-rectrectdistancetracker-pop"></a>[`RectRectDistanceTracker::pop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/rectangle.h#L233) · `cpp` · L233

<a id="file-scipy-spatial-ckdtree-src-sparse_distances-cxx"></a>

## [`scipy/spatial/ckdtree/src/sparse_distances.cxx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/sparse_distances.cxx)

- [ ] <a id="scipy-spatial-ckdtree-src-sparse_distances-cxx-l17-traverse"></a>[`traverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/sparse_distances.cxx#L17) · `cpp` · L17
- [ ] <a id="scipy-spatial-ckdtree-src-sparse_distances-cxx-l113-sparse-distance-matrix"></a>[`sparse_distance_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/sparse_distances.cxx#L113) · `cpp` · L113
- [ ] <a id="scipy-spatial-ckdtree-src-sparse_distances-cxx-l119-handle"></a>[`HANDLE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/ckdtree/src/sparse_distances.cxx#L119) · `macro` · L119
