"""15.6: the policy's critical push entries and the sweep's critical set stay in step (this repo's own files)."""
import importlib.util
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("repo_onboard", HERE / "tools" / "repo_onboard.py")
ro = importlib.util.module_from_spec(spec)
sys.modules["repo_onboard"] = ro
spec.loader.exec_module(ro)


class Consistency(unittest.TestCase):
    def setUp(self):
        self.text = (HERE / "deploy" / "broker.yaml").read_text()
        self.toml = (HERE / "hardening" / "critical.toml").read_text()

    def test_every_critical_push_entry_is_in_the_critical_set_and_the_sweep(self):
        for r in ro.read_list(self.text, ("write", "push", "critical")) or []:
            self.assertIn(r.lower(), [x.lower() for x in ro.read_list(self.text, ("critical",)) or []], f"{r}: not in `critical:`")
            self.assertTrue(ro.toml_has(self.toml, r), f"{r}: no [[repo]] in hardening/critical.toml, so the daily sweep skips it")

    def test_the_policy_remote_is_never_a_standard_or_critical_entry(self):
        pr = ro.policy_entry(self.text)
        lists = [x.lower() for k in ("allow", "critical") for x in ro.read_list(self.text, ("write", "push", k)) or []]
        self.assertTrue(pr is None or pr not in lists)


if __name__ == "__main__":
    unittest.main()
