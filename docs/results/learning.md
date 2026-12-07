# Learning loop (written 2026-12-07 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 69 | -1.30 | -0.019 | [-0.298, +0.237] |
| A2_breakeven_at_1R | 69 | -7.04 | -0.102 | [-0.371, +0.132] |
| A3_breakeven_at_1.5R | 69 | -3.70 | -0.054 | [-0.235, +0.092] |
| B1_trail_0.5R_behind_peak | 69 | -0.43 | -0.006 | [-0.277, +0.266] |
| B2_trail_1R_behind_peak | 69 | -1.27 | -0.018 | [-0.270, +0.217] |
| B3_trail_1.5R_behind_peak | 69 | -6.02 | -0.087 | [-0.324, +0.118] |
| C1_keep_40pc_of_peak | 69 | -4.43 | -0.064 | [-0.335, +0.196] |
| C2_keep_50pc_of_peak | 69 | -1.17 | -0.017 | [-0.283, +0.248] |
| C3_keep_60pc_of_peak | 69 | +0.66 | +0.009 | [-0.258, +0.280] |
| D1_stall_3h_cut_to_0.5R | 19 | -0.14 | -0.007 | [-0.078, +0.048] |
| D2_stall_6h_cut_to_0.5R | 19 | -0.37 | -0.019 | [-0.078, +0.000] |

Log:
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
