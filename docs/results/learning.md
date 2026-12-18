# Learning loop (written 2026-12-18 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 113 | -7.45 | -0.066 | [-0.297, +0.145] |
| A2_breakeven_at_1R | 113 | -10.23 | -0.090 | [-0.297, +0.097] |
| A3_breakeven_at_1.5R | 113 | -8.47 | -0.075 | [-0.215, +0.039] |
| B1_trail_0.5R_behind_peak | 113 | +1.92 | +0.017 | [-0.195, +0.241] |
| B2_trail_1R_behind_peak | 113 | -3.50 | -0.031 | [-0.225, +0.163] |
| B3_trail_1.5R_behind_peak | 113 | -13.02 | -0.115 | [-0.307, +0.057] |
| C1_keep_40pc_of_peak | 113 | -6.02 | -0.053 | [-0.267, +0.162] |
| C2_keep_50pc_of_peak | 113 | -1.04 | -0.009 | [-0.217, +0.212] |
| C3_keep_60pc_of_peak | 113 | +0.38 | +0.003 | [-0.217, +0.226] |
| D1_stall_3h_cut_to_0.5R | 63 | -2.99 | -0.047 | [-0.203, +0.062] |
| D2_stall_6h_cut_to_0.5R | 63 | -2.91 | -0.046 | [-0.181, +0.032] |

Log:
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
