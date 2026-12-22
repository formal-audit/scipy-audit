"""Read the release manifest while treating Markdown checkbox state as editable."""

from __future__ import annotations

import hashlib
import re

from .model import ROOT, read

MANIFEST = "release/index.csv"
STATIC = (
    "native/lp64.csv",
    "native/ilp64.csv",
    "native/mixed.csv",
    "implementation/compiled.csv",
    "release/artifacts.csv",
    "release/backends.csv",
    "release/gpu.csv",
    "release/baseline.csv",
    "release/configurations.csv",
    "release/configuration-differences.csv",
    "release/differences.csv",
    "release/import-failures.csv",
    "release/imports.csv",
    "release/profiles.csv",
    "release/wheel-files.csv",
)
STATE = re.compile(r'(?m)^- \[([ xX])\] (?=<a id=")')


def stripped(path, text):
    return STATE.sub("- [ ] ", text) if path.endswith(".md") else text


def digest(path, text):
    return hashlib.sha256(stripped(path, text).encode("utf-8")).hexdigest()


def seal(c):
    rows = [(p, "generated", digest(p, text)) for p, text in c.files.items()]
    for name in STATIC:
        rows.append(
            (
                name,
                "observation",
                digest(name, (ROOT / name).read_text(encoding="utf-8")),
            )
        )
    for path in (ROOT / "examples").glob("*"):
        if path.suffix in {".py", ".pyx"}:
            name = path.relative_to(ROOT).as_posix()
            rows.append(
                (name, "example", digest(name, path.read_text(encoding="utf-8")))
            )
    c.csv(MANIFEST, "file input sha256", rows)


def drift(root=ROOT):
    names = set()
    for row in read(root / MANIFEST):
        key = row["file"]
        path = root / key
        if key in names or not path.resolve().is_relative_to(root.resolve()):
            yield "invalid manifest path " + key
            continue
        names.add(key)
        if not path.is_file():
            yield "missing " + key
        elif digest(key, path.read_text(encoding="utf-8")) != row["sha256"]:
            yield "content differs " + key
    for name in STATIC:
        if name not in names:
            yield "missing observation " + name
    for folder in (
        "reference",
        "interfaces",
        "modules",
        "kernels",
        "distributions",
        "objects",
        "implementation",
        "native",
        "release",
    ):
        for path in sorted((root / folder).rglob("*")):
            if path.is_file() and path.suffix in {".csv", ".md", ".json"}:
                key = path.relative_to(root).as_posix()
                if key not in names and key != MANIFEST and path.name != "README.md":
                    yield "unlisted output " + key
