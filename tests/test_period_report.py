import json
from fxengine.audit import period_report as PR
from fxengine.live import db as DB


def _seed(conn):
    cyc = [("2026-11-16 14:00:00+00:00", 1, "OK", 0.3, ""),
           ("2026-11-16 14:05:00+00:00", 0, "ERROR", None, "RuntimeError: OANDA HTTP 401"),
           ("2026-11-16 14:30:00+00:00", 1, "OK", 0.4, "")]
    for ts, ok, st, age, note in cyc:
        conn.execute("INSERT INTO cycles VALUES(?,?,?,?,?,?)", (ts, ok, st, age, 1.0, note))
    held = dict(pair="GBPUSD", type="E1_strength", lots_account=0.75, lots_for_20gbp_risk=2.0, per_lot_gbp=100000.0)
    not_held = dict(pair="EURUSD", type="asia_breakout", lots_account=0.0, lots_for_20gbp_risk=0.05, per_lot_gbp=100000.0)
    for rid, rec, day in [("S1", held, "2026-11-16"), ("S2", not_held, "2026-11-16")]:
        conn.execute("INSERT INTO setups(run_id,created_at,expires_at,pair,type,tf,day,record) VALUES(?,?,?,?,?,?,?,?)",
                     (rid, "2026-11-16 14:00:00+00:00", "2026-11-16 20:00:00+00:00", rec["pair"], rec["type"], "H1", day, json.dumps(rec)))
    conn.execute("INSERT INTO outcomes(run_id,reason,net_r,mfe_r) VALUES('S1','STOP',-1.0,0.2)")
    conn.execute("INSERT INTO outcomes(run_id,reason,net_r,mfe_r) VALUES('S2','TARGET',1.5,1.6)")
    conn.execute("INSERT INTO events VALUES('S1',0,'2026-11-16 14:00:00+00:00',NULL,'PUBLISHED','p')")
    conn.execute("INSERT INTO events VALUES('S1',1,'2026-11-16 14:00:30+00:00','PUBLISHED','TRIGGERED','f')")
    conn.execute("INSERT INTO events VALUES('S2',0,'2026-11-16 14:00:00+00:00',NULL,'PUBLISHED','p')")
    conn.execute("INSERT INTO events VALUES('S2',1,'2026-11-16 14:10:00+00:00','PUBLISHED','TRIGGERED','f')")
    conn.execute("INSERT INTO alerts VALUES('S1',0,'NEW','2026-11-16 14:00:00+00:00','2026-11-16 14:01:00',60.0,0,1,'new')")
    conn.execute("INSERT INTO alerts VALUES('S1',1,'TRIGGERED','2026-11-16 14:00:30+00:00','2026-11-16 14:02:00',90.0,0,0,'trig')")
    conn.commit()


def test_period_report_numbers_match_the_sample(tmp_path):
    conn = DB.connect(str(tmp_path / "e.db"))
    _seed(conn)
    text = PR.build_report(conn, "2026-11-16", "2026-11-17")
    assert "Cycles: 3, ok 2 (67%), failed 1" in text
    assert "failed with: RuntimeError: OANDA HTTP 401" in text
    assert "Longest gap between two cycles: 0 days 00:25:00" in text
    assert "never more than +0.4R ahead" in text
    assert "Filled within 60 seconds of publication: 1" in text
    assert "S1: 30 seconds" in text
    assert "| S1 |" not in text
    assert "not held" in text and "| 0.75 |" in text
    assert "Alerts recorded: 2, not sent: 1" in text
    assert "| E1_strength | 1 | 1 | 1 | 0 | -1.00 | -7.5 | -20.0 |" in text
    assert "| asia_breakout | 1 | 0 | 1 | 1 | +1.50 | +0.0 | +30.0 |" in text
