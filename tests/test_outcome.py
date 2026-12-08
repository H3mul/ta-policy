import importlib.util
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("outcome", HERE / "tools" / "outcome.py")
outcome = importlib.util.module_from_spec(spec)
spec.loader.exec_module(outcome)

POLICY = "write:\n  push:\n    allow:\n      - H3mul/a\n      - octo/*\n    critical: [h3mul/crit]\n"


class Outcome(unittest.TestCase):
    def test_listed_names_pass_and_critical_counts(self):
        f = {"workflows/w.yaml": "outcome: code\nrepos: [h3mul/a, H3mul/crit]\n"}
        self.assertEqual(outcome.check(POLICY, f), [])

    def test_unlisted_or_pattern_covered_repo_is_refused(self):
        f = {"apps/x.yaml": "outcome: code\nrepo: octo/x\n", "workflows/w.yaml": "outcome: code\nrepos:\n  - h3mul/a\n  - h3mul/b\n"}
        bad = outcome.check(POLICY, f)
        self.assertEqual(len(bad), 2)
        self.assertIn("octo/x", bad[0])
        self.assertIn("h3mul/b", bad[1])

    def test_none_or_missing_outcome_is_not_checked(self):
        f = {"workflows/n.yaml": "outcome: none\nrepo: z/z\n", "workflows/m.yaml": "repo: z/z\n"}
        self.assertEqual(outcome.check(POLICY, f), [])


if __name__ == "__main__":
    unittest.main()
