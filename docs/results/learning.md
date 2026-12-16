# Learning loop (written 2026-12-16 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 104 | -8.45 | -0.081 | [-0.330, +0.140] |
| A2_breakeven_at_1R | 104 | -11.23 | -0.108 | [-0.333, +0.093] |
| A3_breakeven_at_1.5R | 104 | -8.47 | -0.082 | [-0.231, +0.043] |
| B1_trail_0.5R_behind_peak | 104 | +0.09 | +0.001 | [-0.231, +0.243] |
| B2_trail_1R_behind_peak | 104 | -4.33 | -0.042 | [-0.254, +0.168] |
| B3_trail_1.5R_behind_peak | 104 | -13.52 | -0.130 | [-0.340, +0.060] |
| C1_keep_40pc_of_peak | 104 | -7.19 | -0.069 | [-0.297, +0.167] |
| C2_keep_50pc_of_peak | 104 | -2.49 | -0.024 | [-0.250, +0.214] |
| C3_keep_60pc_of_peak | 104 | +0.02 | +0.000 | [-0.233, +0.243] |
| D1_stall_3h_cut_to_0.5R | 54 | -2.51 | -0.046 | [-0.211, +0.054] |
| D2_stall_6h_cut_to_0.5R | 54 | -3.45 | -0.064 | [-0.222, +0.018] |

Log:
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
