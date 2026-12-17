# Learning loop (written 2026-12-17 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 111 | -7.45 | -0.067 | [-0.305, +0.146] |
| A2_breakeven_at_1R | 111 | -10.23 | -0.092 | [-0.307, +0.097] |
| A3_breakeven_at_1.5R | 111 | -8.47 | -0.076 | [-0.217, +0.047] |
| B1_trail_0.5R_behind_peak | 111 | +1.92 | +0.017 | [-0.201, +0.236] |
| B2_trail_1R_behind_peak | 111 | -3.50 | -0.032 | [-0.232, +0.164] |
| B3_trail_1.5R_behind_peak | 111 | -13.02 | -0.117 | [-0.317, +0.062] |
| C1_keep_40pc_of_peak | 111 | -6.02 | -0.054 | [-0.274, +0.159] |
| C2_keep_50pc_of_peak | 111 | -1.04 | -0.009 | [-0.227, +0.206] |
| C3_keep_60pc_of_peak | 111 | +1.74 | +0.016 | [-0.204, +0.239] |
| D1_stall_3h_cut_to_0.5R | 61 | -2.99 | -0.049 | [-0.207, +0.064] |
| D2_stall_6h_cut_to_0.5R | 61 | -2.91 | -0.048 | [-0.189, +0.032] |

Log:
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
