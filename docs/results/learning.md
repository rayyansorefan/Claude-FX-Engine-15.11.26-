# Learning loop (written 2026-12-29 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 145 | -2.08 | -0.014 | [-0.190, +0.165] |
| A2_breakeven_at_1R | 145 | -7.07 | -0.049 | [-0.207, +0.103] |
| A3_breakeven_at_1.5R | 145 | -8.52 | -0.059 | [-0.165, +0.032] |
| B1_trail_0.5R_behind_peak | 145 | +8.97 | +0.062 | [-0.113, +0.254] |
| B2_trail_1R_behind_peak | 145 | +1.64 | +0.011 | [-0.144, +0.173] |
| B3_trail_1.5R_behind_peak | 145 | -10.62 | -0.073 | [-0.225, +0.069] |
| C1_keep_40pc_of_peak | 145 | +0.48 | +0.003 | [-0.169, +0.183] |
| C2_keep_50pc_of_peak | 145 | +4.84 | +0.033 | [-0.139, +0.221] |
| C3_keep_60pc_of_peak | 145 | +7.32 | +0.051 | [-0.129, +0.245] |
| D1_stall_3h_cut_to_0.5R | 95 | -4.53 | -0.048 | [-0.164, +0.041] |
| D2_stall_6h_cut_to_0.5R | 95 | -5.74 | -0.060 | [-0.170, +0.010] |

Log:
- 2026-12-29 21:20 REINFORCE: trend_pullback: NOT TAKEN -> REDUCED w=-0.281
- 2026-12-28 21:20 REINFORCE: trend_pullback: REDUCED -> NOT TAKEN w=-0.302
- 2026-12-24 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
