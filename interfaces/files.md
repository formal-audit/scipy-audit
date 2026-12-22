# File formats and data access

[All topics](../README.md) · [Audit guide](../guide.md)

[MAT](#section-mat) · [NetCDF3](#section-netcdf3) · [WAV](#section-wav) · [Matrix Market](#section-matrix-market) · [Harwell-Boeing](#section-harwell-boeing) · [Fortran records](#section-fortran-records) · [ARFF](#section-arff) · [IDL SAVE](#section-idl-save) · [Sparse NPZ](#section-sparse-npz) · [Dataset registry](#section-dataset-registry)

<a id="section-mat"></a>

## MAT

- [ ] <a id="io-savemat-mat-v4"></a>[`scipy.io.savemat [MAT v4]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L273) · shape, class and variable names
- [ ] <a id="io-loadmat-mat-v4"></a>[`scipy.io.loadmat [MAT v4]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L82) · shape, class and variable names
- [ ] <a id="io-whosmat-mat-v4"></a>[`scipy.io.whosmat [MAT v4]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L343) · shape, class and variable names
- [ ] <a id="io-matlab-matfile-version-mat-v4"></a>[`scipy.io.matlab.matfile_version [MAT v4]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L183) · shape, class and variable names
- [ ] <a id="io-savemat-mat-v5"></a>[`scipy.io.savemat [MAT v5]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L273) · shape, class and variable names
- [ ] <a id="io-loadmat-mat-v5"></a>[`scipy.io.loadmat [MAT v5]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L82) · shape, class and variable names
- [ ] <a id="io-whosmat-mat-v5"></a>[`scipy.io.whosmat [MAT v5]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L343) · shape, class and variable names
- [ ] <a id="io-matlab-matfile-version-mat-v5"></a>[`scipy.io.matlab.matfile_version [MAT v5]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L183) · shape, class and variable names

<a id="section-netcdf3"></a>

## NetCDF3

- [ ] <a id="io-netcdf-file-netcdf3-version-1"></a>[`scipy.io.netcdf_file [NetCDF3 version 1]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L95) · dimensions, variables and attributes
- [ ] <a id="io-netcdf-variable-netcdf3-version-1"></a>[`scipy.io.netcdf_variable [NetCDF3 version 1]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L805) · dimensions, variables and attributes
- [ ] <a id="io-netcdf-file-netcdf3-version-2"></a>[`scipy.io.netcdf_file [NetCDF3 version 2]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L95) · dimensions, variables and attributes
- [ ] <a id="io-netcdf-variable-netcdf3-version-2"></a>[`scipy.io.netcdf_variable [NetCDF3 version 2]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_netcdf.py#L805) · dimensions, variables and attributes

<a id="section-wav"></a>

## WAV

- [ ] <a id="io-wavfile-write-wav-uint8"></a>[`scipy.io.wavfile.write [WAV uint8]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L789) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-read-wav-uint8"></a>[`scipy.io.wavfile.read [WAV uint8]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L615) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-write-wav-int16"></a>[`scipy.io.wavfile.write [WAV int16]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L789) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-read-wav-int16"></a>[`scipy.io.wavfile.read [WAV int16]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L615) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-write-wav-int32"></a>[`scipy.io.wavfile.write [WAV int32]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L789) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-read-wav-int32"></a>[`scipy.io.wavfile.read [WAV int32]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L615) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-write-wav-int64"></a>[`scipy.io.wavfile.write [WAV int64]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L789) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-read-wav-int64"></a>[`scipy.io.wavfile.read [WAV int64]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L615) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-write-wav-float32"></a>[`scipy.io.wavfile.write [WAV float32]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L789) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-read-wav-float32"></a>[`scipy.io.wavfile.read [WAV float32]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L615) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-write-wav-float64"></a>[`scipy.io.wavfile.write [WAV float64]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L789) · sample rate, channel order and dtype
- [ ] <a id="io-wavfile-read-wav-float64"></a>[`scipy.io.wavfile.read [WAV float64]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/wavfile.py#L615) · sample rate, channel order and dtype

<a id="section-matrix-market"></a>

## Matrix Market

- [ ] <a id="io-mmwrite-matrix-market-array"></a>[`scipy.io.mmwrite [Matrix Market array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L399) · storage, shape and nonzero values
- [ ] <a id="io-mminfo-matrix-market-array"></a>[`scipy.io.mminfo [Matrix Market array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L561) · storage, shape and nonzero values
- [ ] <a id="io-mmread-matrix-market-array"></a>[`scipy.io.mmread [Matrix Market array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L301) · storage, shape and nonzero values
- [ ] <a id="io-mmwrite-matrix-market-coordinate"></a>[`scipy.io.mmwrite [Matrix Market coordinate]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L399) · storage, shape and nonzero values
- [ ] <a id="io-mminfo-matrix-market-coordinate"></a>[`scipy.io.mminfo [Matrix Market coordinate]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L561) · storage, shape and nonzero values
- [ ] <a id="io-mmread-matrix-market-coordinate"></a>[`scipy.io.mmread [Matrix Market coordinate]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fast_matrix_market/__init__.py#L301) · storage, shape and nonzero values

<a id="section-harwell-boeing"></a>

## Harwell-Boeing

- [ ] <a id="io-hb-write-harwell-boeing"></a>[`scipy.io.hb_write [Harwell-Boeing]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_harwell_boeing/hb.py#L541) · assembled matrix indices and data
- [ ] <a id="io-hb-read-harwell-boeing"></a>[`scipy.io.hb_read [Harwell-Boeing]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_harwell_boeing/hb.py#L466) · assembled matrix indices and data

<a id="section-fortran-records"></a>

## Fortran records

- [ ] <a id="io-fortranfile-fortran-records-little-endian"></a>[`scipy.io.FortranFile [Fortran records little endian]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fortran.py#L33) · record markers and payload byte order
- [ ] <a id="io-fortranfile-fortran-records-big-endian"></a>[`scipy.io.FortranFile [Fortran records big endian]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_fortran.py#L33) · record markers and payload byte order

<a id="section-arff"></a>

## ARFF

- [ ] <a id="io-arff-loadarff-arff"></a>[`scipy.io.arff.loadarff [ARFF]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/arff/_arffread.py#L749) · field order, labels and missing data
- [ ] <a id="io-arff-metadata-arff"></a>[`scipy.io.arff.MetaData [ARFF]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/arff/_arffread.py#L667) · field order, labels and missing data

<a id="section-idl-save"></a>

## IDL SAVE

- [ ] <a id="io-readsav-idl-save"></a>[`scipy.io.readsav [IDL SAVE]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/_idl.py#L677) · scalar byte in the SciPy sample

<a id="section-sparse-npz"></a>

## Sparse NPZ

- [ ] <a id="sparse-save-npz-npz-coo-array"></a>[`scipy.sparse.save_npz [NPZ coo array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array col data format row shape
- [ ] <a id="sparse-load-npz-npz-coo-array"></a>[`scipy.sparse.load_npz [NPZ coo array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array col data format row shape
- [ ] <a id="sparse-save-npz-npz-coo-matrix"></a>[`scipy.sparse.save_npz [NPZ coo matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · col data format row shape
- [ ] <a id="sparse-load-npz-npz-coo-matrix"></a>[`scipy.sparse.load_npz [NPZ coo matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · col data format row shape
- [ ] <a id="sparse-save-npz-npz-csc-array"></a>[`scipy.sparse.save_npz [NPZ csc array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array data format indices indptr shape
- [ ] <a id="sparse-load-npz-npz-csc-array"></a>[`scipy.sparse.load_npz [NPZ csc array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array data format indices indptr shape
- [ ] <a id="sparse-save-npz-npz-csc-matrix"></a>[`scipy.sparse.save_npz [NPZ csc matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · data format indices indptr shape
- [ ] <a id="sparse-load-npz-npz-csc-matrix"></a>[`scipy.sparse.load_npz [NPZ csc matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · data format indices indptr shape
- [ ] <a id="sparse-save-npz-npz-csr-array"></a>[`scipy.sparse.save_npz [NPZ csr array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array data format indices indptr shape
- [ ] <a id="sparse-load-npz-npz-csr-array"></a>[`scipy.sparse.load_npz [NPZ csr array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array data format indices indptr shape
- [ ] <a id="sparse-save-npz-npz-csr-matrix"></a>[`scipy.sparse.save_npz [NPZ csr matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · data format indices indptr shape
- [ ] <a id="sparse-load-npz-npz-csr-matrix"></a>[`scipy.sparse.load_npz [NPZ csr matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · data format indices indptr shape
- [ ] <a id="sparse-save-npz-npz-bsr-array"></a>[`scipy.sparse.save_npz [NPZ bsr array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array data format indices indptr shape
- [ ] <a id="sparse-load-npz-npz-bsr-array"></a>[`scipy.sparse.load_npz [NPZ bsr array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array data format indices indptr shape
- [ ] <a id="sparse-save-npz-npz-bsr-matrix"></a>[`scipy.sparse.save_npz [NPZ bsr matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · data format indices indptr shape
- [ ] <a id="sparse-load-npz-npz-bsr-matrix"></a>[`scipy.sparse.load_npz [NPZ bsr matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · data format indices indptr shape
- [ ] <a id="sparse-save-npz-npz-dia-array"></a>[`scipy.sparse.save_npz [NPZ dia array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array data format offsets shape
- [ ] <a id="sparse-load-npz-npz-dia-array"></a>[`scipy.sparse.load_npz [NPZ dia array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array data format offsets shape
- [ ] <a id="sparse-save-npz-npz-dia-matrix"></a>[`scipy.sparse.save_npz [NPZ dia matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · data format offsets shape
- [ ] <a id="sparse-load-npz-npz-dia-matrix"></a>[`scipy.sparse.load_npz [NPZ dia matrix]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · data format offsets shape
- [ ] <a id="sparse-save-npz-npz-coo-1d-array"></a>[`scipy.sparse.save_npz [NPZ coo 1D array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array coords data format shape
- [ ] <a id="sparse-load-npz-npz-coo-1d-array"></a>[`scipy.sparse.load_npz [NPZ coo 1D array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array coords data format shape
- [ ] <a id="sparse-save-npz-npz-coo-3d-array"></a>[`scipy.sparse.save_npz [NPZ coo 3D array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L11) · _is_array coords data format shape
- [ ] <a id="sparse-load-npz-npz-coo-3d-array"></a>[`scipy.sparse.load_npz [NPZ coo 3D array]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/sparse/_matrix_io.py#L84) · _is_array coords data format shape

<a id="section-dataset-registry"></a>

## Dataset registry

- [ ] <a id="datasets-ascent-ascent-dat"></a>[`scipy.datasets.ascent [ascent.dat]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_registry.py#L9) · Check cache behavior and the release digest
- [ ] <a id="datasets-electrocardiogram-ecg-dat"></a>[`scipy.datasets.electrocardiogram [ecg.dat]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_registry.py#L10) · Check cache behavior and the release digest
- [ ] <a id="datasets-face-face-dat"></a>[`scipy.datasets.face [face.dat]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/datasets/_registry.py#L11) · Check cache behavior and the release digest
