#!/usr/bin/env python3
"""Every file of a policy tree starts with the comment that gives editors its schema (yaml-language-server).

    lint_headers.py policy

The two headers are the engine's own (`policy_tree.migrate`), so a file written by `repo_onboard.py` or `policy migrate` passes."""
from __future__ import annotations

import pathlib
import sys

from terracotta_general.policy_tree.migrate import REPO_HEADER, ROOT_HEADER


def problems(tree: pathlib.Path) -> list[str]:
    out = [f"{tree / 'broker.yaml'}: does not start with {ROOT_HEADER.strip()!r}"] if not (tree / "broker.yaml").read_text().startswith(ROOT_HEADER) else []
    out += [f"{f}: does not start with {REPO_HEADER.strip()!r}" for f in sorted((tree / "repos").glob("*/*.yaml")) if not f.read_text().startswith(REPO_HEADER)]
    return out


def main(argv: list[str]) -> int:
    bad = problems(pathlib.Path(argv[0]))
    print("\n".join(bad) or "headers ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
