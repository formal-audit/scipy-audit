"""Read installed package files across the full PyPI release."""

from __future__ import annotations

import hashlib
import json
import re
import zipfile
from collections import defaultdict

from .model import ROOT, VERSION, read, sha256


def wheel_key(path):
    return path.name.split("-", 3)[3].split(".")[0]


def normalize(path):
    if path.endswith((".so", ".pyd", ".dll", ".dylib")):
        return re.sub(
            r"(\.(?:cpython-|cp[0-9]|abi3).*?)?\.(?:so|pyd|dll|dylib)$", ".native", path
        )
    return path


def scan(path):
    payload = {}
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            if not name.startswith("scipy/") or name.endswith("/"):
                continue
            key = normalize(name)
            if key in payload:
                raise ValueError((path, key, name))
            if key.endswith(".native"):
                digest = "binary"
            else:
                digest = hashlib.sha256(
                    z.read(name).replace(b"\r\n", b"\n")
                ).hexdigest()
            payload[key] = digest
        meta = next(n for n in z.namelist() if n.endswith(".dist-info/METADATA"))
        hooks = [
            n
            for n in z.namelist()
            if n.endswith(".dist-info/entry_points.txt") or ".data/scripts/" in n
        ]
        if hooks:
            raise ValueError((path, hooks))
        if "Version: " + VERSION not in z.read(meta).decode():
            raise ValueError(path)
    return payload


def validate(location):
    for row in read(ROOT / "release/artifacts.csv"):
        path = location / row["file"]
        if path.suffix == ".whl":
            if (
                path.stat().st_size != int(row["bytes"])
                or sha256(path) != row["sha256"]
            ):
                raise ValueError(str(path))
            yield path


def compare(location):
    wheels = sorted(validate(location))
    payloads = {wheel_key(p): scan(p) for p in wheels}
    if len(wheels) != len(payloads):
        raise ValueError("Ambiguous profile ID")
    return payloads


def manifest(location):
    from .model import table

    data = compare(location)
    if "cp314-manylinux_2_27_x86_64" not in data:
        raise ValueError("Missing reference wheel")
    groups = defaultdict(list)
    for profile, payload in data.items():
        for filename, digest in payload.items():
            if not filename.endswith(
                (
                    ".native",
                    ".py",
                    ".pyi",
                    ".pxd",
                    ".pxi",
                    ".h",
                    ".hxx",
                    ".hpp",
                    ".pyx",
                    ".typed",
                )
            ):
                continue
            if filename.startswith("scipy/.dylibs"):
                continue
            groups[filename, digest].append(profile)
    lines = []
    for (name, digest), profiles in sorted(groups.items()):
        scope = "all" if len(profiles) == len(data) else " ".join(profiles)
        kind = (
            "extension"
            if digest == "binary"
            else "declaration"
            if name.endswith((".pxd", ".pyi", ".h", ".hxx", ".hpp", ".pxi", ".pyx"))
            else "Python"
        )
        lines.append((name, kind, digest if kind != "extension" else "", scope))
    return table("normalized_path kind text_sha256 profiles", lines)


def dispatch(profile_dir):
    """Save sparse differences between wheel observations and their common baseline."""
    from .model import table

    snapshots = []
    changes = []
    standard = json.loads((profile_dir / "cp314.json").read_bytes())
    facts = {(a, b): v for a, b, v in standard["facts"]}
    signature = lambda payload: hashlib.sha256(
        json.dumps(payload["facts"], ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest()
    for path in sorted(profile_dir.glob("*.json")):
        data = json.loads(path.read_bytes())
        if data["problems"]:
            raise ValueError((path, data["problems"]))
        spec = data["profile"]
        label = path.stem
        detail = {
            "arm": "QEMU",
            "win": "Wine",
            "muslaarch64": "QEMU",
            "muslx86_64": "musl loader",
        }.get(label, "native")
        snapshots.append(
            (
                label,
                spec["system"],
                spec["machine"],
                spec["python"],
                spec["abi"],
                spec["numpy"],
                spec["scipy"],
                detail,
                signature(data),
            )
        )
        other = {(a, b): v for a, b, v in data["facts"]}
        for k in sorted(facts.keys() | other.keys()):
            if facts.get(k) != other.get(k):
                changes.append(
                    (
                        label,
                        *k,
                        "added"
                        if k not in facts
                        else "missing"
                        if k not in other
                        else "different",
                        facts.get(k, ""),
                        other.get(k, ""),
                    )
                )
    return {
        "release/profiles.csv": table(
            "profile system machine python abi numpy scipy execution facts_sha256",
            snapshots,
        ),
        "release/differences.csv": table(
            "profile kind item change baseline observed", changes
        ),
    }


def platform_members(c):
    for row in read(ROOT / "release/differences.csv"):
        if row["kind"] == "member" and row["change"] == "added":
            symbol = row["item"]
            owner, leaf = symbol.rsplit(".", 1)
            e = c[owner]
            if symbol not in c.entries:
                c.add(
                    symbol,
                    "platform",
                    owner=owner,
                    module=e.module,
                    kind="attribute",
                    scope=e.scope,
                    reference=e.reference,
                    base_class="builtins.OSError",
                )
                c.info["members"].append(
                    (
                        owner,
                        leaf,
                        "attribute",
                        e.scope,
                        "platform",
                        "builtins.OSError",
                        row["profile"],
                    )
                )
