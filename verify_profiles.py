"""Verify the observed import, member, ufunc and capsule sets in a fresh Python."""

from __future__ import annotations

import argparse
import hashlib
import json
import warnings
from pathlib import Path

from auditlib.model import NUMPY, ROOT, VERSION, read, table
from auditlib.wheels import dispatch

VARIANTS = {
    "array-api": "SCIPY_ARRAY_API=1",
    "ilp64": "ILP64 only, no Fortran, Pythran disabled",
    "mixed": "ILP64 and LP64, Cython LP64",
}


def signature(rows):
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode()
    return hashlib.sha256(data).hexdigest()


def facts(payload):
    return {(a, b): val for a, b, val in payload["facts"]}


def tables(profiles, configs):
    data = dispatch(profiles)
    standard = json.loads((profiles / "cp314.json").read_bytes())
    base = facts(standard)
    data["release/baseline.csv"] = table("kind item observed", standard["facts"])
    results = []
    changes = []
    missing = []
    for key, path in sorted(configs.items()):
        case = json.loads(path.read_bytes())
        spec = case["profile"]
        if spec != standard["profile"]:
            raise ValueError(("Unexpected interpreter", key, spec))
        results.append((key, VARIANTS[key], signature(case["facts"])))
        for item, reason in sorted(case["problems"].items()):
            missing.append((key, item, reason))
        other = facts(case)
        for label in sorted(base.keys() | other.keys()):
            if base.get(label) != other.get(label):
                change = (
                    "missing"
                    if label not in other
                    else "added"
                    if label not in base
                    else "different"
                )
                changes.append(
                    (key, *label, change, base.get(label, ""), other.get(label, ""))
                )
    data["release/configurations.csv"] = table(
        "profile configuration facts_sha256", results
    )
    data["release/configuration-differences.csv"] = table(
        "profile kind item change baseline observed", changes
    )
    data["release/import-failures.csv"] = table("profile module reason", missing)
    return data


def expected(profile, root=ROOT):
    base = {
        (r["kind"], r["item"]): r["observed"]
        for r in read(root / "release/baseline.csv")
    }
    changes = "configuration-differences" if profile in VARIANTS else "differences"
    for row in read(root / "release" / (changes + ".csv")):
        if row["profile"] != profile:
            continue
        key = (row["kind"], row["item"])
        if row["change"] != "added" and base.get(key) != row["baseline"]:
            raise ValueError(row)
        if row["change"] == "missing":
            del base[key]
        else:
            base[key] = row["observed"]
    return [[k, n, v] for (k, n), v in sorted(base.items())]


def check_hashes(root=ROOT):
    records = {}
    for file in ("profiles", "configurations"):
        for row in read(root / "release" / (file + ".csv")):
            key = row["profile"]
            if key in records:
                raise ValueError(key)
            records[key] = row["facts_sha256"]
            if signature(expected(key, root)) != records[key]:
                raise ValueError(("Profile mismatch", key))
    return records


def check(name, payload):
    labels = check_hashes()
    if name not in labels:
        raise ValueError(("Unknown profile", name))
    spec = payload["profile"]
    if (spec["scipy"], spec["numpy"]) != (VERSION, NUMPY):
        raise ValueError(("Use the pinned release versions", spec))
    problems = {
        r["module"]: r["reason"]
        for r in read(ROOT / "release/import-failures.csv")
        if r["profile"] == name
    }
    if payload["problems"] != problems:
        raise ValueError(("Unexpected import status", payload["problems"]))
    if signature(payload["facts"]) != labels[name]:
        ref = {(k, n): v for k, n, v in expected(name)}
        got = facts(payload)
        differences = [
            (k, n, ref.get((k, n)), got.get((k, n)))
            for k, n in sorted(ref.keys() | got.keys())
            if ref.get((k, n)) != got.get((k, n))
        ]
        raise ValueError(("Runtime drift", differences[:8]))
    print(f"Observed interfaces match {name}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", nargs="?", default="cp314")
    parser.add_argument(
        "--input", type=Path, help="Observation from auditlib/profile.py"
    )
    parser.add_argument(
        "--wheels",
        type=Path,
        help="Directory of JSON observations named by release profile",
    )
    parser.add_argument("--array-api", type=Path)
    parser.add_argument("--ilp64", type=Path)
    parser.add_argument("--mixed", type=Path)
    args = parser.parse_args()
    if args.wheels:
        provided = {
            "array-api": args.array_api,
            "ilp64": args.ilp64,
            "mixed": args.mixed,
        }
        if not all(provided.values()):
            parser.error("Supply --array-api, --ilp64 and --mixed with --wheels.")
        for key, data in tables(args.wheels, provided).items():
            if data != (ROOT / key).read_text(encoding="utf-8"):
                raise ValueError(("Release capture drift", key))
        print("Release observations and deltas agree.")
        return
    if args.input:
        payload = json.loads(args.input.read_bytes())
    else:
        from auditlib.profile import observe

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            payload = observe(json.loads((ROOT / "interfaces/probe.json").read_bytes()))
    check(args.profile, payload)


if __name__ == "__main__":
    main()
