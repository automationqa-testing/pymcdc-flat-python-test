# pymcdc-flat-python-test

Minimal **flat-layout** Python repository for validating [TDL-113](https://testable.atlassian.net/browse/TDL-113) in Testable: pymcdc must discover and analyse production modules in the **repository root** (no `src/`, `app/`, or package directory).

## Layout

```text
pymcdc-flat-python-test/
├── business.py
├── helpers.py
├── calculator.py
├── test_business.py
├── pyproject.toml
├── .python-version
├── pytest.ini
└── README.md
```

## What the scanner should see (coverage preview / branch assessment)

After connect + branch **`python_pymcdc`** + re-sync, the profile rows should **not** stay on `-`:

| Field | Expected source | Expected value (approx.) |
|-------|-----------------|---------------------------|
| **Build type** | `pyproject.toml` `[build-system]` | **setuptools** / pip |
| **Language** | Root `*.py` modules | **Python** |
| **Language version** | `requires-python` + `.python-version` | **3.12.11** (or 3.12.x) |
| **Project type** | PEP 621 project + setuptools backend | **setuptools** (or equivalent) |
| **Repository size** | Walk of tracked files | Small (KB range, not `-`) |
| **Files** | File inventory from the same walk | Count of repo files (not `-`) |

Production modules stay in the **repository root** (flat layout); metadata lives in standard project files only.

## Purpose

| Check | Expectation |
|-------|-------------|
| File discovery | pymcdc analyses root modules: `business.py`, `helpers.py`, `calculator.py` |
| Exclusions | `test_business.py` is a test file, not the sole analysis target |
| MC/DC | Multiple `if`/`else` and boolean conditions for meaningful `total` > 0 in `pymcdc.json` |

## Testable whitebox (dev)

1. Repository: `https://github.com/automationqa-testing/pymcdc-flat-python-test`
2. Branch: **`python_pymcdc`** (or `main` after merge)
3. Scan type: **Whitebox**
4. After the run, open the **pymcdc** task and inspect **`pymcdc.json`**:
   - **PASS (flat support):** `files[].path` includes root `business.py`, `helpers.py`, `calculator.py`; `status` is `OK` and `total` > 0 when tests can run.

## Local smoke test

```bash
python -m pip install -e ".[dev]"
pytest -q
```

Python **3.12**; application modules have no runtime dependencies beyond the stdlib.

## Branch `python-fastsuit` (TDL-116 check 6)

| Item | Value |
|------|--------|
| **Purpose** | Fast pytest baseline (&lt;15s) with cosmic-ray mutants on `app/` |
| **Branch** | **`python-fastsuit`** |
| **Config** | Repo-root `cosmic-ray.toml` (`module-path = "app"`) |
| **Tests** | `test_business.py` + `tests/test_core.py` |

Root `business.py` / `helpers.py` / `calculator.py` stay for **pymcdc** (flat layout). Cosmic-ray targets the small **`app`** package so `init` gets work items.

Whitebox on **dev** after the TDL-116 fix; expect `cosmic_ray.json` with `baseline_seconds` &lt; 15 and `per_mutant_timeout_seconds` = 15.

## Related

- Networkx run covers the **package layout** acceptance path for TDL-113.
- This repo covers **condition 4**: flat repository (modules in the top folder) is still analysed.