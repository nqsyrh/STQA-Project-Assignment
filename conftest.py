"""
Root conftest: fixtures shared by every suite + a small results recorder.

Independence rules (Test Plan section 5):
  * every test gets a brand-new temporary SQLite database;
  * the application code in ./app is imported, never modified;
  * tests do not depend on each other or on execution order.
"""
import json
import os
import re

import pytest

import qa_config as C
import qa_support as S

ROOT = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR = os.path.join(ROOT, "reports")


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture
def app_db(tmp_path):
    """(flask_app, module, db_path) with a fresh database."""
    db_path = str(tmp_path / "pytodo_test.db")
    flask_app, mod = S.load_app(db_path)
    return flask_app, mod, db_path


@pytest.fixture
def app(app_db):
    return app_db[0]


@pytest.fixture
def client(app):
    """Logged-out client."""
    return app.test_client()


@pytest.fixture
def user1(app):
    """Client logged in as qa_user1."""
    c = app.test_client()
    S.signup(c, C.USER1)
    return c


@pytest.fixture
def user2(app):
    """Client logged in as qa_user2."""
    c = app.test_client()
    S.signup(c, C.USER2)
    return c


# ---------------------------------------------------------------------------
# Markers and result recording
# ---------------------------------------------------------------------------
def pytest_configure(config):
    config.addinivalue_line("markers", "defect(id): known defect this test confirms when it fails")
    config._qa_results = {}


def _case_id(item):
    m = re.search(r"test_(tc_[a-z]+_\d{3}|at_\d{3})", item.name)
    return m.group(1).upper().replace("_", "-") if m else None


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    cid = _case_id(item)
    if not cid:
        return
    marker = item.get_closest_marker("defect")
    if marker:
        item.user_properties.append(("defect", marker.args[0]))
    res = item.config._qa_results
    if rep.when == "setup" and rep.failed:
        res[cid] = {"status": "Blocked", "detail": str(rep.longrepr)[-400:]}
    elif rep.when == "call":
        status = "Pass" if rep.passed else "Fail"
        detail = ""
        if rep.failed:
            msg = getattr(rep.longrepr, "reprcrash", None)
            detail = msg.message if msg else str(rep.longrepr)[-400:]
        res[cid] = {"status": status, "detail": detail,
                    "defect": marker.args[0] if marker else ""}


def pytest_sessionfinish(session, exitstatus):
    res = getattr(session.config, "_qa_results", {})
    if not res or hasattr(session.config, "workerinput"):
        return
    os.makedirs(REPORT_DIR, exist_ok=True)
    path = os.path.join(REPORT_DIR, "results.json")
    old = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            old = json.load(fh)
    old.update(res)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(old, fh, indent=2, sort_keys=True)
