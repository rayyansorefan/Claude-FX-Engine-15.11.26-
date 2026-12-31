# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 153 (54 won, 99 lost). Average win +1.54R, average loss -1.09R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 49
- faded (was +1.0R or better, then lost): 21
- timed out: 7
- other: 22; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 96 / 33% / -0.25R | 57 / 39% / -0.01R | -0.24R [-0.97, +0.49] | no separation |
| vol_not_high | 119 / 35% / -0.14R | 34 / 35% / -0.26R | +0.12R [-0.62, +0.86] | no separation |
| vol_mid | 71 / 35% / -0.17R | 82 / 35% / -0.15R | -0.02R [-0.71, +0.67] | no separation |
| trend_with_pos | 91 / 37% / -0.11R | 62 / 32% / -0.24R | +0.12R [-0.58, +0.83] | no separation |
| trend_with_strong | 71 / 35% / -0.15R | 82 / 35% / -0.18R | +0.03R [-0.65, +0.72] | no separation |
| not_extended | 78 / 37% / -0.09R | 75 / 33% / -0.24R | +0.15R [-0.54, +0.83] | no separation |
| near_ema20 | 42 / 36% / -0.06R | 111 / 35% / -0.20R | +0.14R [-0.65, +0.93] | no separation |
| htf_with | 95 / 38% / -0.10R | 58 / 31% / -0.27R | +0.17R [-0.55, +0.89] | no separation |
| htf_not_against | 95 / 38% / -0.10R | 58 / 31% / -0.27R | +0.17R [-0.55, +0.89] | no separation |
| london_ny_hours | 126 / 35% / -0.19R | 27 / 37% / -0.04R | -0.15R [-0.99, +0.70] | no separation |
| not_friday | 133 / 38% / -0.10R | 20 / 20% / -0.61R | +0.51R [-0.31, +1.33] | no separation |
| not_monday | 126 / 33% / -0.20R | 27 / 48% / +0.01R | -0.21R [-1.08, +0.67] | no separation |

## asia_breakout: 93 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 55 / 22% / -0.53R | 38 / 53% / +0.41R | -0.94R [-1.90, +0.03] | HYPOTHESIS: trades that pass it do WORSE |
| vol_not_high | 75 / 37% / -0.07R | 18 / 22% / -0.46R | +0.39R [-0.71, +1.50] | no separation |
| vol_mid | 44 / 30% / -0.28R | 49 / 39% / -0.02R | -0.26R [-1.22, +0.69] | no separation |
| trend_with_pos | 39 / 36% / -0.07R | 54 / 33% / -0.20R | +0.13R [-0.85, +1.11] | no separation |
| trend_with_strong | 24 / 33% / -0.14R | 69 / 35% / -0.15R | +0.00R [-1.11, +1.12] | no separation |
| not_extended | 40 / 38% / -0.04R | 53 / 32% / -0.22R | +0.18R [-0.80, +1.16] | no separation |
| near_ema20 | 14 / 50% / +0.35R | 79 / 32% / -0.23R | +0.58R [-0.85, +2.02] | no separation |
| htf_with | 43 / 35% / -0.10R | 50 / 34% / -0.18R | +0.08R [-0.89, +1.04] | no separation |
| htf_not_against | 43 / 35% / -0.10R | 50 / 34% / -0.18R | +0.08R [-0.89, +1.04] | no separation |
| london_ny_hours | 87 / 32% / -0.21R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 82 / 37% / -0.08R | 11 / 18% / -0.66R | +0.58R [-0.74, +1.90] | no separation |
| not_monday | 77 / 35% / -0.12R | 16 / 31% / -0.26R | +0.14R [-1.07, +1.36] | no separation |

## trend_pullback: 33 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 22 / 41% / +0.02R | 11 / 0% / -1.14R | +1.16R [+0.29, +2.04] | HYPOTHESIS: trades that pass it do better |
| vol_not_high | 26 / 27% / -0.37R | 7 / 29% / -0.33R | n/a | too few |
| vol_mid | 17 / 35% / -0.14R | 16 / 19% / -0.60R | +0.46R [-0.84, +1.75] | no separation |
| trend_with_pos | 30 / 30% / -0.29R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 28 / 29% / -0.30R | 5 / 20% / -0.71R | n/a | too few |
| not_extended | 28 / 29% / -0.29R | 5 / 20% / -0.80R | n/a | too few |
| near_ema20 | 23 / 22% / -0.38R | 10 / 40% / -0.34R | -0.03R [-1.35, +1.29] | no separation |
| htf_with | 28 / 32% / -0.22R | 5 / 0% / -1.15R | n/a | too few |
| htf_not_against | 28 / 32% / -0.22R | 5 / 0% / -1.15R | n/a | too few |
| london_ny_hours | 29 / 28% / -0.37R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 27 / 33% / -0.24R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 26 / 15% / -0.61R | 7 / 71% / +0.56R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
