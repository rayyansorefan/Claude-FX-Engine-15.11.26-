# Learning loop (written 2026-12-08 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 76 | -2.02 | -0.026 | [-0.307, +0.237] |
| A2_breakeven_at_1R | 76 | -7.76 | -0.102 | [-0.362, +0.129] |
| A3_breakeven_at_1.5R | 76 | -3.70 | -0.049 | [-0.212, +0.091] |
| B1_trail_0.5R_behind_peak | 76 | +1.09 | +0.014 | [-0.240, +0.279] |
| B2_trail_1R_behind_peak | 76 | -1.84 | -0.024 | [-0.276, +0.208] |
| B3_trail_1.5R_behind_peak | 76 | -7.45 | -0.098 | [-0.332, +0.107] |
| C1_keep_40pc_of_peak | 76 | -3.15 | -0.041 | [-0.305, +0.218] |
| C2_keep_50pc_of_peak | 76 | -0.43 | -0.006 | [-0.264, +0.257] |
| C3_keep_60pc_of_peak | 76 | +2.08 | +0.027 | [-0.230, +0.293] |
| D1_stall_3h_cut_to_0.5R | 26 | -0.57 | -0.022 | [-0.167, +0.097] |
| D2_stall_6h_cut_to_0.5R | 26 | -0.99 | -0.038 | [-0.165, +0.040] |

Log:
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
