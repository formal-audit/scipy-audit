"""Collect native definitions expanded from SciPy sources in a Meson build."""

import argparse
import json
import re
import shlex
import subprocess
import sys
from contextlib import chdir
from functools import cache
from pathlib import Path

from auditlib.model import ROOT, table


def functions(node, prefix=""):
    from clang.cindex import CursorKind as K

    scopes = {
        K.NAMESPACE,
        K.CLASS_DECL,
        K.CLASS_TEMPLATE,
        K.STRUCT_DECL,
        K.UNION_DECL,
        K.CLASS_TEMPLATE_PARTIAL_SPECIALIZATION,
        K.LINKAGE_SPEC,
        K.UNEXPOSED_DECL,
    }
    functions_in_scope = {
        K.FUNCTION_DECL,
        K.FUNCTION_TEMPLATE,
        K.CXX_METHOD,
        K.CONSTRUCTOR,
        K.DESTRUCTOR,
        K.CONVERSION_FUNCTION,
    }
    for child in node.get_children():
        if child.location.is_in_system_header:
            continue
        if (
            child.kind in functions_in_scope
            and child.is_definition()
            and child.spelling
        ):
            yield prefix + child.spelling, child.location
        elif child.kind in scopes:
            name = (
                child.spelling
                if child.kind not in {K.UNEXPOSED_DECL, K.LINKAGE_SPEC}
                else ""
            )
            yield from functions(child, prefix + (name + "::" if name else ""))


@cache
def resource_dir():
    return subprocess.check_output(["clang", "-print-resource-dir"], text=True).strip()


def flags(cmd):
    out = ["-resource-dir=" + resource_dir(), "-Wno-unknown-warning-option"]
    args = iter(shlex.split(cmd["command"])[1:])
    for arg in args:
        if arg in ("-MT", "-MF", "-MQ", "-o"):
            next(args)
        elif arg not in ("-MD", "-MMD", "-c", cmd["file"]):
            out.append(arg)
    return out


def collect(src, build):
    from clang import cindex

    commands = json.loads((build / "compile_commands.json").read_bytes())
    results = set()
    failures = []
    checked = set()
    for command in commands:
        with chdir(command["directory"]):
            source = Path(command["file"]).resolve()
            if not source.is_relative_to(src / "scipy"):
                continue
            if (
                source.suffix not in (".c", ".cc", ".cpp", ".cxx")
                or "tests" in source.parts
            ):
                continue
            profile = (source, tuple(flags(command)))
            if profile in checked:
                continue
            checked.add(profile)
            index = cindex.Index.create()
            unit = index.parse(command["file"], flags(command))
            errors = [
                str(d)
                for d in unit.diagnostics
                if d.severity >= cindex.Diagnostic.Error
            ]
            if errors:
                failures.append((source.relative_to(src).as_posix(), errors[0]))
                print(failures[-1], file=sys.stderr, flush=True)
            for name, location in functions(unit.cursor):
                if not location.file:
                    continue
                path = Path(location.file.name).resolve()
                if not path.is_relative_to(src / "scipy") or "tests" in path.parts:
                    continue
                name = re.sub(
                    r"\((unnamed|anonymous) ([^()]+?) at [^()]+?:(\d+):(\d+)\)",
                    r"(\1 \2 at \3:\4)",
                    name,
                )
                results.add((path.relative_to(src).as_posix(), location.line, name))
    if failures:
        raise ValueError(
            "Translation errors. Check the compiler flags and header paths."
        )
    if not results:
        raise ValueError("No native compilation units match the source directory")
    return table("source line name", sorted(results))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("build", type=Path)
    parser.add_argument(
        "--write",
        type=Path,
        help="Create a separate CSV to compare with the checked-in build",
    )
    args = parser.parse_args()
    content = collect(args.source.resolve(), args.build.resolve())
    if args.write:
        with args.write.open("x", encoding="utf-8", newline="") as out:
            out.write(content)
    elif content != (ROOT / "implementation/compiled.csv").read_text(encoding="utf-8"):
        sys.exit("Compiled definitions differ from the baseline")
    else:
        print("Compiled source locations match.")


if __name__ == "__main__":
    main()
