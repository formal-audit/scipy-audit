"""Offline lookup and progress tracking. Treat every input as text or syntax."""

from __future__ import annotations

import ast
import csv
import difflib
import re
from collections import defaultdict

from .model import GITHUB, ROOT, SCOPES, read

CALLABLE = {
    "function",
    "class",
    "method",
    "ufunc",
    "multiufunc",
    "multimethod",
    "model",
    "distribution",
    "runner",
    "fortran",
    "cdef",
    "callback",
    "exception",
}
PUBLIC = set(SCOPES[:3])
CHECK = re.compile(r'^- \[([ xX])\] <a id="([^"]+)"></a>', re.MULTILINE)


def states(body):
    found = {}
    for state, anchor in CHECK.findall(body):
        if anchor in found:
            raise ValueError("Duplicate checkbox " + anchor)
        found[anchor] = state != " "
    return found


def key(row):
    return row.get("symbol") or row["contract"]


def path(row):
    return row["page"] + "#" + row["anchor"]


def normalize(query):
    text = query.strip()
    if text.startswith(("sp.", "sc.")):
        text = "scipy." + text[3:]
    return text


def paths(expr):
    """Find likely API names for a Python expression without evaluating it."""
    if isinstance(expr, ast.Name):
        yield expr.id
    elif isinstance(expr, ast.Attribute):
        for stem in paths(expr.value):
            yield stem + "." + expr.attr
    elif isinstance(expr, ast.Call):
        for base in paths(expr.func):
            for kw in expr.keywords:
                if kw.arg and isinstance(kw.value, ast.Constant):
                    yield f"{base}({kw.arg}={kw.value.value!r})"
            for kw in expr.keywords:
                if kw.arg:
                    yield f"{base}({kw.arg}=...)"
            yield base + "()"
            yield base
    elif isinstance(expr, ast.Subscript):
        for stem in paths(expr.value):
            if isinstance(expr.slice, ast.Constant):
                yield f"{stem}[{expr.slice.value!r}]"
            yield stem + ".__getitem__"
    elif isinstance(expr, ast.UnaryOp):
        for stem in paths(expr.operand):
            name = {ast.USub: "neg", ast.UAdd: "pos", ast.Invert: "invert"}.get(
                type(expr.op)
            )
            if name:
                yield f"{stem}.__{name}__"


def candidates(raw):
    text = normalize(raw)
    yield text
    try:
        expr = ast.parse(text, mode="eval").body
    except (ValueError, SyntaxError, RecursionError):
        return
    for idx, s in enumerate(paths(expr)):
        if idx > 256:
            return
        if s != text:
            yield s


def rows(root, table):
    with (root / (table + ".csv")).open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


class Index:
    def __init__(self, root=ROOT):
        self.root = root
        self.api = read(root / "api.csv")
        self.targets = read(root / "interfaces/targets.csv")
        self.entries = {key(v): v for v in self.api + self.targets}
        if len(self.entries) != len(self.api) + len(self.targets):
            raise ValueError("Duplicate symbol or contract")
        self.aliases = {
            r["symbol"]: r["progress"] for r in read(root / "interfaces/aliases.csv")
        }
        self.children = defaultdict(list)
        self.pages = {}
        self.result_objects = defaultdict(set)
        for row in rows(root, "interfaces/result-objects"):
            self.result_objects[row["path"]].add(row["public_class"])
        for t in self.targets:
            self.children[t["owner"]].append(t)

    def page(self, name):
        if name not in self.pages:
            self.pages[name] = states((self.root / name).read_text(encoding="utf-8"))
        return self.pages[name]

    def done(self, entry):
        try:
            return self.page(entry["page"])[entry["anchor"]]
        except KeyError as err:
            raise ValueError("Missing checklist " + path(entry)) from err

    def status(self, entry):
        return "done" if self.done(entry) else "open"

    def resolve(self, raw):
        guesses = list(dict.fromkeys(candidates(raw)))
        for candidate in guesses:
            for q in (candidate, "scipy." + candidate):
                if q in self.entries:
                    return self.entries[q]
        for candidate in guesses:
            container, sep, attr = candidate.rpartition(".")
            if not sep:
                continue
            possible = set()
            for full in (container, "scipy." + container):
                for base in self.result_objects.get(full, ()):
                    symbol = base + "." + attr
                    if symbol in self.entries:
                        possible.add(symbol)
            if len(possible) == 1:
                return self.entries[possible.pop()]
            if possible:
                raise ValueError(
                    "Ambiguous result member. Use " + ", ".join(sorted(possible))
                )
        for candidate in guesses:
            suffix = "." + candidate
            matches = [
                entry
                for name, entry in self.entries.items()
                if name.endswith(suffix) and entry["scope"] in PUBLIC
            ]
            if len(matches) == 1:
                return matches[0]
            if matches:
                raise ValueError(
                    "Ambiguous name. Use a qualified path such as "
                    + ", ".join(key(v) for v in matches[:6])
                )
        close = difflib.get_close_matches(
            guesses[0].split(".")[-1],
            {x.split(".")[-1] for x in self.entries if "(" not in x},
            n=4,
            cutoff=0.63,
        )
        suffix = " Similar names include " + ", ".join(close) + "." if close else ""
        raise ValueError("No checklist path for " + raw + "." + suffix)

    def owner(self, r):
        return self.entries[r["owner"]] if "contract" in r else r

    def parameters(self, needle):
        result = set()
        for tab in ("positions", "parameters", "choices", "callbacks", "inputs"):
            for v in rows(self.root, "interfaces/" + tab):
                if needle in (v.get("parameter"), v.get("name"), v.get("container")):
                    result.add(v["symbol"])
                    if "contract" in v:
                        result.add(v["contract"])
        for t in self.targets:
            if t["parameter"] == needle:
                result.add(t["contract"])
        return result

    def select(self, args):
        names = self.parameters(args.parameter) if args.parameter else None
        scope = args.scope
        for r in self.entries.values():
            name = key(r)
            base = self.owner(r)
            if args.kind and args.kind != r["kind"]:
                continue
            if scope and scope != "all":
                if scope == "public":
                    if r["scope"] not in PUBLIC:
                        continue
                elif scope != r["scope"]:
                    continue
            if scope is None:
                if r["scope"] not in PUBLIC:
                    continue
                if (
                    not any(
                        (
                            args.kind,
                            args.origin,
                            args.group,
                            args.search,
                            args.parameter,
                        )
                    )
                    and r["kind"] not in CALLABLE
                ):
                    continue
            if args.group and r.get("group") != args.group:
                continue
            if args.origin and args.origin not in base["origin"].split():
                continue
            if names is not None and name not in names:
                continue
            if args.topic:
                where = (
                    base["topic"],
                    r["section"],
                    r["page"],
                    base["module"],
                    base["page"],
                )
                if not any(args.topic.casefold() in v.casefold() for v in where):
                    continue
            if args.search and args.search.casefold() not in name.casefold():
                continue
            if args.status and self.status(r) != args.status:
                continue
            yield r

    def summary(self, r):
        entry = dict(r)
        entry["status"] = self.status(r)
        entry["checklist"] = path(r)
        entry["name"] = key(r)
        return entry

    def info(self, r):
        entry = self.summary(r)
        name = key(r)
        if r["source"]:
            entry["source_url"] = GITHUB + r["source"]
        if "symbol" in r:
            if r["tests"]:
                entry["test_url"] = GITHUB + r["tests"]
                for row in rows(self.root, "interfaces/test-links"):
                    if row["symbol"] == name:
                        entry["test_relation"] = (
                            row["relation"]
                            + " · "
                            + row["evidence"]
                            + " · "
                            + row["referenced"]
                        )
                        break
            if name in self.aliases:
                entry["progress"] = self.aliases[name]
            if "unresolved" in r["origin"].split():
                entry["availability"] = (
                    "Declared but absent on the inspected class and instance"
                )
            base = r.get("alias") or name
            if r["kind"] in CALLABLE:
                for v in rows(self.root, "interfaces/calls"):
                    if v["symbol"] in (name, base):
                        entry["signature"] = v["signature"]
                        if v["symbol"] == name and v["form"] == "runtime":
                            break
                if (
                    r["kind"] in {"cdef", "callback", "fortran"}
                    or "cimport" in r["origin"]
                ):
                    for row in rows(self.root, "native/bindings"):
                        if row["symbol"] == name:
                            entry["declaration"] = row["declaration"]
            if r["kind"] == "data":
                for row in rows(self.root, "interfaces/values"):
                    if row["symbol"] == name:
                        entry["value"] = row["value"]
            if r["kind"] == "distribution":
                for row in rows(self.root, "interfaces/distributions"):
                    if row["symbol"] == name:
                        entry["binding"] = row["binding"]
            entry["groups"] = list(
                dict.fromkeys(t["group"] for t in self.children.get(base, ()))
            )
        return entry

    def definitions(self, needle="", topic=None, kind=None, status=None):
        for v in rows(self.root, "implementation/definitions"):
            if kind and v["kind"] != kind:
                continue
            text = v["source"] + " " + v["name"]
            if (
                needle.casefold() not in text.casefold()
                or topic
                and topic.casefold() not in text.casefold()
            ):
                continue
            if status and self.status(v) != status:
                continue
            yield {
                **v,
                "status": self.status(v),
                "checklist": path(v),
                "source_url": GITHUB + v["source"] + "#L" + v["line"],
            }

    def view(self, r, mode, param=None):
        name = key(r)
        subject = self.owner(r)
        primary = subject.get("alias") or subject["symbol"]
        names = {name, subject["symbol"], primary}
        table = TABLES.get(mode, ())
        solver = (
            name
            if r.get("group") == "solvers"
            else (r["target"] if r.get("group") == "solver-options" else "")
        )
        if solver:
            names.add(solver)
        if mode in {"members", "contracts"}:
            for v in self.api if mode == "members" else self.targets:
                if (
                    v["owner"] not in names
                    and v["owner"].removesuffix("()") not in names
                ):
                    continue
                if mode == "contracts" and solver and v["section"] != solver:
                    continue
                if param and v.get("parameter") != param:
                    continue
                yield {"record": mode, **self.summary(v)}
            return
        for source, column in table:
            tab = source if "/" in source else "interfaces/" + source
            for row in rows(self.root, tab):
                label = row[column]
                if label not in names:
                    continue
                if (
                    mode == "tests"
                    and source == "references"
                    and row["group"] not in {"test", "benchmark"}
                ):
                    continue
                if param and param not in (
                    row.get("parameter"),
                    row.get("container"),
                    row.get("name"),
                ):
                    continue
                if solver and mode == "choices":
                    if source == "inputs":
                        continue
                    if source == "solvers":
                        if row["contract"] != solver:
                            continue
                    elif label != solver:
                        continue
                    if (
                        r["group"] == "solver-options"
                        and row.get("contract") != name
                        and row.get("parameter") != r["parameter"]
                    ):
                        continue
                elif (
                    r.get("group") == "modes"
                    and mode == "choices"
                    and source in {"choices", "conditions", "callbacks"}
                ):
                    if (
                        row.get("parameter") != r["parameter"]
                        or row.get("choice", row.get("value")) != r["value"]
                    ):
                        continue
                elif (
                    "contract" in r
                    and source
                    in (
                        "modes",
                        "inputs",
                        "solvers",
                        "solver-options",
                        "backend-cases",
                        "observations",
                        "method-trials",
                        "return-fields",
                        "result-objects",
                        "providers",
                        "formats",
                    )
                    and name
                    not in {
                        row.get("contract"),
                        row.get("solver"),
                        row.get("path"),
                    }
                    and not (
                        row.get("path", "").startswith(name + ".")
                        or row.get("path", "").startswith(name + "[")
                    )
                ):
                    continue
                item = {"record": source, **row}
                if "contract" in row and row["contract"] in self.entries:
                    other = self.entries[row["contract"]]
                    item["checklist"] = path(other)
                    item["status"] = self.status(other)
                if source in {"references", "local"}:
                    loc = row["source"] + "#L" + row["lines"].split()[0]
                    item["link"] = loc if source == "local" else GITHUB + loc
                if source == "implementation/public":
                    item.update(status=self.status(row), checklist=path(row))
                yield item


def tables(spec):
    return tuple(
        tuple(token.split("=")) if "=" in token else (token, "symbol")
        for token in spec.split()
    )


TABLES = {
    "signature": tables(
        "calls positions parameters inputs callbacks exceptions opaque native/bindings native/f2py"
    ),
    "overloads": tables("stubs literals"),
    "choices": tables(
        "solvers solver-options=solver inputs modes method-trials choices conditions callbacks providers=owner"
    ),
    "tests": tables("test-links references=contract local=contract native/abi-tests"),
    "docs": tables("inventory manual examples=contract"),
    "references": tables("references=contract local=contract examples=contract"),
    "returns": tables(
        "returns attributes result-types trials observations result-objects return-fields method-trials producers=result_class instances"
    ),
    "loops": tables(
        "kernels/ufuncs kernels/loops kernels/platform-loops kernels/providers kernels/array-api"
    ),
    "backends": tables("dispatch array-api backends backend-cases kernels/array-api"),
    "source": tables(
        "locations implementation/public producers=result_class test-links"
    ),
    "abi": tables(
        "native/bindings native/capsules native/abi-tests native/f2py native/lp64 native/ilp64 native/mixed native/callbacks"
    ),
    "protocols": tables(
        "protocols protocols=owner providers=owner callbacks native/callbacks"
    ),
    "examples": tables("trials local=contract examples=contract instances formats"),
}
