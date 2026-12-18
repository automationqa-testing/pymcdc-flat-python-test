# pymcdc-flat-python-test

Minimal **flat-layout** Python repository for validating [TDL-113](https://testable.atlassian.net/browse/TDL-113) in Testable: pymcdc must discover and analyse production modules in the **repository root** (no `src/`, `app/`, or package directory).

## Layout

```text
pymcdc-flat-python-test/
├── business.py       # age / order eligibility decisions
├── helpers.py          # payment and cart validation
├── calculator.py       # score and shipping branches
├── test_business.py    # pytest (must not be the only files pymcdc sees)
└── README.md
```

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
python -m pytest test_business.py -q
```

Python **3.12**; no third-party dependencies required for the application modules (pytest only needed locally for the test file).

## Related

- Networkx run covers the **package layout** acceptance path for TDL-113.
- This repo covers **condition 4**: flat repository (modules in the top folder) is still analysed.