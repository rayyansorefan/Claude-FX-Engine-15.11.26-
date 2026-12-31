# Learning loop (written 2026-12-31 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 153 | +2.21 | +0.015 | [-0.162, +0.182] |
| A2_breakeven_at_1R | 153 | -7.07 | -0.046 | [-0.202, +0.096] |
| A3_breakeven_at_1.5R | 153 | -8.52 | -0.056 | [-0.158, +0.029] |
| B1_trail_0.5R_behind_peak | 153 | +9.04 | +0.059 | [-0.109, +0.244] |
| B2_trail_1R_behind_peak | 153 | +2.11 | +0.014 | [-0.135, +0.164] |
| B3_trail_1.5R_behind_peak | 153 | -9.79 | -0.064 | [-0.205, +0.068] |
| C1_keep_40pc_of_peak | 153 | +0.12 | +0.001 | [-0.166, +0.172] |
| C2_keep_50pc_of_peak | 153 | +4.67 | +0.030 | [-0.135, +0.207] |
| C3_keep_60pc_of_peak | 153 | +7.50 | +0.049 | [-0.122, +0.237] |
| D1_stall_3h_cut_to_0.5R | 103 | -6.06 | -0.059 | [-0.174, +0.029] |
| D2_stall_6h_cut_to_0.5R | 103 | -5.74 | -0.056 | [-0.153, +0.007] |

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
