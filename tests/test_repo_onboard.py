import contextlib
import importlib.util
import io
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

from terracotta_general.policy_tree import load_tree

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("repo_onboard", HERE / "tools" / "repo_onboard.py")
onboard = importlib.util.module_from_spec(spec)
sys.modules["repo_onboard"] = onboard
spec.loader.exec_module(onboard)


class Runner:
    """gh and git as far as onboarding sees them: GitHub knows `h3mul/x` (private) and `h3mul/pub`."""

    def __init__(self, branch_exists=False):
        self.calls, self.branch_exists = [], branch_exists

    def __call__(self, cmd, **kw):
        self.calls.append(cmd)
        if cmd[:2] == ["gh", "api"]:
            known = {"repos/h3mul/x": True, "repos/h3mul/pub": False}.get(cmd[2])
            return subprocess.CompletedProcess(cmd, 0 if known is not None else 1, json.dumps({"private": known}) if known is not None else "", "")
        if cmd[:2] == ["git", "rev-parse"]:
            return subprocess.CompletedProcess(cmd, 0 if self.branch_exists else 1, "", "")
        return subprocess.CompletedProcess(cmd, 0, "", "")


class Onboard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        shutil.copytree(HERE / "policy", self.root / "policy")
        self.policy = self.root / "policy"
        self.run = Runner()

    def tearDown(self):
        self.tmp.cleanup()

    def go(self, *argv, run=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = onboard.main(list(argv), run or self.run, self.policy)
        return code, out.getvalue(), err.getvalue()

    def test_dry_run_prints_the_file_and_writes_nothing(self):
        code, out, _ = self.go("H3mul/x")
        self.assertEqual(code, 0)
        self.assertIn("repo: github.com/h3mul/x", out)
        self.assertFalse((self.policy / "repos/x.yaml").exists())
        self.assertFalse([c for c in self.run.calls if c[0] == "git"])

    def test_apply_writes_a_valid_document_and_commits_on_a_branch(self):
        code, out, _ = self.go("h3mul/x", "--apply")
        self.assertEqual(code, 0)
        text = (self.policy / "repos/x.yaml").read_text()
        self.assertTrue(text.startswith(onboard.header()))
        self.assertIn("onboard.ta/visibility: private", text)
        self.assertIn("h3mul/x", load_tree(self.policy).repos)
        self.assertIn(["git", "switch", "-c", "repo-onboard/x"], self.run.calls)
        self.assertTrue(any(c[:2] == ["git", "commit"] for c in self.run.calls))
        self.assertIn("Reader and Pusher Apps", out)

    def test_pr_pushes_and_opens_it(self):
        self.go("h3mul/x", "--apply", "--pr")
        self.assertIn(["git", "push", "-u", "origin", "repo-onboard/x"], self.run.calls)
        self.assertIn(["gh", "pr", "create", "--fill"], self.run.calls)

    def test_a_member_is_left_alone(self):
        code, out, _ = self.go("h3mul/openspec", "--apply")
        self.assertEqual((code, "already a member" in out), (0, True))
        self.assertFalse([c for c in self.run.calls if c[0] == "gh"])

    def test_a_name_taken_by_another_repo_is_refused(self):
        (self.policy / "repos/pub.yaml").write_text(onboard.render("github.com/other/pub", "pub", False, "2026-01-01"))
        code, _, err = self.go("h3mul/pub", "--apply")
        self.assertEqual(code, 1)
        self.assertIn("--name", err)
        self.assertEqual(self.go("h3mul/pub", "--name", "pub-2", "--apply")[0], 0)

    def test_an_unknown_repo_or_a_malformed_name_fails(self):
        self.assertEqual(self.go("h3mul/nope", "--apply")[0], 1)
        self.assertEqual(self.go("nope", "--apply")[0], 1)


if __name__ == "__main__":
    unittest.main()
