"""Locate callable definitions, class bodies and declarations in the SciPy release."""

from __future__ import annotations

import ast
import importlib
import re
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

from .model import clean, sha256


class Body(NamedTuple):
    first: int
    last: int
    kind: str
    name: str


def package_files(src):
    for path in sorted((src / "scipy").rglob("*")):
        key = path.relative_to(src)
        if not path.is_file() or {"tests", "__pycache__", "tests_data"} & set(
            key.parts
        ):
            continue
        if path.name in ("conftest.py", "d_test.f", "version.py"):
            continue
        if path.name.endswith(
            (
                ".py",
                ".py.in",
                ".pyi",
                ".pyx",
                ".pyx.in",
                ".pxd",
                ".pxi",
                ".f",
                ".c",
                ".cc",
                ".cxx",
                ".cpp",
                ".h",
                ".hh",
                ".hpp",
                ".hxx",
                ".h.in",
                ".pyf.src",
                ".json",
                "_signatures.txt",
            )
        ):
            yield key.as_posix()


def module_name(path):
    return path.split(".", 1)[0].replace("/", ".").removesuffix(".__init__")


def source_text(path):
    text = path.read_text(encoding="utf-8")
    if path.name == "__config__.py.in":
        text = re.sub(r"@[a-zA-Z0-9_]+@", "None", text)
    return text


def python_nodes(tree, stub=False):
    def visit(node, prefix="", parent=None):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            kind = "class" if isinstance(node, ast.ClassDef) else "function"
            if prefix and kind == "function":
                kind = "method" if isinstance(parent, ast.ClassDef) else "nested"
            if stub:
                kind = "stub"
            name = prefix + node.name
            yield Body(node.lineno, node.end_lineno, kind, name)
            prefix = name + "."
        if isinstance(node, ast.Lambda):
            if isinstance(parent, ast.Assign):
                label = ast.unparse(parent.targets[0])
            elif isinstance(parent, (ast.NamedExpr, ast.AnnAssign)):
                label = ast.unparse(parent.target)
            elif isinstance(parent, ast.keyword) and parent.arg:
                label = parent.arg + "=<lambda>"
            else:
                label = f"<lambda:{node.col_offset + 1}>"
            yield Body(node.lineno, node.end_lineno, "lambda", prefix + label)
        for child in ast.iter_child_nodes(node):
            yield from visit(child, prefix, node)

    yield from visit(tree)


def expand(text, src):
    """Relate expanded Cython signatures to the line in their Tempita template."""
    sys.path.insert(0, str(src / "scipy/_build_utils"))
    try:
        from tempita import Template
    finally:
        sys.path.pop(0)
    rendered = Template(text).substitute()
    lines = text.splitlines()
    matches = {}
    for i, s in enumerate(lines, 1):
        if re.match(r"\s*(?:def|cpdef|cdef|class)\s", s):
            parts = re.split(r"\{\{.+?\}\}", s.strip())
            key = re.compile(".*?".join(map(re.escape, parts)))
            matches[i] = key
    origins = {}
    for j, s in enumerate(rendered.splitlines(), 1):
        if re.match(r"\s*(?:def|cpdef|cdef|class)\s", s):
            loc = [i for i, rx in matches.items() if rx.fullmatch(s.strip())]
            if loc:
                origins[j] = loc[0]
    return rendered, origins


def cython_nodes(src, path, text):
    from Cython.Compiler.TreeFragment import StringParseContext, parse_from_strings

    origins = {}
    templated = path.endswith(".in")
    if templated:
        text, origins = expand(text, src)
    text = re.sub(r'(?m)^( *)include\s+["\x27].*', r"\1pass", text)
    name = Path(path).name.removesuffix(".in")
    ctx = StringParseContext(name)
    ctx.cpp = "enum class" in text or "cppclass" in text or "libcpp" in text
    root = parse_from_strings(
        name,
        text,
        context=ctx,
        level="module_pxd" if path.endswith(".pxd") else "module",
    )

    def walk(node, prefix=""):
        tag = type(node).__name__
        first = node.pos[1]
        if tag in {
            "DefNode",
            "CFuncDefNode",
            "CClassDefNode",
            "PyClassDefNode",
            "PropertyNode",
        }:
            match tag:
                case "CFuncDefNode":
                    name = node.declarator.declared_name()
                case "CClassDefNode":
                    name = node.class_name
                case _:
                    name = node.name
            if name:
                if templated:
                    expanded = text.splitlines()
                    while expanded[first - 1].lstrip().startswith("@"):
                        first += 1
                    first = origins[first]
                kind = (
                    "class"
                    if tag in {"CClassDefNode", "PyClassDefNode"}
                    else "property"
                    if tag == "PropertyNode"
                    else "cython"
                )
                yield Body(first, first, kind, prefix + name)
                prefix += name + "."
        for attr in node.child_attrs:
            children = getattr(node, attr, None)
            if not isinstance(children, (tuple, list)):
                children = (children,)
            for child in children:
                if hasattr(child, "child_attrs"):
                    yield from walk(child, prefix)

    yield from walk(root)


@lru_cache(maxsize=2)
def parser(language):
    from tree_sitter import Language, Parser

    grammar = importlib.import_module("tree_sitter_" + language)
    return Parser(Language(grammar.language()))


def token(node):
    return clean(node.text.decode("utf-8", errors="replace"))


def native_name(node):
    leaf = node.child_by_field_name("declarator")
    while leaf:
        if leaf.type == "operator_cast":
            return token(leaf).partition("(")[0]
        if leaf.type in {
            "identifier",
            "field_identifier",
            "qualified_identifier",
            "operator_name",
            "destructor_name",
            "template_function",
            "type_identifier",
        }:
            return token(leaf)
        nxt = leaf.child_by_field_name("declarator")
        if (
            not nxt
            and leaf.type
            in {
                "parenthesized_declarator",
                "reference_declarator",
                "pointer_declarator",
            }
            and leaf.named_child_count
        ):
            nxt = leaf.named_children[0]
        leaf = nxt
    return ""


def native_nodes(text, path, c):
    raw = text.encode("utf-8")
    lang = "c" if path.endswith(".c") else "cpp"
    tree = parser(lang).parse(raw)
    stack = [(tree.root_node, ())]
    while stack:
        node, prefix = stack.pop()
        if node.type in {
            "namespace_definition",
            "class_specifier",
            "struct_specifier",
            "union_specifier",
        } and (name := node.child_by_field_name("name")):
            prefix = (*prefix, token(name))
        if node.type in ("function_definition", "preproc_function_def"):
            macro = node.type == "preproc_function_def"
            if macro:
                name = token(node.child_by_field_name("name"))
            else:
                name = native_name(node)
            if name:
                kind = "macro" if macro else lang
                qualified = "::".join((*prefix, name))
                last = node.end_point.row + bool(node.end_point.column)
                yield Body(node.start_point.row + 1, last, kind, qualified)
            elif node.child_by_field_name("body"):
                c.alert(
                    "native declarator",
                    (path, node.start_point.row + 1, token(node)[:48]),
                )
        for child in reversed(node.named_children):
            if child.named_child_count:
                stack.append((child, prefix))


def fortran_nodes(text):
    """Read fixed-form procedure headers in ODRPACK."""
    rx = re.compile(
        r"^ {6,}(?:(?:DOUBLE PRECISION|LOGICAL|INTEGER|REAL|CHARACTER\*?\d*)\s+)?(FUNCTION|SUBROUTINE|BLOCK DATA|PROGRAM)\s+([a-z]\w*)",
        re.IGNORECASE,
    )
    for i, s in enumerate(text.splitlines(), 1):
        if m := rx.match(s):
            yield Body(i, i, "fortran", m[2])


def generated(c, path, text):
    if path.endswith(".pyf.src"):
        for symbol, abi, _, src, _ in c.info["templates"]:
            if src.startswith(path + "#L"):
                i = int(src.rpartition("L")[2])
                yield Body(i, i, "f2py", symbol.rpartition(".")[2])
    elif path.endswith("_signatures.txt"):
        for i, s in enumerate(text.splitlines(), 1):
            if "(" in s and not s.startswith("#"):
                yield Body(i, i, "cython-wrapper", s.partition("(")[0].split()[-1])
    else:
        for i, s in enumerate(text.splitlines(), 1):
            if match := re.match(r'^    "([^"]+)":\s*\{', s):
                yield Body(i, i, "ufunc", match[1])


def collect(c):
    files = []
    for key in package_files(c.src):
        path = c.src / key
        text = source_text(path)
        if key.endswith((".py", ".py.in", ".pyi")):
            tree = ast.parse(text, filename=key)
            rows = python_nodes(tree, key.endswith(".pyi"))
        elif key.endswith((".pyx", ".pxd", ".pxi", ".pyx.in")):
            rows = cython_nodes(c.src, key, text)
        elif key.endswith(".f"):
            rows = fortran_nodes(text)
        elif key.endswith((".pyf.src", "_signatures.txt", ".json")):
            rows = generated(c, key, text)
        else:
            rows = native_nodes(text, key, c)
        definitions = sorted(set(rows))
        c.definitions[key] = definitions
        files.append((key, sha256(path)))
    c.info["source_files"] = files


def compiled(c):
    """Supplement syntax trees with build-dependent macro expansions."""
    from .model import ROOT, read

    add = defaultdict(list)
    for r in read(ROOT / "implementation/compiled.csv"):
        path = r["source"]
        bodies = c.definitions[path]
        i = int(r["line"])
        name = r["name"]
        near = [b for b in bodies if b.first <= i <= b.last and b.kind in {"c", "cpp"}]
        if near and any(
            name.rpartition("::")[2] == b.name.rpartition("::")[2] for b in near
        ):
            continue
        add[path].append(Body(i, i, "compiled", name))
    for path, rows in add.items():
        c.definitions[path] = sorted(set(rows + c.definitions[path]))
    c.info["macro_bodies"] = add
