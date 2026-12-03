# Learning loop (written 2026-12-03 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 62 | -2.38 | -0.038 | [-0.343, +0.251] |
| A2_breakeven_at_1R | 62 | -8.08 | -0.130 | [-0.418, +0.137] |
| A3_breakeven_at_1.5R | 62 | -3.70 | -0.060 | [-0.266, +0.103] |
| B1_trail_0.5R_behind_peak | 62 | -2.28 | -0.037 | [-0.320, +0.267] |
| B2_trail_1R_behind_peak | 62 | -2.62 | -0.042 | [-0.314, +0.225] |
| B3_trail_1.5R_behind_peak | 62 | -6.87 | -0.111 | [-0.367, +0.122] |
| C1_keep_40pc_of_peak | 62 | -5.99 | -0.097 | [-0.397, +0.196] |
| C2_keep_50pc_of_peak | 62 | -2.87 | -0.046 | [-0.338, +0.249] |
| C3_keep_60pc_of_peak | 62 | -1.17 | -0.019 | [-0.311, +0.285] |
| D1_stall_3h_cut_to_0.5R | 12 | +0.00 | +0.000 | [+0.000, +0.000] |
| D2_stall_6h_cut_to_0.5R | 12 | +0.00 | +0.000 | [+0.000, +0.000] |

Log:
