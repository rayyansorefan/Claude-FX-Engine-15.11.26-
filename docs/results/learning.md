# Learning loop (written 2026-12-24 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 131 | -2.10 | -0.016 | [-0.216, +0.178] |
| A2_breakeven_at_1R | 131 | -7.09 | -0.054 | [-0.238, +0.112] |
| A3_breakeven_at_1.5R | 131 | -8.52 | -0.065 | [-0.190, +0.039] |
| B1_trail_0.5R_behind_peak | 131 | +7.76 | +0.059 | [-0.140, +0.263] |
| B2_trail_1R_behind_peak | 131 | +1.44 | +0.011 | [-0.166, +0.187] |
| B3_trail_1.5R_behind_peak | 131 | -10.39 | -0.079 | [-0.251, +0.076] |
| C1_keep_40pc_of_peak | 131 | -0.21 | -0.002 | [-0.195, +0.192] |
| C2_keep_50pc_of_peak | 131 | +3.87 | +0.030 | [-0.167, +0.229] |
| C3_keep_60pc_of_peak | 131 | +6.12 | +0.047 | [-0.154, +0.247] |
| D1_stall_3h_cut_to_0.5R | 81 | -3.40 | -0.042 | [-0.168, +0.047] |
| D2_stall_6h_cut_to_0.5R | 81 | -4.04 | -0.050 | [-0.162, +0.017] |

Log:
- 2026-12-24 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
