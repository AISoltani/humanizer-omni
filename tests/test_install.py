import json
import os
import subprocess
import sys
import tempfile
import unittest

from helpers import ROOT


class InstallerTests(unittest.TestCase):
    def run_install(self, home, *args):
        env = dict(os.environ, HOME=home, USERPROFILE=home, PATH="/usr/bin:/bin")
        return subprocess.run([sys.executable, os.path.join(ROOT, "install.py"), *args], capture_output=True, text=True, env=env)

    def test_install_upgrade_uninstall(self):
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, ".claude"))
            os.makedirs(os.path.join(home, ".gemini"))
            cfg = os.path.join(home, ".gemini", "settings.json")
            with open(cfg, "w") as fh:
                json.dump({"theme": "dark", "mcpServers": {"other": {"command": "x"}}}, fh)
            p = self.run_install(home, "--mcp", "--cli")
            self.assertEqual(p.returncode, 0, p.stderr)
            skill = os.path.join(home, ".claude", "skills", "humanizer-omni", "SKILL.md")
            self.assertTrue(os.path.exists(skill))
            self.assertTrue(os.path.exists(os.path.join(home, ".gemini", "skills", "humanizer-omni", "scripts", "hz.py")))
            data = json.load(open(cfg))
            self.assertEqual(data["theme"], "dark")
            self.assertIn("other", data["mcpServers"])
            self.assertIn("humanizer-omni", data["mcpServers"])
            self.assertIn("upgraded", self.run_install(home).stdout)
            p = self.run_install(home, "--uninstall")
            self.assertFalse(os.path.exists(skill))
            self.assertNotIn("humanizer-omni", json.load(open(cfg))["mcpServers"])

    def test_never_touches_a_foreign_folder(self):
        with tempfile.TemporaryDirectory() as home:
            foreign = os.path.join(home, ".claude", "skills", "humanizer-omni")
            os.makedirs(foreign)
            with open(os.path.join(foreign, "SKILL.md"), "w") as fh:
                fh.write("---\nname: something-else\n---\n")
            p = self.run_install(home)
            self.assertIn("skipped", p.stdout)
            self.assertIn("something-else", open(os.path.join(foreign, "SKILL.md")).read())


if __name__ == "__main__":
    unittest.main()
