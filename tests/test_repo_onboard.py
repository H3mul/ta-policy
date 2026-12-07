import importlib.util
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

    def __init__(self, admin=True, selection="selected", hide_bypass=False):
        self.admin, self.selection, self.hide, self.calls, self.rulesets = admin, selection, hide_bypass, [], []

    def __call__(self, method, path, body=None):
        self.calls.append((method, path))
        if path == "/user":
            return 200, {"login": "h3mul"}
        if path.startswith("/user/installations?"):
            return 200, {"installations": [{"id": i, "app_slug": s, "account": {"login": "h3mul"},
                                            "repository_selection": self.selection} for i, s in ((1, "pusher"), (2, "reader"))]}
        if method == "PUT" and path.startswith("/user/installations/"):
            return 204, {}
        if path == "/repos/H3mul/x":
            return 200, {"id": 7, "full_name": "H3mul/x", "permissions": {"admin": self.admin}}
        if path.endswith("/rulesets?per_page=100&includes_parents=false"):
            return 200, [{"id": r["id"], "name": r["name"]} for r in self.rulesets]
        if method in ("POST", "PUT") and "/rulesets" in path:
            self.rulesets = [r for r in self.rulesets if r["name"] != body["name"]] + [{**body, "id": len(self.rulesets) + 1}]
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
        self.assertFalse([c for c in f.calls if c[1].startswith("/user/installations/")])

    def test_a_non_admin_is_refused_before_any_write(self):
        f, out = Fake(admin=False), []
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[0] != "GET"])

    def test_patterns_are_refused_before_any_call(self):
        for bad in ("h3mul/*", "h3mul"):
            self.assertEqual(onboard.main([bad], call=Fake()), 2)

    def test_hidden_bypass_lists_mean_no_installs(self):
        f, out = Fake(hide_bypass=True), []
        self.assertFalse(onboard.Onboard(f, APPS, True, out.append).one("H3mul/x"))
        self.assertFalse([c for c in f.calls if c[1].startswith("/user/installations/")])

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
            branch = onboard.draft(pol, ["h3mul/x"], {"h3mul/x": "h3mul/x (id 7): verified"}, "h3mul")
            self.assertEqual(branch, "repo-onboard/h3mul-x")
            self.assertEqual(git("branch", "--show-current").strip(), branch)
            self.assertIn("h3mul/x (id 7): verified", git("show", "HEAD"))
            self.assertIn("- h3mul/x", pol.read_text())


if __name__ == "__main__":
    unittest.main()
