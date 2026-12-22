# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 118 (46 won, 72 lost). Average win +1.59R, average loss -1.10R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 38
- faded (was +1.0R or better, then lost): 17
- timed out: 4
- other: 13; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 74 / 35% / -0.18R | 44 / 45% / +0.16R | -0.34R [-1.20, +0.52] | no separation |
| vol_not_high | 93 / 42% / +0.03R | 25 / 28% / -0.35R | +0.38R [-0.48, +1.25] | no separation |
| vol_mid | 59 / 41% / -0.04R | 59 / 37% / -0.06R | +0.03R [-0.78, +0.84] | no separation |
| trend_with_pos | 70 / 40% / -0.03R | 48 / 38% / -0.08R | +0.04R [-0.79, +0.88] | no separation |
| trend_with_strong | 56 / 38% / -0.10R | 62 / 40% / -0.00R | -0.10R [-0.91, +0.71] | no separation |
| not_extended | 58 / 40% / +0.01R | 60 / 38% / -0.11R | +0.12R [-0.69, +0.93] | no separation |
| near_ema20 | 32 / 38% / +0.03R | 86 / 40% / -0.08R | +0.11R [-0.83, +1.06] | no separation |
| htf_with | 71 / 39% / -0.05R | 47 / 38% / -0.05R | +0.00R [-0.84, +0.85] | no separation |
| htf_not_against | 71 / 39% / -0.05R | 47 / 38% / -0.05R | +0.00R [-0.84, +0.85] | no separation |
| london_ny_hours | 96 / 39% / -0.07R | 22 / 41% / +0.03R | -0.10R [-1.09, +0.89] | no separation |
| not_friday | 98 / 43% / +0.06R | 20 / 20% / -0.61R | +0.67R [-0.19, +1.53] | no separation |
| not_monday | 98 / 37% / -0.08R | 20 / 50% / +0.11R | -0.19R [-1.26, +0.88] | no separation |

## asia_breakout: 76 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 44 / 27% / -0.36R | 32 / 56% / +0.54R | -0.89R [-1.97, +0.18] | no separation |
| vol_not_high | 61 / 43% / +0.10R | 15 / 27% / -0.31R | +0.41R [-0.86, +1.69] | no separation |
| vol_mid | 36 / 36% / -0.08R | 40 / 42% / +0.11R | -0.18R [-1.28, +0.91] | no separation |
| trend_with_pos | 33 / 39% / +0.05R | 43 / 40% / -0.00R | +0.05R [-1.06, +1.15] | no separation |
| trend_with_strong | 20 / 35% / -0.08R | 56 / 41% / +0.06R | -0.14R [-1.39, +1.11] | no separation |
| not_extended | 33 / 42% / +0.13R | 43 / 37% / -0.07R | +0.20R [-0.91, +1.30] | no separation |
| near_ema20 | 13 / 54% / +0.48R | 63 / 37% / -0.08R | +0.56R [-0.94, +2.05] | no separation |
| htf_with | 34 / 38% / +0.01R | 42 / 40% / +0.03R | -0.02R [-1.12, +1.08] | no separation |
| htf_not_against | 34 / 38% / +0.01R | 42 / 40% / +0.03R | -0.02R [-1.12, +1.08] | no separation |
| london_ny_hours | 70 / 37% / -0.05R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 65 / 43% / +0.13R | 11 / 18% / -0.66R | +0.79R [-0.56, +2.14] | no separation |
| not_monday | 62 / 40% / +0.05R | 14 / 36% / -0.13R | +0.18R [-1.17, +1.54] | no separation |

## trend_pullback: 23 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 16 / 38% / -0.07R | 7 / 0% / -1.14R | n/a | too few |
| vol_not_high | 18 / 33% / -0.26R | 5 / 0% / -0.88R | n/a | too few |
| vol_mid | 13 / 38% / -0.15R | 10 / 10% / -0.71R | +0.56R [-1.00, +2.11] | no separation |
| trend_with_pos | 20 / 30% / -0.29R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 20 / 30% / -0.29R | 3 / 0% / -1.11R | n/a | too few |
| not_extended | 19 / 26% / -0.33R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 17 / 24% / -0.34R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 19 / 32% / -0.24R | 4 / 0% / -1.14R | n/a | too few |
| htf_not_against | 19 / 32% / -0.24R | 4 / 0% / -1.14R | n/a | too few |
| london_ny_hours | 19 / 26% / -0.41R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 17 / 35% / -0.21R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 18 / 11% / -0.72R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
