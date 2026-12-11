# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 90 (36 won, 54 lost). Average win +1.60R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 28
- faded (was +1.0R or better, then lost): 14
- timed out: 2
- other: 10; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 55 / 35% / -0.20R | 35 / 49% / +0.24R | -0.44R [-1.39, +0.50] | no separation |
| vol_not_high | 69 / 42% / +0.05R | 21 / 33% / -0.31R | +0.36R [-0.61, +1.34] | no separation |
| vol_mid | 44 / 39% / -0.06R | 46 / 41% / -0.01R | -0.05R [-0.96, +0.86] | no separation |
| trend_with_pos | 50 / 38% / -0.10R | 40 / 42% / +0.06R | -0.16R [-1.09, +0.76] | no separation |
| trend_with_strong | 38 / 34% / -0.21R | 52 / 44% / +0.10R | -0.32R [-1.21, +0.58] | no separation |
| not_extended | 38 / 45% / +0.17R | 52 / 37% / -0.18R | +0.35R [-0.58, +1.28] | no separation |
| near_ema20 | 21 / 48% / +0.30R | 69 / 38% / -0.13R | +0.43R [-0.70, +1.56] | no separation |
| htf_with | 52 / 38% / -0.09R | 38 / 42% / +0.05R | -0.14R [-1.08, +0.79] | no separation |
| htf_not_against | 52 / 38% / -0.09R | 38 / 42% / +0.05R | -0.14R [-1.08, +0.79] | no separation |
| london_ny_hours | 71 / 39% / -0.04R | 19 / 42% / -0.01R | -0.03R [-1.08, +1.02] | no separation |
| not_friday | 76 / 43% / +0.10R | 14 / 21% / -0.75R | +0.85R [-0.07, +1.77] | no separation |
| not_monday | 74 / 39% / -0.04R | 16 / 44% / +0.02R | -0.06R [-1.26, +1.13] | no separation |

## asia_breakout: 62 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 36 / 28% / -0.35R | 26 / 58% / +0.58R | -0.92R [-2.08, +0.23] | no separation |
| vol_not_high | 48 / 44% / +0.13R | 14 / 29% / -0.26R | +0.38R [-0.94, +1.71] | no separation |
| vol_mid | 29 / 38% / -0.02R | 33 / 42% / +0.09R | -0.12R [-1.29, +1.06] | no separation |
| trend_with_pos | 26 / 35% / -0.09R | 36 / 44% / +0.14R | -0.23R [-1.41, +0.95] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 47 / 45% / +0.16R | -0.50R [-1.81, +0.81] | no separation |
| not_extended | 23 / 48% / +0.29R | 39 / 36% / -0.11R | +0.40R [-0.82, +1.63] | no separation |
| near_ema20 | 10 / 60% / +0.67R | 52 / 37% / -0.08R | +0.75R [-0.87, +2.36] | no separation |
| htf_with | 28 / 36% / -0.07R | 34 / 44% / +0.13R | -0.20R [-1.37, +0.97] | no separation |
| htf_not_against | 28 / 36% / -0.07R | 34 / 44% / +0.13R | -0.20R [-1.37, +0.97] | no separation |
| london_ny_hours | 56 / 38% / -0.05R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 54 / 44% / +0.17R | 8 / 12% / -0.86R | +1.03R [-0.32, +2.38] | no separation |
| not_monday | 50 / 42% / +0.10R | 12 / 33% / -0.22R | +0.32R [-1.08, +1.71] | no separation |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
