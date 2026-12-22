"""Look up SciPy interfaces and read review status from the Markdown checklists."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

from auditlib.lookup import TABLES, Index, key, path
from auditlib.model import ROOT, SCOPES


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "symbol", nargs="?", help="Name, literal selector or call expression"
    )
    p.add_argument(
        "--check", action="store_true", help="Verify the offline map and its links"
    )
    p.add_argument(
        "--verify",
        type=Path,
        metavar="OBJECTS.INV",
        help="Compare the pinned Sphinx inventory with its index",
    )
    p.add_argument("--topic", help="Part of a topic, section, package or page name")
    p.add_argument(
        "--names", action="store_true", help="List matches and checklist locations"
    )
    p.add_argument("--search", help="Find a substring in a qualified path")
    p.add_argument(
        "--origin", help="Discovery evidence such as export, table, member or cimport"
    )
    p.add_argument(
        "--kind", help="Exact kind such as function, distribution, attribute or cdef"
    )
    p.add_argument(
        "--group", help="Interface group such as results, solvers, modes or dtype-loops"
    )
    p.add_argument("--parameter", help="Exact parameter or option name")
    p.add_argument("--status", choices=("open", "done"), help="Read [ ] or [x] marks")
    p.add_argument("--limit", type=int, help="Maximum rows to show")
    p.add_argument("--json", action="store_true", help="Emit structured output")
    selection = p.add_mutually_exclusive_group()
    selection.add_argument(
        "--public",
        action="store_const",
        dest="scope",
        const="public",
        help="Include data, modules, documented names, protocols and contract checklists",
    )
    selection.add_argument(
        "--all",
        action="store_const",
        dest="scope",
        const="all",
        help="Include compatibility and incidental paths",
    )
    selection.add_argument(
        "--scope", choices=SCOPES, help="Select public coverage or a narrower scope"
    )
    view = p.add_mutually_exclusive_group()
    for flag, desc in {
        "next": "Find the next open checkbox, optionally after a symbol",
        "definitions": "List source definitions matching a name or file fragment",
        "members": "Find class, generator and instance members",
        "contracts": "Show associated checklists for choices, formats and returns",
        "signature": "Show call forms, defaults, manual parameters and callbacks",
        "choices": "List parameter values, methods and options with evidence",
        "overloads": "Show stub declarations and literal annotations",
        "docs": "Show manual entries, repeated placements and examples",
        "returns": "Show outputs, named fields and example locations",
        "examples": "Show local and upstream examples",
        "tests": "Show tests, benchmarks, declaration fixtures and local uses",
        "source": "Show definition pages, source links and associated tests",
        "references": "Find references in release Python code and examples",
        "protocols": "List Python notation, callback forms and subclass hooks",
        "loops": "Show ufunc signatures and provider information",
        "abi": "Show native declarations, ABI fixtures and selector results",
        "backends": "Show Array API support and CPU or GPU examples",
    }.items():
        view.add_argument(
            "--" + flag, action="store_const", const=flag, dest="mode", help=desc
        )
    return p


def output(value, structured):
    if structured:
        print(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))
    elif isinstance(value, list):
        if not value:
            print("No matching records.")
        for row in value:
            print(brief(row))
    elif not value:
        print("No matching unchecked entries.")
    else:
        print(mark(value) + " " + value["name"])
        for field, label in [
            ("kind", "Kind"),
            ("scope", "Scope"),
            ("topic", "Topic"),
            ("section", "Section"),
            ("owner", "Owner"),
            ("checklist", "Checklist"),
            ("progress", "Shared with"),
            ("availability", "Availability"),
            ("alias", "Alias of"),
            ("signature", "Call"),
            ("binding", "Binding"),
            ("declaration", "Declaration"),
            ("value", "Value"),
            ("parameter", "Parameter"),
            ("target", "Target"),
            ("base_class", "Declared by"),
            ("origin", "Evidence"),
            ("reference", "Manual"),
            ("source_url", "Source"),
            ("test_relation", "Test link"),
            ("test_url", "Test location"),
            ("groups", "Checklists"),
        ]:
            v = value.get(field)
            if v and not (field == "progress" and v == value["name"]):
                print(f"{label:14}" + (", ".join(v) if isinstance(v, list) else v))


def mark(row):
    return "[x]" if row["status"] == "done" else "[ ]"


def brief(row):
    if (
        "name" in row
        and "checklist" in row
        and row.get("record", "") in {"", "members", "contracts"}
    ):
        fields = [mark(row) + " " + row["name"], row["kind"], row["checklist"]]
        if row.get("base_class"):
            fields.append(row["base_class"])
        if row.get("source_url"):
            fields.append(row["source_url"])
        return " · ".join(fields)
    label = row["record"]
    if "status" in row:
        label = mark(row) + " " + label
    values = []
    for field, val in row.items():
        if field in {"status", "record"} or not val:
            continue
        if field == "page" and "checklist" in row or field == "anchor":
            continue
        values.append(field + "=" + val)
    return " · ".join([label, *values])


def take(seq, n):
    return list(seq if n is None else itertools.islice(seq, n))


def execute(args, root=ROOT):
    index = Index(root)
    mode = args.mode
    if mode == "definitions":
        matches = index.definitions(
            args.symbol or args.search or "", args.topic, args.kind, args.status
        )
        return take(matches, args.limit)
    entry = index.resolve(args.symbol) if args.symbol else None
    if mode in TABLES or mode in {"members", "contracts"}:
        if not entry:
            raise ValueError("Supply a symbol with --" + mode)
        selected = index.view(entry, mode, args.parameter)
        if args.status:
            selected = (r for r in selected if r.get("status") == args.status)
        return take(selected, args.limit)
    if entry and mode != "next":
        if args.names:
            return [index.summary(entry)]
        return index.info(entry)
    matches = index.select(args)
    if args.names:
        return take((index.summary(v) for v in matches), args.limit)
    after = False
    if entry:
        matches = iter(index.entries.values())
        anchor = key(entry)
        after = True
        allowed = {key(v) for v in index.select(args)}
    seen = set()
    for record in matches:
        if after:
            if key(record) == anchor:
                after = False
            seen.add(path(record))
            continue
        if entry and key(record) not in allowed:
            continue
        loc = path(record)
        if loc in seen:
            continue
        seen.add(loc)
        if args.status or not index.done(record):
            return index.info(record)
    return None


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        p.error("--limit must be positive")
    if args.mode == "next" and (args.names or args.status == "done"):
        p.error("--next selects an open entry")
    if args.names and args.mode:
        p.error("--names cannot be combined with a detailed view")
    if args.check or args.verify:
        from auditlib.validate import validate, verify_inventory

        if args.check:
            validate()
        if args.verify:
            verify_inventory(args.verify)
        return
    try:
        value = execute(args)
    except ValueError as exc:
        p.error(str(exc))
    output(value, args.json)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.stdout.close()
