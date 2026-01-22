from pathlib import Path
from scripts.upgrade_check import check_upgrade


def test_check_upgrade_matches_target(tmp_path: Path):
    root = Path(__file__).resolve().parents[1]
    target_cfg = root / "config" / "dependencies_target.json"
    # create a tmp requirements that matches the target config
    req = tmp_path / "requirements.txt"
    req.write_text("pandas>=2.0,<3.0\nrich>=13.0.0,<14.0.0\n", encoding="utf-8")
    assert check_upgrade(target_cfg, req) is True


def test_check_upgrade_fails_on_legacy(tmp_path: Path):
    root = Path(__file__).resolve().parents[1]
    target_cfg = root / "config" / "dependencies_target.json"
    req = tmp_path / "requirements.txt"
    req.write_text("pandas==1.3.5\nrich==10.16.2\n", encoding="utf-8")
    assert check_upgrade(target_cfg, req) is False
