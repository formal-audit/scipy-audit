"""Render the checklist in reference order and assign stable local links."""

from __future__ import annotations

import hashlib
import itertools
import posixpath
import re
from collections import OrderedDict, defaultdict
from dataclasses import dataclass, field, fields

from .distributions import MULTIVARIATE
from .model import API_FIELDS, DOCS, GITHUB, Entry
from .native import BINDINGS
from .questions import QUESTIONS, object_intro, question, topic_intro
from .registries import Target

BINDING_KINDS = {"cdef", "cpdef", "ctype", "fused", "field", "struct", "callback"}
TARGET_TITLES = {
    "constants": "Physical constants by key",
    "errors": "Special function error policies",
    "solvers": "Solver methods",
    "solver-options": "Options by solver",
    "inputs": "Keywords, nested options and callback fields",
    "integrators": "Integrators and quadrature weights",
    "windows": "Window names and symmetry",
    "filters": "Digital and analog filter selectors",
    "distance": "Distance metrics and spellings",
    "sparse-formats": "Sparse format conversions",
    "dtype-loops": "Dtype loops",
    "results": "Fields and positions by call",
    "modes": "Input modes and parameter choices",
    "protocols": "Callbacks, dispatch and protocols",
    "files": "File formats and data access",
    "environment": "Environment variables",
    "commands": "Installed package interfaces",
    "build": "Build options",
    "serial": "Serialization",
    "native-calls": "Low-level call signatures",
    "language": "Language bindings",
    "notation": "Python notation",
    "variants": "Alternative call forms",
    "instances": "Members of concrete subclasses",
    "dispatch": "Array API dispatch by operation",
    "backend-cases": "CPU and GPU examples",
}


def code(s):
    return "`" + str(s).replace("`", "'") + "`"


def slug(s):
    text = s.lower().replace("()", "-result-")
    return re.sub("[^a-z0-9]+", "-", text).strip("-") or "item"


def as_name(s):
    return s.removeprefix("scipy.")


def local(page, to):
    path, mark, section = to.partition("#")
    name = posixpath.relpath(path, posixpath.dirname(page))
    return name + mark + section


def page_link(page, label, path):
    return f"[{label}]({local(page, path)})"


def eurl(e):
    return e.page + "#" + e.anchor


def link(e, origin, label=""):
    return page_link(origin, label or code(e.symbol), eurl(e))


def check_name(row):
    return row.symbol if isinstance(row, Entry) else row.contract


def short_label(text):
    return re.sub(r"\s*\(scipy(?:\.\w+)*\)$", "", text)


@dataclass
class Page:
    path: str
    title: str
    topic: str
    reference: str = ""
    lead: str = ""
    parent: str = ""
    links: list = field(default_factory=list)
    sections: dict = field(default_factory=OrderedDict)
    anchors: set = field(default_factory=set)
    title_id: str = ""
    owners: list = field(default_factory=list)

    def add(self, entry, where):
        name = check_name(entry)
        if entry.page:
            raise ValueError(("Duplicate checklist", name, entry.page, self.path))
        anchor = slug(as_name(name))
        if anchor in self.anchors or anchor.startswith("section-"):
            anchor += "-" + hashlib.sha256(name.encode()).hexdigest()[:8]
        if anchor in self.anchors:
            raise ValueError("Anchor collision " + name)
        self.anchors.add(anchor)
        entry.page = self.path
        entry.anchor = anchor
        if isinstance(entry, Entry):
            entry.topic = self.topic
            entry.section = " / ".join(where)
        self.sections.setdefault(where, []).append(entry)

    def nav(self, label, target):
        if (label, target) not in self.links:
            self.links.append((label, target))

    def block(self, heading, entry):
        self.sections.setdefault(heading, []).append(entry)


def class_file(e):
    module = e.module.removeprefix("scipy.").replace("scipy", "main")
    if e.kind == "distribution":
        return "distributions/" + e.leaf + ".md"
    if e.kind == "ufunc":
        return "objects/" + module + "/ufunc-" + e.leaf.lstrip("_")[0].lower() + ".md"
    return "objects/" + module + "/" + e.leaf + ".md"


def binding_family(name):
    if name.startswith(("s", "d", "c", "z")):
        return {
            "s": "Single precision real",
            "d": "Double precision real",
            "c": "Single precision complex",
            "z": "Double precision complex",
        }[name[0]]
    return "Auxiliary routines"


def chapter_file(key):
    return "reference/" + key.replace("_result_classes", "result_classes") + ".md"


class Layout:
    def __init__(self, c):
        self.c = c
        self.pages = OrderedDict()
        self.order = []
        self.object_pages = {}
        self.module_pages = {}
        self.public_members = defaultdict(list)
        self.extras = defaultdict(list)
        self.primary = {}
        self.topics = []
        self.progress = {}
        self.targets = c.info["targets"]
        self.platform_loops = defaultdict(list)
        for _, profile, _, status, contract in c.info["platform_loops"]:
            self.platform_loops[contract].append((profile, status))
        self.instances = {}
        self.loops = defaultdict(list)
        self.results = defaultdict(list)
        self.forms = defaultdict(list)
        self.observed = defaultdict(list)
        self.result_objects = defaultdict(set)
        for _, _, path, _, public_class, _, _ in c.info["result_objects"]:
            self.result_objects[path].add(public_class)
        self.aliases = defaultdict(list)
        self.shapes = {}
        for e in c.entries.values():
            if e.alias and e.public:
                self.aliases[e.alias].append(e)
            if e.kind == "instance":
                self.instances[e.owner] = e
            elif e.owner and e.public and "cimport" not in e.origins:
                self.public_members[e.owner].append(e)
        for (
            owner,
            case,
            path,
            kind,
            position,
            ty,
            container,
            decl,
            evidence,
            loc,
        ) in c.info["observations"]:
            self.observed[path].append((case, kind, position, ty, decl))
        self.c.titles["sparse.spmatrix_api"] = "Sparse matrices (scipy.sparse)"
        self.c.titles["stats.distributions"] = (
            "Distribution re-exports (scipy.stats.distributions)"
        )
        self.c.main["scipy.stats.distributions"] = "stats.distributions"
        for name in c.chapters:
            self.topics.append(name)
            if name == "stats":
                self.topics.append("stats.distributions")

    def page(self, path, title, topic, **kwargs):
        if path not in self.pages:
            self.pages[path] = Page(path, title, topic, **kwargs)
        return self.pages[path]

    def add(self, page, e, section):
        page.add(e, section)
        self.progress[check_name(e)] = check_name(e)

    def reference(self):
        c = self.c
        refs = defaultdict(list)
        for e in c.entries.values():
            if e.kind == "module" and e.symbol in c.modules:
                refs[c.main[e.module]].append(e)
        for key in self.topics:
            title = c.titles[key]
            url = (
                DOCS + "reference/" + key + ".html"
                if key != "stats.distributions"
                else DOCS + "reference/index.html#api-definition"
            )
            page = self.page(
                chapter_file(key), title, title, reference=url, lead=topic_intro(key)
            )
            for e in sorted(
                refs[key],
                key=lambda x: (x.symbol.count("."), c.modules.index(x.symbol)),
            ):
                self.add(page, e, ("Import paths",))
                self.module_pages[e.symbol] = page.path
            if key == "sparse.spmatrix_api":
                page.parent = "scipy.sparse"
        placements = {p.name for key in self.topics for p in c.placements[key]}
        for key in self.topics:
            page = self.pages[chapter_file(key)]
            members = []
            for p in c.placements[key]:
                if p.name not in c.entries:
                    raise ValueError(p)
                e = c[p.name]
                if e.kind == "module":
                    continue
                if p.kind == "table":
                    e.origins.add("table")
                    if not e.role:
                        e.reference = p.url
                headings = p.headings or ("Functions and objects",)
                if (
                    key == "constants"
                    and headings[0] == "Constants database"
                    and not c["scipy.constants.physical_constants"].page
                ):
                    self.add(page, c["scipy.constants.physical_constants"], headings)
                if e.page:
                    if e not in page.sections.get(headings, []):
                        page.block(headings, e)
                else:
                    self.add(page, e, headings)
            for e in c.entries.values():
                if (
                    e.page
                    or e.owner
                    or not e.public
                    or e.symbol in placements
                    or c.main.get(e.module) != key
                    or "cimport" in e.origins
                ):
                    continue
                members.append(e)
            for e in sorted(members, key=lambda e: e.symbol.lower()):
                title = "Other exports"
                if e.alias:
                    title = "Re-exports and aliases"
                if key == "stats.distributions":
                    title = {
                        "distribution": "Distribution objects",
                        "class": "Distribution classes",
                        "function": "Functions",
                    }.get(e.kind, title)
                self.add(page, e, (title,))
        for name in c.modules:
            e = c[name]
            page = self.pages[e.page]
            parent = name.rpartition(".")[0]
            if parent and c[parent].page != page.path:
                page.parent = parent
                self.pages[c[parent].page].nav(code(name), page.path)
        self.pages[chapter_file("sparse")].nav(
            "Sparse matrices", chapter_file("sparse.spmatrix_api")
        )
        self.pages[chapter_file("sparse.spmatrix_api")].nav(
            "Sparse arrays", chapter_file("sparse")
        )
        for key in BINDINGS:
            page = self.pages[c[key].page]
            page.nav("Cython declarations", "native/bindings.csv")
            page.nav("Capsule signatures", "native/capsules.csv")
            page.nav("Native index", "native/README.md")
        for symbol, kind, sig, parts, installed, source, python in c.info["bindings"]:
            e = c[symbol]
            if e.page:
                continue
            page = self.pages[c[e.module].page]
            if kind in ("ctype", "struct", "callback", "fused"):
                h = ("Types and callbacks",)
            elif e.module.startswith("scipy.linalg."):
                h = ("Cython functions", binding_family(e.leaf))
            elif e.module.startswith("scipy.special."):
                h = ("Python and Cython" if python == "yes" else "Cython functions",)
            else:
                h = ("Root finders",)
            self.add(page, e, h)
            if kind == "struct":
                for child in c.entries.values():
                    if child.owner == e.symbol:
                        self.add(page, child, h)

    def objects(self):
        c = self.c
        for key in c.info["owners"]:
            e = c[key]
            if e.alias and e.public and e.owner == "":
                continue
            if key.endswith("()"):
                continue
            if not self.public_members.get(key):
                continue
            if e.kind == "ufunc":
                title = "Universal functions beginning with " + code(e.leaf[0].upper())
                page = self.page(class_file(e), title, e.topic, parent=e.module)
                prefix = (code(key),)
            else:
                page = self.page(
                    class_file(e),
                    code(key),
                    e.topic,
                    parent=e.symbol,
                    reference=e.reference,
                    lead=object_intro(c, e),
                )
                prefix = ()
            page.nav("Object index", "objects/README.md")
            page.owners.append(key)
            self.object_pages[key] = page.path
            self.allocate_members(e, page, prefix)
            if key in self.instances:
                val = self.instances[key]
                self.add(page, val, ("Frozen distribution",))
                self.allocate_members(val, page, ("Frozen distribution",))
                page.nav("Distributions", "distributions/README.md")

        for e in c.entries.values():
            if e.public and not e.page and e.alias and e.owner:
                primary = c[e.alias]
                if not primary.page:
                    raise ValueError(("Missing primary", e.symbol, e.alias))
                e.page, e.anchor, e.topic, e.section = (
                    primary.page,
                    primary.anchor,
                    primary.topic,
                    primary.section,
                )
                self.progress[e.symbol] = e.alias
        for e in c.entries.values():
            if e.public and not e.page:
                raise ValueError(
                    ("Missing public checklist", e.symbol, e.kind, e.owner)
                )

    def allocate_members(self, e, page, prefix):
        c = self.c
        known = {p.name: i for i, p in enumerate(c.placements.get(e.symbol, ()))}
        fields = {}
        for item in c.fields.get(e.symbol, ()):
            if item.group == "Attributes":
                for token in item.name.partition(":")[0].split(","):
                    fields[e.symbol + "." + token.strip()] = len(fields)

        def rank(m):
            group = (
                "Documented attributes"
                if m.symbol in fields
                else "Documented members"
                if m.symbol in known or "reference" in m.origins
                else "Special methods"
                if m.leaf.startswith("__")
                else "Methods"
                if m.kind in ("method", "function")
                else "Attributes and properties"
            )
            if "unresolved" in m.origins:
                group = "Declarations absent at runtime"
            order = (
                "Documented attributes",
                "Documented members",
                "Methods",
                "Attributes and properties",
                "Special methods",
                "Declarations absent at runtime",
            )
            return (
                order.index(group),
                fields.get(m.symbol, known.get(m.symbol, 100000)),
                m.leaf.lower(),
                m.leaf,
                group,
            )

        for m in sorted(self.public_members[e.symbol], key=rank):
            group = rank(m)[-1]
            self.add(page, m, prefix + (group,))

    def other(self):
        c = self.c
        for e in sorted(c.entries.values(), key=lambda x: x.symbol):
            if e.page:
                continue
            if e.scope == "exposed":
                page = self.page(
                    "modules/exposed.md",
                    "Other visible names",
                    "Visible names",
                    lead="These names are reachable through Python attributes. The module policy and reference do not establish a public contract for them.",
                )
            elif e.scope == "compatibility":
                page = self.page(
                    "modules/compatibility.md",
                    "Compatibility imports",
                    "Compatibility",
                    lead="SciPy’s public API tests separate these namespaces from supported imports. Check warnings and forwarding without relying on private modules for new code.",
                )
            else:
                raise ValueError(e.symbol)
            self.add(page, e, (code(e.module),))
        for group, seq in itertools.groupby(
            sorted(
                self.targets.values(),
                key=lambda t: (
                    t.group,
                    t.owner.split(".")[1] if t.group == "results" else "",
                ),
            ),
            lambda t: t.group,
        ):
            for t in seq:
                path = "interfaces/" + group + ".md"
                topic = TARGET_TITLES[group]
                if group == "dtype-loops":
                    path = "kernels/loops.md"
                if group in ("results", "modes"):
                    short = t.owner.split(".")[1]
                    path = "interfaces/" + group + "/" + short + ".md"
                    topic = (
                        "Result fields for "
                        if group == "results"
                        else "Parameter choices for "
                    ) + code("scipy." + short)
                page = self.page(path, topic, topic)
                self.add(page, t, (t.section,))
                self.extras[t.owner].append(t)
                if t.group == "results":
                    self.results[t.owner].append(t)
                if t.group == "dtype-loops":
                    self.loops[t.owner].append(t)

    def prepare(self):
        self.reference()
        self.objects()
        self.other()
        for page in self.pages.values():
            for items in page.sections.values():
                for e in items:
                    if isinstance(e, Entry) and e.symbol not in self.primary:
                        self.primary[e.symbol] = e
                        self.order.append(e.symbol)
        for e in self.c.entries.values():
            if e.symbol not in self.primary:
                self.order.append(e.symbol)
        if len(self.order) != len(self.c.entries):
            raise ValueError("Duplicate entries")
        if self.progress.keys() != self.targets.keys() | self.c.entries.keys():
            raise ValueError("Missing progress keys")

    def data(self):
        c = self.c
        c.csv(
            "api.csv", API_FIELDS, (c[key].record() for key in self.order), ordered=True
        )
        columns = [f.name for f in fields(Target)]
        c.csv(
            "interfaces/targets.csv",
            columns,
            (tuple(getattr(t, k) for k in columns) for t in self.targets.values()),
            ordered=True,
        )
        c.csv(
            "interfaces/manual.csv",
            "chapter section symbol table reference",
            (
                (key, " / ".join(p.headings), p.name, p.kind, p.url)
                for key, seq in c.placements.items()
                for p in seq
            ),
            ordered=True,
        )
        c.csv(
            "interfaces/aliases.csv",
            "symbol target progress",
            ((n, e.alias, self.progress[n]) for n, e in c.entries.items() if e.alias),
        )
        c.csv(
            "interfaces/modules.csv",
            "module topic scope origin page reference source",
            (
                (
                    n,
                    c[n].topic,
                    c[n].scope,
                    c[n].origin,
                    c[n].page,
                    c[n].reference,
                    c[n].source,
                )
                for n in c.modules + c.compat
            ),
            ordered=True,
        )
        c.csv(
            "interfaces/choices.csv",
            "symbol parameter evidence choice reference",
            c.choices,
        )
        c.csv(
            "interfaces/callbacks.csv",
            "symbol parameter form type reference",
            c.callbacks,
        )

    def entry_line(self, page, e):
        c = self.c
        parts = []
        if e.alias and e.alias in c.entries:
            parts.append(
                ("Alias of " if e.public else "See ")
                + link(c[e.alias], page.path)
                + "."
            )
        if "unresolved" in e.origins:
            declaration = (
                "Declared by the type stub."
                if "stub" in e.origins
                else "Listed in the manual."
            )
            parts.append(
                declaration
                + " No public attribute was found on the class or sample instance."
            )
        if e.scope == "documented" and e.kind == "module":
            parts.append("Documented namespace.")
        if "platform" in e.origins:
            parts.append("Windows.")
        if e.kind == "module" and e.symbol == "scipy.odr":
            parts.append("Deprecated. Requires a Fortran build.")
        if text := question(c, e):
            parts.append(text)
        jumps = []
        key = e.alias or e.symbol
        if key in self.object_pages and not e.owner:
            path = self.object_pages[key]
            children = self.public_members[key]
            if e.kind == "ufunc" and children:
                first = next(
                    iter(
                        self.pages[path].sections[k][0]
                        for k in self.pages[path].sections
                        if k[0] == code(key)
                    )
                )
                path = eurl(first)
            jumps.append(page_link(page.path, "Members", path))
        if e.public:
            first = {}
            for t in self.extras.get(key, []):
                if t.group not in first:
                    first[t.group] = t
            for group, item in first.items():
                label = {
                    "results": "Results",
                    "dtype-loops": "Loops",
                    "constants": "Keys",
                    "solvers": "Methods",
                    "solver-options": "Solver options",
                    "modes": "Options",
                    "distance": "Metrics",
                    "errors": "Actions",
                    "filters": "Filters",
                    "integrators": "Choices",
                    "windows": "Windows",
                    "sparse-formats": "Formats",
                    "protocols": "Protocols",
                    "environment": "Environment",
                    "files": "Format",
                    "commands": "Command",
                    "build": "Build",
                    "variants": "Forms",
                    "native-calls": "Callbacks",
                    "serial": "State",
                    "notation": "Notation",
                    "language": "Binding",
                }.get(group, "Details")
                label = {
                    "dispatch": "Array API",
                    "backend-cases": "Backend examples",
                    "instances": "Concrete types",
                    "inputs": "Inputs",
                }.get(group, label)
                jumps.append(link(item, page.path, label))
        if "cimport" in e.origins:
            parts.append(code(e.kind) if e.kind != "function" else code("cpdef"))
        if not e.alias and e.scope in {"exposed", "compatibility"}:
            parts.append(code(e.kind))
        if jumps:
            parts.append(" · ".join(jumps))
        display = code(e.symbol)
        if (
            (e.role or "table" in e.origins)
            and e.reference
            and "cimport" not in e.origins
        ):
            display = f"[{display}]({e.reference})"
        elif (
            e.source
            and (
                not e.owner
                or e.scope == "exposed"
                or "cimport" in e.origins
                or "stub" in e.origins
                and "unresolved" in e.origins
            )
            or e.owner
            and c.sources.get(e.symbol)
            in {
                "definition",
                "assignment",
                "runtime",
            }
        ):
            display = f"[{display}]({GITHUB + e.source})"
        return " ".join([display, *parts])

    def target_line(self, page, t):
        c = self.c
        text = code(t.contract)
        parts = []
        if t.kind.startswith("result "):
            data = self.observed[t.contract]
            fields = list(
                dict.fromkeys(
                    ty if kind not in ("method", "property") else kind
                    for _, kind, _, ty, _ in data
                )
            )
            positions = list(dict.fromkeys(pos for _, _, pos, _, _ in data if pos))
            parts += list(map(code, fields[:4]))
            if positions:
                parts.append("at " + ", ".join(code("[" + p + "]") for p in positions))
            if t.target in c.entries:
                parts.append(link(c[t.target], page.path, "Member"))
            for name in sorted(self.result_objects[t.contract]):
                parts.append(link(c[name], page.path))
        elif t.group == "dtype-loops":
            text = code(t.value)
            for profile, status in self.platform_loops[t.contract]:
                label = "Windows" if profile == "win" else profile
                note = (
                    label + " profile" if status == "present" else "Absent on " + label
                )
                parts.append(page_link(page.path, note, "release/differences.csv"))
            if "diff_n=" in t.contract:
                text = (
                    code(t.contract.partition("(")[2].partition(")")[0]) + " · " + text
                )
        elif t.group == "constants":
            text = code(t.value)
            if t.target:
                parts.append("Alias of " + code(t.target))
        elif t.target in c.entries:
            parts.append(link(c[t.target], page.path))
        elif t.target in self.targets:
            parts.append(link(self.targets[t.target], page.path, "Method"))
        elif (
            t.group
            in {
                "windows",
                "filters",
                "integrators",
                "protocols",
                "files",
                "build",
                "commands",
                "environment",
                "modes",
                "native-calls",
                "notation",
                "language",
                "variants",
                "serial",
            }
            and t.target
        ):
            parts.append(t.target)
        if t.group in {"solver-options", "inputs"}:
            parts.append(t.kind)
            if t.value:
                parts.append(code(t.value))
        if t.group == "instances":
            parts.append(code(t.value))
        if t.group in {"dispatch", "backend-cases"}:
            parts.append(t.target)
        elif t.scope == "exposed":
            parts.append(
                "Observed on a subclass"
                if t.group == "instances"
                else "Implementation spelling"
            )
        if (
            t.group in ("solvers", "solver-options", "variants", "inputs")
            and t.reference
            or t.group == "modes"
            and t.scope == "documented"
            and t.reference
        ):
            text = f"[{text}]({t.reference})"
        elif t.source and t.group != "results":
            text = f"[{text}]({GITHUB + t.source})"
        return " · ".join([text, *parts])

    def markdown(self, page, seen):
        c = self.c
        path = page.path
        rows = ["# " + page.title, ""]
        nav = [page_link(path, "All topics", "README.md")]
        if page.parent:
            nav.append(link(c[page.parent], path))
        if page.reference:
            nav.append("[SciPy reference](" + page.reference + ")")
        nav.append(page_link(path, "Audit guide", "guide.md"))
        rows.extend([" · ".join(nav), ""])
        if page.links:
            rows.extend([" · ".join(page_link(path, *item) for item in page.links), ""])
        if page.lead:
            rows.extend([page.lead, ""])
        if path in ("interfaces/dispatch.md", "interfaces/backend-cases.md"):
            rows += [
                " · ".join(
                    page_link(path, *v)
                    for v in (
                        ("Runtime metadata", "interfaces/array-api.csv"),
                        ("Reference tables", "interfaces/backends.csv"),
                        ("Wrapper changes", "release/configuration-differences.csv"),
                        ("Examples", "interfaces/backend-cases.csv"),
                        ("Run", "examples/backends.py"),
                    )
                ),
                "",
                "The reference tables describe advertised support. The examples record CPU or GPU inputs, result devices and agreement with NumPy on the chosen values. An output device does not identify every intermediate operation. Exceptions and unadvertised combinations are review leads.",
                "",
            ]
        if path.startswith("interfaces/modes/"):
            rows += [
                " · ".join(
                    (
                        page_link(
                            path, "Choices by topic", "interfaces/modes/README.md"
                        ),
                        page_link(path, "Evidence", "interfaces/choices.csv"),
                        page_link(
                            path, "Comparison sites", "interfaces/comparisons.csv"
                        ),
                    )
                ),
                "",
                "A value from an implementation comparison may be internal or rejected. Check the surrounding branch and the public documentation before treating it as accepted input.",
                "",
            ]
        if path == "interfaces/variants.md":
            rows += [
                "The callback expressions illustrate how arguments appear in the manual. Check the calling context, return shape and error behavior in the linked documentation.",
                "",
            ]
        if path.startswith("interfaces/results/"):
            rows.extend(
                [
                    "A field can depend on arguments or solver choice. Use the "
                    + page_link(path, "observations", "interfaces/observations.csv")
                    + " to identify the producing example. Bracketed indices denote tuple or sequence positions.",
                    "",
                ]
            )
        section_ids = {}
        counters = defaultdict(int)
        for key in page.sections:
            if not key:
                continue
            if key[0] in section_ids:
                continue
            short = slug(key[0])
            short = short.removeprefix("scipy-")
            counters[short] += 1
            label = "section-" + short
            if counters[short] > 1:
                label += "-" + str(counters[short])
            section_ids[key[0]] = label
        if len(section_ids) > 2 and len(section_ids) <= 60:
            rows += [
                " · ".join(
                    "[" + name + "](#" + ident + ")"
                    for name, ident in section_ids.items()
                ),
                "",
            ]
        prev = ()
        heads = set()
        for trail, items in page.sections.items():
            shared = 0
            while (
                shared < len(trail)
                and shared < len(prev)
                and trail[shared] == prev[shared]
            ):
                shared += 1
            for depth, h in enumerate(trail):
                if depth < shared:
                    continue
                if not depth and h not in heads:
                    rows += ['<a id="' + section_ids[h] + '"></a>', ""]
                    heads.add(h)
                title = h
                if h.startswith("scipy."):
                    if h in c.entries:
                        title = link(c[h], path)
                    elif h in self.targets and self.targets[h].page != path:
                        title = link(self.targets[h], path, code(h))
                    else:
                        title = code(h)
                rows += ["#" * min(6, depth + 2) + " " + title, ""]
            prev = trail
            for entry in items:
                name = check_name(entry)
                if name in seen or entry.page != path:
                    rows += ["- " + link(entry, path)]
                    continue
                seen.add(name)
                label = (
                    self.entry_line(page, entry)
                    if isinstance(entry, Entry)
                    else self.target_line(page, entry)
                )
                rows += ['- [ ] <a id="' + entry.anchor + '"></a>' + label]
            rows += [""]
        return "\n".join(rows)

    def render(self):
        if stale := QUESTIONS.keys() - self.c.entries.keys():
            raise ValueError(("Unknown question keys", sorted(stale)))
        self.prepare()
        self.data()
        seen = set()
        for name, page in self.pages.items():
            self.c.put(name, self.markdown(page, seen))
        expected = set(self.progress.values())
        if seen != expected:
            raise ValueError(("Checklist omissions", list(expected - seen)[:10]))
        self.indexes()

    def indexes(self):
        c = self.c
        module_index = "modules/README.md"
        rows = [
            "# Modules and import paths",
            "",
            "[Topics](../README.md) · [Interface index](../interfaces/README.md) · [Modules](../interfaces/modules.csv) · [Namespace evidence](../interfaces/namespaces.csv) · [Fresh imports](../release/imports.csv)",
            "",
            "Follow a module to its import checkbox. Compare the [reference policy](https://docs.scipy.org/doc/scipy-1.18.0/reference/index.html#api-definition) with [SciPy’s module list](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_public_api.py) and its [public API tests](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/tests/test_public_api.py). The `api` and `module-list` tags distinguish these sources. A `reference` tag identifies an entry in the Sphinx inventory.",
            "",
            "| Import | Scope | Evidence |",
            "| --- | --- | --- |",
        ]
        for key in c.modules:
            e = c[key]
            rows.append(f"| {link(e, module_index)} | {e.scope} | {code(e.origin)} |")
        rows += [
            "",
            "## Interpreting scope",
            "",
            "The primary queue covers `public` names under the release policy and export rules, `documented` interfaces supported by the manual or declarations, and `protocol` operations reached through Python syntax or extension hooks. An unresolved declaration stays in the [discrepancy register](../interfaces/unresolved.csv).",
            "",
            "[Compatibility imports](compatibility.md) track forwarding and deprecated namespaces. [Other visible names](exposed.md) include incidental bindings, helpers and names outside the public export lists. See [upstream exclusions](../interfaces/exclusions.csv), [warnings](../interfaces/warnings.csv) and [alias targets](../interfaces/aliases.csv). A name visible through `dir` or the module dictionary alone can have narrower support than an explicit export.",
            "",
            "## Import behavior",
            "",
            "The [import observations](../release/imports.csv) distinguish eager imports, lazy attribute lookup, `from` imports and direct module imports. Compare the object identity and warning columns. The main namespace and each public or documented module are probed in fresh interpreters. Run `python3 -m auditlib.imports` in the [reference environment](../release/README.md#reproduce-the-map) to repeat the comparison.",
            "",
            "Use `python3 audit.py --kind module --names` for the primary queue and `python3 audit.py --scope compatibility --kind module --names` for compatibility imports.",
        ]
        c.put(module_index, "\n".join(rows))
        name = "objects/README.md"
        objects = defaultdict(list)
        families = defaultdict(list)
        for key, path in self.object_pages.items():
            e = c[key]
            if e.kind == "distribution":
                family = next(
                    (
                        " / ".join(p.headings)
                        for p in c.placements["stats"]
                        if p.name == key
                    ),
                    "Other exports",
                )
                families[family].append(e)
            else:
                objects[e.module].append(e)
        top = " · ".join(
            page_link(name, *x)
            for x in (
                ("All topics", "README.md"),
                ("Distributions", "distributions/README.md"),
                ("Member lookup", "interfaces/members.csv"),
                ("Python protocols", "interfaces/protocols.csv"),
            )
        )
        rows = [
            "# Objects and members",
            "",
            top,
            "",
            "Choose an object to inspect its methods, attributes and Python special methods. The owning topic lists the class or factory itself.",
            "",
        ]
        for mod in c.modules:
            if not objects[mod]:
                continue
            rows += ["## " + link(c[mod], name), ""]
            if mod == "scipy.special":
                paths = sorted(
                    {
                        self.object_pages[o.symbol]
                        for o in objects[mod]
                        if o.kind == "ufunc"
                    }
                )
                rows += [
                    "Universal functions by initial",
                    "",
                    " · ".join(page_link(name, p[-4].upper(), p) for p in paths),
                    "",
                ]
            regular = [o for o in objects[mod] if o.kind != "ufunc"]
            if regular:
                rows += [
                    " · ".join(
                        page_link(name, code(o.leaf), self.object_pages[o.symbol])
                        for o in sorted(regular, key=lambda o: o.leaf.lower())
                    ),
                    "",
                ]
        c.put(name, "\n".join(rows))
        name = "distributions/README.md"
        top = " · ".join(
            page_link(name, *x)
            for x in (
                ("Statistics", "reference/stats.md"),
                ("Other objects", "objects/README.md"),
                ("Bindings", "interfaces/distributions.csv"),
                ("Shape domains", "interfaces/shape-domains.csv"),
                ("Frozen members", "interfaces/frozen.csv"),
            )
        )
        rows = [
            "# Probability distributions",
            "",
            top,
            "",
            "Choose a family to compare calls on the generator with calls after parameters have been bound. In a path such as `gamma().cdf` the parentheses stand for construction with valid shape parameters. The shape column lists distribution parameters separately from `loc` and `scale`.",
            "",
        ]
        for h, seq in families.items():
            rows += [
                "## "
                + h.removeprefix("Probability distributions / ").removesuffix(
                    " / Families"
                ),
                "",
                "| Family | Shape parameters | Import |",
                "| --- | --- | --- |",
            ]
            for e in sorted(seq, key=lambda o: o.leaf.lower()):
                shape = getattr(e.obj, "shapes", None)
                param = (
                    code(shape)
                    if shape
                    else "See signature"
                    if e.leaf in MULTIVARIATE
                    else ""
                )
                rows += [
                    "| "
                    + page_link(name, code(e.leaf), self.object_pages[e.symbol])
                    + " | "
                    + param
                    + " | "
                    + link(e, name)
                    + " |"
                ]
            rows += [""]
        c.put(name, "\n".join(rows))
        name = "interfaces/results/README.md"
        modepage = "interfaces/modes/README.md"
        modeindex = [
            "# Parameter choices",
            "",
            "[Interface index](../README.md) · [All choices](../choices.csv) · [Choice checklist paths](../modes.csv) · [Conditions](../conditions.csv) · [Method trials](../method-trials.csv) · [Source comparisons](../comparisons.csv) · [Solver options](../solver-options.md)",
            "",
            "Use a parameter checklist to test each known spelling or value. A declaration, list or description comes from the manual. A comparison or pattern comes from a test against a literal in the source. It can identify a rejected value, internal sentinel or normalized spelling. Registries such as metrics and solver methods have dedicated pages.",
            "",
        ]
        for path, page in sorted(self.pages.items()):
            if path.startswith("interfaces/modes/"):
                modeindex += [
                    "- "
                    + page_link(
                        modepage,
                        page.title.removeprefix("Parameter choices for "),
                        path,
                    )
                ]
        c.put(modepage, "\n".join(modeindex))
        rows = [
            "# Observed return paths",
            "",
            "[Interface index](../README.md) · [Call examples](../trials.csv) · [Observed fields](../observations.csv) · [Declared fields](../returns.csv) · [Fields by example](../return-fields.csv) · [Object routes](../result-objects.csv) · [Run the examples](../../examples/results.py)",
            "",
            "Choose a producing function or module to review its result. Output positions, named attributes and mapping keys have different access rules. Consult the producing example before treating a path as available under another set of arguments.",
            "",
        ]
        for path, page in sorted(self.pages.items()):
            if not path.startswith("interfaces/results/"):
                continue
            rows += [
                "- "
                + page_link(name, page.title.removeprefix("Result fields for "), path)
            ]
        c.put(name, "\n".join(rows))
