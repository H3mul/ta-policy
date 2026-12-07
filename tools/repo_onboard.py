#!/usr/bin/env python3
"""Repo-onboard repos for unattended agent pushes (the Pusher tier), entirely from your own machine.

    repo_onboard.py OWNER/REPO... [--apply] [--pr] [--pusher-app SLUG --reader-app SLUG] [--policy deploy/broker.yaml]
    repo_onboard.py UPSTREAM/REPO --fork [ORG | ORG/NAME] [--apply] [--pr]    (you do not admin the repo: fork it first)

Uses your `gh` login (`gh auth token`; never the environment's token, never sent anywhere but api.github.com).
A repo you do not administer is refused with a hint: `--fork` creates (or adopts) your fork of it with your own token
(default branch only; `--fork ORG` or `--fork ORG/NAME` for an organisation and an optional new name), waits until it
exists, then onboards the fork; the commit message records the upstream. Nothing else is written to the upstream.
Default is a dry run: it reads the repos, prints what it would change and the policy edit it would draft.
`--apply` then, per repo:
  1. writes the rulesets `ta-confinement` and `ta-confinement-tags` (agents: ta/** only; the admin role may bypass),
  2. reads them back and checks the bypass lists (only your token can see them; this is the attestation),
  3. adds the repo to the Pusher and Reader App installations (only a user token may make that call),
and for the repos that passed, on a new branch `repo-onboard/...`, commits one edit to `deploy/broker.yaml`: the repos
under `write.push.allow` (exact names: the broker accepts the bypass lists it cannot read only for a listed repo, so
being listed is the attestation, and the commit message records what was verified). Merging that pull request is the whole approval; `--pr` pushes
the branch and opens it. A repo whose rulesets do not read back as confined gets neither the installs nor the edit.
The ruleset shape mirrors terracotta-general's `ruleset.build` (default profile); change both together.
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable

API = "https://api.github.com"
ROOT = pathlib.Path(__file__).resolve().parent.parent
NS = "ta/**"
ADMIN_ROLE = 5  # GitHub's id for the repository admin role
BRANCH_RULES = {"update", "creation", "deletion", "non_fast_forward"}
TAG_RULES = {"update", "creation", "deletion"}
NAMES = ("ta-confinement", "ta-confinement-tags")

Call = Callable[..., tuple[int, object]]  # (method, path, body=None) -> (status, json)


def rulesets_for(ns: str = NS) -> list[dict]:
    bypass = [{"actor_id": ADMIN_ROLE, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}]
    return [
        {"name": NAMES[0], "target": "branch", "enforcement": "active", "bypass_actors": bypass,
         "conditions": {"ref_name": {"include": ["~ALL"], "exclude": [f"refs/heads/{ns}"]}},
         "rules": [{"type": t} for t in sorted(BRANCH_RULES)]},
        {"name": NAMES[1], "target": "tag", "enforcement": "active", "bypass_actors": bypass,
         "conditions": {"ref_name": {"include": ["~ALL"], "exclude": []}},
         "rules": [{"type": t} for t in sorted(TAG_RULES)]},
    ]


def confined(found: list[dict], ns: str = NS) -> str | None:
    """None if the bot is kept inside the namespace; else why not. Hidden bypass lists count as not confined."""
    for what, target, needed, excluded in (("branches", "branch", BRANCH_RULES, {f"refs/heads/{ns}"}),
                                           ("tags", "tag", TAG_RULES, set())):
        ok = False
        for rs in found:
            ref = (rs.get("conditions") or {}).get("ref_name") or {}
            types = {r.get("type") for r in rs.get("rules") or [] if isinstance(r, dict)}
            actors = rs.get("bypass_actors")
            if (rs.get("enforcement") == "active" and rs.get("target") == target and "~ALL" in (ref.get("include") or [])
                    and set(ref.get("exclude") or []) <= excluded and needed <= types
                    and isinstance(actors, list)
                    and all(a.get("actor_type") == "RepositoryRole" and a.get("actor_id") == ADMIN_ROLE for a in actors)):
                ok = True
        if not ok:
            return f"no active ruleset locks {what} outside {ns} with only the admin role bypassing"
    return None


def add_to_list(text: str, key: str, items: list[str]) -> str | None:
    """`items` appended to `write.push.<key>` by a text edit (comments and layout survive); None if the file's
    shape is not the plain block layout this expects (then write the change by hand)."""
    lines = text.split("\n")
    w = next((i for i, ln in enumerate(lines) if re.match(r"write:\s*(#.*)?$", ln)), None)
    if w is None:
        return None
    p = next((i for i in range(w + 1, len(lines)) if re.match(r"\s+push:\s*(#.*)?$", lines[i])), None)
    if p is None:
        return None
    pad = len(lines[p]) - len(lines[p].lstrip())
    end = p + 1  # one past the last line of the push block
    for i in range(p + 1, len(lines)):
        if lines[i].strip() and not lines[i].lstrip().startswith("#") and len(lines[i]) - len(lines[i].lstrip()) <= pad:
            break
        end = i + 1 if lines[i].strip() else end
    ind = " " * (pad + 2)
    for i in range(p + 1, end):
        m = re.match(rf"{ind}{key}:\s*(.*)$", lines[i])
        if not m:
            continue
        rest = m.group(1).split("#")[0].strip()
        if rest.startswith("["):
            have = [x.strip().strip("'\"") for x in rest.strip("[]").split(",") if x.strip()]
            lines[i] = f"{ind}{key}: [" + ", ".join(f'"{x}"' for x in [*have, *items]) + "]"
            return "\n".join(lines)
        if rest:
            return None
        j = i + 1
        while j < end and re.match(rf"{ind}\s*-\s", lines[j]):
            j += 1
        lines[j:j] = [f"{ind}  - {x}" for x in items]
        return "\n".join(lines)
    lines[end:end] = [f"{ind}{key}:", *(f"{ind}  - {x}" for x in items)]
    return "\n".join(lines)


def app_slugs(text: str) -> dict[str, str]:
    """`apps.<role>.slug` from the policy file's flow or block layout (no YAML library here); {} if absent."""
    out = {}
    for role in ("reader", "pusher"):
        m = (re.search(rf"^\s+{role}:\s*\{{[^}}\n]*\bslug:\s*['\"]?([\w-]+)", text, re.M)
             or re.search(rf"^\s+{role}:\s*\n(?:\s+\w+:.*\n)*?\s+slug:\s*['\"]?([\w-]+)", text, re.M))
        if m:
            out[role] = m.group(1)
    return out


def gh_token(run: Callable[..., object] = subprocess.run) -> str:
    try:
        r = run(["gh", "auth", "token"], capture_output=True, text=True, check=False)
    except OSError:
        return ""
    return (r.stdout or "").strip() if getattr(r, "returncode", 1) == 0 else ""


def http_call(token: str) -> Call:
    def call(method: str, path: str, body: object = None) -> tuple[int, object]:
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(API + path, data=data, method=method, headers={
            "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                raw = r.read()
                return r.status, json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            try:
                return e.code, json.load(e)
            except ValueError:
                return e.code, {}
        except (urllib.error.URLError, OSError):
            return 0, {}

    return call


def fork_target(login: str, upstream: str, dest: str | None) -> tuple[str, str]:
    """(owner, name) of the fork: personal by default, `ORG` or `ORG/NAME` for an organisation, optionally renamed."""
    org, _, name = (dest or "").partition("/")
    return (org or login, name or upstream.split("/")[1])


def make_fork(call: Call, login: str, upstream: str, dest: str | None, apply: bool,
              say: Callable[[str], None] = print, sleep: Callable[[float], None] = time.sleep) -> str | None:
    """The fork's full name (adopted if one of this upstream already exists, created if not), or None with the reason said."""
    s, up = call("GET", f"/repos/{upstream}")
    if s != 200 or not isinstance(up, dict):
        say(f"  FAIL {upstream}: cannot see the upstream ({s})")
        return None
    upstream = up["full_name"].lower()
    owner, name = fork_target(login, upstream, dest)
    full = f"{owner}/{name}".lower()
    s, have = call("GET", f"/repos/{full}")
    if s == 200 and isinstance(have, dict):
        parent = ((have.get("parent") or {}).get("full_name") or "").lower()
        if have.get("fork") and parent == upstream:
            say(f"  adopting your existing fork {full} of {upstream}")
            return full
        say(f"  FAIL {full} exists and is not a fork of {upstream}: pick another name with --fork {owner}/<name>")
        return None
    if not apply:
        say(f"  would fork {upstream} to {full} (default branch only)")
        return full
    body: dict = {"default_branch_only": True}
    if owner.lower() != login.lower():
        body["organization"] = owner
    if name.lower() != upstream.split("/")[1]:
        body["name"] = name
    s, d = call("POST", f"/repos/{upstream}/forks", body)
    if s not in (200, 202):
        say(f"  FAIL forking {upstream} gave {s}: {(d or {}).get('message', 'no message') if isinstance(d, dict) else d}")
        return None
    for _ in range(30):
        if call("GET", f"/repos/{full}")[0] == 200:
            say(f"  forked {upstream} to {full}")
            return full
        sleep(2)
    say(f"  FAIL the fork {full} did not appear within a minute: re-run to adopt it once it exists")
    return None


class Onboard:
    def __init__(self, call: Call, apps: dict[str, str], apply: bool, say: Callable[[str], None] = print):
        self.call, self.apps, self.apply, self.say = call, apps, apply, say
        self._inst: list[dict] | None = None
        self.upstream: dict[str, str] = {}  # fork -> the repo it was forked from
        self.record: dict[str, str] = {}  # repo -> what was verified (goes in the commit message)

    def installations(self) -> list[dict]:
        if self._inst is None:
            s, d = self.call("GET", "/user/installations?per_page=100")
            self._inst = d.get("installations", []) if s == 200 and isinstance(d, dict) else []
        return self._inst

    def one(self, repo: str) -> bool:
        """True if the repo is (or, in a dry run, would be) fit for the policy edit."""
        s, info = self.call("GET", f"/repos/{repo}")
        if s != 200 or not isinstance(info, dict) or not (info.get("permissions") or {}).get("admin"):
            self.say(f"  FAIL {repo}: cannot see it, or your login is not an admin there ({s}). "
                     f"To write to a repo you do not own, fork it: repo_onboard.py {repo} --fork")
            return False
        repo = info["full_name"].lower()
        s, listed = self.call("GET", f"/repos/{repo}/rulesets?per_page=100&includes_parents=false")
        have = {r["name"]: r["id"] for r in listed} if s == 200 and isinstance(listed, list) else {}
        if not self.apply:
            self.say(f"  {repo}: would write rulesets {[n for n in NAMES]} ({'update' if have else 'create'}), "
                     f"install the {', '.join(self.apps)} Apps, and add it to the policy")
            return True
        for body in rulesets_for():
            rid = have.get(body["name"])
            s, _ = self.call("PUT" if rid else "POST", f"/repos/{repo}/rulesets" + (f"/{rid}" if rid else ""), body)
            if s not in (200, 201):
                self.say(f"  FAIL {repo}: writing ruleset {body['name']} gave {s}")
                return False
        s, listed = self.call("GET", f"/repos/{repo}/rulesets?per_page=100&includes_parents=false")
        full = [self.call("GET", f"/repos/{repo}/rulesets/{int(r['id'])}")[1] for r in listed] if s == 200 else []
        if why := confined([f for f in full if isinstance(f, dict)]):
            self.say(f"  FAIL {repo}: rulesets do not read back as confined: {why}")
            return False
        owner = repo.split("/")[0]
        for role, slug in self.apps.items():
            inst = next((i for i in self.installations()
                         if i.get("app_slug") == slug and (i.get("account") or {}).get("login", "").lower() == owner), None)
            if inst is None:
                self.say(f"  FAIL {repo}: the {role} App ({slug}) is not installed on {owner}: install it on GitHub first")
                return False
            if inst.get("repository_selection") == "all":
                continue
            s, _ = self.call("PUT", f"/user/installations/{inst['id']}/repositories/{info['id']}")
            if s not in (200, 204):
                self.say(f"  FAIL {repo}: adding it to the {role} App gave {s}")
                return False
        self.record[repo] = (f"{repo} (id {info['id']}): rulesets {[int(r['id']) for r in full]} read back as confined "
                             f"(ta/** only, admin role the only bypass); {' and '.join(self.apps)} Apps installed"
                             + (f"; fork of {self.upstream[repo]}" if repo in self.upstream else ""))
        self.say(f"  ok   {repo}: rulesets verified, Apps installed")
        return True


def draft(policy: pathlib.Path, repos: list[str], record: dict[str, str] | None = None,
          login: str = "", run: Callable[..., object] = subprocess.run) -> str:
    """Edit the policy on a new branch and commit it; the branch name."""
    text = policy.read_text()
    new = add_to_list(text, "allow", [r for r in repos if r not in text])
    if not new:
        raise SystemExit(f"cannot edit write.push.allow in {policy} safely: add {repos} to it by hand")
    branch = "repo-onboard/" + re.sub(r"[^a-z0-9]+", "-", "-".join(repos).lower())[:40].strip("-")
    cwd = str(policy.parent)
    run(["git", "switch", "-c", branch], cwd=cwd, check=True)
    policy.write_text(new)
    body = "\n".join(f"- {record[r]}" for r in repos if record and r in record)
    msg = (f"policy: onboard {', '.join(repos)} for agent pushes\n\nVerified by tools/repo_onboard.py"
           + (f" as {login}" if login else "") + f" on {time.strftime('%Y-%m-%d %H:%MZ', time.gmtime())}:\n{body}\n"
           "Listing a repo here is the attestation: the broker accepts its hidden bypass lists only because it is named.")
    run(["git", "commit", "-m", msg, "--", str(policy)], cwd=cwd, check=True)
    return branch


def main(argv: list[str], call: Call | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("repos", nargs="+", metavar="OWNER/REPO")
    p.add_argument("--fork", nargs="?", const="", metavar="ORG[/NAME]",
                   help="onboard your fork of the one repo given (created or adopted; org and name optional)")
    p.add_argument("--apply", action="store_true", help="make the changes (default: dry run)")
    p.add_argument("--pr", action="store_true", help="with --apply: push the branch and open the pull request")
    p.add_argument("--policy", type=pathlib.Path, default=ROOT / "deploy" / "broker.yaml")
    p.add_argument("--pusher-app", help="the Pusher App's slug (default: apps.pusher.slug in the policy)")
    p.add_argument("--reader-app", help="the Reader App's slug (default: apps.reader.slug in the policy)")
    a = p.parse_args(argv)
    if bad := [r for r in a.repos if not re.fullmatch(r"[\w.-]+/[\w.-]+", r)]:
        print(f"exact OWNER/REPO names only (no patterns): {bad[0]}", file=sys.stderr)
        return 2
    known = app_slugs(a.policy.read_text()) if a.policy.exists() else {}
    apps = {"Pusher": a.pusher_app or known.get("pusher", ""), "Reader": a.reader_app or known.get("reader", "")}
    if not all(apps.values()):
        print(f"name both Apps: apps.reader.slug and apps.pusher.slug in {a.policy.name}, or --pusher-app and --reader-app",
              file=sys.stderr)
        return 2
    if call is None:
        token = gh_token()
        if not token:
            print("no gh login: run `gh auth login` (a token with the repo scope)", file=sys.stderr)
            return 2
        call = http_call(token)
    s, me = call("GET", "/user")
    if s != 200 or not isinstance(me, dict):
        print(f"gh login rejected by GitHub ({s})", file=sys.stderr)
        return 2
    print(f"{'Applying' if a.apply else 'Dry run'} as {me['login']}:")
    run = Onboard(call, apps, a.apply)
    if a.fork is not None:
        if len(a.repos) != 1:
            print("--fork takes exactly one repo", file=sys.stderr)
            return 2
        up = a.repos[0]
        fk = make_fork(call, me["login"], up, a.fork or None, a.apply)
        if fk is None:
            return 1
        run.upstream[fk] = up.lower()
        if not a.apply:
            print("Re-run with --apply to fork and onboard.")
            return 0
        a.repos = [fk]
    good = [r.lower() for r in a.repos if run.one(r)]
    if not good:
        return 1
    if not a.apply:
        print("Re-run with --apply to make these changes and draft the policy commit.")
        return 0 if len(good) == len(a.repos) else 1
    branch = draft(a.policy, good, run.record, me['login'])
    print(f"Committed on branch {branch}: {', '.join(good)} added to write.push.allow.")
    if a.pr:
        subprocess.run(["git", "push", "-u", "origin", branch], cwd=a.policy.parent, check=True)
        subprocess.run(["gh", "pr", "create", "--fill"], cwd=a.policy.parent, check=True)
    else:
        print(f"Open the pull request: git push -u origin {branch} && gh pr create --fill")
    return 0 if len(good) == len(a.repos) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
