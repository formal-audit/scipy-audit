"""Find definitions, import locations, property declarations and concrete member owners."""

from __future__ import annotations

import ast
import inspect
import re
from pathlib import Path

from .implementation import module_name, source_text
from .model import UNKNOWN
from .native import at, line
from .surface import qualified, quiet


def attached(node):
    if isinstance(node, ast.Name):
        yield node.id
    elif (
        isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id in ("self", "cls")
    ):
        yield node.attr
    elif isinstance(node, (ast.Tuple, ast.List)):
        for x in node.elts:
            yield from attached(x)


def definitions(tree, mod):
    def walk(node, prefix, nested):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            yield prefix + node.name, node.lineno
            if isinstance(node, ast.ClassDef):
                prefix += node.name + "."
                nested = False
            else:
                nested = True
        if isinstance(node, (ast.ImportFrom, ast.Import)) and not nested:
            for name in node.names:
                if name.name != "*":
                    yield (
                        prefix + (name.asname or name.name.rpartition(".")[2]),
                        name.lineno,
                    )
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            for x in node.targets if isinstance(node, ast.Assign) else [node.target]:
                if nested and not isinstance(x, ast.Attribute):
                    continue
                for name in attached(x):
                    yield prefix + name, node.lineno
        for child in ast.iter_child_nodes(node):
            yield from walk(child, prefix, nested)

    yield from walk(tree, mod + ".", False)


class Sources:
    def __init__(self, c):
        self.c = c
        self.index = {}
        self.attrs = {}
        self.evidence = []
        self.module_files = {}
        self.index_kind = {}
        for path, bodies in c.definitions.items():
            name = module_name(path)
            if path.endswith(
                (".py", ".py.in", ".pyx", ".pyx.in", ".pxd", ".pyi", ".pxi")
            ):
                if not path.endswith((".pxd", ".pyi")):
                    self.module_files[name] = path
                if path.endswith((".py", ".py.in")):
                    tree = ast.parse(source_text(c.src / path))
                    for key, n in definitions(tree, name):
                        self.attrs.setdefault(key, at(path, n))
                for body in bodies:
                    if body.kind == "stub":
                        continue
                    key = name + "." + body.name
                    if key not in self.index or ".pxd#" in self.index[key]:
                        self.index[key] = at(path, body.first)
            if path.startswith("scipy/special/") and path.endswith(
                ("_special_ufuncs.cpp", "_gufuncs.cpp")
            ):
                text = source_text(c.src / path)
                for match in re.finditer(
                    r'PyModule_AddObject(?:Ref)?\s*\(\s*\w+,\s*"([^"]+)"', text
                ):
                    self.index["scipy.special." + match[1]] = at(
                        path, line(text, match.start())
                    )
            if path.endswith("functions.json"):
                for b in bodies:
                    self.index["scipy.special." + b.name] = at(path, b.first)
        self.exact = {}
        for name in c.info["namespaces"]:
            loc = self.module_files.get(name, "")
            if loc:
                self.exact[name] = at(loc, 1)
        self.manual = {
            "scipy.version": ("tools/gitversion.py", "version ="),
            "scipy.__version__": ("scipy/__init__.py", "as __version__"),
            "scipy.show_config": ("scipy/__config__.py.in", "def show("),
            "scipy.optimize.linear_sum_assignment": (
                "scipy/optimize/_lsapmodule.c",
                "linear_sum_assignment(",
            ),
            "scipy.signal.sepfir2d": ("scipy/signal/_splinemodule.cc", "*FIRsepsym2d("),
            "scipy.sparse.linalg.SuperLU": (
                "scipy/sparse/linalg/_dsolve/_superluobject.c",
                "PyTypeObject SuperLUType",
            ),
            "scipy.odr.odr": ("scipy/odr/__odrpack.c", "odr("),
            "scipy.linalg.cython_lapack": (
                "scipy/linalg/_generate_pyx.py",
                "cython_lapack",
            ),
            "scipy.linalg.cython_blas": (
                "scipy/linalg/_generate_pyx.py",
                "cython_blas",
            ),
        }
        for name, (path, needle) in self.manual.items():
            if (c.src / path).is_file():
                text = source_text(c.src / path)
                if needle in text:
                    self.exact[name] = at(path, line(text, text.index(needle)))
                else:
                    c.alert("manual source", (name, path, needle))
            else:
                c.alert("manual source", (name, path, needle))
        self.exact.update(
            {n: x for n, x in self.attrs.items() if n.startswith("scipy.constants.")}
        )
        for module, source, leaves in (
            ("scipy.fftpack", "scipy.fftpack._helper", "fftfreq fftshift ifftshift"),
            ("scipy.linalg", "scipy.linalg._misc", "LinAlgError"),
            ("scipy.special", "scipy.special._basic", "sinc"),
            (
                "scipy.special",
                "scipy.special._ufuncs_extra_code",
                "geterr seterr errstate",
            ),
        ):
            for leaf in leaves.split():
                symbol = source + "." + leaf
                self.exact[module + "." + leaf] = (
                    self.index.get(symbol) or self.attrs[symbol]
                )
        for mod in ("scipy.constants._constants", "scipy.constants._codata"):
            for n, x in self.attrs.items():
                if n.startswith(mod + "."):
                    self.exact["scipy.constants." + n.rpartition(".")[2]] = x

    def bind(self, e):
        name = e.symbol
        if e.source and "stub" in e.origins and "unresolved" in e.origins:
            return e.source, "stub"
        if e.source:
            return e.source, "declaration" if "cimport" in e.origins else "template"
        if name in self.exact:
            return self.exact[name], "module" if e.kind == "module" else "declaration"
        if e.owner and e.kind == "instance":
            return self.c[e.owner].source, "factory"
        if e.alias and e.alias in self.c.entries and self.c[e.alias].source:
            return self.c[e.alias].source, "alias"
        obj = e.obj
        if e.owner and e.base_class:
            target = e.base_class + "." + e.leaf
            target = target.replace(
                "scipy.special._ufuncs.errstate.",
                "scipy.special._ufuncs_extra_code.errstate.",
            )
            if target in self.index:
                return self.index[target], "definition"
            if target in self.attrs:
                return self.attrs[target], "assignment"
        if e.owner and e.parent is not UNKNOWN:
            cls = e.parent if inspect.isclass(e.parent) else type(e.parent)
            for base in cls.__mro__:
                key = qualified(base) + "." + e.leaf
                if key in self.index:
                    return self.index[key], "definition"
                if key in self.attrs:
                    return self.attrs[key], "assignment"
        if name in self.index:
            return self.index[
                name
            ], "registration" if e.kind == "ufunc" else "definition"
        if e.owner and isinstance(obj, property):
            obj = obj.fget
        if obj is not UNKNOWN:
            if (
                e.kind in ("distribution", "model", "multiufunc", "runner")
                and not e.owner
            ):
                if name in self.attrs:
                    return self.attrs[name], "assignment"
                obj = type(obj)
            try:
                unwrapped = inspect.unwrap(obj)
            except (ValueError, AttributeError):
                unwrapped = obj
            for entity in (unwrapped, obj):
                try:
                    mod = getattr(entity, "__module__", "") or ""
                except (ValueError, TypeError):
                    continue
                if not isinstance(mod, str) or not mod.startswith("scipy"):
                    continue
                for label in (
                    getattr(entity, "__qualname__", ""),
                    getattr(entity, "__name__", ""),
                    e.leaf,
                ):
                    if not isinstance(label, str) or not label:
                        continue
                    key = mod + "." + label.replace(".<locals>", "")
                    if key in self.index:
                        return self.index[key], "definition"
                    if key in self.attrs:
                        return self.attrs[key], "binding"
                if mod in self.module_files and hasattr(entity, "__code__"):
                    label = entity.__code__.co_firstlineno
                    filename = Path(entity.__code__.co_filename)
                    if filename.name == Path(self.module_files[mod]).name:
                        return at(self.module_files[mod], label), "runtime"
        if name in self.attrs:
            return self.attrs[name], "binding"
        if e.owner and self.c[e.owner].source:
            return self.c[e.owner].source, "owner"
        if e.kind != "module" and self.c[e.module].source:
            return self.c[e.module].source, "namespace"
        if e.kind == "module" and e.module in self.module_files:
            return at(self.module_files[e.module], 1), "module"
        return "", "unresolved"

    def locate(self):
        entries = sorted(
            self.c.entries.values(),
            key=lambda e: (bool(e.owner), bool(e.alias), e.symbol.count("."), e.symbol),
        )
        with quiet():
            for e in entries:
                loc, kind = self.bind(e)
                e.source = loc
                self.c.sources[e.symbol] = kind
        self.c.info["source_lookup"] = self
        self.c.csv(
            "interfaces/locations.csv",
            "symbol relation source",
            ((e.symbol, self.c.sources[e.symbol], e.source) for e in entries),
        )
        self.c.csv(
            "interfaces/unresolved.csv",
            "symbol declaration source reference",
            (
                (
                    e.symbol,
                    "type stub" if "stub" in e.origins else "manual",
                    e.source,
                    e.reference,
                )
                for e in entries
                if "unresolved" in e.origins
            ),
        )
