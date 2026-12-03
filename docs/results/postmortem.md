# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 62 (22 won, 40 lost). Average win +1.68R, average loss -1.13R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 24
- faded (was +1.0R or better, then lost): 9
- timed out: 1
- other: 6; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 34 / 29% / -0.29R | 28 / 43% / +0.06R | -0.34R [-1.44, +0.76] | no separation |
| vol_not_high | 46 / 35% / -0.13R | 16 / 38% / -0.15R | +0.03R [-1.18, +1.23] | no separation |
| vol_mid | 30 / 37% / -0.09R | 32 / 34% / -0.18R | +0.09R [-1.00, +1.19] | no separation |
| trend_with_pos | 32 / 28% / -0.37R | 30 / 43% / +0.12R | -0.49R [-1.57, +0.60] | no separation |
| trend_with_strong | 29 / 24% / -0.44R | 33 / 45% / +0.14R | -0.58R [-1.64, +0.48] | no separation |
| not_extended | 22 / 41% / +0.04R | 40 / 32% / -0.23R | +0.27R [-0.89, +1.44] | no separation |
| near_ema20 | 12 / 33% / -0.11R | 50 / 36% / -0.14R | +0.03R [-1.40, +1.47] | no separation |
| htf_with | 34 / 29% / -0.33R | 28 / 43% / +0.10R | -0.43R [-1.54, +0.67] | no separation |
| htf_not_against | 34 / 29% / -0.33R | 28 / 43% / +0.10R | -0.43R [-1.54, +0.67] | no separation |
| london_ny_hours | 45 / 31% / -0.21R | 17 / 47% / +0.06R | -0.26R [-1.46, +0.93] | no separation |
| not_friday | 54 / 37% / -0.07R | 8 / 25% / -0.59R | +0.52R [-0.82, +1.87] | no separation |
| not_monday | 53 / 36% / -0.14R | 9 / 33% / -0.12R | -0.02R [-1.68, +1.64] | no separation |

## asia_breakout: 43 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 24 / 29% / -0.27R | 19 / 53% / +0.43R | -0.69R [-2.10, +0.71] | no separation |
| vol_not_high | 33 / 39% / +0.03R | 10 / 40% / +0.09R | -0.06R [-1.75, +1.62] | no separation |
| vol_mid | 22 / 41% / +0.08R | 21 / 38% / -0.00R | +0.08R [-1.34, +1.50] | no separation |
| trend_with_pos | 17 / 29% / -0.25R | 26 / 46% / +0.23R | -0.49R [-1.90, +0.93] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 28 / 46% / +0.24R | -0.58R [-2.01, +0.85] | no separation |
| not_extended | 11 / 55% / +0.51R | 32 / 34% / -0.12R | +0.63R [-1.04, +2.29] | no separation |
| near_ema20 | 5 / 60% / +0.69R | 38 / 37% / -0.04R | n/a | too few |
| htf_with | 19 / 32% / -0.20R | 24 / 46% / +0.23R | -0.42R [-1.83, +0.98] | no separation |
| htf_not_against | 19 / 32% / -0.20R | 24 / 46% / +0.23R | -0.42R [-1.83, +0.98] | no separation |
| london_ny_hours | 37 / 35% / -0.09R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 39 / 41% / +0.09R | 4 / 25% / -0.44R | n/a | too few |
| not_monday | 36 / 42% / +0.10R | 7 / 29% / -0.27R | n/a | too few |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
