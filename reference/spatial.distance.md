# Distance computations (scipy.spatial.distance)

[All topics](../README.md) · [`scipy.spatial`](spatial.md#spatial) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/spatial.distance.html) · [Audit guide](../guide.md)

Check metric-specific domains and parameters. Compare direct, condensed and rectangular evaluations on the same observations.

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="spatial-distance"></a>[`scipy.spatial.distance`](https://docs.scipy.org/doc/scipy-1.18.0/reference/spatial.distance.html#module-scipy.spatial.distance)

<a id="section-function-reference"></a>

## Function reference

### Distances and representations

- [ ] <a id="spatial-distance-pdist"></a>[`scipy.spatial.distance.pdist`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.pdist.html#scipy.spatial.distance.pdist) Compare each output slot with a direct pair evaluation. Exercise metric aliases, custom callbacks and output buffers. [Metrics](../interfaces/distance.md#spatial-distance-pdist-metric-braycurtis) · [Forms](../interfaces/variants.md#spatial-distance-pdist-metric-callback)
- [ ] <a id="spatial-distance-cdist"></a>[`scipy.spatial.distance.cdist`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.cdist.html#scipy.spatial.distance.cdist) Compare each output slot with a direct pair evaluation. Exercise metric aliases, custom callbacks and output buffers. [Metrics](../interfaces/distance.md#spatial-distance-cdist-metric-braycurtis) · [Forms](../interfaces/variants.md#spatial-distance-cdist-metric-callback)
- [ ] <a id="spatial-distance-squareform"></a>[`scipy.spatial.distance.squareform`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.squareform.html#scipy.spatial.distance.squareform) Verify the condensed index formula in both directions, including empty and singleton inputs. [Options](../interfaces/modes/spatial.md#spatial-distance-squareform-force-no)
- [ ] <a id="spatial-distance-directed-hausdorff"></a>[`scipy.spatial.distance.directed_hausdorff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.directed_hausdorff.html#scipy.spatial.distance.directed_hausdorff) Compare the witness pair with a direct max of nearest-neighbor distances and test randomized traversal. [Results](../interfaces/results/spatial.md#spatial-distance-directed-hausdorff-result-0)

### Validation and size

- [ ] <a id="spatial-distance-is-valid-dm"></a>[`scipy.spatial.distance.is_valid_dm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.is_valid_dm.html#scipy.spatial.distance.is_valid_dm) Separate shape and length checks from symmetry and diagonal checks. Vary tolerance and failure reporting.
- [ ] <a id="spatial-distance-is-valid-y"></a>[`scipy.spatial.distance.is_valid_y`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.is_valid_y.html#scipy.spatial.distance.is_valid_y) Separate shape and length checks from symmetry and diagonal checks. Vary tolerance and failure reporting.
- [ ] <a id="spatial-distance-num-obs-dm"></a>[`scipy.spatial.distance.num_obs_dm`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.num_obs_dm.html#scipy.spatial.distance.num_obs_dm) Separate shape and length checks from symmetry and diagonal checks. Vary tolerance and failure reporting.
- [ ] <a id="spatial-distance-num-obs-y"></a>[`scipy.spatial.distance.num_obs_y`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.num_obs_y.html#scipy.spatial.distance.num_obs_y) Separate shape and length checks from symmetry and diagonal checks. Vary tolerance and failure reporting.

### Numeric vectors

- [ ] <a id="spatial-distance-braycurtis"></a>[`scipy.spatial.distance.braycurtis`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.braycurtis.html#scipy.spatial.distance.braycurtis) Recompute numerator and denominator terms, checking zero coordinates, cancellation and weights.
- [ ] <a id="spatial-distance-canberra"></a>[`scipy.spatial.distance.canberra`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.canberra.html#scipy.spatial.distance.canberra) Recompute numerator and denominator terms, checking zero coordinates, cancellation and weights.
- [ ] <a id="spatial-distance-chebyshev"></a>[`scipy.spatial.distance.chebyshev`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.chebyshev.html#scipy.spatial.distance.chebyshev) Compare with the defining weighted norm or squared norm and check zero weights and degenerate scales.
- [ ] <a id="spatial-distance-cityblock"></a>[`scipy.spatial.distance.cityblock`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.cityblock.html#scipy.spatial.distance.cityblock) Compare with the defining weighted norm or squared norm and check zero weights and degenerate scales.
- [ ] <a id="spatial-distance-correlation"></a>[`scipy.spatial.distance.correlation`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.correlation.html#scipy.spatial.distance.correlation) Compare normalized inner products with the appropriate centering, including constant or zero vectors.
- [ ] <a id="spatial-distance-cosine"></a>[`scipy.spatial.distance.cosine`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.cosine.html#scipy.spatial.distance.cosine) Compare normalized inner products with the appropriate centering, including constant or zero vectors.
- [ ] <a id="spatial-distance-euclidean"></a>[`scipy.spatial.distance.euclidean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.euclidean.html#scipy.spatial.distance.euclidean) Compare with the defining weighted norm or squared norm and check zero weights and degenerate scales.
- [ ] <a id="spatial-distance-jensenshannon"></a>[`scipy.spatial.distance.jensenshannon`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.jensenshannon.html#scipy.spatial.distance.jensenshannon) Normalize each distribution and check the logarithm base, square root and disjoint support.
- [ ] <a id="spatial-distance-mahalanobis"></a>[`scipy.spatial.distance.mahalanobis`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.mahalanobis.html#scipy.spatial.distance.mahalanobis) Expand the inverse-covariance quadratic form and test correlated coordinates.
- [ ] <a id="spatial-distance-minkowski"></a>[`scipy.spatial.distance.minkowski`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.minkowski.html#scipy.spatial.distance.minkowski) Compare with the defining weighted norm or squared norm and check zero weights and degenerate scales.
- [ ] <a id="spatial-distance-seuclidean"></a>[`scipy.spatial.distance.seuclidean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.seuclidean.html#scipy.spatial.distance.seuclidean) Compare with the defining weighted norm or squared norm and check zero weights and degenerate scales.
- [ ] <a id="spatial-distance-sqeuclidean"></a>[`scipy.spatial.distance.sqeuclidean`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.sqeuclidean.html#scipy.spatial.distance.sqeuclidean) Compare with the defining weighted norm or squared norm and check zero weights and degenerate scales.

### Boolean vectors

- [ ] <a id="spatial-distance-dice"></a>[`scipy.spatial.distance.dice`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.dice.html#scipy.spatial.distance.dice) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
- [ ] <a id="spatial-distance-hamming"></a>[`scipy.spatial.distance.hamming`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.hamming.html#scipy.spatial.distance.hamming) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
- [ ] <a id="spatial-distance-jaccard"></a>[`scipy.spatial.distance.jaccard`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.jaccard.html#scipy.spatial.distance.jaccard) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
- [ ] <a id="spatial-distance-rogerstanimoto"></a>[`scipy.spatial.distance.rogerstanimoto`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.rogerstanimoto.html#scipy.spatial.distance.rogerstanimoto) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
- [ ] <a id="spatial-distance-russellrao"></a>[`scipy.spatial.distance.russellrao`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.russellrao.html#scipy.spatial.distance.russellrao) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
- [ ] <a id="spatial-distance-sokalsneath"></a>[`scipy.spatial.distance.sokalsneath`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.sokalsneath.html#scipy.spatial.distance.sokalsneath) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
- [ ] <a id="spatial-distance-yule"></a>[`scipy.spatial.distance.yule`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.spatial.distance.yule.html#scipy.spatial.distance.yule) Build a weighted contingency table by hand and check joint absences, nonbinary inputs and zero denominators.
