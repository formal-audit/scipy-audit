# Legacy discrete Fourier transforms (scipy.fftpack)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/fftpack.html) · [Audit guide](../guide.md)

Check packed real coordinates, endpoint weights and normalization against the defining transform for the requested length.

[Import paths](#section-import-paths) · [Fast Fourier Transforms (FFTs)](#section-fast-fourier-transforms-ffts) · [Differential and pseudo-differential operators](#section-differential-and-pseudo-differential-operators) · [Helper functions](#section-helper-functions) · [Convolutions (scipy.fftpack.convolve)](#section-convolutions-scipy-fftpack-convolve)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="fftpack"></a>[`scipy.fftpack`](https://docs.scipy.org/doc/scipy-1.18.0/reference/fftpack.html#module-scipy.fftpack)
- [ ] <a id="fftpack-convolve"></a>[`scipy.fftpack.convolve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/fftpack.html#module-scipy.fftpack.convolve) Documented namespace.

<a id="section-fast-fourier-transforms-ffts"></a>

## Fast Fourier Transforms (FFTs)

- [ ] <a id="fftpack-fft"></a>[`scipy.fftpack.fft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.fft.html#scipy.fftpack.fft) Check normalization, transformed axes and overwriting for real and complex inputs.
- [ ] <a id="fftpack-ifft"></a>[`scipy.fftpack.ifft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.ifft.html#scipy.fftpack.ifft) Check normalization, transformed axes and overwriting for real and complex inputs.
- [ ] <a id="fftpack-fft2"></a>[`scipy.fftpack.fft2`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.fft2.html#scipy.fftpack.fft2) Check normalization, transformed axes and overwriting for real and complex inputs.
- [ ] <a id="fftpack-ifft2"></a>[`scipy.fftpack.ifft2`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.ifft2.html#scipy.fftpack.ifft2) Check normalization, transformed axes and overwriting for real and complex inputs.
- [ ] <a id="fftpack-fftn"></a>[`scipy.fftpack.fftn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.fftn.html#scipy.fftpack.fftn) Check normalization, transformed axes and overwriting for real and complex inputs.
- [ ] <a id="fftpack-ifftn"></a>[`scipy.fftpack.ifftn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.ifftn.html#scipy.fftpack.ifftn) Check normalization, transformed axes and overwriting for real and complex inputs.
- [ ] <a id="fftpack-rfft"></a>[`scipy.fftpack.rfft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.rfft.html#scipy.fftpack.rfft) Trace the packed real and imaginary bins through an odd and an even transform.
- [ ] <a id="fftpack-irfft"></a>[`scipy.fftpack.irfft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.irfft.html#scipy.fftpack.irfft) Trace the packed real and imaginary bins through an odd and an even transform.
- [ ] <a id="fftpack-dct"></a>[`scipy.fftpack.dct`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.dct.html#scipy.fftpack.dct) Compare cosine basis vectors and inverse scaling under each normalization. [Options](../interfaces/modes/fftpack.md#fftpack-dct-norm-none)
- [ ] <a id="fftpack-idct"></a>[`scipy.fftpack.idct`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.idct.html#scipy.fftpack.idct) Compare cosine basis vectors and inverse scaling under each normalization. [Options](../interfaces/modes/fftpack.md#fftpack-idct-norm-none)
- [ ] <a id="fftpack-dctn"></a>[`scipy.fftpack.dctn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.dctn.html#scipy.fftpack.dctn) Compare cosine basis vectors and inverse scaling under each normalization. [Options](../interfaces/modes/fftpack.md#fftpack-dctn-norm-none)
- [ ] <a id="fftpack-idctn"></a>[`scipy.fftpack.idctn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.idctn.html#scipy.fftpack.idctn) Compare cosine basis vectors and inverse scaling under each normalization. [Options](../interfaces/modes/fftpack.md#fftpack-idctn-norm-none)
- [ ] <a id="fftpack-dst"></a>[`scipy.fftpack.dst`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.dst.html#scipy.fftpack.dst) Verify the implicit boundary conditions and inverse scale on basis vectors. [Options](../interfaces/modes/fftpack.md#fftpack-dst-norm-none)
- [ ] <a id="fftpack-idst"></a>[`scipy.fftpack.idst`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.idst.html#scipy.fftpack.idst) Verify the implicit boundary conditions and inverse scale on basis vectors. [Options](../interfaces/modes/fftpack.md#fftpack-idst-norm-none)
- [ ] <a id="fftpack-dstn"></a>[`scipy.fftpack.dstn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.dstn.html#scipy.fftpack.dstn) Verify the implicit boundary conditions and inverse scale on basis vectors. [Options](../interfaces/modes/fftpack.md#fftpack-dstn-norm-none)
- [ ] <a id="fftpack-idstn"></a>[`scipy.fftpack.idstn`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.idstn.html#scipy.fftpack.idstn) Verify the implicit boundary conditions and inverse scale on basis vectors. [Options](../interfaces/modes/fftpack.md#fftpack-idstn-norm-none)

<a id="section-differential-and-pseudo-differential-operators"></a>

## Differential and pseudo-differential operators

- [ ] <a id="fftpack-diff"></a>[`scipy.fftpack.diff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.diff.html#scipy.fftpack.diff) Differentiate a periodic Fourier mode and check the zero and Nyquist modes.
- [ ] <a id="fftpack-tilbert"></a>[`scipy.fftpack.tilbert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.tilbert.html#scipy.fftpack.tilbert) Check the frequency multiplier, sign convention and inverse on mean-free periodic signals.
- [ ] <a id="fftpack-itilbert"></a>[`scipy.fftpack.itilbert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.itilbert.html#scipy.fftpack.itilbert) Check the frequency multiplier, sign convention and inverse on mean-free periodic signals.
- [ ] <a id="fftpack-hilbert"></a>[`scipy.fftpack.hilbert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.hilbert.html#scipy.fftpack.hilbert) Check the frequency multiplier, sign convention and inverse on mean-free periodic signals.
- [ ] <a id="fftpack-ihilbert"></a>[`scipy.fftpack.ihilbert`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.ihilbert.html#scipy.fftpack.ihilbert) Check the frequency multiplier, sign convention and inverse on mean-free periodic signals.
- [ ] <a id="fftpack-cs-diff"></a>[`scipy.fftpack.cs_diff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.cs_diff.html#scipy.fftpack.cs_diff) Apply the kernel to individual harmonics and check the limiting value at zero frequency.
- [ ] <a id="fftpack-sc-diff"></a>[`scipy.fftpack.sc_diff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.sc_diff.html#scipy.fftpack.sc_diff) Apply the kernel to individual harmonics and check the limiting value at zero frequency.
- [ ] <a id="fftpack-ss-diff"></a>[`scipy.fftpack.ss_diff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.ss_diff.html#scipy.fftpack.ss_diff) Apply the kernel to individual harmonics and check the limiting value at zero frequency.
- [ ] <a id="fftpack-cc-diff"></a>[`scipy.fftpack.cc_diff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.cc_diff.html#scipy.fftpack.cc_diff) Apply the kernel to individual harmonics and check the limiting value at zero frequency.
- [ ] <a id="fftpack-shift"></a>[`scipy.fftpack.shift`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.shift.html#scipy.fftpack.shift) Compare a periodic shift with the analytic phase of each Fourier mode.

<a id="section-helper-functions"></a>

## Helper functions

- [ ] <a id="fftpack-fftshift"></a>[`scipy.fftpack.fftshift`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.fftshift.html#scipy.fftpack.fftshift) Trace index permutations for odd lengths and partial axis selections.
- [ ] <a id="fftpack-ifftshift"></a>[`scipy.fftpack.ifftshift`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.ifftshift.html#scipy.fftpack.ifftshift) Trace index permutations for odd lengths and partial axis selections.
- [ ] <a id="fftpack-fftfreq"></a>[`scipy.fftpack.fftfreq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.fftfreq.html#scipy.fftpack.fftfreq) Match each frequency to the corresponding packed output slot.
- [ ] <a id="fftpack-rfftfreq"></a>[`scipy.fftpack.rfftfreq`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.rfftfreq.html#scipy.fftpack.rfftfreq) Match each frequency to the corresponding packed output slot.
- [ ] <a id="fftpack-next-fast-len"></a>[`scipy.fftpack.next_fast_len`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.next_fast_len.html#scipy.fftpack.next_fast_len) Check admissible factorization and minimality near an existing transform length.

<a id="section-convolutions-scipy-fftpack-convolve"></a>

## Convolutions (scipy.fftpack.convolve)

- [ ] <a id="fftpack-convolve-convolve"></a>[`scipy.fftpack.convolve.convolve`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.convolve.convolve.html#scipy.fftpack.convolve.convolve) Compare a periodic convolution with its direct sum and verify real and imaginary kernel placement.
- [ ] <a id="fftpack-convolve-convolve-z"></a>[`scipy.fftpack.convolve.convolve_z`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.convolve.convolve_z.html#scipy.fftpack.convolve.convolve_z) Compare a periodic convolution with its direct sum and verify real and imaginary kernel placement.
- [ ] <a id="fftpack-convolve-init-convolution-kernel"></a>[`scipy.fftpack.convolve.init_convolution_kernel`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.convolve.init_convolution_kernel.html#scipy.fftpack.convolve.init_convolution_kernel) Verify coefficient indexing, sign and the treatment of unpaired modes. [Forms](../interfaces/variants.md#fftpack-convolve-init-convolution-kernel-kernel-func-callback)
- [ ] <a id="fftpack-convolve-destroy-convolve-cache"></a>[`scipy.fftpack.convolve.destroy_convolve_cache`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.fftpack.convolve.destroy_convolve_cache.html#scipy.fftpack.convolve.destroy_convolve_cache) Compare equivalent calls before and after a cache reset.
