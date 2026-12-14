# Learning loop (written 2026-12-14 21:20 UTC)

Exit in force for new setups: **none (frozen exit)**
Bars before any promotion: 60+ live trades, CI lower bound > 0 (alpha 0.05/11), offline walk-forward test agrees, max one change per 14 days, auto-rollback after 40 trades.

| rule | trades | cumulative gain vs frozen (R) | per trade | 95% range |
|---|---|---|---|---|
| A1_breakeven_at_0.75R | 93 | -3.72 | -0.040 | [-0.292, +0.193] |
| A2_breakeven_at_1R | 93 | -8.51 | -0.091 | [-0.322, +0.118] |
| A3_breakeven_at_1.5R | 93 | -4.64 | -0.050 | [-0.203, +0.078] |
| B1_trail_0.5R_behind_peak | 93 | +0.96 | +0.010 | [-0.242, +0.259] |
| B2_trail_1R_behind_peak | 93 | -0.43 | -0.005 | [-0.227, +0.211] |
| B3_trail_1.5R_behind_peak | 93 | -8.76 | -0.094 | [-0.306, +0.097] |
| C1_keep_40pc_of_peak | 93 | -3.69 | -0.040 | [-0.285, +0.197] |
| C2_keep_50pc_of_peak | 93 | +0.05 | +0.001 | [-0.248, +0.235] |
| C3_keep_60pc_of_peak | 93 | +1.94 | +0.021 | [-0.232, +0.264] |
| D1_stall_3h_cut_to_0.5R | 43 | -0.05 | -0.001 | [-0.092, +0.076] |
| D2_stall_6h_cut_to_0.5R | 43 | -0.99 | -0.023 | [-0.099, +0.024] |

Log:
- 2026-12-14 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.059
- 2026-12-10 21:20 REINFORCE: asia_breakout: NORMAL -> FAVOURED w=-0.021
- 2026-12-04 21:20 REINFORCE: E1_strength: NORMAL -> FAVOURED w=-0.030
- 2026-12-04 21:20 REINFORCE: asia_breakout: FAVOURED -> NORMAL w=-0.084
