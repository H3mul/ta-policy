# ta-policy

Reviewed data that decides what the Terracotta Army workspace may do: the policy tree under `policy/` (the root
`broker.yaml` and one file per repo under `repos/<owner>/<repo>.yaml`); workflows, apps and capability checklists join it
later (see `ta-policy-repo`). Network scope is not here: Flux owns the workspace and fetcher Cilium policies
(ta-v1-scope-reset R-D2).

The broker and the gate do not read this repo's files: a merge to `main` that changes `policy/` makes the `release`
workflow publish a release (`<UTC date>.<run number>`), and they poll `latest`, verify it and apply it within about a
minute (`TG_POLICY_REPO`; `TG_POLICY_PIN` holds a version). A release that does not verify is refused and the last good
one keeps serving.

## Layout

    policy/broker.yaml                  root: GitHub Apps, read rules, deny patterns, push and gate defaults, limits, notify
    policy/repos/<owner>/<repo>.yaml    one repo: `tier` is gate, standard, critical or policy (the path is the identity, lowercase)
    schema/*.json                       generated from the engine's models (`terracotta-general policy schema schema`)
    docs/policy/                        the generated key reference: every key, its meaning and its default
    ENGINE_REF                          the terracotta-army tag or commit whose loader and models judge this repo

Every key and its behaviour is in [docs/policy/root.md](docs/policy/root.md) and [docs/policy/repo.md](docs/policy/repo.md);
there is no second list to keep in step. Editors: point yaml-language-server at the schema; each file already starts with
the comment that does it (`# yaml-language-server: $schema=...`).

To add a repo by hand, create `policy/repos/<owner>/<repo>.yaml` (lower case) with `schema: 1` and a `tier`, and run
`terracotta-general policy validate policy`. Prefer `tools/repo_onboard.py`, which also checks the repo at GitHub.

Regenerate after an engine change: `terracotta-general policy schema schema && tools/gen_docs.sh` (CI diffs both).

## One-time setup (the repo owner)

1. Create this repo public (branch protection is not available for private repos on the free plan;
   nothing here is secret) and push this content.
2. Settings, Branches, protect `main` (or a ruleset): require a pull request (0 approvals; you cannot approve
   your own), require the status check `check`, and include administrators. Agents (the Pusher) push only `ta/**`;
   the admin-role bypass, if any, is pull-request mode only.
3. Put the GitHub Apps' public identifiers under `github_apps:` in `policy/broker.yaml` (the client id of the
   Reader and the Pusher; the keys stay in the broker's deployment). Installing a repo on an App is a manual step (GitHub lets no credential we hold do it, A16): onboarding prints the repo names
   and the settings link for it. This repo is never in the push tier.
4. Settings, Releases: turn on immutable releases. Confirm no tag ruleset blocks the Actions bot from creating a release tag.
5. Flux gives the broker and the gate `TG_POLICY_SOURCE=release` and `TG_POLICY_REPO=<owner>/ta-policy`; there is no ConfigMap.

## Repo onboarding for agent pushes

A repo's file in `policy/repos/` says how agents may push to it (`tier: gate` or `standard`) and, for a private repo,
that it is readable at all times (`standing: true`). To add a repo, run from a checkout of this repo, with your own `gh`
login (an OAuth token with the `repo` scope), in an environment with the pinned engine (`pip install` from `ENGINE_REF`):

    python3 tools/repo_onboard.py OWNER/REPO            # dry run: reads, prints what would change
    python3 tools/repo_onboard.py OWNER/REPO --apply    # rulesets, a repo file, one commit on repo-onboard/...; add --pr to open it
    python3 tools/repo_onboard.py OWNER/REPO            # public: rulesets + token (standard); private: the git gate + standing read
    python3 tools/repo_onboard.py OWNER/REPO --gate     # the gate for any repo; --standard: rulesets for a private repo
    python3 tools/repo_onboard.py OWNER/REPO --critical # the critical profile (`tier: critical`, with a `hardening` block)
    python3 tools/repo_onboard.py OWNER/REPO --fork     # not your repo: fork it, onboard the fork
    python3 tools/repo_onboard.py --all                 # reconcile every repo with a file; exit 3 means drift (run it on a schedule)

Re-running on an onboarded repo re-asserts every condition and repairs drift; with no drift it writes nothing.
Run from this checkout the tool onboards ta-policy itself in its own policy-remote mode (`tier: policy`).

`--apply` writes the rulesets that confine agents to `ta/**` (not for the gate tier), reads them back (including the
bypass lists only your token can see), tells you which repos to add to the Pusher and Reader installations by hand (no
credential can, A16), and commits the repo's file with a record of what it verified. Merging the PR turns pushes on;
having the file is also what lets the broker accept the bypass lists it cannot read itself. A repo that does not read
back as confined gets neither the installs nor the file. CI runs the broker's own loader on the tree.

## Critical repositories

The repos with `tier: critical` are the ones whose compromise would let an agent widen its own reach; each file's
`hardening` block says what varies for it, and `docs/hardening.md` is the baseline each must meet (protected branch with administrators
included, only members open PRs, read-only workflow token, and so on). `tools/sweep.py` checks it
daily from `.github/workflows/hardening.yml`; drift opens an issue and fails the run so GitHub
notifies you. It only reads: `--fix-commands` prints the commands for you to run.

## Local checks

    python -m unittest discover -s tests       # in an environment with the pinned engine installed
    python tools/sweep.py --fix-commands       # uses your gh login
