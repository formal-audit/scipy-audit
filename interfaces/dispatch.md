# Array API dispatch by operation

[All topics](../README.md) · [Audit guide](../guide.md)

[Runtime metadata](array-api.csv) · [Reference tables](backends.csv) · [Wrapper changes](../release/configuration-differences.csv) · [Examples](backend-cases.csv) · [Run](../examples/backends.py)

The reference tables describe advertised support. The examples record CPU or GPU inputs, result devices and agreement with NumPy on the chosen values. An output device does not identify every intermediate operation. Exceptions and unadvertised combinations are review leads.

[scipy.cluster.hierarchy](#section-cluster-hierarchy) · [scipy.cluster.vq](#section-cluster-vq) · [scipy.constants](#section-constants) · [scipy.datasets](#section-datasets) · [scipy.differentiate](#section-differentiate) · [scipy.fft](#section-fft) · [scipy.integrate](#section-integrate) · [scipy.interpolate](#section-interpolate) · [scipy.linalg](#section-linalg) · [scipy.ndimage](#section-ndimage) · [scipy.optimize.elementwise](#section-optimize-elementwise) · [scipy.optimize](#section-optimize) · [scipy.signal](#section-signal) · [scipy.signal.windows](#section-signal-windows) · [scipy.sparse.linalg](#section-sparse-linalg) · [scipy.spatial.distance](#section-spatial-distance) · [scipy.spatial](#section-spatial) · [scipy.spatial.transform](#section-spatial-transform) · [scipy.special](#section-special) · [scipy.stats](#section-stats) · [scipy.stats.contingency](#section-stats-contingency) · [scipy.stats.distributions](#section-stats-distributions) · [scipy.stats.mstats](#section-stats-mstats)

<a id="section-cluster-hierarchy"></a>

## [`scipy.cluster.hierarchy`](../reference/cluster.hierarchy.md#cluster-hierarchy)

- [ ] <a id="cluster-hierarchy-average-array-api"></a>[`scipy.cluster.hierarchy.average [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L251) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-centroid-array-api"></a>[`scipy.cluster.hierarchy.centroid [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L420) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-complete-array-api"></a>[`scipy.cluster.hierarchy.complete [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L168) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-cophenet-array-api"></a>[`scipy.cluster.hierarchy.cophenet [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1480) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-correspond-array-api"></a>[`scipy.cluster.hierarchy.correspond [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2361) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-cut-tree-array-api"></a>[`scipy.cluster.hierarchy.cut_tree [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1211) · Runtime registration
- [ ] <a id="cluster-hierarchy-dendrogram-array-api"></a>[`scipy.cluster.hierarchy.dendrogram [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3025) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-fcluster-array-api"></a>[`scipy.cluster.hierarchy.fcluster [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2420) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-fclusterdata-array-api"></a>[`scipy.cluster.hierarchy.fclusterdata [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2604) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-from-mlab-linkage-array-api"></a>[`scipy.cluster.hierarchy.from_mlab_linkage [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1700) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-inconsistent-array-api"></a>[`scipy.cluster.hierarchy.inconsistent [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1623) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-is-isomorphic-array-api"></a>[`scipy.cluster.hierarchy.is_isomorphic [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3708) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-is-monotonic-array-api"></a>[`scipy.cluster.hierarchy.is_monotonic [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1899) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-is-valid-im-array-api"></a>[`scipy.cluster.hierarchy.is_valid_im [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1986) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-is-valid-linkage-array-api"></a>[`scipy.cluster.hierarchy.is_valid_linkage [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2124) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-leaders-array-api"></a>[`scipy.cluster.hierarchy.leaders [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L4098) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-leaves-list-array-api"></a>[`scipy.cluster.hierarchy.leaves_list [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2706) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-linkage-array-api"></a>[`scipy.cluster.hierarchy.linkage [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-maxrstat-array-api"></a>[`scipy.cluster.hierarchy.maxRstat [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3988) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-maxdists-array-api"></a>[`scipy.cluster.hierarchy.maxdists [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3798) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-maxinconsts-array-api"></a>[`scipy.cluster.hierarchy.maxinconsts [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L3888) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-median-array-api"></a>[`scipy.cluster.hierarchy.median [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L523) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-num-obs-linkage-array-api"></a>[`scipy.cluster.hierarchy.num_obs_linkage [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2321) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-optimal-leaf-ordering-array-api"></a>[`scipy.cluster.hierarchy.optimal_leaf_ordering [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1403) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-set-link-color-palette-array-api"></a>[`scipy.cluster.hierarchy.set_link_color_palette [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L2954) · Runtime registration
- [ ] <a id="cluster-hierarchy-single-array-api"></a>[`scipy.cluster.hierarchy.single [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L89) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-to-mlab-linkage-array-api"></a>[`scipy.cluster.hierarchy.to_mlab_linkage [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1814) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-to-tree-array-api"></a>[`scipy.cluster.hierarchy.to_tree [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L1299) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-ward-array-api"></a>[`scipy.cluster.hierarchy.ward [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L623) · Capability table · Runtime registration
- [ ] <a id="cluster-hierarchy-weighted-array-api"></a>[`scipy.cluster.hierarchy.weighted [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L334) · Capability table · Runtime registration

<a id="section-cluster-vq"></a>

## [`scipy.cluster.vq`](../reference/cluster.vq.md#cluster-vq)

- [ ] <a id="cluster-vq-kmeans-array-api"></a>[`scipy.cluster.vq.kmeans [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/vq/_vq_impl.py#L279) · Capability table · Runtime registration
- [ ] <a id="cluster-vq-kmeans2-array-api"></a>[`scipy.cluster.vq.kmeans2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/vq/_vq_impl.py#L595) · Capability table · Runtime registration
- [ ] <a id="cluster-vq-vq-array-api"></a>[`scipy.cluster.vq.vq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/vq/_vq_impl.py#L88) · Capability table · Runtime registration
- [ ] <a id="cluster-vq-whiten-array-api"></a>[`scipy.cluster.vq.whiten [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/vq/_vq_impl.py#L25) · Capability table · Runtime registration

<a id="section-constants"></a>

## [`scipy.constants`](../reference/constants.md#constants)

- [ ] <a id="constants-convert-temperature-array-api"></a>[`scipy.constants.convert_temperature [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_constants.py#L229) · Capability table · Runtime registration
- [ ] <a id="constants-find-array-api"></a>[`scipy.constants.find [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_codata.py#L2208) · Runtime registration
- [ ] <a id="constants-lambda2nu-array-api"></a>[`scipy.constants.lambda2nu [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_constants.py#L309) · Capability table · Runtime registration
- [ ] <a id="constants-nu2lambda-array-api"></a>[`scipy.constants.nu2lambda [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_constants.py#L341) · Capability table · Runtime registration
- [ ] <a id="constants-precision-array-api"></a>[`scipy.constants.precision [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_codata.py#L2182) · Runtime registration
- [ ] <a id="constants-unit-array-api"></a>[`scipy.constants.unit [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_codata.py#L2156) · Runtime registration
- [ ] <a id="constants-value-array-api"></a>[`scipy.constants.value [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/constants/_codata.py#L2130) · Runtime registration

<a id="section-datasets"></a>

## [`scipy.datasets`](../reference/datasets.md#datasets)

- [ ] <a id="datasets-ascent-array-api"></a>[`scipy.datasets.ascent [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_fetchers.py#L43) · Runtime registration
- [ ] <a id="datasets-clear-cache-array-api"></a>[`scipy.datasets.clear_cache [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_utils.py#L61) · Runtime registration
- [ ] <a id="datasets-download-all-array-api"></a>[`scipy.datasets.download_all [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_download_all.py#L27) · Runtime registration
- [ ] <a id="datasets-electrocardiogram-array-api"></a>[`scipy.datasets.electrocardiogram [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_fetchers.py#L84) · Runtime registration
- [ ] <a id="datasets-face-array-api"></a>[`scipy.datasets.face [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_fetchers.py#L184) · Runtime registration

<a id="section-differentiate"></a>

## [`scipy.differentiate`](../reference/differentiate.md#differentiate)

- [ ] <a id="differentiate-derivative-array-api"></a>[`scipy.differentiate.derivative [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/differentiate/_differentiate.py#L67) · Capability table · Runtime registration
- [ ] <a id="differentiate-hessian-array-api"></a>[`scipy.differentiate.hessian [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/differentiate/_differentiate.py#L953) · Capability table · Runtime registration
- [ ] <a id="differentiate-jacobian-array-api"></a>[`scipy.differentiate.jacobian [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/differentiate/_differentiate.py#L723) · Capability table · Runtime registration

<a id="section-fft"></a>

## [`scipy.fft`](../reference/fft.md#fft)

- [ ] <a id="fft-dct-array-api"></a>[`scipy.fft.dct [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L276) · Capability table · Runtime registration
- [ ] <a id="fft-dctn-array-api"></a>[`scipy.fft.dctn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L11) · Capability table · Runtime registration
- [ ] <a id="fft-dst-array-api"></a>[`scipy.fft.dst [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L509) · Capability table · Runtime registration
- [ ] <a id="fft-dstn-array-api"></a>[`scipy.fft.dstn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L143) · Capability table · Runtime registration
- [ ] <a id="fft-fft-array-api"></a>[`scipy.fft.fft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Capability table · Runtime registration
- [ ] <a id="fft-fft2-array-api"></a>[`scipy.fft.fft2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L840) · Capability table · Runtime registration
- [ ] <a id="fft-fftfreq-array-api"></a>[`scipy.fft.fftfreq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L150) · Capability table · Runtime registration
- [ ] <a id="fft-fftn-array-api"></a>[`scipy.fft.fftn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L629) · Capability table · Runtime registration
- [ ] <a id="fft-fftshift-array-api"></a>[`scipy.fft.fftshift [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L263) · Capability table · Runtime registration
- [ ] <a id="fft-fht-array-api"></a>[`scipy.fft.fht [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog.py#L20) · Capability table · Runtime registration
- [ ] <a id="fft-fhtoffset-array-api"></a>[`scipy.fft.fhtoffset [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog_backend.py#L122) · Runtime registration
- [ ] <a id="fft-get-workers-array-api"></a>[`scipy.fft.get_workers [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_duccfft/helper.py#L240) · Runtime registration
- [ ] <a id="fft-hfft-array-api"></a>[`scipy.fft.hfft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L477) · Capability table · Runtime registration
- [ ] <a id="fft-hfft2-array-api"></a>[`scipy.fft.hfft2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1473) · Capability table · Runtime registration
- [ ] <a id="fft-hfftn-array-api"></a>[`scipy.fft.hfftn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1359) · Capability table · Runtime registration
- [ ] <a id="fft-idct-array-api"></a>[`scipy.fft.idct [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L427) · Capability table · Runtime registration
- [ ] <a id="fft-idctn-array-api"></a>[`scipy.fft.idctn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L77) · Capability table · Runtime registration
- [ ] <a id="fft-idst-array-api"></a>[`scipy.fft.idst [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L658) · Capability table · Runtime registration
- [ ] <a id="fft-idstn-array-api"></a>[`scipy.fft.idstn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_realtransforms.py#L209) · Capability table · Runtime registration
- [ ] <a id="fft-ifft-array-api"></a>[`scipy.fft.ifft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L173) · Capability table · Runtime registration
- [ ] <a id="fft-ifft2-array-api"></a>[`scipy.fft.ifft2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L940) · Capability table · Runtime registration
- [ ] <a id="fft-ifftn-array-api"></a>[`scipy.fft.ifftn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L735) · Capability table · Runtime registration
- [ ] <a id="fft-ifftshift-array-api"></a>[`scipy.fft.ifftshift [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L316) · Capability table · Runtime registration
- [ ] <a id="fft-ifht-array-api"></a>[`scipy.fft.ifht [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_fftlog.py#L181) · Capability table · Runtime registration
- [ ] <a id="fft-ihfft-array-api"></a>[`scipy.fft.ihfft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L561) · Capability table · Runtime registration
- [ ] <a id="fft-ihfft2-array-api"></a>[`scipy.fft.ihfft2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1626) · Capability table · Runtime registration
- [ ] <a id="fft-ihfftn-array-api"></a>[`scipy.fft.ihfftn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1531) · Capability table · Runtime registration
- [ ] <a id="fft-irfft-array-api"></a>[`scipy.fft.irfft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L375) · Capability table · Runtime registration
- [ ] <a id="fft-irfft2-array-api"></a>[`scipy.fft.irfft2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1308) · Capability table · Runtime registration
- [ ] <a id="fft-irfftn-array-api"></a>[`scipy.fft.irfftn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1200) · Capability table · Runtime registration
- [ ] <a id="fft-next-fast-len-array-api"></a>[`scipy.fft.next_fast_len [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L14) · Runtime registration
- [ ] <a id="fft-prev-fast-len-array-api"></a>[`scipy.fft.prev_fast_len [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L82) · Runtime registration
- [ ] <a id="fft-register-backend-array-api"></a>[`scipy.fft.register_backend [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L98) · Runtime registration
- [ ] <a id="fft-rfft-array-api"></a>[`scipy.fft.rfft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L280) · Capability table · Runtime registration
- [ ] <a id="fft-rfft2-array-api"></a>[`scipy.fft.rfft2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1138) · Capability table · Runtime registration
- [ ] <a id="fft-rfftfreq-array-api"></a>[`scipy.fft.rfftfreq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_helper.py#L203) · Capability table · Runtime registration
- [ ] <a id="fft-rfftn-array-api"></a>[`scipy.fft.rfftn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L1037) · Capability table · Runtime registration
- [ ] <a id="fft-set-backend-array-api"></a>[`scipy.fft.set_backend [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L139) · Runtime registration
- [ ] <a id="fft-set-global-backend-array-api"></a>[`scipy.fft.set_global_backend [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L53) · Runtime registration
- [ ] <a id="fft-set-workers-array-api"></a>[`scipy.fft.set_workers [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_duccfft/helper.py#L213) · Runtime registration
- [ ] <a id="fft-skip-backend-array-api"></a>[`scipy.fft.skip_backend [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_backend.py#L177) · Runtime registration

<a id="section-integrate"></a>

## [`scipy.integrate`](../reference/integrate.md#integrate)

- [ ] <a id="integrate-cubature-array-api"></a>[`scipy.integrate.cubature [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_cubature.py#L61) · Capability table · Runtime registration
- [ ] <a id="integrate-cumulative-simpson-array-api"></a>[`scipy.integrate.cumulative_simpson [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L600) · Capability table · Runtime registration
- [ ] <a id="integrate-cumulative-trapezoid-array-api"></a>[`scipy.integrate.cumulative_trapezoid [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L262) · Capability table · Runtime registration
- [ ] <a id="integrate-dblquad-array-api"></a>[`scipy.integrate.dblquad [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadpack_py.py#L699) · Runtime registration
- [ ] <a id="integrate-fixed-quad-array-api"></a>[`scipy.integrate.fixed_quad [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L184) · Capability table · Runtime registration
- [ ] <a id="integrate-lebedev-rule-array-api"></a>[`scipy.integrate.lebedev_rule [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_lebedev.py#L5361) · Runtime registration
- [ ] <a id="integrate-newton-cotes-array-api"></a>[`scipy.integrate.newton_cotes [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L967) · Runtime registration
- [ ] <a id="integrate-nquad-array-api"></a>[`scipy.integrate.nquad [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadpack_py.py#L982) · Runtime registration
- [ ] <a id="integrate-nsum-array-api"></a>[`scipy.integrate.nsum [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_tanhsinh.py#L961) · Capability table · Runtime registration
- [ ] <a id="integrate-odeint-array-api"></a>[`scipy.integrate.odeint [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_odepack_py.py#L32) · Runtime registration
- [ ] <a id="integrate-qmc-quad-array-api"></a>[`scipy.integrate.qmc_quad [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L1165) · Capability table · Runtime registration
- [ ] <a id="integrate-quad-array-api"></a>[`scipy.integrate.quad [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadpack_py.py#L23) · Runtime registration
- [ ] <a id="integrate-quad-vec-array-api"></a>[`scipy.integrate.quad_vec [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quad_vec.py#L98) · Runtime registration
- [ ] <a id="integrate-romb-array-api"></a>[`scipy.integrate.romb [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L786) · Capability table · Runtime registration
- [ ] <a id="integrate-simpson-array-api"></a>[`scipy.integrate.simpson [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L392) · Capability table · Runtime registration
- [ ] <a id="integrate-solve-bvp-array-api"></a>[`scipy.integrate.solve_bvp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_bvp.py#L712) · Runtime registration
- [ ] <a id="integrate-solve-ivp-array-api"></a>[`scipy.integrate.solve_ivp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L161) · Runtime registration
- [ ] <a id="integrate-tanhsinh-array-api"></a>[`scipy.integrate.tanhsinh [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_tanhsinh.py#L27) · Capability table · Runtime registration
- [ ] <a id="integrate-tplquad-array-api"></a>[`scipy.integrate.tplquad [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadpack_py.py#L833) · Runtime registration
- [ ] <a id="integrate-trapezoid-array-api"></a>[`scipy.integrate.trapezoid [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_quadrature.py#L25) · Capability table · Runtime registration

<a id="section-interpolate"></a>

## [`scipy.interpolate`](../reference/interpolate.md#interpolate)

- [ ] <a id="interpolate-akima1dinterpolator-array-api"></a>[`scipy.interpolate.Akima1DInterpolator [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L410) · Capability table · Runtime registration
- [ ] <a id="interpolate-bpoly-array-api"></a>[`scipy.interpolate.BPoly [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1842) · Capability table · Runtime registration
- [ ] <a id="interpolate-bspline-array-api"></a>[`scipy.interpolate.BSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L469) · Capability table · Runtime registration
- [ ] <a id="interpolate-bspline-design-matrix-array-api"></a>[`scipy.interpolate.BSpline.design_matrix [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L783) · Runtime registration
- [ ] <a id="interpolate-bspline-from-power-basis-array-api"></a>[`scipy.interpolate.BSpline.from_power_basis [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1035) · Runtime registration
- [ ] <a id="interpolate-bspline-insert-knot-array-api"></a>[`scipy.interpolate.BSpline.insert_knot [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1118) · Runtime registration
- [ ] <a id="interpolate-bivariatespline-array-api"></a>[`scipy.interpolate.BivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1563) · Runtime registration
- [ ] <a id="interpolate-cubichermitespline-array-api"></a>[`scipy.interpolate.CubicHermiteSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L81) · Capability table · Runtime registration
- [ ] <a id="interpolate-cubicspline-array-api"></a>[`scipy.interpolate.CubicSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L627) · Capability table · Runtime registration
- [ ] <a id="interpolate-interpolatedunivariatespline-array-api"></a>[`scipy.interpolate.InterpolatedUnivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1006) · Runtime registration
- [ ] <a id="interpolate-lsqbivariatespline-array-api"></a>[`scipy.interpolate.LSQBivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1830) · Runtime registration
- [ ] <a id="interpolate-lsqspherebivariatespline-array-api"></a>[`scipy.interpolate.LSQSphereBivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2365) · Runtime registration
- [ ] <a id="interpolate-lsqunivariatespline-array-api"></a>[`scipy.interpolate.LSQUnivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1128) · Runtime registration
- [ ] <a id="interpolate-ndbspline-array-api"></a>[`scipy.interpolate.NdBSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_ndbspline.py#L35) · Capability table · Runtime registration
- [ ] <a id="interpolate-ppoly-array-api"></a>[`scipy.interpolate.PPoly [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1336) · Capability table · Runtime registration
- [ ] <a id="interpolate-ppoly-roots-array-api"></a>[`scipy.interpolate.PPoly.roots [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1688) · Runtime registration
- [ ] <a id="interpolate-ppoly-solve-array-api"></a>[`scipy.interpolate.PPoly.solve [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L1633) · Runtime registration
- [ ] <a id="interpolate-pchipinterpolator-array-api"></a>[`scipy.interpolate.PchipInterpolator [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_cubic.py#L184) · Runtime registration
- [ ] <a id="interpolate-rbfinterpolator-array-api"></a>[`scipy.interpolate.RBFInterpolator [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbfinterp.py#L69) · Capability table · Runtime registration
- [ ] <a id="interpolate-rbf-array-api"></a>[`scipy.interpolate.Rbf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rbf.py#L57) · Runtime registration
- [ ] <a id="interpolate-rectbivariatespline-array-api"></a>[`scipy.interpolate.RectBivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1936) · Runtime registration
- [ ] <a id="interpolate-rectspherebivariatespline-array-api"></a>[`scipy.interpolate.RectSphereBivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2548) · Runtime registration
- [ ] <a id="interpolate-regulargridinterpolator-array-api"></a>[`scipy.interpolate.RegularGridInterpolator [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_rgi.py#L66) · Capability table · Runtime registration
- [ ] <a id="interpolate-smoothbivariatespline-array-api"></a>[`scipy.interpolate.SmoothBivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L1734) · Runtime registration
- [ ] <a id="interpolate-smoothspherebivariatespline-array-api"></a>[`scipy.interpolate.SmoothSphereBivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L2225) · Runtime registration
- [ ] <a id="interpolate-univariatespline-array-api"></a>[`scipy.interpolate.UnivariateSpline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack2.py#L398) · Runtime registration
- [ ] <a id="interpolate-approximate-taylor-polynomial-array-api"></a>[`scipy.interpolate.approximate_taylor_polynomial [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_polyint.py#L465) · Runtime registration
- [ ] <a id="interpolate-bisplev-array-api"></a>[`scipy.interpolate.bisplev [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L626) · Runtime registration
- [ ] <a id="interpolate-bisplrep-array-api"></a>[`scipy.interpolate.bisplrep [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_impl.py#L418) · Runtime registration
- [ ] <a id="interpolate-generate-knots-array-api"></a>[`scipy.interpolate.generate_knots [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L162) · Capability table · Runtime registration
- [ ] <a id="interpolate-insert-array-api"></a>[`scipy.interpolate.insert [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L667) · Runtime registration
- [ ] <a id="interpolate-interp1d-array-api"></a>[`scipy.interpolate.interp1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L189) · Runtime registration
- [ ] <a id="interpolate-lagrange-array-api"></a>[`scipy.interpolate.lagrange [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_interpolate.py#L27) · Runtime registration
- [ ] <a id="interpolate-make-interp-spline-array-api"></a>[`scipy.interpolate.make_interp_spline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1637) · Capability table · Runtime registration
- [ ] <a id="interpolate-make-lsq-spline-array-api"></a>[`scipy.interpolate.make_lsq_spline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L1915) · Capability table · Runtime registration
- [ ] <a id="interpolate-make-smoothing-spline-array-api"></a>[`scipy.interpolate.make_smoothing_spline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_bsplines.py#L2470) · Capability table · Runtime registration
- [ ] <a id="interpolate-make-splprep-array-api"></a>[`scipy.interpolate.make_splprep [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L1166) · Capability table · Runtime registration
- [ ] <a id="interpolate-make-splrep-array-api"></a>[`scipy.interpolate.make_splrep [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_repro.py#L1012) · Capability table · Runtime registration
- [ ] <a id="interpolate-pade-array-api"></a>[`scipy.interpolate.pade [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_pade.py#L11) · Runtime registration
- [ ] <a id="interpolate-spalde-array-api"></a>[`scipy.interpolate.spalde [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L568) · Runtime registration
- [ ] <a id="interpolate-splantider-array-api"></a>[`scipy.interpolate.splantider [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L837) · Runtime registration
- [ ] <a id="interpolate-splder-array-api"></a>[`scipy.interpolate.splder [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L769) · Runtime registration
- [ ] <a id="interpolate-splev-array-api"></a>[`scipy.interpolate.splev [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L310) · Runtime registration
- [ ] <a id="interpolate-splint-array-api"></a>[`scipy.interpolate.splint [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L401) · Runtime registration
- [ ] <a id="interpolate-splprep-array-api"></a>[`scipy.interpolate.splprep [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L15) · Runtime registration
- [ ] <a id="interpolate-splrep-array-api"></a>[`scipy.interpolate.splrep [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L165) · Runtime registration
- [ ] <a id="interpolate-sproot-array-api"></a>[`scipy.interpolate.sproot [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/interpolate/_fitpack_py.py#L472) · Runtime registration

<a id="section-linalg"></a>

## [`scipy.linalg`](../reference/linalg.md#linalg)

- [ ] <a id="linalg-block-diag-array-api"></a>[`scipy.linalg.block_diag [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L362) · Capability table · Runtime registration
- [ ] <a id="linalg-fiedler-array-api"></a>[`scipy.linalg.fiedler [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_special_matrices.py#L951) · Capability table · Runtime registration
- [ ] <a id="linalg-orthogonal-procrustes-array-api"></a>[`scipy.linalg.orthogonal_procrustes [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_procrustes.py#L19) · Capability table · Runtime registration

<a id="section-ndimage"></a>

## [`scipy.ndimage`](../reference/ndimage.md#ndimage)

- [ ] <a id="ndimage-affine-transform-array-api"></a>[`scipy.ndimage.affine_transform [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L480) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-closing-array-api"></a>[`scipy.ndimage.binary_closing [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L676) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-dilation-array-api"></a>[`scipy.ndimage.binary_dilation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L407) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-erosion-array-api"></a>[`scipy.ndimage.binary_erosion [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L305) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-fill-holes-array-api"></a>[`scipy.ndimage.binary_fill_holes [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1083) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-hit-or-miss-array-api"></a>[`scipy.ndimage.binary_hit_or_miss [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L829) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-opening-array-api"></a>[`scipy.ndimage.binary_opening [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L546) · Capability table · Runtime registration
- [ ] <a id="ndimage-binary-propagation-array-api"></a>[`scipy.ndimage.binary_propagation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L947) · Capability table · Runtime registration
- [ ] <a id="ndimage-black-tophat-array-api"></a>[`scipy.ndimage.black_tophat [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1902) · Capability table · Runtime registration
- [ ] <a id="ndimage-center-of-mass-array-api"></a>[`scipy.ndimage.center_of_mass [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1485) · Capability table · Runtime registration
- [ ] <a id="ndimage-convolve-array-api"></a>[`scipy.ndimage.convolve [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1383) · Capability table · Runtime registration
- [ ] <a id="ndimage-convolve1d-array-api"></a>[`scipy.ndimage.convolve1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L616) · Capability table · Runtime registration
- [ ] <a id="ndimage-correlate-array-api"></a>[`scipy.ndimage.correlate [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1313) · Capability table · Runtime registration
- [ ] <a id="ndimage-correlate1d-array-api"></a>[`scipy.ndimage.correlate1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L556) · Capability table · Runtime registration
- [ ] <a id="ndimage-distance-transform-bf-array-api"></a>[`scipy.ndimage.distance_transform_bf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1987) · Capability table · Runtime registration
- [ ] <a id="ndimage-distance-transform-cdt-array-api"></a>[`scipy.ndimage.distance_transform_cdt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L2223) · Capability table · Runtime registration
- [ ] <a id="ndimage-distance-transform-edt-array-api"></a>[`scipy.ndimage.distance_transform_edt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L2435) · Capability table · Runtime registration
- [ ] <a id="ndimage-extrema-array-api"></a>[`scipy.ndimage.extrema [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1406) · Capability table · Runtime registration
- [ ] <a id="ndimage-find-objects-array-api"></a>[`scipy.ndimage.find_objects [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L238) · Capability table · Runtime registration
- [ ] <a id="ndimage-fourier-ellipsoid-array-api"></a>[`scipy.ndimage.fourier_ellipsoid [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L186) · Capability table · Runtime registration
- [ ] <a id="ndimage-fourier-gaussian-array-api"></a>[`scipy.ndimage.fourier_gaussian [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L71) · Capability table · Runtime registration
- [ ] <a id="ndimage-fourier-shift-array-api"></a>[`scipy.ndimage.fourier_shift [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L253) · Capability table · Runtime registration
- [ ] <a id="ndimage-fourier-uniform-array-api"></a>[`scipy.ndimage.fourier_uniform [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L129) · Capability table · Runtime registration
- [ ] <a id="ndimage-gaussian-filter-array-api"></a>[`scipy.ndimage.gaussian_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Capability table · Runtime registration
- [ ] <a id="ndimage-gaussian-filter1d-array-api"></a>[`scipy.ndimage.gaussian_filter1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L688) · Capability table · Runtime registration
- [ ] <a id="ndimage-gaussian-gradient-magnitude-array-api"></a>[`scipy.ndimage.gaussian_gradient_magnitude [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1200) · Capability table · Runtime registration
- [ ] <a id="ndimage-gaussian-laplace-array-api"></a>[`scipy.ndimage.gaussian_laplace [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1075) · Capability table · Runtime registration
- [ ] <a id="ndimage-generate-binary-structure-array-api"></a>[`scipy.ndimage.generate_binary_structure [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L124) · Runtime registration
- [ ] <a id="ndimage-generic-filter-array-api"></a>[`scipy.ndimage.generic_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2298) · Capability table · Runtime registration
- [ ] <a id="ndimage-generic-filter1d-array-api"></a>[`scipy.ndimage.generic_filter1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2189) · Capability table · Runtime registration
- [ ] <a id="ndimage-generic-gradient-magnitude-array-api"></a>[`scipy.ndimage.generic_gradient_magnitude [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1143) · Capability table · Runtime registration
- [ ] <a id="ndimage-generic-laplace-array-api"></a>[`scipy.ndimage.generic_laplace [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L985) · Capability table · Runtime registration
- [ ] <a id="ndimage-geometric-transform-array-api"></a>[`scipy.ndimage.geometric_transform [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L229) · Capability table · Runtime registration
- [ ] <a id="ndimage-grey-closing-array-api"></a>[`scipy.ndimage.grey_closing [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1541) · Capability table · Runtime registration
- [ ] <a id="ndimage-grey-dilation-array-api"></a>[`scipy.ndimage.grey_dilation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1292) · Capability table · Runtime registration
- [ ] <a id="ndimage-grey-erosion-array-api"></a>[`scipy.ndimage.grey_erosion [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1174) · Capability table · Runtime registration
- [ ] <a id="ndimage-grey-opening-array-api"></a>[`scipy.ndimage.grey_opening [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1449) · Capability table · Runtime registration
- [ ] <a id="ndimage-histogram-array-api"></a>[`scipy.ndimage.histogram [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1559) · Capability table · Runtime registration
- [ ] <a id="ndimage-iterate-structure-array-api"></a>[`scipy.ndimage.iterate_structure [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L55) · Capability table · Runtime registration
- [ ] <a id="ndimage-label-array-api"></a>[`scipy.ndimage.label [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L43) · Capability table · Runtime registration
- [ ] <a id="ndimage-labeled-comprehension-array-api"></a>[`scipy.ndimage.labeled_comprehension [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L426) · Runtime registration
- [ ] <a id="ndimage-laplace-array-api"></a>[`scipy.ndimage.laplace [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1037) · Capability table · Runtime registration
- [ ] <a id="ndimage-map-coordinates-array-api"></a>[`scipy.ndimage.map_coordinates [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L375) · Capability table · Runtime registration
- [ ] <a id="ndimage-maximum-array-api"></a>[`scipy.ndimage.maximum [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1100) · Capability table · Runtime registration
- [ ] <a id="ndimage-maximum-filter-array-api"></a>[`scipy.ndimage.maximum_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1878) · Capability table · Runtime registration
- [ ] <a id="ndimage-maximum-filter1d-array-api"></a>[`scipy.ndimage.maximum_filter1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1682) · Capability table · Runtime registration
- [ ] <a id="ndimage-maximum-position-array-api"></a>[`scipy.ndimage.maximum_position [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1321) · Capability table · Runtime registration
- [ ] <a id="ndimage-mean-array-api"></a>[`scipy.ndimage.mean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L760) · Capability table · Runtime registration
- [ ] <a id="ndimage-median-array-api"></a>[`scipy.ndimage.median [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1180) · Capability table · Runtime registration
- [ ] <a id="ndimage-median-filter-array-api"></a>[`scipy.ndimage.median_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2079) · Capability table · Runtime registration
- [ ] <a id="ndimage-minimum-array-api"></a>[`scipy.ndimage.minimum [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1037) · Capability table · Runtime registration
- [ ] <a id="ndimage-minimum-filter-array-api"></a>[`scipy.ndimage.minimum_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1830) · Capability table · Runtime registration
- [ ] <a id="ndimage-minimum-filter1d-array-api"></a>[`scipy.ndimage.minimum_filter1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1625) · Capability table · Runtime registration
- [ ] <a id="ndimage-minimum-position-array-api"></a>[`scipy.ndimage.minimum_position [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1242) · Capability table · Runtime registration
- [ ] <a id="ndimage-morphological-gradient-array-api"></a>[`scipy.ndimage.morphological_gradient [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1633) · Capability table · Runtime registration
- [ ] <a id="ndimage-morphological-laplace-array-api"></a>[`scipy.ndimage.morphological_laplace [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1754) · Capability table · Runtime registration
- [ ] <a id="ndimage-percentile-filter-array-api"></a>[`scipy.ndimage.percentile_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2142) · Capability table · Runtime registration
- [ ] <a id="ndimage-prewitt-array-api"></a>[`scipy.ndimage.prewitt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L865) · Capability table · Runtime registration
- [ ] <a id="ndimage-rank-filter-array-api"></a>[`scipy.ndimage.rank_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2032) · Capability table · Runtime registration
- [ ] <a id="ndimage-rotate-array-api"></a>[`scipy.ndimage.rotate [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L898) · Capability table · Runtime registration
- [ ] <a id="ndimage-shift-array-api"></a>[`scipy.ndimage.shift [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L659) · Capability table · Runtime registration
- [ ] <a id="ndimage-sobel-array-api"></a>[`scipy.ndimage.sobel [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L927) · Capability table · Runtime registration
- [ ] <a id="ndimage-spline-filter-array-api"></a>[`scipy.ndimage.spline_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L137) · Capability table · Runtime registration
- [ ] <a id="ndimage-spline-filter1d-array-api"></a>[`scipy.ndimage.spline_filter1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L49) · Capability table · Runtime registration
- [ ] <a id="ndimage-standard-deviation-array-api"></a>[`scipy.ndimage.standard_deviation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L866) · Capability table · Runtime registration
- [ ] <a id="ndimage-sum-array-api"></a>[`scipy.ndimage.sum [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L701) · Runtime registration
- [ ] <a id="ndimage-sum-labels-array-api"></a>[`scipy.ndimage.sum_labels [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L715) · Capability table · Runtime registration
- [ ] <a id="ndimage-uniform-filter-array-api"></a>[`scipy.ndimage.uniform_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1553) · Capability table · Runtime registration
- [ ] <a id="ndimage-uniform-filter1d-array-api"></a>[`scipy.ndimage.uniform_filter1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1502) · Capability table · Runtime registration
- [ ] <a id="ndimage-value-indices-array-api"></a>[`scipy.ndimage.value_indices [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L311) · Capability table · Runtime registration
- [ ] <a id="ndimage-variance-array-api"></a>[`scipy.ndimage.variance [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L813) · Capability table · Runtime registration
- [ ] <a id="ndimage-vectorized-filter-array-api"></a>[`scipy.ndimage.vectorized_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L206) · Capability table · Runtime registration
- [ ] <a id="ndimage-watershed-ift-array-api"></a>[`scipy.ndimage.watershed_ift [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1621) · Capability table · Runtime registration
- [ ] <a id="ndimage-white-tophat-array-api"></a>[`scipy.ndimage.white_tophat [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1816) · Capability table · Runtime registration
- [ ] <a id="ndimage-zoom-array-api"></a>[`scipy.ndimage.zoom [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L764) · Capability table · Runtime registration

<a id="section-optimize-elementwise"></a>

## [`scipy.optimize.elementwise`](../reference/optimize.elementwise.md#optimize-elementwise)

- [ ] <a id="optimize-elementwise-bracket-minimum-array-api"></a>[`scipy.optimize.elementwise.bracket_minimum [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L650) · Capability table · Runtime registration
- [ ] <a id="optimize-elementwise-bracket-root-array-api"></a>[`scipy.optimize.elementwise.bracket_root [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L478) · Capability table · Runtime registration
- [ ] <a id="optimize-elementwise-find-minimum-array-api"></a>[`scipy.optimize.elementwise.find_minimum [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L246) · Capability table · Runtime registration
- [ ] <a id="optimize-elementwise-find-root-array-api"></a>[`scipy.optimize.elementwise.find_root [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_elementwise.py#L11) · Capability table · Runtime registration

<a id="section-optimize"></a>

## [`scipy.optimize`](../reference/optimize.md#optimize)

- [ ] <a id="optimize-rosen-array-api"></a>[`scipy.optimize.rosen [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L342) · Capability table · Runtime registration
- [ ] <a id="optimize-rosen-der-array-api"></a>[`scipy.optimize.rosen_der [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L392) · Capability table · Runtime registration
- [ ] <a id="optimize-rosen-hess-array-api"></a>[`scipy.optimize.rosen_hess [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L433) · Capability table · Runtime registration
- [ ] <a id="optimize-rosen-hess-prod-array-api"></a>[`scipy.optimize.rosen_hess_prod [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_optimize.py#L476) · Capability table · Runtime registration

<a id="section-signal"></a>

## [`scipy.signal`](../reference/signal.md#signal)

- [ ] <a id="signal-badcoefficients-array-api"></a>[`scipy.signal.BadCoefficients [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L40) · Runtime registration
- [ ] <a id="signal-czt-array-api"></a>[`scipy.signal.CZT [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L115) · Runtime registration
- [ ] <a id="signal-shorttimefft-array-api"></a>[`scipy.signal.ShortTimeFFT [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L225) · Runtime registration
- [ ] <a id="signal-statespace-array-api"></a>[`scipy.signal.StateSpace [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1495) · Runtime registration
- [ ] <a id="signal-transferfunction-array-api"></a>[`scipy.signal.TransferFunction [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L733) · Runtime registration
- [ ] <a id="signal-zerospolesgain-array-api"></a>[`scipy.signal.ZerosPolesGain [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1137) · Runtime registration
- [ ] <a id="signal-zoomfft-array-api"></a>[`scipy.signal.ZoomFFT [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L280) · Runtime registration
- [ ] <a id="signal-abcd-normalize-array-api"></a>[`scipy.signal.abcd_normalize [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L118) · Capability table · Runtime registration
- [ ] <a id="signal-argrelextrema-array-api"></a>[`scipy.signal.argrelextrema [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L198) · Runtime registration
- [ ] <a id="signal-argrelmax-array-api"></a>[`scipy.signal.argrelmax [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L141) · Runtime registration
- [ ] <a id="signal-argrelmin-array-api"></a>[`scipy.signal.argrelmin [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L83) · Runtime registration
- [ ] <a id="signal-band-stop-obj-array-api"></a>[`scipy.signal.band_stop_obj [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4048) · Runtime registration
- [ ] <a id="signal-bessel-array-api"></a>[`scipy.signal.bessel [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3873) · Capability table · Runtime registration
- [ ] <a id="signal-besselap-array-api"></a>[`scipy.signal.besselap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5261) · Capability table · Runtime registration
- [ ] <a id="signal-bilinear-array-api"></a>[`scipy.signal.bilinear [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2330) · Capability table · Runtime registration
- [ ] <a id="signal-bilinear-zpk-array-api"></a>[`scipy.signal.bilinear_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2926) · Capability table · Runtime registration
- [ ] <a id="signal-bode-array-api"></a>[`scipy.signal.bode [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2449) · Runtime registration
- [ ] <a id="signal-buttap-array-api"></a>[`scipy.signal.buttap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4652) · Capability table · Runtime registration
- [ ] <a id="signal-butter-array-api"></a>[`scipy.signal.butter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3376) · Capability table · Runtime registration
- [ ] <a id="signal-buttord-array-api"></a>[`scipy.signal.buttord [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4198) · Capability table · Runtime registration
- [ ] <a id="signal-cheb1ap-array-api"></a>[`scipy.signal.cheb1ap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4689) · Capability table · Runtime registration
- [ ] <a id="signal-cheb1ord-array-api"></a>[`scipy.signal.cheb1ord [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4331) · Capability table · Runtime registration
- [ ] <a id="signal-cheb2ap-array-api"></a>[`scipy.signal.cheb2ap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4749) · Capability table · Runtime registration
- [ ] <a id="signal-cheb2ord-array-api"></a>[`scipy.signal.cheb2ord [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4427) · Capability table · Runtime registration
- [ ] <a id="signal-cheby1-array-api"></a>[`scipy.signal.cheby1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3506) · Capability table · Runtime registration
- [ ] <a id="signal-cheby2-array-api"></a>[`scipy.signal.cheby2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3628) · Capability table · Runtime registration
- [ ] <a id="signal-check-cola-array-api"></a>[`scipy.signal.check_COLA [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1158) · Runtime registration
- [ ] <a id="signal-check-nola-array-api"></a>[`scipy.signal.check_NOLA [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1304) · Runtime registration
- [ ] <a id="signal-chirp-array-api"></a>[`scipy.signal.chirp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L249) · Runtime registration
- [ ] <a id="signal-choose-conv-method-array-api"></a>[`scipy.signal.choose_conv_method [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1251) · Capability table · Runtime registration
- [ ] <a id="signal-closest-stft-dual-window-array-api"></a>[`scipy.signal.closest_STFT_dual_window [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L72) · Runtime registration
- [ ] <a id="signal-coherence-array-api"></a>[`scipy.signal.coherence [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1924) · Runtime registration
- [ ] <a id="signal-cont2discrete-array-api"></a>[`scipy.signal.cont2discrete [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L384) · Runtime registration
- [ ] <a id="signal-convolve-array-api"></a>[`scipy.signal.convolve [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Capability table · Runtime registration
- [ ] <a id="signal-convolve2d-array-api"></a>[`scipy.signal.convolve2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1759) · Capability table · Runtime registration
- [ ] <a id="signal-correlate-array-api"></a>[`scipy.signal.correlate [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L101) · Capability table · Runtime registration
- [ ] <a id="signal-correlate2d-array-api"></a>[`scipy.signal.correlate2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1853) · Capability table · Runtime registration
- [ ] <a id="signal-correlation-lags-array-api"></a>[`scipy.signal.correlation_lags [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L315) · Runtime registration
- [ ] <a id="signal-csd-array-api"></a>[`scipy.signal.csd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L690) · Runtime registration
- [ ] <a id="signal-cspline1d-array-api"></a>[`scipy.signal.cspline1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L305) · Capability table · Runtime registration
- [ ] <a id="signal-cspline1d-eval-array-api"></a>[`scipy.signal.cspline1d_eval [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L526) · Capability table · Runtime registration
- [ ] <a id="signal-cspline2d-array-api"></a>[`scipy.signal.cspline2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L478) · Capability table · Runtime registration
- [ ] <a id="signal-czt-array-api-2b6ee7e1"></a>[`scipy.signal.czt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L399) · Runtime registration
- [ ] <a id="signal-czt-points-array-api"></a>[`scipy.signal.czt_points [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L53) · Runtime registration
- [ ] <a id="signal-dbode-array-api"></a>[`scipy.signal.dbode [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3756) · Runtime registration
- [ ] <a id="signal-decimate-array-api"></a>[`scipy.signal.decimate [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L5206) · Runtime registration
- [ ] <a id="signal-deconvolve-array-api"></a>[`scipy.signal.deconvolve [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2369) · Capability table · Runtime registration
- [ ] <a id="signal-detrend-array-api"></a>[`scipy.signal.detrend [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4196) · Capability table · Runtime registration
- [ ] <a id="signal-dfreqresp-array-api"></a>[`scipy.signal.dfreqresp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3650) · Runtime registration
- [ ] <a id="signal-dimpulse-array-api"></a>[`scipy.signal.dimpulse [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3461) · Runtime registration
- [ ] <a id="signal-dlsim-array-api"></a>[`scipy.signal.dlsim [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3341) · Runtime registration
- [ ] <a id="signal-dlti-array-api"></a>[`scipy.signal.dlti [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L430) · Runtime registration
- [ ] <a id="signal-dstep-array-api"></a>[`scipy.signal.dstep [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3554) · Runtime registration
- [ ] <a id="signal-ellip-array-api"></a>[`scipy.signal.ellip [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3744) · Capability table · Runtime registration
- [ ] <a id="signal-ellipap-array-api"></a>[`scipy.signal.ellipap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4945) · Capability table · Runtime registration
- [ ] <a id="signal-ellipord-array-api"></a>[`scipy.signal.ellipord [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4555) · Capability table · Runtime registration
- [ ] <a id="signal-envelope-array-api"></a>[`scipy.signal.envelope [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2739) · Capability table · Runtime registration
- [ ] <a id="signal-fftconvolve-array-api"></a>[`scipy.signal.fftconvolve [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L589) · Capability table · Runtime registration
- [ ] <a id="signal-filtfilt-array-api"></a>[`scipy.signal.filtfilt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4721) · Capability table · Runtime registration
- [ ] <a id="signal-find-peaks-array-api"></a>[`scipy.signal.find_peaks [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L729) · Runtime registration
- [ ] <a id="signal-find-peaks-cwt-array-api"></a>[`scipy.signal.find_peaks_cwt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L1200) · Runtime registration
- [ ] <a id="signal-findfreqs-array-api"></a>[`scipy.signal.findfreqs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L101) · Capability table · Runtime registration
- [ ] <a id="signal-firls-array-api"></a>[`scipy.signal.firls [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L955) · Capability table · Runtime registration
- [ ] <a id="signal-firwin-array-api"></a>[`scipy.signal.firwin [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L253) · Capability table · Runtime registration
- [ ] <a id="signal-firwin2-array-api"></a>[`scipy.signal.firwin2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L577) · Capability table · Runtime registration
- [ ] <a id="signal-firwin-2d-array-api"></a>[`scipy.signal.firwin_2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L1410) · Runtime registration
- [ ] <a id="signal-freqresp-array-api"></a>[`scipy.signal.freqresp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2513) · Runtime registration
- [ ] <a id="signal-freqs-array-api"></a>[`scipy.signal.freqs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L175) · Capability table · Runtime registration
- [ ] <a id="signal-freqs-zpk-array-api"></a>[`scipy.signal.freqs_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L254) · Capability table · Runtime registration
- [ ] <a id="signal-freqz-array-api"></a>[`scipy.signal.freqz [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L339) · Capability table · Runtime registration
- [ ] <a id="signal-freqz-sos-array-api"></a>[`scipy.signal.freqz_sos [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L841) · Capability table · Runtime registration
- [ ] <a id="signal-freqz-zpk-array-api"></a>[`scipy.signal.freqz_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L577) · Capability table · Runtime registration
- [ ] <a id="signal-gammatone-array-api"></a>[`scipy.signal.gammatone [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5841) · Capability table · Runtime registration
- [ ] <a id="signal-gauss-spline-array-api"></a>[`scipy.signal.gauss_spline [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L88) · Capability table · Runtime registration
- [ ] <a id="signal-gausspulse-array-api"></a>[`scipy.signal.gausspulse [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L150) · Runtime registration
- [ ] <a id="signal-get-window-array-api"></a>[`scipy.signal.get_window [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L2388) · Capability table · Runtime registration
- [ ] <a id="signal-group-delay-array-api"></a>[`scipy.signal.group_delay [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L696) · Capability table · Runtime registration
- [ ] <a id="signal-hilbert-array-api"></a>[`scipy.signal.hilbert [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2434) · Capability table · Runtime registration
- [ ] <a id="signal-hilbert2-array-api"></a>[`scipy.signal.hilbert2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2557) · Capability table · Runtime registration
- [ ] <a id="signal-iircomb-array-api"></a>[`scipy.signal.iircomb [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5622) · Capability table · Runtime registration
- [ ] <a id="signal-iirdesign-array-api"></a>[`scipy.signal.iirdesign [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2485) · Runtime registration
- [ ] <a id="signal-iirfilter-array-api"></a>[`scipy.signal.iirfilter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2664) · Capability table · Runtime registration
- [ ] <a id="signal-iirnotch-array-api"></a>[`scipy.signal.iirnotch [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5379) · Capability table · Runtime registration
- [ ] <a id="signal-iirpeak-array-api"></a>[`scipy.signal.iirpeak [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5462) · Capability table · Runtime registration
- [ ] <a id="signal-impulse-array-api"></a>[`scipy.signal.impulse [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2312) · Capability table · Runtime registration
- [ ] <a id="signal-invres-array-api"></a>[`scipy.signal.invres [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3134) · Runtime registration
- [ ] <a id="signal-invresz-array-api"></a>[`scipy.signal.invresz [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3512) · Runtime registration
- [ ] <a id="signal-istft-array-api"></a>[`scipy.signal.istft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1622) · Runtime registration
- [ ] <a id="signal-kaiser-atten-array-api"></a>[`scipy.signal.kaiser_atten [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L76) · Runtime registration
- [ ] <a id="signal-kaiser-beta-array-api"></a>[`scipy.signal.kaiser_beta [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L38) · Runtime registration
- [ ] <a id="signal-kaiserord-array-api"></a>[`scipy.signal.kaiserord [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L119) · Runtime registration
- [ ] <a id="signal-lfilter-array-api"></a>[`scipy.signal.lfilter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2067) · Capability table · Runtime registration
- [ ] <a id="signal-lfilter-zi-array-api"></a>[`scipy.signal.lfilter_zi [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4330) · Capability table · Runtime registration
- [ ] <a id="signal-lfiltic-array-api"></a>[`scipy.signal.lfiltic [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2275) · Capability table · Runtime registration
- [ ] <a id="signal-lombscargle-array-api"></a>[`scipy.signal.lombscargle [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L20) · Runtime registration
- [ ] <a id="signal-lp2bp-array-api"></a>[`scipy.signal.lp2bp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2143) · Capability table · Runtime registration
- [ ] <a id="signal-lp2bp-zpk-array-api"></a>[`scipy.signal.lp2bp_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3174) · Capability table · Runtime registration
- [ ] <a id="signal-lp2bs-array-api"></a>[`scipy.signal.lp2bs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2236) · Capability table · Runtime registration
- [ ] <a id="signal-lp2bs-zpk-array-api"></a>[`scipy.signal.lp2bs_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3275) · Capability table · Runtime registration
- [ ] <a id="signal-lp2hp-array-api"></a>[`scipy.signal.lp2hp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2054) · Capability table · Runtime registration
- [ ] <a id="signal-lp2hp-zpk-array-api"></a>[`scipy.signal.lp2hp_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3089) · Capability table · Runtime registration
- [ ] <a id="signal-lp2lp-array-api"></a>[`scipy.signal.lp2lp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1955) · Capability table · Runtime registration
- [ ] <a id="signal-lp2lp-zpk-array-api"></a>[`scipy.signal.lp2lp_zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3013) · Capability table · Runtime registration
- [ ] <a id="signal-lsim-array-api"></a>[`scipy.signal.lsim [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2066) · Runtime registration
- [ ] <a id="signal-lti-array-api"></a>[`scipy.signal.lti [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L136) · Runtime registration
- [ ] <a id="signal-max-len-seq-array-api"></a>[`scipy.signal.max_len_seq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq.py#L22) · Runtime registration
- [ ] <a id="signal-medfilt-array-api"></a>[`scipy.signal.medfilt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1616) · Capability table · Runtime registration
- [ ] <a id="signal-medfilt2d-array-api"></a>[`scipy.signal.medfilt2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1956) · Capability table · Runtime registration
- [ ] <a id="signal-minimum-phase-array-api"></a>[`scipy.signal.minimum_phase [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L1197) · Capability table · Runtime registration
- [ ] <a id="signal-normalize-array-api"></a>[`scipy.signal.normalize [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1847) · Capability table · Runtime registration
- [ ] <a id="signal-oaconvolve-array-api"></a>[`scipy.signal.oaconvolve [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L850) · Capability table · Runtime registration
- [ ] <a id="signal-order-filter-array-api"></a>[`scipy.signal.order_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1545) · Capability table · Runtime registration
- [ ] <a id="signal-peak-prominences-array-api"></a>[`scipy.signal.peak_prominences [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L323) · Runtime registration
- [ ] <a id="signal-peak-widths-array-api"></a>[`scipy.signal.peak_widths [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L467) · Runtime registration
- [ ] <a id="signal-periodogram-array-api"></a>[`scipy.signal.periodogram [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L365) · Runtime registration
- [ ] <a id="signal-place-poles-array-api"></a>[`scipy.signal.place_poles [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2990) · Runtime registration
- [ ] <a id="signal-qspline1d-array-api"></a>[`scipy.signal.qspline1d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L358) · Capability table · Runtime registration
- [ ] <a id="signal-qspline1d-eval-array-api"></a>[`scipy.signal.qspline1d_eval [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L607) · Capability table · Runtime registration
- [ ] <a id="signal-qspline2d-array-api"></a>[`scipy.signal.qspline2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L437) · Runtime registration
- [ ] <a id="signal-remez-array-api"></a>[`scipy.signal.remez [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L780) · Capability table · Runtime registration
- [ ] <a id="signal-resample-array-api"></a>[`scipy.signal.resample [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3586) · Capability table · Runtime registration
- [ ] <a id="signal-resample-poly-array-api"></a>[`scipy.signal.resample_poly [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3884) · Capability table · Runtime registration
- [ ] <a id="signal-residue-array-api"></a>[`scipy.signal.residue [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3261) · Runtime registration
- [ ] <a id="signal-residuez-array-api"></a>[`scipy.signal.residuez [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3376) · Runtime registration
- [ ] <a id="signal-savgol-coeffs-array-api"></a>[`scipy.signal.savgol_coeffs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L11) · Capability table · Runtime registration
- [ ] <a id="signal-savgol-filter-array-api"></a>[`scipy.signal.savgol_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L261) · Capability table · Runtime registration
- [ ] <a id="signal-sawtooth-array-api"></a>[`scipy.signal.sawtooth [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L19) · Capability table · Runtime registration
- [ ] <a id="signal-sepfir2d-array-api"></a>[`scipy.signal.sepfir2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L56) · Runtime registration · `builtin_function_or_method to function`
- [ ] <a id="signal-sos2tf-array-api"></a>[`scipy.signal.sos2tf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1372) · Capability table · Runtime registration
- [ ] <a id="signal-sos2zpk-array-api"></a>[`scipy.signal.sos2zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1423) · Capability table · Runtime registration
- [ ] <a id="signal-sosfilt-array-api"></a>[`scipy.signal.sosfilt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4970) · Capability table · Runtime registration
- [ ] <a id="signal-sosfilt-zi-array-api"></a>[`scipy.signal.sosfilt_zi [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4464) · Capability table · Runtime registration
- [ ] <a id="signal-sosfiltfilt-array-api"></a>[`scipy.signal.sosfiltfilt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L5091) · Capability table · Runtime registration
- [ ] <a id="signal-sosfreqz-array-api"></a>[`scipy.signal.sosfreqz [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L970) · Capability table · Runtime registration
- [ ] <a id="signal-spectrogram-array-api"></a>[`scipy.signal.spectrogram [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L975) · Runtime registration
- [ ] <a id="signal-spline-filter-array-api"></a>[`scipy.signal.spline_filter [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L25) · Capability table · Runtime registration
- [ ] <a id="signal-square-array-api"></a>[`scipy.signal.square [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L81) · Capability table · Runtime registration
- [ ] <a id="signal-ss2tf-array-api"></a>[`scipy.signal.ss2tf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L233) · Runtime registration
- [ ] <a id="signal-ss2zpk-array-api"></a>[`scipy.signal.ss2zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L354) · Runtime registration
- [ ] <a id="signal-step-array-api"></a>[`scipy.signal.step [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2382) · Runtime registration
- [ ] <a id="signal-stft-array-api"></a>[`scipy.signal.stft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1431) · Runtime registration
- [ ] <a id="signal-sweep-poly-array-api"></a>[`scipy.signal.sweep_poly [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L471) · Runtime registration
- [ ] <a id="signal-symiirorder1-array-api"></a>[`scipy.signal.symiirorder1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L690) · Runtime registration
- [ ] <a id="signal-symiirorder2-array-api"></a>[`scipy.signal.symiirorder2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L768) · Runtime registration
- [ ] <a id="signal-tf2sos-array-api"></a>[`scipy.signal.tf2sos [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1315) · Capability table · Runtime registration
- [ ] <a id="signal-tf2ss-array-api"></a>[`scipy.signal.tf2ss [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L21) · Runtime registration
- [ ] <a id="signal-tf2zpk-array-api"></a>[`scipy.signal.tf2zpk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1158) · Capability table · Runtime registration
- [ ] <a id="signal-unique-roots-array-api"></a>[`scipy.signal.unique_roots [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3047) · Runtime registration
- [ ] <a id="signal-unit-impulse-array-api"></a>[`scipy.signal.unit_impulse [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L582) · Runtime registration
- [ ] <a id="signal-upfirdn-array-api"></a>[`scipy.signal.upfirdn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L108) · Capability table · Runtime registration
- [ ] <a id="signal-vectorstrength-array-api"></a>[`scipy.signal.vectorstrength [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4112) · Capability table · Runtime registration
- [ ] <a id="signal-welch-array-api"></a>[`scipy.signal.welch [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L515) · Runtime registration
- [ ] <a id="signal-whittaker-henderson-array-api"></a>[`scipy.signal.whittaker_henderson [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L67) · Runtime registration
- [ ] <a id="signal-wiener-array-api"></a>[`scipy.signal.wiener [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1680) · Capability table · Runtime registration
- [ ] <a id="signal-zoom-fft-array-api"></a>[`scipy.signal.zoom_fft [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L513) · Runtime registration
- [ ] <a id="signal-zpk2sos-array-api"></a>[`scipy.signal.zpk2sos [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1487) · Capability table · Runtime registration
- [ ] <a id="signal-zpk2ss-array-api"></a>[`scipy.signal.zpk2ss [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L334) · Runtime registration
- [ ] <a id="signal-zpk2tf-array-api"></a>[`scipy.signal.zpk2tf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1245) · Capability table · Runtime registration

<a id="section-signal-windows"></a>

## [`scipy.signal.windows`](../reference/signal.windows.md#signal-windows)

- [ ] <a id="signal-windows-barthann-array-api"></a>[`scipy.signal.windows.barthann [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L968) · Capability table · Runtime registration
- [ ] <a id="signal-windows-bartlett-array-api"></a>[`scipy.signal.windows.bartlett [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L690) · Capability table · Runtime registration
- [ ] <a id="signal-windows-blackman-array-api"></a>[`scipy.signal.windows.blackman [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L407) · Capability table · Runtime registration
- [ ] <a id="signal-windows-blackmanharris-array-api"></a>[`scipy.signal.windows.blackmanharris [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L565) · Capability table · Runtime registration
- [ ] <a id="signal-windows-bohman-array-api"></a>[`scipy.signal.windows.bohman [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L346) · Capability table · Runtime registration
- [ ] <a id="signal-windows-boxcar-array-api"></a>[`scipy.signal.windows.boxcar [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L152) · Capability table · Runtime registration
- [ ] <a id="signal-windows-chebwin-array-api"></a>[`scipy.signal.windows.chebwin [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1561) · Capability table · Runtime registration
- [ ] <a id="signal-windows-cosine-array-api"></a>[`scipy.signal.windows.cosine [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1694) · Capability table · Runtime registration
- [ ] <a id="signal-windows-dpss-array-api"></a>[`scipy.signal.windows.dpss [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1971) · Runtime registration
- [ ] <a id="signal-windows-exponential-array-api"></a>[`scipy.signal.windows.exponential [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1758) · Capability table · Runtime registration
- [ ] <a id="signal-windows-flattop-array-api"></a>[`scipy.signal.windows.flattop [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L620) · Capability table · Runtime registration
- [ ] <a id="signal-windows-gaussian-array-api"></a>[`scipy.signal.windows.gaussian [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1416) · Capability table · Runtime registration
- [ ] <a id="signal-windows-general-cosine-array-api"></a>[`scipy.signal.windows.general_cosine [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L69) · Capability table · Runtime registration
- [ ] <a id="signal-windows-general-gaussian-array-api"></a>[`scipy.signal.windows.general_gaussian [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1484) · Capability table · Runtime registration
- [ ] <a id="signal-windows-general-hamming-array-api"></a>[`scipy.signal.windows.general_hamming [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1028) · Capability table · Runtime registration
- [ ] <a id="signal-windows-get-window-array-api"></a>[`scipy.signal.windows.get_window [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L2388) · Capability table · Runtime registration
- [ ] <a id="signal-windows-hamming-array-api"></a>[`scipy.signal.windows.hamming [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1122) · Capability table · Runtime registration
- [ ] <a id="signal-windows-hann-array-api"></a>[`scipy.signal.windows.hann [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Capability table · Runtime registration
- [ ] <a id="signal-windows-kaiser-array-api"></a>[`scipy.signal.windows.kaiser [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1203) · Capability table · Runtime registration
- [ ] <a id="signal-windows-kaiser-bessel-derived-array-api"></a>[`scipy.signal.windows.kaiser_bessel_derived [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1326) · Capability table · Runtime registration
- [ ] <a id="signal-windows-lanczos-array-api"></a>[`scipy.signal.windows.lanczos [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L2242) · Capability table · Runtime registration
- [ ] <a id="signal-windows-nuttall-array-api"></a>[`scipy.signal.windows.nuttall [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L498) · Capability table · Runtime registration
- [ ] <a id="signal-windows-parzen-array-api"></a>[`scipy.signal.windows.parzen [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L279) · Capability table · Runtime registration
- [ ] <a id="signal-windows-taylor-array-api"></a>[`scipy.signal.windows.taylor [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L1851) · Capability table · Runtime registration
- [ ] <a id="signal-windows-triang-array-api"></a>[`scipy.signal.windows.triang [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L210) · Capability table · Runtime registration
- [ ] <a id="signal-windows-tukey-array-api"></a>[`scipy.signal.windows.tukey [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L880) · Capability table · Runtime registration

<a id="section-sparse-linalg"></a>

## [`scipy.sparse.linalg`](../reference/sparse.linalg.md#sparse-linalg)

- [ ] <a id="sparse-linalg-linearoperator-array-api"></a>[`scipy.sparse.linalg.LinearOperator [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L72) · Capability table · Runtime registration
- [ ] <a id="sparse-linalg-aslinearoperator-array-api"></a>[`scipy.sparse.linalg.aslinearoperator [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_interface.py#L1166) · Capability table · Runtime registration
- [ ] <a id="sparse-linalg-bicg-array-api"></a>[`scipy.sparse.linalg.bicg [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L26) · Runtime registration
- [ ] <a id="sparse-linalg-bicgstab-array-api"></a>[`scipy.sparse.linalg.bicgstab [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L161) · Runtime registration
- [ ] <a id="sparse-linalg-cg-array-api"></a>[`scipy.sparse.linalg.cg [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L311) · Runtime registration
- [ ] <a id="sparse-linalg-cgs-array-api"></a>[`scipy.sparse.linalg.cgs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L434) · Runtime registration
- [ ] <a id="sparse-linalg-gcrotmk-array-api"></a>[`scipy.sparse.linalg.gcrotmk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/_gcrotmk.py#L187) · Runtime registration
- [ ] <a id="sparse-linalg-gmres-array-api"></a>[`scipy.sparse.linalg.gmres [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L593) · Runtime registration
- [ ] <a id="sparse-linalg-lgmres-array-api"></a>[`scipy.sparse.linalg.lgmres [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/lgmres.py#L17) · Runtime registration
- [ ] <a id="sparse-linalg-minres-array-api"></a>[`scipy.sparse.linalg.minres [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/minres.py#L13) · Runtime registration
- [ ] <a id="sparse-linalg-qmr-array-api"></a>[`scipy.sparse.linalg.qmr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/iterative.py#L856) · Runtime registration
- [ ] <a id="sparse-linalg-tfqmr-array-api"></a>[`scipy.sparse.linalg.tfqmr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/linalg/_isolve/tfqmr.py#L12) · Runtime registration

<a id="section-spatial-distance"></a>

## [`scipy.spatial.distance`](../reference/spatial.distance.md#spatial-distance)

- [ ] <a id="spatial-distance-rel-entr-array-api"></a>[`scipy.spatial.distance.rel_entr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · `ufunc to function`

<a id="section-spatial"></a>

## [`scipy.spatial`](../reference/spatial.md#spatial)

- [ ] <a id="spatial-distance-matrix-array-api"></a>[`scipy.spatial.distance_matrix [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L962) · Runtime registration
- [ ] <a id="spatial-minkowski-distance-array-api"></a>[`scipy.spatial.minkowski_distance [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L79) · Runtime registration
- [ ] <a id="spatial-minkowski-distance-p-array-api"></a>[`scipy.spatial.minkowski_distance_p [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_kdtree.py#L17) · Runtime registration
- [ ] <a id="spatial-tsearch-array-api"></a>[`scipy.spatial.tsearch [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/_qhull.pyx#L2206) · Runtime registration

<a id="section-spatial-transform"></a>

## [`scipy.spatial.transform`](../reference/spatial.transform.md#spatial-transform)

- [ ] <a id="spatial-transform-rigidtransform-array-api"></a>[`scipy.spatial.transform.RigidTransform [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L97) · Capability table · Runtime registration
- [ ] <a id="spatial-transform-rigidtransform-getitem-array-api"></a>[`scipy.spatial.transform.RigidTransform.__getitem__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1336) · Runtime registration
- [ ] <a id="spatial-transform-rigidtransform-init-array-api"></a>[`scipy.spatial.transform.RigidTransform.__init__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L431) · Runtime registration
- [ ] <a id="spatial-transform-rigidtransform-setitem-array-api"></a>[`scipy.spatial.transform.RigidTransform.__setitem__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1410) · Runtime registration
- [ ] <a id="spatial-transform-rigidtransform-apply-array-api"></a>[`scipy.spatial.transform.RigidTransform.apply [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1743) · Runtime registration
- [ ] <a id="spatial-transform-rigidtransform-from-matrix-array-api"></a>[`scipy.spatial.transform.RigidTransform.from_matrix [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L479) · Runtime registration
- [ ] <a id="spatial-transform-rotation-array-api"></a>[`scipy.spatial.transform.Rotation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L104) · Capability table · Runtime registration
- [ ] <a id="spatial-transform-rotation-getitem-array-api"></a>[`scipy.spatial.transform.Rotation.__getitem__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2150) · Runtime registration
- [ ] <a id="spatial-transform-rotation-init-array-api"></a>[`scipy.spatial.transform.Rotation.__init__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L408) · Runtime registration
- [ ] <a id="spatial-transform-rotation-setitem-array-api"></a>[`scipy.spatial.transform.Rotation.__setitem__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2233) · Runtime registration
- [ ] <a id="spatial-transform-rotation-align-vectors-array-api"></a>[`scipy.spatial.transform.Rotation.align_vectors [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2360) · Runtime registration
- [ ] <a id="spatial-transform-rotation-apply-array-api"></a>[`scipy.spatial.transform.Rotation.apply [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1575) · Runtime registration
- [ ] <a id="spatial-transform-rotation-as-davenport-array-api"></a>[`scipy.spatial.transform.Rotation.as_davenport [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1324) · Runtime registration
- [ ] <a id="spatial-transform-slerp-array-api"></a>[`scipy.spatial.transform.Slerp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2676) · Capability table · Runtime registration
- [ ] <a id="spatial-transform-slerp-init-array-api"></a>[`scipy.spatial.transform.Slerp.__init__ [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2757) · Runtime registration

<a id="section-special"></a>

## [`scipy.special`](../reference/special.md#special)

- [ ] <a id="special-bdtr-array-api"></a>[`scipy.special.bdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-bdtrc-array-api"></a>[`scipy.special.bdtrc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-bdtri-array-api"></a>[`scipy.special.bdtri [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-betainc-array-api"></a>[`scipy.special.betainc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-betaincc-array-api"></a>[`scipy.special.betaincc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-betaincinv-array-api"></a>[`scipy.special.betaincinv [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-betaln-array-api"></a>[`scipy.special.betaln [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-binom-array-api"></a>[`scipy.special.binom [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-boxcox-array-api"></a>[`scipy.special.boxcox [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-boxcox1p-array-api"></a>[`scipy.special.boxcox1p [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-cbrt-array-api"></a>[`scipy.special.cbrt [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-chdtr-array-api"></a>[`scipy.special.chdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-chdtrc-array-api"></a>[`scipy.special.chdtrc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-chdtri-array-api"></a>[`scipy.special.chdtri [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-cosdg-array-api"></a>[`scipy.special.cosdg [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-cosm1-array-api"></a>[`scipy.special.cosm1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-cotdg-array-api"></a>[`scipy.special.cotdg [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-digamma-array-api"></a>[`scipy.special.digamma [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-ellipk-array-api"></a>[`scipy.special.ellipk [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-ellipkm1-array-api"></a>[`scipy.special.ellipkm1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-entr-array-api"></a>[`scipy.special.entr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-erf-array-api"></a>[`scipy.special.erf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-erfc-array-api"></a>[`scipy.special.erfc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-erfcx-array-api"></a>[`scipy.special.erfcx [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-erfinv-array-api"></a>[`scipy.special.erfinv [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-exp1-array-api"></a>[`scipy.special.exp1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-exp10-array-api"></a>[`scipy.special.exp10 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-exp2-array-api"></a>[`scipy.special.exp2 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-expi-array-api"></a>[`scipy.special.expi [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-expit-array-api"></a>[`scipy.special.expit [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-expn-array-api"></a>[`scipy.special.expn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-exprel-array-api"></a>[`scipy.special.exprel [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-fdtr-array-api"></a>[`scipy.special.fdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-fdtrc-array-api"></a>[`scipy.special.fdtrc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-fdtri-array-api"></a>[`scipy.special.fdtri [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gamma-array-api"></a>[`scipy.special.gamma [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gammainc-array-api"></a>[`scipy.special.gammainc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gammaincc-array-api"></a>[`scipy.special.gammaincc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gammainccinv-array-api"></a>[`scipy.special.gammainccinv [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gammaincinv-array-api"></a>[`scipy.special.gammaincinv [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gammaln-array-api"></a>[`scipy.special.gammaln [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gammasgn-array-api"></a>[`scipy.special.gammasgn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gdtr-array-api"></a>[`scipy.special.gdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-gdtrc-array-api"></a>[`scipy.special.gdtrc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-huber-array-api"></a>[`scipy.special.huber [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-hyp1f1-array-api"></a>[`scipy.special.hyp1f1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-i0-array-api"></a>[`scipy.special.i0 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-i0e-array-api"></a>[`scipy.special.i0e [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-i1-array-api"></a>[`scipy.special.i1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-i1e-array-api"></a>[`scipy.special.i1e [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-inv-boxcox-array-api"></a>[`scipy.special.inv_boxcox [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-inv-boxcox1p-array-api"></a>[`scipy.special.inv_boxcox1p [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-j0-array-api"></a>[`scipy.special.j0 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-j1-array-api"></a>[`scipy.special.j1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-k0-array-api"></a>[`scipy.special.k0 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-k0e-array-api"></a>[`scipy.special.k0e [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-k1-array-api"></a>[`scipy.special.k1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-k1e-array-api"></a>[`scipy.special.k1e [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-kl-div-array-api"></a>[`scipy.special.kl_div [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-log-ndtr-array-api"></a>[`scipy.special.log_ndtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-log-softmax-array-api"></a>[`scipy.special.log_softmax [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_logsumexp.py#L351) · Capability table · Runtime registration
- [ ] <a id="special-loggamma-array-api"></a>[`scipy.special.loggamma [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-logit-array-api"></a>[`scipy.special.logit [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-logsumexp-array-api"></a>[`scipy.special.logsumexp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_logsumexp.py#L16) · Capability table · Runtime registration
- [ ] <a id="special-lpmv-array-api"></a>[`scipy.special.lpmv [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-multigammaln-array-api"></a>[`scipy.special.multigammaln [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Capability table · Runtime registration
- [ ] <a id="special-nbdtr-array-api"></a>[`scipy.special.nbdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-nbdtrc-array-api"></a>[`scipy.special.nbdtrc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-nbdtri-array-api"></a>[`scipy.special.nbdtri [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-ndtr-array-api"></a>[`scipy.special.ndtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-ndtri-array-api"></a>[`scipy.special.ndtri [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-pdtr-array-api"></a>[`scipy.special.pdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-pdtrc-array-api"></a>[`scipy.special.pdtrc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-pdtri-array-api"></a>[`scipy.special.pdtri [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-poch-array-api"></a>[`scipy.special.poch [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-polygamma-array-api"></a>[`scipy.special.polygamma [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Capability table · Runtime registration
- [ ] <a id="special-pseudo-huber-array-api"></a>[`scipy.special.pseudo_huber [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-psi-array-api"></a>[`scipy.special.psi [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-radian-array-api"></a>[`scipy.special.radian [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-rel-entr-array-api"></a>[`scipy.special.rel_entr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-rgamma-array-api"></a>[`scipy.special.rgamma [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-sinc-array-api"></a>[`scipy.special.sinc [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Capability table · Runtime registration · `_ArrayFunctionDispatcher to function`
- [ ] <a id="special-sindg-array-api"></a>[`scipy.special.sindg [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-softmax-array-api"></a>[`scipy.special.softmax [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_logsumexp.py#L252) · Capability table · Runtime registration
- [ ] <a id="special-spence-array-api"></a>[`scipy.special.spence [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-stdtr-array-api"></a>[`scipy.special.stdtr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-stdtrit-array-api"></a>[`scipy.special.stdtrit [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-tandg-array-api"></a>[`scipy.special.tandg [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-xlog1py-array-api"></a>[`scipy.special.xlog1py [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-xlogy-array-api"></a>[`scipy.special.xlogy [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-y0-array-api"></a>[`scipy.special.y0 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-y1-array-api"></a>[`scipy.special.y1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-yn-array-api"></a>[`scipy.special.yn [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Capability table · Runtime registration · `ufunc to function`
- [ ] <a id="special-zeta-array-api"></a>[`scipy.special.zeta [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Capability table · Runtime registration
- [ ] <a id="special-zetac-array-api"></a>[`scipy.special.zetac [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Capability table · Runtime registration · `ufunc to function`

<a id="section-stats"></a>

## [`scipy.stats`](../reference/stats.md#stats)

- [ ] <a id="stats-abs-array-api"></a>[`scipy.stats.abs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5626) · Runtime registration
- [ ] <a id="stats-alexandergovern-array-api"></a>[`scipy.stats.alexandergovern [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L4070) · Capability table · Runtime registration
- [ ] <a id="stats-anderson-array-api"></a>[`scipy.stats.anderson [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L2370) · Runtime registration
- [ ] <a id="stats-anderson-ksamp-array-api"></a>[`scipy.stats.anderson_ksamp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L2759) · Runtime registration
- [ ] <a id="stats-ansari-array-api"></a>[`scipy.stats.ansari [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L3049) · Capability table · Runtime registration
- [ ] <a id="stats-barnard-exact-array-api"></a>[`scipy.stats.barnard_exact [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L1016) · Runtime registration
- [ ] <a id="stats-bartlett-array-api"></a>[`scipy.stats.bartlett [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L3271) · Capability table · Runtime registration
- [ ] <a id="stats-bayes-mvs-array-api"></a>[`scipy.stats.bayes_mvs [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L63) · Runtime registration
- [ ] <a id="stats-binned-statistic-array-api"></a>[`scipy.stats.binned_statistic [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_binned_statistic.py#L19) · Runtime registration
- [ ] <a id="stats-binned-statistic-2d-array-api"></a>[`scipy.stats.binned_statistic_2d [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_binned_statistic.py#L199) · Runtime registration
- [ ] <a id="stats-binned-statistic-dd-array-api"></a>[`scipy.stats.binned_statistic_dd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_binned_statistic.py#L381) · Runtime registration
- [ ] <a id="stats-binomtest-array-api"></a>[`scipy.stats.binomtest [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_binomtest.py#L187) · Capability table · Runtime registration
- [ ] <a id="stats-bootstrap-array-api"></a>[`scipy.stats.bootstrap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_resampling.py#L300) · Capability table · Runtime registration
- [ ] <a id="stats-boschloo-exact-array-api"></a>[`scipy.stats.boschloo_exact [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L1290) · Runtime registration
- [ ] <a id="stats-boxcox-array-api"></a>[`scipy.stats.boxcox [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L1092) · Runtime registration
- [ ] <a id="stats-boxcox-llf-array-api"></a>[`scipy.stats.boxcox_llf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L913) · Capability table · Runtime registration
- [ ] <a id="stats-boxcox-normmax-array-api"></a>[`scipy.stats.boxcox_normmax [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L1264) · Runtime registration
- [ ] <a id="stats-boxcox-normplot-array-api"></a>[`scipy.stats.boxcox_normplot [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L1548) · Runtime registration
- [ ] <a id="stats-brunnermunzel-array-api"></a>[`scipy.stats.brunnermunzel [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8791) · Capability table · Runtime registration
- [ ] <a id="stats-bws-test-array-api"></a>[`scipy.stats.bws_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_bws_test.py#L86) · Capability table · Runtime registration
- [ ] <a id="stats-chatterjeexi-array-api"></a>[`scipy.stats.chatterjeexi [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_correlation.py#L94) · Capability table · Runtime registration
- [ ] <a id="stats-chi2-contingency-array-api"></a>[`scipy.stats.chi2_contingency [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/contingency.py#L149) · Runtime registration
- [ ] <a id="stats-chisquare-array-api"></a>[`scipy.stats.chisquare [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L7308) · Capability table · Runtime registration
- [ ] <a id="stats-circmean-array-api"></a>[`scipy.stats.circmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L4399) · Capability table · Runtime registration
- [ ] <a id="stats-circstd-array-api"></a>[`scipy.stats.circstd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L4588) · Capability table · Runtime registration
- [ ] <a id="stats-circvar-array-api"></a>[`scipy.stats.circvar [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L4493) · Capability table · Runtime registration
- [ ] <a id="stats-combine-pvalues-array-api"></a>[`scipy.stats.combine_pvalues [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8932) · Capability table · Runtime registration
- [ ] <a id="stats-cramervonmises-array-api"></a>[`scipy.stats.cramervonmises [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L562) · Capability table · Runtime registration
- [ ] <a id="stats-cramervonmises-2samp-array-api"></a>[`scipy.stats.cramervonmises_2samp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L1671) · Capability table · Runtime registration
- [ ] <a id="stats-cumfreq-array-api"></a>[`scipy.stats.cumfreq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2348) · Capability table · Runtime registration
- [ ] <a id="stats-describe-array-api"></a>[`scipy.stats.describe [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1447) · Capability table · Runtime registration
- [ ] <a id="stats-differential-entropy-array-api"></a>[`scipy.stats.differential_entropy [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_entropy.py#L180) · Capability table · Runtime registration
- [ ] <a id="stats-directional-stats-array-api"></a>[`scipy.stats.directional_stats [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L4718) · Capability table · Runtime registration
- [ ] <a id="stats-dunnett-array-api"></a>[`scipy.stats.dunnett [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_multicomp.py#L191) · Runtime registration
- [ ] <a id="stats-ecdf-array-api"></a>[`scipy.stats.ecdf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_survival.py#L254) · Runtime registration
- [ ] <a id="stats-energy-distance-array-api"></a>[`scipy.stats.energy_distance [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10012) · Runtime registration
- [ ] <a id="stats-entropy-array-api"></a>[`scipy.stats.entropy [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_entropy.py#L27) · Capability table · Runtime registration
- [ ] <a id="stats-epps-singleton-2samp-array-api"></a>[`scipy.stats.epps_singleton_2samp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L36) · Capability table · Runtime registration
- [ ] <a id="stats-estimated-cdf-array-api"></a>[`scipy.stats.estimated_cdf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_quantile.py#L554) · Capability table · Runtime registration
- [ ] <a id="stats-exp-array-api"></a>[`scipy.stats.exp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5669) · Runtime registration
- [ ] <a id="stats-expectile-array-api"></a>[`scipy.stats.expectile [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10473) · Capability table · Runtime registration
- [ ] <a id="stats-f-oneway-array-api"></a>[`scipy.stats.f_oneway [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3774) · Capability table · Runtime registration
- [ ] <a id="stats-false-discovery-control-array-api"></a>[`scipy.stats.false_discovery_control [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L4858) · Capability table · Runtime registration
- [ ] <a id="stats-fisher-exact-array-api"></a>[`scipy.stats.fisher_exact [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L4824) · Runtime registration
- [ ] <a id="stats-fit-array-api"></a>[`scipy.stats.fit [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_fit.py#L318) · Runtime registration
- [ ] <a id="stats-fligner-array-api"></a>[`scipy.stats.fligner [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L3541) · Capability table · Runtime registration
- [ ] <a id="stats-friedmanchisquare-array-api"></a>[`scipy.stats.friedmanchisquare [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8688) · Capability table · Runtime registration
- [ ] <a id="stats-gmean-array-api"></a>[`scipy.stats.gmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L154) · Capability table · Runtime registration
- [ ] <a id="stats-goodness-of-fit-array-api"></a>[`scipy.stats.goodness_of_fit [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_fit.py#L745) · Runtime registration
- [ ] <a id="stats-gstd-array-api"></a>[`scipy.stats.gstd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2934) · Capability table · Runtime registration
- [ ] <a id="stats-gzscore-array-api"></a>[`scipy.stats.gzscore [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2758) · Capability table · Runtime registration
- [ ] <a id="stats-hmean-array-api"></a>[`scipy.stats.hmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L241) · Capability table · Runtime registration
- [ ] <a id="stats-iqr-array-api"></a>[`scipy.stats.iqr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3064) · Capability table · Runtime registration
- [ ] <a id="stats-jarque-bera-array-api"></a>[`scipy.stats.jarque_bera [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1870) · Capability table · Runtime registration
- [ ] <a id="stats-kendalltau-array-api"></a>[`scipy.stats.kendalltau [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L5577) · Capability table · Runtime registration
- [ ] <a id="stats-kruskal-array-api"></a>[`scipy.stats.kruskal [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8577) · Capability table · Runtime registration
- [ ] <a id="stats-ks-1samp-array-api"></a>[`scipy.stats.ks_1samp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L7509) · Capability table · Runtime registration
- [ ] <a id="stats-ks-2samp-array-api"></a>[`scipy.stats.ks_2samp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L7879) · Capability table · Runtime registration
- [ ] <a id="stats-kstat-array-api"></a>[`scipy.stats.kstat [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L242) · Capability table · Runtime registration
- [ ] <a id="stats-kstatvar-array-api"></a>[`scipy.stats.kstatvar [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L348) · Capability table · Runtime registration
- [ ] <a id="stats-kstest-array-api"></a>[`scipy.stats.kstest [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8225) · Capability table · Runtime registration
- [ ] <a id="stats-kurtosis-array-api"></a>[`scipy.stats.kurtosis [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1338) · Capability table · Runtime registration
- [ ] <a id="stats-kurtosistest-array-api"></a>[`scipy.stats.kurtosistest [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1681) · Capability table · Runtime registration
- [ ] <a id="stats-levene-array-api"></a>[`scipy.stats.levene [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L3391) · Capability table · Runtime registration
- [ ] <a id="stats-linregress-array-api"></a>[`scipy.stats.linregress [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10793) · Capability table · Runtime registration
- [ ] <a id="stats-lmoment-array-api"></a>[`scipy.stats.lmoment [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10679) · Capability table · Runtime registration
- [ ] <a id="stats-log-array-api"></a>[`scipy.stats.log [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L5716) · Runtime registration
- [ ] <a id="stats-logrank-array-api"></a>[`scipy.stats.logrank [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_survival.py#L489) · Runtime registration
- [ ] <a id="stats-make-distribution-array-api"></a>[`scipy.stats.make_distribution [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L3850) · Runtime registration
- [ ] <a id="stats-mannwhitneyu-array-api"></a>[`scipy.stats.mannwhitneyu [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_mannwhitneyu.py#L246) · Capability table · Runtime registration
- [ ] <a id="stats-median-abs-deviation-array-api"></a>[`scipy.stats.median_abs_deviation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3234) · Capability table · Runtime registration
- [ ] <a id="stats-median-test-array-api"></a>[`scipy.stats.median_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L4165) · Runtime registration
- [ ] <a id="stats-mode-array-api"></a>[`scipy.stats.mode [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L501) · Capability table · Runtime registration
- [ ] <a id="stats-moment-array-api"></a>[`scipy.stats.moment [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1083) · Capability table · Runtime registration
- [ ] <a id="stats-monte-carlo-test-array-api"></a>[`scipy.stats.monte_carlo_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_resampling.py#L795) · Capability table · Runtime registration
- [ ] <a id="stats-mood-array-api"></a>[`scipy.stats.mood [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L3770) · Capability table · Runtime registration
- [ ] <a id="stats-multiscale-graphcorr-array-api"></a>[`scipy.stats.multiscale_graphcorr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_mgc.py#L100) · Runtime registration
- [ ] <a id="stats-mvsdist-array-api"></a>[`scipy.stats.mvsdist [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L163) · Runtime registration
- [ ] <a id="stats-normaltest-array-api"></a>[`scipy.stats.normaltest [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1792) · Capability table · Runtime registration
- [ ] <a id="stats-obrientransform-array-api"></a>[`scipy.stats.obrientransform [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2510) · Capability table · Runtime registration
- [ ] <a id="stats-order-statistic-array-api"></a>[`scipy.stats.order_statistic [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4954) · Runtime registration
- [ ] <a id="stats-page-trend-test-array-api"></a>[`scipy.stats.page_trend_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_page_trend_test.py#L21) · Runtime registration
- [ ] <a id="stats-pearsonr-array-api"></a>[`scipy.stats.pearsonr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L4400) · Capability table · Runtime registration
- [ ] <a id="stats-percentileofscore-array-api"></a>[`scipy.stats.percentileofscore [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2078) · Runtime registration
- [ ] <a id="stats-permutation-test-array-api"></a>[`scipy.stats.permutation_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_resampling.py#L1679) · Capability table · Runtime registration
- [ ] <a id="stats-pmean-array-api"></a>[`scipy.stats.pmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L340) · Capability table · Runtime registration
- [ ] <a id="stats-pointbiserialr-array-api"></a>[`scipy.stats.pointbiserialr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L5476) · Capability table · Runtime registration
- [ ] <a id="stats-poisson-means-test-array-api"></a>[`scipy.stats.poisson_means_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L203) · Runtime registration
- [ ] <a id="stats-power-array-api"></a>[`scipy.stats.power [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_resampling.py#L1136) · Capability table · Runtime registration
- [ ] <a id="stats-power-divergence-array-api"></a>[`scipy.stats.power_divergence [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L7061) · Capability table · Runtime registration
- [ ] <a id="stats-ppcc-max-array-api"></a>[`scipy.stats.ppcc_max [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L703) · Runtime registration
- [ ] <a id="stats-ppcc-plot-array-api"></a>[`scipy.stats.ppcc_plot [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L792) · Runtime registration
- [ ] <a id="stats-probplot-array-api"></a>[`scipy.stats.probplot [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L539) · Runtime registration
- [ ] <a id="stats-quantile-array-api"></a>[`scipy.stats.quantile [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_quantile.py#L161) · Capability table · Runtime registration
- [ ] <a id="stats-quantile-test-array-api"></a>[`scipy.stats.quantile_test [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L9326) · Capability table · Runtime registration
- [ ] <a id="stats-rankdata-array-api"></a>[`scipy.stats.rankdata [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10229) · Capability table · Runtime registration
- [ ] <a id="stats-ranksums-array-api"></a>[`scipy.stats.ranksums [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8470) · Runtime registration
- [ ] <a id="stats-relfreq-array-api"></a>[`scipy.stats.relfreq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2431) · Capability table · Runtime registration
- [ ] <a id="stats-scoreatpercentile-array-api"></a>[`scipy.stats.scoreatpercentile [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1953) · Runtime registration
- [ ] <a id="stats-sem-array-api"></a>[`scipy.stats.sem [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2593) · Capability table · Runtime registration
- [ ] <a id="stats-shapiro-array-api"></a>[`scipy.stats.shapiro [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L2103) · Capability table · Runtime registration
- [ ] <a id="stats-siegelslopes-array-api"></a>[`scipy.stats.siegelslopes [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_correlation.py#L519) · Capability table · Runtime registration
- [ ] <a id="stats-sigmaclip-array-api"></a>[`scipy.stats.sigmaclip [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3379) · Capability table · Runtime registration
- [ ] <a id="stats-skew-array-api"></a>[`scipy.stats.skew [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1237) · Capability table · Runtime registration
- [ ] <a id="stats-skewtest-array-api"></a>[`scipy.stats.skewtest [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L1577) · Capability table · Runtime registration
- [ ] <a id="stats-sobol-indices-array-api"></a>[`scipy.stats.sobol_indices [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_sensitivity_analysis.py#L245) · Runtime registration
- [ ] <a id="stats-somersd-array-api"></a>[`scipy.stats.somersd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L803) · Runtime registration
- [ ] <a id="stats-spearmanr-array-api"></a>[`scipy.stats.spearmanr [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L5204) · Runtime registration
- [ ] <a id="stats-spearmanrho-array-api"></a>[`scipy.stats.spearmanrho [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_correlation.py#L254) · Capability table · Runtime registration
- [ ] <a id="stats-theilslopes-array-api"></a>[`scipy.stats.theilslopes [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_correlation.py#L396) · Capability table · Runtime registration
- [ ] <a id="stats-tiecorrect-array-api"></a>[`scipy.stats.tiecorrect [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L8420) · Runtime registration
- [ ] <a id="stats-tmax-array-api"></a>[`scipy.stats.tmax [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L848) · Capability table · Runtime registration
- [ ] <a id="stats-tmean-array-api"></a>[`scipy.stats.tmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L668) · Capability table · Runtime registration
- [ ] <a id="stats-tmin-array-api"></a>[`scipy.stats.tmin [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L784) · Capability table · Runtime registration
- [ ] <a id="stats-trim1-array-api"></a>[`scipy.stats.trim1 [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3561) · Runtime registration
- [ ] <a id="stats-trim-mean-array-api"></a>[`scipy.stats.trim_mean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3650) · Capability table · Runtime registration
- [ ] <a id="stats-trimboth-array-api"></a>[`scipy.stats.trimboth [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L3474) · Runtime registration
- [ ] <a id="stats-truncate-array-api"></a>[`scipy.stats.truncate [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_distribution_infrastructure.py#L4522) · Runtime registration
- [ ] <a id="stats-tsem-array-api"></a>[`scipy.stats.tsem [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L964) · Capability table · Runtime registration
- [ ] <a id="stats-tstd-array-api"></a>[`scipy.stats.tstd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L911) · Capability table · Runtime registration
- [ ] <a id="stats-ttest-1samp-array-api"></a>[`scipy.stats.ttest_1samp [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Capability table · Runtime registration
- [ ] <a id="stats-ttest-ind-array-api"></a>[`scipy.stats.ttest_ind [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6551) · Capability table · Runtime registration
- [ ] <a id="stats-ttest-ind-from-stats-array-api"></a>[`scipy.stats.ttest_ind_from_stats [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6405) · Capability table · Runtime registration
- [ ] <a id="stats-ttest-rel-array-api"></a>[`scipy.stats.ttest_rel [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6935) · Capability table · Runtime registration
- [ ] <a id="stats-tukey-hsd-array-api"></a>[`scipy.stats.tukey_hsd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_hypotests.py#L1991) · Runtime registration
- [ ] <a id="stats-tvar-array-api"></a>[`scipy.stats.tvar [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L724) · Capability table · Runtime registration
- [ ] <a id="stats-variation-array-api"></a>[`scipy.stats.variation [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_variation.py#L20) · Capability table · Runtime registration
- [ ] <a id="stats-wasserstein-distance-array-api"></a>[`scipy.stats.wasserstein_distance [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L9919) · Runtime registration
- [ ] <a id="stats-wasserstein-distance-nd-array-api"></a>[`scipy.stats.wasserstein_distance_nd [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L9713) · Runtime registration
- [ ] <a id="stats-weightedtau-array-api"></a>[`scipy.stats.weightedtau [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L5834) · Runtime registration
- [ ] <a id="stats-wilcoxon-array-api"></a>[`scipy.stats.wilcoxon [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L3926) · Capability table · Runtime registration
- [ ] <a id="stats-yeojohnson-array-api"></a>[`scipy.stats.yeojohnson [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L1617) · Runtime registration
- [ ] <a id="stats-yeojohnson-llf-array-api"></a>[`scipy.stats.yeojohnson_llf [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L1763) · Capability table · Runtime registration
- [ ] <a id="stats-yeojohnson-normmax-array-api"></a>[`scipy.stats.yeojohnson_normmax [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L1924) · Runtime registration
- [ ] <a id="stats-yeojohnson-normplot-array-api"></a>[`scipy.stats.yeojohnson_normplot [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_morestats.py#L2028) · Runtime registration
- [ ] <a id="stats-zmap-array-api"></a>[`scipy.stats.zmap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2853) · Capability table · Runtime registration
- [ ] <a id="stats-zscore-array-api"></a>[`scipy.stats.zscore [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Capability table · Runtime registration

<a id="section-stats-contingency"></a>

## [`scipy.stats.contingency`](../reference/stats.contingency.md#stats-contingency)

- [ ] <a id="stats-contingency-association-array-api"></a>[`scipy.stats.contingency.association [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/contingency.py#L426) · Runtime registration
- [ ] <a id="stats-contingency-chi2-contingency-array-api"></a>[`scipy.stats.contingency.chi2_contingency [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/contingency.py#L149) · Runtime registration
- [ ] <a id="stats-contingency-expected-freq-array-api"></a>[`scipy.stats.contingency.expected_freq [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/contingency.py#L94) · Runtime registration
- [ ] <a id="stats-contingency-margins-array-api"></a>[`scipy.stats.contingency.margins [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/contingency.py#L41) · Runtime registration

<a id="section-stats-distributions"></a>

## [`scipy.stats.distributions`](../reference/stats.distributions.md#stats-distributions)

- [ ] <a id="stats-distributions-entropy-array-api"></a>[`scipy.stats.distributions.entropy [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_entropy.py#L27) · Runtime registration

<a id="section-stats-mstats"></a>

## [`scipy.stats.mstats`](../reference/stats.mstats.md#stats-mstats)

- [ ] <a id="stats-mstats-chisquare-array-api"></a>[`scipy.stats.mstats.chisquare [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L7308) · Capability table · Runtime registration
- [ ] <a id="stats-mstats-gmean-array-api"></a>[`scipy.stats.mstats.gmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L154) · Capability table · Runtime registration
- [ ] <a id="stats-mstats-hmean-array-api"></a>[`scipy.stats.mstats.hmean [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L241) · Capability table · Runtime registration
- [ ] <a id="stats-mstats-zmap-array-api"></a>[`scipy.stats.mstats.zmap [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2853) · Capability table · Runtime registration
- [ ] <a id="stats-mstats-zscore-array-api"></a>[`scipy.stats.mstats.zscore [Array API]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Capability table · Runtime registration
