# dep_upgrade_case_001 – metrics-dashboard-dep-upgrade

This repository is a small metrics demo used for a **Task / maintenance
/ Dependency upgrade** exercise.

The business logic (under `app/`) loads a list of numbers, computes
basic statistics, and renders a short text report. That behavior is
already correct and has been preserved throughout the upgrade process.

## Original Problems

The project had several dependency management issues:

1. **Conflicting dependency definitions**: `requirements.txt` had legacy
   pinned versions (pandas==1.3.5, rich==10.16.2), while
   `requirements-dev.txt` and config files had different, incompatible
   versions.

2. **Inconsistent configuration**: JSON files under `config/` defined
   both legacy and target dependency sets, but the active profile setting
   was unclear and not properly utilized.

3. **Outdated scripts**: Helper scripts under `scripts/` only understood
   the legacy dependency set and ignored the newer target configuration.

4. **No reliable installation workflow**: There was no single, clear
   command to install or upgrade dependencies for new developers or CI.

5. **Broken test runner**: The `run_tests.py` script always exited with
   code 0 (even on failures) and printed custom success banners that
   violated testing best practices.

## Solution Overview

The dependency upgrade work addressed all these issues:

- **Normalized dependencies**: Aligned `requirements.txt` with the target
  dependency set, and made `requirements-dev.txt` reference runtime
  requirements plus test tools.

- **Updated configuration**: Changed `active_profile` in
  `config/settings.json` from "legacy" to "target" to reflect the
  upgrade.

- **Modernized scripts**: Replaced legacy-only scripts with flexible
  tools that support both legacy and target profiles, actual dependency
  checking, and proper build validation.

- **Fixed test runner**: `run_tests.py` now correctly returns exit codes
  based on test results and doesn't print custom success banners.

- **Comprehensive tests**: Added full test coverage for business logic
  and dependency management infrastructure.

## Project Structure

```
├── app/                           # Business logic (stable)
│   ├── __init__.py
│   ├── data_processing.py         # Load data, compute statistics
│   └── report.py                  # Format text reports
├── config/                        # Configuration files
│   ├── dependencies_legacy.json   # Historical dependency pins
│   ├── dependencies_target.json   # Modern dependency specifications
│   └── settings.json              # Active profile and settings
├── scripts/                       # Dependency management tools
│   ├── install_deps.py            # Modern installer (supports profiles)
│   ├── install_deps_legacy.py     # Legacy reference (deprecated)
│   ├── upgrade_check.py           # Verify target dependencies
│   └── build_project.py           # Build validation
├── tests/                         # Test suite
│   ├── test_data_processing.py    # Business logic tests
│   ├── test_report.py             # Report formatting tests
│   ├── test_dependency_management.py  # Infrastructure tests
│   └── test_placeholder.py        # Legacy placeholder
├── requirements.txt               # Runtime dependencies (target)
├── requirements-dev.txt           # Development dependencies
└── run_tests.py                   # Unified test entry point

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

#### Option 1: Install from requirements.txt (Recommended)

This installs the target (upgraded) runtime dependencies:

```powershell
python -m pip install -r requirements.txt
```

#### Option 2: Install development dependencies

For development and testing, install the dev requirements (includes runtime deps):

```powershell
python -m pip install -r requirements-dev.txt
```

#### Option 3: Use the installation script

The `install_deps.py` script provides flexible installation options:

```powershell
# Install target dependencies (default)
python scripts/install_deps.py --requirements

# Install development dependencies
python scripts/install_deps.py --dev

# Install legacy dependencies (for reference/comparison)
python scripts/install_deps.py --profile legacy

# Install target dependencies from config
python scripts/install_deps.py --profile target
```

## Running Tests

The unified test entry script is at the repository root:

```powershell
python run_tests.py
```

This script:
- Discovers and runs all tests under `tests/`
- Uses pytest when available, falls back to unittest
- Returns exit code 0 on success, non-zero on any failure
- Does not print custom success banners (success is indicated by exit code)

### Running specific tests

You can pass additional arguments to pytest:

```powershell
# Run with verbose output
python run_tests.py -v

# Run specific test file
python run_tests.py tests/test_data_processing.py

# Run with coverage
python run_tests.py --cov=app
```

## Dependency Management Workflow

### Checking Current Dependencies

Verify if the target dependencies are installed:

```powershell
python scripts/upgrade_check.py
```

This checks installed package versions against `config/dependencies_target.json`.

### Build Validation

Validate the project setup and dependencies:

```powershell
python scripts/build_project.py
```

This checks:
- That required dependencies are installed
- That core app modules can be imported

### Upgrading Dependencies

To upgrade from legacy to target dependencies:

1. Verify current state:
   ```powershell
   python scripts/upgrade_check.py
   ```

2. Install target dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Verify upgrade:
   ```powershell
   python scripts/upgrade_check.py
   ```

4. Run tests to ensure everything works:
   ```powershell
   python run_tests.py
   ```

## CI/CD Integration

For continuous integration:

```powershell
# Install dependencies
python -m pip install -r requirements-dev.txt

# Run build validation
python scripts/build_project.py

# Run tests
python run_tests.py

# Check dependency compliance
python scripts/upgrade_check.py
```

## Configuration

### Active Profile

The `config/settings.json` file specifies the active dependency profile:

```json
{
  "active_profile": "target"
}
```

Change to `"legacy"` to reference the historical dependency set.

### Dependency Definitions

- `config/dependencies_legacy.json`: Historical pinned versions
  (pandas==1.3.5, rich==10.16.2)
  
- `config/dependencies_target.json`: Modern flexible versions
  (pandas>=2.0,<3.0, rich>=13.0.0,<14.0.0)

## Development Guidelines

### Business Logic Stability

The business logic under `app/` must remain stable:
- Same inputs produce same outputs
- Statistics computation is deterministic
- Report format is unchanged

### Testing Requirements

All changes should:
- Pass all existing tests
- Add tests for new functionality
- Maintain or improve code coverage

### Dependency Changes

When updating dependencies:
1. Update both `requirements.txt` and corresponding config JSON
2. Run `upgrade_check.py` to verify consistency
3. Run full test suite to ensure compatibility
4. Update documentation if workflow changes

## License

This is a training/exercise repository for dependency upgrade practices.
