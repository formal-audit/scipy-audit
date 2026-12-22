# `integrate.src`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`integrate/src/blaslapack_declarations.h`](#file-scipy-integrate-src-blaslapack_declarations-h) · [`integrate/src/dop.c`](#file-scipy-integrate-src-dop-c) · [`integrate/src/dop.h`](#file-scipy-integrate-src-dop-h) · [`integrate/src/lsoda.c`](#file-scipy-integrate-src-lsoda-c) · [`integrate/src/lsoda.h`](#file-scipy-integrate-src-lsoda-h) · [`integrate/src/vode.c`](#file-scipy-integrate-src-vode-c)

[`integrate/src/vode.h`](#file-scipy-integrate-src-vode-h) · [`integrate/src/zvode.c`](#file-scipy-integrate-src-zvode-c) · [`integrate/src/zvode.h`](#file-scipy-integrate-src-zvode-h)

<a id="file-scipy-integrate-src-blaslapack_declarations-h"></a>

## [`scipy/integrate/src/blaslapack_declarations.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/blaslapack_declarations.h)

- [ ] <a id="scipy-integrate-src-blaslapack_declarations-h-l10-zvode-cplx"></a>[`ZVODE_cplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/blaslapack_declarations.h#L10) · `macro` · L10
- [ ] <a id="scipy-integrate-src-blaslapack_declarations-h-l15-zvode-cplx"></a>[`ZVODE_cplx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/blaslapack_declarations.h#L15) · `macro` · L15

<a id="file-scipy-integrate-src-dop-c"></a>

## [`scipy/integrate/src/dop.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c)

- [ ] <a id="scipy-integrate-src-dop-c-l30-dopri853"></a>[`dopri853`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L30) · `c` · L30
- [ ] <a id="scipy-integrate-src-dop-c-l149-dp86co"></a>[`dp86co`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L149) · `c` · L149
- [ ] <a id="scipy-integrate-src-dop-c-l572-hinit853"></a>[`hinit853`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L572) · `c` · L572
- [ ] <a id="scipy-integrate-src-dop-c-l655-contd8"></a>[`contd8`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L655) · `c` · L655
- [ ] <a id="scipy-integrate-src-dop-c-l672-dopri5"></a>[`dopri5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L672) · `c` · L672
- [ ] <a id="scipy-integrate-src-dop-c-l783-dopcor"></a>[`dopcor`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L783) · `c` · L783
- [ ] <a id="scipy-integrate-src-dop-c-l1039-hinit"></a>[`hinit`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.c#L1039) · `c` · L1039

<a id="file-scipy-integrate-src-dop-h"></a>

## [`scipy/integrate/src/dop.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/dop.h)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-integrate-src-lsoda-c"></a>

## [`scipy/integrate/src/lsoda.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c)

- [ ] <a id="scipy-integrate-src-lsoda-c-l5-int-min"></a>[`int_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L5) · `c` · L5
- [ ] <a id="scipy-integrate-src-lsoda-c-l6-int-max"></a>[`int_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L6) · `c` · L6
- [ ] <a id="scipy-integrate-src-lsoda-c-l36-bnorm"></a>[`bnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L36) · `c` · L36
- [ ] <a id="scipy-integrate-src-lsoda-c-l73-fnorm"></a>[`fnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L73) · `c` · L73
- [ ] <a id="scipy-integrate-src-lsoda-c-l106-vmnorm"></a>[`vmnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L106) · `c` · L106
- [ ] <a id="scipy-integrate-src-lsoda-c-l160-cfode"></a>[`cfode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L160) · `c` · L160
- [ ] <a id="scipy-integrate-src-lsoda-c-l283-prja"></a>[`prja`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L283) · `c` · L283
- [ ] <a id="scipy-integrate-src-lsoda-c-l482-solsy"></a>[`solsy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L482) · `c` · L482
- [ ] <a id="scipy-integrate-src-lsoda-c-l545-stoda-first-call-init"></a>[`stoda_first_call_init`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L545) · `c` · L545
- [ ] <a id="scipy-integrate-src-lsoda-c-l589-stoda-reset"></a>[`stoda_reset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L589) · `c` · L589
- [ ] <a id="scipy-integrate-src-lsoda-c-l605-stoda-adjust-step-size"></a>[`stoda_adjust_step_size`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L605) · `c` · L605
- [ ] <a id="scipy-integrate-src-lsoda-c-l662-stoda-corrector-loop"></a>[`stoda_corrector_loop`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L662) · `c` · L662
- [ ] <a id="scipy-integrate-src-lsoda-c-l821-stoda-handle-corrector-failure"></a>[`stoda_handle_corrector_failure`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L821) · `c` · L821
- [ ] <a id="scipy-integrate-src-lsoda-c-l878-stoda-get-predicted-values"></a>[`stoda_get_predicted_values`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L878) · `c` · L878
- [ ] <a id="scipy-integrate-src-lsoda-c-l927-stoda"></a>[`stoda`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L927) · `c` · L927
- [ ] <a id="scipy-integrate-src-lsoda-c-l1467-intdy"></a>[`intdy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L1467) · `c` · L1467
- [ ] <a id="scipy-integrate-src-lsoda-c-l1528-ewset"></a>[`ewset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L1528) · `c` · L1528
- [ ] <a id="scipy-integrate-src-lsoda-c-l1574-lsoda-mark-error"></a>[`lsoda_mark_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L1574) · `c` · L1574
- [ ] <a id="scipy-integrate-src-lsoda-c-l1608-lsoda"></a>[`lsoda`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L1608) · `c` · L1608

<a id="file-scipy-integrate-src-lsoda-h"></a>

## [`scipy/integrate/src/lsoda.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.h)

- [ ] <a id="scipy-integrate-src-lsoda-h-l44-pack-lsoda-state"></a>[`pack_lsoda_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.h#L44) · `cpp` · L44
- [ ] <a id="scipy-integrate-src-lsoda-h-l51-unpack-lsoda-state"></a>[`unpack_lsoda_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.h#L51) · `cpp` · L51

<a id="file-scipy-integrate-src-vode-c"></a>

## [`scipy/integrate/src/vode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c)

- [ ] <a id="scipy-integrate-src-vode-c-l4-int-min"></a>[`int_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L4) · `c` · L4
- [ ] <a id="scipy-integrate-src-vode-c-l5-int-max"></a>[`int_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L5) · `c` · L5
- [ ] <a id="scipy-integrate-src-vode-c-l21-dvnorm"></a>[`dvnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L21) · `c` · L21
- [ ] <a id="scipy-integrate-src-vode-c-l64-dvset"></a>[`dvset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L64) · `c` · L64
- [ ] <a id="scipy-integrate-src-vode-c-l233-dvjust"></a>[`dvjust`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L233) · `c` · L233
- [ ] <a id="scipy-integrate-src-vode-c-l379-dvhin"></a>[`dvhin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L379) · `c` · L379
- [ ] <a id="scipy-integrate-src-vode-c-l506-dvindy"></a>[`dvindy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L506) · `c` · L506
- [ ] <a id="scipy-integrate-src-vode-c-l586-dvsol"></a>[`dvsol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L586) · `c` · L586
- [ ] <a id="scipy-integrate-src-vode-c-l649-dewset"></a>[`dewset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L649) · `c` · L649
- [ ] <a id="scipy-integrate-src-vode-c-l725-dvjac"></a>[`dvjac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L725) · `c` · L725
- [ ] <a id="scipy-integrate-src-vode-c-l943-dvnlsd"></a>[`dvnlsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L943) · `c` · L943
- [ ] <a id="scipy-integrate-src-vode-c-l1191-dvstep"></a>[`dvstep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L1191) · `c` · L1191
- [ ] <a id="scipy-integrate-src-vode-c-l1766-dvode-set-optional-output"></a>[`dvode_set_optional_output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L1766) · `c` · L1766
- [ ] <a id="scipy-integrate-src-vode-c-l1811-dvode"></a>[`dvode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.c#L1811) · `c` · L1811

<a id="file-scipy-integrate-src-vode-h"></a>

## [`scipy/integrate/src/vode.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.h)

- [ ] <a id="scipy-integrate-src-vode-h-l43-pack-vode-state"></a>[`pack_vode_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.h#L43) · `cpp` · L43
- [ ] <a id="scipy-integrate-src-vode-h-l50-unpack-vode-state"></a>[`unpack_vode_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/vode.h#L50) · `cpp` · L50

<a id="file-scipy-integrate-src-zvode-c"></a>

## [`scipy/integrate/src/zvode.c`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c)

- [ ] <a id="scipy-integrate-src-zvode-c-l7-int-min"></a>[`int_min`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L7) · `c` · L7
- [ ] <a id="scipy-integrate-src-zvode-c-l8-int-max"></a>[`int_max`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L8) · `c` · L8
- [ ] <a id="scipy-integrate-src-zvode-c-l24-zvnorm"></a>[`zvnorm`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L24) · `c` · L24
- [ ] <a id="scipy-integrate-src-zvode-c-l71-zvset"></a>[`zvset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L71) · `c` · L71
- [ ] <a id="scipy-integrate-src-zvode-c-l239-zvjust"></a>[`zvjust`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L239) · `c` · L239
- [ ] <a id="scipy-integrate-src-zvode-c-l414-zvhin"></a>[`zvhin`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L414) · `c` · L414
- [ ] <a id="scipy-integrate-src-zvode-c-l552-zvindy"></a>[`zvindy`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L552) · `c` · L552
- [ ] <a id="scipy-integrate-src-zvode-c-l647-zvsol"></a>[`zvsol`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L647) · `c` · L647
- [ ] <a id="scipy-integrate-src-zvode-c-l726-zewset"></a>[`zewset`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L726) · `c` · L726
- [ ] <a id="scipy-integrate-src-zvode-c-l804-zvjac"></a>[`zvjac`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L804) · `c` · L804
- [ ] <a id="scipy-integrate-src-zvode-c-l1117-zvnlsd"></a>[`zvnlsd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L1117) · `c` · L1117
- [ ] <a id="scipy-integrate-src-zvode-c-l1418-zvstep"></a>[`zvstep`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L1418) · `c` · L1418
- [ ] <a id="scipy-integrate-src-zvode-c-l2037-zvode-set-optional-output"></a>[`zvode_set_optional_output`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L2037) · `c` · L2037
- [ ] <a id="scipy-integrate-src-zvode-c-l2093-zvode"></a>[`zvode`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.c#L2093) · `c` · L2093

<a id="file-scipy-integrate-src-zvode-h"></a>

## [`scipy/integrate/src/zvode.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.h)

- [ ] <a id="scipy-integrate-src-zvode-h-l43-pack-zvode-state"></a>[`pack_zvode_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.h#L43) · `cpp` · L43
- [ ] <a id="scipy-integrate-src-zvode-h-l50-unpack-zvode-state"></a>[`unpack_zvode_state`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.h#L50) · `cpp` · L50
- [ ] <a id="scipy-integrate-src-zvode-h-l64-cmplx-add"></a>[`CMPLX_ADD`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.h#L64) · `cpp` · L64
- [ ] <a id="scipy-integrate-src-zvode-h-l71-cmplx-sub"></a>[`CMPLX_SUB`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.h#L71) · `cpp` · L71
- [ ] <a id="scipy-integrate-src-zvode-h-l78-cmplx-div"></a>[`CMPLX_DIV`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/zvode.h#L78) · `cpp` · L78
