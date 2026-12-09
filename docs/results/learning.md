# Learning loop (written 2026-12-09 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 83 | -4.26 | -0.051 | [-0.313, +0.193] |
| A2_breakeven_at_1R | 83 | -10.01 | -0.121 | [-0.358, +0.097] |
| A3_breakeven_at_1.5R | 83 | -5.70 | -0.069 | [-0.233, +0.066] |
| B1_trail_0.5R_behind_peak | 83 | +0.71 | +0.009 | [-0.227, +0.259] |
| B2_trail_1R_behind_peak | 83 | -2.90 | -0.035 | [-0.260, +0.186] |
| B3_trail_1.5R_behind_peak | 83 | -9.52 | -0.115 | [-0.333, +0.076] |
| C1_keep_40pc_of_peak | 83 | -4.11 | -0.050 | [-0.288, +0.190] |
| C2_keep_50pc_of_peak | 83 | -1.07 | -0.013 | [-0.251, +0.234] |
| C3_keep_60pc_of_peak | 83 | +1.57 | +0.019 | [-0.219, +0.270] |
| D1_stall_3h_cut_to_0.5R | 33 | -0.05 | -0.002 | [-0.132, +0.098] |
| D2_stall_6h_cut_to_0.5R | 33 | -0.99 | -0.030 | [-0.137, +0.031] |

Log:
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
