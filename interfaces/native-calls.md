# Low-level call signatures

[All topics](../README.md) · [Audit guide](../guide.md)

[scipy.integrate.quad](#section-integrate-quad) · [scipy.integrate.nquad](#section-integrate-nquad) · [scipy.ndimage.generic_filter1d](#section-ndimage-generic-filter1d) · [scipy.ndimage.generic_filter](#section-ndimage-generic-filter) · [scipy.ndimage.geometric_transform](#section-ndimage-geometric-transform)

<a id="section-integrate-quad"></a>

## [`scipy.integrate.quad`](../reference/integrate.md#integrate-quad)

- [ ] <a id="integrate-quad-func-lowlevelcallable-double-double-void"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (double, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L63)
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-int-double-void"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (int, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L64)
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-double"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (double)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L65)
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-int-double"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (int, double *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L66)
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-short-double"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (short, double *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L68) · Conditional on `NPY_SIZEOF_SHORT == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-short-double-void"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (short, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L69) · Conditional on `NPY_SIZEOF_SHORT == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-long-double"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (long, double *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L72) · Conditional on `NPY_SIZEOF_LONG == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-quad-func-lowlevelcallable-double-long-double-void"></a>[`scipy.integrate.quad(func=LowLevelCallable[double (long, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L73) · Conditional on `NPY_SIZEOF_LONG == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-quad-func-ctypes-double-double"></a>[`scipy.integrate.quad(func=ctypes[double (double)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L79) · Compatibility spelling
- [ ] <a id="integrate-quad-func-ctypes-double-int-double"></a>[`scipy.integrate.quad(func=ctypes[double (int, double)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L80) · Compatibility spelling
- [ ] <a id="integrate-quad-func-ctypes-double-short-double"></a>[`scipy.integrate.quad(func=ctypes[double (short, double)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L82) · Compatibility spelling
- [ ] <a id="integrate-quad-func-ctypes-double-long-double"></a>[`scipy.integrate.quad(func=ctypes[double (long, double)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L85) · Compatibility spelling

<a id="section-integrate-nquad"></a>

## [`scipy.integrate.nquad`](../reference/integrate.md#integrate-nquad)

- [ ] <a id="integrate-nquad-func-lowlevelcallable-double-int-double-void"></a>[`scipy.integrate.nquad(func=LowLevelCallable[double (int, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L64)
- [ ] <a id="integrate-nquad-func-lowlevelcallable-double-int-double"></a>[`scipy.integrate.nquad(func=LowLevelCallable[double (int, double *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L66)
- [ ] <a id="integrate-nquad-func-lowlevelcallable-double-short-double"></a>[`scipy.integrate.nquad(func=LowLevelCallable[double (short, double *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L68) · Conditional on `NPY_SIZEOF_SHORT == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-nquad-func-lowlevelcallable-double-short-double-void"></a>[`scipy.integrate.nquad(func=LowLevelCallable[double (short, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L69) · Conditional on `NPY_SIZEOF_SHORT == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-nquad-func-lowlevelcallable-double-long-double"></a>[`scipy.integrate.nquad(func=LowLevelCallable[double (long, double *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L72) · Conditional on `NPY_SIZEOF_LONG == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="integrate-nquad-func-lowlevelcallable-double-long-double-void"></a>[`scipy.integrate.nquad(func=LowLevelCallable[double (long, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/__quadpack.h#L73) · Conditional on `NPY_SIZEOF_LONG == NPY_SIZEOF_INT` · Implementation spelling

<a id="section-ndimage-generic-filter1d"></a>

## [`scipy.ndimage.generic_filter1d`](../reference/ndimage.md#ndimage-generic-filter1d)

- [ ] <a id="ndimage-generic-filter1d-function-lowlevelcallable-int-double-intptr-t-double-intptr-t-void"></a>[`scipy.ndimage.generic_filter1d(function=LowLevelCallable[int (double *, intptr_t, double *, intptr_t, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L392)
- [ ] <a id="ndimage-generic-filter1d-function-lowlevelcallable-int-double-npy-intp-double-npy-intp-void"></a>[`scipy.ndimage.generic_filter1d(function=LowLevelCallable[int (double *, npy_intp, double *, npy_intp, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L393)
- [ ] <a id="ndimage-generic-filter1d-function-lowlevelcallable-int-double-short-double-short-void"></a>[`scipy.ndimage.generic_filter1d(function=LowLevelCallable[int (double *, short, double *, short, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L395) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_SHORT` · Implementation spelling
- [ ] <a id="ndimage-generic-filter1d-function-lowlevelcallable-int-double-int-double-int-void"></a>[`scipy.ndimage.generic_filter1d(function=LowLevelCallable[int (double *, int, double *, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L398) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="ndimage-generic-filter1d-function-lowlevelcallable-int-double-long-double-long-void"></a>[`scipy.ndimage.generic_filter1d(function=LowLevelCallable[int (double *, long, double *, long, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L401) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_LONG` · Implementation spelling
- [ ] <a id="ndimage-generic-filter1d-function-lowlevelcallable-int-double-long-long-double-long-long-void"></a>[`scipy.ndimage.generic_filter1d(function=LowLevelCallable[int (double *, long long, double *, long long, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L404) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_LONGLONG` · Implementation spelling

<a id="section-ndimage-generic-filter"></a>

## [`scipy.ndimage.generic_filter`](../reference/ndimage.md#ndimage-generic-filter)

- [ ] <a id="ndimage-generic-filter-function-lowlevelcallable-int-double-intptr-t-double-void"></a>[`scipy.ndimage.generic_filter(function=LowLevelCallable[int (double *, intptr_t, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L507)
- [ ] <a id="ndimage-generic-filter-function-lowlevelcallable-int-double-npy-intp-double-void"></a>[`scipy.ndimage.generic_filter(function=LowLevelCallable[int (double *, npy_intp, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L508)
- [ ] <a id="ndimage-generic-filter-function-lowlevelcallable-int-double-short-double-void"></a>[`scipy.ndimage.generic_filter(function=LowLevelCallable[int (double *, short, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L510) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_SHORT` · Implementation spelling
- [ ] <a id="ndimage-generic-filter-function-lowlevelcallable-int-double-int-double-void"></a>[`scipy.ndimage.generic_filter(function=LowLevelCallable[int (double *, int, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L513) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="ndimage-generic-filter-function-lowlevelcallable-int-double-long-double-void"></a>[`scipy.ndimage.generic_filter(function=LowLevelCallable[int (double *, long, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L516) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_LONG` · Implementation spelling
- [ ] <a id="ndimage-generic-filter-function-lowlevelcallable-int-double-long-long-double-void"></a>[`scipy.ndimage.generic_filter(function=LowLevelCallable[int (double *, long long, double *, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L519) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_LONGLONG` · Implementation spelling

<a id="section-ndimage-geometric-transform"></a>

## [`scipy.ndimage.geometric_transform`](../reference/ndimage.md#ndimage-geometric-transform)

- [ ] <a id="ndimage-geometric-transform-mapping-lowlevelcallable-int-intptr-t-double-int-int-void"></a>[`scipy.ndimage.geometric_transform(mapping=LowLevelCallable[int (intptr_t *, double *, int, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L704)
- [ ] <a id="ndimage-geometric-transform-mapping-lowlevelcallable-int-npy-intp-double-int-int-void"></a>[`scipy.ndimage.geometric_transform(mapping=LowLevelCallable[int (npy_intp *, double *, int, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L705)
- [ ] <a id="ndimage-geometric-transform-mapping-lowlevelcallable-int-short-double-int-int-void"></a>[`scipy.ndimage.geometric_transform(mapping=LowLevelCallable[int (short *, double *, int, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L707) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_SHORT` · Implementation spelling
- [ ] <a id="ndimage-geometric-transform-mapping-lowlevelcallable-int-int-double-int-int-void"></a>[`scipy.ndimage.geometric_transform(mapping=LowLevelCallable[int (int *, double *, int, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L710) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_INT` · Implementation spelling
- [ ] <a id="ndimage-geometric-transform-mapping-lowlevelcallable-int-long-double-int-int-void"></a>[`scipy.ndimage.geometric_transform(mapping=LowLevelCallable[int (long *, double *, int, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L713) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_LONG` · Implementation spelling
- [ ] <a id="ndimage-geometric-transform-mapping-lowlevelcallable-int-long-long-double-int-int-void"></a>[`scipy.ndimage.geometric_transform(mapping=LowLevelCallable[int (long long *, double *, int, int, void *)])`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/src/nd_image.c#L716) · Conditional on `NPY_SIZEOF_INTP == NPY_SIZEOF_LONGLONG` · Implementation spelling
