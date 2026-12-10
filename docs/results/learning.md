# Learning loop (written 2026-12-10 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 87 | -6.25 | -0.072 | [-0.326, +0.174] |
| A2_breakeven_at_1R | 87 | -10.01 | -0.115 | [-0.342, +0.101] |
| A3_breakeven_at_1.5R | 87 | -5.70 | -0.066 | [-0.219, +0.063] |
| B1_trail_0.5R_behind_peak | 87 | -3.51 | -0.040 | [-0.277, +0.221] |
| B2_trail_1R_behind_peak | 87 | -2.90 | -0.033 | [-0.246, +0.183] |
| B3_trail_1.5R_behind_peak | 87 | -9.52 | -0.109 | [-0.316, +0.083] |
| C1_keep_40pc_of_peak | 87 | -7.17 | -0.082 | [-0.319, +0.158] |
| C2_keep_50pc_of_peak | 87 | -3.94 | -0.045 | [-0.277, +0.200] |
| C3_keep_60pc_of_peak | 87 | -2.54 | -0.029 | [-0.267, +0.230] |
| D1_stall_3h_cut_to_0.5R | 37 | -0.05 | -0.001 | [-0.112, +0.092] |
| D2_stall_6h_cut_to_0.5R | 37 | -0.99 | -0.027 | [-0.119, +0.028] |

Log:
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
