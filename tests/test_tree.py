"""The shipped tree and schemas (ta-policy-tree 3.1, 3.2): what CI re-checks on every PR is also a local test."""
import importlib.util
import pathlib
import sys
import tempfile
import unittest

from terracotta_general.policy_tree import PolicySet

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("lint_headers", HERE / "tools" / "lint_headers.py")
lint = importlib.util.module_from_spec(spec)
sys.modules["lint_headers"] = lint
spec.loader.exec_module(lint)


class Tree(unittest.TestCase):
    def test_the_shipped_tree_loads(self):
        self.assertTrue(PolicySet.load(HERE / "policy").repos)

    def test_every_file_has_its_schema_comment(self):
        self.assertEqual(lint.problems(HERE / "policy"), [])

    def test_a_missing_or_wrong_schema_comment_is_reported_and_fixed(self):
        with tempfile.TemporaryDirectory() as d:
            t = pathlib.Path(d)
            (t / "policy/repos").mkdir(parents=True)
            (t / "policy/brokers").mkdir()
            (t / "ENGINE_REF").write_text("v1.2.3\n")
            ok = lint.header("v1.2.3", "git-broker")
            (t / "policy/brokers/b.yaml").write_text(ok + "schema: 1\n")
            (t / "policy/repos/r.yaml").write_text("schema: 1\n")
            (t / "policy/repos/s.yaml").write_text(lint.header("v1.2.2", "git-repo") + "schema: 1\n")  # an old tag
            (t / "policy/repos/w.yaml").write_text(ok + "schema: 1\n")  # the other kind's schema
            self.assertEqual(len(lint.problems(t / "policy")), 3)
            self.assertEqual(lint.problems(t / "policy", fix=True), [])
            self.assertEqual(lint.problems(t / "policy"), [])
            self.assertEqual((t / "policy/repos/s.yaml").read_text(), lint.header("v1.2.3", "git-repo") + "schema: 1\n")

    def test_the_engine_ref_is_one_tag_or_commit(self):
        self.assertRegex((HERE / "ENGINE_REF").read_text().strip(), r"^(v\d+\.\d+\.\d+|[0-9a-f]{40})$")


if __name__ == "__main__":
    unittest.main()
