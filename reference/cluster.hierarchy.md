# Hierarchical clustering (scipy.cluster.hierarchy)

[All topics](../README.md) · [`scipy.cluster`](cluster.md#cluster) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html) · [Audit guide](../guide.md)

Keep condensed distances, original observations and linkage matrices separate. Check the interpretation of a cluster identifier at each merge.

[Import paths](#section-import-paths) · [Flat clusters](#section-flat-clusters) · [Agglomerative clustering](#section-agglomerative-clustering) · [Hierarchy statistics](#section-hierarchy-statistics) · [Dendrograms](#section-dendrograms) · [Tree representation](#section-tree-representation) · [Validation](#section-validation) · [Plot settings](#section-plot-settings) · [Disjoint sets](#section-disjoint-sets) · [Warnings](#section-warnings)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="cluster-hierarchy"></a>[`scipy.cluster.hierarchy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html#module-scipy.cluster.hierarchy)

<a id="section-flat-clusters"></a>

## Flat clusters

- [ ] <a id="cluster-hierarchy-fcluster"></a>[`scipy.cluster.hierarchy.fcluster`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.fcluster.html#scipy.cluster.hierarchy.fcluster) Check the cut rule at an exact merge height and compare partitions up to label permutation. [Array API](../interfaces/dispatch.md#cluster-hierarchy-fcluster-array-api) · [Options](../interfaces/modes/cluster.md#cluster-hierarchy-fcluster-criterion-distance)
- [ ] <a id="cluster-hierarchy-fclusterdata"></a>[`scipy.cluster.hierarchy.fclusterdata`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.fclusterdata.html#scipy.cluster.hierarchy.fclusterdata) Compare distance, linkage and cut parameters with the equivalent explicit calls. [Array API](../interfaces/dispatch.md#cluster-hierarchy-fclusterdata-array-api) · [Options](../interfaces/modes/cluster.md#cluster-hierarchy-fclusterdata-criterion-distance) · [Forms](../interfaces/variants.md#cluster-hierarchy-fclusterdata-metric-callback)
- [ ] <a id="cluster-hierarchy-leaders"></a>[`scipy.cluster.hierarchy.leaders`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.leaders.html#scipy.cluster.hierarchy.leaders) Match each flat cluster to its subtree and reject a label spanning disjoint branches. [Array API](../interfaces/dispatch.md#cluster-hierarchy-leaders-array-api)

<a id="section-agglomerative-clustering"></a>

## Agglomerative clustering

- [ ] <a id="cluster-hierarchy-linkage"></a>[`scipy.cluster.hierarchy.linkage`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.linkage.html#scipy.cluster.hierarchy.linkage) Validate child identifiers, merge distances and subtree sizes after each merge. [Backend examples](../interfaces/backend-cases.md#cluster-hierarchy-linkage-array-api-strict-cpu-standard) · [Array API](../interfaces/dispatch.md#cluster-hierarchy-linkage-array-api) · [Options](../interfaces/modes/cluster.md#cluster-hierarchy-linkage-metric-euclidean) · [Forms](../interfaces/variants.md#cluster-hierarchy-linkage-metric-callback)
- [ ] <a id="cluster-hierarchy-single"></a>[`scipy.cluster.hierarchy.single`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.single.html#scipy.cluster.hierarchy.single) Reconstruct merge heights from a minimum spanning tree, allowing ties. [Array API](../interfaces/dispatch.md#cluster-hierarchy-single-array-api)
- [ ] <a id="cluster-hierarchy-complete"></a>[`scipy.cluster.hierarchy.complete`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.complete.html#scipy.cluster.hierarchy.complete) Compute each merge distance as the maximum pairwise distance across the merging groups. [Array API](../interfaces/dispatch.md#cluster-hierarchy-complete-array-api)
- [ ] <a id="cluster-hierarchy-average"></a>[`scipy.cluster.hierarchy.average`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.average.html#scipy.cluster.hierarchy.average) Compare with the mean over all cross-cluster pairs for groups of unequal size. [Array API](../interfaces/dispatch.md#cluster-hierarchy-average-array-api)
- [ ] <a id="cluster-hierarchy-weighted"></a>[`scipy.cluster.hierarchy.weighted`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.weighted.html#scipy.cluster.hierarchy.weighted) Check equal contributions from the child clusters when their sizes differ. [Array API](../interfaces/dispatch.md#cluster-hierarchy-weighted-array-api)
- [ ] <a id="cluster-hierarchy-centroid"></a>[`scipy.cluster.hierarchy.centroid`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.centroid.html#scipy.cluster.hierarchy.centroid) Recompute centroids and examine distance inversions. [Array API](../interfaces/dispatch.md#cluster-hierarchy-centroid-array-api)
- [ ] <a id="cluster-hierarchy-median"></a>[`scipy.cluster.hierarchy.median`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.median.html#scipy.cluster.hierarchy.median) Follow midpoint updates through unbalanced merges and check the resulting heights. [Array API](../interfaces/dispatch.md#cluster-hierarchy-median-array-api)
- [ ] <a id="cluster-hierarchy-ward"></a>[`scipy.cluster.hierarchy.ward`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.ward.html#scipy.cluster.hierarchy.ward) Compare the merge criterion with the change in within-cluster sums of squares on Euclidean inputs. [Array API](../interfaces/dispatch.md#cluster-hierarchy-ward-array-api)

<a id="section-hierarchy-statistics"></a>

## Hierarchy statistics

- [ ] <a id="cluster-hierarchy-cophenet"></a>[`scipy.cluster.hierarchy.cophenet`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.cophenet.html#scipy.cluster.hierarchy.cophenet) Recover pair heights from common ancestors and check condensed ordering and correlation. [Array API](../interfaces/dispatch.md#cluster-hierarchy-cophenet-array-api) · [Results](../interfaces/results/cluster.md#cluster-hierarchy-cophenet-result-0)
- [ ] <a id="cluster-hierarchy-from-mlab-linkage"></a>[`scipy.cluster.hierarchy.from_mlab_linkage`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.from_mlab_linkage.html#scipy.cluster.hierarchy.from_mlab_linkage) Round-trip identifiers and heights. Verify subtree counts reconstructed from the child indices. [Array API](../interfaces/dispatch.md#cluster-hierarchy-from-mlab-linkage-array-api)
- [ ] <a id="cluster-hierarchy-inconsistent"></a>[`scipy.cluster.hierarchy.inconsistent`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.inconsistent.html#scipy.cluster.hierarchy.inconsistent) Recompute neighborhood depth, mean, spread and score for leaves and tied heights. [Array API](../interfaces/dispatch.md#cluster-hierarchy-inconsistent-array-api)
- [ ] <a id="cluster-hierarchy-maxinconsts"></a>[`scipy.cluster.hierarchy.maxinconsts`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.maxinconsts.html#scipy.cluster.hierarchy.maxinconsts) Compare each reported maximum with an explicit traversal of descendant links. [Array API](../interfaces/dispatch.md#cluster-hierarchy-maxinconsts-array-api)
- [ ] <a id="cluster-hierarchy-maxdists"></a>[`scipy.cluster.hierarchy.maxdists`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.maxdists.html#scipy.cluster.hierarchy.maxdists) Compare each reported maximum with an explicit traversal of descendant links. [Array API](../interfaces/dispatch.md#cluster-hierarchy-maxdists-array-api)
- [ ] <a id="cluster-hierarchy-maxrstat"></a>[`scipy.cluster.hierarchy.maxRstat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.maxRstat.html#scipy.cluster.hierarchy.maxRstat) Compare each reported maximum with an explicit traversal of descendant links. [Array API](../interfaces/dispatch.md#cluster-hierarchy-maxrstat-array-api)
- [ ] <a id="cluster-hierarchy-to-mlab-linkage"></a>[`scipy.cluster.hierarchy.to_mlab_linkage`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.to_mlab_linkage.html#scipy.cluster.hierarchy.to_mlab_linkage) Round-trip identifiers and heights. Verify subtree counts reconstructed from the child indices. [Array API](../interfaces/dispatch.md#cluster-hierarchy-to-mlab-linkage-array-api)

<a id="section-dendrograms"></a>

## Dendrograms

- [ ] <a id="cluster-hierarchy-dendrogram"></a>[`scipy.cluster.hierarchy.dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.dendrogram.html#scipy.cluster.hierarchy.dendrogram) Match leaf order, colors, truncation labels and coordinates with the tree when plotting is disabled. [Array API](../interfaces/dispatch.md#cluster-hierarchy-dendrogram-array-api) · [Options](../interfaces/modes/cluster.md#cluster-hierarchy-dendrogram-color-threshold-default) · [Results](../interfaces/results/cluster.md#cluster-hierarchy-dendrogram-result-color-list) · [Forms](../interfaces/variants.md#cluster-hierarchy-dendrogram-leaf-label-func-callback)

<a id="section-tree-representation"></a>

## Tree representation

- [ ] <a id="cluster-hierarchy-clusternode"></a>[`scipy.cluster.hierarchy.ClusterNode`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.ClusterNode.html#scipy.cluster.hierarchy.ClusterNode) Check leaf and internal node invariants, counts and traversal order. [Members](../objects/cluster.hierarchy/ClusterNode.md)
- [ ] <a id="cluster-hierarchy-leaves-list"></a>[`scipy.cluster.hierarchy.leaves_list`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.leaves_list.html#scipy.cluster.hierarchy.leaves_list) Verify that leaves form a permutation in left-to-right traversal order. [Array API](../interfaces/dispatch.md#cluster-hierarchy-leaves-list-array-api)
- [ ] <a id="cluster-hierarchy-to-tree"></a>[`scipy.cluster.hierarchy.to_tree`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.to_tree.html#scipy.cluster.hierarchy.to_tree) Follow child links back to each input row and verify the optional node collection. [Array API](../interfaces/dispatch.md#cluster-hierarchy-to-tree-array-api) · [Results](../interfaces/results/cluster.md#cluster-hierarchy-to-tree-result-0)
- [ ] <a id="cluster-hierarchy-cut-tree"></a>[`scipy.cluster.hierarchy.cut_tree`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.cut_tree.html#scipy.cluster.hierarchy.cut_tree) Compare requested heights and cluster counts with successive partitions. [Array API](../interfaces/dispatch.md#cluster-hierarchy-cut-tree-array-api)
- [ ] <a id="cluster-hierarchy-optimal-leaf-ordering"></a>[`scipy.cluster.hierarchy.optimal_leaf_ordering`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.optimal_leaf_ordering.html#scipy.cluster.hierarchy.optimal_leaf_ordering) Minimize adjacent distances over valid branch flips on a small tree. [Array API](../interfaces/dispatch.md#cluster-hierarchy-optimal-leaf-ordering-array-api) · [Forms](../interfaces/variants.md#cluster-hierarchy-optimal-leaf-ordering-metric-callback)

<a id="section-validation"></a>

## Validation

- [ ] <a id="cluster-hierarchy-is-valid-im"></a>[`scipy.cluster.hierarchy.is_valid_im`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.is_valid_im.html#scipy.cluster.hierarchy.is_valid_im) Vary shape, dtype and invalid entries. Distinguish warnings, exceptions and Boolean results. [Array API](../interfaces/dispatch.md#cluster-hierarchy-is-valid-im-array-api)
- [ ] <a id="cluster-hierarchy-is-valid-linkage"></a>[`scipy.cluster.hierarchy.is_valid_linkage`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.is_valid_linkage.html#scipy.cluster.hierarchy.is_valid_linkage) Vary shape, dtype and invalid entries. Distinguish warnings, exceptions and Boolean results. [Array API](../interfaces/dispatch.md#cluster-hierarchy-is-valid-linkage-array-api)
- [ ] <a id="cluster-hierarchy-is-isomorphic"></a>[`scipy.cluster.hierarchy.is_isomorphic`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.is_isomorphic.html#scipy.cluster.hierarchy.is_isomorphic) Check label bijections and reject inconsistent relabeling. [Array API](../interfaces/dispatch.md#cluster-hierarchy-is-isomorphic-array-api)
- [ ] <a id="cluster-hierarchy-is-monotonic"></a>[`scipy.cluster.hierarchy.is_monotonic`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.is_monotonic.html#scipy.cluster.hierarchy.is_monotonic) Compare successive heights, including equal heights and inversions. [Array API](../interfaces/dispatch.md#cluster-hierarchy-is-monotonic-array-api)
- [ ] <a id="cluster-hierarchy-correspond"></a>[`scipy.cluster.hierarchy.correspond`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.correspond.html#scipy.cluster.hierarchy.correspond) Reconcile the number of observations implied by the condensed distances and linkage rows. [Array API](../interfaces/dispatch.md#cluster-hierarchy-correspond-array-api)
- [ ] <a id="cluster-hierarchy-num-obs-linkage"></a>[`scipy.cluster.hierarchy.num_obs_linkage`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.num_obs_linkage.html#scipy.cluster.hierarchy.num_obs_linkage) Reconcile the number of observations implied by the condensed distances and linkage rows. [Array API](../interfaces/dispatch.md#cluster-hierarchy-num-obs-linkage-array-api)

<a id="section-plot-settings"></a>

## Plot settings

- [ ] <a id="cluster-hierarchy-set-link-color-palette"></a>[`scipy.cluster.hierarchy.set_link_color_palette`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.set_link_color_palette.html#scipy.cluster.hierarchy.set_link_color_palette) Verify palette reuse and restoration across independent diagram calls. [Array API](../interfaces/dispatch.md#cluster-hierarchy-set-link-color-palette-array-api)

<a id="section-disjoint-sets"></a>

## Disjoint sets

- [ ] <a id="cluster-hierarchy-disjointset"></a>[`scipy.cluster.hierarchy.DisjointSet`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.DisjointSet.html#scipy.cluster.hierarchy.DisjointSet) Track representatives, subset membership and path compression through repeated merges. [Members](../objects/cluster.hierarchy/DisjointSet.md)

<a id="section-warnings"></a>

## Warnings

- [ ] <a id="cluster-hierarchy-clusterwarning"></a>[`scipy.cluster.hierarchy.ClusterWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.hierarchy.ClusterWarning.html#scipy.cluster.hierarchy.ClusterWarning) Record the exact input interpretation that triggers the warning. [Members](../objects/cluster.hierarchy/ClusterWarning.md)
