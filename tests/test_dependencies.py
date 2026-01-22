"""Tests for dependency management scripts."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestDependencyManagement(unittest.TestCase):
    def test_config_files_exist(self) -> None:
        """Test that config files exist."""
        legacy = ROOT / "config" / "dependencies_legacy.json"
        target = ROOT / "config" / "dependencies_target.json"
        settings = ROOT / "config" / "settings.json"

        self.assertTrue(legacy.exists())
        self.assertTrue(target.exists())
        self.assertTrue(settings.exists())

    def test_settings_active_profile(self) -> None:
        """Test that active profile is set to target."""
        settings = ROOT / "config" / "settings.json"
        with settings.open("r", encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(data["active_profile"], "target")

    def test_target_dependencies_format(self) -> None:
        """Test that target dependencies are in correct format."""
        target = ROOT / "config" / "dependencies_target.json"
        with target.open("r", encoding="utf-8") as f:
            data = json.load(f)

        deps = data["dependencies"]
        self.assertIn("pandas", deps)
        self.assertIn("rich", deps)
        # Check they are ranges, not pins
        self.assertTrue(deps["pandas"].startswith(">="))
        self.assertTrue(deps["rich"].startswith(">="))

    def test_upgrade_check_script_runs(self) -> None:
        """Test that upgrade_check.py runs without error."""
        script = ROOT / "scripts" / "upgrade_check.py"
        result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
        # Should return 0 since we have target deps installed
        self.assertEqual(result.returncode, 0)

    def test_build_script_runs(self) -> None:
        """Test that build_project.py runs without error."""
        script = ROOT / "scripts" / "build_project.py"
        result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()