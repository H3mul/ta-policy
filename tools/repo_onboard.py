#!/usr/bin/env python3
"""Add repos to the policy: one `GitRepo` document per repo under policy/repos/, checked against the engine's model.

    repo_onboard.py OWNER/REPO... [--name NAME] [--apply] [--pr]

Membership is the whole approval: a repo with no document is denied, and a bare document inherits the GitBroker's defaults
(agents push `ta/**` branches through the git gate; a human merges the PR). The tool writes no GitHub rulesets and checks
none: what protects a repo's `main` is its owner's choice, and the broker never reads it. It uses your own `gh` login only to
confirm the repo exists and to record what it saw as annotations (`onboard.ta/*`); nothing else is sent anywhere.

Default is a dry run: it prints the file it would write. `--apply` writes it, validates the whole tree with the broker's own
loader, and commits on a branch `repo-onboard/...`; `--pr` also pushes and opens the pull request. The file is named after the
repo (`--name` picks another handle for one repo); a repo already in the tree is left alone.

Needs the engine package (`terracotta-general` at ENGINE_REF) and `gh`.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import importlib.util
import sys
import time
from collections.abc import Callable

import yaml

from terracotta_general.policy_tree import GitRepo, TreeError, load_tree

ROOT = pathlib.Path(__file__).resolve().parent.parent


def header() -> str:
    """The schema comment of a new document: the engine's schema at the tag in ENGINE_REF (tools/lint_headers.py checks it)."""
    spec = importlib.util.spec_from_file_location("lint_headers", ROOT / "tools" / "lint_headers.py")
    lint = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lint)
    return lint.header((ROOT / "ENGINE_REF").read_text().strip(), "git-repo")


SLUG = re.compile(r"^[\w.-]+/[\w.-]+$")

Run = Callable[..., subprocess.CompletedProcess]


def lookup(repo: str, run: Run = subprocess.run) -> dict | None:
    """The repo as GitHub shows it to your login (`full_name`, `private`), or None."""
    try:
        r = run(["gh", "api", f"repos/{repo}"], capture_output=True, text=True, check=False)
    except OSError:
        return None
    try:
        return json.loads(r.stdout) if r.returncode == 0 else None
    except ValueError:
        return None


def render(remote: str, name: str, private: bool, today: str) -> str:
    doc = GitRepo.model_validate({
        "schema": 1, "kind": "GitRepo", "repo": remote,
        "metadata": {"name": name, "annotations": {"onboard.ta/verified-at": today, "onboard.ta/visibility": "private" if private else "public"}}})
    return header() + yaml.safe_dump(doc.model_dump(mode="json", by_alias=True, exclude_unset=True), sort_keys=False)


def main(argv: list[str], run: Run = subprocess.run, policy: pathlib.Path = ROOT / "policy") -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("repos", nargs="+", metavar="OWNER/REPO")
    p.add_argument("--name", help="the document's name (default: the repo's name); one repo only")
    p.add_argument("--apply", action="store_true", help="write the files and commit them on a branch")
    p.add_argument("--pr", action="store_true", help="with --apply: push the branch and open the pull request")
    a = p.parse_args(argv)
    if a.name and len(a.repos) != 1:
        print("--name takes exactly one repo", file=sys.stderr)
        return 1
    members = load_tree(policy).repos
    names = {f.stem: f for f in (policy / "repos").rglob("*.yaml")}
    today, files, bad = time.strftime("%Y-%m-%d", time.gmtime()), {}, False
    for slug in a.repos:
        if not SLUG.match(slug):
            print(f"FAIL {slug}: not OWNER/REPO", file=sys.stderr)
            bad = True
            continue
        key = slug.lower()
        if key in members:
            print(f"{key}: already a member")
            continue
        info = lookup(key, run)
        if info is None:
            print(f"FAIL {key}: not found at GitHub with your gh login (run `gh auth login`, check the name)", file=sys.stderr)
            bad = True
            continue
        name = a.name or key.split("/")[1]
        if name in names:
            print(f"FAIL {key}: policy/repos/{name}.yaml already exists for another repo; pick another handle with --name", file=sys.stderr)
            bad = True
            continue
        files[policy / "repos" / f"{name}.yaml"] = render(f"github.com/{key}", name, bool(info.get("private")), today)
    if bad:
        return 1
    if not files:
        return 0
    for f, text in files.items():
        print(f"--- {f.relative_to(policy.parent)}\n{text}")
    if not a.apply:
        print("Dry run: add --apply to write and commit.")
        return 0
    for f, text in files.items():
        f.write_text(text)
    try:
        load_tree(policy)
    except TreeError as e:
        for f in files:
            f.unlink()
        print(f"the tree does not load with these files (nothing written):\n{e}", file=sys.stderr)
        return 1
    cwd = str(policy.parent)
    branch = "repo-onboard/" + re.sub(r"[^a-z0-9]+", "-", "-".join(f.stem for f in files)).strip("-")[:40]
    exists = run(["git", "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}"], cwd=cwd, capture_output=True, check=False).returncode == 0
    run(["git", "switch", branch] if exists else ["git", "switch", "-c", branch], cwd=cwd, check=True)
    run(["git", "add", *map(str, files)], cwd=cwd, check=True)
    run(["git", "commit", "-m", f"policy: add {', '.join(f.stem for f in files)} as member repos\n\nWritten by tools/repo_onboard.py {today}; each document inherits the GitBroker's defaults."], cwd=cwd, check=True)
    print(f"Committed on {branch}.")
    print("Manual step: add the repos to the Reader and Pusher Apps (GitHub lets no credential we hold do it):")
    print("  https://github.com/settings/installations, Configure, Repository access: " + ", ".join(a.repos))
    if a.pr:
        run(["git", "push", "-u", "origin", branch], cwd=cwd, check=True)
        run(["gh", "pr", "create", "--fill"], cwd=cwd, check=True)
    else:
        print(f"Open the pull request: git push -u origin {branch} && gh pr create --fill")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
