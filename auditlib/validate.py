"""Offline checks for checklist ownership, links, inventory and recorded evidence."""

from __future__ import annotations

import hashlib
import json
import posixpath
import re
import zlib
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

from .lookup import Index, key, path, rows, states
from .manifest import drift
from .model import DOCS, GITHUB, ROOT, SCOPES, read

INVENTORY_DIGEST = "892a718c58cb33ce4a716ac06bd6d80c2c4c184c795159feb68213a57acb7840"
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
LOCAL = re.compile(r"\]\(([^()\s]+?)\)")
LINE = re.compile(r"^(.+)#L([1-9]\d*)$")


def verify_inventory(file, root=ROOT):
    data = Path(file).read_bytes()
    if hashlib.sha256(data).hexdigest() != INVENTORY_DIGEST:
        raise ValueError("Inventory hash differs from the pinned manual")
    alternate = {
        row["symbol"]: row for row in read(root / "interfaces/inventory-links.csv")
    }
    wanted = set()
    for row in zlib.decompress(data.split(b"\n", 4)[4]).decode().splitlines():
        name, role, _, url, _ = row.split(" ", 4)
        if not role.startswith("py:"):
            continue
        if url.endswith("$"):
            url = url[:-1] + name
        symbol = url.partition("#")[2].removeprefix("module-")
        if symbol in alternate:
            link = alternate[symbol]
            if url != link["page"] + "#" + link["inventory_fragment"]:
                raise ValueError(url)
            url = link["page"] + "#" + link["html_fragment"]
        wanted.add((name, role, symbol, DOCS + url))
    actual = {
        (r["inventory_name"], r["role"], r["symbol"], r["reference"])
        for r in read(root / "interfaces/inventory.csv")
    }
    if actual != wanted:
        raise ValueError(("Inventory differs", sorted(actual ^ wanted)[:6]))
    print("Sphinx inventory and public spellings agree.")


def public_files(root):
    for name in ("README.md", "guide.md"):
        if (root / name).is_file():
            yield name
    for folder in (
        "reference",
        "objects",
        "distributions",
        "modules",
        "interfaces",
        "kernels",
        "native",
        "implementation",
        "release",
        "examples",
        "tests",
    ):
        for file in sorted((root / folder).rglob("*.md")):
            if file.is_file() and not file.is_symlink():
                yield file.relative_to(root).as_posix()


def markdown(root):
    anchors = {}
    checks = {}
    links = []
    problems = []
    for filename in public_files(root):
        text = (root / filename).read_text(encoding="utf-8")
        ids = ANCHOR.findall(text)
        if len(set(ids)) != len(ids):
            problems.append("repeated anchor in " + filename)
        anchors[filename] = set(ids)
        marks = states(text)
        for anchor, state in marks.items():
            checks[filename + "#" + anchor] = state
        if len(marks) != len(re.findall(r"(?m)^- \[[^\]]\] ", text)):
            problems.append("malformed checkbox in " + filename)
        if not text.startswith("# "):
            problems.append("missing title in " + filename)
        fenced = False
        for line in text.splitlines():
            if line.startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            if line.startswith("#"):
                match = re.match(r"^#{1,6} (.+)", line)
                if match:
                    heading = re.sub(r"[^\w -]", "", match[1].lower()).replace(" ", "-")
                    anchors[filename].add(heading)
            plain = re.sub(r"`[^`]*`", "", line)
            for target in LOCAL.findall(plain):
                if target.startswith(("https://", "http://", "mailto:")):
                    continue
                file, _, ident = unquote(target).partition("#")
                dest = (
                    posixpath.normpath(
                        posixpath.join(posixpath.dirname(filename), file)
                    )
                    if file
                    else filename
                )
                links.append((filename, dest, ident))
    graph = defaultdict(set)
    for source, dest, ident in links:
        graph[source].add(dest)
        if dest.startswith(("../", "/")) or not (root / dest).is_file():
            problems.append(f"missing path {dest} from {source}")
        elif ident and dest.endswith(".md") and ident not in anchors.get(dest, ()):
            problems.append(f"missing anchor {dest}#{ident} from {source}")
    reachable = set()
    todo = ["README.md"]
    while todo:
        name = todo.pop()
        if name in reachable:
            continue
        reachable.add(name)
        todo.extend(graph[name] - reachable)
    catalog = set(anchors)
    for folder in ("interfaces", "kernels", "implementation", "native", "release"):
        catalog.update(
            file.relative_to(root).as_posix()
            for file in (root / folder).rglob("*")
            if file.suffix in {".csv", ".json"}
        )
    for name in (catalog | {"api.csv"}) - reachable:
        problems.append("unlinked from README.md " + name)
    return anchors, checks, sorted(set(problems))


def check_ownership(index, checks):
    found = {}
    failures = []
    aliases = index.aliases
    entries = index.entries
    for r in entries.values():
        name = key(r)
        primary = aliases.get(name, name)
        if primary not in entries or path(entries[primary]) != path(r):
            failures.append("bad progress owner " + name)
        if primary != name and (r.get("alias") != primary or not r["owner"]):
            failures.append("unexpected progress sharing " + name)
        if path(r) in found and found[path(r)] != primary:
            failures.append("duplicate progress " + path(r))
        found[path(r)] = primary
    for row in rows(index.root, "implementation/definitions"):
        loc = path(row)
        if loc in found:
            failures.append("definition anchor reused " + loc)
        found[loc] = row["name"]
    if found.keys() != checks.keys():
        failures.extend(
            "no corresponding checkbox " + item
            for item in sorted(found.keys() - checks.keys())[:10]
        )
        failures.extend(
            "no corresponding record " + item
            for item in sorted(checks.keys() - found.keys())[:10]
        )
    return failures


def references(index):
    root = index.root
    errors = []
    all_names = index.entries
    api = {row["symbol"]: row for row in index.api}
    t = {row["contract"]: row for row in index.targets}
    manifest = {
        r["file"]: int(r["lines"]) for r in read(root / "release/locations.csv")
    }

    def verify_line(site):
        m = LINE.fullmatch(site)
        if not m or int(m[2]) > manifest.get(m[1], 0):
            errors.append("unknown source line " + site)

    for name, row in all_names.items():
        if not row["kind"] or row["scope"] not in SCOPES or not row["section"]:
            errors.append("invalid classification " + name)
        if row["owner"] and row["owner"] not in api:
            errors.append("missing owner " + name)
        for field in ("source", "tests"):
            if row.get(field):
                verify_line(row[field])
        if row.get("reference") and not row["reference"].startswith((DOCS, GITHUB)):
            errors.append("unexpected reference " + row["reference"])
    for name, r in api.items():
        if (
            not r["source"]
            or not r["topic"]
            or r["module"] not in api
            or api[r["module"]]["kind"] != "module"
        ):
            errors.append("missing context " + name)
        if r["alias"] and (
            r["alias"] not in api or name == r["alias"] or name not in index.aliases
        ):
            errors.append("bad alias " + name)
    if {r["symbol"] for r in index.api if r["alias"]} != index.aliases.keys():
        errors.append("alias index mismatch")
    for row in rows(root, "interfaces/aliases"):
        if row["symbol"] not in api or row["target"] != api[row["symbol"]]["alias"]:
            errors.append("alias target mismatch " + row["symbol"])
    for row in rows(root, "interfaces/namespaces"):
        symbol = row["module"] + "." + row["name"]
        if symbol not in api:
            errors.append("missing module attribute " + symbol)
    for row in rows(root, "interfaces/members"):
        symbol = row["owner"] + "." + row["name"]
        if symbol not in api:
            errors.append("missing class member " + symbol)
    for row in rows(root, "interfaces/inventory"):
        if row["symbol"] not in api:
            errors.append("unmapped inventory record " + row["symbol"])
    for row in rows(root, "interfaces/manual"):
        if row["symbol"] not in api:
            errors.append("unmapped reference placement " + row["symbol"])
    for table, field in (
        ("modes", "contract"),
        ("conditions", "symbol"),
        ("method-trials", "contract"),
        ("return-fields", "symbol"),
        ("result-objects", "public_class"),
        ("providers", "contract"),
        ("formats", "contract"),
        ("datasets", "contract"),
        ("backend-cases", "contract"),
        ("dispatch", "contract"),
        ("solvers", "contract"),
        ("solver-options", "contract"),
        ("instance-members", "contract"),
        ("references", "contract"),
        ("local", "contract"),
        ("examples", "contract"),
        ("exceptions", "symbol"),
        ("parameters", "symbol"),
        ("returns", "symbol"),
        ("choices", "symbol"),
        ("calls", "symbol"),
        ("callbacks", "symbol"),
        ("observations", "symbol"),
    ):
        for row in rows(root, "interfaces/" + table):
            if row[field] not in all_names:
                errors.append(table + " refers to missing name " + row[field])
    declared = {
        (r["symbol"], r["container"], r["option"], r["type"], r["reference"])
        for r in rows(root, "interfaces/options")
    }
    inputs = set()
    for row in rows(root, "interfaces/inputs"):
        inputs.add(
            (
                row["symbol"],
                row["container"],
                row["name"],
                row["type"],
                row["reference"],
            )
        )
        if row["contract"] not in t or t[row["contract"]]["kind"] != row["kind"]:
            errors.append("invalid input contract " + row["contract"])
    if inputs != declared:
        errors.append("unclassified nested input")
    deltas = {
        (r["profile"], r["item"], r["change"])
        for r in rows(root, "release/differences")
        if r["kind"] == "loop"
    }
    mapped = set()
    for row in rows(root, "kernels/platform-loops"):
        name = row["contract"]
        if (
            name not in t
            or t[name]["group"] != "dtype-loops"
            or t[name]["owner"] != row["symbol"]
            or t[name]["value"] != row["signature"]
        ):
            errors.append("invalid platform loop " + name)
        mapped.add(
            (
                row["profile"],
                row["symbol"] + " " + row["signature"],
                {"present": "added", "absent": "missing"}[row["availability"]],
            )
        )
    if mapped != deltas:
        errors.append("platform loop correspondence differs")
    trials = {
        (r["symbol"], r["example"], r["receiver"], r["location"])
        for r in rows(root, "interfaces/trials")
    }
    observed = set()
    for row in rows(root, "interfaces/observations"):
        observed.add((row["symbol"], row["example"], row["path"], row["location"]))
        if row["declaration"] and row["declaration"] not in api:
            errors.append("unknown result declaration " + row["declaration"])
        verify_line(row["location"])
    for row in rows(root, "interfaces/result-objects"):
        item = row["symbol"], row["example"], row["path"], row["location"]
        if item not in observed and item not in trials:
            errors.append("unknown result object " + row["path"])
        if api[row["public_class"]]["kind"] != "class":
            errors.append("result lacks public class " + row["path"])

    def field_key(row):
        return row["symbol"], row["parent"], row["position"], row["field"]

    named = {
        field_key(r)
        for r in rows(root, "interfaces/returns")
        if r["parent"] and r["field"]
    }
    linked = set()
    for row in rows(root, "interfaces/return-fields"):
        linked.add(field_key(row))
        if (
            row["producer"],
            row["example"],
            row["path"],
            row["location"],
        ) not in observed:
            errors.append("unobserved result path " + row["path"])
    if named != linked:
        errors.append("declared fields do not match result trials")
    for row in rows(root, "interfaces/method-trials"):
        verify_line(row["source"])
        if (
            row["outcome"] == "present"
            and row["symbol"] + "()." + row["field"] not in t
        ):
            errors.append("unregistered conditional field " + row["field"])
    for row in rows(root, "interfaces/test-links"):
        if (
            row["symbol"] not in api
            or row["referenced"] not in api
            or api[row["symbol"]]["tests"] != row["location"]
        ):
            errors.append("inconsistent test link " + row["symbol"])
    for row in rows(root, "interfaces/trials"):
        verify_line(row["location"])
    for row in rows(root, "interfaces/instances"):
        verify_line(row["example"])
    captures = {r["symbol"] for r in rows(root, "interfaces/instances")}
    classes = {
        name
        for name, r in api.items()
        if r["kind"] == "class"
        and r["scope"] in SCOPES[:2]
        and not r["alias"]
        and not r["owner"]
    }
    if captures != classes:
        errors.append("class example set differs")
    for record in rows(root, "native/bindings"):
        if record["symbol"] not in api:
            errors.append("missing binding " + record["symbol"])
    capsules = {(r["symbol"], r["capsule"]) for r in rows(root, "native/capsules")}
    fixtures = {(r["symbol"], r["capsule"]) for r in rows(root, "native/abi-tests")}
    if capsules != fixtures:
        errors.append("capsule catalog and ABI fixtures differ")
    if {r["symbol"] for r in rows(root, "interfaces/unresolved")} != {
        r["symbol"] for r in index.api if "unresolved" in r["origin"].split()
    }:
        errors.append("discrepancy register differs")
    return errors


def definitions(root, index, anchors):
    errors = []
    digests = defaultdict(hashlib.sha256)
    all_defs = set()
    for item in rows(root, "implementation/definitions"):
        name = item["name"]
        source = item["source"]
        line = int(item["line"])
        end = int(item["end"])
        if end < line or line < 1:
            errors.append("invalid range in " + source)
        digests[source].update(f"{line},{end},{item['kind']},{name}\n".encode())
        all_defs.add((source + "#L" + str(line), name, path(item)))
    sources = set()
    for record in rows(root, "implementation/files"):
        source = record["source"]
        sources.add(source)
        if record["definitions_sha256"] != digests[source].hexdigest():
            errors.append("definition digest differs in " + source)
        if record["anchor"] not in anchors.get(record["page"], set()):
            errors.append("missing file header " + source)
    if sources != digests.keys():
        errors.append("missing source file")
    for row in rows(root, "implementation/public"):
        if (row["source"], row["name"], path(row)) not in all_defs or index.entries[
            row["symbol"]
        ]["source"] != row["source"]:
            errors.append("definition link mismatch " + row["symbol"])
    return errors


def check_profiles(root, index):
    from verify_profiles import check_hashes

    errors = []
    check_hashes(root)
    probe = json.loads((root / "interfaces/probe.json").read_bytes())
    for name in probe["members"] + probe["references"]:
        if name not in index.entries:
            errors.append("probe target missing " + name)
    for row in rows(root, "release/imports"):
        if row["module"] not in index.entries or row["identical"] != "yes":
            errors.append("module import mismatch " + row["module"])
    internal = "scipy.optimize.cython_optimize._zeros."
    for fact in rows(root, "release/baseline"):
        if (
            fact["kind"] in {"member", "name"}
            and fact["item"] not in index.entries
            and not fact["item"].startswith(internal)
        ):
            errors.append("wheel spelling missing " + fact["item"])
    return errors


def validate(root=ROOT):
    index = Index(root)
    anchors, marks, errors = markdown(root)
    for name in (
        "README.md",
        "guide.md",
        "api.csv",
        "interfaces/targets.csv",
        "interfaces/README.md",
        "modules/README.md",
        "implementation/README.md",
        "native/README.md",
        "release/README.md",
        "kernels/README.md",
        "examples/README.md",
    ):
        if not (root / name).is_file():
            errors.append("missing index " + name)
    errors.extend(drift(root))
    errors.extend(check_ownership(index, marks))
    errors.extend(references(index))
    errors.extend(definitions(root, index, anchors))
    errors.extend(check_profiles(root, index))
    if errors:
        raise SystemExit("\n".join(errors[:32]))
    print("The offline map, checklist links and evidence records agree.")
