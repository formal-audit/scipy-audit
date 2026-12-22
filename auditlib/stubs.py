"""Link installed type declarations to module objects and member checklists."""

from __future__ import annotations

import ast
import importlib

from .model import GITHUB, UNKNOWN, clean
from .native import at
from .surface import quiet


def literals(expr, aliases, seen=()):
    if not expr:
        return
    for node in ast.walk(expr):
        if isinstance(node, ast.Name) and node.id in aliases and node.id not in seen:
            yield from literals(aliases[node.id], aliases, seen + (node.id,))
        if (
            isinstance(node, ast.Subscript)
            and ast.unparse(node.value).split(".")[-1] == "Literal"
        ):
            for v in ast.walk(node.slice):
                if isinstance(v, ast.Constant) and isinstance(
                    v.value, (str, int, bool)
                ):
                    yield str(v.value)


def declarations(block, prefix=""):
    for node in block:
        if isinstance(node, ast.ClassDef):
            yield (
                node,
                prefix + node.name,
                "class",
                ", ".join(map(ast.unparse, node.bases)),
            )
            yield from declarations(node.body, prefix + node.name + ".")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            decorators = {ast.unparse(d).split(".")[-1] for d in node.decorator_list}
            sig = "(" + ast.unparse(node.args) + ")"
            if node.returns:
                sig += " -> " + ast.unparse(node.returns)
            kind = (
                "overload"
                if "overload" in decorators
                else "property"
                if "property" in decorators
                else "method"
                if prefix
                else "function"
            )
            yield node, prefix + node.name, kind, sig
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            yield (
                node,
                prefix + node.target.id,
                "attribute",
                ast.unparse(node.annotation),
            )
        elif (
            isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id != "__all__"
        ):
            yield (
                node,
                prefix + node.targets[0].id,
                "assignment",
                ast.unparse(node.value),
            )
        elif isinstance(node, ast.If):
            yield from declarations(node.body, prefix)
            yield from declarations(node.orelse, prefix)


def stubs(c):
    identity = {
        id(e.obj): e.symbol
        for e in c.entries.values()
        if e.public
        and not e.owner
        and not e.alias
        and e.obj is not UNKNOWN
        and e.kind not in ("data", "module")
    }
    rows = []
    choices = []
    for file in sorted((c.src / "scipy").rglob("*.pyi")):
        path = file.relative_to(c.src).as_posix()
        if "tests" in file.parts:
            continue
        module = path[:-4].replace("/", ".")
        tree = ast.parse(file.read_text(encoding="utf-8"))
        aliases = {
            s.targets[0].id: s.value
            for s in tree.body
            if isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Name)
        }
        with quiet():
            package = importlib.import_module(module)
        for node, name, kind, sig in declarations(tree.body):
            source = at(path, node.lineno)
            head, sep, rest = name.partition(".")
            key = module + "." + head
            if key not in c.entries or not c[key].public:
                key = identity.get(id(vars(package).get(head)), "")
            contract = key + sep + rest if key else ""
            if contract not in c.entries:
                if rest == "__init__" and key:
                    contract = key
                else:
                    contract = ""
            relation = (
                "indexed" if contract else "unmatched member" if key else "support"
            )
            if not contract and key and rest and not rest.startswith("_"):
                contract = key + "." + rest
                base = c[key]
                record = c.add(
                    contract,
                    "stub unresolved",
                    kind=kind,
                    module=base.module,
                    scope="documented",
                    parent=base.obj,
                    owner=key,
                    source=source,
                    reference=base.reference,
                )
                c.info["members"].append(
                    (key, rest, kind, record.scope, "stub", "", "stub only")
                )
                relation = "stub only"
            elif contract:
                c[contract].origins.add("stub")
            if not contract and not name.startswith("_") and module in c.modules:
                relation = "module declaration"
            rows.append((module, name, kind, clean(sig), contract, relation, source))
            if contract and kind in {"method", "overload", "function"}:
                for arg in (
                    *node.args.args,
                    *node.args.posonlyargs,
                    *node.args.kwonlyargs,
                ):
                    for opt in literals(arg.annotation, aliases):
                        choices.append((contract, arg.arg, opt, source))
                        c.choices.append(
                            (contract, arg.arg, "typing", opt, GITHUB + source)
                        )
    c.csv(
        "interfaces/stubs.csv",
        "module spelling kind declaration symbol relation source",
        rows,
    )
    c.csv("interfaces/literals.csv", "symbol parameter choice source", choices)
