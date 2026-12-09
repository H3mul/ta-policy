"""The shipped tree and schemas (ta-policy-tree 3.1, 3.2): what CI re-checks on every PR is also a local test."""
import importlib.util
import pathlib
import sys
import tempfile
import unittest

from terracotta_general.policy_tree import PolicySet
from terracotta_general.policy_tree.pack import schemas

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("lint_headers", HERE / "tools" / "lint_headers.py")
lint = importlib.util.module_from_spec(spec)
sys.modules["lint_headers"] = lint
spec.loader.exec_module(lint)


class Tree(unittest.TestCase):
    def test_the_shipped_tree_loads(self):
        self.assertTrue(PolicySet.load(HERE / "policy").repos)

    def test_the_committed_schemas_are_what_the_pinned_engine_generates(self):
        for name, text in schemas().items():
            self.assertEqual((HERE / "schema" / name).read_text(), text, f"{name} is stale: run `terracotta-general policy schema schema`")

    def test_every_file_has_its_schema_comment(self):
        self.assertEqual(lint.problems(HERE / "policy"), [])

    def test_a_missing_or_wrong_schema_comment_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            t = pathlib.Path(d)
            (t / "policy/repos").mkdir(parents=True)
            (t / "policy/brokers").mkdir()
            (t / "schema").mkdir()
            (t / "policy/brokers/b.yaml").write_text("# yaml-language-server: $schema=../../schema/git-broker.schema.json\nschema: 1\n")
            (t / "policy/repos/r.yaml").write_text("schema: 1\n")
            (t / "policy/repos/s.yaml").write_text("# yaml-language-server: $schema=../../schema/git-broker.schema.json\nschema: 1\n")
            self.assertEqual(len(lint.problems(t / "policy")), 2)

    def test_the_engine_ref_is_one_tag_or_commit(self):
        self.assertRegex((HERE / "ENGINE_REF").read_text().strip(), r"^(v\d+\.\d+\.\d+|[0-9a-f]{40})$")


if __name__ == "__main__":
    unittest.main()
