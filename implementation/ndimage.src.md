# `ndimage.src`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`ndimage/src/_ctest.c`](#file-scipy-ndimage-src-_ctest-c) · [`ndimage/src/_cytest.pxd`](#file-scipy-ndimage-src-_cytest-pxd) · [`ndimage/src/_cytest.pyx`](#file-scipy-ndimage-src-_cytest-pyx) · [`ndimage/src/_ni_label.pyx`](#file-scipy-ndimage-src-_ni_label-pyx) · [`ndimage/src/_rank_filter_1d.cpp`](#file-scipy-ndimage-src-_rank_filter_1d-cpp) · [`ndimage/src/nd_image.c`](#file-scipy-ndimage-src-nd_image-c)

[`ndimage/src/nd_image.h`](#file-scipy-ndimage-src-nd_image-h) · [`ndimage/src/ni_filters.c`](#file-scipy-ndimage-src-ni_filters-c) · [`ndimage/src/ni_filters.h`](#file-scipy-ndimage-src-ni_filters-h) · [`ndimage/src/ni_fourier.c`](#file-scipy-ndimage-src-ni_fourier-c) · [`ndimage/src/ni_fourier.h`](#file-scipy-ndimage-src-ni_fourier-h) · [`ndimage/src/ni_interpolation.c`](#file-scipy-ndimage-src-ni_interpolation-c)

[`ndimage/src/ni_interpolation.h`](#file-scipy-ndimage-src-ni_interpolation-h) · [`ndimage/src/ni_measure.c`](#file-scipy-ndimage-src-ni_measure-c) · [`ndimage/src/ni_measure.h`](#file-scipy-ndimage-src-ni_measure-h) · [`ndimage/src/ni_morphology.c`](#file-scipy-ndimage-src-ni_morphology-c) · [`ndimage/src/ni_morphology.h`](#file-scipy-ndimage-src-ni_morphology-h) · [`ndimage/src/ni_splines.c`](#file-scipy-ndimage-src-ni_splines-c)

[`ndimage/src/ni_splines.h`](#file-scipy-ndimage-src-ni_splines-h) · [`ndimage/src/ni_support.c`](#file-scipy-ndimage-src-ni_support-c) · [`ndimage/src/ni_support.h`](#file-scipy-ndimage-src-ni_support-h)

<a id="file-scipy-ndimage-src-_ctest-c"></a>

## [`scipy/ndimage/src/_ctest.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c)

- [ ] <a id="scipy-ndimage-src-_ctest-c-l5-destructor"></a>[`_destructor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L5) · `c` · L5
- [ ] <a id="scipy-ndimage-src-_ctest-c-l13-filter1d"></a>[`_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L13) · `c` · L13
- [ ] <a id="scipy-ndimage-src-_ctest-c-l31-py-filter1d"></a>[`py_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L31) · `c` · L31
- [ ] <a id="scipy-ndimage-src-_ctest-c-l57-filter2d"></a>[`_filter2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L57) · `c` · L57
- [ ] <a id="scipy-ndimage-src-_ctest-c-l72-py-filter2d"></a>[`py_filter2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L72) · `c` · L72
- [ ] <a id="scipy-ndimage-src-_ctest-c-l114-transform"></a>[`_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L114) · `c` · L114
- [ ] <a id="scipy-ndimage-src-_ctest-c-l128-py-transform"></a>[`py_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L128) · `c` · L128
- [ ] <a id="scipy-ndimage-src-_ctest-c-l161-ctest-module-exec"></a>[`_ctest_module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L161) · `c` · L161
- [ ] <a id="scipy-ndimage-src-_ctest-c-l189-pyinit-ctest"></a>[`PyInit__ctest`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ctest.c#L189) · `c` · L189

<a id="file-scipy-ndimage-src-_cytest-pxd"></a>

## [`scipy/ndimage/src/_cytest.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-_cytest-pyx"></a>

## [`scipy/ndimage/src/_cytest.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx)

- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l11-destructor"></a>[`_destructor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L11) · `cython` · L11
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l16-destructor-data"></a>[`_destructor_data`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l21-filter1d"></a>[`_filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L21) · `cython` · L21
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l34-filter1d"></a>[`filter1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L34) · `cython` · L34
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l53-filter1d-capsule"></a>[`filter1d_capsule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L53) · `cython` · L53
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l67-filter2d"></a>[`_filter2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L67) · `cython` · L67
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l78-filter2d"></a>[`filter2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L78) · `cython` · L78
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l98-filter2d-capsule"></a>[`filter2d_capsule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L98) · `cython` · L98
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l113-transform"></a>[`_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L113) · `cython` · L113
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l123-transform"></a>[`transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L123) · `cython` · L123
- [ ] <a id="scipy-ndimage-src-_cytest-pyx-l142-transform-capsule"></a>[`transform_capsule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_cytest.pyx#L142) · `cython` · L142

<a id="file-scipy-ndimage-src-_ni_label-pyx"></a>

## [`scipy/ndimage/src/_ni_label.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx)

- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l31-needmorebits"></a>[`NeedMoreBits`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L31) · `class` · L31
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l54-fused-nonzero-line"></a>[`fused_nonzero_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L54) · `cython` · L54
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l66-fused-read-line"></a>[`fused_read_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L66) · `cython` · L66
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l77-fused-write-line"></a>[`fused_write_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L77) · `cython` · L77
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l93-get-nonzero-line"></a>[`get_nonzero_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L93) · `cython` · L93
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l96-get-read-line"></a>[`get_read_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L96) · `cython` · L96
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l99-get-write-line"></a>[`get_write_line`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L99) · `cython` · L99
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l117-mark-for-merge"></a>[`mark_for_merge`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L117) · `cython` · L117
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l150-take-label-or-merge"></a>[`take_label_or_merge`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L150) · `cython` · L150
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l166-label-line-with-neighbor"></a>[`label_line_with_neighbor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L166) · `cython` · L166
- [ ] <a id="scipy-ndimage-src-_ni_label-pyx-l200-label"></a>[`_label`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_ni_label.pyx#L200) · `cython` · L200

<a id="file-scipy-ndimage-src-_rank_filter_1d-cpp"></a>

## [`scipy/ndimage/src/_rank_filter_1d.cpp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp)

- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l30-mediator-mediator"></a>[`Mediator::Mediator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L30) · `cpp` · L30
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l46-mediator-mediator"></a>[`Mediator::~Mediator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L46) · `cpp` · L46
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l62-mmless"></a>[`mmless`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L62) · `cpp` · L62
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l67-mmexchange"></a>[`mmexchange`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L67) · `cpp` · L67
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l77-mmcmpexch"></a>[`mmCmpExch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L77) · `cpp` · L77
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l82-minsortdown"></a>[`minSortDown`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L82) · `cpp` · L82
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l94-maxsortdown"></a>[`maxSortDown`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L94) · `cpp` · L94
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l107-minsortup"></a>[`minSortUp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L107) · `cpp` · L107
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l115-maxsortup"></a>[`maxSortUp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L115) · `cpp` · L115
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l124-mediatorinsert"></a>[`MediatorInsert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L124) · `cpp` · L124
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l167-rank-filter"></a>[`_rank_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L167) · `cpp` · L167
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l282-rank-filter"></a>[`rank_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L282) · `cpp` · L282
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l353-rank-filter-1d-module-exec"></a>[`_rank_filter_1d_module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L353) · `cpp` · L353
- [ ] <a id="scipy-ndimage-src-_rank_filter_1d-cpp-l391-pyinit-rank-filter-1d"></a>[`PyInit__rank_filter_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/_rank_filter_1d.cpp#L391) · `cpp` · L391

<a id="file-scipy-ndimage-src-nd_image-c"></a>

## [`scipy/ndimage/src/nd_image.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c)

- [ ] <a id="scipy-ndimage-src-nd_image-c-l60-na-newarray"></a>[`NA_NewArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L60) · `c` · L60
- [ ] <a id="scipy-ndimage-src-nd_image-c-l85-ni-objecttoinputarray"></a>[`NI_ObjectToInputArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L85) · `c` · L85
- [ ] <a id="scipy-ndimage-src-nd_image-c-l95-ni-objecttooptionalinputarray"></a>[`NI_ObjectToOptionalInputArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L95) · `c` · L95
- [ ] <a id="scipy-ndimage-src-nd_image-c-l106-ni-objecttooutputarray"></a>[`NI_ObjectToOutputArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L106) · `c` · L106
- [ ] <a id="scipy-ndimage-src-nd_image-c-l133-ni-objecttooptionaloutputarray"></a>[`NI_ObjectToOptionalOutputArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L133) · `c` · L133
- [ ] <a id="scipy-ndimage-src-nd_image-c-l144-ni-objecttoinputoutputarray"></a>[`NI_ObjectToInputOutputArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L144) · `c` · L144
- [ ] <a id="scipy-ndimage-src-nd_image-c-l160-validate-origin"></a>[`_validate_origin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L160) · `c` · L160
- [ ] <a id="scipy-ndimage-src-nd_image-c-l177-py-correlate1d"></a>[`Py_Correlate1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L177) · `c` · L177
- [ ] <a id="scipy-ndimage-src-nd_image-c-l202-py-correlate"></a>[`Py_Correlate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L202) · `c` · L202
- [ ] <a id="scipy-ndimage-src-nd_image-c-l232-py-uniformfilter1d"></a>[`Py_UniformFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L232) · `c` · L232
- [ ] <a id="scipy-ndimage-src-nd_image-c-l256-py-minormaxfilter1d"></a>[`Py_MinOrMaxFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L256) · `c` · L256
- [ ] <a id="scipy-ndimage-src-nd_image-c-l280-py-minormaxfilter"></a>[`Py_MinOrMaxFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L280) · `c` · L280
- [ ] <a id="scipy-ndimage-src-nd_image-c-l315-py-rankfilter"></a>[`Py_RankFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L315) · `c` · L315
- [ ] <a id="scipy-ndimage-src-nd_image-c-l346-py-filter1dfunc"></a>[`Py_Filter1DFunc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L346) · `c` · L346
- [ ] <a id="scipy-ndimage-src-nd_image-c-l381-py-genericfilter1d"></a>[`Py_GenericFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L381) · `c` · L381
- [ ] <a id="scipy-ndimage-src-nd_image-c-l467-py-filterfunc"></a>[`Py_FilterFunc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L467) · `c` · L467
- [ ] <a id="scipy-ndimage-src-nd_image-c-l496-py-genericfilter"></a>[`Py_GenericFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L496) · `c` · L496
- [ ] <a id="scipy-ndimage-src-nd_image-c-l588-py-fourierfilter"></a>[`Py_FourierFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L588) · `c` · L588
- [ ] <a id="scipy-ndimage-src-nd_image-c-l612-py-fouriershift"></a>[`Py_FourierShift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L612) · `c` · L612
- [ ] <a id="scipy-ndimage-src-nd_image-c-l635-py-splinefilter1d"></a>[`Py_SplineFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L635) · `c` · L635
- [ ] <a id="scipy-ndimage-src-nd_image-c-l654-py-map"></a>[`Py_Map`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L654) · `c` · L654
- [ ] <a id="scipy-ndimage-src-nd_image-c-l693-py-geometrictransform"></a>[`Py_GeometricTransform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L693) · `c` · L693
- [ ] <a id="scipy-ndimage-src-nd_image-c-l787-py-zoomshift"></a>[`Py_ZoomShift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L787) · `c` · L787
- [ ] <a id="scipy-ndimage-src-nd_image-c-l814-py-findobjects"></a>[`Py_FindObjects`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L814) · `c` · L814
- [ ] <a id="scipy-ndimage-src-nd_image-c-l913-valueindices-minval"></a>[`VALUEINDICES_MINVAL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L913) · `macro` · L913
- [ ] <a id="scipy-ndimage-src-nd_image-c-l914-valueindices-maxval"></a>[`VALUEINDICES_MAXVAL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L914) · `macro` · L914
- [ ] <a id="scipy-ndimage-src-nd_image-c-l915-valueindices-ignoreval"></a>[`VALUEINDICES_IGNOREVAL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L915) · `macro` · L915
- [ ] <a id="scipy-ndimage-src-nd_image-c-l916-case-valueindices-set-minmax"></a>[`CASE_VALUEINDICES_SET_MINMAX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L916) · `macro` · L916
- [ ] <a id="scipy-ndimage-src-nd_image-c-l929-case-valueindices-makehistogram"></a>[`CASE_VALUEINDICES_MAKEHISTOGRAM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L929) · `macro` · L929
- [ ] <a id="scipy-ndimage-src-nd_image-c-l947-case-valueindices-get-valueoffset"></a>[`CASE_VALUEINDICES_GET_VALUEOFFSET`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L947) · `macro` · L947
- [ ] <a id="scipy-ndimage-src-nd_image-c-l952-case-valueindices-make-valueobj-fromoffset"></a>[`CASE_VALUEINDICES_MAKE_VALUEOBJ_FROMOFFSET`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L952) · `macro` · L952
- [ ] <a id="scipy-ndimage-src-nd_image-c-l956-ni-valueindices"></a>[`NI_ValueIndices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L956) · `c` · L956
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1146-py-watershedift"></a>[`Py_WatershedIFT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1146) · `c` · L1146
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1167-py-distancetransformbruteforce"></a>[`Py_DistanceTransformBruteForce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1167) · `c` · L1167
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1193-py-distancetransformonepass"></a>[`Py_DistanceTransformOnePass`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1193) · `c` · L1193
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1212-py-euclideanfeaturetransform"></a>[`Py_EuclideanFeatureTransform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1212) · `c` · L1212
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1232-freecoordinatelist"></a>[`_FreeCoordinateList`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1232) · `c` · L1232
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1237-py-binaryerosion"></a>[`Py_BinaryErosion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1237) · `c` · L1237
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1288-py-binaryerosion2"></a>[`Py_BinaryErosion2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1288) · `c` · L1288
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1351-nd-image-module-exec"></a>[`_nd_image_module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1351) · `c` · L1351
- [ ] <a id="scipy-ndimage-src-nd_image-c-l1381-pyinit-nd-image"></a>[`PyInit__nd_image`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L1381) · `c` · L1381

<a id="file-scipy-ndimage-src-nd_image-h"></a>

## [`scipy/ndimage/src/nd_image.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_filters-c"></a>

## [`scipy/ndimage/src/ni_filters.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c)

- [ ] <a id="scipy-ndimage-src-ni_filters-c-l38-ni-correlate1d"></a>[`NI_Correlate1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L38) · `c` · L38
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l137-case-correlate-point"></a>[`CASE_CORRELATE_POINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L137) · `macro` · L137
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l154-case-filter-out"></a>[`CASE_FILTER_OUT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L154) · `macro` · L154
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l160-case-filter-out-safe"></a>[`CASE_FILTER_OUT_SAFE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L160) · `macro` · L160
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l165-ni-correlate"></a>[`NI_Correlate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L165) · `c` · L165
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l310-ni-uniformfilter1d"></a>[`NI_UniformFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L310) · `c` · L310
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l377-increase-ring-ptr"></a>[`INCREASE_RING_PTR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L377) · `macro` · L377
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l383-decrease-ring-ptr"></a>[`DECREASE_RING_PTR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L383) · `macro` · L383
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l389-ni-minormaxfilter1d"></a>[`NI_MinOrMaxFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L389) · `c` · L389
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l503-case-min-or-max-point"></a>[`CASE_MIN_OR_MAX_POINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L503) · `macro` · L503
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l535-ni-minormaxfilter"></a>[`NI_MinOrMaxFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L535) · `c` · L535
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l675-ni-select"></a>[`NI_Select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L675) · `c` · L675
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l710-case-rank-point"></a>[`CASE_RANK_POINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L710) · `macro` · L710
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l730-ni-rankfilter"></a>[`NI_RankFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L730) · `c` · L730
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l861-ni-genericfilter1d"></a>[`NI_GenericFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L861) · `c` · L861
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l919-case-filter-point"></a>[`CASE_FILTER_POINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L919) · `macro` · L919
- [ ] <a id="scipy-ndimage-src-ni_filters-c-l943-ni-genericfilter"></a>[`NI_GenericFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.c#L943) · `c` · L943

<a id="file-scipy-ndimage-src-ni_filters-h"></a>

## [`scipy/ndimage/src/ni_filters.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_filters.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_fourier-c"></a>

## [`scipy/ndimage/src/ni_fourier.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c)

- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l49-polevl"></a>[`polevl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L49) · `c` · L49
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l63-p1evl"></a>[`p1evl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L63) · `c` · L63
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l82-bessel-j1"></a>[`_bessel_j1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L82) · `c` · L82
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l159-case-fourier-out-rr"></a>[`CASE_FOURIER_OUT_RR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L159) · `macro` · L159
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l164-case-fourier-out-rc"></a>[`CASE_FOURIER_OUT_RC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L164) · `macro` · L164
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l170-case-fourier-out-cc"></a>[`CASE_FOURIER_OUT_CC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L170) · `macro` · L170
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l176-case-fourier-filter-rc"></a>[`CASE_FOURIER_FILTER_RC`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L176) · `macro` · L176
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l182-case-fourier-filter-rr"></a>[`CASE_FOURIER_FILTER_RR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L182) · `macro` · L182
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l187-ni-fourierfilter"></a>[`NI_FourierFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L187) · `c` · L187
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l454-case-fourier-shift-r"></a>[`CASE_FOURIER_SHIFT_R`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L454) · `macro` · L454
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l461-case-fourier-shift-c"></a>[`CASE_FOURIER_SHIFT_C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L461) · `macro` · L461
- [ ] <a id="scipy-ndimage-src-ni_fourier-c-l467-ni-fouriershift"></a>[`NI_FourierShift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.c#L467) · `c` · L467

<a id="file-scipy-ndimage-src-ni_fourier-h"></a>

## [`scipy/ndimage/src/ni_fourier.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_fourier.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_interpolation-c"></a>

## [`scipy/ndimage/src/ni_interpolation.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c)

- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l41-map-coordinate"></a>[`map_coordinate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L41) · `c` · L41
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l145-ni-splinefilter1d"></a>[`NI_SplineFilter1D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L145) · `c` · L145
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l209-case-map-coordinates"></a>[`CASE_MAP_COORDINATES`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L209) · `macro` · L209
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l220-case-interp-coeff"></a>[`CASE_INTERP_COEFF`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L220) · `macro` · L220
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l225-case-interp-out"></a>[`CASE_INTERP_OUT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L225) · `macro` · L225
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l230-case-interp-out-uint"></a>[`CASE_INTERP_OUT_UINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L230) · `macro` · L230
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l238-case-interp-out-int"></a>[`CASE_INTERP_OUT_INT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L238) · `macro` · L238
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l246-get-spline-boundary-mode"></a>[`_get_spline_boundary_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L246) · `c` · L246
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l255-ni-geometrictransform"></a>[`NI_GeometricTransform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L255) · `c` · L255
- [ ] <a id="scipy-ndimage-src-ni_interpolation-c-l660-ni-zoomshift"></a>[`NI_ZoomShift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.c#L660) · `c` · L660

<a id="file-scipy-ndimage-src-ni_interpolation-h"></a>

## [`scipy/ndimage/src/ni_interpolation.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_interpolation.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_measure-c"></a>

## [`scipy/ndimage/src/ni_measure.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c)

- [ ] <a id="scipy-ndimage-src-ni_measure-c-l40-case-find-object-point"></a>[`CASE_FIND_OBJECT_POINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L40) · `macro` · L40
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l76-ni-findobjects"></a>[`NI_FindObjects`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L76) · `c` · L76
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l141-ws-get-index"></a>[`WS_GET_INDEX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L141) · `macro` · L141
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l160-case-get-input"></a>[`CASE_GET_INPUT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L160) · `macro` · L160
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l165-case-get-label"></a>[`CASE_GET_LABEL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L165) · `macro` · L165
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l170-case-put-label"></a>[`CASE_PUT_LABEL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L170) · `macro` · L170
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l175-case-windex1"></a>[`CASE_WINDEX1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L175) · `macro` · L175
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l186-case-windex2"></a>[`CASE_WINDEX2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L186) · `macro` · L186
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l194-case-windex3"></a>[`CASE_WINDEX3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L194) · `macro` · L194
- [ ] <a id="scipy-ndimage-src-ni_measure-c-l211-ni-watershedift"></a>[`NI_WatershedIFT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.c#L211) · `c` · L211

<a id="file-scipy-ndimage-src-ni_measure-h"></a>

## [`scipy/ndimage/src/ni_measure.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_measure.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_morphology-c"></a>

## [`scipy/ndimage/src/ni_morphology.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c)

- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l41-case-get-mask"></a>[`CASE_GET_MASK`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L41) · `macro` · L41
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l46-case-output"></a>[`CASE_OUTPUT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L46) · `macro` · L46
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l51-case-ni-erode-point"></a>[`CASE_NI_ERODE_POINT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L51) · `macro` · L51
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l90-ni-binaryerosion"></a>[`NI_BinaryErosion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L90) · `c` · L90
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l310-case-erode-point2"></a>[`CASE_ERODE_POINT2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L310) · `macro` · L310
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l344-ni-binaryerosion2"></a>[`NI_BinaryErosion2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L344) · `c` · L344
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l586-ni-distancetransformbruteforce"></a>[`NI_DistanceTransformBruteForce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L586) · `c` · L586
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l750-ni-distancetransformonepass"></a>[`NI_DistanceTransformOnePass`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L750) · `c` · L750
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l860-voronoift"></a>[`_VoronoiFT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L860) · `c` · L860
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l948-computeft"></a>[`_ComputeFT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L948) · `c` · L948
- [ ] <a id="scipy-ndimage-src-ni_morphology-c-l1012-ni-euclideanfeaturetransform"></a>[`NI_EuclideanFeatureTransform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.c#L1012) · `c` · L1012

<a id="file-scipy-ndimage-src-ni_morphology-h"></a>

## [`scipy/ndimage/src/ni_morphology.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_morphology.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_splines-c"></a>

## [`scipy/ndimage/src/ni_splines.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c)

- [ ] <a id="scipy-ndimage-src-ni_splines-c-l6-get-spline-interpolation-weights"></a>[`get_spline_interpolation_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L6) · `c` · L6
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l117-get-filter-poles"></a>[`get_filter_poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L117) · `c` · L117
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l159-init-causal-mirror"></a>[`_init_causal_mirror`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L159) · `c` · L159
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l175-init-anticausal-mirror"></a>[`_init_anticausal_mirror`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L175) · `c` · L175
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l182-init-causal-wrap"></a>[`_init_causal_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L182) · `c` · L182
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l196-init-anticausal-wrap"></a>[`_init_anticausal_wrap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L196) · `c` · L196
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l210-init-causal-reflect"></a>[`_init_causal_reflect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L210) · `c` · L210
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l227-init-anticausal-reflect"></a>[`_init_anticausal_reflect`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L227) · `c` · L227
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l251-apply-filter"></a>[`_apply_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L251) · `c` · L251
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l268-apply-filter-gain"></a>[`_apply_filter_gain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L268) · `c` · L268
- [ ] <a id="scipy-ndimage-src-ni_splines-c-l284-apply-filter"></a>[`apply_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.c#L284) · `c` · L284

<a id="file-scipy-ndimage-src-ni_splines-h"></a>

## [`scipy/ndimage/src/ni_splines.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_splines.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-ndimage-src-ni_support-c"></a>

## [`scipy/ndimage/src/ni_support.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c)

- [ ] <a id="scipy-ndimage-src-ni_support-c-l35-ni-initpointiterator"></a>[`NI_InitPointIterator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L35) · `c` · L35
- [ ] <a id="scipy-ndimage-src-ni_support-c-l56-ni-subspaceiterator"></a>[`NI_SubspaceIterator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L56) · `c` · L56
- [ ] <a id="scipy-ndimage-src-ni_support-c-l75-ni-lineiterator"></a>[`NI_LineIterator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L75) · `c` · L75
- [ ] <a id="scipy-ndimage-src-ni_support-c-l87-ni-allocatelinebuffer"></a>[`NI_AllocateLineBuffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L87) · `c` · L87
- [ ] <a id="scipy-ndimage-src-ni_support-c-l121-ni-canonicaltype"></a>[`NI_CanonicalType`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L121) · `c` · L121
- [ ] <a id="scipy-ndimage-src-ni_support-c-l156-ni-initlinebuffer"></a>[`NI_InitLineBuffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L156) · `c` · L156
- [ ] <a id="scipy-ndimage-src-ni_support-c-l222-ni-extendline"></a>[`NI_ExtendLine`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L222) · `c` · L222
- [ ] <a id="scipy-ndimage-src-ni_support-c-l333-case-copy-data-to-line"></a>[`CASE_COPY_DATA_TO_LINE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L333) · `macro` · L333
- [ ] <a id="scipy-ndimage-src-ni_support-c-l346-ni-arraytolinebuffer"></a>[`NI_ArrayToLineBuffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L346) · `c` · L346
- [ ] <a id="scipy-ndimage-src-ni_support-c-l414-case-copy-line-to-data"></a>[`CASE_COPY_LINE_TO_DATA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L414) · `macro` · L414
- [ ] <a id="scipy-ndimage-src-ni_support-c-l426-ni-linebuffertoarray"></a>[`NI_LineBufferToArray`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L426) · `c` · L426
- [ ] <a id="scipy-ndimage-src-ni_support-c-l486-ni-initfilteriterator"></a>[`NI_InitFilterIterator`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L486) · `c` · L486
- [ ] <a id="scipy-ndimage-src-ni_support-c-l523-ni-initfilteroffsets"></a>[`NI_InitFilterOffsets`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L523) · `c` · L523
- [ ] <a id="scipy-ndimage-src-ni_support-c-l748-ni-initcoordinatelist"></a>[`NI_InitCoordinateList`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L748) · `c` · L748
- [ ] <a id="scipy-ndimage-src-ni_support-c-l760-ni-coordinateliststealblocks"></a>[`NI_CoordinateListStealBlocks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L760) · `c` · L760
- [ ] <a id="scipy-ndimage-src-ni_support-c-l777-ni-coordinatelistaddblock"></a>[`NI_CoordinateListAddBlock`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L777) · `c` · L777
- [ ] <a id="scipy-ndimage-src-ni_support-c-l797-ni-coordinatelistdeleteblock"></a>[`NI_CoordinateListDeleteBlock`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L797) · `c` · L797
- [ ] <a id="scipy-ndimage-src-ni_support-c-l808-ni-freecoordinatelist"></a>[`NI_FreeCoordinateList`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.c#L808) · `c` · L808

<a id="file-scipy-ndimage-src-ni_support-h"></a>

## [`scipy/ndimage/src/ni_support.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h)

- [ ] <a id="scipy-ndimage-src-ni_support-h-l90-ni-iterator-reset"></a>[`NI_ITERATOR_RESET`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L90) · `macro` · L90
- [ ] <a id="scipy-ndimage-src-ni_support-h-l98-ni-iterator-next"></a>[`NI_ITERATOR_NEXT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L98) · `macro` · L98
- [ ] <a id="scipy-ndimage-src-ni_support-h-l113-ni-iterator-next2"></a>[`NI_ITERATOR_NEXT2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L113) · `macro` · L113
- [ ] <a id="scipy-ndimage-src-ni_support-h-l130-ni-iterator-next3"></a>[`NI_ITERATOR_NEXT3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L130) · `macro` · L130
- [ ] <a id="scipy-ndimage-src-ni_support-h-l150-ni-iterator-goto"></a>[`NI_ITERATOR_GOTO`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L150) · `macro` · L150
- [ ] <a id="scipy-ndimage-src-ni_support-h-l177-ni-get-line"></a>[`NI_GET_LINE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L177) · `macro` · L177
- [ ] <a id="scipy-ndimage-src-ni_support-h-l219-ni-filter-next"></a>[`NI_FILTER_NEXT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L219) · `macro` · L219
- [ ] <a id="scipy-ndimage-src-ni_support-h-l242-ni-filter-next2"></a>[`NI_FILTER_NEXT2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L242) · `macro` · L242
- [ ] <a id="scipy-ndimage-src-ni_support-h-l268-ni-filter-next3"></a>[`NI_FILTER_NEXT3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L268) · `macro` · L268
- [ ] <a id="scipy-ndimage-src-ni_support-h-l295-ni-filter-goto"></a>[`NI_FILTER_GOTO`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/ni_support.h#L295) · `macro` · L295
