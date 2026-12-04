# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 67 (23 won, 44 lost). Average win +1.65R, average loss -1.14R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 25
- faded (was +1.0R or better, then lost): 10
- timed out: 1
- other: 8; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 39 / 28% / -0.35R | 28 / 43% / +0.06R | -0.41R [-1.46, +0.65] | no separation |
| vol_not_high | 50 / 34% / -0.17R | 17 / 35% / -0.21R | +0.04R [-1.11, +1.18] | no separation |
| vol_mid | 34 / 35% / -0.16R | 33 / 33% / -0.21R | +0.05R [-0.99, +1.09] | no separation |
| trend_with_pos | 36 / 28% / -0.39R | 31 / 42% / +0.07R | -0.46R [-1.50, +0.58] | no separation |
| trend_with_strong | 31 / 26% / -0.42R | 36 / 42% / +0.02R | -0.44R [-1.46, +0.57] | no separation |
| not_extended | 24 / 38% / -0.05R | 43 / 33% / -0.25R | +0.20R [-0.90, +1.30] | no separation |
| near_ema20 | 13 / 31% / -0.18R | 54 / 35% / -0.18R | -0.00R [-1.35, +1.34] | no separation |
| htf_with | 38 / 29% / -0.36R | 29 / 41% / +0.05R | -0.41R [-1.47, +0.65] | no separation |
| htf_not_against | 38 / 29% / -0.36R | 29 / 41% / +0.05R | -0.41R [-1.47, +0.65] | no separation |
| london_ny_hours | 50 / 30% / -0.26R | 17 / 47% / +0.06R | -0.32R [-1.49, +0.85] | no separation |
| not_friday | 56 / 38% / -0.07R | 11 / 18% / -0.76R | +0.70R [-0.38, +1.77] | no separation |
| not_monday | 58 / 34% / -0.19R | 9 / 33% / -0.12R | -0.07R [-1.72, +1.57] | no separation |

## asia_breakout: 46 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 27 / 26% / -0.37R | 19 / 53% / +0.43R | -0.80R [-2.16, +0.56] | no separation |
| vol_not_high | 35 / 37% / -0.05R | 11 / 36% / -0.02R | -0.03R [-1.61, +1.55] | no separation |
| vol_mid | 24 / 38% / -0.04R | 22 / 36% / -0.05R | +0.01R [-1.34, +1.37] | no separation |
| trend_with_pos | 19 / 26% / -0.35R | 27 / 44% / +0.17R | -0.52R [-1.85, +0.82] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 31 / 42% / +0.10R | -0.44R [-1.84, +0.96] | no separation |
| not_extended | 12 / 50% / +0.37R | 34 / 32% / -0.19R | +0.56R [-1.04, +2.15] | no separation |
| near_ema20 | 5 / 60% / +0.69R | 41 / 34% / -0.13R | n/a | too few |
| htf_with | 21 / 29% / -0.28R | 25 / 44% / +0.16R | -0.45R [-1.78, +0.89] | no separation |
| htf_not_against | 21 / 29% / -0.28R | 25 / 44% / +0.16R | -0.45R [-1.78, +0.89] | no separation |
| london_ny_hours | 40 / 32% / -0.18R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 40 / 40% / +0.06R | 6 / 17% / -0.73R | n/a | too few |
| not_monday | 39 / 38% / -0.00R | 7 / 29% / -0.27R | n/a | too few |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
