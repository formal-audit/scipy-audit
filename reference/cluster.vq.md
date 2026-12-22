# K-means clustering and vector quantization (scipy.cluster.vq)

[All topics](../README.md) · [`scipy.cluster`](cluster.md#cluster) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.vq.html) · [Audit guide](../guide.md)

Use a small code book with ties, empty cells and a constant dimension. Trace which axis represents observations.

[Import paths](#section-import-paths) · [Vectors and code books](#section-vectors-and-code-books) · [Exceptions](#section-exceptions) · [Other exports](#section-other-exports)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="cluster-vq"></a>[`scipy.cluster.vq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.vq.html#module-scipy.cluster.vq)

<a id="section-vectors-and-code-books"></a>

## Vectors and code books

- [ ] <a id="cluster-vq-whiten"></a>[`scipy.cluster.vq.whiten`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.vq.whiten.html#scipy.cluster.vq.whiten) Verify the variance along the observation axis and examine constant columns. [Array API](../interfaces/dispatch.md#cluster-vq-whiten-array-api)
- [ ] <a id="cluster-vq-vq"></a>[`scipy.cluster.vq.vq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.vq.vq.html#scipy.cluster.vq.vq) Compare each code and distance with an exhaustive nearest-centroid search, including ties. [Array API](../interfaces/dispatch.md#cluster-vq-vq-array-api) · [Results](../interfaces/results/cluster.md#cluster-vq-vq-result-0)
- [ ] <a id="cluster-vq-kmeans"></a>[`scipy.cluster.vq.kmeans`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.vq.kmeans.html#scipy.cluster.vq.kmeans) Recompute distortion from the returned code book. Check stopping and empty clusters across starts. [Array API](../interfaces/dispatch.md#cluster-vq-kmeans-array-api) · [Options](../interfaces/modes/cluster.md#cluster-vq-kmeans-rng-none)
- [ ] <a id="cluster-vq-kmeans2"></a>[`scipy.cluster.vq.kmeans2`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.vq.kmeans2.html#scipy.cluster.vq.kmeans2) Compare label assignments for explicit and seeded initialization. Exercise the missing-cluster policy. [Array API](../interfaces/dispatch.md#cluster-vq-kmeans2-array-api) · [Options](../interfaces/modes/cluster.md#cluster-vq-kmeans2-minit-matrix) · [Results](../interfaces/results/cluster.md#cluster-vq-kmeans2-result-0)

<a id="section-exceptions"></a>

## Exceptions

- [ ] <a id="cluster-vq-clustererror"></a>[`scipy.cluster.vq.ClusterError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.cluster.vq.ClusterError.html#scipy.cluster.vq.ClusterError) Trigger an empty cluster with the failure policy and check the exception type. [Members](../objects/cluster.vq/ClusterError.md)

<a id="section-other-exports"></a>

## Other exports

- [ ] <a id="cluster-vq-py-vq"></a>[`scipy.cluster.vq.py_vq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/vq/_vq_impl.py#L160) Compare each code and distance with an exhaustive nearest-centroid search, including ties.
