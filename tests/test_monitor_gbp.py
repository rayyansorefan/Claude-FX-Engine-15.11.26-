from fxengine.live import db as DB
from fxengine.ops import monitor as MON


def _rec(lots_account=None):
    rec = dict(pair="GBPUSD", type="E1_strength", tf="H1", direction="long", entry_kind="stop", entry=1.31, stop=1.308, target=1.314,
               created="2026-12-01 08:00+00:00", expires="2026-12-01 14:00+00:00", stop_pips=20.0, lots_for_20gbp_risk=2.0, score=2.0, reason="x")
    if lots_account is not None:
        rec.update(lots_account=lots_account, per_lot_gbp=100000.0)
    return rec


def test_money_is_shown_at_the_size_the_account_held(tmp_path):
    conn = DB.connect(str(tmp_path / "e.db"))
    DB.add_setup(conn, "held", _rec(lots_account=0.75))                  # wanted 2.0 lots, held 0.75: scale 0.375
    DB.add_setup(conn, "old", _rec())                                      # older record without a held size: £20 basis
    conn.execute("INSERT INTO outcomes(run_id,reason,net_r) VALUES('held','TARGET',1.0)")
    conn.execute("INSERT INTO outcomes(run_id,reason,net_r) VALUES('old','TARGET',1.0)")
    conn.commit()
    perf = MON.all_time_performance(conn)
    assert abs(perf["net_gbp"] - (20.0 * 0.375 + 20.0)) < 0.1
