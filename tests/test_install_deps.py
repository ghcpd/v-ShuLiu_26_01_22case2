from pathlib import Path
from scripts.install_deps import read_config, generate_install_command


def test_read_target_config():
    root = Path(__file__).resolve().parents[1]
    cfg = root / "config" / "dependencies_target.json"
    deps = read_config(cfg)
    assert "pandas" in deps
    assert "rich" in deps


def test_generate_install_command():
    deps = {"pandas": ">=2.0,<3.0", "rich": ">=13.0.0,<14.0.0"}
    cmd = generate_install_command(deps)
    assert cmd[0:2] == ["pip", "install"]
    assert "pandas>=2.0,<3.0" in cmd
    assert "rich>=13.0.0,<14.0.0" in cmd
