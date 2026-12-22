"""Package configuration, data access, file formats and installed entry points."""

from __future__ import annotations

import ast
import importlib.metadata
import inspect
import re
from collections import defaultdict

from .model import ROOT, read
from .native import at, line
from .registries import target

ENVIRONMENT = {
    "SCIPY_ARRAY_API": "Array API dispatch and backend selection",
    "SCIPY_DEVICE": "Device for backend-dependent operations and tests",
    "OMP_NUM_THREADS": "Thread limits in test workers",
    "PYTEST_XDIST_WORKER_COUNT": "Test worker concurrency",
    "SCIPY_AVAILABLE_MEM": "Memory threshold for large tests",
    "SCIPY_DEFAULT_DTYPE": "Default tensor dtype in backend tests",
    "SCIPY_XFAIL": "Expected-failure selection for distribution fit tests",
    "SCIPY_XSLOW": "Selection of very slow tests",
    "SCIPY_HYPOTHESIS_PROFILE": "Property-based test profile",
}


def environment(c):
    rows = defaultdict(list)
    for path in sorted((c.src / "scipy").rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        if "environ" not in text and "getenv" not in text:
            continue
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.Subscript) and ast.unparse(node.value) in (
                "os.environ",
                "environ",
            ):
                key = node.slice
            elif (
                isinstance(node, ast.Call)
                and node.args
                and ast.unparse(node.func)
                in ("os.environ.get", "environ.get", "os.getenv", "getenv")
            ):
                key = node.args[0]
            else:
                continue
            if isinstance(key, ast.Constant) and isinstance(key.value, str):
                rows[key.value].append(
                    at(path.relative_to(c.src).as_posix(), node.lineno)
                )
    if rows.keys() != ENVIRONMENT.keys():
        raise ValueError(("Environment variables", rows.keys() ^ ENVIRONMENT.keys()))
    paths = []
    for key, sources in sorted(rows.items()):
        mode = key in ("SCIPY_DEVICE", "SCIPY_ARRAY_API")
        owner = "scipy" if mode else "scipy.test"
        scope = (
            "documented"
            if key.startswith("SCIPY_")
            and key not in {"SCIPY_AVAILABLE_MEM", "SCIPY_XFAIL"}
            else "exposed"
        )
        label = "Array backends" if mode else "Test configuration"
        target(
            c,
            key,
            owner,
            "environment",
            "environment",
            label,
            key,
            "",
            ENVIRONMENT[key],
            min(sources),
            scope=scope,
        )
        paths.extend(
            (key, label, ENVIRONMENT[key], source, scope) for source in sources
        )
    c.csv("interfaces/environment.csv", "variable area purpose source scope", paths)


BUILD = {
    "blas": "BLAS provider",
    "lapack": "LAPACK provider",
    "use-ilp64": "BLAS and LAPACK integer width",
    "cython-blas-abi": "Cython and low-level linear algebra ABI",
    "blas-symbol-suffix": "BLAS and LAPACK symbol names",
    "mkl-threading": "MKL threading library",
    "use-g77-abi": "Fortran compatibility wrappers",
    "use-pythran": "Pythran compilation or fallback",
    "use-system-libraries": "System dependencies for subprojects",
    "_without-fortran": "Build without the Fortran compiler or ODR",
}


def build_options(c):
    path = "meson.options"
    text = (c.src / path).read_text(encoding="utf-8")
    rows = []
    for part in re.finditer(
        r"^option\('([^']+)'(.*?)(?=^option\(|\Z)", text, re.MULTILINE | re.DOTALL
    ):
        key, block = part.groups()
        source = at(path, line(text, part.start()))
        typ = re.search(r"type:\s*'([^']+)'", block)[1]
        val = re.search(r"value\s*:\s*('[^']*'|true|false|\[[^]]*\])", block)[1]
        arg = re.search(r"choices\s*:\s*(\[[^]]*\])", block)
        choices = ast.literal_eval(arg[1]) if arg else []
        if typ == "boolean":
            choices = ["true", "false"]
        info = BUILD[key] + " · " + typ + " · default `" + val + "`"
        if choices:
            info += " · " + ", ".join("`" + s + "`" for s in choices)
        scope = "exposed" if key.startswith("_") else "documented"
        target(
            c,
            "-D" + key,
            "scipy",
            "Meson option",
            "build",
            "SciPy build options",
            key,
            val,
            info,
            source,
            scope=scope,
        )
        rows.append((key, typ, val, " ".join(choices), BUILD[key], source, scope))
    if {r[0] for r in rows} != BUILD.keys():
        raise ValueError("Meson option mismatch")
    c.csv(
        "interfaces/build.csv", "option type default choices purpose source scope", rows
    )


def entry_points(c):
    dist = importlib.metadata.distribution("scipy")
    rows = []
    for ep in sorted(dist.entry_points, key=lambda e: (e.group, e.name)):
        target(
            c,
            ep.group + "." + ep.name,
            "scipy",
            "entry point",
            "commands",
            "Installed entry points",
            ep.group,
            ep.value,
        )
        rows.append((ep.name, ep.group, ep.value, "pyproject.toml"))
    script = "scipy/datasets/_download_all.py"
    text = (c.src / script).read_text(encoding="utf-8")
    source = at(script, line(text, text.index("def main(")))
    expr = "python -m scipy.datasets._download_all [path]"
    target(
        c,
        expr,
        "scipy.datasets.download_all",
        "module script",
        "commands",
        "Dataset downloads",
        "path",
        "",
        "Uses the dataset cache if the path is omitted",
        source,
        scope="exposed",
    )
    rows.append((expr, "module script", "main", source))
    test = c["scipy.test"]
    for key, param in inspect.signature(test.obj).parameters.items():
        q = f"scipy.test({key}=...)"
        detail = "default `" + repr(param.default) + "`"
        target(
            c,
            q,
            test.symbol,
            "test argument",
            "commands",
            "Package test runner",
            key,
            repr(param.default),
            detail,
        )
        rows.append((q, "test runner", key, test.source))
    for m in read(ROOT / "release/imports.csv"):
        if m["attribute"] != "absent":
            continue
        name = m["module"]
        expr = f"from {m['parent']} import {name.split('.')[-1]}"
        target(
            c,
            expr,
            name,
            "explicit import",
            "commands",
            "Explicit module imports",
            m["parent"],
            name,
            "Check explicit import before attribute access",
            scope=c[name].scope,
        )
        rows.append((expr, "module import", name, c[name].source))
    c.csv("interfaces/commands.csv", "interface route target source", rows)


def file_formats(c):
    from examples.file_formats import round_trips

    rows = []
    for fmt, paths, detail in round_trips():
        group = fmt.split(" ")[0]
        group = {
            "Matrix": "Matrix Market",
            "Fortran": "Fortran records",
            "IDL": "IDL SAVE",
            "NPZ": "Sparse NPZ",
        }.get(group, group)
        for name in paths:
            owner = "scipy." + name
            key = f"{owner} [{fmt}]"
            result = target(
                c, key, owner, "format", "files", group, "format", fmt, detail
            )
            rows.append(
                (key, owner, fmt, detail, result.source, "examples/file_formats.py")
            )
    c.csv(
        "interfaces/formats.csv",
        "contract symbol format observation source example",
        rows,
    )
    path = "scipy/datasets/_registry.py"
    tree = ast.parse((c.src / path).read_text(encoding="utf-8"))
    tables = {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign)
    }
    urls = tables["registry_urls"]
    hashes = tables["registry"]
    mapping = tables["method_files_map"]
    if set(hashes) != set(urls) or set(hashes) != {
        x for files in mapping.values() for x in files
    }:
        raise ValueError("Dataset registry mismatch")
    rows = []
    for method, files in sorted(mapping.items()):
        owner = "scipy.datasets." + method
        for item in files:
            key = owner + " [" + item + "]"
            n = next(
                n
                for n in ast.walk(tree)
                if isinstance(n, ast.Constant) and n.value == item
            )
            source = at(path, n.lineno)
            target(
                c,
                key,
                owner,
                "dataset",
                "files",
                "Dataset registry",
                "filename",
                item,
                "Check cache behavior and the release digest",
                source,
            )
            rows.append((key, owner, item, hashes[item], urls[item], source))
    c.csv("interfaces/datasets.csv", "contract symbol filename sha256 url source", rows)


def package(c):
    environment(c)
    build_options(c)
    entry_points(c)
    file_formats(c)
