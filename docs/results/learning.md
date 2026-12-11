# Learning loop (written 2026-12-11 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 90 | -5.89 | -0.065 | [-0.319, +0.178] |
| A2_breakeven_at_1R | 90 | -9.64 | -0.107 | [-0.347, +0.107] |
| A3_breakeven_at_1.5R | 90 | -4.64 | -0.051 | [-0.210, +0.080] |
| B1_trail_0.5R_behind_peak | 90 | -0.87 | -0.010 | [-0.262, +0.247] |
| B2_trail_1R_behind_peak | 90 | -1.76 | -0.019 | [-0.243, +0.201] |
| B3_trail_1.5R_behind_peak | 90 | -9.58 | -0.106 | [-0.327, +0.089] |
| C1_keep_40pc_of_peak | 90 | -5.30 | -0.059 | [-0.304, +0.187] |
| C2_keep_50pc_of_peak | 90 | -1.68 | -0.019 | [-0.264, +0.231] |
| C3_keep_60pc_of_peak | 90 | +0.09 | +0.001 | [-0.251, +0.260] |
| D1_stall_3h_cut_to_0.5R | 40 | -0.05 | -0.001 | [-0.106, +0.082] |
| D2_stall_6h_cut_to_0.5R | 40 | -0.99 | -0.025 | [-0.111, +0.025] |

Log:
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
