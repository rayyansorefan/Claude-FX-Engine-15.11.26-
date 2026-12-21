# Learning loop (written 2026-12-21 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 115 | -7.48 | -0.065 | [-0.289, +0.144] |
| A2_breakeven_at_1R | 115 | -10.26 | -0.089 | [-0.287, +0.095] |
| A3_breakeven_at_1.5R | 115 | -8.52 | -0.074 | [-0.219, +0.041] |
| B1_trail_0.5R_behind_peak | 115 | +3.46 | +0.030 | [-0.176, +0.257] |
| B2_trail_1R_behind_peak | 115 | -2.44 | -0.021 | [-0.216, +0.173] |
| B3_trail_1.5R_behind_peak | 115 | -12.87 | -0.112 | [-0.300, +0.059] |
| C1_keep_40pc_of_peak | 115 | -5.02 | -0.044 | [-0.255, +0.170] |
| C2_keep_50pc_of_peak | 115 | +0.22 | +0.002 | [-0.203, +0.218] |
| C3_keep_60pc_of_peak | 115 | +1.90 | +0.017 | [-0.192, +0.242] |
| D1_stall_3h_cut_to_0.5R | 65 | -3.45 | -0.053 | [-0.200, +0.054] |
| D2_stall_6h_cut_to_0.5R | 65 | -3.37 | -0.052 | [-0.185, +0.027] |

Log:
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
