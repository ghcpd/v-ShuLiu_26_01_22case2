# metrics-dashboard-dep-upgrade

This repository contains a small metrics demo used for a **Task / maintenance / Dependency upgrade** exercise.

The business logic (under `app/`) loads a list of numbers, computes basic statistics, and renders a short text report. That behavior is stable and should not change.

## Original Problems

The project was stuck between a **legacy** dependency set (pandas==1.3.5, rich==10.16.2) and a desired **target** set (pandas>=2.0,<3.0, rich>=13.0.0,<14.0.0). Versions were inconsistent across files, helper scripts only understood legacy pins, and there was no single reliable way to set up a fresh environment.

## Solution

- **Normalized dependencies**: Updated `requirements.txt` to target versions, set active profile to "target" in `settings.json`.
- **Unified installation**: Created `scripts/install_deps.py` that reads the active profile from settings and installs accordingly.
- **Upgrade verification**: Updated `scripts/upgrade_check.py` to check if installed versions satisfy target specs.
- **Build verification**: Updated `scripts/build_project.py` to verify imports and dependencies.
- **Test runner**: Fixed `run_tests.py` to return correct exit codes without custom banners.
- **Tests**: Added comprehensive tests for business logic and dependency management.

## Setup

1. Create a virtual environment: `python -m venv .venv`
2. Activate it: `.venv\Scripts\activate` (Windows)
3. Install dependencies: `python scripts/install_deps.py`
4. Verify setup: `python scripts/build_project.py`
5. Check upgrade status: `python scripts/upgrade_check.py`

## Running Tests

Run all tests: `python run_tests.py`

This will use pytest if available, otherwise unittest. Exit code 0 means all tests passed.

## Key Changes

- `requirements.txt`: Updated to target pandas and rich versions.
- `config/settings.json`: Changed active_profile to "target".
- `scripts/install_deps.py`: New unified installer based on profile.
- `scripts/upgrade_check.py`: Now checks version compatibility.
- `scripts/build_project.py`: Verifies dependencies and imports.
- `run_tests.py`: Fixed exit codes and removed custom banners.
- `tests/`: Added meaningful tests for app functions and dependency scripts.
