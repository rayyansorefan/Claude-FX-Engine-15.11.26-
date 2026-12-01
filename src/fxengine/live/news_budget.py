"""Monthly call budget for the FCS API free plan (500 calls a month). Counted in the ledger, so a restart cannot reset it."""
from __future__ import annotations
import pandas as pd
from . import db as DB

MONTHLY_CAP = 450          # plan allows 500; 50 kept back for manual checks


def _key(now) -> str:
    t = pd.Timestamp(now)
    t = t.tz_localize("UTC") if t.tz is None else t.tz_convert("UTC")
    return f"fcs_calls-{t:%Y-%m}"


def used(conn, now) -> int:
    return int(DB.kv_get(conn, _key(now), 0))


def take(conn, now) -> bool:
    """Reserve one call for this month. False means the budget is spent: do not call the API."""
    n = used(conn, now)
    if n >= MONTHLY_CAP:
        return False
    DB.kv_set(conn, _key(now), n + 1)
    return True
