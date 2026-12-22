# Input and output (scipy.io)

[All topics](../README.md) · [`scipy`](main_namespace.md#scipy) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/io.html) · [Audit guide](../guide.md)

[`scipy.io.matlab`](io.matlab.md)

Use small hand-built files and independent readers. Check byte order, dtype, shape, stream position and ownership on success and failure.

[Import paths](#section-import-paths) · [MATLAB® files](#section-matlab-files) · [IDL® files](#section-idl-files) · [Matrix Market files](#section-matrix-market-files) · [Unformatted Fortran files](#section-unformatted-fortran-files) · [Netcdf](#section-netcdf) · [Harwell-Boeing files](#section-harwell-boeing-files) · [Wav sound files (scipy.io.wavfile)](#section-wav-sound-files-scipy-io-wavfile) · [Arff files (scipy.io.arff)](#section-arff-files-scipy-io-arff)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="io"></a>[`scipy.io`](https://docs.scipy.org/doc/scipy-1.18.0/reference/io.html#module-scipy.io)
- [ ] <a id="io-arff"></a>[`scipy.io.arff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/io.html#module-scipy.io.arff)
- [ ] <a id="io-wavfile"></a>[`scipy.io.wavfile`](https://docs.scipy.org/doc/scipy-1.18.0/reference/io.html#module-scipy.io.wavfile)

<a id="section-matlab-files"></a>

## MATLAB® files

- [ ] <a id="io-loadmat"></a>[`scipy.io.loadmat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.loadmat.html#scipy.io.loadmat) Exercise variable selection, squeezing, nested structures, character decoding and sparse representation. [Format](../interfaces/files.md#io-loadmat-mat-v4) · [Inputs](../interfaces/inputs.md#io-loadmat-byte-order) · [Results](../interfaces/results/io.md#io-loadmat-result-globals)
- [ ] <a id="io-savemat"></a>[`scipy.io.savemat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.savemat.html#scipy.io.savemat) Round-trip row and column vectors, nested fields, compression and name restrictions. [Format](../interfaces/files.md#io-savemat-mat-v4) · [Options](../interfaces/modes/io.md#io-savemat-format-4)
- [ ] <a id="io-whosmat"></a>[`scipy.io.whosmat`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.whosmat.html#scipy.io.whosmat) Match stored names, shapes and MATLAB classes against the loaded variables. [Format](../interfaces/files.md#io-whosmat-mat-v4) · [Options](../interfaces/modes/io.md#io-whosmat-byte-order) · [Results](../interfaces/results/io.md#io-whosmat-result-i)

<a id="section-idl-files"></a>

## IDL® files

- [ ] <a id="io-readsav"></a>[`scipy.io.readsav`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.readsav.html#scipy.io.readsav) Check byte order, compressed records, object references and key normalization. [Format](../interfaces/files.md#io-readsav-idl-save)

<a id="section-matrix-market-files"></a>

## Matrix Market files

- [ ] <a id="io-mminfo"></a>[`scipy.io.mminfo`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.mminfo.html#scipy.io.mminfo) Match the header to the dimensions, storage, field and symmetry of the matrix. [Format](../interfaces/files.md#io-mminfo-matrix-market-array) · [Results](../interfaces/results/io.md#io-mminfo-result-0)
- [ ] <a id="io-mmread"></a>[`scipy.io.mmread`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.mmread.html#scipy.io.mmread) Round-trip coordinate and array storage with explicit symmetry, duplicates and complex fields. [Format](../interfaces/files.md#io-mmread-matrix-market-array)
- [ ] <a id="io-mmwrite"></a>[`scipy.io.mmwrite`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.mmwrite.html#scipy.io.mmwrite) Round-trip coordinate and array storage with explicit symmetry, duplicates and complex fields. [Format](../interfaces/files.md#io-mmwrite-matrix-market-array) · [Options](../interfaces/modes/io.md#io-mmwrite-symmetry-auto)

<a id="section-unformatted-fortran-files"></a>

## Unformatted Fortran files

- [ ] <a id="io-fortranfile"></a>[`scipy.io.FortranFile`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.FortranFile.html#scipy.io.FortranFile) Check record markers, dtype endianness and multidimensional array order across writes and reads. [Members](../objects/io/FortranFile.md) · [Format](../interfaces/files.md#io-fortranfile-fortran-records-little-endian) · [Options](../interfaces/modes/io.md#io-fortranfile-mode-r)
- [ ] <a id="io-fortraneoferror"></a>[`scipy.io.FortranEOFError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.FortranEOFError.html#scipy.io.FortranEOFError) Distinguish a clean record boundary from an incomplete record. [Members](../objects/io/FortranEOFError.md)
- [ ] <a id="io-fortranformattingerror"></a>[`scipy.io.FortranFormattingError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.FortranFormattingError.html#scipy.io.FortranFormattingError) Distinguish a clean record boundary from an incomplete record. [Members](../objects/io/FortranFormattingError.md)

<a id="section-netcdf"></a>

## Netcdf

- [ ] <a id="io-netcdf-file"></a>[`scipy.io.netcdf_file`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_file.html#scipy.io.netcdf_file) Check dimensions, attribute persistence, append behavior and buffer lifetime after closing. [Members](../objects/io/netcdf_file.md) · [Format](../interfaces/files.md#io-netcdf-file-netcdf3-version-1) · [Options](../interfaces/modes/io.md#io-netcdf-file-mode-a)
- [ ] <a id="io-netcdf-variable"></a>[`scipy.io.netcdf_variable`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.netcdf_variable.html#scipy.io.netcdf_variable) Round-trip slicing, unlimited dimensions, fill values and scale or offset metadata. [Members](../objects/io/netcdf_variable.md) · [Format](../interfaces/files.md#io-netcdf-variable-netcdf3-version-1)

<a id="section-harwell-boeing-files"></a>

## Harwell-Boeing files

- [ ] <a id="io-hb-read"></a>[`scipy.io.hb_read`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.hb_read.html#scipy.io.hb_read) Compare the sparse structure and values with the fixed-width index and data records. [Format](../interfaces/files.md#io-hb-read-harwell-boeing)
- [ ] <a id="io-hb-write"></a>[`scipy.io.hb_write`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.hb_write.html#scipy.io.hb_write) Compare the sparse structure and values with the fixed-width index and data records. [Format](../interfaces/files.md#io-hb-write-harwell-boeing)

<a id="section-wav-sound-files-scipy-io-wavfile"></a>

## Wav sound files (scipy.io.wavfile)

- [ ] <a id="io-wavfile-read"></a>[`scipy.io.wavfile.read`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.wavfile.read.html#scipy.io.wavfile.read) Verify sample alignment, channel order and signedness against the declared PCM width. [Format](../interfaces/files.md#io-wavfile-read-wav-uint8) · [Results](../interfaces/results/io.md#io-wavfile-read-result-0)
- [ ] <a id="io-wavfile-write"></a>[`scipy.io.wavfile.write`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.wavfile.write.html#scipy.io.wavfile.write) Inspect the format code, sample width, channel count, padding and data length in the output header. [Format](../interfaces/files.md#io-wavfile-write-wav-uint8)
- [ ] <a id="io-wavfile-wavfilewarning"></a>[`scipy.io.wavfile.WavFileWarning`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.wavfile.WavFileWarning.html#scipy.io.wavfile.WavFileWarning) Check the warning and reader position after an unsupported ancillary chunk. [Members](../objects/io.wavfile/WavFileWarning.md)

<a id="section-arff-files-scipy-io-arff"></a>

## Arff files (scipy.io.arff)

- [ ] <a id="io-arff-loadarff"></a>[`scipy.io.arff.loadarff`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.arff.loadarff.html#scipy.io.arff.loadarff) Compare field order, nominal values, missing values and metadata with the declared attributes. [Format](../interfaces/files.md#io-arff-loadarff-arff) · [Results](../interfaces/results/io.md#io-arff-loadarff-result-0)
- [ ] <a id="io-arff-metadata"></a>[`scipy.io.arff.MetaData`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.arff.MetaData.html#scipy.io.arff.MetaData) Match the relation, ordered names and allowed attribute domains with the input header. [Members](../objects/io.arff/MetaData.md) · [Format](../interfaces/files.md#io-arff-metadata-arff)
- [ ] <a id="io-arff-arfferror"></a>[`scipy.io.arff.ArffError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.arff.ArffError.html#scipy.io.arff.ArffError) Check exception inheritance and distinguish invalid declarations from unsupported attribute types. [Members](../objects/io.arff/ArffError.md)
- [ ] <a id="io-arff-parsearfferror"></a>[`scipy.io.arff.ParseArffError`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.io.arff.ParseArffError.html#scipy.io.arff.ParseArffError) Check exception inheritance and distinguish invalid declarations from unsupported attribute types. [Members](../objects/io.arff/ParseArffError.md)
