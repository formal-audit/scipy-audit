"""Records shared by the release readers and Markdown renderer."""

from __future__ import annotations

import csv
import hashlib
import io
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

VERSION = "1.18.1"
NUMPY = "2.5.5"
MANUAL = "1.18.0"
TAG = "e4e854eaa8f18d807cd3496028e257e36caa93cc"
GITHUB = f"https://github.com/scipy/scipy/blob/v{VERSION}/"
DOCS = f"https://docs.scipy.org/doc/scipy-{MANUAL}/"
API = DOCS + "reference/index.html#api-definition"
ROOT = Path(__file__).resolve().parents[1]
UNKNOWN = object()
API_FIELDS = "symbol kind origin role topic section page reference source tests alias base_class scope module owner anchor"
SCOPES = ("public", "documented", "protocol", "compatibility", "exposed")


def clean(s):
    """Keep machine fields on a single line without absolute paths or object addresses."""
    s = re.sub(r" at 0x[0-9A-Fa-f]{6,}\b", "", str(s))
    return " ".join(s.replace("\u200b", "").split())


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def table(fields, rows):
    data = io.StringIO(newline="")
    writer = csv.writer(data, lineterminator="\n")
    fields = fields.split() if isinstance(fields, str) else fields
    writer.writerow(fields)
    for row in rows:
        if len(row) != len(fields):
            raise ValueError((fields, row))
        writer.writerow(row)
    return data.getvalue()


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@dataclass
class Entry:
    symbol: str
    module: str = ""
    kind: str = ""
    scope: str = ""
    origins: set[str] = field(default_factory=set)
    role: str = ""
    reference: str = ""
    source: str = ""
    tests: str = ""
    alias: str = ""
    base_class: str = ""
    owner: str = ""
    topic: str = ""
    section: str = ""
    page: str = ""
    anchor: str = ""
    obj: object = field(default=UNKNOWN, repr=False)
    parent: object = field(default=UNKNOWN, repr=False)

    @property
    def origin(self):
        return " ".join(sorted(self.origins))

    @property
    def leaf(self):
        return self.symbol.rpartition(".")[2]

    @property
    def public(self):
        return self.scope in SCOPES[:3]

    def record(self):
        return tuple(getattr(self, key) for key in API_FIELDS.split())


@dataclass(frozen=True)
class Placement:
    chapter: str
    headings: tuple[str, ...]
    name: str
    url: str
    kind: str


class Catalog:
    """A symbol has one owner, any number of reference placements and one audit location."""

    def __init__(self, src):
        self.src = Path(src)
        self.entries = {}
        self.modules = []
        self.policy = set()
        self.compat = []
        self.main = {}
        self.titles = {}
        self.chapters = []
        self.placements = defaultdict(list)
        self.sigs = defaultdict(list)
        self.fields = defaultdict(list)
        self.methods = defaultdict(list)
        self.fields_docs = []
        self.recipes = {}
        self.raw = {}
        self.manual = {}
        self.lookup = {}
        self.examples = []
        self.files = {}
        self.inventory = []
        self.routes = []
        self.matches = defaultdict(list)
        self.definitions = defaultdict(list)
        self.instances = {}
        self.callbacks = []
        self.choices = []
        self.returns = []
        self.tests = defaultdict(list)
        self.sources = {}
        self.info = {}
        self.alerts = defaultdict(list)

    def __getitem__(self, key):
        return self.entries[key]

    def add(self, name, origin, *, scope="", **meta):
        if name not in self.entries:
            self.entries[name] = Entry(name)
        e = self.entries[name]
        e.origins.update(origin.split())
        if scope and (not e.scope or SCOPES.index(scope) < SCOPES.index(e.scope)):
            e.scope = scope
        for k, v in meta.items():
            if k in ("obj", "parent"):
                if getattr(e, k) is UNKNOWN:
                    setattr(e, k, v)
            elif v and not getattr(e, k):
                setattr(e, k, v)
        return e

    def module_for(self, name):
        while name and name not in self.modules and name not in self.compat:
            name = name.rpartition(".")[0]
        return name

    def put(self, path, content):
        if path in self.files:
            raise ValueError("Duplicate output " + path)
        self.files[path] = content.rstrip("\n") + "\n"

    def csv(self, path, fields, rows, ordered=False):
        if not ordered:
            rows = sorted(set(rows))
        self.put(path, table(fields, rows))

    def alert(self, label, issue):
        self.alerts[label].append(issue)
