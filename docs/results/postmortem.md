# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 56 (20 won, 36 lost). Average win +1.66R, average loss -1.13R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 22
- faded (was +1.0R or better, then lost): 7
- timed out: 1
- other: 6; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 29 / 28% / -0.35R | 27 / 44% / +0.10R | -0.45R [-1.58, +0.69] | no separation |
| vol_not_high | 42 / 33% / -0.17R | 14 / 43% / -0.02R | -0.15R [-1.45, +1.15] | no separation |
| vol_mid | 27 / 33% / -0.18R | 29 / 38% / -0.08R | -0.10R [-1.25, +1.05] | no separation |
| trend_with_pos | 30 / 30% / -0.32R | 26 / 42% / +0.08R | -0.40R [-1.55, +0.75] | no separation |
| trend_with_strong | 27 / 26% / -0.39R | 29 / 45% / +0.11R | -0.50R [-1.63, +0.62] | no separation |
| not_extended | 19 / 37% / -0.09R | 37 / 35% / -0.15R | +0.06R [-1.16, +1.29] | no separation |
| near_ema20 | 11 / 36% / -0.01R | 45 / 36% / -0.16R | +0.15R [-1.38, +1.67] | no separation |
| htf_with | 31 / 32% / -0.25R | 25 / 40% / +0.02R | -0.28R [-1.44, +0.88] | no separation |
| htf_not_against | 31 / 32% / -0.25R | 25 / 40% / +0.02R | -0.28R [-1.44, +0.88] | no separation |
| london_ny_hours | 39 / 31% / -0.21R | 17 / 47% / +0.06R | -0.27R [-1.49, +0.95] | no separation |
| not_friday | 48 / 38% / -0.06R | 8 / 25% / -0.59R | +0.53R [-0.83, +1.89] | no separation |
| not_monday | 47 / 36% / -0.13R | 9 / 33% / -0.12R | -0.02R [-1.69, +1.65] | no separation |

## asia_breakout: 38 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 19 / 26% / -0.35R | 19 / 53% / +0.43R | -0.78R [-2.24, +0.68] | no separation |
| vol_not_high | 30 / 37% / -0.05R | 8 / 50% / +0.38R | -0.43R [-2.34, +1.47] | no separation |
| vol_mid | 19 / 37% / -0.03R | 19 / 42% / +0.11R | -0.15R [-1.66, +1.36] | no separation |
| trend_with_pos | 16 / 31% / -0.20R | 22 / 45% / +0.22R | -0.42R [-1.92, +1.09] | no separation |
| trend_with_strong | 14 / 29% / -0.28R | 24 / 46% / +0.23R | -0.51R [-2.04, +1.02] | no separation |
| not_extended | 9 / 44% / +0.20R | 29 / 38% / -0.01R | +0.21R [-1.63, +2.05] | no separation |
| near_ema20 | 5 / 60% / +0.69R | 33 / 36% / -0.06R | n/a | too few |
| htf_with | 17 / 35% / -0.09R | 21 / 43% / +0.15R | -0.24R [-1.75, +1.27] | no separation |
| htf_not_against | 17 / 35% / -0.09R | 21 / 43% / +0.15R | -0.24R [-1.75, +1.27] | no separation |
| london_ny_hours | 32 / 34% / -0.12R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 34 / 41% / +0.10R | 4 / 25% / -0.44R | n/a | too few |
| not_monday | 31 / 42% / +0.11R | 7 / 29% / -0.27R | n/a | too few |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
