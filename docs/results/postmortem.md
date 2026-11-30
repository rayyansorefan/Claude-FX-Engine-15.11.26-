# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 50 (20 won, 30 lost). Average win +1.66R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 22
- faded (was +1.0R or better, then lost): 4
- timed out: 1
- other: 3; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 24 / 33% / -0.18R | 26 / 46% / +0.15R | -0.33R [-1.57, +0.91] | no separation |
| vol_not_high | 36 / 39% / -0.01R | 14 / 43% / -0.02R | +0.02R [-1.33, +1.36] | no separation |
| vol_mid | 22 / 41% / +0.03R | 28 / 39% / -0.04R | +0.08R [-1.18, +1.34] | no separation |
| trend_with_pos | 28 / 32% / -0.26R | 22 / 50% / +0.31R | -0.57R [-1.82, +0.68] | no separation |
| trend_with_strong | 26 / 27% / -0.36R | 24 / 54% / +0.37R | -0.74R [-1.94, +0.47] | no separation |
| not_extended | 18 / 39% / -0.03R | 32 / 41% / +0.00R | -0.04R [-1.34, +1.26] | no separation |
| near_ema20 | 11 / 36% / -0.01R | 39 / 41% / -0.01R | -0.01R [-1.56, +1.55] | no separation |
| htf_with | 30 / 33% / -0.22R | 20 / 50% / +0.31R | -0.54R [-1.81, +0.74] | no separation |
| htf_not_against | 30 / 33% / -0.22R | 20 / 50% / +0.31R | -0.54R [-1.81, +0.74] | no separation |
| london_ny_hours | 33 / 36% / -0.04R | 17 / 47% / +0.06R | -0.10R [-1.38, +1.17] | no separation |
| not_friday | 42 / 43% / +0.10R | 8 / 25% / -0.59R | +0.69R [-0.70, +2.08] | no separation |
| not_monday | 42 / 40% / -0.01R | 8 / 38% / +0.01R | -0.03R [-1.86, +1.80] | no separation |

## asia_breakout: 32 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 14 / 36% / -0.07R | 18 / 56% / +0.52R | -0.58R [-2.25, +1.08] | no separation |
| vol_not_high | 24 / 46% / +0.22R | 8 / 50% / +0.38R | -0.16R [-2.13, +1.81] | no separation |
| vol_mid | 14 / 50% / +0.36R | 18 / 44% / +0.19R | +0.18R [-1.53, +1.88] | no separation |
| trend_with_pos | 14 / 36% / -0.07R | 18 / 56% / +0.52R | -0.59R [-2.26, +1.09] | no separation |
| trend_with_strong | 13 / 31% / -0.21R | 19 / 58% / +0.59R | -0.80R [-2.46, +0.85] | no separation |
| not_extended | 8 / 50% / +0.36R | 24 / 46% / +0.23R | +0.13R [-1.87, +2.14] | no separation |
| near_ema20 | 5 / 60% / +0.69R | 27 / 44% / +0.18R | n/a | too few |
| htf_with | 16 / 38% / -0.03R | 16 / 56% / +0.55R | -0.58R [-2.24, +1.09] | no separation |
| htf_not_against | 16 / 38% / -0.03R | 16 / 56% / +0.55R | -0.58R [-2.24, +1.09] | no separation |
| london_ny_hours | 26 / 42% / +0.12R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 28 / 50% / +0.36R | 4 / 25% / -0.44R | n/a | too few |
| not_monday | 26 / 50% / +0.35R | 6 / 33% / -0.12R | n/a | too few |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
