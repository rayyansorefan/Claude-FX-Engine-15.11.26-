# Learning loop (written 2026-12-23 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 126 | -4.15 | -0.033 | [-0.252, +0.163] |
| A2_breakeven_at_1R | 126 | -8.11 | -0.064 | [-0.260, +0.106] |
| A3_breakeven_at_1.5R | 126 | -8.52 | -0.068 | [-0.193, +0.039] |
| B1_trail_0.5R_behind_peak | 126 | +6.00 | +0.048 | [-0.167, +0.263] |
| B2_trail_1R_behind_peak | 126 | +0.21 | +0.002 | [-0.190, +0.177] |
| B3_trail_1.5R_behind_peak | 126 | -11.12 | -0.088 | [-0.276, +0.069] |
| C1_keep_40pc_of_peak | 126 | -1.75 | -0.014 | [-0.218, +0.191] |
| C2_keep_50pc_of_peak | 126 | +2.21 | +0.018 | [-0.196, +0.225] |
| C3_keep_60pc_of_peak | 126 | +4.34 | +0.034 | [-0.181, +0.248] |
| D1_stall_3h_cut_to_0.5R | 76 | -3.94 | -0.052 | [-0.182, +0.041] |
| D2_stall_6h_cut_to_0.5R | 76 | -4.04 | -0.053 | [-0.169, +0.018] |

Log:
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
