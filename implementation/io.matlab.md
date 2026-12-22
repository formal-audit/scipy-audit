# `io.matlab`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`io/matlab/__init__.py`](#file-scipy-io-matlab-__init__-py) · [`io/matlab/_byteordercodes.py`](#file-scipy-io-matlab-_byteordercodes-py) · [`io/matlab/_mio.py`](#file-scipy-io-matlab-_mio-py) · [`io/matlab/_mio4.py`](#file-scipy-io-matlab-_mio4-py) · [`io/matlab/_mio5.py`](#file-scipy-io-matlab-_mio5-py) · [`io/matlab/_mio5_params.py`](#file-scipy-io-matlab-_mio5_params-py)

[`io/matlab/_mio5_utils.pyx`](#file-scipy-io-matlab-_mio5_utils-pyx) · [`io/matlab/_mio_utils.pxd`](#file-scipy-io-matlab-_mio_utils-pxd) · [`io/matlab/_mio_utils.pyx`](#file-scipy-io-matlab-_mio_utils-pyx) · [`io/matlab/_miobase.py`](#file-scipy-io-matlab-_miobase-py) · [`io/matlab/_pyalloc.pxd`](#file-scipy-io-matlab-_pyalloc-pxd) · [`io/matlab/_streams.pxd`](#file-scipy-io-matlab-_streams-pxd)

[`io/matlab/_streams.pyx`](#file-scipy-io-matlab-_streams-pyx) · [`io/matlab/byteordercodes.py`](#file-scipy-io-matlab-byteordercodes-py) · [`io/matlab/mio.py`](#file-scipy-io-matlab-mio-py) · [`io/matlab/mio4.py`](#file-scipy-io-matlab-mio4-py) · [`io/matlab/mio5.py`](#file-scipy-io-matlab-mio5-py) · [`io/matlab/mio5_params.py`](#file-scipy-io-matlab-mio5_params-py)

[`io/matlab/mio5_utils.py`](#file-scipy-io-matlab-mio5_utils-py) · [`io/matlab/mio_utils.py`](#file-scipy-io-matlab-mio_utils-py) · [`io/matlab/miobase.py`](#file-scipy-io-matlab-miobase-py) · [`io/matlab/numpy_rephrasing.h`](#file-scipy-io-matlab-numpy_rephrasing-h) · [`io/matlab/streams.py`](#file-scipy-io-matlab-streams-py)

<a id="file-scipy-io-matlab-__init__-py"></a>

## [`scipy/io/matlab/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-io-matlab-_byteordercodes-py"></a>

## [`scipy/io/matlab/_byteordercodes.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_byteordercodes.py)

- [ ] <a id="scipy-io-matlab-_byteordercodes-py-l25-to-numpy-code"></a>[`to_numpy_code`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_byteordercodes.py#L25) · `function` · L25

<a id="file-scipy-io-matlab-_mio-py"></a>

## [`scipy/io/matlab/_mio.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py)

- [ ] <a id="scipy-io-matlab-_mio-py-l20-open-file-context"></a>[`_open_file_context`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L20) · `function` · L20
- [ ] <a id="scipy-io-matlab-_mio-py-l29-open-file"></a>[`_open_file`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L29) · `function` · L29
- [ ] <a id="scipy-io-matlab-_mio-py-l56-mat-reader-factory"></a>[`mat_reader_factory`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L56) · `function` · L56
- [ ] <a id="scipy-io-matlab-_mio-py-l82-loadmat"></a>[`loadmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L82) · `function` · L82
- [ ] <a id="scipy-io-matlab-_mio-py-l273-savemat"></a>[`savemat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L273) · `function` · L273
- [ ] <a id="scipy-io-matlab-_mio-py-l343-whosmat"></a>[`whosmat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio.py#L343) · `function` · L343

<a id="file-scipy-io-matlab-_mio4-py"></a>

## [`scipy/io/matlab/_mio4.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py)

- [ ] <a id="scipy-io-matlab-_mio4-py-l89-varheader4"></a>[`VarHeader4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L89) · `class` · L89
- [ ] <a id="scipy-io-matlab-_mio4-py-l94-varheader4-init"></a>[`VarHeader4.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L94) · `method` · L94
- [ ] <a id="scipy-io-matlab-_mio4-py-l107-varreader4"></a>[`VarReader4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L107) · `class` · L107
- [ ] <a id="scipy-io-matlab-_mio4-py-l110-varreader4-init"></a>[`VarReader4.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L110) · `method` · L110
- [ ] <a id="scipy-io-matlab-_mio4-py-l117-varreader4-read-header"></a>[`VarReader4.read_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L117) · `method` · L117
- [ ] <a id="scipy-io-matlab-_mio4-py-l143-varreader4-array-from-header"></a>[`VarReader4.array_from_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L143) · `method` · L143
- [ ] <a id="scipy-io-matlab-_mio4-py-l160-varreader4-read-sub-array"></a>[`VarReader4.read_sub_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L160) · `method` · L160
- [ ] <a id="scipy-io-matlab-_mio4-py-l199-varreader4-read-full-array"></a>[`VarReader4.read_full_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L199) · `method` · L199
- [ ] <a id="scipy-io-matlab-_mio4-py-l221-varreader4-read-char-array"></a>[`VarReader4.read_char_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L221) · `method` · L221
- [ ] <a id="scipy-io-matlab-_mio4-py-l239-varreader4-read-sparse-array"></a>[`VarReader4.read_sparse_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L239) · `method` · L239
- [ ] <a id="scipy-io-matlab-_mio4-py-l281-varreader4-shape-from-header"></a>[`VarReader4.shape_from_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L281) · `method` · L281
- [ ] <a id="scipy-io-matlab-_mio4-py-l316-matfile4reader"></a>[`MatFile4Reader`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L316) · `class` · L316
- [ ] <a id="scipy-io-matlab-_mio4-py-l319-matfile4reader-init"></a>[`MatFile4Reader.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L319) · `method` · L319
- [ ] <a id="scipy-io-matlab-_mio4-py-l328-matfile4reader-guess-byte-order"></a>[`MatFile4Reader.guess_byte_order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L328) · `method` · L328
- [ ] <a id="scipy-io-matlab-_mio4-py-l340-matfile4reader-initialize-read"></a>[`MatFile4Reader.initialize_read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L340) · `method` · L340
- [ ] <a id="scipy-io-matlab-_mio4-py-l348-matfile4reader-read-var-header"></a>[`MatFile4Reader.read_var_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L348) · `method` · L348
- [ ] <a id="scipy-io-matlab-_mio4-py-l371-matfile4reader-read-var-array"></a>[`MatFile4Reader.read_var_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L371) · `method` · L371
- [ ] <a id="scipy-io-matlab-_mio4-py-l389-matfile4reader-get-variables"></a>[`MatFile4Reader.get_variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L389) · `method` · L389
- [ ] <a id="scipy-io-matlab-_mio4-py-l420-matfile4reader-list-variables"></a>[`MatFile4Reader.list_variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L420) · `method` · L420
- [ ] <a id="scipy-io-matlab-_mio4-py-l437-arr-to-2d"></a>[`arr_to_2d`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L437) · `function` · L437
- [ ] <a id="scipy-io-matlab-_mio4-py-l461-varwriter4"></a>[`VarWriter4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L461) · `class` · L461
- [ ] <a id="scipy-io-matlab-_mio4-py-l462-varwriter4-init"></a>[`VarWriter4.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L462) · `method` · L462
- [ ] <a id="scipy-io-matlab-_mio4-py-l466-varwriter4-write-bytes"></a>[`VarWriter4.write_bytes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L466) · `method` · L466
- [ ] <a id="scipy-io-matlab-_mio4-py-l469-varwriter4-write-string"></a>[`VarWriter4.write_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L469) · `method` · L469
- [ ] <a id="scipy-io-matlab-_mio4-py-l472-varwriter4-write-header"></a>[`VarWriter4.write_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L472) · `method` · L472
- [ ] <a id="scipy-io-matlab-_mio4-py-l505-varwriter4-write"></a>[`VarWriter4.write`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L505) · `method` · L505
- [ ] <a id="scipy-io-matlab-_mio4-py-l534-varwriter4-write-numeric"></a>[`VarWriter4.write_numeric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L534) · `method` · L534
- [ ] <a id="scipy-io-matlab-_mio4-py-l556-varwriter4-write-char"></a>[`VarWriter4.write_char`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L556) · `method` · L556
- [ ] <a id="scipy-io-matlab-_mio4-py-l576-varwriter4-write-sparse"></a>[`VarWriter4.write_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L576) · `method` · L576
- [ ] <a id="scipy-io-matlab-_mio4-py-l601-matfile4writer"></a>[`MatFile4Writer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L601) · `class` · L601
- [ ] <a id="scipy-io-matlab-_mio4-py-l603-matfile4writer-init"></a>[`MatFile4Writer.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L603) · `method` · L603
- [ ] <a id="scipy-io-matlab-_mio4-py-l610-matfile4writer-put-variables"></a>[`MatFile4Writer.put_variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio4.py#L610) · `method` · L610

<a id="file-scipy-io-matlab-_mio5-py"></a>

## [`scipy/io/matlab/_mio5.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py)

- [ ] <a id="scipy-io-matlab-_mio5-py-l106-has-struct"></a>[`_has_struct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L106) · `function` · L106
- [ ] <a id="scipy-io-matlab-_mio5-py-l112-inspect-cell-array"></a>[`_inspect_cell_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L112) · `function` · L112
- [ ] <a id="scipy-io-matlab-_mio5-py-l126-matstruct-to-dict"></a>[`_matstruct_to_dict`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L126) · `function` · L126
- [ ] <a id="scipy-io-matlab-_mio5-py-l140-simplify-cells"></a>[`_simplify_cells`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L140) · `function` · L140
- [ ] <a id="scipy-io-matlab-_mio5-py-l150-matfile5reader"></a>[`MatFile5Reader`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L150) · `class` · L150
- [ ] <a id="scipy-io-matlab-_mio5-py-l171-matfile5reader-init"></a>[`MatFile5Reader.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L171) · `method` · L171
- [ ] <a id="scipy-io-matlab-_mio5-py-l209-matfile5reader-guess-byte-order"></a>[`MatFile5Reader.guess_byte_order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L209) · `method` · L209
- [ ] <a id="scipy-io-matlab-_mio5-py-l217-matfile5reader-read-file-header"></a>[`MatFile5Reader.read_file_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L217) · `method` · L217
- [ ] <a id="scipy-io-matlab-_mio5-py-l228-matfile5reader-initialize-read"></a>[`MatFile5Reader.initialize_read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L228) · `method` · L228
- [ ] <a id="scipy-io-matlab-_mio5-py-l240-matfile5reader-read-var-header"></a>[`MatFile5Reader.read_var_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L240) · `method` · L240
- [ ] <a id="scipy-io-matlab-_mio5-py-l275-matfile5reader-read-var-array"></a>[`MatFile5Reader.read_var_array`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L275) · `method` · L275
- [ ] <a id="scipy-io-matlab-_mio5-py-l294-matfile5reader-get-variables"></a>[`MatFile5Reader.get_variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L294) · `method` · L294
- [ ] <a id="scipy-io-matlab-_mio5-py-l353-matfile5reader-list-variables"></a>[`MatFile5Reader.list_variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L353) · `method` · L353
- [ ] <a id="scipy-io-matlab-_mio5-py-l378-varmats-from-mat"></a>[`varmats_from_mat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L378) · `function` · L378
- [ ] <a id="scipy-io-matlab-_mio5-py-l446-emptystructmarker"></a>[`EmptyStructMarker`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L446) · `class` · L446
- [ ] <a id="scipy-io-matlab-_mio5-py-l450-to-writeable"></a>[`to_writeable`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L450) · `function` · L450
- [ ] <a id="scipy-io-matlab-_mio5-py-l517-varwriter5"></a>[`VarWriter5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L517) · `class` · L517
- [ ] <a id="scipy-io-matlab-_mio5-py-l522-varwriter5-init"></a>[`VarWriter5.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L522) · `method` · L522
- [ ] <a id="scipy-io-matlab-_mio5-py-l531-varwriter5-write-bytes"></a>[`VarWriter5.write_bytes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L531) · `method` · L531
- [ ] <a id="scipy-io-matlab-_mio5-py-l534-varwriter5-write-string"></a>[`VarWriter5.write_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L534) · `method` · L534
- [ ] <a id="scipy-io-matlab-_mio5-py-l537-varwriter5-write-element"></a>[`VarWriter5.write_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L537) · `method` · L537
- [ ] <a id="scipy-io-matlab-_mio5-py-l550-varwriter5-write-smalldata-element"></a>[`VarWriter5.write_smalldata_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L550) · `method` · L550
- [ ] <a id="scipy-io-matlab-_mio5-py-l558-varwriter5-write-regular-element"></a>[`VarWriter5.write_regular_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L558) · `method` · L558
- [ ] <a id="scipy-io-matlab-_mio5-py-l570-varwriter5-write-header"></a>[`VarWriter5.write_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L570) · `method` · L570
- [ ] <a id="scipy-io-matlab-_mio5-py-l614-varwriter5-update-matrix-tag"></a>[`VarWriter5.update_matrix_tag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L614) · `method` · L614
- [ ] <a id="scipy-io-matlab-_mio5-py-l625-varwriter5-write-top"></a>[`VarWriter5.write_top`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L625) · `method` · L625
- [ ] <a id="scipy-io-matlab-_mio5-py-l645-varwriter5-write"></a>[`VarWriter5.write`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L645) · `method` · L645
- [ ] <a id="scipy-io-matlab-_mio5-py-l686-varwriter5-write-numeric"></a>[`VarWriter5.write_numeric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L686) · `method` · L686
- [ ] <a id="scipy-io-matlab-_mio5-py-l711-varwriter5-write-char"></a>[`VarWriter5.write_char`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L711) · `method` · L711
- [ ] <a id="scipy-io-matlab-_mio5-py-l754-varwriter5-write-sparse"></a>[`VarWriter5.write_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L754) · `method` · L754
- [ ] <a id="scipy-io-matlab-_mio5-py-l774-varwriter5-write-cells"></a>[`VarWriter5.write_cells`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L774) · `method` · L774
- [ ] <a id="scipy-io-matlab-_mio5-py-l782-varwriter5-write-empty-struct"></a>[`VarWriter5.write_empty_struct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L782) · `method` · L782
- [ ] <a id="scipy-io-matlab-_mio5-py-l789-varwriter5-write-struct"></a>[`VarWriter5.write_struct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L789) · `method` · L789
- [ ] <a id="scipy-io-matlab-_mio5-py-l794-varwriter5-write-items"></a>[`VarWriter5._write_items`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L794) · `method` · L794
- [ ] <a id="scipy-io-matlab-_mio5-py-l810-varwriter5-write-object"></a>[`VarWriter5.write_object`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L810) · `method` · L810
- [ ] <a id="scipy-io-matlab-_mio5-py-l820-varwriter5-write-opaque"></a>[`VarWriter5.write_opaque`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L820) · `method` · L820
- [ ] <a id="scipy-io-matlab-_mio5-py-l832-matfile5writer"></a>[`MatFile5Writer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L832) · `class` · L832
- [ ] <a id="scipy-io-matlab-_mio5-py-l836-matfile5writer-init"></a>[`MatFile5Writer.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L836) · `method` · L836
- [ ] <a id="scipy-io-matlab-_mio5-py-l864-matfile5writer-write-file-header"></a>[`MatFile5Writer.write_file_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L864) · `method` · L864
- [ ] <a id="scipy-io-matlab-_mio5-py-l875-matfile5writer-put-variables"></a>[`MatFile5Writer.put_variables`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5.py#L875) · `method` · L875

<a id="file-scipy-io-matlab-_mio5_params-py"></a>

## [`scipy/io/matlab/_mio5_params.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py)

- [ ] <a id="scipy-io-matlab-_mio5_params-py-l184-convert-codecs"></a>[`_convert_codecs`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L184) · `function` · L184
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l225-mat-struct"></a>[`mat_struct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L225) · `class` · L225
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l234-matlabobject"></a>[`MatlabObject`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L234) · `class` · L234
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l248-matlabobject-new"></a>[`MatlabObject.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L248) · `method` · L248
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l257-matlabobject-array-finalize"></a>[`MatlabObject.__array_finalize__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L257) · `method` · L257
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l263-matlabfunction"></a>[`MatlabFunction`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L263) · `class` · L263
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l275-matlabfunction-new"></a>[`MatlabFunction.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L275) · `method` · L275
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l280-matlabopaque"></a>[`MatlabOpaque`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L280) · `class` · L280
- [ ] <a id="scipy-io-matlab-_mio5_params-py-l292-matlabopaque-new"></a>[`MatlabOpaque.__new__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_params.py#L292) · `method` · L292

<a id="file-scipy-io-matlab-_mio5_utils-pyx"></a>

## [`scipy/io/matlab/_mio5_utils.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx)

- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l110-byteswap-u4"></a>[`byteswap_u4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L110) · `cython` · L110
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l117-varheader5"></a>[`VarHeader5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L117) · `class` · L117
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l129-varheader5-set-dims"></a>[`VarHeader5.set_dims`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L129) · `cython` · L129
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l140-varreader5"></a>[`VarReader5`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L140) · `class` · L140
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l169-varreader5-cinit"></a>[`VarReader5.__cinit__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L169) · `cython` · L169
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l204-varreader5-set-stream"></a>[`VarReader5.set_stream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L204) · `cython` · L204
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l211-varreader5-read-tag"></a>[`VarReader5.read_tag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L211) · `cython` · L211
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l238-varreader5-cread-tag"></a>[`VarReader5.cread_tag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L238) · `cython` · L238
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l307-varreader5-read-element"></a>[`VarReader5.read_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L307) · `cython` · L307
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l363-varreader5-read-element-into"></a>[`VarReader5.read_element_into`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L363) · `cython` · L363
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l408-varreader5-read-numeric"></a>[`VarReader5.read_numeric`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L408) · `cython` · L408
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l469-varreader5-read-int8-string"></a>[`VarReader5.read_int8_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L469) · `cython` · L469
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l492-varreader5-read-into-int32s"></a>[`VarReader5.read_into_int32s`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L492) · `cython` · L492
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l526-varreader5-read-full-tag"></a>[`VarReader5.read_full_tag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L526) · `cython` · L526
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l546-varreader5-cread-full-tag"></a>[`VarReader5.cread_full_tag`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L546) · `cython` · L546
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l560-varreader5-read-header"></a>[`VarReader5.read_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L560) · `cython` · L560
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l611-varreader5-size-from-header"></a>[`VarReader5.size_from_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L611) · `cython` · L611
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l634-varreader5-read-mi-matrix"></a>[`VarReader5.read_mi_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L634) · `cython` · L634
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l665-varreader5-array-from-header"></a>[`VarReader5.array_from_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L665) · `cython` · L665
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l737-varreader5-shape-from-header"></a>[`VarReader5.shape_from_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L737) · `cython` · L737
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l752-varreader5-read-real-complex"></a>[`VarReader5.read_real_complex`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L752) · `cython` · L752
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l771-varreader5-read-sparse"></a>[`VarReader5.read_sparse`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L771) · `cython` · L771
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l804-varreader5-read-char"></a>[`VarReader5.read_char`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L804) · `cython` · L804
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l873-varreader5-read-cells"></a>[`VarReader5.read_cells`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L873) · `cython` · L873
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l886-varreader5-read-fieldnames"></a>[`VarReader5.read_fieldnames`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L886) · `cython` · L886
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l891-varreader5-cread-fieldnames"></a>[`VarReader5.cread_fieldnames`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L891) · `cython` · L891
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l929-varreader5-read-struct"></a>[`VarReader5.read_struct`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L929) · `cython` · L929
- [ ] <a id="scipy-io-matlab-_mio5_utils-pyx-l968-varreader5-read-opaque"></a>[`VarReader5.read_opaque`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio5_utils.pyx#L968) · `cython` · L968

<a id="file-scipy-io-matlab-_mio_utils-pxd"></a>

## [`scipy/io/matlab/_mio_utils.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio_utils.pxd)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-io-matlab-_mio_utils-pyx"></a>

## [`scipy/io/matlab/_mio_utils.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio_utils.pyx)

- [ ] <a id="scipy-io-matlab-_mio_utils-pyx-l11-squeeze-element"></a>[`squeeze_element`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio_utils.pyx#L11) · `cython` · L11
- [ ] <a id="scipy-io-matlab-_mio_utils-pyx-l25-chars-to-strings"></a>[`chars_to_strings`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_mio_utils.pyx#L25) · `cython` · L25

<a id="file-scipy-io-matlab-_miobase-py"></a>

## [`scipy/io/matlab/_miobase.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py)

- [ ] <a id="scipy-io-matlab-_miobase-py-l20-matreaderror"></a>[`MatReadError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L20) · `class` · L20
- [ ] <a id="scipy-io-matlab-_miobase-py-l24-matwriteerror"></a>[`MatWriteError`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L24) · `class` · L24
- [ ] <a id="scipy-io-matlab-_miobase-py-l28-matreadwarning"></a>[`MatReadWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L28) · `class` · L28
- [ ] <a id="scipy-io-matlab-_miobase-py-l31-matwritewarning"></a>[`MatWriteWarning`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L31) · `class` · L31
- [ ] <a id="scipy-io-matlab-_miobase-py-l134-convert-dtypes"></a>[`convert_dtypes`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L134) · `function` · L134
- [ ] <a id="scipy-io-matlab-_miobase-py-l157-read-dtype"></a>[`read_dtype`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L157) · `function` · L157
- [ ] <a id="scipy-io-matlab-_miobase-py-l183-matfile-version"></a>[`matfile_version`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L183) · `function` · L183
- [ ] <a id="scipy-io-matlab-_miobase-py-l231-get-matfile-version"></a>[`_get_matfile_version`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L231) · `function` · L231
- [ ] <a id="scipy-io-matlab-_miobase-py-l259-matdims"></a>[`matdims`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L259) · `function` · L259
- [ ] <a id="scipy-io-matlab-_miobase-py-l337-matvarreader"></a>[`MatVarReader`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L337) · `class` · L337
- [ ] <a id="scipy-io-matlab-_miobase-py-l339-matvarreader-init"></a>[`MatVarReader.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L339) · `method` · L339
- [ ] <a id="scipy-io-matlab-_miobase-py-l342-matvarreader-read-header"></a>[`MatVarReader.read_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L342) · `method` · L342
- [ ] <a id="scipy-io-matlab-_miobase-py-l346-matvarreader-array-from-header"></a>[`MatVarReader.array_from_header`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L346) · `method` · L346
- [ ] <a id="scipy-io-matlab-_miobase-py-l351-matfilereader"></a>[`MatFileReader`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L351) · `class` · L351
- [ ] <a id="scipy-io-matlab-_miobase-py-l362-matfilereader-init"></a>[`MatFileReader.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L362) · `method` · L362
- [ ] <a id="scipy-io-matlab-_miobase-py-l399-matfilereader-set-matlab-compatible"></a>[`MatFileReader.set_matlab_compatible`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L399) · `method` · L399
- [ ] <a id="scipy-io-matlab-_miobase-py-l405-matfilereader-guess-byte-order"></a>[`MatFileReader.guess_byte_order`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L405) · `method` · L405
- [ ] <a id="scipy-io-matlab-_miobase-py-l409-matfilereader-end-of-stream"></a>[`MatFileReader.end_of_stream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L409) · `method` · L409
- [ ] <a id="scipy-io-matlab-_miobase-py-l416-arr-dtype-number"></a>[`arr_dtype_number`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L416) · `function` · L416
- [ ] <a id="scipy-io-matlab-_miobase-py-l421-arr-to-chars"></a>[`arr_to_chars`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_miobase.py#L421) · `function` · L421

<a id="file-scipy-io-matlab-_pyalloc-pxd"></a>

## [`scipy/io/matlab/_pyalloc.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_pyalloc.pxd)

- [ ] <a id="scipy-io-matlab-_pyalloc-pxd-l8-pyalloc-v"></a>[`pyalloc_v`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_pyalloc.pxd#L8) · `cython` · L8

<a id="file-scipy-io-matlab-_streams-pxd"></a>

## [`scipy/io/matlab/_streams.pxd`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pxd)

- [ ] <a id="scipy-io-matlab-_streams-pxd-l3-genericstream"></a>[`GenericStream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pxd#L3) · `class` · L3

<a id="file-scipy-io-matlab-_streams-pyx"></a>

## [`scipy/io/matlab/_streams.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx)

- [ ] <a id="scipy-io-matlab-_streams-pyx-l24-genericstream"></a>[`GenericStream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L24) · `class` · L24
- [ ] <a id="scipy-io-matlab-_streams-pyx-l26-genericstream-init"></a>[`GenericStream.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L26) · `cython` · L26
- [ ] <a id="scipy-io-matlab-_streams-pyx-l29-genericstream-seek"></a>[`GenericStream.seek`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L29) · `cython` · L29
- [ ] <a id="scipy-io-matlab-_streams-pyx-l33-genericstream-tell"></a>[`GenericStream.tell`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L33) · `cython` · L33
- [ ] <a id="scipy-io-matlab-_streams-pyx-l36-genericstream-read"></a>[`GenericStream.read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L36) · `cython` · L36
- [ ] <a id="scipy-io-matlab-_streams-pyx-l39-genericstream-all-data-read"></a>[`GenericStream.all_data_read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L39) · `cython` · L39
- [ ] <a id="scipy-io-matlab-_streams-pyx-l42-genericstream-read-into"></a>[`GenericStream.read_into`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L42) · `cython` · L42
- [ ] <a id="scipy-io-matlab-_streams-pyx-l65-genericstream-read-string"></a>[`GenericStream.read_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L65) · `cython` · L65
- [ ] <a id="scipy-io-matlab-_streams-pyx-l79-zlibinputstream"></a>[`ZlibInputStream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L79) · `class` · L79
- [ ] <a id="scipy-io-matlab-_streams-pyx-l107-zlibinputstream-init"></a>[`ZlibInputStream.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L107) · `cython` · L107
- [ ] <a id="scipy-io-matlab-_streams-pyx-l118-zlibinputstream-fill-buffer"></a>[`ZlibInputStream._fill_buffer`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L118) · `cython` · L118
- [ ] <a id="scipy-io-matlab-_streams-pyx-l137-zlibinputstream-read-into"></a>[`ZlibInputStream.read_into`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L137) · `cython` · L137
- [ ] <a id="scipy-io-matlab-_streams-pyx-l168-zlibinputstream-read-string"></a>[`ZlibInputStream.read_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L168) · `cython` · L168
- [ ] <a id="scipy-io-matlab-_streams-pyx-l174-zlibinputstream-read"></a>[`ZlibInputStream.read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L174) · `cython` · L174
- [ ] <a id="scipy-io-matlab-_streams-pyx-l178-zlibinputstream-all-data-read"></a>[`ZlibInputStream.all_data_read`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L178) · `cython` · L178
- [ ] <a id="scipy-io-matlab-_streams-pyx-l185-zlibinputstream-tell"></a>[`ZlibInputStream.tell`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L185) · `cython` · L185
- [ ] <a id="scipy-io-matlab-_streams-pyx-l190-zlibinputstream-seek"></a>[`ZlibInputStream.seek`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L190) · `cython` · L190
- [ ] <a id="scipy-io-matlab-_streams-pyx-l218-read-into"></a>[`_read_into`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L218) · `cython` · L218
- [ ] <a id="scipy-io-matlab-_streams-pyx-l228-read-string"></a>[`_read_string`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L228) · `cython` · L228
- [ ] <a id="scipy-io-matlab-_streams-pyx-l239-make-stream"></a>[`make_stream`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/_streams.pyx#L239) · `cython` · L239

<a id="file-scipy-io-matlab-byteordercodes-py"></a>

## [`scipy/io/matlab/byteordercodes.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/byteordercodes.py)

- [ ] <a id="scipy-io-matlab-byteordercodes-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/byteordercodes.py#L10) · `function` · L10
- [ ] <a id="scipy-io-matlab-byteordercodes-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/byteordercodes.py#L14) · `function` · L14

<a id="file-scipy-io-matlab-mio-py"></a>

## [`scipy/io/matlab/mio.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio.py)

- [ ] <a id="scipy-io-matlab-mio-py-l9-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio.py#L9) · `function` · L9
- [ ] <a id="scipy-io-matlab-mio-py-l13-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio.py#L13) · `function` · L13

<a id="file-scipy-io-matlab-mio4-py"></a>

## [`scipy/io/matlab/mio4.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio4.py)

- [ ] <a id="scipy-io-matlab-mio4-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio4.py#L10) · `function` · L10
- [ ] <a id="scipy-io-matlab-mio4-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio4.py#L14) · `function` · L14

<a id="file-scipy-io-matlab-mio5-py"></a>

## [`scipy/io/matlab/mio5.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5.py)

- [ ] <a id="scipy-io-matlab-mio5-py-l12-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5.py#L12) · `function` · L12
- [ ] <a id="scipy-io-matlab-mio5-py-l16-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5.py#L16) · `function` · L16

<a id="file-scipy-io-matlab-mio5_params-py"></a>

## [`scipy/io/matlab/mio5_params.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5_params.py)

- [ ] <a id="scipy-io-matlab-mio5_params-py-l11-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5_params.py#L11) · `function` · L11
- [ ] <a id="scipy-io-matlab-mio5_params-py-l15-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5_params.py#L15) · `function` · L15

<a id="file-scipy-io-matlab-mio5_utils-py"></a>

## [`scipy/io/matlab/mio5_utils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5_utils.py)

- [ ] <a id="scipy-io-matlab-mio5_utils-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5_utils.py#L10) · `function` · L10
- [ ] <a id="scipy-io-matlab-mio5_utils-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio5_utils.py#L14) · `function` · L14

<a id="file-scipy-io-matlab-mio_utils-py"></a>

## [`scipy/io/matlab/mio_utils.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio_utils.py)

- [ ] <a id="scipy-io-matlab-mio_utils-py-l10-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio_utils.py#L10) · `function` · L10
- [ ] <a id="scipy-io-matlab-mio_utils-py-l14-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/mio_utils.py#L14) · `function` · L14

<a id="file-scipy-io-matlab-miobase-py"></a>

## [`scipy/io/matlab/miobase.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/miobase.py)

- [ ] <a id="scipy-io-matlab-miobase-py-l9-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/miobase.py#L9) · `function` · L9
- [ ] <a id="scipy-io-matlab-miobase-py-l13-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/miobase.py#L13) · `function` · L13

<a id="file-scipy-io-matlab-numpy_rephrasing-h"></a>

## [`scipy/io/matlab/numpy_rephrasing.h`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/numpy_rephrasing.h)

- [ ] <a id="scipy-io-matlab-numpy_rephrasing-h-l2-pyarray-set-base"></a>[`PyArray_Set_BASE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/numpy_rephrasing.h#L2) · `macro` · L2
- [ ] <a id="scipy-io-matlab-numpy_rephrasing-h-l3-pyarray-pyanewfromdescr"></a>[`PyArray_PyANewFromDescr`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/numpy_rephrasing.h#L3) · `macro` · L3

<a id="file-scipy-io-matlab-streams-py"></a>

## [`scipy/io/matlab/streams.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/streams.py)

- [ ] <a id="scipy-io-matlab-streams-py-l9-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/streams.py#L9) · `function` · L9
- [ ] <a id="scipy-io-matlab-streams-py-l13-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/io/matlab/streams.py#L13) · `function` · L13
