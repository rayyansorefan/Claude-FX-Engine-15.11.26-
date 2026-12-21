# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 115 (46 won, 69 lost). Average win +1.59R, average loss -1.10R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 36
- faded (was +1.0R or better, then lost): 17
- timed out: 4
- other: 12; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 71 / 37% / -0.14R | 44 / 45% / +0.16R | -0.30R [-1.17, +0.57] | no separation |
| vol_not_high | 90 / 43% / +0.07R | 25 / 28% / -0.35R | +0.42R [-0.45, +1.29] | no separation |
| vol_mid | 56 / 43% / +0.02R | 59 / 37% / -0.06R | +0.09R [-0.74, +0.91] | no separation |
| trend_with_pos | 69 / 41% / -0.02R | 46 / 39% / -0.03R | +0.01R [-0.84, +0.87] | no separation |
| trend_with_strong | 56 / 38% / -0.10R | 59 / 42% / +0.05R | -0.16R [-0.98, +0.66] | no separation |
| not_extended | 55 / 42% / +0.07R | 60 / 38% / -0.11R | +0.18R [-0.64, +1.01] | no separation |
| near_ema20 | 31 / 39% / +0.07R | 84 / 40% / -0.06R | +0.12R [-0.84, +1.09] | no separation |
| htf_with | 70 / 40% / -0.03R | 45 / 40% / -0.01R | -0.03R [-0.89, +0.84] | no separation |
| htf_not_against | 70 / 40% / -0.03R | 45 / 40% / -0.01R | -0.03R [-0.89, +0.84] | no separation |
| london_ny_hours | 93 / 40% / -0.03R | 22 / 41% / +0.03R | -0.06R [-1.06, +0.93] | no separation |
| not_friday | 95 / 44% / +0.10R | 20 / 20% / -0.61R | +0.71R [-0.16, +1.57] | no separation |
| not_monday | 95 / 38% / -0.05R | 20 / 50% / +0.11R | -0.16R [-1.23, +0.91] | no separation |

## asia_breakout: 73 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 41 / 29% / -0.30R | 32 / 56% / +0.54R | -0.84R [-1.94, +0.27] | no separation |
| vol_not_high | 58 / 45% / +0.17R | 15 / 27% / -0.31R | +0.48R [-0.81, +1.76] | no separation |
| vol_mid | 33 / 39% / +0.02R | 40 / 42% / +0.11R | -0.09R [-1.22, +1.04] | no separation |
| trend_with_pos | 32 / 41% / +0.08R | 41 / 41% / +0.05R | +0.03R [-1.10, +1.16] | no separation |
| trend_with_strong | 20 / 35% / -0.08R | 53 / 43% / +0.12R | -0.21R [-1.47, +1.05] | no separation |
| not_extended | 30 / 47% / +0.26R | 43 / 37% / -0.07R | +0.32R [-0.82, +1.47] | no separation |
| near_ema20 | 12 / 58% / +0.62R | 61 / 38% / -0.04R | +0.66R [-0.87, +2.20] | no separation |
| htf_with | 33 / 39% / +0.04R | 40 / 42% / +0.09R | -0.05R [-1.17, +1.08] | no separation |
| htf_not_against | 33 / 39% / +0.04R | 40 / 42% / +0.09R | -0.05R [-1.17, +1.08] | no separation |
| london_ny_hours | 67 / 39% / -0.00R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 62 / 45% / +0.20R | 11 / 18% / -0.66R | +0.85R [-0.51, +2.21] | no separation |
| not_monday | 59 / 42% / +0.11R | 14 / 36% / -0.13R | +0.25R [-1.12, +1.61] | no separation |

## trend_pullback: 23 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 16 / 38% / -0.07R | 7 / 0% / -1.14R | n/a | too few |
| vol_not_high | 18 / 33% / -0.26R | 5 / 0% / -0.88R | n/a | too few |
| vol_mid | 13 / 38% / -0.15R | 10 / 10% / -0.71R | +0.56R [-1.00, +2.11] | no separation |
| trend_with_pos | 20 / 30% / -0.29R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 20 / 30% / -0.29R | 3 / 0% / -1.11R | n/a | too few |
| not_extended | 19 / 26% / -0.33R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 17 / 24% / -0.34R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 19 / 32% / -0.24R | 4 / 0% / -1.14R | n/a | too few |
| htf_not_against | 19 / 32% / -0.24R | 4 / 0% / -1.14R | n/a | too few |
| london_ny_hours | 19 / 26% / -0.41R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 17 / 35% / -0.21R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 18 / 11% / -0.72R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
