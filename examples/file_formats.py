"""Exercise file formats with in-memory streams and short-lived local files."""

from __future__ import annotations

import io
import tempfile
from pathlib import Path

import numpy as np
import scipy
from scipy import io as sio
from scipy import sparse
from scipy.io import arff, matlab, wavfile


def round_trips():
    array = np.array([[1.0, 0.0, 2.0], [3.0, 4.0, 0.0], [0.0, 5.0, 6.0]])
    check = np.testing.assert_array_equal
    for kind in ("4", "5"):
        stream = io.BytesIO()
        sio.savemat(stream, {"values": array}, format=kind)
        stream.seek(0)
        code = matlab.matfile_version(stream)
        check(code[0], 0 if kind == "4" else 1)
        stream.seek(0)
        name, shape, kindname = sio.whosmat(stream)[0]
        check(name, "values")
        check(shape, array.shape)
        check(kindname, "double")
        stream.seek(0)
        check(sio.loadmat(stream)["values"], array)
        yield (
            "MAT v" + kind,
            ("io.savemat", "io.loadmat", "io.whosmat", "io.matlab.matfile_version"),
            "shape, class and variable names",
        )
    for version in (1, 2):
        stream = io.BytesIO()
        with sio.netcdf_file(stream, "w", version=version) as dataset:
            dataset.createDimension("sample", array.size)
            values = dataset.createVariable("values", "d", ("sample",))
            values.units = "m"
            values[:] = array.ravel()
            dataset.flush()
            data = stream.getvalue()
        with sio.netcdf_file(io.BytesIO(data), "r", mmap=False) as dataset:
            check(dataset.version_byte, version)
            check(dataset.variables["values"][:], array.ravel())
            check(dataset.variables["values"].units, b"m")
        yield (
            "NetCDF3 version " + str(version),
            ("io.netcdf_file", "io.netcdf_variable"),
            "dimensions, variables and attributes",
        )
    for dtype in ("uint8", "int16", "int32", "int64", "float32", "float64"):
        audio = np.arange(16).reshape(8, 2).astype(dtype)
        stream = io.BytesIO()
        wavfile.write(stream, 8000, audio)
        stream.seek(0)
        rate, result = wavfile.read(stream)
        check(rate, 8000)
        check(audio, result)
        check(audio.dtype, result.dtype)
        yield (
            "WAV " + dtype,
            ("io.wavfile.write", "io.wavfile.read"),
            "sample rate, channel order and dtype",
        )
    for storage, data in (("array", array), ("coordinate", sparse.coo_array(array))):
        stream = io.BytesIO()
        sio.mmwrite(stream, data, symmetry="general")
        stream.seek(0)
        shape = sio.mminfo(stream)
        check(shape[3], storage)
        stream.seek(0)
        result = sio.mmread(stream, spmatrix=False)
        check(result.toarray() if sparse.issparse(result) else result, array)
        yield (
            "Matrix Market " + storage,
            ("io.mmwrite", "io.mminfo", "io.mmread"),
            "storage, shape and nonzero values",
        )
    with tempfile.TemporaryFile("w+t", encoding="ascii") as stream:
        sio.hb_write(stream, sparse.csc_array(array))
        stream.seek(0)
        check(sio.hb_read(stream, spmatrix=False).toarray(), array)
    yield (
        "Harwell-Boeing",
        ("io.hb_write", "io.hb_read"),
        "assembled matrix indices and data",
    )
    for endian in ("<", ">"):
        with tempfile.TemporaryFile() as stream:
            writer = sio.FortranFile(stream, "w", header_dtype=endian + "u4")
            writer.write_record(array.astype(endian + "f8"))
            stream.seek(0)
            reader = sio.FortranFile(stream, "r", header_dtype=endian + "u4")
            check(reader.read_record(endian + "f8"), array.ravel())
        yield (
            "Fortran records " + ("little" if endian == "<" else "big") + " endian",
            ("io.FortranFile",),
            "record markers and payload byte order",
        )
    table = "@RELATION sample\n@ATTRIBUTE number NUMERIC\n@ATTRIBUTE label {a,b}\n@DATA\n1,a\n?,b\n"
    result, header = arff.loadarff(io.StringIO(table))
    check(result["number"], [1.0, np.nan])
    check(result["label"], [b"a", b"b"])
    check(header.names(), ["number", "label"])
    yield (
        "ARFF",
        ("io.arff.loadarff", "io.arff.MetaData"),
        "field order, labels and missing data",
    )
    fixture = Path(scipy.__file__).parent / "io/tests/data/scalar_byte.sav"
    record = sio.readsav(str(fixture), python_dict=True)
    check(next(iter(record.values())).dtype, np.uint8)
    yield "IDL SAVE", ("io.readsav",), "scalar byte in the SciPy sample"
    for fmt in ("coo", "csc", "csr", "bsr", "dia"):
        for style in ("array", "matrix"):
            item = getattr(sparse, fmt + "_" + style)(array)
            stream = io.BytesIO()
            sparse.save_npz(stream, item)
            stream.seek(0)
            with np.load(stream, allow_pickle=False) as archive:
                keys = " ".join(sorted(archive.files))
            stream.seek(0)
            result = sparse.load_npz(stream)
            if type(item) is not type(result):
                raise TypeError(fmt)
            check(result.toarray(), array)
            yield (
                "NPZ " + fmt + " " + style,
                ("sparse.save_npz", "sparse.load_npz"),
                keys,
            )

    for a in (np.arange(5), np.arange(12).reshape(2, 2, 3)):
        stream = io.BytesIO()
        sparse.save_npz(stream, sparse.coo_array(a), compressed=False)
        stream.seek(0)
        with np.load(stream, allow_pickle=False) as archive:
            keys = " ".join(sorted(archive.files))
            check(archive["coords"], np.nonzero(a))
        stream.seek(0)
        check(sparse.load_npz(stream).toarray(), a)
        yield (
            "NPZ coo " + str(a.ndim) + "D array",
            ("sparse.save_npz", "sparse.load_npz"),
            keys,
        )


if __name__ == "__main__":
    for fmt, _, detail in round_trips():
        print(fmt, detail)
