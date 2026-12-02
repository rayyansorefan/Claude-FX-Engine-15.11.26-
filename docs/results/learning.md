# Learning loop (written 2026-12-02 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 60 | -3.40 | -0.057 | [-0.370, +0.248] |
| A2_breakeven_at_1R | 60 | -9.11 | -0.152 | [-0.446, +0.126] |
| A3_breakeven_at_1.5R | 60 | -3.70 | -0.062 | [-0.271, +0.117] |
| B1_trail_0.5R_behind_peak | 60 | -3.94 | -0.066 | [-0.351, +0.236] |
| B2_trail_1R_behind_peak | 60 | -3.77 | -0.063 | [-0.342, +0.213] |
| B3_trail_1.5R_behind_peak | 60 | -7.52 | -0.125 | [-0.386, +0.117] |
| C1_keep_40pc_of_peak | 60 | -7.47 | -0.124 | [-0.414, +0.170] |
| C2_keep_50pc_of_peak | 60 | -4.46 | -0.074 | [-0.356, +0.219] |
| C3_keep_60pc_of_peak | 60 | -2.87 | -0.048 | [-0.332, +0.257] |
| D1_stall_3h_cut_to_0.5R | 10 | +0.00 | +0.000 | [+0.000, +0.000] |
| D2_stall_6h_cut_to_0.5R | 10 | +0.00 | +0.000 | [+0.000, +0.000] |

Log:
