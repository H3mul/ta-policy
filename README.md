# ta-policy

Reviewed data that decides what the Terracotta Army workspace may do. Today it holds one thing, the
**workspace egress allowlist**; profiles, routes and workflows join it later (see `ta-policy-repo`).

## Egress

The workspace pod can only reach the hosts in `egress/workspace.toml` (plus DNS and the broker).
Flux applies `generated/workspace-egress.yaml`, a Cilium policy rendered from that file by
`tools/egress.py render`; CI fails if the two disagree.

When the agent meets a blocked host, `ws egress request HOST --reason "why"` validates the host, and because agents have no write access to this repo
(D22), tells the agent to hand the host and reason to you. You add it yourself:

    python3 tools/egress.py add HOST --reason "why"    # edits egress/workspace.toml and renders the policy
    git switch -c egress/HOST && git commit -am "egress: HOST" && gh pr create --fill

CI runs the base branch's tools on the PR files, comments a permission diff (wildcards, plain HTTP and domains
anyone can publish to are flagged), and the `approve` job waits for you to press **Review deployments** on
the `egress-approval` environment. Merge after that; Flux picks it up within minutes.

## One-time setup (the repo owner)

1. Create this repo public (branch protection is not available for private repos on the free plan;
   nothing here is secret) and push this content.
2. Settings, Environments, new `egress-approval`: required reviewers = you; leave **Prevent
   self-review** off (you are both author and reviewer).
3. Settings, Branches, protect `main`: require a pull request (0 approvals; you cannot approve
   your own), require the status checks `check` and `approve`, and include administrators, so nothing
   reaches `main` without the checks and your approval.
4. Put the GitHub Apps' public identifiers under `apps:` in `deploy/broker.yaml` (client id and slug for the
   Reader and the Pusher; the keys stay in the broker's deployment). This repo is never in the push tier.
5. Point Flux at it (`cluster/terracotta-army-egress` in the homelab repo).

## Repo onboarding for agent pushes

`deploy/broker.yaml` is the one place that says which repos agents may push to (`write.push.allow`, exact
`owner/repo` names; patterns are refused) and which Apps do it (`apps:`). To add a repo, run from a checkout
of this repo, with your own `gh` login (an OAuth token with the `repo` scope):

    python3 tools/repo_onboard.py OWNER/REPO            # dry run: reads, prints what would change
    python3 tools/repo_onboard.py OWNER/REPO --apply    # rulesets, App installs, one commit on repo-onboard/...; add --pr to open it

`--apply` writes the rulesets that confine agents to `ta/**`, reads them back (including the bypass lists only your
token can see), adds the repo to the Pusher and Reader installations (only a user token may), and commits the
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
    python3 tools/egress.py check
    python3 tools/egress.py add crates.io --reason "Rust crates"
    python3 tools/sweep.py --fix-commands      # uses your gh login
