# `signal`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`signal/__init__.py`](#file-scipy-signal-__init__-py) · [`signal/_arraytools.py`](#file-scipy-signal-_arraytools-py) · [`signal/_correlate_nd.cc`](#file-scipy-signal-_correlate_nd-cc) · [`signal/_czt.py`](#file-scipy-signal-_czt-py) · [`signal/_delegators.py`](#file-scipy-signal-_delegators-py) · [`signal/_filter_design.py`](#file-scipy-signal-_filter_design-py)

[`signal/_fir_filter_design.py`](#file-scipy-signal-_fir_filter_design-py) · [`signal/_firfilter.cc`](#file-scipy-signal-_firfilter-cc) · [`signal/_lfilter.cc`](#file-scipy-signal-_lfilter-cc) · [`signal/_lti_conversion.py`](#file-scipy-signal-_lti_conversion-py) · [`signal/_ltisys.py`](#file-scipy-signal-_ltisys-py) · [`signal/_max_len_seq.py`](#file-scipy-signal-_max_len_seq-py)

[`signal/_max_len_seq_inner.py`](#file-scipy-signal-_max_len_seq_inner-py) · [`signal/_max_len_seq_inner.pyx`](#file-scipy-signal-_max_len_seq_inner-pyx) · [`signal/_medianfilter.cc`](#file-scipy-signal-_medianfilter-cc) · [`signal/_peak_finding.py`](#file-scipy-signal-_peak_finding-py) · [`signal/_peak_finding_utils.pyx`](#file-scipy-signal-_peak_finding_utils-pyx) · [`signal/_polyutils.py`](#file-scipy-signal-_polyutils-py)

[`signal/_savitzky_golay.py`](#file-scipy-signal-_savitzky_golay-py) · [`signal/_short_time_fft.py`](#file-scipy-signal-_short_time_fft-py) · [`signal/_signal_api.py`](#file-scipy-signal-_signal_api-py) · [`signal/_signaltools.py`](#file-scipy-signal-_signaltools-py) · [`signal/_sigtools.hh`](#file-scipy-signal-_sigtools-hh) · [`signal/_sigtoolsmodule.cc`](#file-scipy-signal-_sigtoolsmodule-cc)

[`signal/_sosfilt.pyx`](#file-scipy-signal-_sosfilt-pyx) · [`signal/_spectral_py.py`](#file-scipy-signal-_spectral_py-py) · [`signal/_spline.pyi`](#file-scipy-signal-_spline-pyi) · [`signal/_spline_filters.py`](#file-scipy-signal-_spline_filters-py) · [`signal/_splinemodule.cc`](#file-scipy-signal-_splinemodule-cc) · [`signal/_splinemodule.h`](#file-scipy-signal-_splinemodule-h)

[`signal/_support_alternative_backends.py`](#file-scipy-signal-_support_alternative_backends-py) · [`signal/_upfirdn.py`](#file-scipy-signal-_upfirdn-py) · [`signal/_upfirdn_apply.pyx`](#file-scipy-signal-_upfirdn_apply-pyx) · [`signal/_waveforms.py`](#file-scipy-signal-_waveforms-py) · [`signal/_wavelets.py`](#file-scipy-signal-_wavelets-py) · [`signal/_whittaker.py`](#file-scipy-signal-_whittaker-py)

[`signal/bsplines.py`](#file-scipy-signal-bsplines-py) · [`signal/filter_design.py`](#file-scipy-signal-filter_design-py) · [`signal/fir_filter_design.py`](#file-scipy-signal-fir_filter_design-py) · [`signal/lti_conversion.py`](#file-scipy-signal-lti_conversion-py) · [`signal/ltisys.py`](#file-scipy-signal-ltisys-py) · [`signal/signaltools.py`](#file-scipy-signal-signaltools-py)

[`signal/spectral.py`](#file-scipy-signal-spectral-py) · [`signal/spline.py`](#file-scipy-signal-spline-py) · [`signal/waveforms.py`](#file-scipy-signal-waveforms-py) · [`signal/wavelets.py`](#file-scipy-signal-wavelets-py)

<a id="file-scipy-signal-__init__-py"></a>

## [`scipy/signal/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-signal-_arraytools-py"></a>

## [`scipy/signal/_arraytools.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py)

- [ ] <a id="scipy-signal-_arraytools-py-l7-axis-slice"></a>[`axis_slice`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L7) · `function` · L7
- [ ] <a id="scipy-signal-_arraytools-py-l49-axis-reverse"></a>[`axis_reverse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L49) · `function` · L49
- [ ] <a id="scipy-signal-_arraytools-py-l57-odd-ext"></a>[`odd_ext`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L57) · `function` · L57
- [ ] <a id="scipy-signal-_arraytools-py-l110-even-ext"></a>[`even_ext`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L110) · `function` · L110
- [ ] <a id="scipy-signal-_arraytools-py-l160-const-ext"></a>[`const_ext`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L160) · `function` · L160
- [ ] <a id="scipy-signal-_arraytools-py-l215-zero-ext"></a>[`zero_ext`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L215) · `function` · L215
- [ ] <a id="scipy-signal-_arraytools-py-l250-validate-fs"></a>[`_validate_fs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_arraytools.py#L250) · `function` · L250

<a id="file-scipy-signal-_correlate_nd-cc"></a>

## [`scipy/signal/_correlate_nd.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_correlate_nd.cc)

- [ ] <a id="scipy-signal-_correlate_nd-cc-l21-scipy-signal-sigtools-correlatend"></a>[`scipy_signal__sigtools_correlateND`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_correlate_nd.cc#L21) · `cpp` · L21
- [ ] <a id="scipy-signal-_correlate_nd-cc-l110-imp-correlate-nd"></a>[`_imp_correlate_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_correlate_nd.cc#L110) · `cpp` · L110
- [ ] <a id="scipy-signal-_correlate_nd-cc-l145-imp-correlate-nd-cmplx"></a>[`_imp_correlate_nd_cmplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_correlate_nd.cc#L145) · `cpp` · L145
- [ ] <a id="scipy-signal-_correlate_nd-cc-l180-correlate-nd-imp"></a>[`_correlate_nd_imp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_correlate_nd.cc#L180) · `cpp` · L180

<a id="file-scipy-signal-_czt-py"></a>

## [`scipy/signal/_czt.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py)

- [ ] <a id="scipy-signal-_czt-py-l37-validate-sizes"></a>[`_validate_sizes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L37) · `function` · L37
- [ ] <a id="scipy-signal-_czt-py-l53-czt-points"></a>[`czt_points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L53) · `function` · L53
- [ ] <a id="scipy-signal-_czt-py-l115-czt"></a>[`CZT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L115) · `class` · L115
- [ ] <a id="scipy-signal-_czt-py-l213-czt-init"></a>[`CZT.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L213) · `method` · L213
- [ ] <a id="scipy-signal-_czt-py-l238-czt-call"></a>[`CZT.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L238) · `method` · L238
- [ ] <a id="scipy-signal-_czt-py-l268-czt-points"></a>[`CZT.points`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L268) · `method` · L268
- [ ] <a id="scipy-signal-_czt-py-l280-zoomfft"></a>[`ZoomFFT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L280) · `class` · L280
- [ ] <a id="scipy-signal-_czt-py-l364-zoomfft-init"></a>[`ZoomFFT.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L364) · `method` · L364
- [ ] <a id="scipy-signal-_czt-py-l399-czt"></a>[`czt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L399) · `function` · L399
- [ ] <a id="scipy-signal-_czt-py-l513-zoom-fft"></a>[`zoom_fft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_czt.py#L513) · `function` · L513

<a id="file-scipy-signal-_delegators-py"></a>

## [`scipy/signal/_delegators.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py)

- [ ] <a id="scipy-signal-_delegators-py-l34-skip-if-lti"></a>[`_skip_if_lti`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L34) · `function` · L34
- [ ] <a id="scipy-signal-_delegators-py-l46-skip-if-str-or-tuple"></a>[`_skip_if_str_or_tuple`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L46) · `function` · L46
- [ ] <a id="scipy-signal-_delegators-py-l55-skip-if-poly1d"></a>[`_skip_if_poly1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L55) · `function` · L55
- [ ] <a id="scipy-signal-_delegators-py-l61-abcd-normalize-signature"></a>[`abcd_normalize_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L61) · `function` · L61
- [ ] <a id="scipy-signal-_delegators-py-l64-argrelextrema-signature"></a>[`argrelextrema_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L64) · `function` · L64
- [ ] <a id="scipy-signal-_delegators-py-l71-band-stop-obj-signature"></a>[`band_stop_obj_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L71) · `function` · L71
- [ ] <a id="scipy-signal-_delegators-py-l75-bessel-signature"></a>[`bessel_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L75) · `function` · L75
- [ ] <a id="scipy-signal-_delegators-py-l81-cheby2-signature"></a>[`cheby2_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L81) · `function` · L81
- [ ] <a id="scipy-signal-_delegators-py-l85-cheby1-signature"></a>[`cheby1_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L85) · `function` · L85
- [ ] <a id="scipy-signal-_delegators-py-l89-ellip-signature"></a>[`ellip_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L89) · `function` · L89
- [ ] <a id="scipy-signal-_delegators-py-l94-besselap-signature"></a>[`besselap_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L94) · `function` · L94
- [ ] <a id="scipy-signal-_delegators-py-l98-buttap-signature"></a>[`buttap_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L98) · `function` · L98
- [ ] <a id="scipy-signal-_delegators-py-l102-cheb1ap-signature"></a>[`cheb1ap_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L102) · `function` · L102
- [ ] <a id="scipy-signal-_delegators-py-l106-cheb2ap-signature"></a>[`cheb2ap_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L106) · `function` · L106
- [ ] <a id="scipy-signal-_delegators-py-l109-ellipap-signature"></a>[`ellipap_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L109) · `function` · L109
- [ ] <a id="scipy-signal-_delegators-py-l112-correlation-lags-signature"></a>[`correlation_lags_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L112) · `function` · L112
- [ ] <a id="scipy-signal-_delegators-py-l116-czt-points-signature"></a>[`czt_points_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L116) · `function` · L116
- [ ] <a id="scipy-signal-_delegators-py-l120-gammatone-signature"></a>[`gammatone_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L120) · `function` · L120
- [ ] <a id="scipy-signal-_delegators-py-l126-iircomb-signature"></a>[`iircomb_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L126) · `function` · L126
- [ ] <a id="scipy-signal-_delegators-py-l132-iirnotch-signature"></a>[`iirnotch_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L132) · `function` · L132
- [ ] <a id="scipy-signal-_delegators-py-l138-savgol-coeffs-signature"></a>[`savgol_coeffs_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L138) · `function` · L138
- [ ] <a id="scipy-signal-_delegators-py-l146-unit-impulse-signature"></a>[`unit_impulse_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L146) · `function` · L146
- [ ] <a id="scipy-signal-_delegators-py-l151-buttord-signature"></a>[`buttord_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L151) · `function` · L151
- [ ] <a id="scipy-signal-_delegators-py-l160-kaiser-atten-signature"></a>[`kaiser_atten_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L160) · `function` · L160
- [ ] <a id="scipy-signal-_delegators-py-l163-kaiser-beta-signature"></a>[`kaiser_beta_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L163) · `function` · L163
- [ ] <a id="scipy-signal-_delegators-py-l166-kaiserord-signature"></a>[`kaiserord_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L166) · `function` · L166
- [ ] <a id="scipy-signal-_delegators-py-l169-get-window-signature"></a>[`get_window_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L169) · `function` · L169
- [ ] <a id="scipy-signal-_delegators-py-l174-bode-signature"></a>[`bode_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L174) · `function` · L174
- [ ] <a id="scipy-signal-_delegators-py-l180-freqresp-signature"></a>[`freqresp_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L180) · `function` · L180
- [ ] <a id="scipy-signal-_delegators-py-l186-impulse-signature"></a>[`impulse_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L186) · `function` · L186
- [ ] <a id="scipy-signal-_delegators-py-l190-dimpulse-signature"></a>[`dimpulse_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L190) · `function` · L190
- [ ] <a id="scipy-signal-_delegators-py-l194-lsim-signature"></a>[`lsim_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L194) · `function` · L194
- [ ] <a id="scipy-signal-_delegators-py-l198-dlsim-signature"></a>[`dlsim_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L198) · `function` · L198
- [ ] <a id="scipy-signal-_delegators-py-l202-step-signature"></a>[`step_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L202) · `function` · L202
- [ ] <a id="scipy-signal-_delegators-py-l205-dstep-signature"></a>[`dstep_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L205) · `function` · L205
- [ ] <a id="scipy-signal-_delegators-py-l209-cont2discrete-signature"></a>[`cont2discrete_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L209) · `function` · L209
- [ ] <a id="scipy-signal-_delegators-py-l213-bilinear-signature"></a>[`bilinear_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L213) · `function` · L213
- [ ] <a id="scipy-signal-_delegators-py-l217-bilinear-zpk-signature"></a>[`bilinear_zpk_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L217) · `function` · L217
- [ ] <a id="scipy-signal-_delegators-py-l221-chirp-signature"></a>[`chirp_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L221) · `function` · L221
- [ ] <a id="scipy-signal-_delegators-py-l226-choose-conv-method-signature"></a>[`choose_conv_method_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L226) · `function` · L226
- [ ] <a id="scipy-signal-_delegators-py-l231-convolve-signature"></a>[`convolve_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L231) · `function` · L231
- [ ] <a id="scipy-signal-_delegators-py-l242-coherence-signature"></a>[`coherence_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L242) · `function` · L242
- [ ] <a id="scipy-signal-_delegators-py-l246-csd-signature"></a>[`csd_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L246) · `function` · L246
- [ ] <a id="scipy-signal-_delegators-py-l250-periodogram-signature"></a>[`periodogram_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L250) · `function` · L250
- [ ] <a id="scipy-signal-_delegators-py-l254-welch-signature"></a>[`welch_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L254) · `function` · L254
- [ ] <a id="scipy-signal-_delegators-py-l258-spectrogram-signature"></a>[`spectrogram_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L258) · `function` · L258
- [ ] <a id="scipy-signal-_delegators-py-l262-stft-signature"></a>[`stft_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L262) · `function` · L262
- [ ] <a id="scipy-signal-_delegators-py-l266-istft-signature"></a>[`istft_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L266) · `function` · L266
- [ ] <a id="scipy-signal-_delegators-py-l270-resample-signature"></a>[`resample_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L270) · `function` · L270
- [ ] <a id="scipy-signal-_delegators-py-l274-resample-poly-signature"></a>[`resample_poly_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L274) · `function` · L274
- [ ] <a id="scipy-signal-_delegators-py-l278-check-cola-signature"></a>[`check_COLA_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L278) · `function` · L278
- [ ] <a id="scipy-signal-_delegators-py-l282-check-nola-signature"></a>[`check_NOLA_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L282) · `function` · L282
- [ ] <a id="scipy-signal-_delegators-py-l286-czt-signature"></a>[`czt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L286) · `function` · L286
- [ ] <a id="scipy-signal-_delegators-py-l293-deconvolve-signature"></a>[`deconvolve_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L293) · `function` · L293
- [ ] <a id="scipy-signal-_delegators-py-l297-detrend-signature"></a>[`detrend_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L297) · `function` · L297
- [ ] <a id="scipy-signal-_delegators-py-l304-filtfilt-signature"></a>[`filtfilt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L304) · `function` · L304
- [ ] <a id="scipy-signal-_delegators-py-l308-lfilter-signature"></a>[`lfilter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L308) · `function` · L308
- [ ] <a id="scipy-signal-_delegators-py-l312-envelope-signature"></a>[`envelope_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L312) · `function` · L312
- [ ] <a id="scipy-signal-_delegators-py-l316-find-peaks-signature"></a>[`find_peaks_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L316) · `function` · L316
- [ ] <a id="scipy-signal-_delegators-py-l325-find-peaks-cwt-signature"></a>[`find_peaks_cwt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L325) · `function` · L325
- [ ] <a id="scipy-signal-_delegators-py-l331-findfreqs-signature"></a>[`findfreqs_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L331) · `function` · L331
- [ ] <a id="scipy-signal-_delegators-py-l335-firls-signature"></a>[`firls_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L335) · `function` · L335
- [ ] <a id="scipy-signal-_delegators-py-l339-firwin-signature"></a>[`firwin_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L339) · `function` · L339
- [ ] <a id="scipy-signal-_delegators-py-l347-firwin2-signature"></a>[`firwin2_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L347) · `function` · L347
- [ ] <a id="scipy-signal-_delegators-py-l351-freqs-zpk-signature"></a>[`freqs_zpk_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L351) · `function` · L351
- [ ] <a id="scipy-signal-_delegators-py-l357-freqs-signature"></a>[`freqs_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L357) · `function` · L357
- [ ] <a id="scipy-signal-_delegators-py-l361-freqz-signature"></a>[`freqz_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L361) · `function` · L361
- [ ] <a id="scipy-signal-_delegators-py-l366-freqz-sos-signature"></a>[`freqz_sos_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L366) · `function` · L366
- [ ] <a id="scipy-signal-_delegators-py-l372-gausspulse-signature"></a>[`gausspulse_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L372) · `function` · L372
- [ ] <a id="scipy-signal-_delegators-py-l377-group-delay-signature"></a>[`group_delay_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L377) · `function` · L377
- [ ] <a id="scipy-signal-_delegators-py-l381-hilbert-signature"></a>[`hilbert_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L381) · `function` · L381
- [ ] <a id="scipy-signal-_delegators-py-l387-iirdesign-signature"></a>[`iirdesign_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L387) · `function` · L387
- [ ] <a id="scipy-signal-_delegators-py-l391-iirfilter-signature"></a>[`iirfilter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L391) · `function` · L391
- [ ] <a id="scipy-signal-_delegators-py-l395-invres-signature"></a>[`invres_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L395) · `function` · L395
- [ ] <a id="scipy-signal-_delegators-py-l402-lfilter-zi-signature"></a>[`lfilter_zi_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L402) · `function` · L402
- [ ] <a id="scipy-signal-_delegators-py-l405-sosfilt-zi-signature"></a>[`sosfilt_zi_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L405) · `function` · L405
- [ ] <a id="scipy-signal-_delegators-py-l409-remez-signature"></a>[`remez_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L409) · `function` · L409
- [ ] <a id="scipy-signal-_delegators-py-l413-lfiltic-signature"></a>[`lfiltic_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L413) · `function` · L413
- [ ] <a id="scipy-signal-_delegators-py-l417-lombscargle-signature"></a>[`lombscargle_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L417) · `function` · L417
- [ ] <a id="scipy-signal-_delegators-py-l424-lp2bp-signature"></a>[`lp2bp_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L424) · `function` · L424
- [ ] <a id="scipy-signal-_delegators-py-l439-lp2bp-zpk-signature"></a>[`lp2bp_zpk_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L439) · `function` · L439
- [ ] <a id="scipy-signal-_delegators-py-l447-zpk2sos-signature"></a>[`zpk2sos_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L447) · `function` · L447
- [ ] <a id="scipy-signal-_delegators-py-l454-max-len-seq-signature"></a>[`max_len_seq_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L454) · `function` · L454
- [ ] <a id="scipy-signal-_delegators-py-l458-medfilt-signature"></a>[`medfilt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L458) · `function` · L458
- [ ] <a id="scipy-signal-_delegators-py-l462-medfilt2d-signature"></a>[`medfilt2d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L462) · `function` · L462
- [ ] <a id="scipy-signal-_delegators-py-l466-minimum-phase-signature"></a>[`minimum_phase_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L466) · `function` · L466
- [ ] <a id="scipy-signal-_delegators-py-l470-order-filter-signature"></a>[`order_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L470) · `function` · L470
- [ ] <a id="scipy-signal-_delegators-py-l474-peak-prominences-signature"></a>[`peak_prominences_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L474) · `function` · L474
- [ ] <a id="scipy-signal-_delegators-py-l481-place-poles-signature"></a>[`place_poles_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L481) · `function` · L481
- [ ] <a id="scipy-signal-_delegators-py-l485-savgol-filter-signature"></a>[`savgol_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L485) · `function` · L485
- [ ] <a id="scipy-signal-_delegators-py-l489-sawtooth-signature"></a>[`sawtooth_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L489) · `function` · L489
- [ ] <a id="scipy-signal-_delegators-py-l493-sepfir2d-signature"></a>[`sepfir2d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L493) · `function` · L493
- [ ] <a id="scipy-signal-_delegators-py-l497-sos2tf-signature"></a>[`sos2tf_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L497) · `function` · L497
- [ ] <a id="scipy-signal-_delegators-py-l504-sosfilt-signature"></a>[`sosfilt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L504) · `function` · L504
- [ ] <a id="scipy-signal-_delegators-py-l508-sosfiltfilt-signature"></a>[`sosfiltfilt_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L508) · `function` · L508
- [ ] <a id="scipy-signal-_delegators-py-l512-spline-filter-signature"></a>[`spline_filter_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L512) · `function` · L512
- [ ] <a id="scipy-signal-_delegators-py-l516-square-signature"></a>[`square_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L516) · `function` · L516
- [ ] <a id="scipy-signal-_delegators-py-l520-ss2tf-signature"></a>[`ss2tf_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L520) · `function` · L520
- [ ] <a id="scipy-signal-_delegators-py-l526-sweep-poly-signature"></a>[`sweep_poly_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L526) · `function` · L526
- [ ] <a id="scipy-signal-_delegators-py-l530-symiirorder1-signature"></a>[`symiirorder1_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L530) · `function` · L530
- [ ] <a id="scipy-signal-_delegators-py-l534-symiirorder2-signature"></a>[`symiirorder2_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L534) · `function` · L534
- [ ] <a id="scipy-signal-_delegators-py-l538-cspline1d-signature"></a>[`cspline1d_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L538) · `function` · L538
- [ ] <a id="scipy-signal-_delegators-py-l546-cspline1d-eval-signature"></a>[`cspline1d_eval_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L546) · `function` · L546
- [ ] <a id="scipy-signal-_delegators-py-l552-tf2ss-signature"></a>[`tf2ss_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L552) · `function` · L552
- [ ] <a id="scipy-signal-_delegators-py-l556-unique-roots-signature"></a>[`unique_roots_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L556) · `function` · L556
- [ ] <a id="scipy-signal-_delegators-py-l560-upfirdn-signature"></a>[`upfirdn_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L560) · `function` · L560
- [ ] <a id="scipy-signal-_delegators-py-l564-vectorstrength-signature"></a>[`vectorstrength_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L564) · `function` · L564
- [ ] <a id="scipy-signal-_delegators-py-l568-wiener-signature"></a>[`wiener_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L568) · `function` · L568
- [ ] <a id="scipy-signal-_delegators-py-l572-zoom-fft-signature"></a>[`zoom_fft_signature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_delegators.py#L572) · `function` · L572

<a id="file-scipy-signal-_filter_design-py"></a>

## [`scipy/signal/_filter_design.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py)

- [ ] <a id="scipy-signal-_filter_design-py-l40-badcoefficients"></a>[`BadCoefficients`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L40) · `class` · L40
- [ ] <a id="scipy-signal-_filter_design-py-l48-is-int-type"></a>[`_is_int_type`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L48) · `function` · L48
- [ ] <a id="scipy-signal-_filter_design-py-l65-real-dtype-for-complex"></a>[`_real_dtype_for_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L65) · `function` · L65
- [ ] <a id="scipy-signal-_filter_design-py-l77-logspace"></a>[`_logspace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L77) · `function` · L77
- [ ] <a id="scipy-signal-_filter_design-py-l101-findfreqs"></a>[`findfreqs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L101) · `function` · L101
- [ ] <a id="scipy-signal-_filter_design-py-l175-freqs"></a>[`freqs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L175) · `function` · L175
- [ ] <a id="scipy-signal-_filter_design-py-l254-freqs-zpk"></a>[`freqs_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L254) · `function` · L254
- [ ] <a id="scipy-signal-_filter_design-py-l339-freqz"></a>[`freqz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L339) · `function` · L339
- [ ] <a id="scipy-signal-_filter_design-py-l577-freqz-zpk"></a>[`freqz_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L577) · `function` · L577
- [ ] <a id="scipy-signal-_filter_design-py-l696-group-delay"></a>[`group_delay`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L696) · `function` · L696
- [ ] <a id="scipy-signal-_filter_design-py-l824-validate-sos"></a>[`_validate_sos`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L824) · `function` · L824
- [ ] <a id="scipy-signal-_filter_design-py-l841-freqz-sos"></a>[`freqz_sos`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L841) · `function` · L841
- [ ] <a id="scipy-signal-_filter_design-py-l970-sosfreqz"></a>[`sosfreqz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L970) · `function` · L970
- [ ] <a id="scipy-signal-_filter_design-py-l984-cplxreal"></a>[`_cplxreal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L984) · `function` · L984
- [ ] <a id="scipy-signal-_filter_design-py-l1089-cplxpair"></a>[`_cplxpair`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1089) · `function` · L1089
- [ ] <a id="scipy-signal-_filter_design-py-l1158-tf2zpk"></a>[`tf2zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1158) · `function` · L1158
- [ ] <a id="scipy-signal-_filter_design-py-l1245-zpk2tf"></a>[`zpk2tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1245) · `function` · L1245
- [ ] <a id="scipy-signal-_filter_design-py-l1315-tf2sos"></a>[`tf2sos`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1315) · `function` · L1315
- [ ] <a id="scipy-signal-_filter_design-py-l1372-sos2tf"></a>[`sos2tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1372) · `function` · L1372
- [ ] <a id="scipy-signal-_filter_design-py-l1423-sos2zpk"></a>[`sos2zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1423) · `function` · L1423
- [ ] <a id="scipy-signal-_filter_design-py-l1465-nearest-real-complex-idx"></a>[`_nearest_real_complex_idx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1465) · `function` · L1465
- [ ] <a id="scipy-signal-_filter_design-py-l1478-single-zpksos"></a>[`_single_zpksos`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1478) · `function` · L1478
- [ ] <a id="scipy-signal-_filter_design-py-l1487-zpk2sos"></a>[`zpk2sos`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1487) · `function` · L1487
- [ ] <a id="scipy-signal-_filter_design-py-l1716-zpk2sos-idx-worst"></a>[`zpk2sos.idx_worst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1716) · `nested` · L1716
- [ ] <a id="scipy-signal-_filter_design-py-l1720-zpk2sos-idx-worst"></a>[`zpk2sos.idx_worst`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1720) · `nested` · L1720
- [ ] <a id="scipy-signal-_filter_design-py-l1801-align-nums"></a>[`_align_nums`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1801) · `function` · L1801
- [ ] <a id="scipy-signal-_filter_design-py-l1847-normalize"></a>[`normalize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1847) · `function` · L1847
- [ ] <a id="scipy-signal-_filter_design-py-l1955-lp2lp"></a>[`lp2lp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L1955) · `function` · L1955
- [ ] <a id="scipy-signal-_filter_design-py-l2032-resize"></a>[`_resize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2032) · `function` · L2032
- [ ] <a id="scipy-signal-_filter_design-py-l2054-lp2hp"></a>[`lp2hp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2054) · `function` · L2054
- [ ] <a id="scipy-signal-_filter_design-py-l2143-lp2bp"></a>[`lp2bp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2143) · `function` · L2143
- [ ] <a id="scipy-signal-_filter_design-py-l2236-lp2bs"></a>[`lp2bs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2236) · `function` · L2236
- [ ] <a id="scipy-signal-_filter_design-py-l2330-bilinear"></a>[`bilinear`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2330) · `function` · L2330
- [ ] <a id="scipy-signal-_filter_design-py-l2475-validate-gpass-gstop"></a>[`_validate_gpass_gstop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2475) · `function` · L2475
- [ ] <a id="scipy-signal-_filter_design-py-l2485-iirdesign"></a>[`iirdesign`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2485) · `function` · L2485
- [ ] <a id="scipy-signal-_filter_design-py-l2664-iirfilter"></a>[`iirfilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2664) · `function` · L2664
- [ ] <a id="scipy-signal-_filter_design-py-l2914-relative-degree"></a>[`_relative_degree`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2914) · `function` · L2914
- [ ] <a id="scipy-signal-_filter_design-py-l2926-bilinear-zpk"></a>[`bilinear_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L2926) · `function` · L2926
- [ ] <a id="scipy-signal-_filter_design-py-l3013-lp2lp-zpk"></a>[`lp2lp_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3013) · `function` · L3013
- [ ] <a id="scipy-signal-_filter_design-py-l3089-lp2hp-zpk"></a>[`lp2hp_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3089) · `function` · L3089
- [ ] <a id="scipy-signal-_filter_design-py-l3174-lp2bp-zpk"></a>[`lp2bp_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3174) · `function` · L3174
- [ ] <a id="scipy-signal-_filter_design-py-l3275-lp2bs-zpk"></a>[`lp2bs_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3275) · `function` · L3275
- [ ] <a id="scipy-signal-_filter_design-py-l3376-butter"></a>[`butter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3376) · `function` · L3376
- [ ] <a id="scipy-signal-_filter_design-py-l3506-cheby1"></a>[`cheby1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3506) · `function` · L3506
- [ ] <a id="scipy-signal-_filter_design-py-l3628-cheby2"></a>[`cheby2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3628) · `function` · L3628
- [ ] <a id="scipy-signal-_filter_design-py-l3744-ellip"></a>[`ellip`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3744) · `function` · L3744
- [ ] <a id="scipy-signal-_filter_design-py-l3873-bessel"></a>[`bessel`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L3873) · `function` · L3873
- [ ] <a id="scipy-signal-_filter_design-py-l4040-maxflat"></a>[`maxflat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4040) · `function` · L4040
- [ ] <a id="scipy-signal-_filter_design-py-l4044-yulewalk"></a>[`yulewalk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4044) · `function` · L4044
- [ ] <a id="scipy-signal-_filter_design-py-l4048-band-stop-obj"></a>[`band_stop_obj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4048) · `function` · L4048
- [ ] <a id="scipy-signal-_filter_design-py-l4131-pre-warp"></a>[`_pre_warp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4131) · `function` · L4131
- [ ] <a id="scipy-signal-_filter_design-py-l4141-validate-wp-ws"></a>[`_validate_wp_ws`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4141) · `function` · L4141
- [ ] <a id="scipy-signal-_filter_design-py-l4159-find-nat-freq"></a>[`_find_nat_freq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4159) · `function` · L4159
- [ ] <a id="scipy-signal-_filter_design-py-l4189-postprocess-wn"></a>[`_postprocess_wn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4189) · `function` · L4189
- [ ] <a id="scipy-signal-_filter_design-py-l4198-buttord"></a>[`buttord`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4198) · `function` · L4198
- [ ] <a id="scipy-signal-_filter_design-py-l4331-cheb1ord"></a>[`cheb1ord`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4331) · `function` · L4331
- [ ] <a id="scipy-signal-_filter_design-py-l4427-cheb2ord"></a>[`cheb2ord`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4427) · `function` · L4427
- [ ] <a id="scipy-signal-_filter_design-py-l4550-pow10m1"></a>[`_pow10m1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4550) · `function` · L4550
- [ ] <a id="scipy-signal-_filter_design-py-l4555-ellipord"></a>[`ellipord`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4555) · `function` · L4555
- [ ] <a id="scipy-signal-_filter_design-py-l4652-buttap"></a>[`buttap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4652) · `function` · L4652
- [ ] <a id="scipy-signal-_filter_design-py-l4689-cheb1ap"></a>[`cheb1ap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4689) · `function` · L4689
- [ ] <a id="scipy-signal-_filter_design-py-l4749-cheb2ap"></a>[`cheb2ap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4749) · `function` · L4749
- [ ] <a id="scipy-signal-_filter_design-py-l4823-ellipdeg"></a>[`_ellipdeg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4823) · `function` · L4823
- [ ] <a id="scipy-signal-_filter_design-py-l4858-arc-jac-sn"></a>[`_arc_jac_sn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4858) · `function` · L4858
- [ ] <a id="scipy-signal-_filter_design-py-l4881-arc-jac-sn-complement"></a>[`_arc_jac_sn._complement`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4881) · `nested` · L4881
- [ ] <a id="scipy-signal-_filter_design-py-l4919-arc-jac-sc1"></a>[`_arc_jac_sc1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4919) · `function` · L4919
- [ ] <a id="scipy-signal-_filter_design-py-l4945-ellipap"></a>[`ellipap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L4945) · `function` · L4945
- [ ] <a id="scipy-signal-_filter_design-py-l5059-falling-factorial"></a>[`_falling_factorial`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5059) · `function` · L5059
- [ ] <a id="scipy-signal-_filter_design-py-l5083-bessel-poly"></a>[`_bessel_poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5083) · `function` · L5083
- [ ] <a id="scipy-signal-_filter_design-py-l5130-campos-zeros"></a>[`_campos_zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5130) · `function` · L5130
- [ ] <a id="scipy-signal-_filter_design-py-l5155-aberth"></a>[`_aberth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5155) · `function` · L5155
- [ ] <a id="scipy-signal-_filter_design-py-l5194-bessel-zeros"></a>[`_bessel_zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5194) · `function` · L5194
- [ ] <a id="scipy-signal-_filter_design-py-l5207-bessel-zeros-f"></a>[`_bessel_zeros.f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5207) · `nested` · L5207
- [ ] <a id="scipy-signal-_filter_design-py-l5211-bessel-zeros-fp"></a>[`_bessel_zeros.fp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5211) · `nested` · L5211
- [ ] <a id="scipy-signal-_filter_design-py-l5233-norm-factor"></a>[`_norm_factor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5233) · `function` · L5233
- [ ] <a id="scipy-signal-_filter_design-py-l5246-norm-factor-g"></a>[`_norm_factor.G`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5246) · `nested` · L5246
- [ ] <a id="scipy-signal-_filter_design-py-l5252-norm-factor-cutoff"></a>[`_norm_factor.cutoff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5252) · `nested` · L5252
- [ ] <a id="scipy-signal-_filter_design-py-l5261-besselap"></a>[`besselap`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5261) · `function` · L5261
- [ ] <a id="scipy-signal-_filter_design-py-l5379-iirnotch"></a>[`iirnotch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5379) · `function` · L5379
- [ ] <a id="scipy-signal-_filter_design-py-l5462-iirpeak"></a>[`iirpeak`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5462) · `function` · L5462
- [ ] <a id="scipy-signal-_filter_design-py-l5545-design-notch-peak-filter"></a>[`_design_notch_peak_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5545) · `function` · L5545
- [ ] <a id="scipy-signal-_filter_design-py-l5622-iircomb"></a>[`iircomb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5622) · `function` · L5622
- [ ] <a id="scipy-signal-_filter_design-py-l5830-hz-to-erb"></a>[`_hz_to_erb`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5830) · `function` · L5830
- [ ] <a id="scipy-signal-_filter_design-py-l5841-gammatone"></a>[`gammatone`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_filter_design.py#L5841) · `function` · L5841

<a id="file-scipy-signal-_fir_filter_design-py"></a>

## [`scipy/signal/_fir_filter_design.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py)

- [ ] <a id="scipy-signal-_fir_filter_design-py-l38-kaiser-beta"></a>[`kaiser_beta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L38) · `function` · L38
- [ ] <a id="scipy-signal-_fir_filter_design-py-l76-kaiser-atten"></a>[`kaiser_atten`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L76) · `function` · L76
- [ ] <a id="scipy-signal-_fir_filter_design-py-l119-kaiserord"></a>[`kaiserord`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L119) · `function` · L119
- [ ] <a id="scipy-signal-_fir_filter_design-py-l253-firwin"></a>[`firwin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L253) · `function` · L253
- [ ] <a id="scipy-signal-_fir_filter_design-py-l577-firwin2"></a>[`firwin2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L577) · `function` · L577
- [ ] <a id="scipy-signal-_fir_filter_design-py-l780-remez"></a>[`remez`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L780) · `function` · L780
- [ ] <a id="scipy-signal-_fir_filter_design-py-l955-firls"></a>[`firls`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L955) · `function` · L955
- [ ] <a id="scipy-signal-_fir_filter_design-py-l1175-dhtm"></a>[`_dhtm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L1175) · `function` · L1175
- [ ] <a id="scipy-signal-_fir_filter_design-py-l1197-minimum-phase"></a>[`minimum_phase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L1197) · `function` · L1197
- [ ] <a id="scipy-signal-_fir_filter_design-py-l1410-firwin-2d"></a>[`firwin_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_fir_filter_design.py#L1410) · `function` · L1410

<a id="file-scipy-signal-_firfilter-cc"></a>

## [`scipy/signal/_firfilter.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc)

- [ ] <a id="scipy-signal-_firfilter-cc-l29-make-onemultadd"></a>[`MAKE_ONEMULTADD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L29) · `macro` · L29
- [ ] <a id="scipy-signal-_firfilter-cc-l50-ubyte-onemultadd"></a>[`UBYTE_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L50) · `compiled` · L50
- [ ] <a id="scipy-signal-_firfilter-cc-l51-ushort-onemultadd"></a>[`USHORT_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L51) · `compiled` · L51
- [ ] <a id="scipy-signal-_firfilter-cc-l52-uint-onemultadd"></a>[`UINT_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L52) · `compiled` · L52
- [ ] <a id="scipy-signal-_firfilter-cc-l53-ulong-onemultadd"></a>[`ULONG_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L53) · `compiled` · L53
- [ ] <a id="scipy-signal-_firfilter-cc-l54-ulonglong-onemultadd"></a>[`ULONGLONG_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L54) · `compiled` · L54
- [ ] <a id="scipy-signal-_firfilter-cc-l56-byte-onemultadd"></a>[`BYTE_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L56) · `compiled` · L56
- [ ] <a id="scipy-signal-_firfilter-cc-l57-short-onemultadd"></a>[`SHORT_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L57) · `compiled` · L57
- [ ] <a id="scipy-signal-_firfilter-cc-l58-int-onemultadd"></a>[`INT_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L58) · `compiled` · L58
- [ ] <a id="scipy-signal-_firfilter-cc-l59-long-onemultadd"></a>[`LONG_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L59) · `compiled` · L59
- [ ] <a id="scipy-signal-_firfilter-cc-l60-longlong-onemultadd"></a>[`LONGLONG_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L60) · `compiled` · L60
- [ ] <a id="scipy-signal-_firfilter-cc-l62-float-onemultadd"></a>[`FLOAT_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L62) · `compiled` · L62
- [ ] <a id="scipy-signal-_firfilter-cc-l63-double-onemultadd"></a>[`DOUBLE_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L63) · `compiled` · L63
- [ ] <a id="scipy-signal-_firfilter-cc-l64-longdouble-onemultadd"></a>[`LONGDOUBLE_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L64) · `compiled` · L64
- [ ] <a id="scipy-signal-_firfilter-cc-l67-cfloat-onemultadd"></a>[`CFLOAT_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L67) · `compiled` · L67
- [ ] <a id="scipy-signal-_firfilter-cc-l68-cdouble-onemultadd"></a>[`CDOUBLE_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L68) · `compiled` · L68
- [ ] <a id="scipy-signal-_firfilter-cc-l69-clongdouble-onemultadd"></a>[`CLONGDOUBLE_onemultadd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L69) · `compiled` · L69
- [ ] <a id="scipy-signal-_firfilter-cc-l71-make-c-onemultadd"></a>[`MAKE_C_ONEMULTADD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L71) · `macro` · L71
- [ ] <a id="scipy-signal-_firfilter-cc-l79-make-c-onemultadd2"></a>[`MAKE_C_ONEMULTADD2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L79) · `macro` · L79
- [ ] <a id="scipy-signal-_firfilter-cc-l131-reflect-symm-index"></a>[`reflect_symm_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L131) · `cpp` · L131
- [ ] <a id="scipy-signal-_firfilter-cc-l152-circular-wrap-index"></a>[`circular_wrap_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L152) · `cpp` · L152
- [ ] <a id="scipy-signal-_firfilter-cc-l166-pylab-convolve-2d"></a>[`pylab_convolve_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_firfilter.cc#L166) · `cpp` · L166

<a id="file-scipy-signal-_lfilter-cc"></a>

## [`scipy/signal/_lfilter.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc)

- [ ] <a id="scipy-signal-_lfilter-cc-l29-scipy-signal-sigtools-linear-filter-module-init"></a>[`scipy_signal__sigtools_linear_filter_module_init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L29) · `cpp` · L29
- [ ] <a id="scipy-signal-_lfilter-cc-l50-convert-shape-to-errmsg"></a>[`convert_shape_to_errmsg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L50) · `cpp` · L50
- [ ] <a id="scipy-signal-_lfilter-cc-l118-scipy-signal-sigtools-linear-filter"></a>[`scipy_signal__sigtools_linear_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L118) · `cpp` · L118
- [ ] <a id="scipy-signal-_lfilter-cc-l326-zfill"></a>[`zfill`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L326) · `cpp` · L326
- [ ] <a id="scipy-signal-_lfilter-cc-l364-rawfilter"></a>[`RawFilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L364) · `cpp` · L364
- [ ] <a id="scipy-signal-_lfilter-cc-l530-filt"></a>[`filt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L530) · `cpp` · L530
- [ ] <a id="scipy-signal-_lfilter-cc-l584-cmplx-filt"></a>[`cmplx_filt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lfilter.cc#L584) · `cpp` · L584

<a id="file-scipy-signal-_lti_conversion-py"></a>

## [`scipy/signal/_lti_conversion.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py)

- [ ] <a id="scipy-signal-_lti_conversion-py-l21-tf2ss"></a>[`tf2ss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L21) · `function` · L21
- [ ] <a id="scipy-signal-_lti_conversion-py-l118-abcd-normalize"></a>[`abcd_normalize`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L118) · `function` · L118
- [ ] <a id="scipy-signal-_lti_conversion-py-l233-ss2tf"></a>[`ss2tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L233) · `function` · L233
- [ ] <a id="scipy-signal-_lti_conversion-py-l334-zpk2ss"></a>[`zpk2ss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L334) · `function` · L334
- [ ] <a id="scipy-signal-_lti_conversion-py-l354-ss2zpk"></a>[`ss2zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L354) · `function` · L354
- [ ] <a id="scipy-signal-_lti_conversion-py-l384-cont2discrete"></a>[`cont2discrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_lti_conversion.py#L384) · `function` · L384

<a id="file-scipy-signal-_ltisys-py"></a>

## [`scipy/signal/_ltisys.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py)

- [ ] <a id="scipy-signal-_ltisys-py-l47-lineartimeinvariant"></a>[`LinearTimeInvariant`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L47) · `class` · L47
- [ ] <a id="scipy-signal-_ltisys-py-l51-lineartimeinvariant-new"></a>[`LinearTimeInvariant.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L51) · `method` · L51
- [ ] <a id="scipy-signal-_ltisys-py-l59-lineartimeinvariant-init"></a>[`LinearTimeInvariant.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L59) · `method` · L59
- [ ] <a id="scipy-signal-_ltisys-py-l72-lineartimeinvariant-dt"></a>[`LinearTimeInvariant.dt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L72) · `method` · L72
- [ ] <a id="scipy-signal-_ltisys-py-l77-lineartimeinvariant-dt-dict"></a>[`LinearTimeInvariant._dt_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L77) · `method` · L77
- [ ] <a id="scipy-signal-_ltisys-py-l84-lineartimeinvariant-zeros"></a>[`LinearTimeInvariant.zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L84) · `method` · L84
- [ ] <a id="scipy-signal-_ltisys-py-l89-lineartimeinvariant-poles"></a>[`LinearTimeInvariant.poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L89) · `method` · L89
- [ ] <a id="scipy-signal-_ltisys-py-l93-lineartimeinvariant-as-ss"></a>[`LinearTimeInvariant._as_ss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L93) · `method` · L93
- [ ] <a id="scipy-signal-_ltisys-py-l107-lineartimeinvariant-as-zpk"></a>[`LinearTimeInvariant._as_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L107) · `method` · L107
- [ ] <a id="scipy-signal-_ltisys-py-l121-lineartimeinvariant-as-tf"></a>[`LinearTimeInvariant._as_tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L121) · `method` · L121
- [ ] <a id="scipy-signal-_ltisys-py-l136-lti"></a>[`lti`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L136) · `class` · L136
- [ ] <a id="scipy-signal-_ltisys-py-l208-lti-new"></a>[`lti.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L208) · `method` · L208
- [ ] <a id="scipy-signal-_ltisys-py-l227-lti-init"></a>[`lti.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L227) · `method` · L227
- [ ] <a id="scipy-signal-_ltisys-py-l235-lti-impulse"></a>[`lti.impulse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L235) · `method` · L235
- [ ] <a id="scipy-signal-_ltisys-py-l262-lti-step"></a>[`lti.step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L262) · `method` · L262
- [ ] <a id="scipy-signal-_ltisys-py-l288-lti-output"></a>[`lti.output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L288) · `method` · L288
- [ ] <a id="scipy-signal-_ltisys-py-l320-lti-bode"></a>[`lti.bode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L320) · `method` · L320
- [ ] <a id="scipy-signal-_ltisys-py-l366-lti-freqresp"></a>[`lti.freqresp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L366) · `method` · L366
- [ ] <a id="scipy-signal-_ltisys-py-l395-lti-to-discrete"></a>[`lti.to_discrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L395) · `method` · L395
- [ ] <a id="scipy-signal-_ltisys-py-l430-dlti"></a>[`dlti`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L430) · `class` · L430
- [ ] <a id="scipy-signal-_ltisys-py-l519-dlti-new"></a>[`dlti.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L519) · `method` · L519
- [ ] <a id="scipy-signal-_ltisys-py-l538-dlti-init"></a>[`dlti.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L538) · `method` · L538
- [ ] <a id="scipy-signal-_ltisys-py-l550-dlti-dt"></a>[`dlti.dt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L550) · `method` · L550
- [ ] <a id="scipy-signal-_ltisys-py-l555-dlti-dt"></a>[`dlti.dt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L555) · `method` · L555
- [ ] <a id="scipy-signal-_ltisys-py-l558-dlti-impulse"></a>[`dlti.impulse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L558) · `method` · L558
- [ ] <a id="scipy-signal-_ltisys-py-l585-dlti-step"></a>[`dlti.step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L585) · `method` · L585
- [ ] <a id="scipy-signal-_ltisys-py-l612-dlti-output"></a>[`dlti.output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L612) · `method` · L612
- [ ] <a id="scipy-signal-_ltisys-py-l645-dlti-bode"></a>[`dlti.bode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L645) · `method` · L645
- [ ] <a id="scipy-signal-_ltisys-py-l700-dlti-freqresp"></a>[`dlti.freqresp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L700) · `method` · L700
- [ ] <a id="scipy-signal-_ltisys-py-l733-transferfunction"></a>[`TransferFunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L733) · `class` · L733
- [ ] <a id="scipy-signal-_ltisys-py-l809-transferfunction-new"></a>[`TransferFunction.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L809) · `method` · L809
- [ ] <a id="scipy-signal-_ltisys-py-l826-transferfunction-init"></a>[`TransferFunction.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L826) · `method` · L826
- [ ] <a id="scipy-signal-_ltisys-py-l840-transferfunction-repr"></a>[`TransferFunction.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L840) · `method` · L840
- [ ] <a id="scipy-signal-_ltisys-py-l850-transferfunction-num"></a>[`TransferFunction.num`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L850) · `method` · L850
- [ ] <a id="scipy-signal-_ltisys-py-l855-transferfunction-num"></a>[`TransferFunction.num`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L855) · `method` · L855
- [ ] <a id="scipy-signal-_ltisys-py-l866-transferfunction-den"></a>[`TransferFunction.den`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L866) · `method` · L866
- [ ] <a id="scipy-signal-_ltisys-py-l871-transferfunction-den"></a>[`TransferFunction.den`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L871) · `method` · L871
- [ ] <a id="scipy-signal-_ltisys-py-l874-transferfunction-copy"></a>[`TransferFunction._copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L874) · `method` · L874
- [ ] <a id="scipy-signal-_ltisys-py-l887-transferfunction-to-tf"></a>[`TransferFunction.to_tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L887) · `method` · L887
- [ ] <a id="scipy-signal-_ltisys-py-l899-transferfunction-to-zpk"></a>[`TransferFunction.to_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L899) · `method` · L899
- [ ] <a id="scipy-signal-_ltisys-py-l912-transferfunction-to-ss"></a>[`TransferFunction.to_ss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L912) · `method` · L912
- [ ] <a id="scipy-signal-_ltisys-py-l926-transferfunction-z-to-zinv"></a>[`TransferFunction._z_to_zinv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L926) · `method` · L926
- [ ] <a id="scipy-signal-_ltisys-py-l951-transferfunction-zinv-to-z"></a>[`TransferFunction._zinv_to_z`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L951) · `method` · L951
- [ ] <a id="scipy-signal-_ltisys-py-l976-transferfunctioncontinuous"></a>[`TransferFunctionContinuous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L976) · `class` · L976
- [ ] <a id="scipy-signal-_ltisys-py-l1035-transferfunctioncontinuous-to-discrete"></a>[`TransferFunctionContinuous.to_discrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1035) · `method` · L1035
- [ ] <a id="scipy-signal-_ltisys-py-l1073-transferfunctiondiscrete"></a>[`TransferFunctionDiscrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1073) · `class` · L1073
- [ ] <a id="scipy-signal-_ltisys-py-l1137-zerospolesgain"></a>[`ZerosPolesGain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1137) · `class` · L1137
- [ ] <a id="scipy-signal-_ltisys-py-l1206-zerospolesgain-new"></a>[`ZerosPolesGain.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1206) · `method` · L1206
- [ ] <a id="scipy-signal-_ltisys-py-l1225-zerospolesgain-init"></a>[`ZerosPolesGain.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1225) · `method` · L1225
- [ ] <a id="scipy-signal-_ltisys-py-l1239-zerospolesgain-repr"></a>[`ZerosPolesGain.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1239) · `method` · L1239
- [ ] <a id="scipy-signal-_ltisys-py-l1250-zerospolesgain-zeros"></a>[`ZerosPolesGain.zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1250) · `method` · L1250
- [ ] <a id="scipy-signal-_ltisys-py-l1255-zerospolesgain-zeros"></a>[`ZerosPolesGain.zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1255) · `method` · L1255
- [ ] <a id="scipy-signal-_ltisys-py-l1266-zerospolesgain-poles"></a>[`ZerosPolesGain.poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1266) · `method` · L1266
- [ ] <a id="scipy-signal-_ltisys-py-l1271-zerospolesgain-poles"></a>[`ZerosPolesGain.poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1271) · `method` · L1271
- [ ] <a id="scipy-signal-_ltisys-py-l1275-zerospolesgain-gain"></a>[`ZerosPolesGain.gain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1275) · `method` · L1275
- [ ] <a id="scipy-signal-_ltisys-py-l1280-zerospolesgain-gain"></a>[`ZerosPolesGain.gain`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1280) · `method` · L1280
- [ ] <a id="scipy-signal-_ltisys-py-l1283-zerospolesgain-copy"></a>[`ZerosPolesGain._copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1283) · `method` · L1283
- [ ] <a id="scipy-signal-_ltisys-py-l1297-zerospolesgain-to-tf"></a>[`ZerosPolesGain.to_tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1297) · `method` · L1297
- [ ] <a id="scipy-signal-_ltisys-py-l1310-zerospolesgain-to-zpk"></a>[`ZerosPolesGain.to_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1310) · `method` · L1310
- [ ] <a id="scipy-signal-_ltisys-py-l1322-zerospolesgain-to-ss"></a>[`ZerosPolesGain.to_ss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1322) · `method` · L1322
- [ ] <a id="scipy-signal-_ltisys-py-l1336-zerospolesgaincontinuous"></a>[`ZerosPolesGainContinuous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1336) · `class` · L1336
- [ ] <a id="scipy-signal-_ltisys-py-l1387-zerospolesgaincontinuous-to-discrete"></a>[`ZerosPolesGainContinuous.to_discrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1387) · `method` · L1387
- [ ] <a id="scipy-signal-_ltisys-py-l1426-zerospolesgaindiscrete"></a>[`ZerosPolesGainDiscrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1426) · `class` · L1426
- [ ] <a id="scipy-signal-_ltisys-py-l1495-statespace"></a>[`StateSpace`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1495) · `class` · L1495
- [ ] <a id="scipy-signal-_ltisys-py-l1596-statespace-new"></a>[`StateSpace.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1596) · `method` · L1596
- [ ] <a id="scipy-signal-_ltisys-py-l1614-statespace-init"></a>[`StateSpace.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1614) · `method` · L1614
- [ ] <a id="scipy-signal-_ltisys-py-l1631-statespace-repr"></a>[`StateSpace.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1631) · `method` · L1631
- [ ] <a id="scipy-signal-_ltisys-py-l1642-statespace-check-binop-other"></a>[`StateSpace._check_binop_other`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1642) · `method` · L1642
- [ ] <a id="scipy-signal-_ltisys-py-l1646-statespace-mul"></a>[`StateSpace.__mul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1646) · `method` · L1646
- [ ] <a id="scipy-signal-_ltisys-py-l1706-statespace-rmul"></a>[`StateSpace.__rmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1706) · `method` · L1706
- [ ] <a id="scipy-signal-_ltisys-py-l1724-statespace-neg"></a>[`StateSpace.__neg__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1724) · `method` · L1724
- [ ] <a id="scipy-signal-_ltisys-py-l1728-statespace-add"></a>[`StateSpace.__add__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1728) · `method` · L1728
- [ ] <a id="scipy-signal-_ltisys-py-l1777-statespace-sub"></a>[`StateSpace.__sub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1777) · `method` · L1777
- [ ] <a id="scipy-signal-_ltisys-py-l1783-statespace-radd"></a>[`StateSpace.__radd__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1783) · `method` · L1783
- [ ] <a id="scipy-signal-_ltisys-py-l1789-statespace-rsub"></a>[`StateSpace.__rsub__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1789) · `method` · L1789
- [ ] <a id="scipy-signal-_ltisys-py-l1795-statespace-truediv"></a>[`StateSpace.__truediv__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1795) · `method` · L1795
- [ ] <a id="scipy-signal-_ltisys-py-l1810-statespace-a"></a>[`StateSpace.A`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1810) · `method` · L1810
- [ ] <a id="scipy-signal-_ltisys-py-l1815-statespace-a"></a>[`StateSpace.A`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1815) · `method` · L1815
- [ ] <a id="scipy-signal-_ltisys-py-l1819-statespace-b"></a>[`StateSpace.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1819) · `method` · L1819
- [ ] <a id="scipy-signal-_ltisys-py-l1824-statespace-b"></a>[`StateSpace.B`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1824) · `method` · L1824
- [ ] <a id="scipy-signal-_ltisys-py-l1829-statespace-c"></a>[`StateSpace.C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1829) · `method` · L1829
- [ ] <a id="scipy-signal-_ltisys-py-l1834-statespace-c"></a>[`StateSpace.C`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1834) · `method` · L1834
- [ ] <a id="scipy-signal-_ltisys-py-l1839-statespace-d"></a>[`StateSpace.D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1839) · `method` · L1839
- [ ] <a id="scipy-signal-_ltisys-py-l1844-statespace-d"></a>[`StateSpace.D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1844) · `method` · L1844
- [ ] <a id="scipy-signal-_ltisys-py-l1847-statespace-copy"></a>[`StateSpace._copy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1847) · `method` · L1847
- [ ] <a id="scipy-signal-_ltisys-py-l1862-statespace-to-tf"></a>[`StateSpace.to_tf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1862) · `method` · L1862
- [ ] <a id="scipy-signal-_ltisys-py-l1880-statespace-to-zpk"></a>[`StateSpace.to_zpk`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1880) · `method` · L1880
- [ ] <a id="scipy-signal-_ltisys-py-l1898-statespace-to-ss"></a>[`StateSpace.to_ss`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1898) · `method` · L1898
- [ ] <a id="scipy-signal-_ltisys-py-l1911-statespacecontinuous"></a>[`StateSpaceContinuous`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1911) · `class` · L1911
- [ ] <a id="scipy-signal-_ltisys-py-l1967-statespacecontinuous-to-discrete"></a>[`StateSpaceContinuous.to_discrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L1967) · `method` · L1967
- [ ] <a id="scipy-signal-_ltisys-py-l2005-statespacediscrete"></a>[`StateSpaceDiscrete`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2005) · `class` · L2005
- [ ] <a id="scipy-signal-_ltisys-py-l2066-lsim"></a>[`lsim`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2066) · `function` · L2066
- [ ] <a id="scipy-signal-_ltisys-py-l2281-default-response-times"></a>[`_default_response_times`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2281) · `function` · L2281
- [ ] <a id="scipy-signal-_ltisys-py-l2312-impulse"></a>[`impulse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2312) · `function` · L2312
- [ ] <a id="scipy-signal-_ltisys-py-l2382-step"></a>[`step`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2382) · `function` · L2382
- [ ] <a id="scipy-signal-_ltisys-py-l2449-bode"></a>[`bode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2449) · `function` · L2449
- [ ] <a id="scipy-signal-_ltisys-py-l2513-freqresp"></a>[`freqresp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2513) · `function` · L2513
- [ ] <a id="scipy-signal-_ltisys-py-l2600-bunch"></a>[`Bunch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2600) · `class` · L2600
- [ ] <a id="scipy-signal-_ltisys-py-l2601-bunch-init"></a>[`Bunch.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2601) · `method` · L2601
- [ ] <a id="scipy-signal-_ltisys-py-l2605-valid-inputs"></a>[`_valid_inputs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2605) · `function` · L2605
- [ ] <a id="scipy-signal-_ltisys-py-l2658-order-complex-poles"></a>[`_order_complex_poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2658) · `function` · L2658
- [ ] <a id="scipy-signal-_ltisys-py-l2678-knv0"></a>[`_KNV0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2678) · `function` · L2678
- [ ] <a id="scipy-signal-_ltisys-py-l2725-yt-real"></a>[`_YT_real`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2725) · `function` · L2725
- [ ] <a id="scipy-signal-_ltisys-py-l2790-yt-complex"></a>[`_YT_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2790) · `function` · L2790
- [ ] <a id="scipy-signal-_ltisys-py-l2841-yt-loop"></a>[`_YT_loop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2841) · `function` · L2841
- [ ] <a id="scipy-signal-_ltisys-py-l2964-knv0-loop"></a>[`_KNV0_loop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2964) · `function` · L2964
- [ ] <a id="scipy-signal-_ltisys-py-l2990-place-poles"></a>[`place_poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L2990) · `function` · L2990
- [ ] <a id="scipy-signal-_ltisys-py-l3341-dlsim"></a>[`dlsim`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3341) · `function` · L3341
- [ ] <a id="scipy-signal-_ltisys-py-l3461-dimpulse"></a>[`dimpulse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3461) · `function` · L3461
- [ ] <a id="scipy-signal-_ltisys-py-l3554-dstep"></a>[`dstep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3554) · `function` · L3554
- [ ] <a id="scipy-signal-_ltisys-py-l3650-dfreqresp"></a>[`dfreqresp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3650) · `function` · L3650
- [ ] <a id="scipy-signal-_ltisys-py-l3756-dbode"></a>[`dbode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_ltisys.py#L3756) · `function` · L3756

<a id="file-scipy-signal-_max_len_seq-py"></a>

## [`scipy/signal/_max_len_seq.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq.py)

- [ ] <a id="scipy-signal-_max_len_seq-py-l22-max-len-seq"></a>[`max_len_seq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq.py#L22) · `function` · L22

<a id="file-scipy-signal-_max_len_seq_inner-py"></a>

## [`scipy/signal/_max_len_seq_inner.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq_inner.py)

- [ ] <a id="scipy-signal-_max_len_seq_inner-py-l10-max-len-seq-inner"></a>[`_max_len_seq_inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq_inner.py#L10) · `function` · L10

<a id="file-scipy-signal-_max_len_seq_inner-pyx"></a>

## [`scipy/signal/_max_len_seq_inner.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq_inner.pyx)

- [ ] <a id="scipy-signal-_max_len_seq_inner-pyx-l11-max-len-seq-inner"></a>[`_max_len_seq_inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_max_len_seq_inner.pyx#L11) · `cython` · L11

<a id="file-scipy-signal-_medianfilter-cc"></a>

## [`scipy/signal/_medianfilter.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc)

- [ ] <a id="scipy-signal-_medianfilter-cc-l20-elem-swap"></a>[`ELEM_SWAP`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L20) · `macro` · L20
- [ ] <a id="scipy-signal-_medianfilter-cc-l21-first-lowest"></a>[`FIRST_LOWEST`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L21) · `macro` · L21
- [ ] <a id="scipy-signal-_medianfilter-cc-l22-first-highest"></a>[`FIRST_HIGHEST`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L22) · `macro` · L22
- [ ] <a id="scipy-signal-_medianfilter-cc-l23-lowest-idx"></a>[`LOWEST_IDX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L23) · `macro` · L23
- [ ] <a id="scipy-signal-_medianfilter-cc-l24-highest-idx"></a>[`HIGHEST_IDX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L24) · `macro` · L24
- [ ] <a id="scipy-signal-_medianfilter-cc-l27-median-idx"></a>[`MEDIAN_IDX`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L27) · `macro` · L27
- [ ] <a id="scipy-signal-_medianfilter-cc-l29-quick-select"></a>[`QUICK_SELECT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L29) · `macro` · L29
- [ ] <a id="scipy-signal-_medianfilter-cc-l73-median-filter-2d"></a>[`MEDIAN_FILTER_2D`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L73) · `macro` · L73
- [ ] <a id="scipy-signal-_medianfilter-cc-l129-f-quick-select"></a>[`f_quick_select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L129) · `compiled` · L129
- [ ] <a id="scipy-signal-_medianfilter-cc-l130-d-quick-select"></a>[`d_quick_select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L130) · `compiled` · L130
- [ ] <a id="scipy-signal-_medianfilter-cc-l131-b-quick-select"></a>[`b_quick_select`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L131) · `compiled` · L131
- [ ] <a id="scipy-signal-_medianfilter-cc-l134-f-medfilt2"></a>[`f_medfilt2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L134) · `compiled` · L134
- [ ] <a id="scipy-signal-_medianfilter-cc-l135-d-medfilt2"></a>[`d_medfilt2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L135) · `compiled` · L135
- [ ] <a id="scipy-signal-_medianfilter-cc-l136-b-medfilt2"></a>[`b_medfilt2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_medianfilter.cc#L136) · `compiled` · L136

<a id="file-scipy-signal-_peak_finding-py"></a>

## [`scipy/signal/_peak_finding.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py)

- [ ] <a id="scipy-signal-_peak_finding-py-l22-boolrelextrema"></a>[`_boolrelextrema`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L22) · `function` · L22
- [ ] <a id="scipy-signal-_peak_finding-py-l83-argrelmin"></a>[`argrelmin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L83) · `function` · L83
- [ ] <a id="scipy-signal-_peak_finding-py-l141-argrelmax"></a>[`argrelmax`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L141) · `function` · L141
- [ ] <a id="scipy-signal-_peak_finding-py-l198-argrelextrema"></a>[`argrelextrema`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L198) · `function` · L198
- [ ] <a id="scipy-signal-_peak_finding-py-l255-arg-x-as-expected"></a>[`_arg_x_as_expected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L255) · `function` · L255
- [ ] <a id="scipy-signal-_peak_finding-py-l272-arg-peaks-as-expected"></a>[`_arg_peaks_as_expected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L272) · `function` · L272
- [ ] <a id="scipy-signal-_peak_finding-py-l298-arg-wlen-as-expected"></a>[`_arg_wlen_as_expected`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L298) · `function` · L298
- [ ] <a id="scipy-signal-_peak_finding-py-l323-peak-prominences"></a>[`peak_prominences`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L323) · `function` · L323
- [ ] <a id="scipy-signal-_peak_finding-py-l467-peak-widths"></a>[`peak_widths`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L467) · `function` · L467
- [ ] <a id="scipy-signal-_peak_finding-py-l596-unpack-condition-args"></a>[`_unpack_condition_args`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L596) · `function` · L596
- [ ] <a id="scipy-signal-_peak_finding-py-l646-select-by-property"></a>[`_select_by_property`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L646) · `function` · L646
- [ ] <a id="scipy-signal-_peak_finding-py-l684-select-by-peak-threshold"></a>[`_select_by_peak_threshold`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L684) · `function` · L684
- [ ] <a id="scipy-signal-_peak_finding-py-l729-find-peaks"></a>[`find_peaks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L729) · `function` · L729
- [ ] <a id="scipy-signal-_peak_finding-py-l1013-identify-ridge-lines"></a>[`_identify_ridge_lines`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L1013) · `function` · L1013
- [ ] <a id="scipy-signal-_peak_finding-py-l1136-filter-ridge-lines"></a>[`_filter_ridge_lines`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L1136) · `function` · L1136
- [ ] <a id="scipy-signal-_peak_finding-py-l1189-filter-ridge-lines-filt-func"></a>[`_filter_ridge_lines.filt_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L1189) · `nested` · L1189
- [ ] <a id="scipy-signal-_peak_finding-py-l1200-find-peaks-cwt"></a>[`find_peaks_cwt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding.py#L1200) · `function` · L1200

<a id="file-scipy-signal-_peak_finding_utils-pyx"></a>

## [`scipy/signal/_peak_finding_utils.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding_utils.pyx)

- [ ] <a id="scipy-signal-_peak_finding_utils-pyx-l21-local-maxima-1d"></a>[`_local_maxima_1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding_utils.pyx#L21) · `cython` · L21
- [ ] <a id="scipy-signal-_peak_finding_utils-pyx-l92-select-by-peak-distance"></a>[`_select_by_peak_distance`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding_utils.pyx#L92) · `cython` · L92
- [ ] <a id="scipy-signal-_peak_finding_utils-pyx-l162-peakpropertywarning"></a>[`PeakPropertyWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding_utils.pyx#L162) · `class` · L162
- [ ] <a id="scipy-signal-_peak_finding_utils-pyx-l167-peak-prominences"></a>[`_peak_prominences`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding_utils.pyx#L167) · `cython` · L167
- [ ] <a id="scipy-signal-_peak_finding_utils-pyx-l265-peak-widths"></a>[`_peak_widths`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_peak_finding_utils.pyx#L265) · `cython` · L265

<a id="file-scipy-signal-_polyutils-py"></a>

## [`scipy/signal/_polyutils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py)

- [ ] <a id="scipy-signal-_polyutils-py-l17-sort-cmplx"></a>[`_sort_cmplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L17) · `function` · L17
- [ ] <a id="scipy-signal-_polyutils-py-l30-polyroots"></a>[`polyroots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L30) · `function` · L30
- [ ] <a id="scipy-signal-_polyutils-py-l56-trim-zeros"></a>[`_trim_zeros`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L56) · `function` · L56
- [ ] <a id="scipy-signal-_polyutils-py-l79-lstsq"></a>[`_lstsq`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L79) · `function` · L79
- [ ] <a id="scipy-signal-_polyutils-py-l96-lstsq-lambda-50"></a>[`_lstsq.<lambda:50>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L96) · `lambda` · L96
- [ ] <a id="scipy-signal-_polyutils-py-l112-poly1d"></a>[`_poly1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L112) · `function` · L112
- [ ] <a id="scipy-signal-_polyutils-py-l125-polyval"></a>[`polyval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L125) · `function` · L125
- [ ] <a id="scipy-signal-_polyutils-py-l140-poly"></a>[`poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L140) · `function` · L140
- [ ] <a id="scipy-signal-_polyutils-py-l169-polymul"></a>[`polymul`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L169) · `function` · L169
- [ ] <a id="scipy-signal-_polyutils-py-l182-polyfit"></a>[`polyfit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L182) · `function` · L182
- [ ] <a id="scipy-signal-_polyutils-py-l228-npp-polyval"></a>[`npp_polyval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L228) · `function` · L228
- [ ] <a id="scipy-signal-_polyutils-py-l245-npp-polyvalfromroots"></a>[`npp_polyvalfromroots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_polyutils.py#L245) · `function` · L245

<a id="file-scipy-signal-_savitzky_golay-py"></a>

## [`scipy/signal/_savitzky_golay.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py)

- [ ] <a id="scipy-signal-_savitzky_golay-py-l11-savgol-coeffs"></a>[`savgol_coeffs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L11) · `function` · L11
- [ ] <a id="scipy-signal-_savitzky_golay-py-l163-polyder"></a>[`_polyder`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L163) · `function` · L163
- [ ] <a id="scipy-signal-_savitzky_golay-py-l189-fit-edge"></a>[`_fit_edge`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L189) · `function` · L189
- [ ] <a id="scipy-signal-_savitzky_golay-py-l244-fit-edges-polyfit"></a>[`_fit_edges_polyfit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L244) · `function` · L244
- [ ] <a id="scipy-signal-_savitzky_golay-py-l261-savgol-filter"></a>[`savgol_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_savitzky_golay.py#L261) · `function` · L261

<a id="file-scipy-signal-_short_time_fft-py"></a>

## [`scipy/signal/_short_time_fft.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py)

- [ ] <a id="scipy-signal-_short_time_fft-py-l38-calc-dual-canonical-window"></a>[`_calc_dual_canonical_window`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L38) · `function` · L38
- [ ] <a id="scipy-signal-_short_time_fft-py-l72-closest-stft-dual-window"></a>[`closest_STFT_dual_window`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L72) · `function` · L72
- [ ] <a id="scipy-signal-_short_time_fft-py-l225-shorttimefft"></a>[`ShortTimeFFT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L225) · `class` · L225
- [ ] <a id="scipy-signal-_short_time_fft-py-l431-shorttimefft-init"></a>[`ShortTimeFFT.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L431) · `method` · L431
- [ ] <a id="scipy-signal-_short_time_fft-py-l462-shorttimefft-from-dual"></a>[`ShortTimeFFT.from_dual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L462) · `method` · L462
- [ ] <a id="scipy-signal-_short_time_fft-py-l544-shorttimefft-from-window"></a>[`ShortTimeFFT.from_window`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L544) · `method` · L544
- [ ] <a id="scipy-signal-_short_time_fft-py-l621-shorttimefft-from-win-equals-dual"></a>[`ShortTimeFFT.from_win_equals_dual`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L621) · `method` · L621
- [ ] <a id="scipy-signal-_short_time_fft-py-l790-shorttimefft-win"></a>[`ShortTimeFFT.win`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L790) · `method` · L790
- [ ] <a id="scipy-signal-_short_time_fft-py-l810-shorttimefft-hop"></a>[`ShortTimeFFT.hop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L810) · `method` · L810
- [ ] <a id="scipy-signal-_short_time_fft-py-l828-shorttimefft-t"></a>[`ShortTimeFFT.T`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L828) · `method` · L828
- [ ] <a id="scipy-signal-_short_time_fft-py-l844-shorttimefft-t"></a>[`ShortTimeFFT.T`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L844) · `method` · L844
- [ ] <a id="scipy-signal-_short_time_fft-py-l854-shorttimefft-fs"></a>[`ShortTimeFFT.fs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L854) · `method` · L854
- [ ] <a id="scipy-signal-_short_time_fft-py-l870-shorttimefft-fs"></a>[`ShortTimeFFT.fs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L870) · `method` · L870
- [ ] <a id="scipy-signal-_short_time_fft-py-l881-shorttimefft-fft-mode"></a>[`ShortTimeFFT.fft_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L881) · `method` · L881
- [ ] <a id="scipy-signal-_short_time_fft-py-l922-shorttimefft-fft-mode"></a>[`ShortTimeFFT.fft_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L922) · `method` · L922
- [ ] <a id="scipy-signal-_short_time_fft-py-l941-shorttimefft-mfft"></a>[`ShortTimeFFT.mfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L941) · `method` · L941
- [ ] <a id="scipy-signal-_short_time_fft-py-l957-shorttimefft-mfft"></a>[`ShortTimeFFT.mfft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L957) · `method` · L957
- [ ] <a id="scipy-signal-_short_time_fft-py-l968-shorttimefft-scaling"></a>[`ShortTimeFFT.scaling`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L968) · `method` · L968
- [ ] <a id="scipy-signal-_short_time_fft-py-l993-shorttimefft-scale-to"></a>[`ShortTimeFFT.scale_to`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L993) · `method` · L993
- [ ] <a id="scipy-signal-_short_time_fft-py-l1042-shorttimefft-phase-shift"></a>[`ShortTimeFFT.phase_shift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1042) · `method` · L1042
- [ ] <a id="scipy-signal-_short_time_fft-py-l1068-shorttimefft-phase-shift"></a>[`ShortTimeFFT.phase_shift`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1068) · `method` · L1068
- [ ] <a id="scipy-signal-_short_time_fft-py-l1085-shorttimefft-x-slices"></a>[`ShortTimeFFT._x_slices`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1085) · `method` · L1085
- [ ] <a id="scipy-signal-_short_time_fft-py-l1113-shorttimefft-stft"></a>[`ShortTimeFFT.stft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1113) · `method` · L1113
- [ ] <a id="scipy-signal-_short_time_fft-py-l1173-shorttimefft-stft-detrend"></a>[`ShortTimeFFT.stft_detrend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1173) · `method` · L1173
- [ ] <a id="scipy-signal-_short_time_fft-py-l1261-shorttimefft-spectrogram"></a>[`ShortTimeFFT.spectrogram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1261) · `method` · L1261
- [ ] <a id="scipy-signal-_short_time_fft-py-l1407-shorttimefft-dual-win"></a>[`ShortTimeFFT.dual_win`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1407) · `method` · L1407
- [ ] <a id="scipy-signal-_short_time_fft-py-l1439-shorttimefft-invertible"></a>[`ShortTimeFFT.invertible`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1439) · `method` · L1439
- [ ] <a id="scipy-signal-_short_time_fft-py-l1457-shorttimefft-istft"></a>[`ShortTimeFFT.istft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1457) · `method` · L1457
- [ ] <a id="scipy-signal-_short_time_fft-py-l1553-shorttimefft-fac-magnitude"></a>[`ShortTimeFFT.fac_magnitude`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1553) · `method` · L1553
- [ ] <a id="scipy-signal-_short_time_fft-py-l1575-shorttimefft-fac-psd"></a>[`ShortTimeFFT.fac_psd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1575) · `method` · L1575
- [ ] <a id="scipy-signal-_short_time_fft-py-l1598-shorttimefft-m-num"></a>[`ShortTimeFFT.m_num`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1598) · `method` · L1598
- [ ] <a id="scipy-signal-_short_time_fft-py-l1615-shorttimefft-m-num-mid"></a>[`ShortTimeFFT.m_num_mid`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1615) · `method` · L1615
- [ ] <a id="scipy-signal-_short_time_fft-py-l1632-shorttimefft-pre-padding"></a>[`ShortTimeFFT._pre_padding`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1632) · `method` · L1632
- [ ] <a id="scipy-signal-_short_time_fft-py-l1649-shorttimefft-k-min"></a>[`ShortTimeFFT.k_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1649) · `method` · L1649
- [ ] <a id="scipy-signal-_short_time_fft-py-l1672-shorttimefft-p-min"></a>[`ShortTimeFFT.p_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1672) · `method` · L1672
- [ ] <a id="scipy-signal-_short_time_fft-py-l1696-shorttimefft-post-padding"></a>[`ShortTimeFFT._post_padding`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1696) · `method` · L1696
- [ ] <a id="scipy-signal-_short_time_fft-py-l1728-shorttimefft-k-max"></a>[`ShortTimeFFT.k_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1728) · `method` · L1728
- [ ] <a id="scipy-signal-_short_time_fft-py-l1757-shorttimefft-p-max"></a>[`ShortTimeFFT.p_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1757) · `method` · L1757
- [ ] <a id="scipy-signal-_short_time_fft-py-l1790-shorttimefft-p-num"></a>[`ShortTimeFFT.p_num`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1790) · `method` · L1790
- [ ] <a id="scipy-signal-_short_time_fft-py-l1822-shorttimefft-lower-border-end"></a>[`ShortTimeFFT.lower_border_end`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1822) · `method` · L1822
- [ ] <a id="scipy-signal-_short_time_fft-py-l1857-shorttimefft-upper-border-begin"></a>[`ShortTimeFFT.upper_border_begin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1857) · `method` · L1857
- [ ] <a id="scipy-signal-_short_time_fft-py-l1913-shorttimefft-delta-t"></a>[`ShortTimeFFT.delta_t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1913) · `method` · L1913
- [ ] <a id="scipy-signal-_short_time_fft-py-l1929-shorttimefft-p-range"></a>[`ShortTimeFFT.p_range`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1929) · `method` · L1929
- [ ] <a id="scipy-signal-_short_time_fft-py-l1978-shorttimefft-t"></a>[`ShortTimeFFT.t`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L1978) · `method` · L1978
- [ ] <a id="scipy-signal-_short_time_fft-py-l2031-shorttimefft-nearest-k-p"></a>[`ShortTimeFFT.nearest_k_p`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2031) · `method` · L2031
- [ ] <a id="scipy-signal-_short_time_fft-py-l2070-shorttimefft-delta-f"></a>[`ShortTimeFFT.delta_f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2070) · `method` · L2070
- [ ] <a id="scipy-signal-_short_time_fft-py-l2088-shorttimefft-f-pts"></a>[`ShortTimeFFT.f_pts`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2088) · `method` · L2088
- [ ] <a id="scipy-signal-_short_time_fft-py-l2101-shorttimefft-onesided-fft"></a>[`ShortTimeFFT.onesided_fft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2101) · `method` · L2101
- [ ] <a id="scipy-signal-_short_time_fft-py-l2115-shorttimefft-f"></a>[`ShortTimeFFT.f`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2115) · `method` · L2115
- [ ] <a id="scipy-signal-_short_time_fft-py-l2145-shorttimefft-fft-func"></a>[`ShortTimeFFT._fft_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2145) · `method` · L2145
- [ ] <a id="scipy-signal-_short_time_fft-py-l2177-shorttimefft-ifft-func"></a>[`ShortTimeFFT._ifft_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2177) · `method` · L2177
- [ ] <a id="scipy-signal-_short_time_fft-py-l2207-shorttimefft-extent"></a>[`ShortTimeFFT.extent`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_short_time_fft.py#L2207) · `method` · L2207

<a id="file-scipy-signal-_signal_api-py"></a>

## [`scipy/signal/_signal_api.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signal_api.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-signal-_signaltools-py"></a>

## [`scipy/signal/_signaltools.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py)

- [ ] <a id="scipy-signal-_signaltools-py-l51-valfrommode"></a>[`_valfrommode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L51) · `function` · L51
- [ ] <a id="scipy-signal-_signaltools-py-l59-bvalfromboundary"></a>[`_bvalfromboundary`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L59) · `function` · L59
- [ ] <a id="scipy-signal-_signaltools-py-l67-inputs-swap-needed"></a>[`_inputs_swap_needed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L67) · `function` · L67
- [ ] <a id="scipy-signal-_signaltools-py-l101-correlate"></a>[`correlate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L101) · `function` · L101
- [ ] <a id="scipy-signal-_signaltools-py-l315-correlation-lags"></a>[`correlation_lags`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L315) · `function` · L315
- [ ] <a id="scipy-signal-_signaltools-py-l414-centered"></a>[`_centered`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L414) · `function` · L414
- [ ] <a id="scipy-signal-_signaltools-py-l424-init-freq-conv-axes"></a>[`_init_freq_conv_axes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L424) · `function` · L424
- [ ] <a id="scipy-signal-_signaltools-py-l485-freq-domain-conv"></a>[`_freq_domain_conv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L485) · `function` · L485
- [ ] <a id="scipy-signal-_signaltools-py-l551-apply-conv-mode"></a>[`_apply_conv_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L551) · `function` · L551
- [ ] <a id="scipy-signal-_signaltools-py-l589-fftconvolve"></a>[`fftconvolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L589) · `function` · L589
- [ ] <a id="scipy-signal-_signaltools-py-l717-calc-oa-lens"></a>[`_calc_oa_lens`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L717) · `function` · L717
- [ ] <a id="scipy-signal-_signaltools-py-l830-split"></a>[`_split`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L830) · `function` · L830
- [ ] <a id="scipy-signal-_signaltools-py-l850-oaconvolve"></a>[`oaconvolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L850) · `function` · L850
- [ ] <a id="scipy-signal-_signaltools-py-l1069-numeric-arrays"></a>[`_numeric_arrays`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1069) · `function` · L1069
- [ ] <a id="scipy-signal-_signaltools-py-l1095-conv-ops"></a>[`_conv_ops`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1095) · `function` · L1095
- [ ] <a id="scipy-signal-_signaltools-py-l1138-fftconv-faster"></a>[`_fftconv_faster`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1138) · `function` · L1138
- [ ] <a id="scipy-signal-_signaltools-py-l1180-reverse-and-conj"></a>[`_reverse_and_conj`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1180) · `function` · L1180
- [ ] <a id="scipy-signal-_signaltools-py-l1199-np-conv-ok"></a>[`_np_conv_ok`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1199) · `function` · L1199
- [ ] <a id="scipy-signal-_signaltools-py-l1216-timeit-fast"></a>[`_timeit_fast`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1216) · `function` · L1216
- [ ] <a id="scipy-signal-_signaltools-py-l1251-choose-conv-method"></a>[`choose_conv_method`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1251) · `function` · L1251
- [ ] <a id="scipy-signal-_signaltools-py-l1368-choose-conv-method-lambda-42"></a>[`choose_conv_method.<lambda:42>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1368) · `lambda` · L1368
- [ ] <a id="scipy-signal-_signaltools-py-l1393-convolve"></a>[`convolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · `function` · L1393
- [ ] <a id="scipy-signal-_signaltools-py-l1545-order-filter"></a>[`order_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1545) · `function` · L1545
- [ ] <a id="scipy-signal-_signaltools-py-l1616-medfilt"></a>[`medfilt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1616) · `function` · L1616
- [ ] <a id="scipy-signal-_signaltools-py-l1680-wiener"></a>[`wiener`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1680) · `function` · L1680
- [ ] <a id="scipy-signal-_signaltools-py-l1759-convolve2d"></a>[`convolve2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1759) · `function` · L1759
- [ ] <a id="scipy-signal-_signaltools-py-l1853-correlate2d"></a>[`correlate2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1853) · `function` · L1853
- [ ] <a id="scipy-signal-_signaltools-py-l1956-medfilt2d"></a>[`medfilt2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1956) · `function` · L1956
- [ ] <a id="scipy-signal-_signaltools-py-l2067-lfilter"></a>[`lfilter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2067) · `function` · L2067
- [ ] <a id="scipy-signal-_signaltools-py-l2251-lfilter-lambda-40"></a>[`lfilter.<lambda:40>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2251) · `lambda` · L2251
- [ ] <a id="scipy-signal-_signaltools-py-l2275-lfiltic"></a>[`lfiltic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2275) · `function` · L2275
- [ ] <a id="scipy-signal-_signaltools-py-l2369-deconvolve"></a>[`deconvolve`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2369) · `function` · L2369
- [ ] <a id="scipy-signal-_signaltools-py-l2434-hilbert"></a>[`hilbert`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2434) · `function` · L2434
- [ ] <a id="scipy-signal-_signaltools-py-l2557-hilbert2"></a>[`hilbert2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2557) · `function` · L2557
- [ ] <a id="scipy-signal-_signaltools-py-l2739-envelope"></a>[`envelope`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L2739) · `function` · L2739
- [ ] <a id="scipy-signal-_signaltools-py-l3017-cmplx-sort"></a>[`_cmplx_sort`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3017) · `function` · L3017
- [ ] <a id="scipy-signal-_signaltools-py-l3047-unique-roots"></a>[`unique_roots`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3047) · `function` · L3047
- [ ] <a id="scipy-signal-_signaltools-py-l3134-invres"></a>[`invres`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3134) · `function` · L3134
- [ ] <a id="scipy-signal-_signaltools-py-l3209-compute-factors"></a>[`_compute_factors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3209) · `function` · L3209
- [ ] <a id="scipy-signal-_signaltools-py-l3234-compute-residues"></a>[`_compute_residues`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3234) · `function` · L3234
- [ ] <a id="scipy-signal-_signaltools-py-l3261-residue"></a>[`residue`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3261) · `function` · L3261
- [ ] <a id="scipy-signal-_signaltools-py-l3376-residuez"></a>[`residuez`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3376) · `function` · L3376
- [ ] <a id="scipy-signal-_signaltools-py-l3481-group-poles"></a>[`_group_poles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3481) · `function` · L3481
- [ ] <a id="scipy-signal-_signaltools-py-l3512-invresz"></a>[`invresz`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3512) · `function` · L3512
- [ ] <a id="scipy-signal-_signaltools-py-l3586-resample"></a>[`resample`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3586) · `function` · L3586
- [ ] <a id="scipy-signal-_signaltools-py-l3884-resample-poly"></a>[`resample_poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L3884) · `function` · L3884
- [ ] <a id="scipy-signal-_signaltools-py-l4067-resample-poly-median"></a>[`resample_poly._median`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4067) · `nested` · L4067
- [ ] <a id="scipy-signal-_signaltools-py-l4103-angle"></a>[`_angle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4103) · `function` · L4103
- [ ] <a id="scipy-signal-_signaltools-py-l4112-vectorstrength"></a>[`vectorstrength`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4112) · `function` · L4112
- [ ] <a id="scipy-signal-_signaltools-py-l4196-detrend"></a>[`detrend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4196) · `function` · L4196
- [ ] <a id="scipy-signal-_signaltools-py-l4330-lfilter-zi"></a>[`lfilter_zi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4330) · `function` · L4330
- [ ] <a id="scipy-signal-_signaltools-py-l4464-sosfilt-zi"></a>[`sosfilt_zi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4464) · `function` · L4464
- [ ] <a id="scipy-signal-_signaltools-py-l4542-filtfilt-gust"></a>[`_filtfilt_gust`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4542) · `function` · L4542
- [ ] <a id="scipy-signal-_signaltools-py-l4721-filtfilt"></a>[`filtfilt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4721) · `function` · L4721
- [ ] <a id="scipy-signal-_signaltools-py-l4927-validate-pad"></a>[`_validate_pad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4927) · `function` · L4927
- [ ] <a id="scipy-signal-_signaltools-py-l4963-validate-x"></a>[`_validate_x`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4963) · `function` · L4963
- [ ] <a id="scipy-signal-_signaltools-py-l4970-sosfilt"></a>[`sosfilt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L4970) · `function` · L4970
- [ ] <a id="scipy-signal-_signaltools-py-l5091-sosfiltfilt"></a>[`sosfiltfilt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L5091) · `function` · L5091
- [ ] <a id="scipy-signal-_signaltools-py-l5206-decimate"></a>[`decimate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L5206) · `function` · L5206

<a id="file-scipy-signal-_sigtools-hh"></a>

## [`scipy/signal/_sigtools.hh`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtools.hh)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-signal-_sigtoolsmodule-cc"></a>

## [`scipy/signal/_sigtoolsmodule.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc)

- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l15-pyerr"></a>[`PYERR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L15) · `macro` · L15
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l57-doloop"></a>[`DOloop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L57) · `macro` · L57
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l68-lagrange-interp"></a>[`lagrange_interp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L68) · `cpp` · L68
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l91-freq-eval"></a>[`freq_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L91) · `cpp` · L91
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l125-remez"></a>[`remez`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L125) · `cpp` · L125
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l443-eff"></a>[`eff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L443) · `cpp` · L443
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l458-wate"></a>[`wate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L458) · `cpp` · L458
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l473-pre-remez"></a>[`pre_remez`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L473) · `cpp` · L473
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l694-sigtools-convolve2d"></a>[`_sigtools_convolve2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L694) · `cpp` · L694
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l843-sigtools-remez"></a>[`_sigtools_remez`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L843) · `cpp` · L843
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l960-sigtools-median2d"></a>[`_sigtools_median2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L960) · `cpp` · L960
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l1039-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L1039) · `cpp` · L1039
- [ ] <a id="scipy-signal-_sigtoolsmodule-cc-l1074-pyinit-sigtools"></a>[`PyInit__sigtools`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sigtoolsmodule.cc#L1074) · `cpp` · L1074

<a id="file-scipy-signal-_sosfilt-pyx"></a>

## [`scipy/signal/_sosfilt.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sosfilt.pyx)

- [ ] <a id="scipy-signal-_sosfilt-pyx-l15-sosfilt-float"></a>[`_sosfilt_float`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sosfilt.pyx#L15) · `cython` · L15
- [ ] <a id="scipy-signal-_sosfilt-pyx-l47-sosfilt"></a>[`_sosfilt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_sosfilt.pyx#L47) · `cython` · L47

<a id="file-scipy-signal-_spectral_py-py"></a>

## [`scipy/signal/_spectral_py.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py)

- [ ] <a id="scipy-signal-_spectral_py-py-l20-lombscargle"></a>[`lombscargle`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L20) · `function` · L20
- [ ] <a id="scipy-signal-_spectral_py-py-l365-periodogram"></a>[`periodogram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L365) · `function` · L365
- [ ] <a id="scipy-signal-_spectral_py-py-l515-welch"></a>[`welch`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L515) · `function` · L515
- [ ] <a id="scipy-signal-_spectral_py-py-l690-csd"></a>[`csd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L690) · `function` · L690
- [ ] <a id="scipy-signal-_spectral_py-py-l975-spectrogram"></a>[`spectrogram`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L975) · `function` · L975
- [ ] <a id="scipy-signal-_spectral_py-py-l1158-check-cola"></a>[`check_COLA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1158) · `function` · L1158
- [ ] <a id="scipy-signal-_spectral_py-py-l1304-check-nola"></a>[`check_NOLA`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1304) · `function` · L1304
- [ ] <a id="scipy-signal-_spectral_py-py-l1431-stft"></a>[`stft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1431) · `function` · L1431
- [ ] <a id="scipy-signal-_spectral_py-py-l1622-istft"></a>[`istft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1622) · `function` · L1622
- [ ] <a id="scipy-signal-_spectral_py-py-l1924-coherence"></a>[`coherence`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L1924) · `function` · L1924
- [ ] <a id="scipy-signal-_spectral_py-py-l2046-spectral-helper"></a>[`_spectral_helper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2046) · `function` · L2046
- [ ] <a id="scipy-signal-_spectral_py-py-l2256-spectral-helper-detrend-func"></a>[`_spectral_helper.detrend_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2256) · `nested` · L2256
- [ ] <a id="scipy-signal-_spectral_py-py-l2259-spectral-helper-detrend-func"></a>[`_spectral_helper.detrend_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2259) · `nested` · L2259
- [ ] <a id="scipy-signal-_spectral_py-py-l2264-spectral-helper-detrend-func"></a>[`_spectral_helper.detrend_func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2264) · `nested` · L2264
- [ ] <a id="scipy-signal-_spectral_py-py-l2346-fft-helper"></a>[`_fft_helper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2346) · `function` · L2346
- [ ] <a id="scipy-signal-_spectral_py-py-l2400-triage-segments"></a>[`_triage_segments`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2400) · `function` · L2400
- [ ] <a id="scipy-signal-_spectral_py-py-l2464-median-bias"></a>[`_median_bias`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spectral_py.py#L2464) · `function` · L2464

<a id="file-scipy-signal-_spline-pyi"></a>

## [`scipy/signal/_spline.pyi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline.pyi)

- [ ] <a id="scipy-signal-_spline-pyi-l10-symiirorder1-ic"></a>[`symiirorder1_ic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline.pyi#L10) · `stub` · L10
- [ ] <a id="scipy-signal-_spline-pyi-l17-symiirorder2-ic-fwd"></a>[`symiirorder2_ic_fwd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline.pyi#L17) · `stub` · L17
- [ ] <a id="scipy-signal-_spline-pyi-l24-symiirorder2-ic-bwd"></a>[`symiirorder2_ic_bwd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline.pyi#L24) · `stub` · L24
- [ ] <a id="scipy-signal-_spline-pyi-l31-sepfir2d"></a>[`sepfir2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline.pyi#L31) · `stub` · L31

<a id="file-scipy-signal-_spline_filters-py"></a>

## [`scipy/signal/_spline_filters.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py)

- [ ] <a id="scipy-signal-_spline_filters-py-l25-spline-filter"></a>[`spline_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L25) · `function` · L25
- [ ] <a id="scipy-signal-_spline_filters-py-l88-gauss-spline"></a>[`gauss_spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L88) · `function` · L88
- [ ] <a id="scipy-signal-_spline_filters-py-l138-cubic"></a>[`_cubic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L138) · `function` · L138
- [ ] <a id="scipy-signal-_spline_filters-py-l148-quadratic"></a>[`_quadratic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L148) · `function` · L148
- [ ] <a id="scipy-signal-_spline_filters-py-l158-coeff-smooth"></a>[`_coeff_smooth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L158) · `function` · L158
- [ ] <a id="scipy-signal-_spline_filters-py-l166-hc"></a>[`_hc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L166) · `function` · L166
- [ ] <a id="scipy-signal-_spline_filters-py-l171-hs"></a>[`_hs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L171) · `function` · L171
- [ ] <a id="scipy-signal-_spline_filters-py-l179-cubic-smooth-coeff"></a>[`_cubic_smooth_coeff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L179) · `function` · L179
- [ ] <a id="scipy-signal-_spline_filters-py-l223-cubic-coeff"></a>[`_cubic_coeff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L223) · `function` · L223
- [ ] <a id="scipy-signal-_spline_filters-py-l259-quadratic-coeff"></a>[`_quadratic_coeff`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L259) · `function` · L259
- [ ] <a id="scipy-signal-_spline_filters-py-l295-compute-root-from-lambda"></a>[`compute_root_from_lambda`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L295) · `function` · L295
- [ ] <a id="scipy-signal-_spline_filters-py-l305-cspline1d"></a>[`cspline1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L305) · `function` · L305
- [ ] <a id="scipy-signal-_spline_filters-py-l358-qspline1d"></a>[`qspline1d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L358) · `function` · L358
- [ ] <a id="scipy-signal-_spline_filters-py-l411-collapse-2d"></a>[`collapse_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L411) · `function` · L411
- [ ] <a id="scipy-signal-_spline_filters-py-l420-symiirorder-nd"></a>[`symiirorder_nd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L420) · `function` · L420
- [ ] <a id="scipy-signal-_spline_filters-py-l437-qspline2d"></a>[`qspline2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L437) · `function` · L437
- [ ] <a id="scipy-signal-_spline_filters-py-l478-cspline2d"></a>[`cspline2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L478) · `function` · L478
- [ ] <a id="scipy-signal-_spline_filters-py-l526-cspline1d-eval"></a>[`cspline1d_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L526) · `function` · L526
- [ ] <a id="scipy-signal-_spline_filters-py-l607-qspline1d-eval"></a>[`qspline1d_eval`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L607) · `function` · L607
- [ ] <a id="scipy-signal-_spline_filters-py-l690-symiirorder1"></a>[`symiirorder1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L690) · `function` · L690
- [ ] <a id="scipy-signal-_spline_filters-py-l768-symiirorder2"></a>[`symiirorder2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_spline_filters.py#L768) · `function` · L768

<a id="file-scipy-signal-_splinemodule-cc"></a>

## [`scipy/signal/_splinemodule.cc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc)

- [ ] <a id="scipy-signal-_splinemodule-cc-l9-convert-strides"></a>[`convert_strides`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L9) · `cpp` · L9
- [ ] <a id="scipy-signal-_splinemodule-cc-l56-firsepsym2d"></a>[`FIRsepsym2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L56) · `cpp` · L56
- [ ] <a id="scipy-signal-_splinemodule-cc-l179-iirsymorder1-ic"></a>[`IIRsymorder1_ic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L179) · `cpp` · L179
- [ ] <a id="scipy-signal-_splinemodule-cc-l316-iirsymorder2-ic-fwd"></a>[`IIRsymorder2_ic_fwd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L316) · `cpp` · L316
- [ ] <a id="scipy-signal-_splinemodule-cc-l432-iirsymorder2-ic-bwd"></a>[`IIRsymorder2_ic_bwd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L432) · `cpp` · L432
- [ ] <a id="scipy-signal-_splinemodule-cc-l524-module-exec"></a>[`module_exec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L524) · `cpp` · L524
- [ ] <a id="scipy-signal-_splinemodule-cc-l558-pyinit-spline"></a>[`PyInit__spline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.cc#L558) · `cpp` · L558

<a id="file-scipy-signal-_splinemodule-h"></a>

## [`scipy/signal/_splinemodule.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h)

- [ ] <a id="scipy-signal-_splinemodule-h-l8-pyerr"></a>[`PYERR`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L8) · `macro` · L8
- [ ] <a id="scipy-signal-_splinemodule-h-l40-sym-iir1-initial"></a>[`_sym_iir1_initial`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L40) · `cpp` · L40
- [ ] <a id="scipy-signal-_splinemodule-h-l82-hs"></a>[`_hs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L82) · `cpp` · L82
- [ ] <a id="scipy-signal-_splinemodule-h-l111-hc"></a>[`_hc`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L111) · `cpp` · L111
- [ ] <a id="scipy-signal-_splinemodule-h-l148-sym-iir2-initial-bwd"></a>[`_sym_iir2_initial_bwd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L148) · `cpp` · L148
- [ ] <a id="scipy-signal-_splinemodule-h-l217-sym-iir2-initial-fwd"></a>[`_sym_iir2_initial_fwd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L217) · `cpp` · L217
- [ ] <a id="scipy-signal-_splinemodule-h-l272-fir-mirror-symmetric"></a>[`_fir_mirror_symmetric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L272) · `cpp` · L272
- [ ] <a id="scipy-signal-_splinemodule-h-l332-separable-2dconvolve-mirror"></a>[`_separable_2Dconvolve_mirror`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_splinemodule.h#L332) · `cpp` · L332

<a id="file-scipy-signal-_support_alternative_backends-py"></a>

## [`scipy/signal/_support_alternative_backends.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_support_alternative_backends.py)

- [ ] <a id="scipy-signal-_support_alternative_backends-py-l33-delegate-xp"></a>[`delegate_xp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_support_alternative_backends.py#L33) · `function` · L33
- [ ] <a id="scipy-signal-_support_alternative_backends-py-l34-delegate-xp-inner"></a>[`delegate_xp.inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_support_alternative_backends.py#L34) · `nested` · L34
- [ ] <a id="scipy-signal-_support_alternative_backends-py-l36-delegate-xp-inner-wrapper"></a>[`delegate_xp.inner.wrapper`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_support_alternative_backends.py#L36) · `nested` · L36
- [ ] <a id="scipy-signal-_support_alternative_backends-py-l118-get-default-capabilities"></a>[`get_default_capabilities`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_support_alternative_backends.py#L118) · `function` · L118

<a id="file-scipy-signal-_upfirdn-py"></a>

## [`scipy/signal/_upfirdn.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py)

- [ ] <a id="scipy-signal-_upfirdn-py-l47-pad-h"></a>[`_pad_h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L47) · `function` · L47
- [ ] <a id="scipy-signal-_upfirdn-py-l67-check-mode"></a>[`_check_mode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L67) · `function` · L67
- [ ] <a id="scipy-signal-_upfirdn-py-l73-upfirdn"></a>[`_UpFIRDn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L73) · `class` · L73
- [ ] <a id="scipy-signal-_upfirdn-py-l76-upfirdn-init"></a>[`_UpFIRDn.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L76) · `method` · L76
- [ ] <a id="scipy-signal-_upfirdn-py-l91-upfirdn-apply-filter"></a>[`_UpFIRDn.apply_filter`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L91) · `method` · L91
- [ ] <a id="scipy-signal-_upfirdn-py-l108-upfirdn"></a>[`upfirdn`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn.py#L108) · `function` · L108

<a id="file-scipy-signal-_upfirdn_apply-pyx"></a>

## [`scipy/signal/_upfirdn_apply.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx)

- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l62-output-len"></a>[`_output_len`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L62) · `cython` · L62
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l84-mode-enum"></a>[`mode_enum`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L84) · `cython` · L84
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l107-extend-left"></a>[`_extend_left`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L107) · `cython` · L107
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l173-extend-right"></a>[`_extend_right`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L173) · `cython` · L173
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l234-pad-test"></a>[`_pad_test`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L234) · `cython` · L234
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l277-apply"></a>[`_apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L277) · `cython` · L277
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l317-apply-axis-inner"></a>[`_apply_axis_inner`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L317) · `cython` · L317
- [ ] <a id="scipy-signal-_upfirdn_apply-pyx-l418-apply-impl"></a>[`_apply_impl`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_upfirdn_apply.pyx#L418) · `cython` · L418

<a id="file-scipy-signal-_waveforms-py"></a>

## [`scipy/signal/_waveforms.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py)

- [ ] <a id="scipy-signal-_waveforms-py-l19-sawtooth"></a>[`sawtooth`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L19) · `function` · L19
- [ ] <a id="scipy-signal-_waveforms-py-l81-square"></a>[`square`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L81) · `function` · L81
- [ ] <a id="scipy-signal-_waveforms-py-l150-gausspulse"></a>[`gausspulse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L150) · `function` · L150
- [ ] <a id="scipy-signal-_waveforms-py-l249-chirp"></a>[`chirp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L249) · `function` · L249
- [ ] <a id="scipy-signal-_waveforms-py-l419-chirp-phase"></a>[`_chirp_phase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L419) · `function` · L419
- [ ] <a id="scipy-signal-_waveforms-py-l471-sweep-poly"></a>[`sweep_poly`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L471) · `function` · L471
- [ ] <a id="scipy-signal-_waveforms-py-l569-sweep-poly-phase"></a>[`_sweep_poly_phase`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L569) · `function` · L569
- [ ] <a id="scipy-signal-_waveforms-py-l582-unit-impulse"></a>[`unit_impulse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_waveforms.py#L582) · `function` · L582

<a id="file-scipy-signal-_wavelets-py"></a>

## [`scipy/signal/_wavelets.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_wavelets.py)

- [ ] <a id="scipy-signal-_wavelets-py-l5-ricker"></a>[`_ricker`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_wavelets.py#L5) · `function` · L5
- [ ] <a id="scipy-signal-_wavelets-py-l16-cwt"></a>[`_cwt`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_wavelets.py#L16) · `function` · L16

<a id="file-scipy-signal-_whittaker-py"></a>

## [`scipy/signal/_whittaker.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py)

- [ ] <a id="scipy-signal-_whittaker-py-l9-solveh-banded"></a>[`_solveh_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L9) · `function` · L9
- [ ] <a id="scipy-signal-_whittaker-py-l67-whittaker-henderson"></a>[`whittaker_henderson`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L67) · `function` · L67
- [ ] <a id="scipy-signal-_whittaker-py-l242-whittaker-henderson-criterion"></a>[`whittaker_henderson.criterion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L242) · `nested` · L242
- [ ] <a id="scipy-signal-_whittaker-py-l256-polynomial-fit"></a>[`_polynomial_fit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L256) · `function` · L256
- [ ] <a id="scipy-signal-_whittaker-py-l271-solve-wh-banded"></a>[`_solve_WH_banded`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L271) · `function` · L271
- [ ] <a id="scipy-signal-_whittaker-py-l372-logdet-difference-matrix"></a>[`_logdet_difference_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L372) · `function` · L372
- [ ] <a id="scipy-signal-_whittaker-py-l391-reml"></a>[`_reml`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_whittaker.py#L391) · `function` · L391

<a id="file-scipy-signal-bsplines-py"></a>

## [`scipy/signal/bsplines.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/bsplines.py)

- [ ] <a id="scipy-signal-bsplines-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/bsplines.py#L14) · `function` · L14
- [ ] <a id="scipy-signal-bsplines-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/bsplines.py#L18) · `function` · L18

<a id="file-scipy-signal-filter_design-py"></a>

## [`scipy/signal/filter_design.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/filter_design.py)

- [ ] <a id="scipy-signal-filter_design-py-l21-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/filter_design.py#L21) · `function` · L21
- [ ] <a id="scipy-signal-filter_design-py-l25-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/filter_design.py#L25) · `function` · L25

<a id="file-scipy-signal-fir_filter_design-py"></a>

## [`scipy/signal/fir_filter_design.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/fir_filter_design.py)

- [ ] <a id="scipy-signal-fir_filter_design-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/fir_filter_design.py#L14) · `function` · L14
- [ ] <a id="scipy-signal-fir_filter_design-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/fir_filter_design.py#L18) · `function` · L18

<a id="file-scipy-signal-lti_conversion-py"></a>

## [`scipy/signal/lti_conversion.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/lti_conversion.py)

- [ ] <a id="scipy-signal-lti_conversion-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/lti_conversion.py#L13) · `function` · L13
- [ ] <a id="scipy-signal-lti_conversion-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/lti_conversion.py#L17) · `function` · L17

<a id="file-scipy-signal-ltisys-py"></a>

## [`scipy/signal/ltisys.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/ltisys.py)

- [ ] <a id="scipy-signal-ltisys-py-l18-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/ltisys.py#L18) · `function` · L18
- [ ] <a id="scipy-signal-ltisys-py-l22-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/ltisys.py#L22) · `function` · L22

<a id="file-scipy-signal-signaltools-py"></a>

## [`scipy/signal/signaltools.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/signaltools.py)

- [ ] <a id="scipy-signal-signaltools-py-l20-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/signaltools.py#L20) · `function` · L20
- [ ] <a id="scipy-signal-signaltools-py-l24-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/signaltools.py#L24) · `function` · L24

<a id="file-scipy-signal-spectral-py"></a>

## [`scipy/signal/spectral.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/spectral.py)

- [ ] <a id="scipy-signal-spectral-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/spectral.py#L14) · `function` · L14
- [ ] <a id="scipy-signal-spectral-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/spectral.py#L18) · `function` · L18

<a id="file-scipy-signal-spline-py"></a>

## [`scipy/signal/spline.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/spline.py)

- [ ] <a id="scipy-signal-spline-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/spline.py#L11) · `function` · L11
- [ ] <a id="scipy-signal-spline-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/spline.py#L15) · `function` · L15

<a id="file-scipy-signal-waveforms-py"></a>

## [`scipy/signal/waveforms.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/waveforms.py)

- [ ] <a id="scipy-signal-waveforms-py-l13-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/waveforms.py#L13) · `function` · L13
- [ ] <a id="scipy-signal-waveforms-py-l17-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/waveforms.py#L17) · `function` · L17

<a id="file-scipy-signal-wavelets-py"></a>

## [`scipy/signal/wavelets.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/wavelets.py)

- [ ] <a id="scipy-signal-wavelets-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/wavelets.py#L10) · `function` · L10
- [ ] <a id="scipy-signal-wavelets-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/wavelets.py#L14) · `function` · L14
