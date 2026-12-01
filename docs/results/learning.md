# Learning loop (written 2026-12-01 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 56 | -4.45 | -0.080 | [-0.409, +0.230] |
| A2_breakeven_at_1R | 56 | -10.16 | -0.181 | [-0.491, +0.102] |
| A3_breakeven_at_1.5R | 56 | -4.75 | -0.085 | [-0.309, +0.091] |
| B1_trail_0.5R_behind_peak | 56 | -5.25 | -0.094 | [-0.381, +0.209] |
| B2_trail_1R_behind_peak | 56 | -5.57 | -0.099 | [-0.386, +0.179] |
| B3_trail_1.5R_behind_peak | 56 | -8.81 | -0.157 | [-0.436, +0.082] |
| C1_keep_40pc_of_peak | 56 | -9.22 | -0.165 | [-0.471, +0.141] |
| C2_keep_50pc_of_peak | 56 | -6.38 | -0.114 | [-0.413, +0.191] |
| C3_keep_60pc_of_peak | 56 | -4.96 | -0.089 | [-0.380, +0.220] |
| D1_stall_3h_cut_to_0.5R | 6 | +0.00 | +0.000 | [+0.000, +0.000] |
| D2_stall_6h_cut_to_0.5R | 6 | +0.00 | +0.000 | [+0.000, +0.000] |

Log:
