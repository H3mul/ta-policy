#!/usr/bin/env python3
"""Every file of a policy tree starts with the comment that gives editors its schema (yaml-language-server).

    lint_headers.py policy         check
    lint_headers.py --fix policy   rewrite every header to the current ENGINE_REF (run it in the PR that bumps ENGINE_REF)

The schemas live in the engine repo, one per tag, so the header is a URL pinned to the tag in `ENGINE_REF`:
`https://raw.githubusercontent.com/H3mul/terracotta-army/<ENGINE_REF>/schema/<kind>.schema.json`. A floating ref would let the editor judge
a file by a different engine than CI. Files under `brokers/` use `git-broker`, `repos/` use `git-repo`, `workspace-tools/` use `workspace-tool`."""
from __future__ import annotations

import pathlib
import re
import sys

ENGINE = "H3mul/terracotta-army"
HEADER = re.compile(r"# yaml-language-server: \$schema=(\S+)")
KINDS = (("brokers", "git-broker"), ("repos", "git-repo"), ("workspace-tools", "workspace-tool"))


def url(ref: str, kind: str) -> str:
    return f"https://raw.githubusercontent.com/{ENGINE}/{ref}/schema/{kind}.schema.json"


def header(ref: str, kind: str) -> str:
    return f"# yaml-language-server: $schema={url(ref, kind)}\n"


def engine_ref(tree: pathlib.Path) -> str:
    return (tree.resolve().parent / "ENGINE_REF").read_text().strip()


def problems(tree: pathlib.Path, fix: bool = False) -> list[str]:
    ref = engine_ref(tree)
    out = []
    for sub, kind in KINDS:
        for f in sorted((tree / sub).rglob("*.yaml")):
            text = f.read_text()
            m = HEADER.match(text.split("\n", 1)[0])
            if m and m.group(1) == url(ref, kind):
                continue
            if fix:
                body = text.split("\n", 1)[1] if m else text
                f.write_text(header(ref, kind) + body)
            else:
                out.append(f"{f}: first line is not `# yaml-language-server: $schema={url(ref, kind)}` (ENGINE_REF is {ref}; `tools/lint_headers.py --fix policy` rewrites it)")
    return out


def main(argv: list[str]) -> int:
    fix = argv[:1] == ["--fix"]
    bad = problems(pathlib.Path(argv[-1]), fix)
    print("\n".join(bad) or ("headers rewritten" if fix else "headers ok"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
