"""Read the pinned Sphinx inventory, its table order and structured contracts."""

from __future__ import annotations

import re
import zipfile
import zlib
from dataclasses import dataclass
from pathlib import Path

from lxml import html

from .model import DOCS, Placement, clean, sha256
from .sections import subdivisions

ZIP_HASH = "104a6fb25067eb7c75f26ba931cb36b9bb9f05b3624b575e2d8496a0783c4400"
INV_HASH = "892a718c58cb33ce4a716ac06bd6d80c2c4c184c795159feb68213a57acb7840"


def article(archive, path):
    return html.fromstring(archive.read(path)).xpath("//article")[0]


def label(node):
    return clean(node.text_content()).rstrip("#").removesuffix("[source]").strip()


def before_type(node):
    parts = [node.text or ""]
    for item in node:
        if item.get("class") == "classifier":
            break
        parts.extend((item.text_content(), item.tail or ""))
    return clean("".join(parts))


def headings(row):
    names = []
    for section in reversed(list(row.iterancestors("section"))):
        h = section.xpath("./h2|./h3|./h4|./h5|./h6")
        if h:
            names.append(label(h[0]))
    return tuple(names)


def inventory(c, archive):
    import hashlib

    data = archive.read("objects.inv")
    if hashlib.sha256(data).hexdigest() != INV_HASH:
        raise ValueError("Unexpected Sphinx inventory")
    records = zlib.decompress(data.split(b"\n", 4)[4]).decode("utf-8").splitlines()
    anchors = []
    for row in records:
        name, role, _, url, _ = row.split(" ", 4)
        if not role.startswith("py:"):
            continue
        url = url.removesuffix("$") + name if url.endswith("$") else url
        fragment = url.partition("#")[2].removeprefix("module-")
        if not fragment.startswith("scipy"):
            raise ValueError(row)
        if fragment == "scipy.special.cython_special" and role == "py:module":
            path, _, raw = url.partition("#")
            page = article(archive, path)
            if raw not in page.xpath(".//@id"):
                actual = page.xpath(".//section[h1]/@id")[0]
                anchors.append((name, path, raw, actual))
                url = path + "#" + actual
        c.inventory.append((name, role, fragment, DOCS + url))
        if role == "py:module":
            c.manual[fragment] = url
        if name == fragment:
            c.add(fragment, "reference", role=role, reference=DOCS + url)
    for name, _, target, url in c.inventory:
        if target not in c.entries or c[target].reference != url:
            raise ValueError(f"Unresolved Sphinx record {name}")
    c.csv(
        "interfaces/inventory.csv", "inventory_name role symbol reference", c.inventory
    )
    c.csv(
        "interfaces/inventory-links.csv",
        "symbol page inventory_fragment html_fragment",
        anchors,
    )


def structure(c, archive):
    from scipy._lib._public_api import PUBLIC_MODULES

    a = article(archive, "reference/index.html")
    api = [
        label(x)
        for x in a.xpath('.//section[@id="api-definition"]/ul//li/p')
        if label(x).startswith("scipy")
    ]
    c.policy = set(api) | set(PUBLIC_MODULES)
    c.modules = list(dict.fromkeys(api + PUBLIC_MODULES + list(c.manual)))
    for module in c.modules:
        e = c.add(
            module,
            "module",
            module=module,
            kind="module",
            scope="public" if module in c.policy else "documented",
        )
        if module in api:
            e.origins.add("api")
        if module in PUBLIC_MODULES:
            e.origins.add("module-list")
        if not e.reference:
            e.reference = DOCS + "reference/index.html#api-definition"
        page = c.manual.get(module, "reference/stats.html").partition("#")[0]
        if module == "scipy":
            page = "reference/main_namespace.html"
        chapter = page.removeprefix("reference/").removesuffix(".html")
        c.main[module] = chapter
        if chapter not in c.chapters:
            c.chapters.append(chapter)
        if chapter == "sparse":
            c.chapters.append("sparse.spmatrix_api")
    c.chapters.sort(
        key=lambda x: c.modules.index(
            "scipy" if x == "main_namespace" else "scipy." + x.split(".")[0]
        )
    )
    for n in c.chapters:
        a = article(archive, "reference/" + n + ".html")
        c.titles[n] = label(a.xpath(".//h1")[0])
        parse_summary(c, a, n)
    for e in c.entries.values():
        if e.module:
            continue
        e.module = c.module_for(e.symbol)
        if not e.module:
            raise ValueError("Unassigned record " + e.symbol)
        if not e.scope:
            e.scope = c[e.module].scope


def parse_summary(c, a, chapter, owner=""):
    path = (
        "reference/" + chapter + ".html"
        if not owner
        else c[owner].reference[len(DOCS) :].partition("#")[0]
    )
    for t in a.iter("table"):
        summary = "autosummary" in t.get("class", "")
        if not (summary or chapter in ("constants", "main_namespace") or owner):
            continue
        trail = headings(t) if not owner else ()
        if not owner and summary:
            first = t.xpath(".//td[1]//a/@title")
            if first:
                trail = subdivisions(chapter, trail, first[0].split(".")[-1])
        section = next(t.iterancestors("section"), None)
        url = DOCS + path
        if section is not None and section.get("id"):
            url += "#" + section.get("id")
        near = t.xpath('preceding::p[@class="rubric"][1]')
        category = label(near[0]) if near else ""
        if owner and not summary and category not in ("Methods", "Attributes"):
            continue
        for cell in t.xpath(".//tr/td[1]"):
            kind = "autosummary"
            name = ""
            if summary:
                links = cell.xpath(".//a/@href")
                if not links:
                    c.alert("unlinked autosummary", (chapter, label(cell)))
                    continue
                frag = links[0].partition("#")[2].removeprefix("module-")
                name = frag or links[0].split("/")[-1].removesuffix(".html")
                if name not in c.entries:
                    c.alert("non-inventory link", (chapter, name))
            elif owner:
                sig = label(cell)
                hit = re.fullmatch(r"([A-Za-z_]\w*)\s*(\(.*\))?", sig)
                if not hit:
                    continue
                name = owner + "." + hit[1]
                kind = category.lower()
                c.methods[owner].append((hit[1], hit[2] or "", kind))
            elif chapter == "constants":
                for item in re.split(r"\s*,\s*", label(cell)):
                    if not re.fullmatch(r"[A-Za-z_]\w*", item):
                        continue
                    if item in ("Attribute", "Quantity"):
                        continue
                    c.placements[chapter].append(
                        Placement(
                            chapter, trail, "scipy.constants." + item, url, "table"
                        )
                    )
                continue
            elif chapter == "main_namespace":
                name = "scipy." + label(cell)
                kind = "table"
            if name:
                key = owner or chapter
                c.placements[key].append(Placement(key, trail, name, url, kind))


@dataclass(frozen=True)
class Field:
    group: str
    name: str
    dtype: str
    parent: str = ""
    info: str = ""
    literals: tuple[str, ...] = ()
    code: tuple[str, ...] = ()
    linked: tuple[str, ...] = ()
    bullets: tuple[str, ...] = ()
    block: int = 0


def record_field(c, name, group, dt, parent=""):
    desc = dt.getnext()
    if desc is None or desc.tag != "dd":
        return
    title = before_type(dt)
    types = [label(t) for t in dt.xpath('./span[@class="classifier"]')]
    dtype = " ".join(types)
    if parent and title == "Contains" and not dtype and desc.xpath("./ul"):
        return
    if not (dtype or re.search(r"\w", title)):
        return
    linked = tuple(dt.xpath('.//a[starts-with(@title,"scipy.")]/@title'))
    text = clean(" ".join(label(x) for x in desc.xpath("./p")))
    code = tuple(label(x) for x in desc.xpath("./div//pre"))
    lits = tuple(
        label(x) for x in desc.xpath('./p//code|./p//em[@class="xref py py-obj"]')
    )
    bullets = tuple(
        label(x)
        for x in desc.xpath(
            "./dl/dt|./ul/li|./ol/li|./table/tbody/tr/td[1]|./div/table/tbody/tr/td[1]"
        )
    )
    block = len(dt.getparent().xpath("preceding-sibling::dl")) if parent else 0
    c.fields[name].append(
        Field(group, title, dtype, parent, text, lits, code, linked, bullets, block)
    )
    if not parent and group in (
        "Returns",
        "Yields",
        "Parameters",
        "Options",
        "Other Parameters",
        "Attributes",
    ):
        for sub in desc.xpath("./dl/dt"):
            record_field(c, name, group, sub, title or dtype)


def parse_detail(c, a, owner, url):
    for dt in a.xpath('.//dt[contains(@class,"sig-object")]'):
        sig = label(dt)
        if sig not in c.sigs[owner] and "(" in sig:
            c.sigs[owner].append(sig)
    for dt in a.xpath('.//dl[contains(@class,"field-list")]/dt'):
        group = label(dt).rstrip(":")
        dd = dt.getnext()
        if dd is None:
            continue
        for param in dd.xpath("./dl/dt"):
            record_field(c, owner, group, param)
    for code in a.xpath('.//pre[contains(. ,">>>")]'):
        c.examples.append((owner, url, code.text_content()))
    for t in a.xpath(
        './/table[.//th[contains(.,"Library")] or .//th[contains(.,"GPU")]]'
    ):
        cols = [label(th) for th in t.xpath("./thead/tr/th")]
        if "GPU" not in cols:
            continue
        for row in t.xpath("./tbody/tr"):
            cells = [label(td) for td in row.xpath("./td|./th")]
            if len(cells) != len(cols):
                raise ValueError((owner, cells, cols))
            for hardware, status in zip(cols[1:], cells[1:]):
                c.routes.append((owner, cells[0], hardware, status, url))


def details(c, archive):
    paths = sorted(
        p
        for p in archive.namelist()
        if p.startswith("reference/") and p.endswith(".html")
    )
    generated = {
        e.reference[len(DOCS) :].partition("#")[0]: e.symbol
        for e in c.entries.values()
        if e.reference.startswith(DOCS + "reference/generated/")
    }
    for path in paths:
        url = DOCS + path
        if path.startswith("reference/generated/"):
            name = generated[path]
            a = article(archive, path)
            if name not in a.xpath(".//@id"):
                c.alert("missing HTML id", name)
            parse_detail(c, a, name, url)
            if a.find(".//table") is not None:
                parse_summary(c, a, "", name)
        elif "-" in Path(path).stem:
            a = article(archive, path)
            title = label(a.xpath(".//h1")[0]).replace("’", "'").replace("‘", "'")
            func = "scipy." + Path(path).stem.split("-", 1)[0]
            match = re.fullmatch(r"(\w+)\((\w+)=['\"](.*?)['\"]\)", title)
            if match:
                func = func.rpartition(".")[0] + "." + match[1]
            if not match or func not in c.entries:
                raise ValueError((path, title))
            key = func + "(" + match[2] + "=" + repr(match[3]) + ")"
            c.recipes[key] = (func, match[2], match[3], url)
            parse_detail(c, a, key, url)
        elif Path(path).stem not in c.chapters + [
            "index",
            "sparse.migration_to_sparray",
        ]:
            raise ValueError(path)
    c.csv(
        "interfaces/backends.csv", "symbol library device support reference", c.routes
    )


def load_manual(c, path):
    if sha256(path) != ZIP_HASH:
        raise ValueError("Wrong manual archive")
    with zipfile.ZipFile(path) as archive:
        inventory(c, archive)
        structure(c, archive)
        details(c, archive)
