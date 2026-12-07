# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 69 (23 won, 46 lost). Average win +1.65R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 26
- faded (was +1.0R or better, then lost): 10
- timed out: 2
- other: 8; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 41 / 27% / -0.37R | 28 / 43% / +0.06R | -0.42R [-1.46, +0.62] | no separation |
| vol_not_high | 52 / 33% / -0.19R | 17 / 35% / -0.21R | +0.02R [-1.11, +1.15] | no separation |
| vol_mid | 35 / 34% / -0.16R | 34 / 32% / -0.23R | +0.08R [-0.93, +1.09] | no separation |
| trend_with_pos | 37 / 27% / -0.39R | 32 / 41% / +0.03R | -0.42R [-1.43, +0.60] | no separation |
| trend_with_strong | 32 / 25% / -0.41R | 37 / 41% / -0.01R | -0.40R [-1.39, +0.59] | no separation |
| not_extended | 25 / 36% / -0.10R | 44 / 32% / -0.25R | +0.15R [-0.92, +1.22] | no separation |
| near_ema20 | 13 / 31% / -0.18R | 56 / 34% / -0.20R | +0.02R [-1.32, +1.35] | no separation |
| htf_with | 39 / 28% / -0.35R | 30 / 40% / +0.01R | -0.36R [-1.40, +0.67] | no separation |
| htf_not_against | 39 / 28% / -0.35R | 30 / 40% / +0.01R | -0.36R [-1.40, +0.67] | no separation |
| london_ny_hours | 51 / 29% / -0.28R | 18 / 44% / +0.05R | -0.33R [-1.44, +0.79] | no separation |
| not_friday | 58 / 36% / -0.09R | 11 / 18% / -0.76R | +0.68R [-0.39, +1.74] | no separation |
| not_monday | 59 / 34% / -0.19R | 10 / 30% / -0.22R | +0.03R [-1.49, +1.56] | no separation |

## asia_breakout: 47 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 28 / 25% / -0.40R | 19 / 53% / +0.43R | -0.83R [-2.18, +0.52] | no separation |
| vol_not_high | 36 / 36% / -0.08R | 11 / 36% / -0.02R | -0.06R [-1.64, +1.51] | no separation |
| vol_mid | 24 / 38% / -0.04R | 23 / 35% / -0.10R | +0.06R [-1.27, +1.40] | no separation |
| trend_with_pos | 19 / 26% / -0.35R | 28 / 43% / +0.12R | -0.47R [-1.79, +0.85] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 32 / 41% / +0.06R | -0.40R [-1.79, +0.99] | no separation |
| not_extended | 13 / 46% / +0.25R | 34 / 32% / -0.19R | +0.44R [-1.11, +1.98] | no separation |
| near_ema20 | 5 / 60% / +0.69R | 42 / 33% / -0.16R | n/a | too few |
| htf_with | 21 / 29% / -0.28R | 26 / 42% / +0.11R | -0.39R [-1.71, +0.93] | no separation |
| htf_not_against | 21 / 29% / -0.28R | 26 / 42% / +0.11R | -0.39R [-1.71, +0.93] | no separation |
| london_ny_hours | 41 / 32% / -0.20R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 41 / 39% / +0.03R | 6 / 17% / -0.73R | n/a | too few |
| not_monday | 39 / 38% / -0.00R | 8 / 25% / -0.38R | +0.38R [-1.32, +2.09] | no separation |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
