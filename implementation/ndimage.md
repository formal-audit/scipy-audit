# `ndimage`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`ndimage/__init__.py`](#file-scipy-ndimage-__init__-py) · [`ndimage/_delegators.py`](#file-scipy-ndimage-_delegators-py) · [`ndimage/_filters.py`](#file-scipy-ndimage-_filters-py) · [`ndimage/_fourier.py`](#file-scipy-ndimage-_fourier-py) · [`ndimage/_interpolation.py`](#file-scipy-ndimage-_interpolation-py) · [`ndimage/_measurements.py`](#file-scipy-ndimage-_measurements-py)

[`ndimage/_morphology.py`](#file-scipy-ndimage-_morphology-py) · [`ndimage/_ndimage_api.py`](#file-scipy-ndimage-_ndimage_api-py) · [`ndimage/_ni_docstrings.py`](#file-scipy-ndimage-_ni_docstrings-py) · [`ndimage/_ni_support.py`](#file-scipy-ndimage-_ni_support-py) · [`ndimage/_support_alternative_backends.py`](#file-scipy-ndimage-_support_alternative_backends-py) · [`ndimage/filters.py`](#file-scipy-ndimage-filters-py)

[`ndimage/fourier.py`](#file-scipy-ndimage-fourier-py) · [`ndimage/interpolation.py`](#file-scipy-ndimage-interpolation-py) · [`ndimage/measurements.py`](#file-scipy-ndimage-measurements-py) · [`ndimage/morphology.py`](#file-scipy-ndimage-morphology-py)

<a id="file-scipy-ndimage-__init__-py"></a>

## [`scipy/ndimage/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-_delegators-py"></a>

## [`scipy/ndimage/_delegators.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py)

- [ ] <a id="scipy-ndimage-_delegators-py-l31-affine-transform-signature"></a>[`affine_transform_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L31) · `function` · L31
- [ ] <a id="scipy-ndimage-_delegators-py-l37-binary-closing-signature"></a>[`binary_closing_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L37) · `function` · L37
- [ ] <a id="scipy-ndimage-_delegators-py-l45-binary-dilation-signature"></a>[`binary_dilation_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L45) · `function` · L45
- [ ] <a id="scipy-ndimage-_delegators-py-l53-binary-fill-holes-signature"></a>[`binary_fill_holes_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L53) · `function` · L53
- [ ] <a id="scipy-ndimage-_delegators-py-l59-label-signature"></a>[`label_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L59) · `function` · L59
- [ ] <a id="scipy-ndimage-_delegators-py-l63-binary-hit-or-miss-signature"></a>[`binary_hit_or_miss_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L63) · `function` · L63
- [ ] <a id="scipy-ndimage-_delegators-py-l69-binary-propagation-signature"></a>[`binary_propagation_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L69) · `function` · L69
- [ ] <a id="scipy-ndimage-_delegators-py-l75-convolve-signature"></a>[`convolve_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L75) · `function` · L75
- [ ] <a id="scipy-ndimage-_delegators-py-l81-convolve1d-signature"></a>[`convolve1d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L81) · `function` · L81
- [ ] <a id="scipy-ndimage-_delegators-py-l87-distance-transform-bf-signature"></a>[`distance_transform_bf_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L87) · `function` · L87
- [ ] <a id="scipy-ndimage-_delegators-py-l94-distance-transform-cdt-signature"></a>[`distance_transform_cdt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L94) · `function` · L94
- [ ] <a id="scipy-ndimage-_delegators-py-l101-distance-transform-edt-signature"></a>[`distance_transform_edt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L101) · `function` · L101
- [ ] <a id="scipy-ndimage-_delegators-py-l108-find-objects-signature"></a>[`find_objects_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L108) · `function` · L108
- [ ] <a id="scipy-ndimage-_delegators-py-l112-fourier-ellipsoid-signature"></a>[`fourier_ellipsoid_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L112) · `function` · L112
- [ ] <a id="scipy-ndimage-_delegators-py-l118-fourier-gaussian-signature"></a>[`fourier_gaussian_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L118) · `function` · L118
- [ ] <a id="scipy-ndimage-_delegators-py-l121-fourier-shift-signature"></a>[`fourier_shift_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L121) · `function` · L121
- [ ] <a id="scipy-ndimage-_delegators-py-l125-gaussian-filter-signature"></a>[`gaussian_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L125) · `function` · L125
- [ ] <a id="scipy-ndimage-_delegators-py-l129-gaussian-filter1d-signature"></a>[`gaussian_filter1d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L129) · `function` · L129
- [ ] <a id="scipy-ndimage-_delegators-py-l135-gaussian-gradient-magnitude-signature"></a>[`gaussian_gradient_magnitude_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L135) · `function` · L135
- [ ] <a id="scipy-ndimage-_delegators-py-l141-generate-binary-structure-signature"></a>[`generate_binary_structure_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L141) · `function` · L141
- [ ] <a id="scipy-ndimage-_delegators-py-l146-generic-filter-signature"></a>[`generic_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L146) · `function` · L146
- [ ] <a id="scipy-ndimage-_delegators-py-l153-generic-filter1d-signature"></a>[`generic_filter1d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L153) · `function` · L153
- [ ] <a id="scipy-ndimage-_delegators-py-l159-generic-gradient-magnitude-signature"></a>[`generic_gradient_magnitude_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L159) · `function` · L159
- [ ] <a id="scipy-ndimage-_delegators-py-l166-generic-laplace-signature"></a>[`generic_laplace_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L166) · `function` · L166
- [ ] <a id="scipy-ndimage-_delegators-py-l171-geometric-transform-signature"></a>[`geometric_transform_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L171) · `function` · L171
- [ ] <a id="scipy-ndimage-_delegators-py-l177-histogram-signature"></a>[`histogram_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L177) · `function` · L177
- [ ] <a id="scipy-ndimage-_delegators-py-l181-iterate-structure-signature"></a>[`iterate_structure_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L181) · `function` · L181
- [ ] <a id="scipy-ndimage-_delegators-py-l185-labeled-comprehension-signature"></a>[`labeled_comprehension_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L185) · `function` · L185
- [ ] <a id="scipy-ndimage-_delegators-py-l189-laplace-signature"></a>[`laplace_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L189) · `function` · L189
- [ ] <a id="scipy-ndimage-_delegators-py-l193-map-coordinates-signature"></a>[`map_coordinates_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L193) · `function` · L193
- [ ] <a id="scipy-ndimage-_delegators-py-l197-maximum-filter1d-signature"></a>[`maximum_filter1d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L197) · `function` · L197
- [ ] <a id="scipy-ndimage-_delegators-py-l204-maximum-signature"></a>[`maximum_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L204) · `function` · L204
- [ ] <a id="scipy-ndimage-_delegators-py-l222-median-filter-signature"></a>[`median_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L222) · `function` · L222
- [ ] <a id="scipy-ndimage-_delegators-py-l231-morphological-gradient-signature"></a>[`morphological_gradient_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L231) · `function` · L231
- [ ] <a id="scipy-ndimage-_delegators-py-l245-percentile-filter-signature"></a>[`percentile_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L245) · `function` · L245
- [ ] <a id="scipy-ndimage-_delegators-py-l251-prewitt-signature"></a>[`prewitt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L251) · `function` · L251
- [ ] <a id="scipy-ndimage-_delegators-py-l257-rank-filter-signature"></a>[`rank_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L257) · `function` · L257
- [ ] <a id="scipy-ndimage-_delegators-py-l263-rotate-signature"></a>[`rotate_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L263) · `function` · L263
- [ ] <a id="scipy-ndimage-_delegators-py-l269-shift-signature"></a>[`shift_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L269) · `function` · L269
- [ ] <a id="scipy-ndimage-_delegators-py-l273-spline-filter-signature"></a>[`spline_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L273) · `function` · L273
- [ ] <a id="scipy-ndimage-_delegators-py-l277-spline-filter1d-signature"></a>[`spline_filter1d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L277) · `function` · L277
- [ ] <a id="scipy-ndimage-_delegators-py-l283-uniform-filter-signature"></a>[`uniform_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L283) · `function` · L283
- [ ] <a id="scipy-ndimage-_delegators-py-l287-value-indices-signature"></a>[`value_indices_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L287) · `function` · L287
- [ ] <a id="scipy-ndimage-_delegators-py-l291-vectorized-filter-signature"></a>[`vectorized_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L291) · `function` · L291
- [ ] <a id="scipy-ndimage-_delegators-py-l297-watershed-ift-signature"></a>[`watershed_ift_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L297) · `function` · L297
- [ ] <a id="scipy-ndimage-_delegators-py-l301-zoom-signature"></a>[`zoom_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_delegators.py#L301) · `function` · L301

<a id="file-scipy-ndimage-_filters-py"></a>

## [`scipy/ndimage/_filters.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py)

- [ ] <a id="scipy-ndimage-_filters-py-l55-vectorized-filter-iv"></a>[`_vectorized_filter_iv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L55) · `function` · L55
- [ ] <a id="scipy-ndimage-_filters-py-l95-vectorized-filter-iv-footprinted-function"></a>[`_vectorized_filter_iv.footprinted_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L95) · `nested` · L95
- [ ] <a id="scipy-ndimage-_filters-py-l169-vectorized-filter-iv-wrapped-function"></a>[`_vectorized_filter_iv.wrapped_function`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L169) · `nested` · L169
- [ ] <a id="scipy-ndimage-_filters-py-l206-vectorized-filter"></a>[`vectorized_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L206) · `function` · L206
- [ ] <a id="scipy-ndimage-_filters-py-l483-invalid-origin"></a>[`_invalid_origin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L483) · `function` · L483
- [ ] <a id="scipy-ndimage-_filters-py-l487-complex-via-real-components"></a>[`_complex_via_real_components`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L487) · `function` · L487
- [ ] <a id="scipy-ndimage-_filters-py-l516-expand-origin"></a>[`_expand_origin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L516) · `function` · L516
- [ ] <a id="scipy-ndimage-_filters-py-l528-expand-footprint"></a>[`_expand_footprint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L528) · `function` · L528
- [ ] <a id="scipy-ndimage-_filters-py-l543-expand-mode"></a>[`_expand_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L543) · `function` · L543
- [ ] <a id="scipy-ndimage-_filters-py-l556-correlate1d"></a>[`correlate1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L556) · `function` · L556
- [ ] <a id="scipy-ndimage-_filters-py-l616-convolve1d"></a>[`convolve1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L616) · `function` · L616
- [ ] <a id="scipy-ndimage-_filters-py-l656-gaussian-kernel1d"></a>[`_gaussian_kernel1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L656) · `function` · L656
- [ ] <a id="scipy-ndimage-_filters-py-l688-gaussian-filter1d"></a>[`gaussian_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L688) · `function` · L688
- [ ] <a id="scipy-ndimage-_filters-py-l758-gaussian-filter"></a>[`gaussian_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · `function` · L758
- [ ] <a id="scipy-ndimage-_filters-py-l865-prewitt"></a>[`prewitt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L865) · `function` · L865
- [ ] <a id="scipy-ndimage-_filters-py-l927-sobel"></a>[`sobel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L927) · `function` · L927
- [ ] <a id="scipy-ndimage-_filters-py-l985-generic-laplace"></a>[`generic_laplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L985) · `function` · L985
- [ ] <a id="scipy-ndimage-_filters-py-l1037-laplace"></a>[`laplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1037) · `function` · L1037
- [ ] <a id="scipy-ndimage-_filters-py-l1069-laplace-derivative2"></a>[`laplace.derivative2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1069) · `nested` · L1069
- [ ] <a id="scipy-ndimage-_filters-py-l1075-gaussian-laplace"></a>[`gaussian_laplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1075) · `function` · L1075
- [ ] <a id="scipy-ndimage-_filters-py-l1120-gaussian-laplace-derivative2"></a>[`gaussian_laplace.derivative2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1120) · `nested` · L1120
- [ ] <a id="scipy-ndimage-_filters-py-l1143-generic-gradient-magnitude"></a>[`generic_gradient_magnitude`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1143) · `function` · L1143
- [ ] <a id="scipy-ndimage-_filters-py-l1200-gaussian-gradient-magnitude"></a>[`gaussian_gradient_magnitude`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1200) · `function` · L1200
- [ ] <a id="scipy-ndimage-_filters-py-l1242-gaussian-gradient-magnitude-derivative"></a>[`gaussian_gradient_magnitude.derivative`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1242) · `nested` · L1242
- [ ] <a id="scipy-ndimage-_filters-py-l1253-correlate-or-convolve"></a>[`_correlate_or_convolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1253) · `function` · L1253
- [ ] <a id="scipy-ndimage-_filters-py-l1313-correlate"></a>[`correlate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1313) · `function` · L1313
- [ ] <a id="scipy-ndimage-_filters-py-l1383-convolve"></a>[`convolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1383) · `function` · L1383
- [ ] <a id="scipy-ndimage-_filters-py-l1502-uniform-filter1d"></a>[`uniform_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1502) · `function` · L1502
- [ ] <a id="scipy-ndimage-_filters-py-l1553-uniform-filter"></a>[`uniform_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1553) · `function` · L1553
- [ ] <a id="scipy-ndimage-_filters-py-l1625-minimum-filter1d"></a>[`minimum_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1625) · `function` · L1625
- [ ] <a id="scipy-ndimage-_filters-py-l1682-maximum-filter1d"></a>[`maximum_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1682) · `function` · L1682
- [ ] <a id="scipy-ndimage-_filters-py-l1738-min-or-max-filter"></a>[`_min_or_max_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1738) · `function` · L1738
- [ ] <a id="scipy-ndimage-_filters-py-l1830-minimum-filter"></a>[`minimum_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1830) · `function` · L1830
- [ ] <a id="scipy-ndimage-_filters-py-l1878-maximum-filter"></a>[`maximum_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1878) · `function` · L1878
- [ ] <a id="scipy-ndimage-_filters-py-l1928-rank-filter"></a>[`_rank_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L1928) · `function` · L1928
- [ ] <a id="scipy-ndimage-_filters-py-l2032-rank-filter"></a>[`rank_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2032) · `function` · L2032
- [ ] <a id="scipy-ndimage-_filters-py-l2079-median-filter"></a>[`median_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2079) · `function` · L2079
- [ ] <a id="scipy-ndimage-_filters-py-l2142-percentile-filter"></a>[`percentile_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2142) · `function` · L2142
- [ ] <a id="scipy-ndimage-_filters-py-l2189-generic-filter1d"></a>[`generic_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2189) · `function` · L2189
- [ ] <a id="scipy-ndimage-_filters-py-l2298-generic-filter"></a>[`generic_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L2298) · `function` · L2298

<a id="file-scipy-ndimage-_fourier-py"></a>

## [`scipy/ndimage/_fourier.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py)

- [ ] <a id="scipy-ndimage-_fourier-py-l40-get-output-fourier"></a>[`_get_output_fourier`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L40) · `function` · L40
- [ ] <a id="scipy-ndimage-_fourier-py-l56-get-output-fourier-complex"></a>[`_get_output_fourier_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L56) · `function` · L56
- [ ] <a id="scipy-ndimage-_fourier-py-l71-fourier-gaussian"></a>[`fourier_gaussian`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L71) · `function` · L71
- [ ] <a id="scipy-ndimage-_fourier-py-l129-fourier-uniform"></a>[`fourier_uniform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L129) · `function` · L129
- [ ] <a id="scipy-ndimage-_fourier-py-l186-fourier-ellipsoid"></a>[`fourier_ellipsoid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L186) · `function` · L186
- [ ] <a id="scipy-ndimage-_fourier-py-l253-fourier-shift"></a>[`fourier_shift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_fourier.py#L253) · `function` · L253

<a id="file-scipy-ndimage-_interpolation-py"></a>

## [`scipy/ndimage/_interpolation.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py)

- [ ] <a id="scipy-ndimage-_interpolation-py-l49-spline-filter1d"></a>[`spline_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L49) · `function` · L49
- [ ] <a id="scipy-ndimage-_interpolation-py-l137-spline-filter"></a>[`spline_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L137) · `function` · L137
- [ ] <a id="scipy-ndimage-_interpolation-py-l212-prepad-for-spline-filter"></a>[`_prepad_for_spline_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L212) · `function` · L212
- [ ] <a id="scipy-ndimage-_interpolation-py-l229-geometric-transform"></a>[`geometric_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L229) · `function` · L229
- [ ] <a id="scipy-ndimage-_interpolation-py-l375-map-coordinates"></a>[`map_coordinates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L375) · `function` · L375
- [ ] <a id="scipy-ndimage-_interpolation-py-l480-affine-transform"></a>[`affine_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L480) · `function` · L480
- [ ] <a id="scipy-ndimage-_interpolation-py-l659-shift"></a>[`shift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L659) · `function` · L659
- [ ] <a id="scipy-ndimage-_interpolation-py-l764-zoom"></a>[`zoom`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L764) · `function` · L764
- [ ] <a id="scipy-ndimage-_interpolation-py-l898-rotate"></a>[`rotate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_interpolation.py#L898) · `function` · L898

<a id="file-scipy-ndimage-_measurements-py"></a>

## [`scipy/ndimage/_measurements.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py)

- [ ] <a id="scipy-ndimage-_measurements-py-l43-label"></a>[`label`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L43) · `function` · L43
- [ ] <a id="scipy-ndimage-_measurements-py-l238-find-objects"></a>[`find_objects`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L238) · `function` · L238
- [ ] <a id="scipy-ndimage-_measurements-py-l311-value-indices"></a>[`value_indices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L311) · `function` · L311
- [ ] <a id="scipy-ndimage-_measurements-py-l426-labeled-comprehension"></a>[`labeled_comprehension`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L426) · `function` · L426
- [ ] <a id="scipy-ndimage-_measurements-py-l554-labeled-comprehension-do-map"></a>[`labeled_comprehension.do_map`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L554) · `nested` · L554
- [ ] <a id="scipy-ndimage-_measurements-py-l583-safely-castable-to-int"></a>[`_safely_castable_to_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L583) · `function` · L583
- [ ] <a id="scipy-ndimage-_measurements-py-l591-stats"></a>[`_stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L591) · `function` · L591
- [ ] <a id="scipy-ndimage-_measurements-py-l622-stats-single-group"></a>[`_stats.single_group`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L622) · `nested` · L622
- [ ] <a id="scipy-ndimage-_measurements-py-l643-stats-sum-centered"></a>[`_stats._sum_centered`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L643) · `nested` · L643
- [ ] <a id="scipy-ndimage-_measurements-py-l701-sum"></a>[`sum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L701) · `function` · L701
- [ ] <a id="scipy-ndimage-_measurements-py-l715-sum-labels"></a>[`sum_labels`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L715) · `function` · L715
- [ ] <a id="scipy-ndimage-_measurements-py-l760-mean"></a>[`mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L760) · `function` · L760
- [ ] <a id="scipy-ndimage-_measurements-py-l813-variance"></a>[`variance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L813) · `function` · L813
- [ ] <a id="scipy-ndimage-_measurements-py-l866-standard-deviation"></a>[`standard_deviation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L866) · `function` · L866
- [ ] <a id="scipy-ndimage-_measurements-py-l918-select"></a>[`_select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L918) · `function` · L918
- [ ] <a id="scipy-ndimage-_measurements-py-l931-select-single-group"></a>[`_select.single_group`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L931) · `nested` · L931
- [ ] <a id="scipy-ndimage-_measurements-py-l1037-minimum"></a>[`minimum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1037) · `function` · L1037
- [ ] <a id="scipy-ndimage-_measurements-py-l1100-maximum"></a>[`maximum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1100) · `function` · L1100
- [ ] <a id="scipy-ndimage-_measurements-py-l1180-median"></a>[`median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1180) · `function` · L1180
- [ ] <a id="scipy-ndimage-_measurements-py-l1242-minimum-position"></a>[`minimum_position`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1242) · `function` · L1242
- [ ] <a id="scipy-ndimage-_measurements-py-l1321-maximum-position"></a>[`maximum_position`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1321) · `function` · L1321
- [ ] <a id="scipy-ndimage-_measurements-py-l1406-extrema"></a>[`extrema`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1406) · `function` · L1406
- [ ] <a id="scipy-ndimage-_measurements-py-l1485-center-of-mass"></a>[`center_of_mass`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1485) · `function` · L1485
- [ ] <a id="scipy-ndimage-_measurements-py-l1559-histogram"></a>[`histogram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1559) · `function` · L1559
- [ ] <a id="scipy-ndimage-_measurements-py-l1614-histogram-hist"></a>[`histogram._hist`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1614) · `nested` · L1614
- [ ] <a id="scipy-ndimage-_measurements-py-l1621-watershed-ift"></a>[`watershed_ift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_measurements.py#L1621) · `function` · L1621

<a id="file-scipy-ndimage-_morphology-py"></a>

## [`scipy/ndimage/_morphology.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py)

- [ ] <a id="scipy-ndimage-_morphology-py-l48-center-is-true"></a>[`_center_is_true`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L48) · `function` · L48
- [ ] <a id="scipy-ndimage-_morphology-py-l55-iterate-structure"></a>[`iterate_structure`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L55) · `function` · L55
- [ ] <a id="scipy-ndimage-_morphology-py-l124-generate-binary-structure"></a>[`generate_binary_structure`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L124) · `function` · L124
- [ ] <a id="scipy-ndimage-_morphology-py-l216-binary-erosion"></a>[`_binary_erosion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L216) · `function` · L216
- [ ] <a id="scipy-ndimage-_morphology-py-l305-binary-erosion"></a>[`binary_erosion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L305) · `function` · L305
- [ ] <a id="scipy-ndimage-_morphology-py-l407-binary-dilation"></a>[`binary_dilation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L407) · `function` · L407
- [ ] <a id="scipy-ndimage-_morphology-py-l546-binary-opening"></a>[`binary_opening`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L546) · `function` · L546
- [ ] <a id="scipy-ndimage-_morphology-py-l676-binary-closing"></a>[`binary_closing`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L676) · `function` · L676
- [ ] <a id="scipy-ndimage-_morphology-py-l829-binary-hit-or-miss"></a>[`binary_hit_or_miss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L829) · `function` · L829
- [ ] <a id="scipy-ndimage-_morphology-py-l947-binary-propagation"></a>[`binary_propagation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L947) · `function` · L947
- [ ] <a id="scipy-ndimage-_morphology-py-l1083-binary-fill-holes"></a>[`binary_fill_holes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1083) · `function` · L1083
- [ ] <a id="scipy-ndimage-_morphology-py-l1174-grey-erosion"></a>[`grey_erosion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1174) · `function` · L1174
- [ ] <a id="scipy-ndimage-_morphology-py-l1292-grey-dilation"></a>[`grey_dilation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1292) · `function` · L1292
- [ ] <a id="scipy-ndimage-_morphology-py-l1449-grey-opening"></a>[`grey_opening`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1449) · `function` · L1449
- [ ] <a id="scipy-ndimage-_morphology-py-l1541-grey-closing"></a>[`grey_closing`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1541) · `function` · L1541
- [ ] <a id="scipy-ndimage-_morphology-py-l1633-morphological-gradient"></a>[`morphological_gradient`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1633) · `function` · L1633
- [ ] <a id="scipy-ndimage-_morphology-py-l1754-morphological-laplace"></a>[`morphological_laplace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1754) · `function` · L1754
- [ ] <a id="scipy-ndimage-_morphology-py-l1816-white-tophat"></a>[`white_tophat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1816) · `function` · L1816
- [ ] <a id="scipy-ndimage-_morphology-py-l1902-black-tophat"></a>[`black_tophat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1902) · `function` · L1902
- [ ] <a id="scipy-ndimage-_morphology-py-l1987-distance-transform-bf"></a>[`distance_transform_bf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L1987) · `function` · L1987
- [ ] <a id="scipy-ndimage-_morphology-py-l2223-distance-transform-cdt"></a>[`distance_transform_cdt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L2223) · `function` · L2223
- [ ] <a id="scipy-ndimage-_morphology-py-l2435-distance-transform-edt"></a>[`distance_transform_edt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L2435) · `function` · L2435
- [ ] <a id="scipy-ndimage-_morphology-py-l2619-distance-transform-arg-check"></a>[`_distance_transform_arg_check`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_morphology.py#L2619) · `function` · L2619

<a id="file-scipy-ndimage-_ndimage_api-py"></a>

## [`scipy/ndimage/_ndimage_api.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ndimage_api.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-_ni_docstrings-py"></a>

## [`scipy/ndimage/_ni_docstrings.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_docstrings.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-_ni_support-py"></a>

## [`scipy/ndimage/_ni_support.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_support.py)

- [ ] <a id="scipy-ndimage-_ni_support-py-l37-extend-mode-to-code"></a>[`_extend_mode_to_code`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_support.py#L37) · `function` · L37
- [ ] <a id="scipy-ndimage-_ni_support-py-l62-normalize-sequence"></a>[`_normalize_sequence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_support.py#L62) · `function` · L62
- [ ] <a id="scipy-ndimage-_ni_support-py-l78-get-output"></a>[`_get_output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_support.py#L78) · `function` · L78
- [ ] <a id="scipy-ndimage-_ni_support-py-l110-check-axes"></a>[`_check_axes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_support.py#L110) · `function` · L110
- [ ] <a id="scipy-ndimage-_ni_support-py-l128-skip-if-dtype"></a>[`_skip_if_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_ni_support.py#L128) · `function` · L128

<a id="file-scipy-ndimage-_support_alternative_backends-py"></a>

## [`scipy/ndimage/_support_alternative_backends.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_support_alternative_backends.py)

- [ ] <a id="scipy-ndimage-_support_alternative_backends-py-l16-maybe-convert-arg"></a>[`_maybe_convert_arg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_support_alternative_backends.py#L16) · `function` · L16
- [ ] <a id="scipy-ndimage-_support_alternative_backends-py-l37-delegate-xp"></a>[`delegate_xp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_support_alternative_backends.py#L37) · `function` · L37
- [ ] <a id="scipy-ndimage-_support_alternative_backends-py-l38-delegate-xp-inner"></a>[`delegate_xp.inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_support_alternative_backends.py#L38) · `nested` · L38
- [ ] <a id="scipy-ndimage-_support_alternative_backends-py-l40-delegate-xp-inner-wrapper"></a>[`delegate_xp.inner.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_support_alternative_backends.py#L40) · `nested` · L40

<a id="file-scipy-ndimage-filters-py"></a>

## [`scipy/ndimage/filters.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/filters.py)

- [ ] <a id="scipy-ndimage-filters-py-l20-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/filters.py#L20) · `function` · L20
- [ ] <a id="scipy-ndimage-filters-py-l24-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/filters.py#L24) · `function` · L24

<a id="file-scipy-ndimage-fourier-py"></a>

## [`scipy/ndimage/fourier.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/fourier.py)

- [ ] <a id="scipy-ndimage-fourier-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/fourier.py#L14) · `function` · L14
- [ ] <a id="scipy-ndimage-fourier-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/fourier.py#L18) · `function` · L18

<a id="file-scipy-ndimage-interpolation-py"></a>

## [`scipy/ndimage/interpolation.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/interpolation.py)

- [ ] <a id="scipy-ndimage-interpolation-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/interpolation.py#L15) · `function` · L15
- [ ] <a id="scipy-ndimage-interpolation-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/interpolation.py#L19) · `function` · L19

<a id="file-scipy-ndimage-measurements-py"></a>

## [`scipy/ndimage/measurements.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/measurements.py)

- [ ] <a id="scipy-ndimage-measurements-py-l17-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/measurements.py#L17) · `function` · L17
- [ ] <a id="scipy-ndimage-measurements-py-l21-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/measurements.py#L21) · `function` · L21

<a id="file-scipy-ndimage-morphology-py"></a>

## [`scipy/ndimage/morphology.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/morphology.py)

- [ ] <a id="scipy-ndimage-morphology-py-l20-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/morphology.py#L20) · `function` · L20
- [ ] <a id="scipy-ndimage-morphology-py-l24-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/morphology.py#L24) · `function` · L24
