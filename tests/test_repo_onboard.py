import importlib.util
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("repo_onboard", HERE / "tools" / "repo_onboard.py")
onboard = importlib.util.module_from_spec(spec)
sys.modules["repo_onboard"] = onboard
spec.loader.exec_module(onboard)



class Fake:
    """GitHub as far as onboarding sees it."""

    def __init__(self, admin=True, selection="selected", hide_bypass=False, private=False, no_rulesets=False):
        self.no_rulesets = no_rulesets  # a private repo on a plan without rulesets: GitHub answers 403
        self.admin, self.selection, self.hide, self.calls, self.rulesets = admin, selection, hide_bypass, [], []
        self.private = private

    def __call__(self, method, path, body=None):
        self.calls.append((method, path))
        if path == "/user":
            return 200, {"login": "h3mul"}
        if path.lower() == "/repos/h3mul/x":
            return 200, {"id": 7, "full_name": "H3mul/x", "private": self.private, "permissions": {"admin": self.admin}}
        if self.no_rulesets and "/rulesets" in path:
            return 403, {"message": "Upgrade to GitHub Pro or make this repository public to enable this feature."}
        if path.endswith("/rulesets?per_page=100&includes_parents=false"):
            return 200, [{"id": r["id"], "name": r["name"]} for r in self.rulesets]
        if method in ("POST", "PUT") and "/rulesets" in path:
            self.rulesets = [r for r in self.rulesets if r["name"] != body["name"]] + [{**body, "id": max([r["id"] for r in self.rulesets] + [0]) + 1}]
            return 201, {}
        if "/rulesets/" in path:
            r = next(r for r in self.rulesets if r["id"] == int(path.rsplit("/", 1)[1]))
            return 200, {k: v for k, v in r.items() if not (self.hide and k == "bypass_actors")}
        return 404, {}


POLICY = """read:
  implied: true
write:
  # note
  deny: ["h3mul/ta-policy"]
  push:
    ci_read: true
limits:
  mints_per_day: 60
"""


class Forks(unittest.TestCase):
    """GitHub for the fork flow: upstream owner/up, the caller `h3mul`."""

    def gh(self, existing=None, post=(202, {}), appears=True):
        calls = []

        def call(method, path, body=None):
            calls.append((method, path, body))
            if path == "/repos/own/up":
                return 200, {"full_name": "own/up"}
            if method == "POST":
                return post
            if path in (existing or {}):
                return 200, existing[path]
            if appears and any(c[0] == "POST" for c in calls) and path.startswith("/repos/") and "/rulesets" not in path:
                return 200, {"full_name": path[7:]}
            return 404, {}

        call.calls = calls
        return call

    def go(self, call, dest=None, apply=True):
        out = []
        r = onboard.make_fork(call, "h3mul", "own/up", dest, apply, out.append, lambda s: None)
        return r, out

    def writes(self, call):
        return [c for c in call.calls if c[0] != "GET"]

    def test_personal_fork(self):
        c = self.gh()
        self.assertEqual(self.go(c)[0], "h3mul/up")
        self.assertEqual(self.writes(c), [("POST", "/repos/own/up/forks", {"default_branch_only": True})])

    def test_org_fork(self):
        c = self.gh()
        self.assertEqual(self.go(c, "acme")[0], "acme/up")
        self.assertEqual(self.writes(c)[0][2], {"default_branch_only": True, "organization": "acme"})

    def test_renamed_org_fork(self):
        c = self.gh()
        self.assertEqual(self.go(c, "acme/up2")[0], "acme/up2")
        self.assertEqual(self.writes(c)[0][2], {"default_branch_only": True, "organization": "acme", "name": "up2"})

    def test_existing_fork_adopted_without_writes(self):
        c = self.gh({"/repos/h3mul/up": {"fork": True, "parent": {"full_name": "own/up"}}})
        self.assertEqual(self.go(c)[0], "h3mul/up")
        self.assertEqual(self.writes(c), [])

    def test_name_collision_rejected(self):
        c = self.gh({"/repos/h3mul/up": {"fork": False}})
        r, out = self.go(c)
        self.assertIsNone(r)
        self.assertIn("not a fork", out[0])
        self.assertEqual(self.writes(c), [])

    def test_fork_of_another_upstream_is_a_collision(self):
        c = self.gh({"/repos/h3mul/up": {"fork": True, "parent": {"full_name": "other/up"}}})
        self.assertIsNone(self.go(c)[0])

    def test_refused_fork_surfaces_the_error(self):
        c = self.gh(post=(403, {"message": "forking is disabled"}))
        r, out = self.go(c)
        self.assertIsNone(r)
        self.assertIn("forking is disabled", out[0])
        self.assertEqual(len(self.writes(c)), 1)

    def test_dry_run_names_the_fork_and_writes_nothing(self):
        c = self.gh()
        r, out = self.go(c, apply=False)
        self.assertEqual(r, "h3mul/up")
        self.assertIn("would fork own/up to h3mul/up", out[0])
        self.assertEqual(self.writes(c), [])

    def test_fork_that_never_appears_fails(self):
        self.assertIsNone(self.go(self.gh(appears=False))[0])

    def test_not_admin_hint_and_no_writes(self):
        f = Fake(admin=False)
        out = []
        self.assertFalse(onboard.Onboard(f, True, out.append).one("H3mul/x"))
        self.assertIn("--fork", out[0])
        self.assertEqual([c for c in f.calls if c[0] != "GET"], [])

    def test_patterns_still_refused(self):
        self.assertEqual(onboard.main(["own/*", "--fork"], call=Fake()), 2)


class Rulesets(unittest.TestCase):
    def test_what_we_write_reads_back_as_confined(self):
        self.assertIsNone(onboard.confined(onboard.rulesets_for()))

    def test_a_missing_or_loose_ruleset_is_not_confined(self):
        self.assertIn("branches", onboard.confined([]))
        loose = onboard.rulesets_for()
        loose[0]["bypass_actors"] = [{"actor_type": "Integration", "actor_id": 9}]
        self.assertIn("branches", onboard.confined(loose))
        hidden = onboard.rulesets_for()
        del hidden[1]["bypass_actors"]
        self.assertIn("tags", onboard.confined(hidden))


class Edit(unittest.TestCase):
    def test_starts_the_list_under_push_and_keeps_the_rest(self):
        t = onboard.add_to_list(POLICY, "allow", ["h3mul/x"])
        self.assertIn("    ci_read: true\n    allow:\n      - h3mul/x\nlimits:", t)
        self.assertIn("# note", t)

    def test_appends_to_block_and_flow_lists(self):
        t = onboard.add_to_list(POLICY, "allow", ["a/b"])
        self.assertIn("      - a/b\n      - c/d\n", onboard.add_to_list(t, "allow", ["c/d"]))
        flow = POLICY.replace("    ci_read: true\n", "    allow: [a/b]\n")
        self.assertIn('allow: ["a/b", "c/d"]', onboard.add_to_list(flow, "allow", ["c/d"]))

    def test_an_unknown_shape_is_left_alone(self):
        self.assertIsNone(onboard.add_to_list("read: {}\n", "allow", ["a/b"]))


class Run(unittest.TestCase):
    def test_dry_run_reads_and_changes_nothing(self):
        f, out = Fake(), []
        self.assertTrue(onboard.Onboard(f, False, out.append).one("H3mul/x"))
        self.assertTrue(all(m == "GET" for m, _ in f.calls))

    def test_apply_writes_verifies_and_installs(self):
        f, out = Fake(), []
        o = onboard.Onboard(f, True, out.append)
        self.assertTrue(o.one("H3mul/x"))
        self.assertEqual({r["name"] for r in f.rulesets}, set(onboard.NAMES))
        self.assertFalse([c for c in f.calls if "/user/installations" in c[1]])  # installs are manual (A16): no credential can, none is tried

    def test_all_repos_installations_are_not_touched(self):
        f = Fake(selection="all")
        self.assertTrue(onboard.Onboard(f, True, lambda s: None).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_a_non_admin_is_refused_before_any_write(self):
        f, out = Fake(admin=False), []
        self.assertFalse(onboard.Onboard(f, True, out.append).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_patterns_are_refused_before_any_call(self):
        for bad in ("h3mul/*", "h3mul"):
            self.assertEqual(onboard.main([bad], call=Fake()), 2)

    def test_hidden_bypass_lists_mean_no_installs(self):
        f, out = Fake(hide_bypass=True), []
        self.assertFalse(onboard.Onboard(f, True, out.append).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_the_manual_step_names_the_repos_and_the_generic_settings_link(self):
        text = "\n".join(onboard.manual_steps({"Pusher": ["H3mul/a", "H3mul/b"], "Reader": ["H3mul/a"]}))
        for want in ("https://github.com/settings/installations", "Pusher App: H3mul/a, H3mul/b", "Reader App: H3mul/a"):
            self.assertIn(want, text)
        self.assertEqual(onboard.manual_steps({}), [])  # nothing to add: nothing printed

    def test_the_record_says_the_installs_are_not_verified(self):
        o = onboard.Onboard(Fake(), True, lambda s: None)
        self.assertTrue(o.one("H3mul/x"))
        self.assertIn("NOT verified", next(iter(o.record.values())))
        self.assertNotIn("Apps installed", " ".join(o.record.values()))

    def test_the_manual_step_is_shown_only_for_repos_the_run_puts_in_the_policy(self):
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as d:
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text(POLICY)
            argv = ["H3mul/x", "--policy", str(pol)]
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(onboard.main(argv, call=Fake()), 3)  # not yet in the policy
            self.assertIn("https://github.com/settings/installations", out.getvalue())
            self.assertIn("Pusher App: H3mul/x", out.getvalue())
            pol.write_text(POLICY.replace("    ci_read: true\n", "    ci_read: true\n    allow:\n      - h3mul/x\n"))
            f = Fake()
            onboard.Onboard(f, True, lambda s: None).one("H3mul/x")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(onboard.main(argv, call=f), 0)  # already onboarded and converged
            self.assertNotIn("Manual step", out.getvalue())  # a clean repo gets no prompt


class PrivateReads(unittest.TestCase):
    """A private repo has no anonymous read, so onboarding it also lists it under read.standing.allow."""
    TEXT = ('read:\n  standing:\n    allow: ["${TA_ADMIN,,}/terracotta-army"]\n    deny: ["h3mul/secret"]\nwrite:\n  push:\n    allow:\n      - h3mul/containers\n')

    def plan(self, repo, profile="standard", private=True, text=None):
        return onboard.policy_plan(text or self.TEXT, repo, profile, "", False, private)

    def test_a_private_repo_is_added_to_standing_read(self):
        new, _, notes = self.plan("h3mul/openspec", "gate")
        self.assertEqual(onboard.read_list(new, ("read", "standing", "allow")), ["${TA_ADMIN,,}/terracotta-army", "h3mul/openspec"])
        self.assertIn("h3mul/openspec -> read.standing.allow (private)", notes)

    def test_a_public_repo_needs_no_read_entry(self):
        new, _, notes = self.plan("h3mul/containers2", private=False)
        self.assertEqual(onboard.read_list(new, ("read", "standing", "allow")), ["${TA_ADMIN,,}/terracotta-army"])
        self.assertFalse([n for n in notes if "read.standing" in n])

    def test_already_listed_or_denied_is_left_alone(self):
        text = self.TEXT.replace('"${TA_ADMIN,,}/terracotta-army"', '"${TA_ADMIN,,}/terracotta-army", "h3mul/openspec"')
        self.assertFalse([n for n in self.plan("h3mul/openspec", text=text)[2] if "read.standing" in n])
        new, _, notes = self.plan("h3mul/secret")  # deny wins: never widened by onboarding
        self.assertNotIn("h3mul/secret", onboard.read_list(new, ("read", "standing", "allow")))
        self.assertFalse([n for n in notes if "read.standing" in n])

    def test_the_real_policy_shape_is_editable(self):
        text = (HERE / "deploy" / "broker.yaml").read_text()
        new, _, notes = onboard.policy_plan(text, "h3mul/some-private", "gate", "", False, True)
        self.assertIsNotNone(new)
        self.assertEqual(onboard.read_list(new, ("read", "standing", "allow")),
                         [*onboard.read_list(text, ("read", "standing", "allow")), "h3mul/some-private"])
        self.assertIn('"${TA_ADMIN,,}/terracotta-army"', new)  # the substitution syntax is not split on its commas
        self.assertIn("# ta-policy: so the agent can propose changes", new)  # the comment on the list line survives
        self.assertIn("h3mul/some-private", onboard.read_list(new, ("write", "push", "gate")))


class Draft(unittest.TestCase):
    def test_commits_one_edit_on_a_new_branch(self):
        with tempfile.TemporaryDirectory() as d:
            git = lambda *a: subprocess.run(["git", *a], cwd=d, check=True, capture_output=True, text=True).stdout
            git("init", "-q", "-b", "main")
            git("config", "user.email", "t@t")
            git("config", "user.name", "t")
            pol = pathlib.Path(d, "broker.yaml")
            pol.write_text(POLICY)
            git("add", "."), git("commit", "-qm", "init")
            branch = onboard.draft(pol, {"h3mul/x": "standard"}, {"h3mul/x": "h3mul/x (id 7): verified"}, "h3mul")
            self.assertEqual(branch, "repo-onboard/h3mul-x")
            self.assertEqual(git("branch", "--show-current").strip(), branch)
            self.assertIn("h3mul/x (id 7): verified", git("show", "HEAD"))
            self.assertIn("- h3mul/x", pol.read_text())


    def repo(self, d, text):
        git = lambda *a: subprocess.run(["git", *a], cwd=d, check=True, capture_output=True, text=True).stdout
        git("init", "-q", "-b", "main"), git("config", "user.email", "t@t"), git("config", "user.name", "t")
        pol = pathlib.Path(d, "broker.yaml")
        pol.write_text(text)
        git("add", "."), git("commit", "-qm", "init")
        return git, pol

    def test_rerunning_reuses_the_branch_and_does_not_commit_twice(self):
        with tempfile.TemporaryDirectory() as d:
            git, pol = self.repo(d, PrivateReads.TEXT)
            plan = {"h3mul/x": "standard"}
            first = onboard.draft(pol, plan, {}, "h3mul")
            git("switch", "-q", "main")  # the operator is back on main; the branch still exists
            again = onboard.draft(pol, plan, {}, "h3mul")  # used to die: "a branch named ... already exists"
            self.assertEqual(again, first)
            self.assertEqual(git("branch", "--show-current").strip(), first)
            self.assertEqual(git("rev-list", "--count", "main.." + first).strip(), "1")  # still one commit
            self.assertIn("- h3mul/x", pol.read_text())

    def test_a_reused_branch_gets_only_the_difference_committed_on_top(self):
        with tempfile.TemporaryDirectory() as d:
            git, pol = self.repo(d, PrivateReads.TEXT)
            plan = {"h3mul/x": "standard"}
            first = onboard.draft(pol, plan, {}, "h3mul", private={"h3mul/x": False})
            git("switch", "-q", "main")
            self.assertEqual(onboard.draft(pol, plan, {}, "h3mul", private={"h3mul/x": True}), first)  # now known private
            self.assertEqual(git("rev-list", "--count", "main.." + first).strip(), "2")
            self.assertIn("h3mul/x", onboard.read_list(pol.read_text(), ("read", "standing", "allow")))

    def test_nothing_to_change_makes_no_branch(self):
        with tempfile.TemporaryDirectory() as d:
            git, pol = self.repo(d, PrivateReads.TEXT)
            onboard.draft(pol, {"h3mul/containers": "standard"}, {}, "h3mul")  # already listed in TEXT
            self.assertEqual(git("branch", "--show-current").strip(), "main")

class GateProfile(unittest.TestCase):
    """ta-git-gate 5.5: a private repo with no rulesets: Apps installed, listed under write.push.gate, nothing else written."""

    def run_main(self, text, *args, fake=None):
        with tempfile.TemporaryDirectory() as d:
            git = lambda *a: subprocess.run(["git", *a], cwd=d, check=True, capture_output=True, text=True).stdout
            git("init", "-q", "-b", "main"), git("config", "user.email", "t@t"), git("config", "user.name", "t")
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text(text)
            git("add", "."), git("commit", "-qm", "init"), git("switch", "-q", "-c", "work")
            f = fake or Fake(private=True)
            rc = onboard.main(["h3mul/x", "--policy", str(pol), *args], call=f)
            return rc, f, pol.read_text()

    def test_apply_installs_the_apps_and_writes_no_rulesets(self):
        f, out = Fake(private=True), []
        self.assertTrue(onboard.Onboard(f, True, out.append).one("H3mul/x", "gate"))
        self.assertEqual(f.rulesets, [])
        self.assertEqual([c for c in f.calls if c[0] in ("POST",) or (c[0] == "PUT" and "rulesets" in c[1])], [])
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])
        self.assertTrue(any("no rulesets are written" in m for m in out))

    def test_gate_is_allowed_on_a_public_repo_too_and_still_writes_no_rulesets(self):
        f, out = Fake(private=False), []
        o = onboard.Onboard(f, True, out.append)
        self.assertTrue(o.one("H3mul/x", "gate"))  # --gate works on any repo
        self.assertEqual(o.profile["h3mul/x"], "gate")
        self.assertTrue(any("gate refuses a public repo" in m for m in out))  # the runtime gate serves private repos only: say so
        self.assertEqual(f.rulesets, [])
        self.assertFalse([c for c in f.calls if c[0] in ("POST", "PUT")])

    def test_the_entry_goes_under_write_push_gate_only(self):
        new, _toml, notes = onboard.policy_plan(POLICY, "h3mul/x", "gate", "")
        self.assertEqual(onboard.read_list(new, ("write", "push", "gate")), ["h3mul/x"])
        self.assertIsNone(onboard.read_list(new, ("write", "push", "allow")))
        self.assertIsNone(onboard.read_list(new, ("critical",)))
        self.assertEqual(notes, ["h3mul/x -> write.push.gate"])
        again, _, none = onboard.policy_plan(new, "h3mul/x", "gate", "")
        self.assertEqual((again, none), (new, []))

    def test_listed_and_placement_know_gate_repos(self):
        new, _, _ = onboard.policy_plan(POLICY, "h3mul/x", "gate", "")
        self.assertEqual(onboard.listed(new), {"h3mul/x": "gate"})
        self.assertEqual(onboard.placement(new, "H3mul/X"), {"gate"})

    def test_main_dry_run_then_apply_commits_the_policy_edit(self):
        rc, f, text = self.run_main(POLICY, "--gate")
        self.assertEqual((rc, text), (3, POLICY))                      # drift: the repo is not listed yet; nothing written
        rc, f, text = self.run_main(POLICY, "--gate", "--apply")
        self.assertEqual(rc, 0)
        self.assertIn("- h3mul/x", text)
        self.assertEqual(f.rulesets, [])

    def test_gate_excludes_the_other_profiles_and_listed_repos(self):
        for flag in ("--critical", "--demote"):
            self.assertEqual(self.run_main(POLICY, "--gate", flag)[0], 2)
        listed_allow = POLICY.replace("  push:\n", "  push:\n    allow: [h3mul/x]\n")
        self.assertEqual(self.run_main(listed_allow, "--gate", "--apply")[0], 1)
        in_gate = POLICY.replace("  push:\n", "  push:\n    gate: [h3mul/x]\n")
        self.assertEqual(self.run_main(in_gate, "--apply")[0], 0)       # a gate repo is reconciled as gate without the flag
        self.assertEqual(self.run_main(in_gate, "--standard")[0], 1)    # but not silently moved to standard
        self.assertEqual(self.run_main(in_gate, "--gate", fake=Fake(private=True, selection="all"))[0], 0)  # converged

    def test_the_policy_loader_of_the_broker_accepts_what_this_tool_writes(self):
        sys.path.insert(0, str(pathlib.Path.home() / "dev" / "terracotta-army" / "general" / "src"))
        try:
            from terracotta_general.policy import Policy
        except ImportError:
            self.skipTest("the broker package is not importable here")
        new, _, _ = onboard.policy_plan(POLICY, "h3mul/x", "gate", "")
        self.assertTrue(Policy.load(new).gate_eligible("h3mul/x").allowed)


class Reconcile(unittest.TestCase):
    """A13: re-running asserts every condition; only the differences are written."""

    def converged(self, **kw):
        f = Fake(**kw)
        onboard.Onboard(f, True, lambda s: None).one("H3mul/x")
        f.installed = True
        f.calls.clear()
        return f

    def run_one(self, f, apply, profile="standard"):
        out = []
        o = onboard.Onboard(f, apply, out.append)
        return o, o.one("H3mul/x", profile), out

    def writes(self, f):
        return [c for c in f.calls if c[0] != "GET"]

    def test_a_clean_repo_is_left_alone(self):
        f = self.converged(selection="all")
        o, ok, out = self.run_one(f, True)
        self.assertTrue(ok)
        self.assertEqual(o.drift["h3mul/x"], [])
        self.assertEqual(self.writes(f), [])

    def test_a_loosened_ruleset_is_repaired_and_reported(self):
        f = self.converged(selection="all")
        f.rulesets[0]["rules"] = [r for r in f.rulesets[0]["rules"] if r["type"] != "deletion"]
        o, ok, out = self.run_one(f, True)
        self.assertTrue(ok)
        self.assertEqual([c[0] for c in self.writes(f)], ["PUT"])  # only the differing ruleset
        self.assertIn("ta-confinement", o.drift["h3mul/x"][0])

    def test_a_bypass_flipped_to_always_is_repaired(self):
        f = self.converged(selection="all")
        branch = next(r for r in f.rulesets if r["target"] == "branch")
        branch["bypass_actors"][0]["bypass_mode"] = "always"
        o, ok, _ = self.run_one(f, True)
        self.assertTrue(ok and o.drift["h3mul/x"])
        branch = next(r for r in f.rulesets if r["target"] == "branch")  # the fake re-adds a written ruleset
        self.assertEqual(branch["bypass_actors"][0]["bypass_mode"], "pull_request")

    def test_the_tag_ruleset_carries_always_because_github_refuses_pull_request_mode_on_tags(self):
        modes = {r["target"]: {a["bypass_mode"] for a in r["bypass_actors"]} for r in onboard.rulesets_for()}
        self.assertEqual(modes, {"branch": {"pull_request"}, "tag": {"always"}})  # live 422: "bypass mode must not be 'PULL_REQUEST' for tag rulesets"
        for profile in ("standard", "critical", "policy"):
            self.assertIsNone(onboard.confined(onboard.rulesets_for(profile=profile), profile=profile))

    def test_a_removed_ruleset_is_recreated(self):
        f = self.converged(selection="all")
        f.rulesets = f.rulesets[:1]
        o, ok, _ = self.run_one(f, True)
        self.assertTrue(ok)
        self.assertEqual([c[0] for c in self.writes(f)], ["POST"])

    def test_dry_run_reports_drift_and_writes_nothing(self):
        f = self.converged(selection="all")
        f.rulesets[0]["enforcement"] = "disabled"
        o, ok, out = self.run_one(f, False)
        self.assertTrue(ok)
        self.assertTrue(o.drift["h3mul/x"])
        self.assertEqual(self.writes(f), [])

    def test_a_foreign_ruleset_is_reported_not_deleted(self):
        f = self.converged(selection="all")
        f.rulesets.append({"id": 99, "name": "someone-elses", "target": "branch", "rules": []})
        o, ok, out = self.run_one(f, True)
        self.assertTrue(ok)
        self.assertTrue(any("someone-elses" in line for line in out))
        self.assertFalse([c for c in f.calls if c[0] == "DELETE"])
        self.assertIn("someone-elses", [r["name"] for r in f.rulesets])

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text("apps:\n  reader: {slug: reader}\n  pusher: {slug: pusher}\n" + POLICY)
            argv = ["H3mul/x", "--policy", str(pol)]
            f = Fake(selection="all")
            self.assertEqual(onboard.main(argv, call=f), 3)  # drift: not onboarded
            self.assertFalse([c for c in f.calls if c[0] != "GET"])
            pol.write_text(pol.read_text().replace("    ci_read: true\n", "    ci_read: true\n    allow:\n      - h3mul/x\n"))
            f = Fake(selection="all")
            onboard.Onboard(f, True, lambda s: None).one("H3mul/x")
            f.calls.clear()
            self.assertEqual(onboard.main(argv, call=f), 0)  # converged: nothing to change
            self.assertEqual([c for c in f.calls if c[0] != "GET"], [])


class PrivateFallback(unittest.TestCase):
    """A private repo on a plan without rulesets (403) is onboarded under the gate profile without being told to."""

    def run_main(self, fake, *args):
        with tempfile.TemporaryDirectory() as d:
            git = lambda *a: subprocess.run(["git", *a], cwd=d, check=True, capture_output=True, text=True).stdout
            git("init", "-q", "-b", "main"), git("config", "user.email", "t@t"), git("config", "user.name", "t")
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text(PrivateReads.TEXT)
            git("add", "."), git("commit", "-qm", "init")
            rc = onboard.main(["h3mul/x", "--policy", str(pol), *args], call=fake)
            return rc, pol.read_text()

    def test_no_flag_needed_the_gate_and_standing_read_are_chosen(self):
        f = Fake(private=True, no_rulesets=True)
        rc, text = self.run_main(f, "--apply")
        self.assertEqual(rc, 0)
        self.assertIn("h3mul/x", onboard.read_list(text, ("write", "push", "gate")))
        self.assertIn("h3mul/x", onboard.read_list(text, ("read", "standing", "allow")))
        self.assertNotIn("h3mul/x", [x.lower() for x in onboard.read_list(text, ("write", "push", "allow"))])
        self.assertFalse([c for c in f.calls if c[0] in ("POST", "PUT")])  # no ruleset write was attempted

    def test_a_private_repo_takes_the_gate_even_if_it_could_hold_rulesets(self):
        f = Fake(private=True)  # rulesets work here, the gate is still the default for a private repo
        rc, text = self.run_main(f, "--apply")
        self.assertEqual(rc, 0)
        self.assertIn("h3mul/x", onboard.read_list(text, ("write", "push", "gate")))
        self.assertFalse(f.rulesets)

    def test_standard_asks_for_rulesets_on_a_private_repo(self):
        rc, text = self.run_main(Fake(private=True), "--apply", "--standard")
        self.assertEqual(rc, 0)
        self.assertIn("h3mul/x", onboard.read_list(text, ("write", "push", "allow")))
        self.assertNotIn("h3mul/x", onboard.read_list(text, ("write", "push", "gate")) or [])

    def test_standard_on_a_private_repo_without_rulesets_fails_with_a_hint(self):
        out = []
        self.assertFalse(onboard.Onboard(Fake(private=True, no_rulesets=True), True, out.append).one("H3mul/x", "standard"))
        self.assertIn("gate profile", out[-1])
        self.assertEqual(self.run_main(Fake(private=True), "--standard", "--gate")[0], 2)  # alternatives

    def test_a_public_repo_is_never_demoted_to_the_gate(self):
        out = []
        o = onboard.Onboard(Fake(no_rulesets=True), False, out.append)
        self.assertTrue(o.one("H3mul/x", "auto"))  # public: standard by default
        self.assertEqual(o.profile["h3mul/x"], "standard")
        self.assertFalse(any("gate profile" in line for line in out))

    def test_critical_without_rulesets_is_refused(self):
        out = []
        self.assertFalse(onboard.Onboard(Fake(private=True, no_rulesets=True), True, out.append).one("H3mul/x", "critical"))
        self.assertIn("needs rulesets", out[-1])


class Critical(unittest.TestCase):
    def test_critical_requires_pr_mode_bypass(self):
        crit = onboard.rulesets_for(profile="critical")
        self.assertIsNone(onboard.confined(crit, profile="critical"))
        crit[0]["bypass_actors"][0]["bypass_mode"] = "always"
        self.assertIn("pull-request mode", onboard.confined(crit, profile="critical"))
        self.assertIsNone(onboard.confined(crit))  # a standard repo accepts it (pre-OQ1)

    def test_critical_ci_must_be_static_only(self):
        import base64
        wf = "on: push\njobs: {a: {runs-on: x, steps: [{run: 'echo ${{ secrets.NPM }}'}]}}"
        ok = "on:\n  push:\n    branches-ignore: ['ta/**']\njobs: {a: {steps: [{run: 'echo ${{ secrets.NPM }}'}]}}"

        def call(method, path, body=None):
            if path.endswith("/workflows"):
                return 200, [{"name": "bad.yml"}, {"name": "ok.yml"}]
            text = wf if path.endswith("bad.yml") else ok
            return 200, {"content": base64.b64encode(text.encode()).decode()}

        found = onboard.ci_findings(call, "h3mul/x")
        self.assertEqual(len(found), 1)
        self.assertIn("bad.yml", found[0])

    def test_dirty_ci_refuses_the_repo_and_writes_nothing(self):
        import base64
        f = Fake()
        inner = f.__call__

        def call(method, path, body=None):
            if path.endswith("/.github/workflows"):
                return 200, [{"name": "bad.yml"}]
            if path.endswith("bad.yml"):
                return 200, {"content": base64.b64encode(b"on: push\njobs: {a: {steps: [{run: 'echo ${{ secrets.NPM }}'}]}}").decode()}
            return inner(method, path, body)

        out = []
        self.assertFalse(onboard.Onboard(call, True, out.append).one("H3mul/x", "critical"))
        self.assertIn("static-only", out[0])
        self.assertEqual([c for c in f.calls if c[0] != "GET"], [])

    CRIT = POLICY.replace("limits:", "critical: []\nlimits:")

    def test_entry_goes_under_critical_and_into_the_critical_set(self):
        new, toml, notes = onboard.policy_plan(self.CRIT, "h3mul/x", "critical", "")
        self.assertEqual(onboard.read_list(new, ("write", "push", "critical")), ["h3mul/x"])
        self.assertEqual(onboard.read_list(new, ("critical",)), ["h3mul/x"])
        self.assertIsNone(onboard.read_list(new, ("write", "push", "allow")))
        self.assertEqual(len(notes), 3)

    def test_critical_set_toml_block_is_added_in_the_same_draft(self):
        with tempfile.TemporaryDirectory() as d:
            git = lambda *a: subprocess.run(["git", *a], cwd=d, check=True, capture_output=True, text=True).stdout
            git("init", "-q", "-b", "main")
            git("config", "user.email", "t@t"), git("config", "user.name", "t")
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text(self.CRIT)
            pathlib.Path(d, "hardening").mkdir()
            tom = pathlib.Path(d, "hardening", "critical.toml")
            tom.write_text('[[repo]]\nname = "H3mul/ta-policy"\n')
            git("add", "."), git("commit", "-qm", "init")
            git("switch", "-q", "-c", "work")
            branch = onboard.draft(pol, {"h3mul/x": "critical"}, {}, "h3mul", private={"h3mul/x": True})
            self.assertTrue(branch)
            self.assertIn('name = "h3mul/x"\nvisibility = "private"', tom.read_text())
            self.assertIn("      - h3mul/x", pol.read_text())

    def test_an_already_critical_repo_needs_the_flag_and_demote_is_explicit(self):
        with tempfile.TemporaryDirectory() as d:
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text("apps:\n  reader: {slug: reader}\n  pusher: {slug: pusher}\n"
                           + self.CRIT.replace("critical: []", "critical: [h3mul/x]").replace("    ci_read: true\n", "    ci_read: true\n    critical: [h3mul/x]\n"))
            f = Fake()
            self.assertEqual(onboard.main(["H3mul/x", "--policy", str(pol)], call=f), 1)
            self.assertEqual([c for c in f.calls if c[0] != "GET"], [])
            new, _, notes = onboard.policy_plan(pol.read_text(), "h3mul/x", "standard", "", demote=True)
            self.assertEqual(onboard.read_list(new, ("write", "push", "critical")), [])
            self.assertIn("allow", onboard.placement(new, "h3mul/x"))
            self.assertTrue(any("demoted" in n for n in notes))


class PolicyRemote(unittest.TestCase):
    def test_own_repo_is_detected_from_env_or_origin(self):
        self.assertEqual(onboard.policy_remote(pathlib.Path("/x/deploy/broker.yaml"), {"TG_POLICY_REPO": "H3mul/Ta-Policy"}), "h3mul/ta-policy")
        r = type("R", (), {"stdout": "git@github.com:H3mul/ta-policy.git\n"})()
        self.assertEqual(onboard.policy_remote(pathlib.Path("/x/deploy/broker.yaml"), {}, lambda *a, **k: r), "h3mul/ta-policy")

    def test_policy_mode_adds_the_agent_paths_check_and_entry(self):
        rs = onboard.rulesets_for(profile="policy")
        self.assertEqual([r["name"] for r in rs], ["ta-confinement", "ta-confinement-tags", "ta-agent-paths"])
        self.assertIn("agent-paths", onboard.confined(onboard.rulesets_for(), profile="policy"))
        self.assertIsNone(onboard.confined(rs, profile="policy"))
        new, _, notes = onboard.policy_plan(POLICY, "h3mul/ta-policy", "policy", "")
        self.assertEqual(onboard.policy_entry(new), "h3mul/ta-policy")
        self.assertIn("workflows/**", new)
        self.assertIsNone(onboard.read_list(new, ("write", "push", "allow")))

    def test_critical_on_the_policy_remote_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            pol = pathlib.Path(d, "deploy", "broker.yaml")
            pol.parent.mkdir()
            pol.write_text("apps:\n  reader: {slug: reader}\n  pusher: {slug: pusher}\n" + POLICY)
            old = os.environ.get("TG_POLICY_REPO")
            os.environ["TG_POLICY_REPO"] = "h3mul/x"
            try:
                self.assertEqual(onboard.main(["H3mul/x", "--critical", "--policy", str(pol)], call=Fake()), 2)
            finally:
                os.environ.pop("TG_POLICY_REPO") if old is None else os.environ.update(TG_POLICY_REPO=old)

    def test_a_foreign_repo_never_gets_the_policy_entry(self):
        new, _, _ = onboard.policy_plan(POLICY, "h3mul/x", "standard", "")
        self.assertIsNone(onboard.policy_entry(new))

    def test_all_lists_every_repo_by_profile(self):
        t = onboard.set_policy_entry(onboard.add_to_list(POLICY, "allow", ["a/b"]), "o/pol")
        t = onboard.edit_list(t, ("write", "push", "critical"), add=["c/d"])
        self.assertEqual(onboard.listed(t), {"a/b": "standard", "c/d": "critical", "o/pol": "policy"})


if __name__ == "__main__":
    unittest.main()
