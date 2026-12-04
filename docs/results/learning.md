# Learning loop (written 2026-12-04 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 67 | -1.30 | -0.019 | [-0.319, +0.247] |
| A2_breakeven_at_1R | 67 | -7.04 | -0.105 | [-0.374, +0.132] |
| A3_breakeven_at_1.5R | 67 | -3.70 | -0.055 | [-0.242, +0.094] |
| B1_trail_0.5R_behind_peak | 67 | -0.43 | -0.006 | [-0.281, +0.274] |
| B2_trail_1R_behind_peak | 67 | -1.27 | -0.019 | [-0.274, +0.224] |
| B3_trail_1.5R_behind_peak | 67 | -6.02 | -0.090 | [-0.335, +0.122] |
| C1_keep_40pc_of_peak | 67 | -4.43 | -0.066 | [-0.344, +0.201] |
| C2_keep_50pc_of_peak | 67 | -1.17 | -0.018 | [-0.290, +0.252] |
| C3_keep_60pc_of_peak | 67 | +0.66 | +0.010 | [-0.263, +0.290] |
| D1_stall_3h_cut_to_0.5R | 17 | +0.23 | +0.013 | [+0.000, +0.053] |
| D2_stall_6h_cut_to_0.5R | 17 | +0.00 | +0.000 | [+0.000, +0.000] |

Log:
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
