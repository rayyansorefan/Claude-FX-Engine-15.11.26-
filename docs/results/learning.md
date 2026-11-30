# Learning loop (written 2026-11-30 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/9), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 50 | -10.90 | -0.218 | [-0.556, +0.089] |
| A2_breakeven_at_1R | 50 | -13.40 | -0.268 | [-0.597, +0.010] |
| A3_breakeven_at_1.5R | 50 | -5.81 | -0.116 | [-0.344, +0.059] |
| B1_trail_0.5R_behind_peak | 50 | -10.28 | -0.206 | [-0.478, +0.075] |
| B2_trail_1R_behind_peak | 50 | -9.79 | -0.196 | [-0.471, +0.062] |
| B3_trail_1.5R_behind_peak | 50 | -11.54 | -0.231 | [-0.524, +0.010] |
| C1_keep_40pc_of_peak | 50 | -13.78 | -0.276 | [-0.572, +0.014] |
| C2_keep_50pc_of_peak | 50 | -11.27 | -0.226 | [-0.511, +0.059] |
| C3_keep_60pc_of_peak | 50 | -10.18 | -0.204 | [-0.479, +0.082] |

Log:
