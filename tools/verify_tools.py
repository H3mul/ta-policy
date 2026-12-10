#!/usr/bin/env python3
"""Prove every approved workspace tool resolves: install each `WorkspaceTool` pin once with mise, as the workspace would.

    verify_tools.py policy

A pin whose version does not exist, whose asset does not match its `sha256`, or whose backend cannot fetch it fails here, in the pull
request that adds it, not on a workspace later. Installs run without npm lifecycle scripts and without pipx source builds, like
`ws tool sync`. No approved tools: nothing to do. Needs `mise` on PATH (the workflow installs the pinned release)."""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import tempfile
from collections.abc import Callable

from terracotta_general.policy_tree import PolicySet
from terracotta_general.policy_tree.tools import mise_toml

Run = Callable[..., subprocess.CompletedProcess]
INSTALL_ENV = {"NPM_CONFIG_IGNORE_SCRIPTS": "true", "PIP_ONLY_BINARY": ":all:"}


def verify(tree: pathlib.Path, run: Run = subprocess.run) -> int:
    tools = PolicySet.load(tree).workspace_tools()
    if not tools:
        print("no approved workspace tools")
        return 0
    with tempfile.TemporaryDirectory() as d:
        conf = pathlib.Path(d) / "config" / "conf.d"
        conf.mkdir(parents=True)
        (conf / "policy-workspace-tools.toml").write_text(mise_toml(tools))
        env = {**os.environ, **INSTALL_ENV, "MISE_CONFIG_DIR": str(conf.parent), "MISE_DATA_DIR": str(pathlib.Path(d) / "data"),
               "MISE_CACHE_DIR": str(pathlib.Path(d) / "cache"), "MISE_STATE_DIR": str(pathlib.Path(d) / "state"), "MISE_YES": "1"}
        bad = 0
        for t in tools:  # one at a time so the failure names the tool
            r = run(["mise", "install", t["spec"]], env=env, capture_output=True, text=True, check=False)
            print(f"{'ok  ' if r.returncode == 0 else 'FAIL'} {t['spec']}@{t['version']} ({t['name']})")
            if r.returncode:
                print((r.stderr or r.stdout).strip()[-600:])
                bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(verify(pathlib.Path(sys.argv[1])))
