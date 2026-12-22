# MATLAB® file utilities (scipy.io.matlab)

[All topics](../README.md) · [`scipy.io`](io.md#io) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/io.matlab.html) · [Audit guide](../guide.md)

Check shape and class mappings for numeric, character, cell, struct and sparse data. Record MAT version and reader flags.

[Import paths](#section-import-paths) · [File version](#section-file-version) · [MATLAB types and diagnostics](#section-matlab-types-and-diagnostics) · [Reading and writing](#section-reading-and-writing)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="io-matlab"></a>[`scipy.io.matlab`](https://docs.scipy.org/doc/scipy-1.18.0/reference/io.matlab.html#module-scipy.io.matlab)

<a id="section-file-version"></a>

## File version

- [ ] <a id="io-matlab-matfile-version"></a>[`scipy.io.matlab.matfile_version`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.matfile_version.html#scipy.io.matlab.matfile_version) Compare format detection with known headers in each supported byte order. [Format](../interfaces/files.md#io-matlab-matfile-version-mat-v4)
- [ ] <a id="io-matlab-matreaderror"></a>[`scipy.io.matlab.MatReadError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatReadError.html#scipy.io.matlab.MatReadError) Distinguish a failed variable read from a recoverable warning. [Members](../objects/io.matlab/MatReadError.md)
- [ ] <a id="io-matlab-matreadwarning"></a>[`scipy.io.matlab.MatReadWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatReadWarning.html#scipy.io.matlab.MatReadWarning) Distinguish a failed variable read from a recoverable warning. [Members](../objects/io.matlab/MatReadWarning.md)
- [ ] <a id="io-matlab-matwriteerror"></a>[`scipy.io.matlab.MatWriteError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatWriteError.html#scipy.io.matlab.MatWriteError) Verify reporting for unsupported representations and omitted names. [Members](../objects/io.matlab/MatWriteError.md)
- [ ] <a id="io-matlab-matwritewarning"></a>[`scipy.io.matlab.MatWriteWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatWriteWarning.html#scipy.io.matlab.MatWriteWarning) Verify reporting for unsupported representations and omitted names. [Members](../objects/io.matlab/MatWriteWarning.md)
- [ ] <a id="io-matlab-mat-struct"></a>[`scipy.io.matlab.mat_struct`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.mat_struct.html#scipy.io.matlab.mat_struct) Check type identity and stored fields when loading structured MATLAB values.
- [ ] <a id="io-matlab-varmats-from-mat"></a>[`scipy.io.matlab.varmats_from_mat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.varmats_from_mat.html#scipy.io.matlab.varmats_from_mat) Reassemble the per-variable streams and verify names and data against the original file.

<a id="section-matlab-types-and-diagnostics"></a>

## MATLAB types and diagnostics

- [ ] <a id="io-matlab-matlabobject"></a>[`scipy.io.matlab.MatlabObject`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatlabObject.html#scipy.io.matlab.MatlabObject) Check type identity and stored fields when loading structured MATLAB values. [Members](../objects/io.matlab/MatlabObject.md)
- [ ] <a id="io-matlab-matlabopaque"></a>[`scipy.io.matlab.MatlabOpaque`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatlabOpaque.html#scipy.io.matlab.MatlabOpaque) Check type identity and stored fields when loading structured MATLAB values. [Members](../objects/io.matlab/MatlabOpaque.md)
- [ ] <a id="io-matlab-matlabfunction"></a>[`scipy.io.matlab.MatlabFunction`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.MatlabFunction.html#scipy.io.matlab.MatlabFunction) Check type identity and stored fields when loading structured MATLAB values. [Members](../objects/io.matlab/MatlabFunction.md)

<a id="section-reading-and-writing"></a>

## Reading and writing

- [ ] <a id="io-matlab-loadmat"></a>[`scipy.io.matlab.loadmat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.loadmat.html#scipy.io.matlab.loadmat) Alias of [`scipy.io.loadmat`](io.md#io-loadmat). [Format](../interfaces/files.md#io-loadmat-mat-v4) · [Inputs](../interfaces/inputs.md#io-loadmat-byte-order) · [Results](../interfaces/results/io.md#io-loadmat-result-globals)
- [ ] <a id="io-matlab-savemat"></a>[`scipy.io.matlab.savemat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.savemat.html#scipy.io.matlab.savemat) Alias of [`scipy.io.savemat`](io.md#io-savemat). [Format](../interfaces/files.md#io-savemat-mat-v4) · [Options](../interfaces/modes/io.md#io-savemat-format-4)
- [ ] <a id="io-matlab-whosmat"></a>[`scipy.io.matlab.whosmat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.matlab.whosmat.html#scipy.io.matlab.whosmat) Alias of [`scipy.io.whosmat`](io.md#io-whosmat). [Format](../interfaces/files.md#io-whosmat-mat-v4) · [Options](../interfaces/modes/io.md#io-whosmat-byte-order) · [Results](../interfaces/results/io.md#io-whosmat-result-i)
