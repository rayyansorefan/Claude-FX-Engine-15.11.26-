# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 137 (50 won, 87 lost). Average win +1.58R, average loss -1.09R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 44
- faded (was +1.0R or better, then lost): 20
- timed out: 6
- other: 17; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 81 / 35% / -0.19R | 56 / 39% / -0.00R | -0.18R [-0.95, +0.58] | no separation |
| vol_not_high | 108 / 38% / -0.06R | 29 / 31% / -0.30R | +0.24R [-0.57, +1.04] | no separation |
| vol_mid | 61 / 39% / -0.05R | 76 / 34% / -0.16R | +0.10R [-0.64, +0.85] | no separation |
| trend_with_pos | 80 / 38% / -0.08R | 57 / 35% / -0.16R | +0.08R [-0.68, +0.84] | no separation |
| trend_with_strong | 65 / 35% / -0.13R | 72 / 38% / -0.10R | -0.04R [-0.77, +0.70] | no separation |
| not_extended | 69 / 36% / -0.08R | 68 / 37% / -0.14R | +0.06R [-0.68, +0.80] | no separation |
| near_ema20 | 39 / 33% / -0.09R | 98 / 38% / -0.12R | +0.03R [-0.81, +0.86] | no separation |
| htf_with | 84 / 38% / -0.06R | 53 / 34% / -0.19R | +0.12R [-0.65, +0.89] | no separation |
| htf_not_against | 84 / 38% / -0.06R | 53 / 34% / -0.19R | +0.12R [-0.65, +0.89] | no separation |
| london_ny_hours | 111 / 36% / -0.13R | 26 / 38% / -0.02R | -0.11R [-0.99, +0.77] | no separation |
| not_friday | 117 / 39% / -0.03R | 20 / 20% / -0.61R | +0.58R [-0.26, +1.41] | no separation |
| not_monday | 113 / 35% / -0.14R | 24 / 46% / -0.01R | -0.13R [-1.08, +0.83] | no separation |

## asia_breakout: 84 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 46 / 26% / -0.39R | 38 / 53% / +0.41R | -0.80R [-1.82, +0.21] | no separation |
| vol_not_high | 67 / 42% / +0.07R | 17 / 24% / -0.41R | +0.48R [-0.68, +1.65] | no separation |
| vol_mid | 36 / 36% / -0.08R | 48 / 40% / +0.01R | -0.08R [-1.13, +0.96] | no separation |
| trend_with_pos | 34 / 41% / +0.10R | 50 / 36% / -0.11R | +0.21R [-0.85, +1.27] | no separation |
| trend_with_strong | 21 / 38% / +0.01R | 63 / 38% / -0.04R | +0.05R [-1.17, +1.26] | no separation |
| not_extended | 37 / 41% / +0.06R | 47 / 36% / -0.10R | +0.16R [-0.88, +1.20] | no separation |
| near_ema20 | 14 / 50% / +0.35R | 70 / 36% / -0.11R | +0.46R [-0.99, +1.91] | no separation |
| htf_with | 38 / 39% / +0.04R | 46 / 37% / -0.08R | +0.12R [-0.92, +1.16] | no separation |
| htf_not_against | 38 / 39% / +0.04R | 46 / 37% / -0.08R | +0.12R [-0.92, +1.16] | no separation |
| london_ny_hours | 78 / 36% / -0.10R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 73 / 41% / +0.07R | 11 / 18% / -0.66R | +0.72R [-0.61, +2.06] | no separation |
| not_monday | 68 / 40% / +0.03R | 16 / 31% / -0.26R | +0.29R [-0.95, +1.52] | no separation |

## trend_pullback: 29 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 18 / 33% / -0.12R | 11 / 0% / -1.14R | +1.02R [+0.06, +1.97] | HYPOTHESIS: trades that pass it do better |
| vol_not_high | 24 / 25% / -0.43R | 5 / 0% / -0.88R | n/a | too few |
| vol_mid | 15 / 33% / -0.21R | 14 / 7% / -0.83R | +0.63R [-0.64, +1.90] | no separation |
| trend_with_pos | 26 / 23% / -0.44R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 25 / 24% / -0.41R | 4 / 0% / -1.13R | n/a | too few |
| not_extended | 25 / 20% / -0.48R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 22 / 18% / -0.47R | 7 / 29% / -0.62R | n/a | too few |
| htf_with | 24 / 25% / -0.37R | 5 / 0% / -1.15R | n/a | too few |
| htf_not_against | 24 / 25% / -0.37R | 5 / 0% / -1.15R | n/a | too few |
| london_ny_hours | 25 / 20% / -0.54R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 23 / 26% / -0.40R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 23 / 9% / -0.76R | 6 / 67% / +0.46R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
