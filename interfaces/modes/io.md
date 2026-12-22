# Parameter choices for `scipy.io`

[All topics](../../README.md) · [Audit guide](../../guide.md)

[Choices by topic](README.md) · [Evidence](../choices.csv) · [Comparison sites](../comparisons.csv)

A value from an implementation comparison may be internal or rejected. Check the surrounding branch and the public documentation before treating it as accepted input.

[scipy.io.FortranFile](#section-io-fortranfile) · [scipy.io.FortranFile.__init__](#section-io-fortranfile-init) · [scipy.io.mmwrite](#section-io-mmwrite) · [scipy.io.netcdf_file](#section-io-netcdf-file) · [scipy.io.netcdf_file.__init__](#section-io-netcdf-file-init) · [scipy.io.savemat](#section-io-savemat) · [scipy.io.whosmat](#section-io-whosmat)

<a id="section-io-fortranfile"></a>

## [`scipy.io.FortranFile`](../../reference/io.md#io-fortranfile)

- [ ] <a id="io-fortranfile-mode-r"></a>[`scipy.io.FortranFile(mode='r')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.FortranFile.html#scipy.io.FortranFile) · declaration
- [ ] <a id="io-fortranfile-mode-rw"></a>[`scipy.io.FortranFile(mode='rw')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fortran.py#L117) · comparison · Implementation spelling
- [ ] <a id="io-fortranfile-mode-w"></a>[`scipy.io.FortranFile(mode='w')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.FortranFile.html#scipy.io.FortranFile) · declaration

<a id="section-io-fortranfile-init"></a>

## [`scipy.io.FortranFile.__init__`](../../objects/io/FortranFile.md#io-fortranfile-init)

- [ ] <a id="io-fortranfile-init-mode-rw"></a>[`scipy.io.FortranFile.__init__(mode='rw')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fortran.py#L117) · comparison · Implementation spelling

<a id="section-io-mmwrite"></a>

## [`scipy.io.mmwrite`](../../reference/io.md#io-mmwrite)

- [ ] <a id="io-mmwrite-symmetry-auto"></a>[`scipy.io.mmwrite(symmetry='AUTO')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.mmwrite.html#scipy.io.mmwrite) · comparison · condition
- [ ] <a id="io-mmwrite-symmetry-general"></a>[`scipy.io.mmwrite(symmetry='general')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L546) · comparison · Implementation spelling

<a id="section-io-netcdf-file"></a>

## [`scipy.io.netcdf_file`](../../reference/io.md#io-netcdf-file)

- [ ] <a id="io-netcdf-file-mode-a"></a>[`scipy.io.netcdf_file(mode='a')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_file.html#scipy.io.netcdf_file) · comparison · declaration
- [ ] <a id="io-netcdf-file-mode-r"></a>[`scipy.io.netcdf_file(mode='r')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_file.html#scipy.io.netcdf_file) · comparison · declaration
- [ ] <a id="io-netcdf-file-mode-ra"></a>[`scipy.io.netcdf_file(mode='ra')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L276) · comparison · Implementation spelling
- [ ] <a id="io-netcdf-file-mode-rwa"></a>[`scipy.io.netcdf_file(mode='rwa')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L235) · comparison · Implementation spelling
- [ ] <a id="io-netcdf-file-mode-w"></a>[`scipy.io.netcdf_file(mode='w')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_file.html#scipy.io.netcdf_file) · declaration
- [ ] <a id="io-netcdf-file-version-1"></a>[`scipy.io.netcdf_file(version=1)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_file.html#scipy.io.netcdf_file) · declaration
- [ ] <a id="io-netcdf-file-version-2"></a>[`scipy.io.netcdf_file(version=2)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_file.html#scipy.io.netcdf_file) · declaration

<a id="section-io-netcdf-file-init"></a>

## [`scipy.io.netcdf_file.__init__`](../../objects/io/netcdf_file.md#io-netcdf-file-init)

- [ ] <a id="io-netcdf-file-init-mode-a"></a>[`scipy.io.netcdf_file.__init__(mode='a')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L247) · comparison · Implementation spelling
- [ ] <a id="io-netcdf-file-init-mode-r"></a>[`scipy.io.netcdf_file.__init__(mode='r')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L252) · comparison · Implementation spelling
- [ ] <a id="io-netcdf-file-init-mode-ra"></a>[`scipy.io.netcdf_file.__init__(mode='ra')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L276) · comparison · Implementation spelling
- [ ] <a id="io-netcdf-file-init-mode-rwa"></a>[`scipy.io.netcdf_file.__init__(mode='rwa')`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L235) · comparison · Implementation spelling

<a id="section-io-savemat"></a>

## [`scipy.io.savemat`](../../reference/io.md#io-savemat)

- [ ] <a id="io-savemat-format-4"></a>[`scipy.io.savemat(format=4)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.savemat.html#scipy.io.savemat) · comparison · declaration
- [ ] <a id="io-savemat-format-5"></a>[`scipy.io.savemat(format=5)`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.savemat.html#scipy.io.savemat) · comparison · declaration
- [ ] <a id="io-savemat-oned-as-column"></a>[`scipy.io.savemat(oned_as='column')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.savemat.html#scipy.io.savemat) · declaration
- [ ] <a id="io-savemat-oned-as-row"></a>[`scipy.io.savemat(oned_as='row')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.savemat.html#scipy.io.savemat) · declaration

<a id="section-io-whosmat"></a>

## [`scipy.io.whosmat`](../../reference/io.md#io-whosmat)

- [ ] <a id="io-whosmat-byte-order"></a>[`scipy.io.whosmat(byte_order='=')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.whosmat.html#scipy.io.whosmat) · description
- [ ] <a id="io-whosmat-byte-order-big"></a>[`scipy.io.whosmat(byte_order='BIG')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.whosmat.html#scipy.io.whosmat) · description
- [ ] <a id="io-whosmat-byte-order-little"></a>[`scipy.io.whosmat(byte_order='little')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.whosmat.html#scipy.io.whosmat) · description
- [ ] <a id="io-whosmat-byte-order-native"></a>[`scipy.io.whosmat(byte_order='native')`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.whosmat.html#scipy.io.whosmat) · description
