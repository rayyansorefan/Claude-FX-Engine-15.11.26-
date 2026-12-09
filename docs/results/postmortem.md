# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 83 (32 won, 51 lost). Average win +1.57R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 28
- faded (was +1.0R or better, then lost): 12
- timed out: 2
- other: 9; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 49 / 33% / -0.28R | 34 / 47% / +0.20R | -0.47R [-1.43, +0.49] | no separation |
| vol_not_high | 64 / 39% / -0.04R | 19 / 37% / -0.23R | +0.19R [-0.85, +1.22] | no separation |
| vol_mid | 42 / 38% / -0.08R | 41 / 39% / -0.09R | +0.01R [-0.92, +0.94] | no separation |
| trend_with_pos | 45 / 36% / -0.19R | 38 / 42% / +0.05R | -0.24R [-1.18, +0.70] | no separation |
| trend_with_strong | 37 / 32% / -0.27R | 46 / 43% / +0.07R | -0.34R [-1.26, +0.57] | no separation |
| not_extended | 32 / 41% / +0.04R | 51 / 37% / -0.16R | +0.20R [-0.77, +1.18] | no separation |
| near_ema20 | 17 / 41% / +0.10R | 66 / 38% / -0.13R | +0.23R [-0.99, +1.46] | no separation |
| htf_with | 47 / 34% / -0.24R | 36 / 44% / +0.12R | -0.36R [-1.31, +0.59] | no separation |
| htf_not_against | 47 / 34% / -0.24R | 36 / 44% / +0.12R | -0.36R [-1.31, +0.59] | no separation |
| london_ny_hours | 64 / 38% / -0.10R | 19 / 42% / -0.01R | -0.09R [-1.15, +0.97] | no separation |
| not_friday | 71 / 41% / +0.02R | 12 / 25% / -0.67R | +0.68R [-0.34, +1.70] | no separation |
| not_monday | 67 / 37% / -0.11R | 16 / 44% / +0.02R | -0.13R [-1.33, +1.08] | no separation |

## asia_breakout: 56 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 31 / 26% / -0.41R | 25 / 56% / +0.53R | -0.94R [-2.13, +0.25] | no separation |
| vol_not_high | 44 / 41% / +0.04R | 12 / 33% / -0.12R | +0.16R [-1.31, +1.62] | no separation |
| vol_mid | 27 / 37% / -0.04R | 29 / 41% / +0.06R | -0.10R [-1.33, +1.13] | no separation |
| trend_with_pos | 22 / 32% / -0.18R | 34 / 44% / +0.13R | -0.30R [-1.54, +0.94] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 41 / 44% / +0.13R | -0.47R [-1.80, +0.86] | no separation |
| not_extended | 18 / 44% / +0.20R | 38 / 37% / -0.08R | +0.28R [-1.05, +1.62] | no separation |
| near_ema20 | 7 / 57% / +0.58R | 49 / 37% / -0.07R | n/a | too few |
| htf_with | 24 / 29% / -0.27R | 32 / 47% / +0.22R | -0.49R [-1.70, +0.72] | no separation |
| htf_not_against | 24 / 29% / -0.27R | 32 / 47% / +0.22R | -0.49R [-1.70, +0.72] | no separation |
| london_ny_hours | 50 / 36% / -0.10R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 50 / 42% / +0.10R | 6 / 17% / -0.73R | n/a | too few |
| not_monday | 44 / 41% / +0.07R | 12 / 33% / -0.22R | +0.29R [-1.13, +1.70] | no separation |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
