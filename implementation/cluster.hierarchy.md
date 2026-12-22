# `cluster.hierarchy`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`cluster/hierarchy/__init__.py`](#file-scipy-cluster-hierarchy-__init__-py) · [`cluster/hierarchy/_hierarchy.pyx`](#file-scipy-cluster-hierarchy-_hierarchy-pyx) · [`cluster/hierarchy/_hierarchy_distance_update.pxi`](#file-scipy-cluster-hierarchy-_hierarchy_distance_update-pxi) · [`cluster/hierarchy/_hierarchy_impl.py`](#file-scipy-cluster-hierarchy-_hierarchy_impl-py) · [`cluster/hierarchy/_optimal_leaf_ordering.pyx`](#file-scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx) · [`cluster/hierarchy/_structures.pxi`](#file-scipy-cluster-hierarchy-_structures-pxi)

<a id="file-scipy-cluster-hierarchy-__init__-py"></a>

## [`scipy/cluster/hierarchy/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-cluster-hierarchy-_hierarchy-pyx"></a>

## [`scipy/cluster/hierarchy/_hierarchy.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx)

- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l20-condensed-index"></a>[`condensed_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L20) · `cython` · L20
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l32-is-visited"></a>[`is_visited`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L32) · `cython` · L32
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l39-set-visited"></a>[`set_visited`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L39) · `cython` · L39
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l46-calculate-cluster-sizes"></a>[`calculate_cluster_sizes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L46) · `cython` · L46
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l77-cluster-dist"></a>[`cluster_dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L77) · `cython` · L77
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l98-cluster-in"></a>[`cluster_in`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L98) · `cython` · L98
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l122-cluster-maxclust-dist"></a>[`cluster_maxclust_dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L122) · `cython` · L122
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l144-cluster-maxclust-monocrit"></a>[`cluster_maxclust_monocrit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L144) · `cython` · L144
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l237-cluster-monocrit"></a>[`cluster_monocrit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L237) · `cython` · L237
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l306-cophenetic-distances"></a>[`cophenetic_distances`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L306) · `cython` · L306
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l381-get-max-rfield-for-each-cluster"></a>[`get_max_Rfield_for_each_cluster`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L381) · `cython` · L381
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l446-get-max-dist-for-each-cluster"></a>[`get_max_dist_for_each_cluster`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L446) · `cython` · L446
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l505-inconsistent"></a>[`inconsistent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L505) · `cython` · L505
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l588-leaders"></a>[`leaders`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L588) · `cython` · L588
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l686-linkage"></a>[`linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L686) · `cython` · L686
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l768-find-min-dist"></a>[`find_min_dist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L768) · `cython` · L768
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l792-fast-linkage"></a>[`fast_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L792) · `cython` · L792
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l924-nn-chain"></a>[`nn_chain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L924) · `cython` · L924
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1032-mst-single-linkage"></a>[`mst_single_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1032) · `cython` · L1032
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1090-linkageunionfind"></a>[`LinkageUnionFind`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1090) · `class` · L1090
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1096-linkageunionfind-init"></a>[`LinkageUnionFind.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1096) · `cython` · L1096
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1101-linkageunionfind-merge"></a>[`LinkageUnionFind.merge`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1101) · `cython` · L1101
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1109-linkageunionfind-find"></a>[`LinkageUnionFind.find`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1109) · `cython` · L1109
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1121-label"></a>[`label`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1121) · `cython` · L1121
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy-pyx-l1136-prelist"></a>[`prelist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy.pyx#L1136) · `cython` · L1136

<a id="file-scipy-cluster-hierarchy-_hierarchy_distance_update-pxi"></a>

## [`scipy/cluster/hierarchy/_hierarchy_distance_update.pxi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi)

- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l30-single"></a>[`_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L30) · `cython` · L30
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l35-complete"></a>[`_complete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L35) · `cython` · L35
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l40-average"></a>[`_average`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L40) · `cython` · L40
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l45-centroid"></a>[`_centroid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L45) · `cython` · L45
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l52-median"></a>[`_median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L52) · `cython` · L52
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l57-ward"></a>[`_ward`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L57) · `cython` · L57
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_distance_update-pxi-l65-weighted"></a>[`_weighted`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_distance_update.pxi#L65) · `cython` · L65

<a id="file-scipy-cluster-hierarchy-_hierarchy_impl-py"></a>

## [`scipy/cluster/hierarchy/_hierarchy_impl.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py)

- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l66-clusterwarning"></a>[`ClusterWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L66) · `class` · L66
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l73-warning"></a>[`_warning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L73) · `function` · L73
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l77-int-floor"></a>[`_int_floor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L77) · `function` · L77
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l89-single"></a>[`single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L89) · `function` · L89
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l168-complete"></a>[`complete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L168) · `function` · L168
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l251-average"></a>[`average`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L251) · `function` · L251
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l334-weighted"></a>[`weighted`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L334) · `function` · L334
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l420-centroid"></a>[`centroid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L420) · `function` · L420
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l523-median"></a>[`median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L523) · `function` · L523
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l623-ward"></a>[`ward`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L623) · `function` · L623
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l723-linkage"></a>[`linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · `function` · L723
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l955-linkage-cy-linkage"></a>[`linkage.cy_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L955) · `nested` · L955
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l977-clusternode"></a>[`ClusterNode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L977) · `class` · L977
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1008-clusternode-init"></a>[`ClusterNode.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1008) · `method` · L1008
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1029-clusternode-lt"></a>[`ClusterNode.__lt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1029) · `method` · L1029
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1035-clusternode-gt"></a>[`ClusterNode.__gt__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1035) · `method` · L1035
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1041-clusternode-eq"></a>[`ClusterNode.__eq__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1041) · `method` · L1041
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1047-clusternode-get-id"></a>[`ClusterNode.get_id`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1047) · `method` · L1047
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1063-clusternode-get-count"></a>[`ClusterNode.get_count`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1063) · `method` · L1063
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1077-clusternode-get-left"></a>[`ClusterNode.get_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1077) · `method` · L1077
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1090-clusternode-get-right"></a>[`ClusterNode.get_right`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1090) · `method` · L1090
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1103-clusternode-is-leaf"></a>[`ClusterNode.is_leaf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1103) · `method` · L1103
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1115-clusternode-pre-order-lambda-31"></a>[`ClusterNode.pre_order.<lambda:31>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1115) · `lambda` · L1115
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1115-clusternode-pre-order"></a>[`ClusterNode.pre_order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1115) · `method` · L1115
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1182-order-cluster-tree"></a>[`_order_cluster_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1182) · `function` · L1182
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1211-cut-tree"></a>[`cut_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1211) · `function` · L1211
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1299-to-tree"></a>[`to_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1299) · `function` · L1299
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1403-optimal-leaf-ordering"></a>[`optimal_leaf_ordering`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1403) · `function` · L1403
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1467-optimal-leaf-ordering-cy-optimal-leaf-ordering"></a>[`optimal_leaf_ordering.cy_optimal_leaf_ordering`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1467) · `nested` · L1467
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1480-cophenet"></a>[`cophenet`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1480) · `function` · L1480
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1592-cophenet-cy-cophenet"></a>[`cophenet.cy_cophenet`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1592) · `nested` · L1592
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1623-inconsistent"></a>[`inconsistent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1623) · `function` · L1623
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1686-inconsistent-cy-inconsistent"></a>[`inconsistent.cy_inconsistent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1686) · `nested` · L1686
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1700-from-mlab-linkage"></a>[`from_mlab_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1700) · `function` · L1700
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1794-from-mlab-linkage-cy-from-mlab-linkage"></a>[`from_mlab_linkage.cy_from_mlab_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1794) · `nested` · L1794
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1814-to-mlab-linkage"></a>[`to_mlab_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1814) · `function` · L1814
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1899-is-monotonic"></a>[`is_monotonic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1899) · `function` · L1899
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l1986-is-valid-im"></a>[`is_valid_im`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1986) · `function` · L1986
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2085-is-valid-im"></a>[`_is_valid_im`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2085) · `function` · L2085
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2124-is-valid-linkage"></a>[`is_valid_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2124) · `function` · L2124
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2221-is-valid-linkage"></a>[`_is_valid_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2221) · `function` · L2221
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2267-lazy-valid-checks"></a>[`_lazy_valid_checks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2267) · `function` · L2267
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2321-num-obs-linkage"></a>[`num_obs_linkage`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2321) · `function` · L2321
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2361-correspond"></a>[`correspond`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2361) · `function` · L2361
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2420-fcluster"></a>[`fcluster`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2420) · `function` · L2420
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2604-fclusterdata"></a>[`fclusterdata`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2604) · `function` · L2604
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2706-leaves-list"></a>[`leaves_list`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2706) · `function` · L2706
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2758-leaves-list-cy-leaves-list"></a>[`leaves_list.cy_leaves_list`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2758) · `nested` · L2758
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2787-remove-dups"></a>[`_remove_dups`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2787) · `function` · L2787
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2802-get-tick-text-size"></a>[`_get_tick_text_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2802) · `function` · L2802
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2808-get-tick-rotation"></a>[`_get_tick_rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2808) · `function` · L2808
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2814-plot-dendrogram"></a>[`_plot_dendrogram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2814) · `function` · L2814
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l2954-set-link-color-palette"></a>[`set_link_color_palette`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2954) · `function` · L2954
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3025-dendrogram"></a>[`dendrogram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3025) · `function` · L3025
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3400-get-leaves-color-list"></a>[`_get_leaves_color_list`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3400) · `function` · L3400
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3417-append-singleton-leaf-node"></a>[`_append_singleton_leaf_node`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3417) · `function` · L3417
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3443-append-nonsingleton-leaf-node"></a>[`_append_nonsingleton_leaf_node`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3443) · `function` · L3443
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3461-append-contraction-marks"></a>[`_append_contraction_marks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3461) · `function` · L3461
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3468-append-contraction-marks-sub"></a>[`_append_contraction_marks_sub`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3468) · `function` · L3468
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3477-dendrogram-calculate-info"></a>[`_dendrogram_calculate_info`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3477) · `function` · L3477
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3708-is-isomorphic"></a>[`is_isomorphic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3708) · `function` · L3708
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3798-maxdists"></a>[`maxdists`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3798) · `function` · L3798
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3875-maxdists-cy-maxdists"></a>[`maxdists.cy_maxdists`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3875) · `nested` · L3875
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3888-maxinconsts"></a>[`maxinconsts`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3888) · `function` · L3888
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3973-maxinconsts-cy-maxinconsts"></a>[`maxinconsts.cy_maxinconsts`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3973) · `nested` · L3973
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l3988-maxrstat"></a>[`maxRstat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3988) · `function` · L3988
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l4081-maxrstat-cy-maxrstat"></a>[`maxRstat.cy_maxRstat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L4081) · `nested` · L4081
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l4098-leaders"></a>[`leaders`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L4098) · `function` · L4098
- [ ] <a id="scipy-cluster-hierarchy-_hierarchy_impl-py-l4218-leaders-cy-leaders"></a>[`leaders.cy_leaders`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L4218) · `nested` · L4218

<a id="file-scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx"></a>

## [`scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx)

- [ ] <a id="scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx-l36-dual-swap"></a>[`dual_swap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx#L36) · `cython` · L36
- [ ] <a id="scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx-l54-simultaneous-sort"></a>[`_simultaneous_sort`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx#L54) · `cython` · L54
- [ ] <a id="scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx-l121-sort-m-slice"></a>[`_sort_M_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx#L121) · `cython` · L121
- [ ] <a id="scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx-l142-identify-swaps"></a>[`identify_swaps`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx#L142) · `cython` · L142
- [ ] <a id="scipy-cluster-hierarchy-_optimal_leaf_ordering-pyx-l376-optimal-leaf-ordering"></a>[`optimal_leaf_ordering`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_optimal_leaf_ordering.pyx#L376) · `cython` · L376

<a id="file-scipy-cluster-hierarchy-_structures-pxi"></a>

## [`scipy/cluster/hierarchy/_structures.pxi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi)

- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l10-heap"></a>[`Heap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L10) · `class` · L10
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l33-heap-init"></a>[`Heap.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L33) · `cython` · L33
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l45-heap-get-min"></a>[`Heap.get_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L45) · `cython` · L45
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l48-heap-remove-min"></a>[`Heap.remove_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L48) · `cython` · L48
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l53-heap-change-value"></a>[`Heap.change_value`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L53) · `cython` · L53
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l62-heap-sift-up"></a>[`Heap.sift_up`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L62) · `cython` · L62
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l69-heap-sift-down"></a>[`Heap.sift_down`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L69) · `cython` · L69
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l83-heap-left-child"></a>[`Heap.left_child`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L83) · `cython` · L83
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l87-heap-parent"></a>[`Heap.parent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L87) · `cython` · L87
- [ ] <a id="scipy-cluster-hierarchy-_structures-pxi-l91-heap-swap"></a>[`Heap.swap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_structures.pxi#L91) · `cython` · L91
