# Learning loop (written 2026-12-15 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 100 | -7.55 | -0.075 | [-0.318, +0.167] |
| A2_breakeven_at_1R | 100 | -12.34 | -0.123 | [-0.346, +0.089] |
| A3_breakeven_at_1.5R | 100 | -8.47 | -0.085 | [-0.239, +0.050] |
| B1_trail_0.5R_behind_peak | 100 | -0.53 | -0.005 | [-0.239, +0.240] |
| B2_trail_1R_behind_peak | 100 | -4.41 | -0.044 | [-0.252, +0.175] |
| B3_trail_1.5R_behind_peak | 100 | -14.44 | -0.144 | [-0.356, +0.056] |
| C1_keep_40pc_of_peak | 100 | -7.49 | -0.075 | [-0.306, +0.160] |
| C2_keep_50pc_of_peak | 100 | -2.95 | -0.029 | [-0.260, +0.210] |
| C3_keep_60pc_of_peak | 100 | -0.58 | -0.006 | [-0.237, +0.240] |
| D1_stall_3h_cut_to_0.5R | 50 | -2.51 | -0.050 | [-0.225, +0.055] |
| D2_stall_6h_cut_to_0.5R | 50 | -3.45 | -0.069 | [-0.236, +0.019] |

Log:
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
