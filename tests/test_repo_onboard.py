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

APPS = {"Pusher": "pusher", "Reader": "reader"}


class Fake:
    """GitHub as far as onboarding sees it."""

    def __init__(self, admin=True, selection="selected", hide_bypass=False, private=False, no_list=False, put_status=204):
        self.put_status = put_status  # what GitHub answers to adding a repo to an installation
        self.no_list = no_list  # an OAuth login: GitHub answers 403 to the installations listing
        self.admin, self.selection, self.hide, self.calls, self.rulesets = admin, selection, hide_bypass, [], []
        self.private = private

    def __call__(self, method, path, body=None):
        self.calls.append((method, path))
        if path == "/user":
            return 200, {"login": "h3mul"}
        if path.startswith("/user/installations?"):
            if self.no_list:
                return 403, {"message": "You must authenticate with an access token authorized to a GitHub App"}
            return 200, {"installations": [{"id": i, "app_slug": s, "account": {"login": "h3mul"},
                                            "repository_selection": self.selection} for i, s in ((1, "pusher"), (2, "reader"))]}
        if method == "PUT" and path.startswith("/user/installations/"):
            return self.put_status, {}
        if path.lower() == "/repos/h3mul/x":
            return 200, {"id": 7, "full_name": "H3mul/x", "private": self.private, "permissions": {"admin": self.admin}}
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
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x"))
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


class Slugs(unittest.TestCase):
    def test_read_from_the_policys_apps_block(self):
        flow = "apps:\n  reader: {client_id: Iv1.r, slug: ta-reader}\n  pusher: {client_id: Iv1.p, slug: 'ta-pusher'}\nread: {}\n"
        block = "apps:\n  reader:\n    client_id: Iv1.r\n    slug: ta-reader\n  pusher:\n    slug: ta-pusher\n"
        for text in (flow, block):
            self.assertEqual(onboard.app_slugs(text), {"reader": "ta-reader", "pusher": "ta-pusher"})
        self.assertEqual(onboard.app_slugs(POLICY), {})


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
        self.assertTrue(onboard.Onboard(f, APPS, False, out.append).one("H3mul/x"))
        self.assertTrue(all(m == "GET" for m, _ in f.calls))

    def test_apply_writes_verifies_and_installs(self):
        f, out = Fake(), []
        self.assertTrue(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x"))
        self.assertEqual({r["name"] for r in f.rulesets}, set(onboard.NAMES))
        self.assertEqual([c for c in f.calls if c[0] == "PUT"], [("PUT", "/user/installations/1/repositories/7"),
                                                                 ("PUT", "/user/installations/2/repositories/7")])

    def test_all_repos_installations_are_not_touched(self):
        f = Fake(selection="all")
        self.assertTrue(onboard.Onboard(f, APPS, True, lambda s: None).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_a_non_admin_is_refused_before_any_write(self):
        f, out = Fake(admin=False), []
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_patterns_are_refused_before_any_call(self):
        for bad in ("h3mul/*", "h3mul"):
            self.assertEqual(onboard.main([bad], call=Fake()), 2)

    def test_hidden_bypass_lists_mean_no_installs(self):
        f, out = Fake(hide_bypass=True), []
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_a_login_that_cannot_list_installations_adds_by_the_configured_id(self):
        f, out = Fake(no_list=True), []
        ids = {"Pusher": 11, "Reader": 22}
        self.assertTrue(onboard.Onboard(f, APPS, True, out.append, install_ids=ids).one("H3mul/x"))
        puts = [c[1] for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")]
        self.assertEqual(sorted(puts), ["/user/installations/11/repositories/7", "/user/installations/22/repositories/7"])

    def test_a_refused_install_is_left_to_the_operator_and_recorded_as_unverified(self):
        f, out = Fake(no_list=True, put_status=403), []
        o = onboard.Onboard(f, APPS, True, out.append, install_ids={"Pusher": 11, "Reader": 22})
        self.assertTrue(o.one("H3mul/x"))  # the rulesets and the policy edit still go ahead
        self.assertTrue(any("https://github.com/settings/installations/11" in line for line in out))
        self.assertIn("NOT verified", next(iter(o.record.values())))
        self.assertNotIn("Apps installed", " ".join(o.record.values()))

    def test_another_install_error_still_fails_the_repo(self):
        out = []
        self.assertFalse(onboard.Onboard(Fake(no_list=True, put_status=500), APPS, True, out.append,
                                         install_ids={"Pusher": 11, "Reader": 22}).one("H3mul/x"))

    def test_a_login_that_cannot_list_installations_and_no_id_fails_naming_the_key(self):
        f, out = Fake(no_list=True), []
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append, install_ids={"Reader": 22}).one("H3mul/x"))
        self.assertIn("github_apps.pusher.installation_id", out[-1])
        self.assertFalse([c for c in f.calls if c[0] == "PUT" and c[1].startswith("/user/installations/")])

    def test_an_installation_id_names_the_app_when_there_is_no_slug(self):
        f = Fake()  # listing works: pusher is installation 1, reader 2
        self.assertTrue(onboard.Onboard(f, {"Pusher": "", "Reader": ""}, True, lambda s: None, install_ids={"Pusher": 1, "Reader": 2}).one("H3mul/x"))
        out = []
        self.assertFalse(onboard.Onboard(Fake(), {"Pusher": "", "Reader": "reader"}, True, out.append, install_ids={"Pusher": 99}).one("H3mul/x"))
        self.assertIn("not installed", out[-1])

    def test_an_id_alone_is_enough_to_start_but_neither_is_not(self):
        pol = "github_apps:\n  reader: {installation_id: 2}\n  pusher: {slug: p}\n"
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "b.yaml").write_text(pol)
        self.assertEqual(onboard.main(["H3mul/x", "--policy", str(d / "b.yaml")], call=Fake()), 1)  # got past naming the Apps
        (d / "c.yaml").write_text("github_apps:\n  reader: {slug: r}\n")
        self.assertEqual(onboard.main(["H3mul/x", "--policy", str(d / "c.yaml")], call=Fake()), 2)  # pusher unnamed

    def test_installation_ids_are_read_from_either_policy_layout(self):
        flow = "github_apps:\n  reader: {client_id: \"x\", slug: r, installation_id: 5}\n  pusher: {slug: p, installation_id: 6}\n"
        block = "github_apps:\n  reader:\n    slug: r\n    installation_id: 5\n  pusher:\n    slug: p\n    installation_id: 6\n"
        for text in (flow, block):
            self.assertEqual(onboard.app_install_ids(text), {"Reader": 5, "Pusher": 6})
        self.assertEqual(onboard.app_install_ids("github_apps:\n  reader: {slug: r}\n"), {})

    def test_a_missing_app_installation_fails_the_repo(self):
        out = []
        self.assertFalse(onboard.Onboard(Fake(), {"Pusher": "nope", "Reader": "reader"}, True, out.append).one("H3mul/x"))
        self.assertIn("not installed", out[-1])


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
            rc = onboard.main(["h3mul/x", "--policy", str(pol), "--pusher-app", "pusher", "--reader-app", "reader", *args], call=f)
            return rc, f, pol.read_text()

    def test_apply_installs_the_apps_and_writes_no_rulesets(self):
        f, out = Fake(private=True), []
        self.assertTrue(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x", "gate"))
        self.assertEqual(f.rulesets, [])
        self.assertEqual([c for c in f.calls if c[0] in ("POST",) or (c[0] == "PUT" and "rulesets" in c[1])], [])
        self.assertEqual([c for c in f.calls if c[0] == "PUT"], [("PUT", "/user/installations/1/repositories/7"),
                                                                 ("PUT", "/user/installations/2/repositories/7")])
        self.assertTrue(any("no rulesets are written" in m for m in out))

    def test_a_public_repo_is_refused_and_nothing_is_written(self):
        f, out = Fake(private=False), []
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x", "gate"))
        self.assertTrue(all(m == "GET" for m, _ in f.calls))
        self.assertTrue(any("public" in m for m in out))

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
        self.assertEqual(self.run_main(in_gate, "--apply")[0], 1)       # a gate repo without --gate: told to pass it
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
        onboard.Onboard(f, APPS, True, lambda s: None).one("H3mul/x")
        f.installed = True
        f.calls.clear()
        return f

    def run_one(self, f, apply, profile="standard"):
        out = []
        o = onboard.Onboard(f, APPS, apply, out.append)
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

    def test_a_missing_install_is_added_only_for_that_app(self):
        f = self.converged(selection="selected")
        o, ok, _ = self.run_one(f, True)
        self.assertTrue(ok)
        self.assertEqual(len([c for c in self.writes(f) if c[0] == "PUT"]), 2)  # fake lists no members: both unknown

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
            onboard.Onboard(f, APPS, True, lambda s: None).one("H3mul/x")
            f.calls.clear()
            self.assertEqual(onboard.main(argv, call=f), 0)  # converged: nothing to change
            self.assertEqual([c for c in f.calls if c[0] != "GET"], [])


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
        self.assertFalse(onboard.Onboard(call, APPS, True, out.append).one("H3mul/x", "critical"))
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
