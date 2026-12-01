"""Monitor progress toward decision thresholds."""
import pytest
from fxengine.learn import monitor as MON
from fxengine.live import db as DB


@pytest.fixture
def conn(tmp_path):
    return DB.connect(tmp_path / "e.db")


def _add(conn, typ, pair, net_r, tag):
    """One finished live trade: a setup row and its outcome, joined on the same run_id."""
    rid = f"live-{typ}-{pair}-{tag}"
    conn.execute("INSERT INTO setups(run_id,created_at,expires_at,pair,type,tf,day,record) VALUES(?,?,?,?,?,?,?,'{}')",
                 (rid, "2026-01-01T10:00:00+00:00", "2026-01-01T18:00:00+00:00", pair, typ, "H1", "2026-01-01"))
    conn.execute("INSERT INTO outcomes(run_id,reason,net_r) VALUES(?,?,?)", (rid, "TARGET" if net_r > 0 else "STOP", net_r))
    conn.commit()


def test_progress_empty(conn):
    assert MON.progress(conn) == {}


def test_progress_accumulating(conn):
    for i in range(12):
        _add(conn, "asia_breakout", "EURUSD", -0.1, i)
    asia = MON.progress(conn)["asia_breakout"]
    assert asia["n"] == 12
    assert asia["to_judge"] == 3
    assert asia["to_decide"] == 18
    assert asia["current_status"] == "LEARNING"


def test_progress_at_decision_point(conn):
    for i in range(30):
        _add(conn, "trend_pullback", "GBPUSD", 0.05 if i < 20 else -0.15, i)
    trend = MON.progress(conn)["trend_pullback"]
    assert trend["n"] == 30
    assert trend["to_judge"] == 0
    assert trend["to_decide"] == 0
    assert trend["current_status"] in ("NEUTRAL", "CONFIRMED")


def test_summary_text_no_trades(conn):
    assert "No live trades yet" in MON.summary_text(conn)


def test_summary_text_mixed(conn):
    for i in range(10):
        _add(conn, "asia_breakout", "EURUSD", 0.0, f"a{i}")
    for i in range(25):
        _add(conn, "trend_pullback", "GBPUSD", 0.1 if i < 15 else -0.1, f"b{i}")
    text = MON.summary_text(conn)
    assert "LEARNING PIPELINE PROGRESS" in text
    assert "asia_breakout" in text
    assert "trend_pullback" in text
    assert "need" in text
