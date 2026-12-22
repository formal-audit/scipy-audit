"""Source pages and a reverse index from definitions to public names."""

from __future__ import annotations

import hashlib
from collections import defaultdict
from pathlib import PurePosixPath

from .model import GITHUB, VERSION
from .render import code, page_link, slug


def render_sources(c):
    files = []
    definitions = []
    locations = defaultdict(list)
    for e in c.entries.values():
        if e.public and e.source:
            locations[e.source].append(e.symbol)
    reverse = []
    pages = defaultdict(list)
    for path, digest in c.info["source_files"]:
        p = PurePosixPath(path)
        folder = p.parts[1] if len(p.parts) > 2 else "package"
        bodies = c.definitions[path]
        if len(bodies) > 600:
            folder += "." + slug(p.name)
        elif len(p.parts) > 3:
            folder += "." + slug(p.parts[2])
        pages[folder].append((path, digest, bodies))
    index = "implementation/README.md"
    guide = [
        "# Source definitions",
        "",
        "[Topics](../README.md) · [Audit guide](../guide.md) · [Definitions](definitions.csv) · [Files](files.csv) · [Public paths](public.csv) · [Compiler observations](compiled.csv)",
        "",
        f"Follow a name to its line in [SciPy {VERSION}](https://github.com/scipy/scipy/tree/v{VERSION}). Each checkbox belongs to a source location. Public checkboxes cover observable behavior. A driver can use several implementations, and many interfaces can share a helper.",
        "",
        "Use `python3 audit.py --definitions _quad` to search by name or path. The [public path table](public.csv) records exact line matches to the API index, including shared registrations and aliases. It does not infer a call graph.",
        "",
        "## Directories",
        "",
    ]
    prev = ""
    for folder, group in sorted(pages.items()):
        top, _, _leaf = folder.partition(".")
        page = "implementation/" + folder + ".md"
        if top != prev:
            if prev:
                guide.append("")
            guide += [
                "### " + code("scipy/" + top if top != "package" else "scipy"),
                "",
            ]
            prev = top
        guide.append("- " + page_link(index, code(folder), page))
        rows = [
            "# " + code(folder),
            "",
            "[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)",
            "",
        ]
        nav = []
        anchor_set = set()
        for path, digest, bodies in group:
            token = path.lower().replace("/", "-").replace(".", "-")
            start = "file-" + token
            if start in anchor_set:
                raise ValueError(path)
            anchor_set.add(start)
            name = PurePosixPath(path).name
            nav.append(f"[{code(path.removeprefix('scipy/'))}](#{start})")
            rows += [
                f'<a id="{start}"></a>',
                "",
                f"## [{code(path)}]({GITHUB + path})",
                "",
            ]
            if not bodies:
                rows += [
                    "File-level declarations or support code. No separate definition is indexed.",
                    "",
                ]
            body_hash = hashlib.sha256()
            for first, last, kind, name in bodies:
                body_hash.update(f"{first},{last},{kind},{name}\n".encode())
                ident = f"{token}-l{first}-{slug(name)}"
                anchor = ident
                num = 1
                while anchor in anchor_set:
                    num += 1
                    anchor = ident + "-" + str(num)
                anchor_set.add(anchor)
                definitions.append((path, first, last, kind, name, page, anchor))
                loc = path + "#L" + str(first)
                for symbol in locations[loc]:
                    reverse.append((symbol, loc, name, kind, page, anchor))
                rows.append(
                    f'- [ ] <a id="{anchor}"></a>[{code(name)}]({GITHUB + loc}) · {code(kind)} · L{first}'
                )
            files.append((path, digest, body_hash.hexdigest(), page, start))
            rows.append("")
        rows[4:4] = [" · ".join(nav[i : i + 6]) + "\n" for i in range(0, len(nav), 6)]
        c.put(page, "\n".join(rows))
    c.csv(
        "implementation/definitions.csv",
        "source line end kind name page anchor",
        definitions,
    )
    c.csv(
        "implementation/files.csv",
        "source sha256 definitions_sha256 page anchor",
        files,
    )
    c.csv("implementation/public.csv", "symbol source name kind page anchor", reverse)
    c.put(
        index,
        "\n".join(
            guide
            + [
                "",
                "## Scope",
                "",
                "The input is the release source distribution under `scipy/`. The file list includes Python, stubs, Cython, C and C++ sources and headers, fixed-form Fortran, interface templates, wrapper signatures and ufunc registrations. It excludes test directories, test harnesses, generated version metadata and external subprojects. Vendors inside the package tree are included.",
                "",
                "Python syntax trees cover nested definitions and lambdas. Cython parsing includes expanded templates. C and C++ syntax trees cover definitions and function-like macros. [Compiler observations](compiled.csv) supplement macro expansions in the sampled builds. The Fortran index uses procedure headers. For generated interfaces a row identifies a declaration or registration site. The end line equals the first line when only the header is known.",
                "",
                "Conditional compilation, generated sources, imported implementations and third-party libraries can introduce additional code at build time. To follow dispatch, combine this index with [native bindings](../native/README.md), [kernel loops](../kernels/README.md) and [source references](../interfaces/references.csv). The [release guide](../release/README.md) describes the inputs and validation.",
            ]
        ),
    )
