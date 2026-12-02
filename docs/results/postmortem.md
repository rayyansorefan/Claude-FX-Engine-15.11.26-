# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 60 (22 won, 38 lost). Average win +1.68R, average loss -1.13R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 23
- faded (was +1.0R or better, then lost): 8
- timed out: 1
- other: 6; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 32 / 31% / -0.23R | 28 / 43% / +0.06R | -0.29R [-1.41, +0.84] | no separation |
| vol_not_high | 45 / 36% / -0.10R | 15 / 40% / -0.09R | -0.01R [-1.26, +1.25] | no separation |
| vol_mid | 29 / 38% / -0.04R | 31 / 35% / -0.15R | +0.11R [-1.01, +1.23] | no separation |
| trend_with_pos | 32 / 28% / -0.37R | 28 / 46% / +0.21R | -0.58R [-1.69, +0.53] | no separation |
| trend_with_strong | 29 / 24% / -0.44R | 31 / 48% / +0.23R | -0.67R [-1.75, +0.41] | no separation |
| not_extended | 22 / 41% / +0.04R | 38 / 34% / -0.18R | +0.22R [-0.96, +1.40] | no separation |
| near_ema20 | 12 / 33% / -0.11R | 48 / 38% / -0.09R | -0.01R [-1.45, +1.43] | no separation |
| htf_with | 33 / 30% / -0.31R | 27 / 44% / +0.16R | -0.47R [-1.59, +0.66] | no separation |
| htf_not_against | 33 / 30% / -0.31R | 27 / 44% / +0.16R | -0.47R [-1.59, +0.66] | no separation |
| london_ny_hours | 43 / 33% / -0.16R | 17 / 47% / +0.06R | -0.22R [-1.42, +0.99] | no separation |
| not_friday | 52 / 38% / -0.02R | 8 / 25% / -0.59R | +0.57R [-0.78, +1.92] | no separation |
| not_monday | 51 / 37% / -0.09R | 9 / 33% / -0.12R | +0.02R [-1.64, +1.69] | no separation |

## asia_breakout: 41 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 22 / 32% / -0.18R | 19 / 53% / +0.43R | -0.61R [-2.05, +0.84] | no separation |
| vol_not_high | 32 / 41% / +0.07R | 9 / 44% / +0.22R | -0.14R [-1.94, +1.65] | no separation |
| vol_mid | 21 / 43% / +0.15R | 20 / 40% / +0.05R | +0.10R [-1.37, +1.56] | no separation |
| trend_with_pos | 17 / 29% / -0.25R | 24 / 50% / +0.36R | -0.61R [-2.05, +0.83] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 26 / 50% / +0.36R | -0.69R [-2.14, +0.76] | no separation |
| not_extended | 11 / 55% / +0.51R | 30 / 37% / -0.05R | +0.55R [-1.13, +2.24] | no separation |
| near_ema20 | 5 / 60% / +0.69R | 36 / 39% / +0.02R | n/a | too few |
| htf_with | 18 / 33% / -0.15R | 23 / 48% / +0.30R | -0.45R [-1.90, +1.01] | no separation |
| htf_not_against | 18 / 33% / -0.15R | 23 / 48% / +0.30R | -0.45R [-1.90, +1.01] | no separation |
| london_ny_hours | 35 / 37% / -0.03R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 37 / 43% / +0.16R | 4 / 25% / -0.44R | n/a | too few |
| not_monday | 34 / 44% / +0.18R | 7 / 29% / -0.27R | n/a | too few |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
