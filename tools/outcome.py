#!/usr/bin/env python3
"""Policy CI rule (ta-v1-scope-reset A2): a workflow or app entry with `outcome: code` may only name repos that are
repo-onboarded, i.e. listed by exact name in `write.push.allow` or `write.push.critical` of deploy/broker.yaml.

    outcome.py [--policy deploy/broker.yaml] [workflows/ apps/ ...]      exit 1 and a line per violation

Entry files carry `outcome: code|none` and name repos with `repo: o/n` or `repos: [o/n, ...]` (or a `- o/n` list under `repos:`).
Line-based on purpose (no YAML library in CI); a missing `outcome` means `none`."""
from __future__ import annotations

import pathlib
import re
import sys


def listed(policy: str, key: str) -> set[str]:
    """Exact names under write.push.<key> (flow or block list), lower-cased. Patterns never count."""
    m = re.search(rf"^\s+{key}:\s*(\[[^\]]*\]|\n(?:\s+-[^\n]*\n?)+)", policy, re.M)
    return {x.lower() for x in re.findall(r"[\w.-]+/[\w.-]+", m.group(1))} if m else set()


def repos_of(text: str) -> list[str]:
    out = re.findall(r"^repo:\s*['\"]?([\w.-]+/[\w.-]+)", text, re.M)
    m = re.search(r"^repos:\s*(\[[^\]]*\]|\n(?:[ \t]+-[^\n]*\n?)+)", text, re.M)
    return out + (re.findall(r"[\w.-]+/[\w.-]+", m.group(1)) if m else [])


def check(policy: str, files: dict[str, str]) -> list[str]:
    ok = listed(policy, "allow") | listed(policy, "critical")
    bad = []
    for name, text in sorted(files.items()):
        if re.search(r"^outcome:\s*code\b", text, re.M):
            bad += [f"{name}: outcome code names {r}, which is not repo-onboarded" for r in repos_of(text) if r.lower() not in ok]
    return bad


def main(argv: list[str]) -> int:
    pol = "deploy/broker.yaml"
    if "--policy" in argv:
        i = argv.index("--policy")
        pol = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    files = {str(f): f.read_text() for d in (argv or ["workflows", "apps"]) for f in sorted(pathlib.Path(d).glob("*.y*ml"))}
    bad = check(pathlib.Path(pol).read_text(), files)
    print("\n".join(bad) or f"outcome check ok ({len(files)} entries)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
