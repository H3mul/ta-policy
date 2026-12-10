# ta-policy

Reviewed data that decides what the Terracotta Army workspace may do: the policy tree under `policy/` (the git broker's
`brokers/git.yaml` and one `GitRepo` document per member under `repos/`); workflows, apps and capability checklists join it
later (see `ta-policy-repo`). Network scope is not here: Flux owns the workspace and fetcher Cilium policies
(ta-v1-scope-reset R-D2).

The broker and the gate do not read this repo's files: a merge to `main` that changes `policy/` makes the `release`
workflow publish a release (`<UTC date>.<run number>`), and they poll `latest`, verify it and apply it within about a
minute (`TG_POLICY_REPO`; `TG_POLICY_PIN` holds a version). A release that does not verify is refused and the last good
one keeps serving.

## Layout

    policy/brokers/git.yaml   the `GitBroker` document: the `grants` and `notify` defaults every member starts from. No repo names.
    policy/repos/*.yaml       `GitRepo` documents: any file name, one or more per file; `metadata.name` is the handle, `repo` the remote
    policy/workspace-tools/*.yaml  `WorkspaceTool` documents: one extra tool the workspace may install (exact pin, checksums for the github backend).
                              Agents file these with `ws tool request`; merging the PR approves the tool. The CI installs each pin once.
    ENGINE_REF                the terracotta-army tag or commit whose loader, models, schemas and key reference judge this repo

Every file is a typed document: `schema: 1`, `kind` (the resource type) and `metadata.name` (its unique identifier).
Membership is a `GitRepo` document: a repo with no document is denied everything, and a document with no `grants` inherits the
`GitBroker` defaults. A document overrides them key by key (lists replace); `metadata.labels` select, `metadata.annotations`
are notes nothing may decide on. Every key and its behaviour is in the key reference of the engine release in `ENGINE_REF`
(`https://github.com/H3mul/terracotta-army/blob/<ENGINE_REF>/docs/policy/git-repo.md` and `git-broker.md`); the schemas are `schema/*.json` at the same tag.
Editors: each file starts with the comment that points yaml-language-server at its schema there (`# yaml-language-server: $schema=https://raw.githubusercontent.com/...`);
it needs the network, or the editor's cache.

To add a repo by hand, create `policy/repos/<name>.yaml` with `schema: 1`, `kind: GitRepo`, `metadata.name` and
`repo: github.com/<owner>/<name>` (lower case), and run `terracotta-general policy validate policy`. Or use
`tools/repo_onboard.py` (below).

After bumping `ENGINE_REF`, run `tools/lint_headers.py --fix policy` in the same PR to move every schema comment to the new tag (CI checks it).

## One-time setup (the repo owner)

1. Create this repo public (branch protection is not available for private repos on the free plan;
   nothing here is secret) and push this content.
2. Settings, Branches, protect `main` (or a ruleset): require a pull request (0 approvals; you cannot approve
   your own), require the status check `check`, and include administrators. Agents (the Pusher) push only `ta/**`;
   the admin-role bypass, if any, is pull-request mode only. Agents reach this repo through the git gate like any member.
3. The GitHub Apps' client ids and keys live in the broker's and the gate's deployment (`TG_GITHUB_APP_*_CLIENT_ID` and the PEM files in the Flux secret); policy never names an App. Installing a repo on an App is a manual step (GitHub lets no credential we hold do it, A16): onboarding prints the repo names
   and the settings link for it.
4. Settings, Releases: turn on immutable releases. Confirm no tag ruleset blocks the Actions bot from creating a release tag.
5. Flux gives the broker and the gate `TG_POLICY_SOURCE=release` and `TG_POLICY_REPO=<owner>/ta-policy`; there is no ConfigMap.

## Repo onboarding

The git gate is the only write route: a member repo takes agent pushes to `ta/**` branches (the `GitBroker` default) and a human
merges the pull request. To add a repo, run from a checkout of this repo, with your own `gh` login and the pinned engine
(`pip install` from `ENGINE_REF`):

    python3 tools/repo_onboard.py OWNER/REPO            # dry run: prints the GitRepo document it would write
    python3 tools/repo_onboard.py OWNER/REPO --apply    # writes policy/repos/<name>.yaml, validates the tree, commits on repo-onboard/...
    python3 tools/repo_onboard.py OWNER/REPO --apply --pr   # also pushes the branch and opens the pull request

Merging that pull request is the whole approval. Adding the repo to the Reader and Pusher App installations is a manual step
(GitHub lets no credential we hold do it); the tool prints where. It writes and checks no GitHub rulesets: protecting a repo's
`main` (required reviews, status checks) is the repo owner's choice and the broker never reads it. CI runs the broker's own
loader on the tree.

## Local checks

    python -m unittest discover -s tests       # in an environment with the pinned engine installed
