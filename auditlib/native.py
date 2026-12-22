"""Trace generated wrappers to their signature or template and account for compiled symbols."""

from __future__ import annotations

import importlib
import re
import runpy
from collections import defaultdict
from pathlib import Path

from .model import clean

BINDINGS = (
    "scipy.linalg.cython_blas",
    "scipy.linalg.cython_lapack",
    "scipy.optimize.cython_optimize",
    "scipy.special.cython_special",
)


def line(text, offset):
    return text.count("\n", 0, offset) + 1


def at(path, number):
    return f"{path}#L{number}"


def f2py(c):
    """Expand the pinned generator with an origin map for each included line."""
    gen = runpy.run_path(str(c.src / "tools/generate_f2pymod.py"))

    def include(path):
        for i, s in enumerate(
            (c.src / path).read_text(encoding="utf-8").splitlines(True), 1
        ):
            m = gen["include_src_re"].match(s)
            if m:
                yield from include(str(Path(path).with_name(m["name"])))
            else:
                yield s, at(path, i)

    routines = re.compile(r"(?im)^[ \t]*(?:subroutine|function)\s+([a-z0-9_]+)\s*\(")
    forms = []
    for lib in ("blas", "lapack"):
        module = "scipy.linalg." + lib
        variants = defaultdict(list)
        for abi in ("LP64", "ILP64"):
            root = (
                "scipy/linalg/f" + lib + ("_64" if abi == "ILP64" else "") + ".pyf.src"
            )
            lines = list(include(root))
            text = "".join(s for s, _ in lines)
            if text != "".join(gen["resolve_includes"](str(c.src / root))):
                raise ValueError(root)
            rules = gen["_special_names"].copy()
            end = 0
            observed = []
            for start, stop in gen["parse_structure"](text):
                rules.update(gen["find_and_remove_repl_patterns"](text[end:start])[1])
                block = text[start:stop]
                expanded = gen["expand_sub"](block, rules)
                end = stop
                origin = lines[
                    line(text, start + len(block) - len(block.lstrip())) - 1
                ][1]
                label = block.strip().split("(", 1)[0].strip()
                for name in routines.findall(expanded):
                    observed.append(name)
                    public = module + "." + name
                    variants[name].append(origin)
                    forms.append(
                        (
                            public,
                            abi,
                            label,
                            origin,
                            "yes" if public in c.entries else "helper",
                        )
                    )
            if observed != routines.findall(gen["process_str"](text)):
                raise ValueError("Unaccounted template " + root)
        for e in c.entries.values():
            if e.module != module or e.kind != "fortran" or not e.public:
                continue
            sources = variants.get(e.leaf)
            if sources:
                e.source = sources[0]
                e.origins.add("f2py")
            else:
                c.alert("F2PY alias", e.symbol)
    c.csv("native/f2py.csv", "symbol ABI template source exposure", forms)
    c.info["templates"] = forms


def pxd(text):
    """Read public declarations and preserve the ordered function arguments."""
    lines = text.splitlines()
    for j, s in enumerate(lines):
        if not s.startswith(("ctypedef ", "cpdef ", "cdef ")):
            continue
        start = j + 1
        while s.count("(") > s.count(")"):
            j += 1
            s += " " + lines[j].strip()
        parts = []
        if s.endswith(":"):
            for x in lines[j + 1 :]:
                if x.strip() and not x.startswith(" "):
                    break
                if x.strip() and not x.lstrip().startswith("#"):
                    parts.append(x.strip())
        tag = s.split()[0]
        if tag == "ctypedef":
            t = s.partition("(")[0].strip().rstrip(":")
            if "(*" in s:
                name = re.search(r"\(\*(\w+)\)", s)[1]
            else:
                name = t.split()[-1]
            kind = (
                "struct"
                if "struct" in s
                else "fused"
                if "fused" in s
                else "callback"
                if "(" in s
                else "ctype"
            )
        else:
            name = s.partition("(")[0].split()[-1]
            kind = tag
        yield start, kind, name, clean(s), parts


def origin_map(src):
    out = {}
    for tag in ("blas", "lapack"):
        path = f"scipy/linalg/cython_{tag}_signatures.txt"
        for i, s in enumerate((src / path).read_text(encoding="utf-8").splitlines(), 1):
            if "(" in s and not s.startswith("#"):
                out[
                    "scipy.linalg.cython_" + tag + "." + s.partition("(")[0].split()[-1]
                ] = at(path, i)
    path = "scipy/special/cython_special.pyx"
    for i, s in enumerate((src / path).read_text(encoding="utf-8").splitlines(), 1):
        if m := re.match(r"c(?:p)?def [\w ]+ (\w+)\s*\(", s):
            out["scipy.special.cython_special." + m[1]] = at(path, i)
    path = "scipy/optimize/cython_optimize/_zeros.pyx.in"
    for i, s in enumerate((src / path).read_text(encoding="utf-8").splitlines(), 1):
        if s.startswith("cdef double {{ROOT_FINDER}}("):
            for n in ("bisect", "ridder", "brentq", "brenth"):
                out["scipy.optimize.cython_optimize." + n] = at(path, i)
    return out


def cimport(c):
    import scipy

    site = Path(scipy.__file__).resolve().parent.parent
    origins = origin_map(c.src)
    descriptors = []
    capsules = []
    extras = []
    for ns in BINDINGS:
        actual = ns + "._zeros" if ns.endswith(".cython_optimize") else ns
        file = actual.replace(".", "/") + ".pxd"
        lines = (site / file).read_text(encoding="utf-8")
        layer = importlib.import_module(actual)
        caps = defaultdict(list)
        for key, capsule in sorted(layer.__pyx_capi__.items()):
            leaf = re.sub(r"^__pyx_fuse_(?:\d+_)*\d+", "", key)
            typ = re.search(r'"(.*)"', repr(capsule))[1]
            caps[leaf].append((key, typ))
        exp = None
        if actual != ns:
            declaration = (site / (ns.replace(".", "/") + ".pxd")).read_text(
                encoding="utf-8"
            )
            exp = set(re.findall(r"\b\w+\b", declaration.split("cimport (")[-1]))
        for i, kind, leaf, sig, parts in pxd(lines):
            if exp is not None and leaf not in exp:
                extras.append(
                    (actual + "." + leaf, kind, sig, " | ".join(parts), at(file, i))
                )
                continue
            symbol = ns + "." + leaf
            if leaf.startswith("_"):
                raise ValueError(symbol)
            linked = symbol in c.entries
            source = origins.get(symbol, "")
            if not source and (c.src / file).is_file():
                source = at(file, i)
            if not source:
                path = "scipy/linalg/_generate_pyx.py"
                text = (c.src / path).read_text(encoding="utf-8")
                pos = text.index("\n" + sig + "\n", text.index("_pxd_types_lp64 ="))
                source = at(path, line(text, pos + 1))
            e = c.add(
                symbol,
                "cimport",
                module=ns,
                scope="public",
                kind=kind,
                reference=c[ns].reference,
                source=source,
            )
            if not linked:
                e.kind = kind
            if linked and kind != "cpdef":
                raise ValueError((symbol, kind))
            if kind == "cpdef" and not linked:
                raise ValueError("Missing cpdef " + symbol)
            if kind in ("cpdef", "cdef"):
                if not caps.get(leaf):
                    raise ValueError("Missing capsule " + symbol)
                for key, typ in caps.pop(leaf):
                    capsules.append((symbol, actual, key, typ))
            for member in parts:
                if kind == "struct":
                    field = member.split()[-1]
                    c.add(
                        symbol + "." + field,
                        "cimport",
                        module=ns,
                        scope="public",
                        kind="field",
                        reference=e.reference,
                        owner=symbol,
                        source=at(file, i + parts.index(member) + 1),
                    )
            descriptors.append(
                (
                    symbol,
                    kind,
                    sig,
                    " | ".join(parts),
                    at(file, i),
                    source,
                    "yes" if linked else "no",
                )
            )
        if caps:
            raise ValueError(("Unassigned capsule", ns, list(caps)[:4]))
    c.info["bindings"] = descriptors
    c.csv(
        "native/bindings.csv",
        "symbol kind declaration members installed source python",
        descriptors,
        ordered=True,
    )
    c.csv("native/capsules.csv", "symbol module capsule signature", capsules)
    c.info["capsules"] = capsules
    c.csv("native/support.csv", "symbol kind declaration members installed", extras)
