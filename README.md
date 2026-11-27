# PyTodo Pro – Independent QA Evaluation

**TEB3433 / TFB3433 Software Testing and Quality Assurance · Group Project · September 2026 · Universiti Teknologi PETRONAS**
Lecturer: Dr. Abdullateef Oluwagbemiga Balogun

We acted as an independent Software Quality Assurance team. We **did not modify** PyTodo Pro. We tested an unmodified copy, and every automated test uses a fresh temporary database.

| Member | Student ID | Coordination role |
|---|---|---|
| Nureen Nellysha Binti Norazizi | 22006973 | QA / Test Lead |
| Nurul Afiqah Insyirah Binti Abu | 22002020 | Test Design Coordinator |
| Shervona Faith Julian | 22006681 | Automation / Tool Coordinator |
| Nur Syafiqah Binti Mohd Nor Fadzil | 22005709 | Defect & Metrics Coordinator |

Programme: Information Technology

## Results at a glance

| Planned | Executed | Passed | Failed | Not run | Pass rate | Defects (Crit / Major / Mod / Minor) |
|---|---|---|---|---|---|---|
| 184 | 180 (97.8%) | 128 | 52 | 4 | 71.1% | 26 (5 / 5 / 7 / 9) |

**Verdict: not ready for release.** The release criterion (no open Critical defects) is not met. Five Critical defects are open: cross-user delete, SQL injection, stored XSS, invalid-date crash, and a hard-coded secret with debug mode on. See `08_Final_QA_Report/`.

## Repository structure (as suggested in the brief)

| Folder | Brief week | What is inside |
|---|---|---|
| `01_Black_Box/` | Week 1 | Feature inventory, risk matrix, EP/BVA/decision-table/state-transition design, 49 test cases, `test_black_box.py` |
| `02_White_Box_Coverage/` | Week 2 | Unit selection, control-flow graph, V(G), basis paths, 29 unit tests, coverage interpretation |
| `03_Special_Testing/` | Week 3 | GUI checklist, usability (LEMES), WCAG 2.1 findings, compatibility matrix, screenshot and axe scripts |
| `04_Web_API/` | Week 4 | Web scenarios, 46 API tests, request data, expected vs actual, UI vs API comparison |
| `05_Security_Performance/` | Week 5 | STRIDE table, 14 security tests, Locust workload, performance report |
| `06_Automation_Regression/` | Week 6 | Automation candidates, Selenium Page Object Model, manual-to-automated map, regression suite, reflection |
| `07_Test_Management/` | Week 7 | Test plan and strategy (IEEE 829), master test repository, RTM, defect log, risk register, execution status |
| `08_Final_QA_Report/` | Week 8 | Final QA report (.docx), metrics, charts, residual risk |
| `09_Presentation/` | Week 9 | Slide outline, live-demo script, standards (ISO/IEC 25010, CI/CD, Agile/DevOps) |
| `tools/` | — | Test catalogue (single source of truth) and the scripts that rebuild every document |
| `.github/workflows/qa.yml` | Week 9 | CI/CD pipeline with quality gates |
| `app/` | — | The **unmodified** PyTodo Pro supplied by the lecturer (SHA-256 recorded) |
| `Brief_Alignment_Checklist.md` | all | Brief requirement → file map, and what is left for the team to do |

## Setup

Python 3.11+ (we used 3.13), Chrome (or Edge or Firefox) for the UI tests.

```bash
git clone <this repo> && cd PyTodo-Pro-QA
python -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r app/requirements.txt -r requirements-test.txt
pytest test_setup_check.py -v                            # checks qa_config.py matches your app copy
```

If `test_setup_check.py` reports a wrong route, field name or JSON key, fix it in **`qa_config.py`** only. Every suite reads its routes, field names and JSON keys from that file.

## Verified run

On 27 Nov 2026 the full non-UI suite was run on the unmodified app in `app/`: **137 tests, 100 pass, 37 fail**, exactly the defects in the report. Statement coverage: helpers.py 100%; app.py misses only lines 242, 266, 375, 481 and 482. Logs, JUnit XML, environment and file hashes: `07_Test_Management/Execution_Evidence/`. Screenshots from the real app: `03_Special_Testing/screenshots/`.

## Running the tests

| Command | What runs | Expected today |
|---|---|---|
| `pytest -m "not ui"` | black-box, white-box, API, security (137 tests) | **100 pass, 37 fail** – each failure is a known, confirmed defect |
| `pytest -m unit` | white-box unit tests (29) | 26 pass, 3 fail |
| `pytest -m regression` | focused regression suite (52) | 28 pass, 24 fail |
| `pytest -m ui` | Selenium AT-001..010 (start the app first: `cd app && python app.py`) | 7 pass, 3 fail |
| `BROWSER=edge pytest -m smoke` | compatibility smoke set (TC-COMP-002..005) | — |
| `pytest 02_White_Box_Coverage --cov=app --cov=helpers --cov-branch --cov-report=html:02_White_Box_Coverage/coverage_html` | coverage | helpers.py 100% / 100% |
| `bash 05_Security_Performance/performance/run_performance.sh` | Locust load levels 1/10/25/50 + stress 100 | see performance report |
| `bash tools/run_all.sh` | everything non-UI, then rebuilds all spreadsheets, RTM and metrics | — |
| `python tools/capture_evidence.py` | screenshots of every page at 3 sizes from the real app (needs Chrome) | — |
| `python tools/statement_coverage.py` | statement coverage without pytest-cov | helpers 100% |

Failing tests are **expected**. Each one asserts the *correct* behaviour from the requirements and is tagged `@pytest.mark.defect("DEF-xxx")`. After the developers fix a defect, the same test becomes its confirmation test.

## Traceability in one sentence

Every test case ID (e.g. `TC-BB-010`) is the same in the catalogue, the test function (`test_tc_bb_010`), the spreadsheets, the RTM, the defect log and the report. `tools/build_documents.py` regenerates all of them from `tools/test_catalogue.py` and the latest `reports/results.json`.

## Tools

PyTest 8+, Flask test client, pytest-cov / coverage.py, Selenium 4 (Page Object Model), axe-core, Locust, openpyxl, GitHub Actions.
