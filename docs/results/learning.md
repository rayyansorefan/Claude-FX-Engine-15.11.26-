# Learning loop (written 2026-12-22 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 118 | -7.48 | -0.063 | [-0.283, +0.139] |
| A2_breakeven_at_1R | 118 | -10.26 | -0.087 | [-0.286, +0.097] |
| A3_breakeven_at_1.5R | 118 | -8.52 | -0.072 | [-0.210, +0.045] |
| B1_trail_0.5R_behind_peak | 118 | +3.46 | +0.029 | [-0.178, +0.253] |
| B2_trail_1R_behind_peak | 118 | -2.44 | -0.021 | [-0.205, +0.173] |
| B3_trail_1.5R_behind_peak | 118 | -12.87 | -0.109 | [-0.291, +0.063] |
| C1_keep_40pc_of_peak | 118 | -5.02 | -0.043 | [-0.245, +0.169] |
| C2_keep_50pc_of_peak | 118 | +0.22 | +0.002 | [-0.197, +0.215] |
| C3_keep_60pc_of_peak | 118 | +1.90 | +0.016 | [-0.193, +0.239] |
| D1_stall_3h_cut_to_0.5R | 68 | -3.45 | -0.051 | [-0.195, +0.050] |
| D2_stall_6h_cut_to_0.5R | 68 | -3.37 | -0.050 | [-0.181, +0.025] |

Log:
- 2026-12-17 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.228
- 2026-12-16 21:20 REINFORCE: trend_pullback: REDUCED -> NORMAL w=-0.197
- 2026-12-15 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.024
- 2026-12-15 21:20 REINFORCE: trend_pullback: NORMAL -> REDUCED w=-0.234
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
