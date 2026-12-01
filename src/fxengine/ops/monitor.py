"""Live engine monitoring: track performance, test progress, issues.
Runs daily to generate status reports and alerts."""
import json
import sys
from pathlib import Path
from datetime import datetime, timedelta
import sqlite3
from ..live.messages import account_scale

REPO = Path(__file__).resolve().parents[2]


def _gbp(rows) -> float:
    """£ at the size the £2,500 account actually held: net R x £20 x the share of the £20-risk size held."""
    return sum(r[1] * 20.0 * account_scale(json.loads(r[2]) if r[2] else {}) for r in rows)


def live_performance(conn) -> dict:
    """Today's live performance: published, triggered, resolved, net R."""
    today = str(datetime.utcnow().date())

    pub = conn.execute("SELECT COUNT(*) FROM setups WHERE day=?", (today,)).fetchone()[0]
    rows = conn.execute("SELECT o.reason, o.net_r, s.record FROM outcomes o JOIN setups s USING(run_id) WHERE s.day=? AND o.reason IN ('TARGET','STOP','TIMEOUT')", (today,)).fetchall()

    wins = sum(1 for r in rows if r[1] > 0)
    net = sum(r[1] for r in rows)

    return dict(
        date=today,
        published=pub,
        resolved=len(rows),
        wins=wins,
        losses=len(rows) - wins,
        net_r=round(net, 2),
        net_gbp=round(_gbp(rows), 1),
        win_rate=round(wins / len(rows) * 100, 1) if rows else None,
    )


def all_time_performance(conn) -> dict:
    """Cumulative live performance since engine started."""
    rows = conn.execute("SELECT o.reason, o.net_r, s.record FROM outcomes o LEFT JOIN setups s USING(run_id) WHERE o.reason IN ('TARGET','STOP','TIMEOUT')").fetchall()

    if not rows:
        return dict(trades=0, wins=0, losses=0, net_r=0, net_gbp=0, win_rate=None, by_strategy={})

    wins = sum(1 for r in rows if r[1] > 0)
    net = sum(r[1] for r in rows)

    # By strategy
    by_strat = {}
    for r in conn.execute("SELECT s.type, o.net_r FROM outcomes o JOIN setups s USING(run_id) WHERE o.reason IN ('TARGET','STOP','TIMEOUT')"):
        strat = r[0]
        if strat not in by_strat:
            by_strat[strat] = []
        by_strat[strat].append(r[1])

    by_strat_summary = {s: dict(n=len(rs), net=round(sum(rs), 2), mean=round(sum(rs)/len(rs), 3)) for s, rs in by_strat.items()}

    return dict(
        trades=len(rows),
        wins=wins,
        losses=len(rows) - wins,
        net_r=round(net, 2),
        net_gbp=round(_gbp(rows), 1),
        win_rate=round(wins / len(rows) * 100, 1),
        by_strategy=by_strat_summary,
    )


def test_progress() -> dict:
    """Status of E8/E9/E10 gate tests (jobs 038-040)."""
    ops_dir = REPO / "data"
    out = dict(e8=None, e9=None, e10=None)

    for job_id, name in [("038", "e8"), ("039", "e9"), ("040", "e10")]:
        log = ops_dir / f"ops_{job_id}.log"
        rc = ops_dir / f"ops_{job_id}.rc"

        if not log.exists():
            out[name] = "queued"
        elif rc.exists():
            code = int(rc.read_text().strip())
            out[name] = "✅ PASS" if code == 0 else f"❌ FAIL (code {code})"
        else:
            out[name] = "🔄 running"

    return out


def generate_report():
    """Generate full status report."""
    conn = sqlite3.connect(REPO / "data" / "engine.db")
    conn.row_factory = sqlite3.Row

    today_perf = live_performance(conn)
    all_perf = all_time_performance(conn)
    tests = test_progress()

    report = [
        "=" * 60,
        f"FX ENGINE STATUS · {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}",
        "=" * 60,
        "",
        "TODAY'S LIVE PERFORMANCE",
        f"  Published: {today_perf['published']}",
        f"  Resolved: {today_perf['resolved']} ({today_perf['wins']} wins, {today_perf['losses']} losses)",
        f"  Net: {today_perf['net_r']:+.1f}R ({today_perf['net_gbp']:+.0f} GBP at the size the account held)",
        f"  Win rate: {today_perf['win_rate']}%" if today_perf['win_rate'] else "  Win rate: N/A",
        "",
        "CUMULATIVE (All Live Trades)",
        f"  Total trades: {all_perf['trades']}",
        f"  Wins: {all_perf['wins']} ({all_perf['win_rate']}%)",
        f"  Losses: {all_perf['losses']}",
        f"  Net: {all_perf['net_r']:+.1f}R ({all_perf['net_gbp']:+.0f} GBP at the size the account held)",
        "",
        "BY STRATEGY",
    ]

    for strat, summary in sorted(all_perf['by_strategy'].items()):
        report.append(f"  {strat}: {summary['n']} trades, net {summary['net']:+.2f}R, mean {summary['mean']:+.3f}R")

    report.extend([
        "",
        "GATE TESTS (E8/E9/E10)",
        f"  E8 (Regime): {tests['e8']}",
        f"  E9 (Session): {tests['e9']}",
        f"  E10 (HTF align): {tests['e10']}",
        "",
    ])

    return "\n".join(report)


if __name__ == "__main__":
    print(generate_report())

    # Save to file
    report_file = REPO / "docs" / "results" / "monitor.txt"
    report_file.parent.mkdir(parents=True, exist_ok=True)
    report_file.write_text(generate_report())
