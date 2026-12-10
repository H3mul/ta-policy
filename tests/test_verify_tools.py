"""tools/verify_tools.py: each approved tool is installed once; one failure fails the run and names the tool."""
import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

HERE = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("verify_tools", HERE / "tools" / "verify_tools.py")
vt = importlib.util.module_from_spec(spec)
sys.modules["verify_tools"] = vt
spec.loader.exec_module(vt)

BROKER = {"schema": 1, "kind": "GitBroker", "metadata": {"name": "default"},
          "grants": {"read": {"enabled": True, "ttl": "1h"},
                     "push": {"enabled": True, "ci_read": False, "allowed_refs": ["ta/**"], "denied_refs": [], "allow_force": False, "allow_delete": False,
                              "limits": {"per_repo_per_day": 1, "per_day": 2, "max_concurrent": 1}}},
          "notify": {"events": ["pr_open"]}}


def tree(root: pathlib.Path, *tools: dict) -> pathlib.Path:
    (root / "brokers").mkdir(parents=True)
    (root / "brokers" / "git.yaml").write_text(yaml.safe_dump(BROKER))
    (root / "workspace-tools").mkdir()
    for t in tools:
        (root / "workspace-tools" / f"{t['metadata']['name']}.yaml").write_text(yaml.safe_dump(t))
    return root


def tool(name, tool_name, version="1.0.0"):
    return {"schema": 1, "kind": "WorkspaceTool", "metadata": {"name": name}, "pin": {"backend": "aqua", "tool": tool_name, "version": version}}


class Verify(unittest.TestCase):
    def test_no_tools_is_nothing_to_do(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(vt.verify(tree(pathlib.Path(d))), 0)

    def test_every_tool_is_installed_without_scripts_and_a_failure_fails_the_run(self):
        calls = []

        def run(cmd, env, **kw):
            calls.append((cmd, env["NPM_CONFIG_IGNORE_SCRIPTS"], env["PIP_ONLY_BINARY"]))
            return subprocess.CompletedProcess(cmd, 1 if "bad/tool" in cmd[2] else 0, "", "no such version")
        with tempfile.TemporaryDirectory() as d:
            t = tree(pathlib.Path(d), tool("good", "a/good"), tool("bad", "bad/tool"))
            self.assertEqual(vt.verify(t, run), 1)
        self.assertEqual([c[0] for c in calls], [["mise", "install", "aqua:a/good"], ["mise", "install", "aqua:bad/tool"]])
        self.assertTrue(all(c[1:] == ("true", ":all:") for c in calls))


if __name__ == "__main__":
    unittest.main()
