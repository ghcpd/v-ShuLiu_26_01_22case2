# dep_upgrade_case_001 – metrics-dashboard-dep-upgrade

This repository is a small metrics demo used for a **Task / maintenance
/ Dependency upgrade** exercise.

The business logic (under `app/`) loads a list of numbers, computes
basic statistics, and renders a short text report. That behavior is
already correct and should not change as part of the task.

However, dependency management around this code has become messy:

- There are conflicting dependency definitions in `requirements.txt`,
  `requirements-dev.txt`, and JSON files under `config/`.
- Scripts under `scripts/` only understand the legacy dependency set
  and ignore the newer target configuration.
- There is no single, reliable command to install or upgrade
  dependencies for new machines or CI.
- The unified test runner `run_tests.py` is only a baseline: it prints
  a custom success banner and mishandles exit codes.

The solving model is expected to:

- Design a clear dependency-upgrade story from the legacy set to the
  target set.
- Clean up or replace the helper scripts under `scripts/`.
- Implement a robust unified test entry script in the repository root.
- Keep the observable business behavior of the app unchanged.
