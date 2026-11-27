# Compatibility and Configuration Matrix

Testing every OS × browser × screen combination is impossible, so we chose setups common among students.

| Browser / OS | Desktop 1366×768 | Tablet 768×1024 | Phone 375×812 | Test case | Status |
|---|---|---|---|---|---|
| Chrome 153 / Linux | Pass | Pass | **Fail** (DEF-023) | TC-COMP-001, TC-GUI-012–014 | Executed |
| Chrome / Windows 11 | Not Run | Not Run | Not Run | TC-COMP-002 | Pending – member laptop |
| Edge / Windows 11 | Not Run | Not Run | Not Run | TC-COMP-003 | Pending – member laptop |
| Firefox / Windows 11 | Not Run | Not Run | Not Run | TC-COMP-004 | Pending – member laptop |
| Safari / macOS | Not Run | Not Run | Not Run | TC-COMP-005 | Not possible – no member owns a Mac (residual risk R-10) |

## How to complete the pending runs (about 10 minutes per browser)

```bash
cd app && python app.py                       # terminal 1
BROWSER=chrome  HEADLESS=0 pytest -m smoke    # TC-COMP-002 (Windows)
BROWSER=edge    HEADLESS=0 pytest -m smoke    # TC-COMP-003
BROWSER=firefox HEADLESS=0 pytest -m smoke    # TC-COMP-004
```

The smoke set is AT-001, AT-003, AT-005, AT-007 and AT-009 (register, login/logout, complete/reopen, filter, dashboard). Screenshots are saved to `06_Automation_Regression/evidence/screenshots/`. Then update the status of TC-COMP-00x in `tools/test_catalogue.py` and run `python tools/build_documents.py`.
