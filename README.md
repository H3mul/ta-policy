# ta-policy

Reviewed data that decides what the Terracotta Army workspace may do: the broker policy (`deploy/broker.yaml`);
workflows, apps and capability checklists join it later (see `ta-policy-repo`). Network scope is not here: Flux owns the
workspace and fetcher Cilium policies (ta-v1-scope-reset R-D2).

## One-time setup (the repo owner)

1. Create this repo public (branch protection is not available for private repos on the free plan;
   nothing here is secret) and push this content.
2. Settings, Branches, protect `main` (or a ruleset): require a pull request (0 approvals; you cannot approve
   your own), require the status check `check`, and include administrators. Agents (the Pusher) push only `ta/**`;
   the admin-role bypass, if any, is pull-request mode only.
3. Put the GitHub Apps' public identifiers under `github_apps:` in `deploy/broker.yaml` (the client id of the
   Reader and the Pusher; the keys stay in the broker's deployment). Installing a repo on an App is a manual step (GitHub lets no credential we hold do it, A16): onboarding prints the repo names
   and the settings link for it. This repo is never in the push tier.
4. Point Flux at it if it still carries the broker policy ConfigMap.

## Repo onboarding for agent pushes

`deploy/broker.yaml` is the one place that says which repos agents may push to (`write.push.allow`, exact
`owner/repo` names; patterns are refused) and which Apps do it (`github_apps:`). To add a repo, run from a checkout
of this repo, with your own `gh` login (an OAuth token with the `repo` scope):

    python3 tools/repo_onboard.py OWNER/REPO            # dry run: reads, prints what would change
    python3 tools/repo_onboard.py OWNER/REPO --apply    # rulesets, App installs, one commit on repo-onboard/...; add --pr to open it
    python3 tools/repo_onboard.py OWNER/REPO            # public: rulesets + token (standard); private: the git gate + standing read
    python3 tools/repo_onboard.py OWNER/REPO --gate     # the gate for any repo; --standard: rulesets for a private repo
    python3 tools/repo_onboard.py OWNER/REPO --critical # the critical profile (also adds it to the critical set)
    python3 tools/repo_onboard.py OWNER/REPO --fork     # not your repo: fork it, onboard the fork
    python3 tools/repo_onboard.py --all                 # reconcile every listed repo; exit 3 means drift (run it on a schedule)

Re-running on an onboarded repo re-asserts every condition and repairs drift; with no drift it writes nothing.
Run from this checkout the tool onboards ta-policy itself in its own policy-remote mode.

`--apply` writes the rulesets that confine agents to `ta/**`, reads them back (including the bypass lists only your
token can see), tells you which repos to add to the Pusher and Reader installations by hand (no credential can, A16), and commits the
`write.push.allow` entry with a record of what it verified. Merging the PR turns pushes on; being listed is also
what lets the broker accept the bypass lists it cannot read itself. A repo that does not read back as confined
gets neither the installs nor the entry. The CI lint runs the broker's own loader on the file.

## Critical repositories

`hardening/critical.toml` lists the repos whose compromise would let an agent widen its own reach,
and `docs/hardening.md` is the baseline each must meet (protected branch with administrators
included, only members open PRs, read-only workflow token, and so on). `tools/sweep.py` checks it
daily from `.github/workflows/hardening.yml`; drift opens an issue and fails the run so GitHub
notifies you. It only reads: `--fix-commands` prints the commands for you to run.

## Local checks

    python3 -m unittest discover -s tests
    python3 tools/sweep.py --fix-commands      # uses your gh login
