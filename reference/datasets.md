# Datasets (scipy.datasets)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/datasets.html) · [Audit guide](../guide.md)

Check a cold cache, an intact local copy and a failed download. Verify array shape, dtype, provenance and cache selection.

[Import paths](#section-import-paths) · [Dataset Methods](#section-dataset-methods) · [Utility Methods](#section-utility-methods)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="datasets"></a>[`scipy.datasets`](https://docs.scipy.org/doc/scipy-1.18.0/reference/datasets.html#module-scipy.datasets)

<a id="section-dataset-methods"></a>

## Dataset Methods

- [ ] <a id="datasets-ascent"></a>[`scipy.datasets.ascent`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.datasets.ascent.html#scipy.datasets.ascent) Verify orientation, pixel range, shape and dtype against the source image. [Array API](../interfaces/dispatch.md#datasets-ascent-array-api) · [Format](../interfaces/files.md#datasets-ascent-ascent-dat)
- [ ] <a id="datasets-face"></a>[`scipy.datasets.face`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.datasets.face.html#scipy.datasets.face) Compare color channels and the grayscale conversion using identical pixels. [Array API](../interfaces/dispatch.md#datasets-face-array-api) · [Format](../interfaces/files.md#datasets-face-face-dat)
- [ ] <a id="datasets-electrocardiogram"></a>[`scipy.datasets.electrocardiogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.datasets.electrocardiogram.html#scipy.datasets.electrocardiogram) Verify sample order, sampling interval and amplitude conversion against the stored signal. [Array API](../interfaces/dispatch.md#datasets-electrocardiogram-array-api) · [Format](../interfaces/files.md#datasets-electrocardiogram-ecg-dat)

<a id="section-utility-methods"></a>

## Utility Methods

- [ ] <a id="datasets-download-all"></a>[`scipy.datasets.download_all`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.datasets.download_all.html#scipy.datasets.download_all) Inspect destinations, checksums and cache reuse with an isolated data directory. [Command](../interfaces/commands.md#python-m-scipy-datasets-download-all-path) · [Array API](../interfaces/dispatch.md#datasets-download-all-array-api)
- [ ] <a id="datasets-clear-cache"></a>[`scipy.datasets.clear_cache`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.datasets.clear_cache.html#scipy.datasets.clear_cache) Verify which managed paths a selection targets using a disposable fixture. [Array API](../interfaces/dispatch.md#datasets-clear-cache-array-api) · [Forms](../interfaces/variants.md#datasets-clear-cache-datasets-callback)
