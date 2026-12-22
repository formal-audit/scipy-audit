# `sparse.csgraph`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`sparse/csgraph/__init__.py`](#file-scipy-sparse-csgraph-__init__-py) · [`sparse/csgraph/_flow.pyx`](#file-scipy-sparse-csgraph-_flow-pyx) · [`sparse/csgraph/_laplacian.py`](#file-scipy-sparse-csgraph-_laplacian-py) · [`sparse/csgraph/_matching.pyx`](#file-scipy-sparse-csgraph-_matching-pyx) · [`sparse/csgraph/_min_spanning_tree.pyx`](#file-scipy-sparse-csgraph-_min_spanning_tree-pyx) · [`sparse/csgraph/_reordering.pyx`](#file-scipy-sparse-csgraph-_reordering-pyx)

[`sparse/csgraph/_shortest_path.pyx`](#file-scipy-sparse-csgraph-_shortest_path-pyx) · [`sparse/csgraph/_tools.pyx`](#file-scipy-sparse-csgraph-_tools-pyx) · [`sparse/csgraph/_traversal.pyx`](#file-scipy-sparse-csgraph-_traversal-pyx) · [`sparse/csgraph/_validation.py`](#file-scipy-sparse-csgraph-_validation-py) · [`sparse/csgraph/parameters.pxi`](#file-scipy-sparse-csgraph-parameters-pxi)

<a id="file-scipy-sparse-csgraph-__init__-py"></a>

## [`scipy/sparse/csgraph/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-sparse-csgraph-_flow-pyx"></a>

## [`scipy/sparse/csgraph/_flow.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx)

- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l16-maximumflowresult"></a>[`MaximumFlowResult`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L16) · `class` · L16
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l27-maximumflowresult-init"></a>[`MaximumFlowResult.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L27) · `cython` · L27
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l31-maximumflowresult-repr"></a>[`MaximumFlowResult.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L31) · `cython` · L31
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l35-maximum-flow"></a>[`maximum_flow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L35) · `cython` · L35
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l286-add-reverse-edges"></a>[`_add_reverse_edges`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L286) · `cython` · L286
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l366-make-edge-pointers"></a>[`_make_edge_pointers`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L366) · `cython` · L366
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l375-make-tails"></a>[`_make_tails`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L375) · `cython` · L375
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l387-edmonds-karp"></a>[`_edmonds_karp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L387) · `cython` · L387
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l492-build-level-graph"></a>[`_build_level_graph`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L492) · `cython` · L492
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l550-augment-paths"></a>[`_augment_paths`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L550) · `cython` · L550
- [ ] <a id="scipy-sparse-csgraph-_flow-pyx-l629-dinic"></a>[`_dinic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_flow.pyx#L629) · `cython` · L629

<a id="file-scipy-sparse-csgraph-_laplacian-py"></a>

## [`scipy/sparse/csgraph/_laplacian.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py)

- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l13-laplacian"></a>[`laplacian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L13) · `function` · L13
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l376-setdiag-dense"></a>[`_setdiag_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L376) · `function` · L376
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l381-laplace"></a>[`_laplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L381) · `function` · L381
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l382-laplace-lambda-12"></a>[`_laplace.<lambda:12>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L382) · `lambda` · L382
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l385-laplace-normed"></a>[`_laplace_normed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L385) · `function` · L385
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l387-laplace-normed-lambda-12"></a>[`_laplace_normed.<lambda:12>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L387) · `lambda` · L387
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l390-laplace-sym"></a>[`_laplace_sym`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L390) · `function` · L390
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l392-laplace-sym-lambda-9"></a>[`_laplace_sym.<lambda:9>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L392) · `lambda` · L392
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l398-laplace-normed-sym"></a>[`_laplace_normed_sym`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L398) · `function` · L398
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l400-laplace-normed-sym-lambda-12"></a>[`_laplace_normed_sym.<lambda:12>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L400) · `lambda` · L400
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l403-linearoperator"></a>[`_linearoperator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L403) · `function` · L403
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l407-laplacian-sparse-flo"></a>[`_laplacian_sparse_flo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L407) · `function` · L407
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l449-laplacian-sparse"></a>[`_laplacian_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L449) · `function` · L449
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l487-laplacian-dense-flo"></a>[`_laplacian_dense_flo`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L487) · `function` · L487
- [ ] <a id="scipy-sparse-csgraph-_laplacian-py-l532-laplacian-dense"></a>[`_laplacian_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_laplacian.py#L532) · `function` · L532

<a id="file-scipy-sparse-csgraph-_matching-pyx"></a>

## [`scipy/sparse/csgraph/_matching.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx)

- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l18-maximum-bipartite-matching"></a>[`maximum_bipartite_matching`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L18) · `cython` · L18
- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l150-hopcroft-karp"></a>[`_hopcroft_karp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L150) · `cython` · L150
- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l290-min-weight-full-bipartite-matching"></a>[`min_weight_full_bipartite_matching`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L290) · `cython` · L290
- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l537-lapjvsp"></a>[`_lapjvsp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L537) · `cython` · L537
- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l726-lapjvsp-single-l"></a>[`_lapjvsp_single_l`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L726) · `cython` · L726
- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l820-lapjvsp-update-dual"></a>[`_lapjvsp_update_dual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L820) · `cython` · L820
- [ ] <a id="scipy-sparse-csgraph-_matching-pyx-l830-lapjvsp-update-assignments"></a>[`_lapjvsp_update_assignments`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_matching.pyx#L830) · `cython` · L830

<a id="file-scipy-sparse-csgraph-_min_spanning_tree-pyx"></a>

## [`scipy/sparse/csgraph/_min_spanning_tree.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_min_spanning_tree.pyx)

- [ ] <a id="scipy-sparse-csgraph-_min_spanning_tree-pyx-l16-minimum-spanning-tree"></a>[`minimum_spanning_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_min_spanning_tree.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-sparse-csgraph-_min_spanning_tree-pyx-l138-min-spanning-tree"></a>[`_min_spanning_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_min_spanning_tree.pyx#L138) · `cython` · L138

<a id="file-scipy-sparse-csgraph-_reordering-pyx"></a>

## [`scipy/sparse/csgraph/_reordering.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_reordering.pyx)

- [ ] <a id="scipy-sparse-csgraph-_reordering-pyx-l16-reverse-cuthill-mckee"></a>[`reverse_cuthill_mckee`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_reordering.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-sparse-csgraph-_reordering-pyx-l86-node-degrees"></a>[`_node_degrees`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_reordering.pyx#L86) · `cython` · L86
- [ ] <a id="scipy-sparse-csgraph-_reordering-pyx-l107-reverse-cuthill-mckee"></a>[`_reverse_cuthill_mckee`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_reordering.pyx#L107) · `cython` · L107
- [ ] <a id="scipy-sparse-csgraph-_reordering-pyx-l177-structural-rank"></a>[`structural_rank`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_reordering.pyx#L177) · `cython` · L177

<a id="file-scipy-sparse-csgraph-_shortest_path-pyx"></a>

## [`scipy/sparse/csgraph/_shortest_path.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx)

- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l42-negativecycleerror"></a>[`NegativeCycleError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L42) · `class` · L42
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l51-negativecycleerror-init"></a>[`NegativeCycleError.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L51) · `cython` · L51
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l55-shortest-path"></a>[`shortest_path`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L55) · `cython` · L55
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l294-floyd-warshall"></a>[`floyd_warshall`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L294) · `cython` · L294
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l416-floyd-warshall"></a>[`_floyd_warshall`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L416) · `cython` · L416
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l487-dijkstra"></a>[`dijkstra`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L487) · `cython` · L487
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l734-dijkstra-scan-heap"></a>[`_dijkstra_scan_heap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L734) · `cython` · L734
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l769-dijkstra"></a>[`_dijkstra`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L769) · `cython` · L769
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l835-dijkstra-multi-separate"></a>[`_dijkstra_multi_separate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L835) · `cython` · L835
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l874-bellman-ford"></a>[`bellman_ford`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L874) · `cython` · L874
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1026-bellman-ford-directed"></a>[`_bellman_ford_directed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1026) · `cython` · L1026
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1068-bellman-ford-undirected"></a>[`_bellman_ford_undirected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1068) · `cython` · L1068
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1115-johnson"></a>[`johnson`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1115) · `cython` · L1115
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1307-johnson-add-weights"></a>[`_johnson_add_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1307) · `cython` · L1307
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1323-johnson-directed"></a>[`_johnson_directed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1323) · `cython` · L1323
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1357-johnson-undirected"></a>[`_johnson_undirected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1357) · `cython` · L1357
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1397-yen"></a>[`yen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1397) · `cython` · L1397
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1584-yen-compare-distance"></a>[`_yen_compare_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1584) · `cython` · L1584
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1588-yencandidatepaths"></a>[`_YenCandidatePaths`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1588) · `class` · L1588
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1593-yencandidatepaths-cinit"></a>[`_YenCandidatePaths.__cinit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1593) · `cython` · L1593
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1597-yencandidatepaths-insert-path"></a>[`_YenCandidatePaths.insert_path`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1597) · `cython` · L1597
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1636-yencandidatepaths-min-distance"></a>[`_YenCandidatePaths.min_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1636) · `cython` · L1636
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1641-yencandidatepaths-max-distance"></a>[`_YenCandidatePaths.max_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1641) · `cython` · L1641
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1646-yencandidatepaths-pop-path-to-memory-view"></a>[`_YenCandidatePaths.pop_path_to_memory_view`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1646) · `cython` · L1646
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1671-yencandidatepaths-empty"></a>[`_YenCandidatePaths.empty`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1671) · `cython` · L1671
- [ ] <a id="scipy-sparse-csgraph-_shortest_path-pyx-l1675-yen"></a>[`_yen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_shortest_path.pyx#L1675) · `cython` · L1675

<a id="file-scipy-sparse-csgraph-_tools-pyx"></a>

## [`scipy/sparse/csgraph/_tools.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx)

- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l18-csgraph-from-masked"></a>[`csgraph_from_masked`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L18) · `cython` · L18
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l83-csgraph-masked-from-dense"></a>[`csgraph_masked_from_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L83) · `cython` · L83
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l175-csgraph-from-dense"></a>[`csgraph_from_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L175) · `cython` · L175
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l226-csgraph-to-dense"></a>[`csgraph_to_dense`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L226) · `cython` · L226
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l344-csgraph-to-masked"></a>[`csgraph_to_masked`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L344) · `cython` · L344
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l393-populate-graph"></a>[`_populate_graph`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L393) · `cython` · L393
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l418-reconstruct-path"></a>[`reconstruct_path`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L418) · `cython` · L418
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l532-construct-dist-matrix"></a>[`construct_dist_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L532) · `cython` · L532
- [ ] <a id="scipy-sparse-csgraph-_tools-pyx-l632-construct-dist-matrix"></a>[`_construct_dist_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_tools.pyx#L632) · `cython` · L632

<a id="file-scipy-sparse-csgraph-_traversal-pyx"></a>

## [`scipy/sparse/csgraph/_traversal.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx)

- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l21-connected-components"></a>[`connected_components`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L21) · `cython` · L21
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l126-breadth-first-tree"></a>[`breadth_first_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L126) · `cython` · L126
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l201-depth-first-tree"></a>[`depth_first_tree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L201) · `cython` · L201
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l280-breadth-first-order"></a>[`breadth_first_order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L280) · `cython` · L280
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l377-breadth-first-directed"></a>[`_breadth_first_directed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L377) · `cython` · L377
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l387-breadth-first-directed2"></a>[`_breadth_first_directed2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L387) · `cython` · L387
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l426-breadth-first-undirected"></a>[`_breadth_first_undirected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L426) · `cython` · L426
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l437-breadth-first-undirected2"></a>[`_breadth_first_undirected2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L437) · `cython` · L437
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l490-depth-first-order"></a>[`depth_first_order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L490) · `cython` · L490
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l593-depth-first-directed"></a>[`_depth_first_directed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L593) · `cython` · L593
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l606-depth-first-directed2"></a>[`_depth_first_directed2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L606) · `cython` · L606
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l651-depth-first-undirected"></a>[`_depth_first_undirected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L651) · `cython` · L651
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l667-depth-first-undirected2"></a>[`_depth_first_undirected2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L667) · `cython` · L667
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l730-dfs-node"></a>[`_dfs_node`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L730) · `cython` · L730
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l736-connected-components-directed"></a>[`_connected_components_directed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L736) · `cython` · L736
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l743-connected-components-directed2"></a>[`_connected_components_directed2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L743) · `cython` · L743
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l888-connected-components-undirected"></a>[`_connected_components_undirected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L888) · `cython` · L888
- [ ] <a id="scipy-sparse-csgraph-_traversal-pyx-l899-connected-components-undirected2"></a>[`_connected_components_undirected2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_traversal.pyx#L899) · `cython` · L899

<a id="file-scipy-sparse-csgraph-_validation-py"></a>

## [`scipy/sparse/csgraph/_validation.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_validation.py)

- [ ] <a id="scipy-sparse-csgraph-_validation-py-l12-validate-graph"></a>[`validate_graph`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/_validation.py#L12) · `function` · L12

<a id="file-scipy-sparse-csgraph-parameters-pxi"></a>

## [`scipy/sparse/csgraph/parameters.pxi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/csgraph/parameters.pxi)

File-level declarations or support code. No separate definition is indexed.
