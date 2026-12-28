# Learning loop (written 2026-12-28 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 137 | -2.08 | -0.015 | [-0.203, +0.167] |
| A2_breakeven_at_1R | 137 | -7.07 | -0.052 | [-0.222, +0.108] |
| A3_breakeven_at_1.5R | 137 | -8.52 | -0.062 | [-0.177, +0.032] |
| B1_trail_0.5R_behind_peak | 137 | +8.51 | +0.062 | [-0.126, +0.263] |
| B2_trail_1R_behind_peak | 137 | +1.73 | +0.013 | [-0.152, +0.183] |
| B3_trail_1.5R_behind_peak | 137 | -10.62 | -0.077 | [-0.243, +0.075] |
| C1_keep_40pc_of_peak | 137 | +0.33 | +0.002 | [-0.182, +0.193] |
| C2_keep_50pc_of_peak | 137 | +4.53 | +0.033 | [-0.154, +0.227] |
| C3_keep_60pc_of_peak | 137 | +6.88 | +0.050 | [-0.142, +0.250] |
| D1_stall_3h_cut_to_0.5R | 87 | -2.84 | -0.033 | [-0.151, +0.051] |
| D2_stall_6h_cut_to_0.5R | 87 | -4.04 | -0.046 | [-0.148, +0.015] |

Log:
- 2026-12-28 21:20 REINFORCE: trend_pullback: REDUCED -> NOT TAKEN w=-0.302
- 2026-12-24 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
