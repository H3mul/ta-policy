#!/usr/bin/env python3
"""`agent-paths` (ta-branch-confined-write D22b, paths per ta-v1-scope-reset A4): a PR from a `ta/**` branch may touch only
the paths `write.push.policy.paths` allows (default workflows/**, apps/**, capabilities/**), never `deploy/broker.yaml`.

    agent_paths.py [--policy deploy/broker.yaml] BASE HEAD        run from the BASE checkout, head fetched as data

Reads `git diff --raw -M BASE HEAD`: a rename counts its source too, symlinks and submodules are denied by type.
Exit 1 and one line per offending path."""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

DEFAULT = ["workflows/**", "apps/**", "capabilities/**"]
NEVER = ("deploy/broker.yaml", ".github/", "tools/", "hardening/")


def allowed_paths(policy: str) -> list[str]:
    m = re.search(r"^\s+paths:\s*(\[[^\]]*\]|\n(?:\s+-[^\n]*\n?)+)", policy, re.M)
    got = re.findall(r"[\w./*-]+", m.group(1)) if m else []
    return [g for g in got if not g.startswith(NEVER)] or DEFAULT  # the floor: broker.yaml, CI and tools can never be listed


def ok(path: str, patterns: list[str]) -> bool:
    return any(path.startswith(p[:-2]) if p.endswith("/**") else path == p for p in patterns)


def violations(raw: str, patterns: list[str]) -> list[str]:
    bad = []
    for line in raw.splitlines():
        meta, _, names = line.partition("\t")
        modes = meta.lstrip(":").split()[:2]
        paths = names.split("\t")
        for p in paths:
            if not ok(p, patterns):
                bad.append(f"{p}: outside the agent-writable paths")
        if {"120000", "160000"} & set(modes):
            bad.append(f"{paths[-1]}: symlinks and submodules are denied")
    return bad


def main(argv: list[str]) -> int:
    pol = "deploy/broker.yaml"
    if argv[:1] == ["--policy"]:
        pol, argv = argv[1], argv[2:]
    raw = subprocess.run(["git", "diff", "--raw", "--no-abbrev", "-M", argv[0], argv[1]], capture_output=True, text=True, check=True).stdout
    bad = violations(raw, allowed_paths(pathlib.Path(pol).read_text()))
    print("\n".join(bad) or "agent-paths ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
