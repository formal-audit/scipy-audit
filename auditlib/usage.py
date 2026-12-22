"""Resolve Python references in tests, benchmarks, examples and implementation code."""

from __future__ import annotations

import ast
import doctest
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

from .implementation import module_name
from .model import ROOT, UNKNOWN
from .surface import qualified, quiet


def reverse_names(c):
    """Only use object identity to resolve a non-public import."""
    identity = {}
    for e in c.entries.values():
        if not e.public or e.owner or e.obj is UNKNOWN:
            continue
        if e.kind in {"data", "attribute", "property"}:
            continue
        identity[id(e.obj)] = e.alias or e.symbol
    reverse = {}
    for key, m in sorted(sys.modules.items()):
        if not key.startswith("scipy.") or not m:
            continue
        for name, obj in vars(m).items():
            if id(obj) in identity:
                reverse[key + "." + name] = identity[id(obj)]
    return reverse


class Resolver:
    def __init__(self, c):
        self.c = c
        self.reverse = reverse_names(c)
        self.targets = c.info["targets"]
        self.types = {
            qualified(e.obj): e.symbol
            for e in c.entries.values()
            if e.kind == "class"
            and e.public
            and not e.alias
            and not e.owner
            and e.obj is not UNKNOWN
        }
        self.returns = defaultdict(set)
        for name, case, _, cls, _ in c.info["trials"]:
            if not case.endswith("()") and cls in self.types:
                self.returns[name].add(self.types[cls])
        self.star = defaultdict(set)
        for mod, m in list(sys.modules.items()):
            if mod.startswith("scipy") and m and hasattr(m, "__all__"):
                self.star[mod].update(getattr(m, "__all__", ()))
        self.rows = defaultdict(set)
        self.examples = defaultdict(set)
        self.memo = {}

    def find(self, name):
        if name in self.memo:
            return self.memo[name]
        e = self.c.entries
        if name in e or name in self.targets:
            r = name
        elif name in self.reverse:
            r = self.reverse[name]
        elif "()." in name:
            root, tail = name.split("().", 1)
            cls = self.find(root)
            if not cls:
                r = ""
            elif cls in e and e[cls].kind == "class":
                r = cls + "." + tail
            elif cls + "()." + tail in self.targets or cls + "()." + tail in e:
                r = cls + "()." + tail
            elif len(self.returns.get(cls, ())) == 1:
                r = next(iter(self.returns[cls])) + "." + tail
            else:
                r = ""
            if r not in e and r not in self.targets:
                r = ""
        else:
            mod, _, leaf = name.rpartition(".")
            alias = self.reverse.get(mod, "") + "." + leaf
            r = alias if alias in e else ""
        self.memo[name] = r
        return r


class Uses(ast.NodeVisitor):
    def __init__(self, resolve, source, group, package="", manual_owner=""):
        self.resolve = resolve
        self.source = source
        self.group = group
        self.package = package
        self.env = {}
        self.manual_owner = manual_owner

    def record(self, name, node, action):
        if not name.startswith("scipy"):
            return
        target = self.resolve.find(name)
        if target:
            if self.group == "manual":
                self.resolve.examples[self.manual_owner, target, self.source].add(
                    action
                )
            else:
                self.resolve.rows[target, name, self.group, action, self.source].add(
                    node.lineno
                )
        elif "()." in name:
            head = name.split("().", 1)[0]
            if self.resolve.find(head):
                self.record(head, node, "instance use")

    def string(self, node):
        if isinstance(node, ast.Name):
            return self.env.get(node.id, "")
        if isinstance(node, ast.Attribute):
            parent = self.string(node.value)
            if parent:
                return parent + "." + node.attr
        if isinstance(node, ast.Call):
            key = self.string(node.func)
            if key:
                return key + "()"
            if (
                isinstance(node.func, ast.Name)
                and node.func.id == "getattr"
                and len(node.args) >= 2
            ):
                base = self.string(node.args[0])
                attr = node.args[1]
                if (
                    base
                    and isinstance(attr, ast.Constant)
                    and isinstance(attr.value, str)
                ):
                    return base + "." + attr.value
        if isinstance(node, ast.Subscript):
            label = self.string(node.value)
            if label and isinstance(node.slice, ast.Constant):
                return label + "[" + repr(node.slice.value) + "]"
        return ""

    def visit_Import(self, node):
        for part in node.names:
            full = part.name
            name = part.asname or full.partition(".")[0]
            value = full if part.asname else full.partition(".")[0]
            self.env[name] = value if value.startswith("scipy") else ""
            self.record(full, node, "import")

    def visit_ImportFrom(self, node):
        module = node.module or ""
        if node.level:
            if not self.package:
                return
            try:
                module = importlib.util.resolve_name(
                    "." * node.level + module, self.package
                )
            except (ValueError, ImportError):
                return
        for part in node.names:
            names = (
                [part.name] if part.name != "*" else self.resolve.star.get(module, ())
            )
            for name in names:
                value = module + "." + name
                self.env[part.asname or name] = (
                    value if module.startswith("scipy") else ""
                )
                if part.name != "*":
                    self.record(value, node, "import")

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            self.record(self.string(node), node, "reference")
        elif isinstance(node.ctx, (ast.Store, ast.Del)):
            self.env.pop(node.id, None)

    def visit_Attribute(self, node):
        if isinstance(node.ctx, ast.Load):
            name = self.string(node)
            if name:
                self.record(name, node, "attribute")
        self.visit(node.value)

    def visit_Subscript(self, node):
        self.record(self.string(node), node, "index")
        self.generic_visit(node)

    def visit_Call(self, node):
        name = self.string(node.func)
        if name:
            self.record(name, node, "call")
        if isinstance(node.func, ast.Name) and node.func.id == "getattr":
            self.record(self.string(node), node, "getattr")
        if name:
            for kw in node.keywords:
                if isinstance(kw.value, ast.Constant):
                    candidate = f"{name}({kw.arg}={kw.value.value!r})"
                    if candidate in self.resolve.targets:
                        self.record(candidate, node, "option")
        self.generic_visit(node)

    def visit_Assign(self, node):
        self.visit(node.value)
        name = self.string(node.value)
        for target in node.targets:
            self.visit(target)
            if isinstance(target, ast.Name):
                self.env[target.id] = name

    def visit_AnnAssign(self, node):
        self.visit(node.annotation)
        if node.value:
            self.visit(node.value)
            if isinstance(node.target, ast.Name):
                self.env[node.target.id] = self.string(node.value)

    def scoped(self, node):
        before = self.env
        self.env = before.copy()
        if hasattr(node, "args"):
            args = node.args
            for arg in (
                args.args
                + args.kwonlyargs
                + args.posonlyargs
                + [args.vararg, args.kwarg]
            ):
                if arg:
                    self.env.pop(arg.arg, None)
        self.generic_visit(node)
        self.env = before
        if hasattr(node, "name"):
            self.env.pop(node.name, None)

    visit_FunctionDef = scoped
    visit_AsyncFunctionDef = scoped
    visit_ClassDef = scoped
    visit_Lambda = scoped


def sources(c):
    for base, zone in (
        ("scipy", "implementation"),
        ("benchmarks/benchmarks", "benchmark"),
        ("doc/source", "example"),
    ):
        for p in sorted((c.src / base).rglob("*.py")):
            path = p.relative_to(c.src)
            if path.as_posix() == "scipy/version.py":
                continue
            if base == "doc/source" and any(
                part.startswith("_") for part in path.parts
            ):
                continue
            category = "test" if "tests" in path.parts and base == "scipy" else zone
            yield path.as_posix(), category


def manual(c, r):
    parser = doctest.DocTestParser()
    for owner, url, pre in c.examples:
        try:
            examples = parser.get_examples(pre)
        except ValueError:
            continue
        visitor = Uses(r, url, "manual", manual_owner=owner)
        for ex in examples:
            try:
                visitor.visit(ast.parse(ex.source))
            except (SyntaxError, IndentationError):
                continue


def abi_references(c, resolver):
    import json

    observed = {
        (module, key): (name, sig) for name, module, key, sig in c.info["capsules"]
    }
    rows = []
    for path in sorted(c.src.glob("scipy/*/tests/cython_abi_signatures.json")):
        text = path.read_text(encoding="utf-8")
        key = path.relative_to(c.src).as_posix()
        module = ""
        locations = {}
        for n, line in enumerate(text.splitlines(), 1):
            match = re.match(r'\s*"([^"]+)":', line)
            if not match:
                continue
            if match[1].startswith("scipy."):
                module = match[1]
            else:
                locations[module, match[1]] = n
        for mod, entries in json.loads(text).items():
            for ident, sig in entries.items():
                name, actual = observed.pop((mod, ident))
                if actual != sig:
                    raise ValueError(("ABI drift", name, mod, ident))
                n = locations[mod, ident]
                resolver.rows[name, mod + "." + ident, "test", "ABI", key].add(n)
                rows.append((name, mod, ident, key + "#L" + str(n)))
    if observed:
        raise ValueError(("Missing ABI record", sorted(observed)))
    c.csv("native/abi-tests.csv", "symbol provider capsule fixture", rows)

    pattern = re.compile(r"^from\s+(scipy[\w.]*)\s+cimport\s+([\w\s,]+)$")
    for p in sorted((c.src / "scipy").rglob("*.pyx")):
        key = p.relative_to(c.src).as_posix()
        if "tests" not in p.parts:
            continue
        for n, text in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            m = pattern.match(text.strip())
            if not m:
                continue
            for token in m[2].split(","):
                label = token.strip().split(" as ")[0]
                name = m[1] + "." + label
                if name in c.entries:
                    resolver.rows[name, name, "test", "cimport", key].add(n)


def name_hint(e, path):
    stem = Path(path).stem.removeprefix("test_").lower()

    def simple(name):
        return re.sub("[^a-z0-9]", "", name.lower())

    desc = simple(stem)
    name = simple(e.leaf)
    source = simple(Path(e.source.partition("#")[0]).stem.lstrip("_"))
    if name == desc:
        return 0
    if source and source == desc:
        return 1
    if name and (desc.startswith(name) or name.startswith(desc)):
        return 2
    if len(name) > 2 and name in desc:
        return 3
    if source and source in desc:
        return 4
    return 5


def producer_map(c, r):
    producers = defaultdict(set)
    for owner, case, _, cls, _ in c.info["trials"]:
        if cls in r.types and not case.endswith("()"):
            producers[r.types[cls]].add(owner)
    for owner, _, _, _, _, cls, container, *_ in c.info["observations"]:
        for label in (cls, container):
            if label in r.types:
                producers[r.types[label]].add(owner)
    values = [
        (cls, name)
        for cls, owners in producers.items()
        for name in owners
        if cls != name
    ]
    c.csv("interfaces/producers.csv", "result_class producer", values)
    return producers


def import_test(c, r):
    key = "scipy/_lib/tests/test_public_api.py"
    for idx, s in enumerate((c.src / key).read_text(encoding="utf-8").splitlines(), 1):
        if s.startswith("    for module_name in PUBLIC_MODULES:"):
            for name in c.policy:
                if name in c.entries and "module-list" in c[name].origins:
                    r.rows[name, name, "test", "API list", key].add(idx)
    for area in ("linalg", "optimize", "special"):
        key = f"scipy/{area}/tests/test_cython_abi.py"
        for idx, s in enumerate(
            (c.src / key).read_text(encoding="utf-8").splitlines(), 1
        ):
            if m := re.search(r"def test_(cython_\w+)_abi_stability\(", s):
                name = "scipy." + area + "." + m[1]
                if name in c.entries:
                    r.rows[name, name, "test", "ABI", key].add(idx)


def references(c):
    with quiet():
        r = Resolver(c)
        for key, group in sources(c):
            p = c.src / key
            package = module_name(key).rpartition(".")[0]
            visitor = Uses(r, key, group, package)
            visitor.visit(ast.parse(p.read_text(encoding="utf-8"), filename=key))
        manual(c, r)
        abi_references(c, r)
        import_test(c, r)
        for path in sorted((ROOT / "examples").glob("*.py")):
            local = path.relative_to(ROOT).as_posix()
            Uses(r, local, "local", "examples").visit(
                ast.parse(path.read_text(encoding="utf-8"))
            )
    usage = []
    examples = []
    producers = producer_map(c, r)
    test_hits = defaultdict(list)
    for (ref, name, group, action, path), lines in r.rows.items():
        if group == "local":
            examples.append(
                (ref, name, action, path, " ".join(map(str, sorted(lines))))
            )
            continue
        usage.append(
            (ref, name, group, action, path, " ".join(map(str, sorted(lines))))
        )
        if group != "test" or ref not in c.entries:
            continue
        e = c[ref]
        if not e.public and not e.alias:
            continue
        weight = {
            "call": 0,
            "ABI": 1,
            "getattr": 2,
            "cimport": 2,
            "instance use": 3,
            "reference": 3,
            "attribute": 3,
            "API list": 4,
            "import": 5,
        }.get(action, 3)
        hint = name_hint(e, path)
        rank = (
            weight,
            not path.startswith("/".join(ref.split(".")[:2]) + "/"),
            hint,
            ref != name,
            path.count("/"),
            path,
            min(lines),
            action,
        )
        test_hits[e.alias or ref].append(rank)
    c.csv(
        "interfaces/references.csv", "contract spelling group use source lines", usage
    )
    c.csv("interfaces/local.csv", "contract spelling use source lines", examples)
    c.csv(
        "interfaces/examples.csv",
        "page contract reference use",
        (
            (page, key, url, " ".join(sorted(v)))
            for (page, key, url), v in r.examples.items()
        ),
    )
    evidence = []
    for e in sorted(
        c.entries.values(), key=lambda e: (bool(e.owner), bool(e.alias), e.symbol)
    ):
        key = e.alias or e.symbol
        related = [(key, "direct" if not e.alias else "alias")]
        if e.owner:
            related.append((c[e.owner].alias or e.owner, "owner"))
        if e.kind in ("distribution", "instance"):
            related.append((key.removesuffix("()"), "factory"))
        for cand, _ in list(related):
            for producer in sorted(producers[cand]):
                related.append((producer, "producer"))
                if c[producer].owner:
                    related.append((c[producer].owner, "producer class"))
        if e.module != e.symbol:
            related.append((e.module, "namespace"))
        for cand, rel in related:
            if hits := test_hits.get(cand):
                *_, path, number, action = min(hits)
                e.tests = path + "#L" + str(number)
                evidence.append((e.symbol, cand, rel, action, e.tests))
                break
    c.info["refs"] = r
    c.csv(
        "interfaces/test-links.csv",
        "symbol referenced relation evidence location",
        evidence,
    )
