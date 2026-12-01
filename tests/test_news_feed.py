import pandas as pd
import requests
from fxengine.live import db as DB, news_budget as NB, news_feed as NF

ENV = {"FCS_API_KEY": "SECRETKEY123", "FCS_API_BASE": "https://example.test/api"}
NOW = pd.Timestamp("2026-12-02 06:00", tz="UTC")


class Resp:
    status_code = 200
    text = '{"status": true, "response": []}'


def test_not_configured_makes_no_call(tmp_path, monkeypatch):
    called = []
    monkeypatch.setattr(NF.requests, "get", lambda *a, **k: called.append(1))
    conn = DB.connect(str(tmp_path / "e.db"))
    assert "not configured" in NF.capture(conn, {}, NOW, "economy/calendar", raw_dir=tmp_path)
    assert called == []


def test_saves_raw_response_without_the_key_and_counts_the_call(tmp_path, monkeypatch):
    seen = {}

    def fake_get(url, params, timeout):
        seen.update(url=url, params=params)
        r = Resp()
        r.text = f'{{"echo": "{params["access_key"]}"}}'                     # worst case: the service echoes the key
        return r
    monkeypatch.setattr(NF.requests, "get", fake_get)
    conn = DB.connect(str(tmp_path / "e.db"))
    msg = NF.capture(conn, ENV, NOW, "economy/calendar", raw_dir=tmp_path)
    assert seen["url"] == "https://example.test/api/economy/calendar" and seen["params"]["access_key"] == "SECRETKEY123"
    saved = list(tmp_path.glob("*.json"))
    assert len(saved) == 1 and "SECRETKEY123" not in saved[0].read_text()
    assert NB.used(conn, NOW) == 1 and "SECRETKEY123" not in msg


def test_a_failed_call_never_shows_the_key(tmp_path, monkeypatch):
    def boom(url, params, timeout):
        raise requests.ConnectionError(f"failed for url {url}?access_key={params['access_key']}")
    monkeypatch.setattr(NF.requests, "get", boom)
    conn = DB.connect(str(tmp_path / "e.db"))
    msg = NF.capture(conn, ENV, NOW, "economy/calendar", raw_dir=tmp_path)
    assert "call failed" in msg and "SECRETKEY123" not in msg


def test_budget_stops_calls(tmp_path, monkeypatch):
    monkeypatch.setattr(NB, "MONTHLY_CAP", 1)
    monkeypatch.setattr(NF.requests, "get", lambda url, params, timeout: Resp())
    conn = DB.connect(str(tmp_path / "e.db"))
    NF.capture(conn, ENV, NOW, "a", raw_dir=tmp_path)
    assert "budget spent" in NF.capture(conn, ENV, NOW, "a", raw_dir=tmp_path)
