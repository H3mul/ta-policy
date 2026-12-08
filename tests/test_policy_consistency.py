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


try:
    from terracotta_general import ruleset as broker
    from terracotta_general.policy import Profile
except ImportError:  # runs in policy-lint, where the broker is installed at BROKER_REF
    broker = None


@unittest.skipIf(broker is None, "terracotta_general not installed")
class Parity(unittest.TestCase):
    """18.7: what the tool writes is confined by the broker's own check, for every profile."""

    def test_tool_rulesets_pass_the_brokers_confined(self):
        for kind in ("standard", "critical", "policy"):
            found = ro.rulesets_for(profile=kind)
            self.assertIsNone(broker.confined(Profile(), found, kind=kind), kind)
            self.assertIsNone(ro.confined(found, profile=kind), kind)

    def test_both_reject_the_same_always_bypass_for_critical(self):
        found = ro.rulesets_for(profile="critical")
        for r in found:
            r["bypass_actors"][0]["bypass_mode"] = "always"
        self.assertTrue(broker.confined(Profile(), found, kind="critical"))
        self.assertTrue(ro.confined(found, profile="critical"))

    def test_the_tool_builds_what_the_broker_builds(self):
        want = [broker.build(Profile())[i] for i in (0, 1)]
        got = ro.rulesets_for()[:2]
        self.assertEqual([ro._norm(x) for x in want], [ro._norm(x) for x in got])


if __name__ == "__main__":
    unittest.main()
