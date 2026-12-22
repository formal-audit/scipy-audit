"""Resolve documentation fragments and release locations against the pinned inputs."""

from __future__ import annotations

import re
import zipfile
from collections import defaultdict
from pathlib import Path

from lxml import html

from .model import DOCS, GITHUB, ROOT, sha256

MANUAL_LOCATION = re.compile(re.escape(DOCS) + r'([^\s",)]*?\.html)(#[\w.%-]+)?')
RELEASE_LINE = re.compile(
    r'(?:^|[\s"(,])((?:scipy|tools|benchmarks|doc|examples)/[^\s"()|,<>#]*?|meson\.options)#L([0-9]+)',
    re.MULTILINE,
)
WHEEL_HEADERS = {"scipy/linalg/cython_blas.pxd", "scipy/linalg/cython_lapack.pxd"}


def locations(c, manual):
    import scipy

    docs = defaultdict(set)
    lines = defaultdict(set)
    for content in c.files.values():
        for page, frag in MANUAL_LOCATION.findall(content):
            docs[page].add(frag[1:])
        for path, n in RELEASE_LINE.findall(content.replace(GITHUB, "")):
            lines[path].add(int(n))
    with zipfile.ZipFile(manual) as z:
        known = set(z.namelist())
        for page, labels in docs.items():
            if page not in known:
                raise ValueError(("Missing HTML page", page))
            labels.discard("")
            if labels:
                ids = set(html.fromstring(z.read(page)).xpath("//*[@id]/@id"))
                if labels - ids:
                    raise ValueError(
                        ("Missing HTML fragments", page, sorted(labels - ids))
                    )
    rows = []
    for path, sites in sorted(lines.items()):
        owner = "source"
        base = c.src
        if path in WHEEL_HEADERS:
            base = Path(scipy.__file__).resolve().parent.parent
            owner = "wheel"
        if path.startswith("examples/"):
            base = ROOT
            owner = "example"
        p = base / path
        if not p.is_file() or not p.resolve().is_relative_to(base.resolve()):
            raise ValueError(path)
        end = len(p.read_bytes().splitlines())
        if min(sites) < 1 or max(sites) > end:
            raise ValueError((path, min(sites), max(sites), end))
        rows.append((path, owner, end, sha256(p)))
    c.csv("release/locations.csv", "file origin lines sha256", rows)
