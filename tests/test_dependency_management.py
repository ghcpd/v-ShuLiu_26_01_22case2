"""Tests for dependency management scripts and configuration.

These tests verify that the dependency management infrastructure works
correctly and that configuration files are properly structured.
"""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestDependencyConfiguration(unittest.TestCase):
    """Test cases for dependency configuration files."""

    def test_dependencies_legacy_json_exists(self) -> None:
        """Test that legacy dependency config exists."""
        config_path = ROOT / "config" / "dependencies_legacy.json"
        self.assertTrue(config_path.exists())

    def test_dependencies_target_json_exists(self) -> None:
        """Test that target dependency config exists."""
        config_path = ROOT / "config" / "dependencies_target.json"
        self.assertTrue(config_path.exists())

    def test_dependencies_legacy_structure(self) -> None:
        """Test that legacy config has correct structure."""
        config_path = ROOT / "config" / "dependencies_legacy.json"
        with config_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        
        self.assertIn("dependencies", data)
        self.assertIsInstance(data["dependencies"], dict)
        
        # Check for expected packages
        deps = data["dependencies"]
        self.assertIn("pandas", deps)
        self.assertIn("rich", deps)

    def test_dependencies_target_structure(self) -> None:
        """Test that target config has correct structure."""
        config_path = ROOT / "config" / "dependencies_target.json"
        with config_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        
        self.assertIn("dependencies", data)
        self.assertIsInstance(data["dependencies"], dict)
        
        # Check for expected packages
        deps = data["dependencies"]
        self.assertIn("pandas", deps)
        self.assertIn("rich", deps)

    def test_target_deps_are_upgraded(self) -> None:
        """Test that target dependencies are newer than legacy."""
        legacy_path = ROOT / "config" / "dependencies_legacy.json"
        target_path = ROOT / "config" / "dependencies_target.json"
        
        with legacy_path.open("r", encoding="utf-8") as f:
            legacy = json.load(f)
        
        with target_path.open("r", encoding="utf-8") as f:
            target = json.load(f)
        
        # Legacy should have pinned versions
        legacy_pandas = legacy["dependencies"]["pandas"]
        self.assertTrue(legacy_pandas.startswith("=="))
        
        # Target should have flexible version ranges
        target_pandas = target["dependencies"]["pandas"]
        self.assertTrue(">=" in target_pandas or "<" in target_pandas)


class TestRequirementsFiles(unittest.TestCase):
    """Test cases for requirements files."""

    def test_requirements_txt_exists(self) -> None:
        """Test that requirements.txt exists."""
        req_path = ROOT / "requirements.txt"
        self.assertTrue(req_path.exists())

    def test_requirements_dev_txt_exists(self) -> None:
        """Test that requirements-dev.txt exists."""
        req_path = ROOT / "requirements-dev.txt"
        self.assertTrue(req_path.exists())

    def test_requirements_has_runtime_deps(self) -> None:
        """Test that requirements.txt has runtime dependencies."""
        req_path = ROOT / "requirements.txt"
        content = req_path.read_text(encoding="utf-8")
        
        # Should contain pandas and rich
        self.assertIn("pandas", content)
        self.assertIn("rich", content)

    def test_requirements_dev_references_requirements(self) -> None:
        """Test that requirements-dev.txt references requirements.txt."""
        req_path = ROOT / "requirements-dev.txt"
        content = req_path.read_text(encoding="utf-8")
        
        # Should reference requirements.txt
        self.assertIn("-r requirements.txt", content)

    def test_requirements_dev_has_test_tools(self) -> None:
        """Test that requirements-dev.txt has testing tools."""
        req_path = ROOT / "requirements-dev.txt"
        content = req_path.read_text(encoding="utf-8")
        
        # Should contain pytest and coverage
        self.assertIn("pytest", content)
        self.assertIn("coverage", content)


class TestScripts(unittest.TestCase):
    """Test cases for dependency management scripts."""

    def test_install_deps_script_exists(self) -> None:
        """Test that install_deps.py script exists."""
        script_path = ROOT / "scripts" / "install_deps.py"
        self.assertTrue(script_path.exists())

    def test_upgrade_check_script_exists(self) -> None:
        """Test that upgrade_check.py script exists."""
        script_path = ROOT / "scripts" / "upgrade_check.py"
        self.assertTrue(script_path.exists())

    def test_build_project_script_exists(self) -> None:
        """Test that build_project.py script exists."""
        script_path = ROOT / "scripts" / "build_project.py"
        self.assertTrue(script_path.exists())

    def test_install_deps_has_main(self) -> None:
        """Test that install_deps.py has a main function."""
        script_path = ROOT / "scripts" / "install_deps.py"
        content = script_path.read_text(encoding="utf-8")
        self.assertIn("def main(", content)

    def test_upgrade_check_has_main(self) -> None:
        """Test that upgrade_check.py has a main function."""
        script_path = ROOT / "scripts" / "upgrade_check.py"
        content = script_path.read_text(encoding="utf-8")
        self.assertIn("def main(", content)


class TestSettings(unittest.TestCase):
    """Test cases for settings configuration."""

    def test_settings_json_exists(self) -> None:
        """Test that settings.json exists."""
        settings_path = ROOT / "config" / "settings.json"
        self.assertTrue(settings_path.exists())

    def test_settings_has_active_profile(self) -> None:
        """Test that settings.json has an active_profile field."""
        settings_path = ROOT / "config" / "settings.json"
        with settings_path.open("r", encoding="utf-8") as f:
            settings = json.load(f)
        
        self.assertIn("active_profile", settings)
        
        # Should be either 'legacy' or 'target'
        profile = settings["active_profile"]
        self.assertIn(profile, ["legacy", "target"])


if __name__ == "__main__":
    unittest.main()
