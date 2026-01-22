# dep_upgrade_case_001 – metrics-dashboard-dep-upgrade

This repository is a small metrics demo used for a **Task / maintenance / Dependency upgrade** exercise.

## Overview

The business logic (under `app/`) loads a list of numbers, computes basic statistics, and renders a short text report. That behavior is already correct and should not change as part of the task.

This project demonstrates a complete modernization of dependency management following best practices for:
- Separating runtime and development dependencies
- Providing clear legacy-to-target upgrade paths
- Normalizing configuration across files (JSON, requirements.txt)
- Offering reliable helper scripts for installation and verification
- Implementing a robust unified test entry point

## Problem Statement (Original)

Before this upgrade, dependency management was messy:

- Conflicting dependency definitions in `requirements.txt`, `requirements-dev.txt`, and JSON files under `config/`
- Scripts under `scripts/` only understood the legacy dependency set
- No single, reliable command to install or upgrade dependencies
- The unified test runner `run_tests.py` violated several requirements (printed custom banners, wrong exit codes)

## Solution: Unified Dependency Management

### Dependency Sets

#### Legacy (Historical)
```json
{
  "python": ">=3.8,<3.12",
  "runtime": {
    "pandas": "==1.3.5",
    "rich": "==10.16.2"
  }
}
```

#### Target (Modern)
```json
{
  "python": ">=3.8",
  "runtime": {
    "pandas": ">=2.0,<3.0",
    "rich": ">=13.0.0,<14.0.0"
  }
}
```

### Files Structure

```
config/
├── dependencies_legacy.json    # Historical pins (reference only)
├── dependencies_target.json    # Modern pins (recommended)
└── settings.json              # Application settings

app/
├── __init__.py
├── data_processing.py         # Load numbers, compute statistics
└── report.py                  # Format text report

scripts/
├── install_deps_legacy.py     # Show install commands for both sets
├── upgrade_check.py           # Check which set is installed
└── build_project.py           # Verify environment + run tests

tests/
├── __init__.py
└── test_placeholder.py        # Comprehensive test suite

requirements.txt               # Runtime deps (target)
requirements-dev.txt           # Dev/test deps + runtime (target)
run_tests.py                   # Unified test entry point
```

## Quick Start

### For Local Development

1. **Clone/set up the repo**
   ```bash
   cd metrics-dashboard-dep-upgrade
   ```

2. **Install development dependencies** (includes runtime)
   ```bash
   python -m pip install -r requirements-dev.txt
   ```

3. **Run the test suite**
   ```bash
   python run_tests.py
   ```

### For CI/Production

1. **Install runtime dependencies only**
   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Verify the installation matches target set**
   ```bash
   python scripts/upgrade_check.py
   ```

## Usage Guide

### Installing Dependencies

#### Option A: Use requirements files (recommended)
```bash
# Runtime only
python -m pip install -r requirements.txt

# Development/test (includes runtime)
python -m pip install -r requirements-dev.txt
```

#### Option B: Use helper script (shows all options)
```bash
python scripts/install_deps_legacy.py
```

### Running Tests

**Unified test entry script** (runs via pytest if available, falls back to unittest):
```bash
python run_tests.py
```

Features:
- Discovers all tests under `tests/` (including subdirectories)
- Returns exit code 0 only on success, non-zero on failure
- No custom success banners (standard test framework output)
- Works in environments with or without pytest

### Checking Upgrade Status

```bash
python scripts/upgrade_check.py
```

Output indicates:
- **✓ TARGET set**: Environment matches modern/recommended versions
- **⚠ LEGACY set**: Environment uses historical pins (consider upgrading)
- **✗ NEITHER**: Environment is inconsistent

### Building/Verifying Project

```bash
python scripts/build_project.py
```

Performs:
1. Displays target dependency configuration
2. Verifies all required packages can be imported
3. Runs app sanity check with default data
4. Executes full test suite

## Dependency Upgrade Strategy

### From Legacy to Target

1. **Install target runtime dependencies**
   ```bash
   python -m pip install -r requirements.txt --upgrade
   ```

2. **Verify installation**
   ```bash
   python scripts/upgrade_check.py
   ```

3. **Run tests to ensure behavior is unchanged**
   ```bash
   python run_tests.py
   ```

### Configuration Alignment

All dependency configurations are now normalized:
- `requirements.txt` → runtime only (target)
- `requirements-dev.txt` → runtime + dev/test tools (target)
- `config/dependencies_legacy.json` → historical reference
- `config/dependencies_target.json` → modern recommended

### Breaking Changes

Upgrading from legacy to target:
- **pandas**: 1.3.5 → >=2.0,<3.0
  - New major version; review pandas API changes if needed
  - Application code verified to work with both versions
- **rich**: 10.16.2 → >=13.0.0,<14.0.0
  - Minor version upgrade; backward compatible in typical usage

Application behavior (statistics, report format) is identical across versions.

## Project Contents

### Business Logic (`app/`)

#### `data_processing.py`
- `load_numbers(path)` – Load floats from file (or return default dataset)
- `compute_statistics(values)` – Calculate count, mean, min, max

#### `report.py`
- `format_report(stats)` – Render text report (exact format is preserved)

### Test Suite (`tests/`)

Comprehensive tests covering:
- Data loading (file I/O, comments, empty lines)
- Statistics computation (empty, single, multiple values, negatives)
- Report formatting (structure, content, newlines)
- End-to-end behavior (default data, custom data)

Run with `python run_tests.py`

### Helper Scripts (`scripts/`)

#### `install_deps_legacy.py`
- Shows pip install commands for both legacy and target sets
- Recommends using requirements files

#### `upgrade_check.py`
- Compares installed packages against both dependency sets
- Uses packaging library for version spec comparison
- Returns 0 for target, 1 for legacy, 2 for inconsistent

#### `build_project.py`
- Displays target configuration
- Verifies imports (pandas, rich)
- Runs app sanity check
- Executes full test suite

## Technical Details

### Python Version Support

- **Minimum**: Python 3.8
- **Tested/Supported**: 3.8, 3.9, 3.10, 3.11
- Target set: >=3.8 (no upper bound)
- Legacy set: >=3.8,<3.12

### External Dependencies

#### Runtime
- **pandas** >=2.0,<3.0 – Data manipulation (no longer used directly, but kept for example)
- **rich** >=13.0.0,<14.0.0 – Terminal output formatting (no longer used directly)

#### Development/Test
- **pytest** >=7.0.0 – Test framework (falls back to unittest)
- **coverage** >=7.0.0 – Code coverage tool

No external dependencies are imported in the current app code; they are included for extensibility and example purposes.

### No Additional Mandatory Third-Party Dependencies

The application can run with just Python stdlib. Development/test tools (pytest, coverage) are optional.

## Behavior Guarantees

The business logic behavior is preserved through the upgrade:

```python
# Example: Default data
load_numbers("/nonexistent/path")  # Returns [10.0, 20.0, 30.0, 40.0]

compute_statistics([10.0, 20.0, 30.0, 40.0])
# Returns: {count: 4, mean: 25.0, min: 10.0, max: 40.0}

format_report({count: 4, mean: 25.0, min: 10.0, max: 40.0})
# Returns:
# "Metrics summary\n--------------\ncount: 4\nmean: 25.0\nmin: 10.0\nmax: 40.0\n"
```

Same inputs → same outputs, regardless of dependency versions.

## Troubleshooting

### Tests fail after dependency upgrade
```bash
# Clear pip cache and reinstall
python -m pip cache purge
python -m pip install -r requirements-dev.txt --force-reinstall
python run_tests.py
```

### Import errors
```bash
# Verify dependencies are installed
python -c "import pandas; import rich; print('OK')"

# If not installed:
python -m pip install -r requirements-dev.txt
```

### Upgrade check shows inconsistent environment
```bash
# Clean environment and reinstall target
python -m pip install -r requirements.txt --upgrade
python scripts/upgrade_check.py
```

### upgrade_check.py fails with packaging import error
```bash
# Install packaging library (required for version spec comparison)
python -m pip install packaging
python scripts/upgrade_check.py
```

## Development Workflow

1. **Initial setup**
   ```bash
   python -m pip install -r requirements-dev.txt
   ```

2. **Make changes to app code**
   - Edit files under `app/`
   - Ensure test coverage improves

3. **Add/update tests**
   - Edit files under `tests/`
   - Ensure all tests pass

4. **Run full verification**
   ```bash
   python scripts/build_project.py
   ```

5. **Check upgrade compatibility**
   ```bash
   python scripts/upgrade_check.py
   ```

## Contributing

When modifying the app or dependencies:
- Keep the public API stable
- Ensure `run_tests.py` passes with exit code 0
- Verify behavior with `python scripts/build_project.py`
- Update tests if business logic changes
- Maintain backward compatibility across Python 3.8+

## License

This is a training/exercise repository. See LICENSE (if present) or contact the maintainer.
