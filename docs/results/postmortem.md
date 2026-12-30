# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 148 (52 won, 96 lost). Average win +1.55R, average loss -1.09R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 49
- faded (was +1.0R or better, then lost): 20
- timed out: 7
- other: 20; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 91 / 33% / -0.26R | 57 / 39% / -0.01R | -0.24R [-0.98, +0.49] | no separation |
| vol_not_high | 115 / 36% / -0.13R | 33 / 33% / -0.29R | +0.17R [-0.59, +0.92] | no separation |
| vol_mid | 67 / 36% / -0.16R | 81 / 35% / -0.17R | +0.01R [-0.69, +0.71] | no separation |
| trend_with_pos | 87 / 37% / -0.12R | 61 / 33% / -0.22R | +0.09R [-0.62, +0.81] | no separation |
| trend_with_strong | 68 / 35% / -0.14R | 80 / 35% / -0.18R | +0.03R [-0.66, +0.73] | no separation |
| not_extended | 76 / 36% / -0.13R | 72 / 35% / -0.20R | +0.07R [-0.63, +0.77] | no separation |
| near_ema20 | 41 / 34% / -0.11R | 107 / 36% / -0.19R | +0.08R [-0.72, +0.87] | no separation |
| htf_with | 90 / 38% / -0.10R | 58 / 31% / -0.27R | +0.17R [-0.55, +0.90] | no separation |
| htf_not_against | 90 / 38% / -0.10R | 58 / 31% / -0.27R | +0.17R [-0.55, +0.90] | no separation |
| london_ny_hours | 121 / 35% / -0.19R | 27 / 37% / -0.04R | -0.15R [-1.00, +0.70] | no separation |
| not_friday | 128 / 38% / -0.09R | 20 / 20% / -0.61R | +0.51R [-0.31, +1.34] | no separation |
| not_monday | 121 / 32% / -0.20R | 27 / 48% / +0.01R | -0.21R [-1.09, +0.67] | no separation |

## asia_breakout: 90 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 52 / 23% / -0.49R | 38 / 53% / +0.41R | -0.90R [-1.88, +0.08] | HYPOTHESIS: trades that pass it do WORSE |
| vol_not_high | 72 / 39% / -0.02R | 18 / 22% / -0.46R | +0.44R [-0.67, +1.55] | no separation |
| vol_mid | 41 / 32% / -0.22R | 49 / 39% / -0.02R | -0.20R [-1.18, +0.79] | no separation |
| trend_with_pos | 37 / 38% / -0.01R | 53 / 34% / -0.18R | +0.17R [-0.84, +1.17] | no separation |
| trend_with_strong | 22 / 36% / -0.05R | 68 / 35% / -0.13R | +0.08R [-1.09, +1.25] | no separation |
| not_extended | 40 / 38% / -0.04R | 50 / 34% / -0.17R | +0.13R [-0.87, +1.12] | no separation |
| near_ema20 | 14 / 50% / +0.35R | 76 / 33% / -0.19R | +0.55R [-0.89, +1.98] | no separation |
| htf_with | 40 / 38% / -0.02R | 50 / 34% / -0.18R | +0.16R [-0.84, +1.15] | no separation |
| htf_not_against | 40 / 38% / -0.02R | 50 / 34% / -0.18R | +0.16R [-0.84, +1.15] | no separation |
| london_ny_hours | 84 / 33% / -0.18R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 79 / 38% / -0.03R | 11 / 18% / -0.66R | +0.62R [-0.70, +1.95] | no separation |
| not_monday | 74 / 36% / -0.08R | 16 / 31% / -0.26R | +0.18R [-1.04, +1.41] | no separation |

## trend_pullback: 31 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 20 / 35% / -0.11R | 11 / 0% / -1.14R | +1.03R [+0.13, +1.93] | HYPOTHESIS: trades that pass it do better |
| vol_not_high | 25 / 24% / -0.46R | 6 / 17% / -0.55R | n/a | too few |
| vol_mid | 16 / 31% / -0.27R | 15 / 13% / -0.70R | +0.44R [-0.83, +1.71] | no separation |
| trend_with_pos | 28 / 25% / -0.41R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 27 / 26% / -0.38R | 4 / 0% / -1.13R | n/a | too few |
| not_extended | 26 / 23% / -0.42R | 5 / 20% / -0.80R | n/a | too few |
| near_ema20 | 22 / 18% / -0.47R | 9 / 33% / -0.49R | +0.01R [-1.29, +1.31] | no separation |
| htf_with | 26 / 27% / -0.35R | 5 / 0% / -1.15R | n/a | too few |
| htf_not_against | 26 / 27% / -0.35R | 5 / 0% / -1.15R | n/a | too few |
| london_ny_hours | 27 / 22% / -0.50R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 25 / 28% / -0.37R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 24 / 8% / -0.78R | 7 / 71% / +0.56R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
