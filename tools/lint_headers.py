#!/usr/bin/env python3
"""Every file of a policy tree starts with the comment that gives editors its schema (yaml-language-server).

    lint_headers.py policy

Every file under `brokers/` must point at `schema/git-broker.schema.json` and every file under `repos/` at `schema/git-repo.schema.json`, by a relative
path that exists (a file's directory depth is free, so the path is checked, not spelled)."""
from __future__ import annotations

import pathlib
import re
import sys

HEADER = re.compile(r"# yaml-language-server: \$schema=(\S+)")


def problems(tree: pathlib.Path) -> list[str]:
    root = tree.resolve().parent
    out = []
    files = [(f, kind) for sub, kind in (("brokers", "git-broker"), ("repos", "git-repo")) for f in sorted((tree / sub).rglob("*.yaml"))]
    for f, kind in files:
        m = HEADER.match(f.read_text().split("\n", 1)[0])
        want = root / "schema" / f"{kind}.schema.json"
        if not m or (f.parent / m.group(1)).resolve() != want:
            out.append(f"{f}: first line is not `# yaml-language-server: $schema=<relative path to schema/{kind}.schema.json>`")
    return out


def main(argv: list[str]) -> int:
    bad = problems(pathlib.Path(argv[0]))
    print("\n".join(bad) or "headers ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
