# `scipy.signal.ShortTimeFFT`

[All topics](../../README.md) · [`scipy.signal.ShortTimeFFT`](../../reference/signal.md#signal-shorttimefft) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.html#scipy.signal.ShortTimeFFT) · [Audit guide](../../guide.md)

[Object index](../README.md)

Map each frame to its sample interval. Test reconstruction, padding, phase and normalization.

[Documented attributes](#section-documented-attributes) · [Documented members](#section-documented-members) · [Special methods](#section-special-methods)

<a id="section-documented-attributes"></a>

## Documented attributes

- [ ] <a id="signal-shorttimefft-t"></a>[`scipy.signal.ShortTimeFFT.T`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.T.html#scipy.signal.ShortTimeFFT.T)
- [ ] <a id="signal-shorttimefft-delta-f"></a>[`scipy.signal.ShortTimeFFT.delta_f`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.delta_f.html#scipy.signal.ShortTimeFFT.delta_f)
- [ ] <a id="signal-shorttimefft-delta-t"></a>[`scipy.signal.ShortTimeFFT.delta_t`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.delta_t.html#scipy.signal.ShortTimeFFT.delta_t)
- [ ] <a id="signal-shorttimefft-dual-win"></a>[`scipy.signal.ShortTimeFFT.dual_win`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.dual_win.html#scipy.signal.ShortTimeFFT.dual_win)
- [ ] <a id="signal-shorttimefft-f"></a>[`scipy.signal.ShortTimeFFT.f`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.f.html#scipy.signal.ShortTimeFFT.f)
- [ ] <a id="signal-shorttimefft-f-pts"></a>[`scipy.signal.ShortTimeFFT.f_pts`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.f_pts.html#scipy.signal.ShortTimeFFT.f_pts)
- [ ] <a id="signal-shorttimefft-fac-magnitude"></a>[`scipy.signal.ShortTimeFFT.fac_magnitude`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.fac_magnitude.html#scipy.signal.ShortTimeFFT.fac_magnitude)
- [ ] <a id="signal-shorttimefft-fac-psd"></a>[`scipy.signal.ShortTimeFFT.fac_psd`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.fac_psd.html#scipy.signal.ShortTimeFFT.fac_psd)
- [ ] <a id="signal-shorttimefft-fft-mode"></a>[`scipy.signal.ShortTimeFFT.fft_mode`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.fft_mode.html#scipy.signal.ShortTimeFFT.fft_mode)
- [ ] <a id="signal-shorttimefft-fs"></a>[`scipy.signal.ShortTimeFFT.fs`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.fs.html#scipy.signal.ShortTimeFFT.fs)
- [ ] <a id="signal-shorttimefft-hop"></a>[`scipy.signal.ShortTimeFFT.hop`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.hop.html#scipy.signal.ShortTimeFFT.hop)
- [ ] <a id="signal-shorttimefft-invertible"></a>[`scipy.signal.ShortTimeFFT.invertible`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.invertible.html#scipy.signal.ShortTimeFFT.invertible)
- [ ] <a id="signal-shorttimefft-k-min"></a>[`scipy.signal.ShortTimeFFT.k_min`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.k_min.html#scipy.signal.ShortTimeFFT.k_min)
- [ ] <a id="signal-shorttimefft-lower-border-end"></a>[`scipy.signal.ShortTimeFFT.lower_border_end`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.lower_border_end.html#scipy.signal.ShortTimeFFT.lower_border_end)
- [ ] <a id="signal-shorttimefft-m-num"></a>[`scipy.signal.ShortTimeFFT.m_num`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.m_num.html#scipy.signal.ShortTimeFFT.m_num)
- [ ] <a id="signal-shorttimefft-m-num-mid"></a>[`scipy.signal.ShortTimeFFT.m_num_mid`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.m_num_mid.html#scipy.signal.ShortTimeFFT.m_num_mid)
- [ ] <a id="signal-shorttimefft-mfft"></a>[`scipy.signal.ShortTimeFFT.mfft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.mfft.html#scipy.signal.ShortTimeFFT.mfft)
- [ ] <a id="signal-shorttimefft-onesided-fft"></a>[`scipy.signal.ShortTimeFFT.onesided_fft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.onesided_fft.html#scipy.signal.ShortTimeFFT.onesided_fft)
- [ ] <a id="signal-shorttimefft-p-min"></a>[`scipy.signal.ShortTimeFFT.p_min`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.p_min.html#scipy.signal.ShortTimeFFT.p_min)
- [ ] <a id="signal-shorttimefft-phase-shift"></a>[`scipy.signal.ShortTimeFFT.phase_shift`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.phase_shift.html#scipy.signal.ShortTimeFFT.phase_shift)
- [ ] <a id="signal-shorttimefft-scaling"></a>[`scipy.signal.ShortTimeFFT.scaling`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.scaling.html#scipy.signal.ShortTimeFFT.scaling)
- [ ] <a id="signal-shorttimefft-win"></a>[`scipy.signal.ShortTimeFFT.win`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.win.html#scipy.signal.ShortTimeFFT.win)

<a id="section-documented-members"></a>

## Documented members

- [ ] <a id="signal-shorttimefft-extent"></a>[`scipy.signal.ShortTimeFFT.extent`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.extent.html#scipy.signal.ShortTimeFFT.extent) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-extent-axes-seq-ft)
- [ ] <a id="signal-shorttimefft-from-dual"></a>[`scipy.signal.ShortTimeFFT.from_dual`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.from_dual.html#scipy.signal.ShortTimeFFT.from_dual) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-from-dual-scale-to-magnitude)
- [ ] <a id="signal-shorttimefft-from-win-equals-dual"></a>[`scipy.signal.ShortTimeFFT.from_win_equals_dual`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.from_win_equals_dual.html#scipy.signal.ShortTimeFFT.from_win_equals_dual) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-from-win-equals-dual-fft-mode-centered)
- [ ] <a id="signal-shorttimefft-from-window"></a>[`scipy.signal.ShortTimeFFT.from_window`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.from_window.html#scipy.signal.ShortTimeFFT.from_window) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-from-window-fft-mode-centered)
- [ ] <a id="signal-shorttimefft-istft"></a>[`scipy.signal.ShortTimeFFT.istft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.istft.html#scipy.signal.ShortTimeFFT.istft)
- [ ] <a id="signal-shorttimefft-k-max"></a>[`scipy.signal.ShortTimeFFT.k_max`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.k_max.html#scipy.signal.ShortTimeFFT.k_max)
- [ ] <a id="signal-shorttimefft-nearest-k-p"></a>[`scipy.signal.ShortTimeFFT.nearest_k_p`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.nearest_k_p.html#scipy.signal.ShortTimeFFT.nearest_k_p)
- [ ] <a id="signal-shorttimefft-p-max"></a>[`scipy.signal.ShortTimeFFT.p_max`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.p_max.html#scipy.signal.ShortTimeFFT.p_max)
- [ ] <a id="signal-shorttimefft-p-num"></a>[`scipy.signal.ShortTimeFFT.p_num`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.p_num.html#scipy.signal.ShortTimeFFT.p_num)
- [ ] <a id="signal-shorttimefft-p-range"></a>[`scipy.signal.ShortTimeFFT.p_range`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.p_range.html#scipy.signal.ShortTimeFFT.p_range)
- [ ] <a id="signal-shorttimefft-scale-to"></a>[`scipy.signal.ShortTimeFFT.scale_to`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.scale_to.html#scipy.signal.ShortTimeFFT.scale_to) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-scale-to-scaling-magnitude)
- [ ] <a id="signal-shorttimefft-spectrogram"></a>[`scipy.signal.ShortTimeFFT.spectrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.spectrogram.html#scipy.signal.ShortTimeFFT.spectrogram) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-spectrogram-detr-constant) · [Forms](../../interfaces/variants.md#signal-shorttimefft-spectrogram-detr-callback)
- [ ] <a id="signal-shorttimefft-stft"></a>[`scipy.signal.ShortTimeFFT.stft`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.stft.html#scipy.signal.ShortTimeFFT.stft)
- [ ] <a id="signal-shorttimefft-stft-detrend"></a>[`scipy.signal.ShortTimeFFT.stft_detrend`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.stft_detrend.html#scipy.signal.ShortTimeFFT.stft_detrend) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-stft-detrend-detr-constant) · [Forms](../../interfaces/variants.md#signal-shorttimefft-stft-detrend-detr-callback)
- [ ] <a id="signal-shorttimefft-t-5ebd936c"></a>[`scipy.signal.ShortTimeFFT.t`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.t.lower.html#scipy.signal.ShortTimeFFT.t)
- [ ] <a id="signal-shorttimefft-upper-border-begin"></a>[`scipy.signal.ShortTimeFFT.upper_border_begin`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.signal.ShortTimeFFT.upper_border_begin.html#scipy.signal.ShortTimeFFT.upper_border_begin)

<a id="section-special-methods"></a>

## Special methods

- [ ] <a id="signal-shorttimefft-class-getitem"></a>[`scipy.signal.ShortTimeFFT.__class_getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L429)
- [ ] <a id="signal-shorttimefft-init"></a>[`scipy.signal.ShortTimeFFT.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L431) [Options](../../interfaces/modes/signal.md#signal-shorttimefft-init-scale-to-magnitude)
