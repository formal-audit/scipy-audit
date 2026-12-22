"""Verify or regenerate the SciPy audit map from the official release archives."""

from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import sys
import tarfile
import tempfile
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from auditlib.manifest import MANIFEST, seal, stripped
from auditlib.model import DOCS, MANUAL, NUMPY, ROOT, VERSION, Catalog, read, sha256

ARCHIVE = f"scipy-{VERSION}.tar.gz"
SOURCE_HASH = "52c4b7422442aba924d03ad4019852b08a92e64ea187b933135687bfe2747307"
MANUAL_URL = DOCS + f"scipy-html-{MANUAL}.zip"
SCRATCH = Path.home() / ".local/state/agent-scratch/scipy-audit"


def acquire(folder, name, url, checksum, download):
    path = folder / name
    if name != Path(name).name or not url.startswith(
        ("https://files.pythonhosted.org/", "https://docs.scipy.org/")
    ):
        raise ValueError((name, url))
    if not path.exists():
        if not download:
            raise FileNotFoundError(
                f"Missing {path}. Use --download to fetch pinned inputs."
            )
        folder.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {name}", flush=True)
        with tempfile.TemporaryFile(dir=folder) as f:
            urls = [url]
            if url == MANUAL_URL:
                urls.append(url.replace("docs.scipy.org", "static.scipy.org"))
            for address in urls:
                request = Request(
                    address,
                    headers={
                        "User-Agent": f"scipy-audit/{VERSION} (release verification)"
                    },
                )
                try:
                    with urlopen(request, timeout=180) as stream:
                        shutil.copyfileobj(stream, f)
                    break
                except (URLError, TimeoutError):
                    if address == urls[-1]:
                        raise
                    f.seek(0)
                    f.truncate()
            f.seek(0)
            if hashlib.file_digest(f, "sha256").hexdigest() != checksum:
                raise ValueError("Download checksum mismatch for " + name)
            f.seek(0)
            with path.open("xb") as out:
                shutil.copyfileobj(f, out)
    if sha256(path) != checksum:
        raise ValueError("Checksum mismatch for " + name)
    return path


def inputs(folder, download, wheels):
    from auditlib.reference import ZIP_HASH

    artifacts = {row["file"]: row for row in read(ROOT / "release/artifacts.csv")}
    if artifacts[ARCHIVE]["sha256"] != SOURCE_HASH:
        raise ValueError("Source pin mismatch")
    source = acquire(folder, ARCHIVE, artifacts[ARCHIVE]["url"], SOURCE_HASH, download)
    manual = acquire(folder, "manual.zip", MANUAL_URL, ZIP_HASH, download)
    if wheels:
        from auditlib.wheels import manifest

        for name, row in artifacts.items():
            if name.endswith(".whl"):
                acquire(folder, name, row["url"], row["sha256"], download)
        if manifest(folder) != (ROOT / "release/wheel-files.csv").read_text(
            encoding="utf-8"
        ):
            raise ValueError("Wheel package contents differ")
        print("Wheel checksums and normalized package files agree.", flush=True)
    return source, manual


def build(src, manual):
    from auditlib.contracts import actual_calls, doc_contracts
    from auditlib.dispatch import dispatch
    from auditlib.implementation import collect, compiled
    from auditlib.kernels import array_api, ufuncs
    from auditlib.locations import Sources
    from auditlib.modes import modes
    from auditlib.native import cimport, f2py
    from auditlib.package import package
    from auditlib.protocols import protocols
    from auditlib.provenance import locations
    from auditlib.reference import load_manual
    from auditlib.registries import index_registries
    from auditlib.render import Layout
    from auditlib.results import observations
    from auditlib.source_pages import render_sources
    from auditlib.surface import survey
    from auditlib.usage import references

    c = Catalog(src)
    load_manual(c, manual)
    survey(c)
    f2py(c)
    cimport(c)
    collect(c)
    compiled(c)
    Sources(c).locate()
    actual_calls(c)
    doc_contracts(c)
    index_registries(c)
    ufuncs(c)
    array_api(c)
    observations(c)
    package(c)
    protocols(c)
    modes(c)
    dispatch(c)
    references(c)
    Layout(c).render()
    render_sources(c)
    locations(c, manual)
    if any(c.alerts.values()):
        raise ValueError({k: v[:10] for k, v in c.alerts.items() if v})
    seal(c)
    return c.files


def compare(files, root):
    bad = []
    for name, text in sorted(files.items()):
        path = root / name
        if not path.is_file():
            bad.append("missing " + name)
        elif stripped(name, path.read_text(encoding="utf-8")) != text:
            bad.append("differs " + name)
    if (root / MANIFEST).is_file():
        for row in read(root / MANIFEST):
            if row["input"] == "generated" and row["file"] not in files:
                bad.append("obsolete " + row["file"])
    if bad:
        raise SystemExit("\n".join(bad))
    print("Generated records and checklist content match the pinned release.")


def emit(files, dest):
    dest.mkdir(parents=True, exist_ok=False)
    for name, body in sorted(files.items()):
        path = dest / name
        if not path.resolve().is_relative_to(dest.resolve()):
            raise ValueError(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="") as f:
            f.write(body)
    print(f"Generated map written to {dest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--artifacts",
        type=Path,
        default=SCRATCH / "inputs",
        help="Directory containing the source tarball and manual.zip",
    )
    parser.add_argument(
        "--download",
        action="store_true",
        help="Fetch missing archives from the pinned URLs",
    )
    parser.add_argument(
        "--wheels",
        action="store_true",
        help="Check the full release wheel set in the same directory",
    )
    parser.add_argument(
        "--emit",
        type=Path,
        help="Write generated files to a new directory instead of comparing them",
    )
    parser.add_argument(
        "--scratch",
        type=Path,
        default=SCRATCH / "build",
        help="Parent directory for source extraction",
    )
    args = parser.parse_args()
    if args.emit and args.emit.exists():
        parser.error("--emit requires a new directory")
    if os.getenv("SCIPY_ARRAY_API"):
        parser.error("Run with SCIPY_ARRAY_API unset.")
    if sys.version_info[:2] != (3, 14):
        parser.error("The reference generator uses CPython 3.14.")
    os.environ.setdefault("MPLBACKEND", "Agg")
    import numpy
    import scipy

    if (scipy.__version__, numpy.__version__) != (VERSION, NUMPY):
        parser.error("Install the versions in requirements.txt.")
    args.scratch.mkdir(parents=True, exist_ok=True)
    source, manual = inputs(args.artifacts.resolve(), args.download, args.wheels)
    with tempfile.TemporaryDirectory(dir=args.scratch, prefix="release-") as folder:
        src = Path(folder).resolve()
        with tarfile.open(source) as archive:
            archive.extractall(src, filter="data")
        outputs = build(src / f"scipy-{VERSION}", manual)
    if args.emit:
        emit(outputs, args.emit)
    else:
        compare(outputs, ROOT)


if __name__ == "__main__":
    main()
