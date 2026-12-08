#!/usr/bin/env python3
"""Repo-onboard repos for unattended agent pushes (the Pusher tier), entirely from your own machine.

    repo_onboard.py OWNER/REPO... [--apply] [--pr] [--critical|--gate] [--demote] [--pusher-app SLUG --reader-app SLUG]
                                  [--policy deploy/broker.yaml]
    repo_onboard.py --all [--apply] [--pr]                         reconcile every repo the policy lists
    repo_onboard.py UPSTREAM/REPO --fork [ORG | ORG/NAME] [--apply] [--pr]   (you do not admin the repo: fork it first)

This is the one onboarding path and it is a reconcile: run it on a new repo to onboard it, on an onboarded repo to
re-assert every condition and repair drift (ta-v1-scope-reset A13, A14). It uses your `gh` login (`gh auth token`; never
the environment's token, never sent anywhere but api.github.com); the broker never sees it and only follows policy.
Default is a dry run: it reads each repo, prints the diff against the desired state of its profile and the policy edit it
would draft. Exit 0: nothing to change. Exit 3: drift (usable on a schedule). Exit 1: a repo could not be onboarded.
`--apply` then writes only the differences, per repo:
  1. the rulesets `ta-confinement` and `ta-confinement-tags` (agents: ta/** only; the admin role may bypass, in
     pull-request mode only), updated when they differ, never deleting a ruleset it does not manage (reported),
  2. reads them back and checks the bypass lists (only your token can see them; this is the attestation),
  3. tells you which repos to add to the Pusher and Reader App installations by hand (a link and the names; no credential we
     hold can change an installation, ta-v1-scope-reset A16) and waits for you, then records the installs as unverified,
and for the repos that passed, on a new branch `repo-onboard/...`, commits the policy edit to `deploy/broker.yaml`: the
repo under `write.push.allow` (exact names: being listed is the attestation, and the commit message records what was
verified). No policy change, no branch. Merging that pull request is the whole approval; `--pr` opens it.

Profiles (chosen by flag and by where the repo is):
  standard     the default; `write.push.allow`.
  --critical   a repo whose compromise widens an agent's reach (D20): admin bypass in pull-request mode is required,
               its CI must be static-only (offending workflows are listed, never edited), the policy remote is
               refused, and the entry is `write.push.critical`. The same PR adds it to the critical set (`critical:` in
               broker.yaml and a `[[repo]]` block in hardening/critical.toml). A repo already critical is refused
               without the flag; going back to standard needs `--demote`.
  --gate       a private repo on a plan without rulesets (ta-git-gate): installs the Apps, lists it under
               `write.push.gate`, writes NO rulesets and says so. A public repo is refused (it takes the standard
               profile, which is stronger); a repo in another list is refused. The controller's git gate then enforces
               ta/** for it; nothing at GitHub does, which is why only private repos without rulesets use it.
  policy       the checkout's own repo (equals TG_POLICY_REPO or its `origin`): no flag. Adds the required
               `agent-paths` check ruleset and the entry `write.push.policy` (D22b); `--critical` is an error there.
A repo you do not administer is refused with a hint: `--fork` creates (or adopts) your fork of it with your own token
(default branch only; `--fork ORG` or `--fork ORG/NAME` for an organisation and an optional new name), waits until it
exists, then onboards the fork; the commit message records the upstream. Nothing else is written to the upstream.
The ruleset shape mirrors terracotta-general's `ruleset.build`; `tests/` check that what is written reads back as
confined by this file's `confined()`, and the policy-lint workflow runs the broker's own check at BROKER_REF.
Standard library only.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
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
MAX_ALL = 20  # like the broker's cap per run

Call = Callable[..., tuple[int, object]]  # (method, path, body=None) -> (status, json)


PATHS_CHECK = "agent-paths"
PATHS_NAME = "ta-agent-paths"
POLICY_PATHS = ["workflows/**", "apps/**", "capabilities/**"]


def rulesets_for(ns: str = NS, profile: str = "standard") -> list[dict]:
    bypass = [{"actor_id": ADMIN_ROLE, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}]
    out = [
        {"name": NAMES[0], "target": "branch", "enforcement": "active", "bypass_actors": bypass,
         "conditions": {"ref_name": {"include": ["~ALL"], "exclude": [f"refs/heads/{ns}"]}},
         "rules": [{"type": t} for t in sorted(BRANCH_RULES)]},
        # GitHub refuses pull-request mode on a tag ruleset (422: there are no PRs for tags), so tags carry `always`
        {"name": NAMES[1], "target": "tag", "enforcement": "active", "bypass_actors": [{**bypass[0], "bypass_mode": "always"}],
         "conditions": {"ref_name": {"include": ["~ALL"], "exclude": []}},
         "rules": [{"type": t} for t in sorted(TAG_RULES)]},
    ]
    if profile == "gate":  # a private repo on a plan without rulesets: the git gate enforces the namespace, GitHub holds nothing
        return []
    if profile == "policy":  # the policy remote: an agent PR is path-checked before a human merges it (D22b)
        out.append({"name": PATHS_NAME, "target": "branch", "enforcement": "active", "bypass_actors": [],
                    "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
                    "rules": [{"type": "required_status_checks", "parameters": {
                        "strict_required_status_checks_policy": False,
                        "required_status_checks": [{"context": PATHS_CHECK}]}}]})
    return out


def managed(profile: str) -> tuple[str, ...]:
    return () if profile == "gate" else (*NAMES, PATHS_NAME) if profile == "policy" else NAMES


def _norm(rs: dict) -> dict:
    """A ruleset reduced to the fields we manage, so a read-back compares with what we would write."""
    ref = (rs.get("conditions") or {}).get("ref_name") or {}
    rules = []
    for r in rs.get("rules") or []:
        if not isinstance(r, dict):
            continue
        if r.get("type") == "required_status_checks":
            ctx = sorted(c.get("context") for c in (r.get("parameters") or {}).get("required_status_checks") or [])
            rules.append(("required_status_checks", tuple(ctx)))
        else:
            rules.append((r.get("type"), ()))
    return {"name": rs.get("name"), "target": rs.get("target"), "enforcement": rs.get("enforcement"),
            "bypass": sorted((a.get("actor_type"), a.get("actor_id"), a.get("bypass_mode")) for a in rs.get("bypass_actors") or []),
            "include": sorted(ref.get("include") or []), "exclude": sorted(ref.get("exclude") or []), "rules": sorted(rules, key=str)}


def ruleset_diff(want: dict, have: dict | None) -> list[str]:
    """What differs between a desired ruleset body and the repo's (None: absent)."""
    if have is None:
        return [f"ruleset {want['name']}: missing"]
    if have.get("bypass_actors") is None:
        return [f"ruleset {want['name']}: bypass list not readable with this login"]
    a, b = _norm(want), _norm(have)
    return [f"ruleset {want['name']}: {k} is {b[k]!r}, want {a[k]!r}" for k in a if a[k] != b[k]]


def confined(found: list[dict], ns: str = NS, profile: str = "standard") -> str | None:
    """None if the bot is kept inside the namespace; else why not. Hidden bypass lists count as not confined.
    Critical and policy repos accept the admin bypass in pull-request mode only; the policy remote also needs the
    `agent-paths` check required on its default branch."""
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
                    and all(a.get("actor_type") == "RepositoryRole" and a.get("actor_id") == ADMIN_ROLE
                            and (profile == "standard" or target == "tag" or a.get("bypass_mode") == "pull_request") for a in actors)):
                ok = True
        if not ok:
            return f"no active ruleset locks {what} outside {ns} with only the admin role bypassing" + (
                " in pull-request mode" if profile != "standard" else "")
    if profile == "policy" and not any(
            rs.get("enforcement") == "active" and rs.get("target") == "branch"
            and "~DEFAULT_BRANCH" in ((rs.get("conditions") or {}).get("ref_name") or {}).get("include", [])
            and (PATHS_CHECK,) in [x[1] for x in _norm(rs)["rules"] if x[0] == "required_status_checks"] for rs in found):
        return f"the `{PATHS_CHECK}` status check is not required on the default branch"
    return None


def _code(ln: str) -> bool:
    return bool(ln.strip()) and not ln.lstrip().startswith("#")


def _ind(ln: str) -> int:
    return len(ln) - len(ln.lstrip())


def _find(lines: list[str], path: tuple[str, ...]) -> tuple[int, int, int] | None:
    """(line, indent, end) of the mapping key at `path` in a plain block-layout YAML file; end is one past its block."""
    lo, hi, parent = 0, len(lines), -1
    hit = None
    for key in path:
        child = next((_ind(lines[i]) for i in range(lo, hi) if _code(lines[i])), None)
        if child is None or child <= parent:
            return None
        hit = next((i for i in range(lo, hi) if _code(lines[i]) and _ind(lines[i]) == child
                    and re.match(rf"{re.escape(key)}:(\s|$)", lines[i].strip())), None)
        if hit is None:
            return None
        end = next((j for j in range(hit + 1, hi) if _code(lines[j]) and _ind(lines[j]) <= child), hi)
        while end > hit + 1 and not _code(lines[end - 1]):
            end -= 1
        lo, hi, parent = hit + 1, end, child
        hit = (hit, child, end)
    return hit


def _clean(x: str) -> str:
    return x.split("#")[0].strip().strip("'\"")


def _items(lines: list[str], loc: tuple[int, int, int]) -> tuple[list[str], int, bool]:
    """(items, one past the list's last line, flow style) of the list at `loc`."""
    i, ind, end = loc
    rest = lines[i].split(":", 1)[1].split("#")[0].strip()
    if rest.startswith("["):
        return [_clean(x) for x in rest.strip("[]").split(",") if x.strip()], i + 1, True
    j, out = i + 1, []
    while j < end and (not _code(lines[j]) or re.match(r"\s*-\s", lines[j])):
        if _code(lines[j]):
            out.append(_clean(lines[j].lstrip()[1:]))
        j += 1
    return out, j, False


def read_list(text: str, path: tuple[str, ...]) -> list[str] | None:
    lines = text.split("\n")
    loc = _find(lines, path)
    return None if loc is None else _items(lines, loc)[0]


def edit_list(text: str, path: tuple[str, ...], add: list[str] = (), remove: list[str] = ()) -> str | None:
    """`add`ed to and `remove`d from the list at `path` by a text edit (comments and layout survive); None if the
    file's shape is not the plain block layout this expects (then make the change by hand)."""
    lines, rm = text.split("\n"), {r.lower() for r in remove}
    loc = _find(lines, path)
    if loc is None:
        if not add:
            return text
        if len(path) == 1:
            end = len(lines)
            while end and not lines[end - 1].strip():
                end -= 1
            lines[end:end] = [f"{path[0]}:", *(f"  - {x}" for x in add)]
            return "\n".join(lines)
        par = _find(lines, path[:-1])
        if par is None:
            return None
        ind = " " * next((_ind(lines[i]) for i in range(par[0] + 1, par[2]) if _code(lines[i])), par[1] + 2)
        lines[par[2]:par[2]] = [f"{ind}{path[-1]}:", *(f"{ind}  - {x}" for x in add)]
        return "\n".join(lines)
    i, ind, _ = loc
    have, stop, flow = _items(lines, loc)
    if lines[i].split(":", 1)[1].split("#")[0].strip() not in ("", ) and not flow:
        return None
    keep = [x for x in have if x.lower() not in rm]
    new = [a for a in add if a.lower() not in {x.lower() for x in keep}]
    pad = " " * ind
    if flow:
        lines[i] = f"{pad}{path[-1]}: [" + ", ".join(f'"{x}"' for x in [*keep, *new]) + "]"
        return "\n".join(lines)
    body = [ln for ln in lines[i + 1:stop] if not (_code(ln) and _clean(ln.lstrip()[1:]).lower() in rm)]
    while body and not body[-1].strip():
        body.pop()
    if not body and not new:
        lines[i:stop] = [f"{pad}{path[-1]}: []"]
    else:
        lines[i + 1:stop] = [*body, *(f"{pad}  - {x}" for x in new)]
    return "\n".join(lines)


def add_to_list(text: str, key: str, items: list[str]) -> str | None:
    """`items` appended to `write.push.<key>`."""
    return edit_list(text, ("write", "push", key), add=items)


def policy_entry(text: str) -> str | None:
    """The repo named by `write.push.policy`, if the policy has one."""
    lines = text.split("\n")
    loc = _find(lines, ("write", "push", "policy"))
    if loc is None:
        return None
    m = next((re.match(r"\s*repo:\s*['\"]?([\w./-]+)", lines[i]) for i in range(loc[0], loc[2])
              if re.match(r"\s*repo:|\s*policy:\s*\{", lines[i])), None)
    flow = re.search(r"repo:\s*['\"]?([\w./-]+)", lines[loc[0]])
    return (m or flow).group(1).lower() if (m or flow) else None


def set_policy_entry(text: str, repo: str, paths: list[str] = POLICY_PATHS) -> str | None:
    lines = text.split("\n")
    if (loc := _find(lines, ("write", "push", "policy"))) is not None:
        del lines[loc[0]:loc[2]]
    push = _find(lines, ("write", "push"))
    if push is None:
        return None
    ind = " " * next((_ind(lines[i]) for i in range(push[0] + 1, push[2]) if _code(lines[i])), push[1] + 2)
    lines[push[2]:push[2]] = [f"{ind}policy:", f"{ind}  repo: {repo}", f"{ind}  paths:", *(f"{ind}    - {x}" for x in paths)]
    return "\n".join(lines)


def remove_policy_entry(text: str) -> str:
    lines = text.split("\n")
    if (loc := _find(lines, ("write", "push", "policy"))) is not None:
        del lines[loc[0]:loc[2]]
    return "\n".join(lines)


def toml_has(text: str, repo: str) -> bool:
    return any(m.group(1).lower() == repo.lower() for m in re.finditer(r'^\s*name\s*=\s*"([^"]+)"', text, re.M))


def toml_add(text: str, repo: str, private: bool) -> str:
    return text.rstrip("\n") + f'\n\n[[repo]]\nname = "{repo}"\nvisibility = "{"private" if private else "public"}"\n'


def placement(text: str, repo: str) -> set[str]:
    """Which policy lists name the repo: any of allow, critical (write.push.critical), policy, set (the `critical:` set)."""
    r, out = repo.lower(), set()
    for tag, path in (("allow", ("write", "push", "allow")), ("critical", ("write", "push", "critical")),
                      ("set", ("critical",)), ("gate", ("write", "push", "gate"))):
        if r in [x.lower() for x in read_list(text, path) or []]:
            out.add(tag)
    if policy_entry(text) == r:
        out.add("policy")
    return out


def app_slugs(text: str) -> dict[str, str]:
    """`apps.<role>.slug` from the policy file's flow or block layout (no YAML library here); {} if absent."""
    out = {}
    for role in ("reader", "pusher"):
        m = (re.search(rf"^\s+{role}:\s*\{{[^}}\n]*\bslug:\s*['\"]?([\w-]+)", text, re.M)
             or re.search(rf"^\s+{role}:\s*\n(?:\s+\w+:.*\n)*?\s+slug:\s*['\"]?([\w-]+)", text, re.M))
        if m:
            out[role] = m.group(1)
    return out


def app_install_ids(text: str) -> dict[str, int]:
    """`github_apps.<role>.installation_id`, keyed like the App names the tool uses (Pusher, Reader); {} if absent."""
    out = {}
    for role in ("reader", "pusher"):
        m = (re.search(rf"^\s+{role}:\s*\{{[^}}\n]*\binstallation_id:\s*(\d+)", text, re.MULTILINE)
             or re.search(rf"^\s+{role}:\s*\n(?:\s+\w+:.*\n)*?\s+installation_id:\s*(\d+)", text, re.MULTILINE))
        if m:
            out[role.title()] = int(m.group(1))
    return out


def manual_steps(manual: dict[str, tuple[int, list[str]]]) -> list[str]:
    """The operator's part of onboarding: GitHub lets no credential we hold change an installation (A16)."""
    if not manual:
        return []
    out = ["", "Manual step: add the repos to the Apps (GitHub allows no API call for this)",
           "  Open https://github.com/settings/installations, Configure, Repository access, add:"]
    for role, (inst, repos) in manual.items():
        out.append(f"    {role} App (installation {inst}, https://github.com/settings/installations/{inst}): {', '.join(repos)}")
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


_SECRET = re.compile(r"secrets\.(?!GITHUB_TOKEN\b)[A-Za-z_]|secrets:\s*inherit")


def static_names(text: str, repo: str) -> list[str]:
    """Workflow files the policy lists as static for `repo` (`write.push.static_workflows`); ponytail: any file name in
    the block counts, whichever repo it sits under, since the broker re-checks per repo at mint."""
    lines = text.split("\n")
    loc = _find(lines, ("write", "push", "static_workflows"))
    return re.findall(r"[\w.-]+\.ya?ml", "\n".join(lines[loc[0]:loc[2]])) if loc else []


def ci_findings(call: Call, repo: str, static: list[str] = ()) -> list[str]:
    """Workflows a critical repo may not have (static-only CI, A11): the broker's own `static_findings` when
    terracotta_general is importable (policy-lint and `uvx --from` the BROKER_REF pin have it), else a coarser check
    for secrets without a `ta/**` ignore. Listed, never edited."""
    s, listing = call("GET", f"/repos/{repo}/contents/.github/workflows")
    out, files = [], {}
    for f in listing if s == 200 and isinstance(listing, list) else []:
        s, d = call("GET", f"/repos/{repo}/contents/.github/workflows/{f.get('name', '')}")
        try:
            text = base64.b64decode(d["content"]).decode() if s == 200 else ""
        except (KeyError, ValueError, TypeError):
            text = ""
        files[f.get("name", "")] = text
    try:
        from terracotta_general import ruleset as broker_ruleset
        return broker_ruleset.static_findings(files, list(static))
    except ImportError:
        pass
    for name, text in files.items():
        f = {"name": name}
        if _SECRET.search(text) and not re.search(r"branches-ignore:[^\n]*ta/\*\*|branches-ignore:\s*\n(?:\s+-.*\n)*?\s+-\s*['\"]?ta/\*\*", text):
            out.append(f"{f.get('name')}: uses a secret and does not ignore ta/** pushes: add `branches-ignore: ['ta/**']` or drop the secret")
    return out


class Onboard:
    def __init__(self, call: Call, apps: dict[str, str], apply: bool, say: Callable[[str], None] = print,
                 install_ids: dict[str, int] | None = None):
        self.call, self.apps, self.apply, self.say = call, apps, apply, say
        self.install_ids = install_ids or {}  # role -> installation id, for a login that cannot list installations
        self._inst: list[dict] | None = None
        self._listed = 0  # HTTP status of the installations listing
        self.manual: dict[str, tuple[int, list[str]]] = {}  # role -> (installation id, repos to add by hand)
        self.upstream: dict[str, str] = {}  # fork -> the repo it was forked from
        self.record: dict[str, str] = {}  # repo -> what was verified (goes in the commit message)
        self.drift: dict[str, list[str]] = {}  # repo -> what differs from the desired state (empty: converged)
        self.private: dict[str, bool] = {}
        self.static: dict[str, list[str]] = {}  # critical repo -> workflows the policy lists as static

    def installations(self) -> list[dict]:
        if self._inst is None:
            s, d = self.call("GET", "/user/installations?per_page=100")
            self._listed = s
            self._inst = d.get("installations", []) if s == 200 and isinstance(d, dict) else []
        return self._inst

    def _covered(self, inst: dict, repo_id: int) -> bool:
        """Is the repo in the installation? Unknown counts as no: adding is idempotent."""
        page = 1
        while page <= 20:
            s, d = self.call("GET", f"/user/installations/{inst['id']}/repositories?per_page=100&page={page}")
            if s != 200 or not isinstance(d, dict):
                return False
            got = d.get("repositories") or []
            if any(r.get("id") == repo_id for r in got):
                return True
            if len(got) < 100:
                return False
            page += 1
        return False

    def one(self, repo: str, profile: str = "standard") -> bool:
        """True if the repo is (or, in a dry run, would be) fit for the policy edit. `self.drift[repo]` says what differs."""
        s, info = self.call("GET", f"/repos/{repo}")
        if s != 200 or not isinstance(info, dict) or not (info.get("permissions") or {}).get("admin"):
            self.say(f"  FAIL {repo}: cannot see it, or your login is not an admin there ({s}). "
                     f"To write to a repo you do not own, fork it: repo_onboard.py {repo} --fork")
            return False
        repo = info["full_name"].lower()
        self.private[repo] = bool(info.get("private"))
        if profile == "gate" and not info.get("private"):
            self.say(f"  FAIL {repo}: it is public. The gate serves private repos only; a public repo takes the standard "
                     "profile (rulesets), which is stronger: run without --gate")
            return False
        if profile == "critical" and (bad := ci_findings(self.call, repo, self.static.get(repo.lower(), []))):
            for b in bad:
                self.say(f"  FAIL {repo}: critical CI must be static-only: {b}")
            return False
        s, listed = self.call("GET", f"/repos/{repo}/rulesets?per_page=100&includes_parents=false")
        listed = listed if s == 200 and isinstance(listed, list) else []
        have = {r["name"]: r["id"] for r in listed}
        full = {n: d for n, i in have.items()
                for st, d in [self.call("GET", f"/repos/{repo}/rulesets/{int(i)}")] if st == 200 and isinstance(d, dict)}
        want = rulesets_for(profile=profile)
        drift = [d for w in want for d in ruleset_diff(w, full.get(w["name"]))]
        if profile == "gate":
            self.say(f"  note {repo}: no rulesets are written: GitHub cannot hold them here, the git gate enforces ta/** "
                     "(write.push.gate). Nothing at GitHub stops a push if the gate is bypassed.")
        if foreign := sorted(set(have) - set(managed(profile))):
            self.say(f"  note {repo}: rulesets not managed here, left alone: {', '.join(foreign)}")
        if profile != "policy" and PATHS_NAME in have:
            self.say(f"  note {repo}: ruleset {PATHS_NAME} is for the policy remote only; left alone")
        owner = repo.split("/")[0]
        todo = []  # (role, installation) to add
        for role, slug in self.apps.items():
            inst = next((i for i in self.installations()
                         if (i.get("app_slug") == slug if slug else i.get("id") == self.install_ids.get(role))
                         and (i.get("account") or {}).get("login", "").lower() == owner), None)
            if inst is None and self._listed != 200:
                # an OAuth login (gh) cannot list installations (HTTP 403: App tokens only), but may still add a repo to one
                if not self.install_ids.get(role):
                    self.say(f"  FAIL {repo}: this login cannot list installations (HTTP {self._listed}); set "
                             f"github_apps.{role.lower()}.installation_id (the number in the App's Configure page URL)")
                    return False
                todo.append((role, {"id": self.install_ids[role]}))
                drift.append(f"{role} App: add the repo by hand (installation {self.install_ids[role]}; this login cannot read installs back)")
                continue
            if inst is None:
                self.say(f"  FAIL {repo}: the {role} App ({slug or self.install_ids.get(role)}) is not installed on {owner}: install it on GitHub first")
                return False
            if inst.get("repository_selection") != "all" and not self._covered(inst, info["id"]):
                todo.append((role, inst))
                drift.append(f"{role} App not installed on the repo")
        self.drift[repo] = drift
        for role, inst in todo:
            self.manual.setdefault(role, (inst["id"], []))[1].append(info.get("full_name") or repo)
        if not self.apply:
            self.say(f"  {repo} [{profile}]: " + ("converged" if not drift else "would change:"))
            for d in drift:
                self.say(f"      {d}")
            return True
        for body in want:
            if not any(d.startswith(f"ruleset {body['name']}:") for d in drift):
                continue
            rid = have.get(body["name"])
            s, _ = self.call("PUT" if rid else "POST", f"/repos/{repo}/rulesets" + (f"/{rid}" if rid else ""), body)
            if s not in (200, 201):
                self.say(f"  FAIL {repo}: writing ruleset {body['name']} gave {s}")
                return False
        s, listed = self.call("GET", f"/repos/{repo}/rulesets?per_page=100&includes_parents=false")
        back = [self.call("GET", f"/repos/{repo}/rulesets/{int(r['id'])}")[1] for r in listed] if s == 200 else []
        back = [f for f in back if isinstance(f, dict)]
        if profile != "gate" and (why := confined(back, profile=profile)):
            self.say(f"  FAIL {repo}: rulesets do not read back as confined: {why}")
            return False
        apps = (f"{' and '.join(self.apps)} Apps installed" if not todo else
                f"App installs NOT verified, to be added by hand: {', '.join(r for r, _ in todo)}")
        ids = [int(r["id"]) for r in back if r.get("name") in managed(profile)]
        self.record[repo] = (f"{repo} (id {info['id']}, gate): private, no rulesets written (the git gate enforces ta/**); "
                             f"{apps}" if profile == "gate" else
                             f"{repo} (id {info['id']}, {profile}): rulesets {ids} read back as confined "
                             f"(ta/** only, admin role the only bypass, pull-request mode); {apps}"
                             + (f"; fork of {self.upstream[repo]}" if repo in self.upstream else ""))
        self.say(f"  ok   {repo} [{profile}]: " + ("already converged" if not drift else "repaired: " + "; ".join(drift)))
        return True


def policy_plan(text: str, repo: str, profile: str, tomltext: str, demote: bool = False) -> tuple[str | None, str | None, list[str]]:
    """(new broker.yaml text, new critical.toml text, what changes) for one repo under its profile. A None text means
    "not editable here: make the change by hand"; the third item says what."""
    r, notes = repo.lower(), []
    new, newtoml = text, tomltext
    where = placement(text, r)
    if profile == "policy":
        if "policy" not in where:
            new = set_policy_entry(new, r)
            notes.append(f"{r} -> write.push.policy {POLICY_PATHS}")
    elif profile == "gate":
        if "gate" not in where:
            new = edit_list(new, ("write", "push", "gate"), add=[r]) if new is not None else None
            notes.append(f"{r} -> write.push.gate")
    elif profile == "critical":
        for tag, path in (("critical", ("write", "push", "critical")), ("set", ("critical",))):
            if tag not in where:
                new = edit_list(new, path, add=[r]) if new is not None else None
                notes.append(f"{r} -> {'.'.join(path)}")
        if "allow" in where:
            new = edit_list(new, ("write", "push", "allow"), remove=[r]) if new is not None else None
            notes.append(f"{r} leaves write.push.allow (a critical repo is listed under critical only)")
        if not toml_has(tomltext, r):
            newtoml = toml_add(tomltext, r, False)  # visibility fixed by the caller
            notes.append(f"{r} -> hardening/critical.toml")
    else:
        if "allow" not in where:
            new = edit_list(new, ("write", "push", "allow"), add=[r]) if new is not None else None
            notes.append(f"{r} -> write.push.allow")
        if demote and "critical" in where:
            new = edit_list(new, ("write", "push", "critical"), remove=[r]) if new is not None else None
            new = edit_list(new, ("critical",), remove=[r]) if new is not None else None
            notes.append(f"{r} demoted: removed from write.push.critical and critical (remove its hardening/critical.toml block by hand)")
    return new, newtoml, notes


def draft(policy: pathlib.Path, plan: dict[str, str], record: dict[str, str] | None = None, login: str = "",
          run: Callable[..., object] = subprocess.run, private: dict[str, bool] | None = None,
          demote: bool = False) -> str | None:
    """Edit the policy (and critical.toml) on a new branch and commit it; the branch name, or None if nothing changes."""
    text, toml = policy.read_text(), ""
    tpath = policy.parent.parent / "hardening" / "critical.toml"
    toml = tpath.read_text() if tpath.exists() else ""
    new, newtoml, notes = text, toml, []
    for repo, profile in plan.items():
        if profile == "critical" and tpath.exists() and not toml_has(newtoml, repo):
            newtoml = toml_add(newtoml, repo, (private or {}).get(repo, False))
        edited, _, n = policy_plan(new, repo, profile, newtoml, demote)
        if edited is None:
            raise SystemExit(f"cannot edit {policy} safely for {repo}: make these changes by hand: " + "; ".join(n or [repo]))
        new, notes = edited, notes + [x for x in n if "hardening/critical.toml" not in x or not tpath.exists()]
    if new == text and newtoml == toml:
        return None
    repos = list(plan)
    branch = "repo-onboard/" + re.sub(r"[^a-z0-9]+", "-", "-".join(repos).lower())[:40].strip("-")
    cwd = str(policy.parent)
    run(["git", "switch", "-c", branch], cwd=cwd, check=True)
    files = [str(policy)]
    policy.write_text(new)
    if newtoml != toml:
        tpath.write_text(newtoml)
        files.append(str(tpath))
    body = "\n".join(f"- {record[r]}" for r in repos if record and r in record)
    msg = (f"policy: onboard {', '.join(repos)} for agent pushes\n\nVerified by tools/repo_onboard.py"
           + (f" as {login}" if login else "") + f" on {time.strftime('%Y-%m-%d %H:%MZ', time.gmtime())}:\n{body}\n"
           + "".join(f"- policy: {n}\n" for n in notes)
           + "Listing a repo here is the attestation: the broker accepts its hidden bypass lists only because it is named.")
    run(["git", "add", *files], cwd=cwd, check=True)
    run(["git", "commit", "-m", msg, "--", *files], cwd=cwd, check=True)
    return branch


def policy_remote(policy: pathlib.Path, env: dict[str, str] | None = None, run: Callable[..., object] = subprocess.run) -> str:
    """The policy remote this checkout is: TG_POLICY_REPO, else the `origin` of the checkout ("" if unknown)."""
    if v := (env if env is not None else os.environ).get("TG_POLICY_REPO", "").strip():
        return v.lower()
    try:
        r = run(["git", "remote", "get-url", "origin"], cwd=str(policy.parent), capture_output=True, text=True, check=False)
    except OSError:
        return ""
    m = re.search(r"github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$", (getattr(r, "stdout", "") or "").strip())
    return m.group(1).lower() if m else ""


def listed(text: str) -> dict[str, str]:
    """repo -> profile for every repo the policy lists (`--all`)."""
    out = {r.lower(): "standard" for r in read_list(text, ("write", "push", "allow")) or []}
    out.update({r.lower(): "critical" for r in read_list(text, ("write", "push", "critical")) or []})
    out.update({r.lower(): "gate" for r in read_list(text, ("write", "push", "gate")) or []})
    if (pr := policy_entry(text)):
        out[pr] = "policy"
    return out


def main(argv: list[str], call: Call | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("repos", nargs="*", metavar="OWNER/REPO")
    p.add_argument("--fork", nargs="?", const="", metavar="ORG[/NAME]",
                   help="onboard your fork of the one repo given (created or adopted; org and name optional)")
    p.add_argument("--critical", action="store_true", help="the critical profile (D20, A11)")
    p.add_argument("--gate", action="store_true",
                   help="a private repo on a plan without rulesets: install the Apps and list it under write.push.gate; "
                        "no rulesets are written, the controller's git gate enforces ta/** (ta-git-gate)")
    p.add_argument("--demote", action="store_true", help="allow a critical repo to go back to the standard profile")
    p.add_argument("--all", action="store_true", help="reconcile every repo the policy lists (at most 20)")
    p.add_argument("--apply", action="store_true", help="make the changes (default: dry run)")
    p.add_argument("--pr", action="store_true", help="with --apply: push the branch and open the pull request")
    p.add_argument("--policy", type=pathlib.Path, default=ROOT / "deploy" / "broker.yaml")
    p.add_argument("--pusher-app", help="the Pusher App's slug (default: apps.pusher.slug, or github_apps, in the policy)")
    p.add_argument("--reader-app", help="the Reader App's slug (default: apps.reader.slug, or github_apps, in the policy)")
    a = p.parse_args(argv)
    text = a.policy.read_text() if a.policy.exists() else ""
    tpath = a.policy.parent.parent / "hardening" / "critical.toml"
    toml = tpath.read_text() if tpath.exists() else ""
    if a.all:
        if a.repos or a.fork is not None or a.critical or a.gate:
            print("--all takes no repos, --fork, --critical or --gate", file=sys.stderr)
            return 2
        a.repos = list(listed(text))
        if not a.repos:
            print(f"{a.policy.name} lists no repos", file=sys.stderr)
            return 2
        if len(a.repos) > MAX_ALL:
            print(f"--all reconciles at most {MAX_ALL} repos per run ({len(a.repos)} listed): name some explicitly", file=sys.stderr)
            return 2
    elif not a.repos:
        p.error("name a repo (OWNER/REPO) or use --all")
    if a.gate and (a.critical or a.demote or a.fork is not None):
        print("--gate takes no --critical, --demote or --fork", file=sys.stderr)
        return 2
    if bad := [r for r in a.repos if not re.fullmatch(r"[\w.-]+/[\w.-]+", r)]:
        print(f"exact OWNER/REPO names only (no patterns): {bad[0]}", file=sys.stderr)
        return 2
    known = app_slugs(text) if text else {}
    apps = {"Pusher": a.pusher_app or known.get("pusher", ""), "Reader": a.reader_app or known.get("reader", "")}
    ids = app_install_ids(text) if text else {}
    if not all(apps[r] or ids.get(r) for r in apps):  # an installation id names the App as well as a slug does
        print(f"name both Apps: github_apps.<reader|pusher>.installation_id (or .slug) in {a.policy.name}, or --pusher-app and --reader-app",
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
    run = Onboard(call, apps, a.apply, install_ids=ids)
    if a.fork is not None:
        if len(a.repos) != 1 or a.critical:
            print("--fork takes exactly one repo and no --critical", file=sys.stderr)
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
    own = policy_remote(a.policy)
    kinds = listed(text)
    crit_set = {r.lower() for r in read_list(text, ("critical",)) or []}
    plan: dict[str, str] = {}
    for r in (x.lower() for x in a.repos):
        if r == own:
            if a.critical:
                print(f"  FAIL {r}: the policy remote is never critical (D20): it has its own mode, run without --critical", file=sys.stderr)
                return 2
            plan[r] = "policy"
        elif a.gate:
            if kinds.get(r) in ("standard", "critical") or r in crit_set or toml_has(toml, r):
                print(f"  FAIL {r}: it is already listed for token pushes (allow or critical): a repo is token-served or gate-served, "
                      "not both. Remove it from that list first", file=sys.stderr)
                return 1
            plan[r] = "gate"
        elif a.critical:
            plan[r] = "critical"
        elif a.all:
            plan[r] = kinds[r]
        elif kinds.get(r) == "gate":
            print(f"  FAIL {r}: it is a gate repo: re-run with --gate to reconcile it", file=sys.stderr)
            return 1
        elif kinds.get(r) == "critical" or r in crit_set or toml_has(toml, r):
            if a.demote:
                plan[r] = "standard"
            else:
                print(f"  FAIL {r}: it is a critical repo: re-run with --critical to reconcile it, or --demote to move it to standard",
                      file=sys.stderr)
                return 1
        else:
            plan[r] = "standard"
    run.static = {r: static_names(text, r) for r in plan}
    good = {r: pf for r, pf in plan.items() if run.one(r, pf)}
    if not good:
        return 1
    drift = [r for r in good if run.drift.get(r)]
    for line in manual_steps(run.manual):
        print(line)
    if a.apply and run.manual and sys.stdin.isatty():
        input("Press Enter when the repos are added (the policy commit comes next; nothing here can verify it): ")
    pending = None
    try:
        pending = draft(a.policy, good, run.record, me["login"], private=run.private, demote=a.demote) if a.apply else None
    except SystemExit as e:
        print(e, file=sys.stderr)
        return 1
    if not a.apply:
        new_text = text
        for r, pf in good.items():
            edited, _, n = policy_plan(new_text, r, pf, toml, a.demote)
            if n:
                drift.append(r)
                print(f"  policy: {'; '.join(n)}")
            new_text = edited or new_text
        failed = len(good) != len(plan)
        if not drift:
            print("Nothing to change.")
        else:
            print("Re-run with --apply to make these changes and draft the policy commit.")
        return 1 if failed else (3 if drift else 0)
    if pending is None:
        print("The policy already lists these repos in the right place: no commit.")
    else:
        print(f"Committed on branch {pending}: {', '.join(good)}.")
        if a.pr:
            subprocess.run(["git", "push", "-u", "origin", pending], cwd=a.policy.parent, check=True)
            subprocess.run(["gh", "pr", "create", "--fill"], cwd=a.policy.parent, check=True)
        else:
            print(f"Open the pull request: git push -u origin {pending} && gh pr create --fill")
    return 0 if len(good) == len(plan) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
