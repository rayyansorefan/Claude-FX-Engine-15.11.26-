# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 145 (52 won, 93 lost). Average win +1.55R, average loss -1.08R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 48
- faded (was +1.0R or better, then lost): 20
- timed out: 7
- other: 18; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 88 / 34% / -0.22R | 57 / 39% / -0.01R | -0.21R [-0.95, +0.53] | no separation |
| vol_not_high | 112 / 37% / -0.10R | 33 / 33% / -0.29R | +0.20R [-0.56, +0.95] | no separation |
| vol_mid | 64 / 38% / -0.11R | 81 / 35% / -0.17R | +0.06R [-0.65, +0.77] | no separation |
| trend_with_pos | 85 / 38% / -0.10R | 60 / 33% / -0.20R | +0.10R [-0.63, +0.83] | no separation |
| trend_with_strong | 67 / 36% / -0.13R | 78 / 36% / -0.15R | +0.02R [-0.68, +0.73] | no separation |
| not_extended | 75 / 36% / -0.11R | 70 / 36% / -0.17R | +0.06R [-0.65, +0.77] | no separation |
| near_ema20 | 41 / 34% / -0.11R | 104 / 37% / -0.15R | +0.05R [-0.75, +0.85] | no separation |
| htf_with | 88 / 39% / -0.07R | 57 / 32% / -0.25R | +0.18R [-0.55, +0.91] | no separation |
| htf_not_against | 88 / 39% / -0.07R | 57 / 32% / -0.25R | +0.18R [-0.55, +0.91] | no separation |
| london_ny_hours | 118 / 36% / -0.16R | 27 / 37% / -0.04R | -0.12R [-0.97, +0.73] | no separation |
| not_friday | 125 / 38% / -0.07R | 20 / 20% / -0.61R | +0.54R [-0.29, +1.37] | no separation |
| not_monday | 118 / 33% / -0.18R | 27 / 48% / +0.01R | -0.18R [-1.06, +0.70] | no separation |

## asia_breakout: 88 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 50 / 24% / -0.46R | 38 / 53% / +0.41R | -0.87R [-1.86, +0.12] | HYPOTHESIS: trades that pass it do WORSE |
| vol_not_high | 70 / 40% / +0.01R | 18 / 22% / -0.46R | +0.48R [-0.64, +1.59] | no separation |
| vol_mid | 39 / 33% / -0.16R | 49 / 39% / -0.02R | -0.14R [-1.15, +0.86] | no separation |
| trend_with_pos | 36 / 39% / +0.02R | 52 / 35% / -0.15R | +0.18R [-0.85, +1.20] | no separation |
| trend_with_strong | 22 / 36% / -0.05R | 66 / 36% / -0.09R | +0.04R [-1.13, +1.22] | no separation |
| not_extended | 39 / 38% / -0.01R | 49 / 35% / -0.14R | +0.14R [-0.87, +1.15] | no separation |
| near_ema20 | 14 / 50% / +0.35R | 74 / 34% / -0.17R | +0.52R [-0.92, +1.96] | no separation |
| htf_with | 39 / 38% / +0.01R | 49 / 35% / -0.15R | +0.16R [-0.85, +1.17] | no separation |
| htf_not_against | 39 / 38% / +0.01R | 49 / 35% / -0.15R | +0.16R [-0.85, +1.17] | no separation |
| london_ny_hours | 82 / 34% / -0.15R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 77 / 39% / -0.00R | 11 / 18% / -0.66R | +0.66R [-0.67, +1.98] | no separation |
| not_monday | 72 / 38% / -0.04R | 16 / 31% / -0.26R | +0.22R [-1.01, +1.44] | no separation |

## trend_pullback: 30 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 19 / 37% / -0.06R | 11 / 0% / -1.14R | +1.08R [+0.15, +2.01] | HYPOTHESIS: trades that pass it do better |
| vol_not_high | 24 / 25% / -0.43R | 6 / 17% / -0.55R | n/a | too few |
| vol_mid | 15 / 33% / -0.21R | 15 / 13% / -0.70R | +0.50R [-0.81, +1.81] | no separation |
| trend_with_pos | 27 / 26% / -0.38R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 26 / 27% / -0.35R | 4 / 0% / -1.13R | n/a | too few |
| not_extended | 26 / 23% / -0.42R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 22 / 18% / -0.47R | 8 / 38% / -0.40R | -0.07R [-1.44, +1.30] | no separation |
| htf_with | 25 / 28% / -0.31R | 5 / 0% / -1.15R | n/a | too few |
| htf_not_against | 25 / 28% / -0.31R | 5 / 0% / -1.15R | n/a | too few |
| london_ny_hours | 26 / 23% / -0.47R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 24 / 29% / -0.34R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 23 / 9% / -0.76R | 7 / 71% / +0.56R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
