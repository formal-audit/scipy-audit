# `stats.levy-stable`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`stats/_levy_stable/__init__.py`](#file-scipy-stats-_levy_stable-__init__-py) · [`stats/_levy_stable/c_src/levyst.c`](#file-scipy-stats-_levy_stable-c_src-levyst-c) · [`stats/_levy_stable/c_src/levyst.h`](#file-scipy-stats-_levy_stable-c_src-levyst-h) · [`stats/_levy_stable/levyst.pyx`](#file-scipy-stats-_levy_stable-levyst-pyx)

<a id="file-scipy-stats-_levy_stable-__init__-py"></a>

## [`scipy/stats/_levy_stable/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py)

- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l46-phi-z0"></a>[`_Phi_Z0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L46) · `function` · L46
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l54-phi-z1"></a>[`_Phi_Z1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L54) · `function` · L54
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l62-cf"></a>[`_cf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L62) · `function` · L62
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l73-pdf-single-value-cf-integrate"></a>[`_pdf_single_value_cf_integrate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L73) · `function` · L73
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l81-pdf-single-value-cf-integrate-integrand1"></a>[`_pdf_single_value_cf_integrate.integrand1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L81) · `nested` · L81
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l88-pdf-single-value-cf-integrate-integrand2"></a>[`_pdf_single_value_cf_integrate.integrand2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L88) · `nested` · L88
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l131-nolan-round-x-near-zeta"></a>[`_nolan_round_x_near_zeta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L131) · `function` · L131
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l150-nolan-round-difficult-input"></a>[`_nolan_round_difficult_input`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L150) · `function` · L150
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l171-pdf-single-value-piecewise-z1"></a>[`_pdf_single_value_piecewise_Z1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L171) · `function` · L171
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l181-pdf-single-value-piecewise-z0"></a>[`_pdf_single_value_piecewise_Z0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L181) · `function` · L181
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l223-pdf-single-value-piecewise-post-rounding-z0"></a>[`_pdf_single_value_piecewise_post_rounding_Z0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L223) · `function` · L223
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l259-pdf-single-value-piecewise-post-rounding-z0-integrand"></a>[`_pdf_single_value_piecewise_post_rounding_Z0.integrand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L259) · `nested` · L259
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l268-pdf-single-value-piecewise-post-rounding-z0-lambda-13"></a>[`_pdf_single_value_piecewise_post_rounding_Z0.<lambda:13>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L268) · `lambda` · L268
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l280-pdf-single-value-piecewise-post-rounding-z0-lambda-29"></a>[`_pdf_single_value_piecewise_post_rounding_Z0.<lambda:29>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L280) · `lambda` · L280
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l306-cdf-single-value-piecewise-z1"></a>[`_cdf_single_value_piecewise_Z1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L306) · `function` · L306
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l316-cdf-single-value-piecewise-z0"></a>[`_cdf_single_value_piecewise_Z0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L316) · `function` · L316
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l351-cdf-single-value-piecewise-post-rounding-z0"></a>[`_cdf_single_value_piecewise_post_rounding_Z0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L351) · `function` · L351
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l386-cdf-single-value-piecewise-post-rounding-z0-integrand"></a>[`_cdf_single_value_piecewise_post_rounding_Z0.integrand`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L386) · `nested` · L386
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l429-rvs-z1"></a>[`_rvs_Z1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L429) · `function` · L429
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l433-rvs-z1-alpha1func"></a>[`_rvs_Z1.alpha1func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L433) · `nested` · L433
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l443-rvs-z1-beta0func"></a>[`_rvs_Z1.beta0func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L443) · `nested` · L443
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l450-rvs-z1-otherwise"></a>[`_rvs_Z1.otherwise`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L450) · `nested` · L450
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l465-rvs-z1-alphanot1func"></a>[`_rvs_Z1.alphanot1func`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L465) · `nested` · L465
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l485-fitstart-s0"></a>[`_fitstart_S0`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L485) · `function` · L485
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l499-fitstart-s1"></a>[`_fitstart_S1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L499) · `function` · L499
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l598-fitstart-s1-psi-1-1"></a>[`_fitstart_S1.psi_1_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L598) · `nested` · L598
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l605-fitstart-s1-psi-2-1"></a>[`_fitstart_S1.psi_2_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L605) · `nested` · L605
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l612-fitstart-s1-phi-3-1"></a>[`_fitstart_S1.phi_3_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L612) · `nested` · L612
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l618-fitstart-s1-phi-5-1"></a>[`_fitstart_S1.phi_5_1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L618) · `nested` · L618
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l645-levy-stable-gen"></a>[`levy_stable_gen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L645) · `class` · L645
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l827-levy-stable-gen-call"></a>[`levy_stable_gen.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L827) · `method` · L827
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l832-levy-stable-gen-argcheck"></a>[`levy_stable_gen._argcheck`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L832) · `method` · L832
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l835-levy-stable-gen-shape-info"></a>[`levy_stable_gen._shape_info`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L835) · `method` · L835
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l840-levy-stable-gen-parameterization"></a>[`levy_stable_gen._parameterization`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L840) · `method` · L840
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l850-levy-stable-gen-rvs"></a>[`levy_stable_gen.rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L850) · `method` · L850
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l871-levy-stable-gen-rvs"></a>[`levy_stable_gen._rvs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L871) · `method` · L871
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l875-levy-stable-gen-pdf"></a>[`levy_stable_gen.pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L875) · `method` · L875
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l912-levy-stable-gen-pdf"></a>[`levy_stable_gen._pdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L912) · `method` · L912
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1008-levy-stable-gen-pdf-lambda-21"></a>[`levy_stable_gen._pdf.<lambda:21>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1008) · `lambda` · L1008
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1021-levy-stable-gen-cdf"></a>[`levy_stable_gen.cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1021) · `method` · L1021
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1059-levy-stable-gen-cdf"></a>[`levy_stable_gen._cdf`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1059) · `method` · L1059
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1133-levy-stable-gen-cdf-lambda-21"></a>[`levy_stable_gen._cdf.<lambda:21>`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1133) · `lambda` · L1133
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1147-levy-stable-gen-fitstart"></a>[`levy_stable_gen._fitstart`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1147) · `method` · L1147
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1154-levy-stable-gen-stats"></a>[`levy_stable_gen._stats`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1154) · `method` · L1154
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1174-pdf-from-cf-with-fft"></a>[`pdf_from_cf_with_fft`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1174) · `function` · L1174
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1240-levy-stable-frozen"></a>[`levy_stable_frozen`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1240) · `class` · L1240
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1242-levy-stable-frozen-parameterization"></a>[`levy_stable_frozen.parameterization`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1242) · `method` · L1242
- [ ] <a id="scipy-stats-_levy_stable-__init__-py-l1246-levy-stable-frozen-parameterization"></a>[`levy_stable_frozen.parameterization`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/__init__.py#L1246) · `method` · L1246

<a id="file-scipy-stats-_levy_stable-c_src-levyst-c"></a>

## [`scipy/stats/_levy_stable/c_src/levyst.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/c_src/levyst.c)

- [ ] <a id="scipy-stats-_levy_stable-c_src-levyst-c-l24-g-alpha-ne-one"></a>[`g_alpha_ne_one`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/c_src/levyst.c#L24) · `c` · L24
- [ ] <a id="scipy-stats-_levy_stable-c_src-levyst-c-l56-g-alpha-eq-one"></a>[`g_alpha_eq_one`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/c_src/levyst.c#L56) · `c` · L56
- [ ] <a id="scipy-stats-_levy_stable-c_src-levyst-c-l74-nolan-precan"></a>[`nolan_precan`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/c_src/levyst.c#L74) · `c` · L74

<a id="file-scipy-stats-_levy_stable-c_src-levyst-h"></a>

## [`scipy/stats/_levy_stable/c_src/levyst.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/c_src/levyst.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-stats-_levy_stable-levyst-pyx"></a>

## [`scipy/stats/_levy_stable/levyst.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx)

- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l22-nolan"></a>[`Nolan`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L22) · `class` · L22
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l25-nolan-init"></a>[`Nolan.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L25) · `cython` · L25
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l28-nolan-g"></a>[`Nolan.g`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L28) · `cython` · L28
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l31-nolan-zeta"></a>[`Nolan.zeta`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L31) · `cython` · L31
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l35-nolan-xi"></a>[`Nolan.xi`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L35) · `cython` · L35
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l39-nolan-c1"></a>[`Nolan.c1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L39) · `cython` · L39
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l43-nolan-c2"></a>[`Nolan.c2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L43) · `cython` · L43
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l47-nolan-c3"></a>[`Nolan.c3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L47) · `cython` · L47
- [ ] <a id="scipy-stats-_levy_stable-levyst-pyx-l51-nolan-dealloc"></a>[`Nolan.__dealloc__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_levy_stable/levyst.pyx#L51) · `cython` · L51
