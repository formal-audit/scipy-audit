# BLAS Functions for Cython

[All topics](../README.md) · [`scipy.linalg`](linalg.md#linalg) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/linalg.cython_blas.html) · [Audit guide](../guide.md)

[Cython declarations](../native/bindings.csv) · [Capsule signatures](../native/capsules.csv) · [Native index](../native/README.md)

Check the installed declaration, provider capsule, scalar return convention and strides. Verify the integer ABI before calling a pointer.

[Import paths](#section-import-paths) · [Types and callbacks](#section-types-and-callbacks) · [Cython functions](#section-cython-functions)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="linalg-cython-blas"></a>[`scipy.linalg.cython_blas`](https://docs.scipy.org/doc/scipy-1.18.0/reference/linalg.cython_blas.html#module-scipy.linalg.cython_blas)

<a id="section-types-and-callbacks"></a>

## Types and callbacks

- [ ] <a id="linalg-cython-blas-s"></a>[`scipy.linalg.cython_blas.s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L602) `ctype`
- [ ] <a id="linalg-cython-blas-d"></a>[`scipy.linalg.cython_blas.d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L603) `ctype`
- [ ] <a id="linalg-cython-blas-c"></a>[`scipy.linalg.cython_blas.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L604) `ctype`
- [ ] <a id="linalg-cython-blas-z"></a>[`scipy.linalg.cython_blas.z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L605) `ctype`
- [ ] <a id="linalg-cython-blas-blas-int"></a>[`scipy.linalg.cython_blas.blas_int`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L607) `ctype`
- [ ] <a id="linalg-cython-blas-blas-bint"></a>[`scipy.linalg.cython_blas.blas_bint`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/_generate_pyx.py#L608) `ctype`

<a id="section-cython-functions"></a>

## Cython functions

### Single precision complex

- [ ] <a id="linalg-cython-blas-caxpy"></a>[`scipy.linalg.cython_blas.caxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L4) `cdef`
- [ ] <a id="linalg-cython-blas-ccopy"></a>[`scipy.linalg.cython_blas.ccopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L5) `cdef`
- [ ] <a id="linalg-cython-blas-cdotc"></a>[`scipy.linalg.cython_blas.cdotc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L6) `cdef`
- [ ] <a id="linalg-cython-blas-cdotu"></a>[`scipy.linalg.cython_blas.cdotu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L7) `cdef`
- [ ] <a id="linalg-cython-blas-cgbmv"></a>[`scipy.linalg.cython_blas.cgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L8) `cdef`
- [ ] <a id="linalg-cython-blas-cgemm"></a>[`scipy.linalg.cython_blas.cgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L9) `cdef`
- [ ] <a id="linalg-cython-blas-cgemv"></a>[`scipy.linalg.cython_blas.cgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L10) `cdef`
- [ ] <a id="linalg-cython-blas-cgerc"></a>[`scipy.linalg.cython_blas.cgerc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L11) `cdef`
- [ ] <a id="linalg-cython-blas-cgeru"></a>[`scipy.linalg.cython_blas.cgeru`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L12) `cdef`
- [ ] <a id="linalg-cython-blas-chbmv"></a>[`scipy.linalg.cython_blas.chbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L13) `cdef`
- [ ] <a id="linalg-cython-blas-chemm"></a>[`scipy.linalg.cython_blas.chemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L14) `cdef`
- [ ] <a id="linalg-cython-blas-chemv"></a>[`scipy.linalg.cython_blas.chemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L15) `cdef`
- [ ] <a id="linalg-cython-blas-cher"></a>[`scipy.linalg.cython_blas.cher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L16) `cdef`
- [ ] <a id="linalg-cython-blas-cher2"></a>[`scipy.linalg.cython_blas.cher2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L17) `cdef`
- [ ] <a id="linalg-cython-blas-cher2k"></a>[`scipy.linalg.cython_blas.cher2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L18) `cdef`
- [ ] <a id="linalg-cython-blas-cherk"></a>[`scipy.linalg.cython_blas.cherk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L19) `cdef`
- [ ] <a id="linalg-cython-blas-chpmv"></a>[`scipy.linalg.cython_blas.chpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L20) `cdef`
- [ ] <a id="linalg-cython-blas-chpr"></a>[`scipy.linalg.cython_blas.chpr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L21) `cdef`
- [ ] <a id="linalg-cython-blas-chpr2"></a>[`scipy.linalg.cython_blas.chpr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L22) `cdef`
- [ ] <a id="linalg-cython-blas-crotg"></a>[`scipy.linalg.cython_blas.crotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L23) `cdef`
- [ ] <a id="linalg-cython-blas-cscal"></a>[`scipy.linalg.cython_blas.cscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L24) `cdef`
- [ ] <a id="linalg-cython-blas-csrot"></a>[`scipy.linalg.cython_blas.csrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L25) `cdef`
- [ ] <a id="linalg-cython-blas-csscal"></a>[`scipy.linalg.cython_blas.csscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L26) `cdef`
- [ ] <a id="linalg-cython-blas-cswap"></a>[`scipy.linalg.cython_blas.cswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L27) `cdef`
- [ ] <a id="linalg-cython-blas-csymm"></a>[`scipy.linalg.cython_blas.csymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L28) `cdef`
- [ ] <a id="linalg-cython-blas-csyr2k"></a>[`scipy.linalg.cython_blas.csyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L29) `cdef`
- [ ] <a id="linalg-cython-blas-csyrk"></a>[`scipy.linalg.cython_blas.csyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L30) `cdef`
- [ ] <a id="linalg-cython-blas-ctbmv"></a>[`scipy.linalg.cython_blas.ctbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L31) `cdef`
- [ ] <a id="linalg-cython-blas-ctbsv"></a>[`scipy.linalg.cython_blas.ctbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L32) `cdef`
- [ ] <a id="linalg-cython-blas-ctpmv"></a>[`scipy.linalg.cython_blas.ctpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L33) `cdef`
- [ ] <a id="linalg-cython-blas-ctpsv"></a>[`scipy.linalg.cython_blas.ctpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L34) `cdef`
- [ ] <a id="linalg-cython-blas-ctrmm"></a>[`scipy.linalg.cython_blas.ctrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L35) `cdef`
- [ ] <a id="linalg-cython-blas-ctrmv"></a>[`scipy.linalg.cython_blas.ctrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L36) `cdef`
- [ ] <a id="linalg-cython-blas-ctrsm"></a>[`scipy.linalg.cython_blas.ctrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L37) `cdef`
- [ ] <a id="linalg-cython-blas-ctrsv"></a>[`scipy.linalg.cython_blas.ctrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L38) `cdef`

### Double precision real

- [ ] <a id="linalg-cython-blas-dasum"></a>[`scipy.linalg.cython_blas.dasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L39) `cdef`
- [ ] <a id="linalg-cython-blas-daxpy"></a>[`scipy.linalg.cython_blas.daxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L40) `cdef`
- [ ] <a id="linalg-cython-blas-dcabs1"></a>[`scipy.linalg.cython_blas.dcabs1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L41) `cdef`
- [ ] <a id="linalg-cython-blas-dcopy"></a>[`scipy.linalg.cython_blas.dcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L42) `cdef`
- [ ] <a id="linalg-cython-blas-ddot"></a>[`scipy.linalg.cython_blas.ddot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L43) `cdef`
- [ ] <a id="linalg-cython-blas-dgbmv"></a>[`scipy.linalg.cython_blas.dgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L44) `cdef`
- [ ] <a id="linalg-cython-blas-dgemm"></a>[`scipy.linalg.cython_blas.dgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L45) `cdef`
- [ ] <a id="linalg-cython-blas-dgemv"></a>[`scipy.linalg.cython_blas.dgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L46) `cdef`
- [ ] <a id="linalg-cython-blas-dger"></a>[`scipy.linalg.cython_blas.dger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L47) `cdef`
- [ ] <a id="linalg-cython-blas-dnrm2"></a>[`scipy.linalg.cython_blas.dnrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L48) `cdef`
- [ ] <a id="linalg-cython-blas-drot"></a>[`scipy.linalg.cython_blas.drot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L49) `cdef`
- [ ] <a id="linalg-cython-blas-drotg"></a>[`scipy.linalg.cython_blas.drotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L50) `cdef`
- [ ] <a id="linalg-cython-blas-drotm"></a>[`scipy.linalg.cython_blas.drotm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L51) `cdef`
- [ ] <a id="linalg-cython-blas-drotmg"></a>[`scipy.linalg.cython_blas.drotmg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L52) `cdef`
- [ ] <a id="linalg-cython-blas-dsbmv"></a>[`scipy.linalg.cython_blas.dsbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L53) `cdef`
- [ ] <a id="linalg-cython-blas-dscal"></a>[`scipy.linalg.cython_blas.dscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L54) `cdef`
- [ ] <a id="linalg-cython-blas-dsdot"></a>[`scipy.linalg.cython_blas.dsdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L55) `cdef`
- [ ] <a id="linalg-cython-blas-dspmv"></a>[`scipy.linalg.cython_blas.dspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L56) `cdef`
- [ ] <a id="linalg-cython-blas-dspr"></a>[`scipy.linalg.cython_blas.dspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L57) `cdef`
- [ ] <a id="linalg-cython-blas-dspr2"></a>[`scipy.linalg.cython_blas.dspr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L58) `cdef`
- [ ] <a id="linalg-cython-blas-dswap"></a>[`scipy.linalg.cython_blas.dswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L59) `cdef`
- [ ] <a id="linalg-cython-blas-dsymm"></a>[`scipy.linalg.cython_blas.dsymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L60) `cdef`
- [ ] <a id="linalg-cython-blas-dsymv"></a>[`scipy.linalg.cython_blas.dsymv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L61) `cdef`
- [ ] <a id="linalg-cython-blas-dsyr"></a>[`scipy.linalg.cython_blas.dsyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L62) `cdef`
- [ ] <a id="linalg-cython-blas-dsyr2"></a>[`scipy.linalg.cython_blas.dsyr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L63) `cdef`
- [ ] <a id="linalg-cython-blas-dsyr2k"></a>[`scipy.linalg.cython_blas.dsyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L64) `cdef`
- [ ] <a id="linalg-cython-blas-dsyrk"></a>[`scipy.linalg.cython_blas.dsyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L65) `cdef`
- [ ] <a id="linalg-cython-blas-dtbmv"></a>[`scipy.linalg.cython_blas.dtbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L66) `cdef`
- [ ] <a id="linalg-cython-blas-dtbsv"></a>[`scipy.linalg.cython_blas.dtbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L67) `cdef`
- [ ] <a id="linalg-cython-blas-dtpmv"></a>[`scipy.linalg.cython_blas.dtpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L68) `cdef`
- [ ] <a id="linalg-cython-blas-dtpsv"></a>[`scipy.linalg.cython_blas.dtpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L69) `cdef`
- [ ] <a id="linalg-cython-blas-dtrmm"></a>[`scipy.linalg.cython_blas.dtrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L70) `cdef`
- [ ] <a id="linalg-cython-blas-dtrmv"></a>[`scipy.linalg.cython_blas.dtrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L71) `cdef`
- [ ] <a id="linalg-cython-blas-dtrsm"></a>[`scipy.linalg.cython_blas.dtrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L72) `cdef`
- [ ] <a id="linalg-cython-blas-dtrsv"></a>[`scipy.linalg.cython_blas.dtrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L73) `cdef`
- [ ] <a id="linalg-cython-blas-dzasum"></a>[`scipy.linalg.cython_blas.dzasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L74) `cdef`
- [ ] <a id="linalg-cython-blas-dznrm2"></a>[`scipy.linalg.cython_blas.dznrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L75) `cdef`

### Auxiliary routines

- [ ] <a id="linalg-cython-blas-icamax"></a>[`scipy.linalg.cython_blas.icamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L76) `cdef`
- [ ] <a id="linalg-cython-blas-idamax"></a>[`scipy.linalg.cython_blas.idamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L77) `cdef`
- [ ] <a id="linalg-cython-blas-isamax"></a>[`scipy.linalg.cython_blas.isamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L78) `cdef`
- [ ] <a id="linalg-cython-blas-izamax"></a>[`scipy.linalg.cython_blas.izamax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L79) `cdef`
- [ ] <a id="linalg-cython-blas-lsame"></a>[`scipy.linalg.cython_blas.lsame`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L80) `cdef`

### Single precision real

- [ ] <a id="linalg-cython-blas-sasum"></a>[`scipy.linalg.cython_blas.sasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L81) `cdef`
- [ ] <a id="linalg-cython-blas-saxpy"></a>[`scipy.linalg.cython_blas.saxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L82) `cdef`
- [ ] <a id="linalg-cython-blas-scasum"></a>[`scipy.linalg.cython_blas.scasum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L83) `cdef`
- [ ] <a id="linalg-cython-blas-scnrm2"></a>[`scipy.linalg.cython_blas.scnrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L84) `cdef`
- [ ] <a id="linalg-cython-blas-scopy"></a>[`scipy.linalg.cython_blas.scopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L85) `cdef`
- [ ] <a id="linalg-cython-blas-sdot"></a>[`scipy.linalg.cython_blas.sdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L86) `cdef`
- [ ] <a id="linalg-cython-blas-sdsdot"></a>[`scipy.linalg.cython_blas.sdsdot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L87) `cdef`
- [ ] <a id="linalg-cython-blas-sgbmv"></a>[`scipy.linalg.cython_blas.sgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L88) `cdef`
- [ ] <a id="linalg-cython-blas-sgemm"></a>[`scipy.linalg.cython_blas.sgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L89) `cdef`
- [ ] <a id="linalg-cython-blas-sgemv"></a>[`scipy.linalg.cython_blas.sgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L90) `cdef`
- [ ] <a id="linalg-cython-blas-sger"></a>[`scipy.linalg.cython_blas.sger`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L91) `cdef`
- [ ] <a id="linalg-cython-blas-snrm2"></a>[`scipy.linalg.cython_blas.snrm2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L92) `cdef`
- [ ] <a id="linalg-cython-blas-srot"></a>[`scipy.linalg.cython_blas.srot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L93) `cdef`
- [ ] <a id="linalg-cython-blas-srotg"></a>[`scipy.linalg.cython_blas.srotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L94) `cdef`
- [ ] <a id="linalg-cython-blas-srotm"></a>[`scipy.linalg.cython_blas.srotm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L95) `cdef`
- [ ] <a id="linalg-cython-blas-srotmg"></a>[`scipy.linalg.cython_blas.srotmg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L96) `cdef`
- [ ] <a id="linalg-cython-blas-ssbmv"></a>[`scipy.linalg.cython_blas.ssbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L97) `cdef`
- [ ] <a id="linalg-cython-blas-sscal"></a>[`scipy.linalg.cython_blas.sscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L98) `cdef`
- [ ] <a id="linalg-cython-blas-sspmv"></a>[`scipy.linalg.cython_blas.sspmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L99) `cdef`
- [ ] <a id="linalg-cython-blas-sspr"></a>[`scipy.linalg.cython_blas.sspr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L100) `cdef`
- [ ] <a id="linalg-cython-blas-sspr2"></a>[`scipy.linalg.cython_blas.sspr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L101) `cdef`
- [ ] <a id="linalg-cython-blas-sswap"></a>[`scipy.linalg.cython_blas.sswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L102) `cdef`
- [ ] <a id="linalg-cython-blas-ssymm"></a>[`scipy.linalg.cython_blas.ssymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L103) `cdef`
- [ ] <a id="linalg-cython-blas-ssymv"></a>[`scipy.linalg.cython_blas.ssymv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L104) `cdef`
- [ ] <a id="linalg-cython-blas-ssyr"></a>[`scipy.linalg.cython_blas.ssyr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L105) `cdef`
- [ ] <a id="linalg-cython-blas-ssyr2"></a>[`scipy.linalg.cython_blas.ssyr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L106) `cdef`
- [ ] <a id="linalg-cython-blas-ssyr2k"></a>[`scipy.linalg.cython_blas.ssyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L107) `cdef`
- [ ] <a id="linalg-cython-blas-ssyrk"></a>[`scipy.linalg.cython_blas.ssyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L108) `cdef`
- [ ] <a id="linalg-cython-blas-stbmv"></a>[`scipy.linalg.cython_blas.stbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L109) `cdef`
- [ ] <a id="linalg-cython-blas-stbsv"></a>[`scipy.linalg.cython_blas.stbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L110) `cdef`
- [ ] <a id="linalg-cython-blas-stpmv"></a>[`scipy.linalg.cython_blas.stpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L111) `cdef`
- [ ] <a id="linalg-cython-blas-stpsv"></a>[`scipy.linalg.cython_blas.stpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L112) `cdef`
- [ ] <a id="linalg-cython-blas-strmm"></a>[`scipy.linalg.cython_blas.strmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L113) `cdef`
- [ ] <a id="linalg-cython-blas-strmv"></a>[`scipy.linalg.cython_blas.strmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L114) `cdef`
- [ ] <a id="linalg-cython-blas-strsm"></a>[`scipy.linalg.cython_blas.strsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L115) `cdef`
- [ ] <a id="linalg-cython-blas-strsv"></a>[`scipy.linalg.cython_blas.strsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L116) `cdef`

### Double precision complex

- [ ] <a id="linalg-cython-blas-zaxpy"></a>[`scipy.linalg.cython_blas.zaxpy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L117) `cdef`
- [ ] <a id="linalg-cython-blas-zcopy"></a>[`scipy.linalg.cython_blas.zcopy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L118) `cdef`
- [ ] <a id="linalg-cython-blas-zdotc"></a>[`scipy.linalg.cython_blas.zdotc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L119) `cdef`
- [ ] <a id="linalg-cython-blas-zdotu"></a>[`scipy.linalg.cython_blas.zdotu`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L120) `cdef`
- [ ] <a id="linalg-cython-blas-zdrot"></a>[`scipy.linalg.cython_blas.zdrot`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L121) `cdef`
- [ ] <a id="linalg-cython-blas-zdscal"></a>[`scipy.linalg.cython_blas.zdscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L122) `cdef`
- [ ] <a id="linalg-cython-blas-zgbmv"></a>[`scipy.linalg.cython_blas.zgbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L123) `cdef`
- [ ] <a id="linalg-cython-blas-zgemm"></a>[`scipy.linalg.cython_blas.zgemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L124) `cdef`
- [ ] <a id="linalg-cython-blas-zgemv"></a>[`scipy.linalg.cython_blas.zgemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L125) `cdef`
- [ ] <a id="linalg-cython-blas-zgerc"></a>[`scipy.linalg.cython_blas.zgerc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L126) `cdef`
- [ ] <a id="linalg-cython-blas-zgeru"></a>[`scipy.linalg.cython_blas.zgeru`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L127) `cdef`
- [ ] <a id="linalg-cython-blas-zhbmv"></a>[`scipy.linalg.cython_blas.zhbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L128) `cdef`
- [ ] <a id="linalg-cython-blas-zhemm"></a>[`scipy.linalg.cython_blas.zhemm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L129) `cdef`
- [ ] <a id="linalg-cython-blas-zhemv"></a>[`scipy.linalg.cython_blas.zhemv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L130) `cdef`
- [ ] <a id="linalg-cython-blas-zher"></a>[`scipy.linalg.cython_blas.zher`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L131) `cdef`
- [ ] <a id="linalg-cython-blas-zher2"></a>[`scipy.linalg.cython_blas.zher2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L132) `cdef`
- [ ] <a id="linalg-cython-blas-zher2k"></a>[`scipy.linalg.cython_blas.zher2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L133) `cdef`
- [ ] <a id="linalg-cython-blas-zherk"></a>[`scipy.linalg.cython_blas.zherk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L134) `cdef`
- [ ] <a id="linalg-cython-blas-zhpmv"></a>[`scipy.linalg.cython_blas.zhpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L135) `cdef`
- [ ] <a id="linalg-cython-blas-zhpr"></a>[`scipy.linalg.cython_blas.zhpr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L136) `cdef`
- [ ] <a id="linalg-cython-blas-zhpr2"></a>[`scipy.linalg.cython_blas.zhpr2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L137) `cdef`
- [ ] <a id="linalg-cython-blas-zrotg"></a>[`scipy.linalg.cython_blas.zrotg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L138) `cdef`
- [ ] <a id="linalg-cython-blas-zscal"></a>[`scipy.linalg.cython_blas.zscal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L139) `cdef`
- [ ] <a id="linalg-cython-blas-zswap"></a>[`scipy.linalg.cython_blas.zswap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L140) `cdef`
- [ ] <a id="linalg-cython-blas-zsymm"></a>[`scipy.linalg.cython_blas.zsymm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L141) `cdef`
- [ ] <a id="linalg-cython-blas-zsyr2k"></a>[`scipy.linalg.cython_blas.zsyr2k`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L142) `cdef`
- [ ] <a id="linalg-cython-blas-zsyrk"></a>[`scipy.linalg.cython_blas.zsyrk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L143) `cdef`
- [ ] <a id="linalg-cython-blas-ztbmv"></a>[`scipy.linalg.cython_blas.ztbmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L144) `cdef`
- [ ] <a id="linalg-cython-blas-ztbsv"></a>[`scipy.linalg.cython_blas.ztbsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L145) `cdef`
- [ ] <a id="linalg-cython-blas-ztpmv"></a>[`scipy.linalg.cython_blas.ztpmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L146) `cdef`
- [ ] <a id="linalg-cython-blas-ztpsv"></a>[`scipy.linalg.cython_blas.ztpsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L147) `cdef`
- [ ] <a id="linalg-cython-blas-ztrmm"></a>[`scipy.linalg.cython_blas.ztrmm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L148) `cdef`
- [ ] <a id="linalg-cython-blas-ztrmv"></a>[`scipy.linalg.cython_blas.ztrmv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L149) `cdef`
- [ ] <a id="linalg-cython-blas-ztrsm"></a>[`scipy.linalg.cython_blas.ztrsm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L150) `cdef`
- [ ] <a id="linalg-cython-blas-ztrsv"></a>[`scipy.linalg.cython_blas.ztrsv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/linalg/cython_blas_signatures.txt#L151) `cdef`
