# `fftpack`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`fftpack/__init__.py`](#file-scipy-fftpack-__init__-py) · [`fftpack/_basic.py`](#file-scipy-fftpack-_basic-py) · [`fftpack/_helper.py`](#file-scipy-fftpack-_helper-py) · [`fftpack/_pseudo_diffs.py`](#file-scipy-fftpack-_pseudo_diffs-py) · [`fftpack/_realtransforms.py`](#file-scipy-fftpack-_realtransforms-py) · [`fftpack/basic.py`](#file-scipy-fftpack-basic-py)

[`fftpack/convolve.pyx`](#file-scipy-fftpack-convolve-pyx) · [`fftpack/helper.py`](#file-scipy-fftpack-helper-py) · [`fftpack/pseudo_diffs.py`](#file-scipy-fftpack-pseudo_diffs-py) · [`fftpack/realtransforms.py`](#file-scipy-fftpack-realtransforms-py)

<a id="file-scipy-fftpack-__init__-py"></a>

## [`scipy/fftpack/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-fftpack-_basic-py"></a>

## [`scipy/fftpack/_basic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py)

- [ ] <a id="scipy-fftpack-_basic-py-l12-fft"></a>[`fft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L12) · `function` · L12
- [ ] <a id="scipy-fftpack-_basic-py-l91-ifft"></a>[`ifft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L91) · `function` · L91
- [ ] <a id="scipy-fftpack-_basic-py-l147-rfft"></a>[`rfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L147) · `function` · L147
- [ ] <a id="scipy-fftpack-_basic-py-l208-irfft"></a>[`irfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L208) · `function` · L208
- [ ] <a id="scipy-fftpack-_basic-py-l277-fftn"></a>[`fftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L277) · `function` · L277
- [ ] <a id="scipy-fftpack-_basic-py-l340-ifftn"></a>[`ifftn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L340) · `function` · L340
- [ ] <a id="scipy-fftpack-_basic-py-l372-fft2"></a>[`fft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L372) · `function` · L372
- [ ] <a id="scipy-fftpack-_basic-py-l400-ifft2"></a>[`ifft2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_basic.py#L400) · `function` · L400

<a id="file-scipy-fftpack-_helper-py"></a>

## [`scipy/fftpack/_helper.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_helper.py)

- [ ] <a id="scipy-fftpack-_helper-py-l11-rfftfreq"></a>[`rfftfreq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_helper.py#L11) · `function` · L11
- [ ] <a id="scipy-fftpack-_helper-py-l54-next-fast-len"></a>[`next_fast_len`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_helper.py#L54) · `function` · L54
- [ ] <a id="scipy-fftpack-_helper-py-l105-good-shape"></a>[`_good_shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_helper.py#L105) · `function` · L105

<a id="file-scipy-fftpack-_pseudo_diffs-py"></a>

## [`scipy/fftpack/_pseudo_diffs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py)

- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l22-diff"></a>[`diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L22) · `function` · L22
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l73-diff-kernel"></a>[`diff.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L73) · `nested` · L73
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l85-tilbert"></a>[`tilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L85) · `function` · L85
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l141-tilbert-kernel"></a>[`tilbert.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L141) · `nested` · L141
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l154-itilbert"></a>[`itilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L154) · `function` · L154
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l185-itilbert-kernel"></a>[`itilbert.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L185) · `nested` · L185
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l195-hilbert"></a>[`hilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L195) · `function` · L195
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l249-hilbert-kernel"></a>[`hilbert.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L249) · `nested` · L249
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l261-ihilbert"></a>[`ihilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L261) · `function` · L261
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l279-cs-diff"></a>[`cs_diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L279) · `function` · L279
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l328-cs-diff-kernel"></a>[`cs_diff.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L328) · `nested` · L328
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l338-sc-diff"></a>[`sc_diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L338) · `function` · L338
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l383-sc-diff-kernel"></a>[`sc_diff.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L383) · `nested` · L383
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l393-ss-diff"></a>[`ss_diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L393) · `function` · L393
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l437-ss-diff-kernel"></a>[`ss_diff.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L437) · `nested` · L437
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l447-cc-diff"></a>[`cc_diff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L447) · `function` · L447
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l495-cc-diff-kernel"></a>[`cc_diff.kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L495) · `nested` · L495
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l503-shift"></a>[`shift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L503) · `function` · L503
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l539-shift-kernel-real"></a>[`shift.kernel_real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L539) · `nested` · L539
- [ ] <a id="scipy-fftpack-_pseudo_diffs-py-l542-shift-kernel-imag"></a>[`shift.kernel_imag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_pseudo_diffs.py#L542) · `nested` · L542

<a id="file-scipy-fftpack-_realtransforms-py"></a>

## [`scipy/fftpack/_realtransforms.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py)

- [ ] <a id="scipy-fftpack-_realtransforms-py-l13-dctn"></a>[`dctn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L13) · `function` · L13
- [ ] <a id="scipy-fftpack-_realtransforms-py-l68-idctn"></a>[`idctn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L68) · `function` · L68
- [ ] <a id="scipy-fftpack-_realtransforms-py-l124-dstn"></a>[`dstn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L124) · `function` · L124
- [ ] <a id="scipy-fftpack-_realtransforms-py-l179-idstn"></a>[`idstn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L179) · `function` · L179
- [ ] <a id="scipy-fftpack-_realtransforms-py-l235-dct"></a>[`dct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L235) · `function` · L235
- [ ] <a id="scipy-fftpack-_realtransforms-py-l383-idct"></a>[`idct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L383) · `function` · L383
- [ ] <a id="scipy-fftpack-_realtransforms-py-l443-dst"></a>[`dst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L443) · `function` · L443
- [ ] <a id="scipy-fftpack-_realtransforms-py-l555-idst"></a>[`idst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/_realtransforms.py#L555) · `function` · L555

<a id="file-scipy-fftpack-basic-py"></a>

## [`scipy/fftpack/basic.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/basic.py)

- [ ] <a id="scipy-fftpack-basic-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/basic.py#L13) · `function` · L13
- [ ] <a id="scipy-fftpack-basic-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/basic.py#L17) · `function` · L17

<a id="file-scipy-fftpack-convolve-pyx"></a>

## [`scipy/fftpack/convolve.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/convolve.pyx)

- [ ] <a id="scipy-fftpack-convolve-pyx-l12-destroy-convolve-cache"></a>[`destroy_convolve_cache`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/convolve.pyx#L12) · `cython` · L12
- [ ] <a id="scipy-fftpack-convolve-pyx-l16-convolve"></a>[`convolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/convolve.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-fftpack-convolve-pyx-l73-convolve-z"></a>[`convolve_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/convolve.pyx#L73) · `cython` · L73
- [ ] <a id="scipy-fftpack-convolve-pyx-l126-init-convolution-kernel"></a>[`init_convolution_kernel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/convolve.pyx#L126) · `cython` · L126

<a id="file-scipy-fftpack-helper-py"></a>

## [`scipy/fftpack/helper.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/helper.py)

- [ ] <a id="scipy-fftpack-helper-py-l12-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/helper.py#L12) · `function` · L12
- [ ] <a id="scipy-fftpack-helper-py-l16-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/helper.py#L16) · `function` · L16

<a id="file-scipy-fftpack-pseudo_diffs-py"></a>

## [`scipy/fftpack/pseudo_diffs.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/pseudo_diffs.py)

- [ ] <a id="scipy-fftpack-pseudo_diffs-py-l15-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/pseudo_diffs.py#L15) · `function` · L15
- [ ] <a id="scipy-fftpack-pseudo_diffs-py-l19-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/pseudo_diffs.py#L19) · `function` · L19

<a id="file-scipy-fftpack-realtransforms-py"></a>

## [`scipy/fftpack/realtransforms.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/realtransforms.py)

- [ ] <a id="scipy-fftpack-realtransforms-py-l12-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/realtransforms.py#L12) · `function` · L12
- [ ] <a id="scipy-fftpack-realtransforms-py-l16-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fftpack/realtransforms.py#L16) · `function` · L16
