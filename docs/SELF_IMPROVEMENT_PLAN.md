# Bounded self-improvement: plan (2026-12-01)

## What "self-improving" means here
- NOT allowed: the engine rewriting its own code, gates, stops, targets, risk cap or the holdout. Parameters are frozen per version (CLAUDE.md).
- Allowed: a closed loop that proposes one pre-registered change at a time, tests it offline, shadow-tests it live, and promotes it automatically when the pre-registered rule passes, with auto-rollback and a change log. Rayyan can veto any change.
- Decision (2026-12-01, Rayyan): entries included, autonomous with guardrails. CLAUDE.md amended to match.

## Honest constraints
- No edge has been found yet (7 variants + 5 strategies failed, docs/REJECTED.md). A loop amplifies a real signal; with none it finds the least-bad losers.
- Live gives about 5 setups a day. Modest effects (~0.45R) need ~1,500 trades to be SUPPORTED (LEARNING.md). Live cannot reach that by 31 Dec. Offline history (3 years, 10 pairs) can.
- The holdout (>= 2026-05-15) is a scarce resource. Each open is logged and budgeted.
- The e2-micro has 1 GB RAM. Heavy search jobs were held before. Any bigger machine needs a card: flag to Rayyan first.

## The cycle (nightly propose, weekly judge)
1. PROPOSE: deterministic grammar. One change per candidate from a fixed list (add one of the 12 ATOMS in learn/filters.py as a filter; shift one session window; one stop multiple from a fixed grid). Every candidate gets an ID and a written hypothesis, recorded in trials.jsonl BEFORE it runs. Family size is logged so multiple-testing correction covers the whole family.
2. JUDGE OFFLINE: walk-forward folds on history before 2026-05-15 only. Same track_arrays path as live. Stressed costs. Pass = CI low > 0 vs baseline AND Sharpe up > 0.1 (same rule as E8-E10) AND minimum trade count AND no single fold carries the result AND survives +/-20% parameter jitter.
3. HOLDOUT: one open per surviving candidate, budget capped per quarter, logged in the ledger.
4. SHADOW LIVE: survivors run as scored-not-taken via learn/review.py shadow_one. Zero account risk.
5. PROMOTE: pre-registered rule (min shadow trades, mean R above baseline, CI low above a stated floor). Promotion is automatic when the rule passes, logged, reported, and vetoable (ops/promotions_veto.json). Auto-rollback on the pre-set drawdown breach.
6. REPORT: weekly to docs/results and Telegram (Friday).

## Work packages (sequenced; one per session; each reviewed before push)
- WP0 (now): make the test suite green. Update test_reinforce to 15 trades. Fix the test_monitor fixture. Correct STATUS.md (done).
- WP1: trial registry and candidate grammar. Deterministic, no duplicates, family size logged. Tests for both.
- WP2: offline walk-forward evaluator wrapping run_m5 / track_arrays on pre-holdout data. Runs as an ops job with a memory cap.
- WP3: holdout gate with budget ledger. Refuses a second open of the same candidate.
- WP4: shadow runner in the live loop, reusing shadow_one. Scored, not taken.
- WP5: automatic promotion and rollback. Veto file honoured. Tests prove rollback fires and veto blocks promotion.
- WP6: weekly self-review report (what was tried, how many, what survived, what was rejected and why).

## Dependencies
- E8/E9/E10 results (this week) are the first real test of "smarter decisions" (regime, session, HTF). Their outcome sets whether WP2's first family is built around them.

## Realistic timeline (30 days)
- 1-3 Dec: WP0. WP1 design.
- 4-10 Dec: WP2 and first search family run offline.
- 10-14 Dec: holdout on any survivors. If none survive, that is the verdict, reported plainly.
- 15-31 Dec: shadow live for survivors. Probably too few trades to promote. Promotion before 31 Dec is unlikely to be proven.

## Not doing
- Neural nets or heavy ML on a few thousand trades (overfit).
- LLM calls at runtime (zero Claude at runtime).
- Any change to the GBP 2,500 account rules without Rayyan's sign-off.
