"""Period audit: every cycle, setup, result, timing check and alert between two dates, as one Markdown report.
Dates are day strings; the end date is exclusive, so --since 2026-11-15 --until 2026-12-03 covers 15 Nov to 2 Dec.
PYTHONPATH=src python -m fxengine.audit.period_report --since 2026-11-15 --until 2026-12-03 --out docs/results/period_audit.md"""
from __future__ import annotations
import argparse, json, sqlite3
from collections import Counter
from pathlib import Path
import pandas as pd
from ..live.messages import account_scale

WIN = ("TARGET", "STOP", "TIMEOUT")


def _loss_class(mfe) -> str:
    if mfe is None:
        return "unknown (best R not recorded)"
    if mfe < 0.4:
        return "never more than +0.4R ahead"
    if mfe >= 1.0:
        return "reached +1R, then lost"
    return "between +0.4R and +1R, then lost"


def _cycles(conn, since, until) -> list[str]:
    rows = conn.execute("SELECT ts, ok, status, data_age_min, note FROM cycles WHERE ts >= ? AND ts < ? ORDER BY ts", (since, until)).fetchall()
    out = ["## Cycles (the engine's loop, every five minutes)", ""]
    if not rows:
        return out + ["No cycles recorded in this period.", ""]
    ok = sum(int(r["ok"]) for r in rows)
    out.append(f"- Cycles: {len(rows)}, ok {ok} ({ok / len(rows):.0%}), failed {len(rows) - ok}")
    for note, k in Counter((r["note"] or "")[:90] for r in rows if not r["ok"]).most_common():
        out.append(f"  - {k} failed with: {note or '(no note)'}")
    ts = [pd.to_datetime(r["ts"], utc=True) for r in rows]
    gaps = [(b - a, a) for a, b in zip(ts, ts[1:])]
    if gaps:
        big, start = max(gaps)
        out.append(f"- Longest gap between two cycles: {big} starting {start:%Y-%m-%d %H:%M} UTC")
    ages = [r["data_age_min"] for r in rows if r["data_age_min"] is not None]
    if ages:
        out.append(f"- Data age: median {pd.Series(ages).median():.1f} min, worst {max(ages):.1f} min")
    return out + [""]


def _row(r, rec, sc, held, resolved) -> str:
    mfe = "" if r["mfe_r"] is None else f"{float(r['mfe_r']):+.2f}"
    lots = rec.get("lots_account", "n/a") if held else "not held"
    if resolved:
        R = float(r["net_r"])
        return f"| {r['day']} | {r['pair']} | {r['type']} | {r['reason']} | {R:+.2f} | {mfe} | {lots} | {R * 20 * sc:+.1f} | {R * 20:+.1f} |"
    return f"| {r['day']} | {r['pair']} | {r['type']} | {r['reason'] or 'open'} | - | {mfe} | {lots} | - | - |"


def _setups(conn, since, until) -> list[str]:
    rows = conn.execute("""SELECT s.run_id, s.pair, s.type, s.day, s.record, o.reason, o.net_r, o.mfe_r
                           FROM setups s LEFT JOIN outcomes o USING(run_id)
                           WHERE s.day >= ? AND s.day < ? ORDER BY s.day, s.run_id""", (since, until)).fetchall()
    out = ["## Setups and results", ""]
    if not rows:
        return out + ["No setups published in this period.", ""]
    by_type: dict = {}
    losses = Counter()
    lines = ["| day | pair | type | result | R | best R | account lots | £ at account size | £ at £20 basis |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        rec = json.loads(r["record"] or "{}")
        sc = account_scale(rec)
        held = (rec.get("lots_account") or 0) > 0
        t = by_type.setdefault(r["type"], dict(pub=0, held=0, res=0, wins=0, R=0.0, gbp_acc=0.0, gbp20=0.0))
        t["pub"] += 1
        t["held"] += held
        resolved = r["reason"] in WIN and r["net_r"] is not None
        if resolved:
            R = float(r["net_r"])
            t["res"] += 1
            t["wins"] += R > 0
            t["R"] += R
            t["gbp_acc"] += R * 20.0 * sc
            t["gbp20"] += R * 20.0
            if R < 0:
                losses[_loss_class(r["mfe_r"])] += 1
        lines.append(_row(r, rec, sc, held, resolved))
    out.append("### By strategy")
    out.append("")
    out.append("| type | published | held in account | resolved | wins | net R | £ at account size | £ at £20 basis |")
    out.append("|---|---|---|---|---|---|---|---|")
    for k, t in sorted(by_type.items()):
        out.append(f"| {k} | {t['pub']} | {t['held']} | {t['res']} | {t['wins']} | {t['R']:+.2f} | {t['gbp_acc']:+.1f} | {t['gbp20']:+.1f} |")
    out.append("")
    out.append("### Losing trades by how they lost")
    out.append("")
    if losses:
        for k, n in losses.most_common():
            out.append(f"- {n} × {k}")
    else:
        out.append("- none")
    out.append("")
    out.append("### Every setup")
    out.append("")
    out += lines + [""]
    return out


def _events(conn, since, until) -> list[str]:
    rows = conn.execute("""SELECT e.run_id,
                                  MIN(CASE WHEN e.to_state = 'PUBLISHED' THEN e.ts END) AS pub,
                                  MIN(CASE WHEN e.to_state = 'TRIGGERED' THEN e.ts END) AS trig
                           FROM events e JOIN setups s USING(run_id)
                           WHERE s.day >= ? AND s.day < ? GROUP BY e.run_id""", (since, until)).fetchall()
    out = ["## Timing checks", ""]
    fast = []
    for r in rows:
        if r["pub"] and r["trig"]:
            secs = (pd.to_datetime(r["trig"], utc=True) - pd.to_datetime(r["pub"], utc=True)).total_seconds()
            if secs < 60:
                fast.append((r["run_id"], secs))
    out.append(f"- Setups checked: {len(rows)}")
    out.append(f"- Filled within 60 seconds of publication: {len(fast)}")
    for rid, secs in fast:
        out.append(f"  - {rid}: {secs:.0f} seconds. Check that the fill used only bars after publication.")
    return out + [""]


def _alerts(conn, since, until) -> list[str]:
    rows = conn.execute("SELECT kind, ok, late, latency_s FROM alerts WHERE sent_at >= ? AND sent_at < ?", (since, until)).fetchall()
    out = ["## Alerts", ""]
    if not rows:
        return out + ["No alerts recorded in this period.", ""]
    out.append(f"- Alerts recorded: {len(rows)}, not sent: {sum(1 for r in rows if not r['ok'])}, late: {sum(int(r['late'] or 0) for r in rows)}")
    lat = [float(r["latency_s"]) for r in rows if r["latency_s"] is not None]
    if lat:
        out.append(f"- Worst delay from event to alert: {max(lat):.0f} seconds")
    for k, n in Counter(r["kind"] for r in rows).most_common():
        out.append(f"  - {k}: {n}")
    return out + [""]


def build_report(conn, since: str, until: str) -> str:
    out = [f"# Engine audit · {since} to {until} (end date excluded)", ""]
    out += _cycles(conn, since, until)
    out += _setups(conn, since, until)
    out += _events(conn, since, until)
    out += _alerts(conn, since, until)
    return "\n".join(out) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description="Period audit of the engine")
    p.add_argument("--since", required=True)
    p.add_argument("--until", required=True)
    p.add_argument("--db", default="data/engine.db")
    p.add_argument("--out", default=None)
    a = p.parse_args(argv)
    conn = sqlite3.connect(a.db)
    conn.row_factory = sqlite3.Row
    text = build_report(conn, a.since, a.until)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
