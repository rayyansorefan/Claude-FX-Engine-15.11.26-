import pandas as pd
from fxengine.live import db as DB
from fxengine.live import news_budget as NB


def test_monthly_cap_stops_calls_and_resets_next_month(tmp_path, monkeypatch):
    monkeypatch.setattr(NB, "MONTHLY_CAP", 3)
    c = DB.connect(tmp_path / "e.db")
    now = pd.Timestamp("2026-12-05 10:00", tz="UTC")
    assert [NB.take(c, now) for _ in range(4)] == [True, True, True, False]
    assert NB.used(c, now) == 3
    assert NB.take(c, now + pd.Timedelta(days=30)) is True
