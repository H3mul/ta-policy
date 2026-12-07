import importlib.util
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("agent_paths", HERE / "tools" / "agent_paths.py")
ap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ap)

P = ap.DEFAULT


def raw(mode: str, status: str, *names: str) -> str:
    return f":100644 {mode} a b {status}\t" + "\t".join(names)


class AgentPaths(unittest.TestCase):
    def test_allowed_areas_pass_including_capabilities(self):
        for f in ("workflows/w.yaml", "apps/x.yaml", "capabilities/c.md"):
            self.assertEqual(ap.violations(raw("100644", "M", f), P), [], f)

    def test_broker_yaml_root_files_ci_and_removed_areas_fail(self):
        for f in ("deploy/broker.yaml", "README.md", ".github/workflows/x.yml", "tools/x.py", "egress/workspace.toml", "generated/x"):
            self.assertEqual(len(ap.violations(raw("100644", "M", f), P)), 1, f)

    def test_rename_counts_its_source(self):
        self.assertEqual(len(ap.violations(raw("100644", "R100", "deploy/broker.yaml", "apps/broker.yaml"), P)), 1)

    def test_symlink_and_submodule_are_denied_by_type(self):
        self.assertEqual(len(ap.violations(raw("120000", "A", "apps/link"), P)), 1)
        self.assertEqual(len(ap.violations(raw("160000", "A", "apps/sub"), P)), 1)

    def test_listed_paths_come_from_the_policy_and_the_floor_holds(self):
        pol = "write:\n  push:\n    policy:\n      paths: [apps/**, deploy/broker.yaml, tools/**]\n"
        self.assertEqual(ap.allowed_paths(pol), ["apps/**"])
        self.assertEqual(ap.allowed_paths("write: {}\n"), ap.DEFAULT)


if __name__ == "__main__":
    unittest.main()
