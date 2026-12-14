# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 93 (36 won, 57 lost). Average win +1.60R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 29
- faded (was +1.0R or better, then lost): 15
- timed out: 2
- other: 11; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 58 / 33% / -0.25R | 35 / 49% / +0.24R | -0.49R [-1.42, +0.44] | no separation |
| vol_not_high | 71 / 41% / +0.02R | 22 / 32% / -0.35R | +0.36R [-0.58, +1.31] | no separation |
| vol_mid | 46 / 37% / -0.11R | 47 / 40% / -0.03R | -0.08R [-0.97, +0.81] | no separation |
| trend_with_pos | 50 / 38% / -0.10R | 43 / 40% / -0.03R | -0.08R [-0.97, +0.82] | no separation |
| trend_with_strong | 38 / 34% / -0.21R | 55 / 42% / +0.03R | -0.25R [-1.13, +0.63] | no separation |
| not_extended | 41 / 41% / +0.07R | 52 / 37% / -0.18R | +0.25R [-0.65, +1.16] | no separation |
| near_ema20 | 22 / 45% / +0.24R | 71 / 37% / -0.16R | +0.40R [-0.71, +1.50] | no separation |
| htf_with | 52 / 38% / -0.09R | 41 / 39% / -0.04R | -0.05R [-0.96, +0.85] | no separation |
| htf_not_against | 52 / 38% / -0.09R | 41 / 39% / -0.04R | -0.05R [-0.96, +0.85] | no separation |
| london_ny_hours | 74 / 38% / -0.08R | 19 / 42% / -0.01R | -0.07R [-1.11, +0.97] | no separation |
| not_friday | 77 / 43% / +0.08R | 16 / 19% / -0.80R | +0.88R [+0.04, +1.73] | HYPOTHESIS: trades that pass it do better |
| not_monday | 76 / 38% / -0.07R | 17 / 41% / -0.05R | -0.02R [-1.17, +1.13] | no separation |

## asia_breakout: 65 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 39 / 26% / -0.41R | 26 / 58% / +0.58R | -0.98R [-2.11, +0.14] | HYPOTHESIS: trades that pass it do WORSE |
| vol_not_high | 50 / 42% / +0.07R | 15 / 27% / -0.31R | +0.39R [-0.87, +1.65] | no separation |
| vol_mid | 31 / 35% / -0.10R | 34 / 41% / +0.06R | -0.16R [-1.29, +0.98] | no separation |
| trend_with_pos | 26 / 35% / -0.09R | 39 / 41% / +0.04R | -0.13R [-1.28, +1.02] | no separation |
| trend_with_strong | 15 / 27% / -0.34R | 50 / 42% / +0.08R | -0.42R [-1.71, +0.88] | no separation |
| not_extended | 26 / 42% / +0.13R | 39 / 36% / -0.11R | +0.24R [-0.93, +1.40] | no separation |
| near_ema20 | 11 / 55% / +0.50R | 54 / 35% / -0.12R | +0.62R [-0.94, +2.18] | no separation |
| htf_with | 28 / 36% / -0.07R | 37 / 41% / +0.03R | -0.10R [-1.24, +1.04] | no separation |
| htf_not_against | 28 / 36% / -0.07R | 37 / 41% / +0.03R | -0.10R [-1.24, +1.04] | no separation |
| london_ny_hours | 59 / 36% / -0.10R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 55 / 44% / +0.15R | 10 / 10% / -0.91R | +1.06R [-0.07, +2.20] | HYPOTHESIS: trades that pass it do better |
| not_monday | 52 / 40% / +0.05R | 13 / 31% / -0.29R | +0.34R [-0.98, +1.66] | no separation |


Correction: 24 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/24 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
