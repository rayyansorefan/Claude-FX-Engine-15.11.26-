# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 76 (27 won, 49 lost). Average win +1.59R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 27
- faded (was +1.0R or better, then lost): 12
- timed out: 2
- other: 8; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 46 / 30% / -0.31R | 30 / 43% / +0.08R | -0.39R [-1.39, +0.61] | no separation |
| vol_not_high | 57 / 35% / -0.13R | 19 / 37% / -0.23R | +0.10R [-0.95, +1.14] | no separation |
| vol_mid | 38 / 34% / -0.15R | 38 / 37% / -0.16R | +0.01R [-0.95, +0.97] | no separation |
| trend_with_pos | 40 / 30% / -0.33R | 36 / 42% / +0.03R | -0.36R [-1.32, +0.60] | no separation |
| trend_with_strong | 34 / 29% / -0.32R | 42 / 40% / -0.02R | -0.29R [-1.24, +0.65] | no separation |
| not_extended | 30 / 37% / -0.07R | 46 / 35% / -0.21R | +0.14R [-0.86, +1.14] | no separation |
| near_ema20 | 15 / 33% / -0.11R | 61 / 36% / -0.17R | +0.06R [-1.21, +1.32] | no separation |
| htf_with | 42 / 31% / -0.30R | 34 / 41% / +0.02R | -0.32R [-1.29, +0.66] | no separation |
| htf_not_against | 42 / 31% / -0.30R | 34 / 41% / +0.02R | -0.32R [-1.29, +0.66] | no separation |
| london_ny_hours | 58 / 33% / -0.22R | 18 / 44% / +0.05R | -0.27R [-1.36, +0.83] | no separation |
| not_friday | 64 / 38% / -0.06R | 12 / 25% / -0.67R | +0.61R [-0.43, +1.64] | no separation |
| not_monday | 61 / 34% / -0.20R | 15 / 40% / +0.01R | -0.21R [-1.48, +1.07] | no separation |

## asia_breakout: 52 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 31 / 26% / -0.41R | 21 / 52% / +0.43R | -0.84R [-2.10, +0.43] | no separation |
| vol_not_high | 40 / 38% / -0.06R | 12 / 33% / -0.12R | +0.06R [-1.42, +1.53] | no separation |
| vol_mid | 26 / 35% / -0.12R | 26 / 38% / -0.03R | -0.08R [-1.34, +1.17] | no separation |
| trend_with_pos | 20 / 25% / -0.38R | 32 / 44% / +0.12R | -0.50R [-1.74, +0.74] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 37 / 41% / +0.03R | -0.37R [-1.72, +0.98] | no separation |
| not_extended | 17 / 41% / +0.10R | 35 / 34% / -0.16R | +0.26R [-1.10, +1.63] | no separation |
| near_ema20 | 6 / 50% / +0.37R | 46 / 35% / -0.13R | n/a | too few |
| htf_with | 22 / 27% / -0.32R | 30 / 43% / +0.11R | -0.43R [-1.66, +0.81] | no separation |
| htf_not_against | 22 / 27% / -0.32R | 30 / 43% / +0.11R | -0.43R [-1.66, +0.81] | no separation |
| london_ny_hours | 46 / 33% / -0.20R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 46 / 39% / +0.01R | 6 / 17% / -0.73R | n/a | too few |
| not_monday | 40 / 38% / -0.03R | 12 / 33% / -0.22R | +0.19R [-1.24, +1.61] | no separation |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
