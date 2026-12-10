# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 87 (35 won, 52 lost). Average win +1.60R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 28
- faded (was +1.0R or better, then lost): 12
- timed out: 2
- other: 10; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 53 / 36% / -0.17R | 34 / 47% / +0.20R | -0.36R [-1.32, +0.60] | no separation |
| vol_not_high | 67 / 42% / +0.05R | 20 / 35% / -0.27R | +0.32R [-0.69, +1.33] | no separation |
| vol_mid | 43 / 40% / -0.03R | 44 / 41% / -0.02R | -0.01R [-0.93, +0.92] | no separation |
| trend_with_pos | 48 / 38% / -0.12R | 39 / 44% / +0.10R | -0.22R [-1.15, +0.72] | no separation |
| trend_with_strong | 38 / 34% / -0.21R | 49 / 45% / +0.12R | -0.34R [-1.25, +0.57] | no separation |
| not_extended | 35 / 46% / +0.21R | 52 / 37% / -0.18R | +0.38R [-0.57, +1.34] | no separation |
| near_ema20 | 19 / 47% / +0.30R | 68 / 38% / -0.11R | +0.41R [-0.77, +1.60] | no separation |
| htf_with | 51 / 37% / -0.13R | 36 / 44% / +0.12R | -0.25R [-1.20, +0.70] | no separation |
| htf_not_against | 51 / 37% / -0.13R | 36 / 44% / +0.12R | -0.25R [-1.20, +0.70] | no separation |
| london_ny_hours | 68 / 40% / -0.03R | 19 / 42% / -0.01R | -0.02R [-1.07, +1.04] | no separation |
| not_friday | 75 / 43% / +0.08R | 12 / 25% / -0.67R | +0.74R [-0.27, +1.76] | no separation |
| not_monday | 71 / 39% / -0.03R | 16 / 44% / +0.02R | -0.05R [-1.25, +1.15] | no separation |

## asia_breakout: 59 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 34 / 29% / -0.29R | 25 / 56% / +0.53R | -0.82R [-2.01, +0.37] | no separation |
| vol_not_high | 46 / 43% / +0.12R | 13 / 31% / -0.19R | +0.32R [-1.08, +1.71] | no separation |
| vol_mid | 28 / 39% / +0.03R | 31 / 42% / +0.08R | -0.05R [-1.26, +1.15] | no separation |
| trend_with_pos | 24 / 33% / -0.13R | 35 / 46% / +0.18R | -0.31R [-1.52, +0.91] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 44 / 45% / +0.19R | -0.52R [-1.85, +0.80] | no separation |
| not_extended | 20 / 50% / +0.37R | 39 / 36% / -0.11R | +0.48R [-0.80, +1.77] | no separation |
| near_ema20 | 8 / 62% / +0.75R | 51 / 37% / -0.05R | +0.81R [-0.99, +2.60] | no separation |
| htf_with | 27 / 33% / -0.14R | 32 / 47% / +0.22R | -0.36R [-1.55, +0.84] | no separation |
| htf_not_against | 27 / 33% / -0.14R | 32 / 47% / +0.22R | -0.36R [-1.55, +0.84] | no separation |
| london_ny_hours | 53 / 38% / -0.04R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 53 / 43% / +0.14R | 6 / 17% / -0.73R | n/a | too few |
| not_monday | 47 / 43% / +0.12R | 12 / 33% / -0.22R | +0.34R [-1.06, +1.74] | no separation |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
