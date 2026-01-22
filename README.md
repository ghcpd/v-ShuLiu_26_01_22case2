# dep_upgrade_case_001 – metrics-dashboard-dep-upgrade

This repository is a small metrics demo used for a **Task / maintenance
/ Dependency upgrade** exercise.

The business logic (under `app/`) loads a list of numbers, computes
basic statistics, and renders a short text report. That behavior is
already correct and should not change as part of the task.

However, dependency management around this code has become messy:

- There were conflicting dependency definitions in `requirements.txt`,
  `requirements-dev.txt`, and JSON files under `config/`, which has been
  normalized (see below).
- Scripts under `scripts/` only understood the legacy dependency set and
  ignored the newer target configuration; new helper utilities now
  provide a modern, testable interface.
- A clear workflow for installing/upgrading dependencies (for local
  development and CI) is provided via scripts and well-known requirements
  files such as `requirements.txt` (target) and `requirements-legacy.txt`.
- The unified test runner `run_tests.py` has been fixed to use `pytest`
  when available and to fall back to `unittest` while returning proper
  exit codes. It no longer emits custom success banners.

The solving model is expected to:

- Design a clear dependency-upgrade story from the legacy set to the
  target set.
- Clean up or replace the helper scripts under `scripts/`.
- Implement a robust unified test entry script in the repository root.
- Keep the observable business behavior of the app unchanged.

What changed (summary)

- **Dependency files:** `requirements.txt` now matches `config/dependencies_target.json` and
  `requirements-legacy.txt` preserves previous pins for reference.
- **Installer utilities:** `scripts/install_deps.py` provides functions to
  generate install commands and to write requirements from config. The old
  `install_deps_legacy.py` remains as a compatibility shim but delegates
  to the new helpers.
- **Upgrade check:** `scripts/upgrade_check.py` now validates that
  `requirements.txt` matches `config/dependencies_target.json` (best-effort).
- **Tests:** added unit tests for `app/` and for the dependency helper
  functions under `tests/`.

Usage

- To set up a development environment:

  - Install dev/test tools: `python -m pip install -r requirements-dev.txt`
  - Make `requirements.txt` reflect the target by running:
    `python -m scripts.install_deps` (writes `requirements.txt`).
- To run tests: `python run_tests.py` (uses `pytest` if available, otherwise `unittest`).

Developer commands

- Write `requirements.txt` from `config/dependencies_target.json`:
  `python -m scripts.install_deps`
- Check whether the current `requirements.txt` matches the target:
  `python -m scripts.upgrade_check` (exit code 0 == matches). 
- Show the target dependency set in the build script (no real build):
  `python -m scripts.build_project`

