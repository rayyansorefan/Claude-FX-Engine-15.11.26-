"""News and economic-calendar capture from the FCS API (free plan, 500 calls a month).
Inert until FCS_API_KEY and FCS_API_BASE are set in .env. Every call is counted against the monthly budget and the raw
response is saved for review; parsing is added once a real sample has been checked.
PYTHONPATH=src python -m fxengine.live.news_feed <endpoint-path>"""
from __future__ import annotations
import sys
from pathlib import Path
import pandas as pd
import requests
from ..envfile import load_env
from . import db as DB, news_budget as NB

RAW_DIR = Path("data/news/raw")


def configured(env) -> bool:
    return bool(env.get("FCS_API_KEY") and env.get("FCS_API_BASE"))


def capture(conn, env, now, path: str, params: dict | None = None, raw_dir: Path = RAW_DIR) -> str:
    """One budgeted call. Returns a short status line that never contains the key."""
    if not configured(env):
        return "not configured (FCS_API_KEY / FCS_API_BASE missing in .env)"
    if not NB.take(conn, now):
        return f"monthly budget spent ({NB.used(conn, now)} of {NB.MONTHLY_CAP} calls)"
    key = env["FCS_API_KEY"]
    try:
        r = requests.get(env["FCS_API_BASE"].rstrip("/") + "/" + path.lstrip("/"), params=dict(params or {}, access_key=key), timeout=20)
    except requests.RequestException as e:
        return f"call failed ({type(e).__name__}); key not shown"
    raw_dir.mkdir(parents=True, exist_ok=True)
    out = raw_dir / f"{path.strip('/').replace('/', '_')}-{now:%Y%m%dT%H%M}.json"
    out.write_text(r.text.replace(key, "[key]"))
    return f"HTTP {r.status_code}, saved {out}"


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        raise SystemExit("usage: python -m fxengine.live.news_feed <endpoint-path>")
    print(capture(DB.connect(), load_env(), pd.Timestamp.now(tz="UTC"), args[0]))


if __name__ == "__main__":
    main()
