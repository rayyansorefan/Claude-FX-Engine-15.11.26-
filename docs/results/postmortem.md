# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 104 (43 won, 61 lost). Average win +1.59R, average loss -1.13R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 31
- faded (was +1.0R or better, then lost): 16
- timed out: 2
- other: 12; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 64 / 38% / -0.14R | 40 / 48% / +0.21R | -0.36R [-1.27, +0.56] | no separation |
| vol_not_high | 82 / 44% / +0.09R | 22 / 32% / -0.35R | +0.43R [-0.53, +1.39] | no separation |
| vol_mid | 52 / 42% / +0.01R | 52 / 40% / -0.02R | +0.03R [-0.84, +0.91] | no separation |
| trend_with_pos | 61 / 43% / +0.01R | 43 / 40% / -0.03R | +0.04R [-0.87, +0.94] | no separation |
| trend_with_strong | 48 / 40% / -0.08R | 56 / 43% / +0.06R | -0.15R [-1.02, +0.73] | no separation |
| not_extended | 46 / 43% / +0.11R | 58 / 40% / -0.09R | +0.20R [-0.69, +1.10] | no separation |
| near_ema20 | 25 / 44% / +0.19R | 79 / 41% / -0.07R | +0.26R [-0.82, +1.34] | no separation |
| htf_with | 62 / 42% / -0.01R | 42 / 40% / +0.00R | -0.01R [-0.92, +0.89] | no separation |
| htf_not_against | 62 / 42% / -0.01R | 42 / 40% / +0.00R | -0.01R [-0.92, +0.89] | no separation |
| london_ny_hours | 84 / 40% / -0.03R | 20 / 45% / +0.09R | -0.11R [-1.19, +0.96] | no separation |
| not_friday | 88 / 45% / +0.14R | 16 / 19% / -0.80R | +0.94R [+0.08, +1.80] | HYPOTHESIS: trades that pass it do better |
| not_monday | 84 / 39% / -0.03R | 20 / 50% / +0.11R | -0.14R [-1.23, +0.95] | no separation |

## asia_breakout: 70 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 40 / 28% / -0.36R | 30 / 57% / +0.55R | -0.90R [-2.02, +0.22] | no separation |
| vol_not_high | 55 / 44% / +0.13R | 15 / 27% / -0.31R | +0.44R [-0.86, +1.73] | no separation |
| vol_mid | 32 / 38% / -0.04R | 38 / 42% / +0.09R | -0.13R [-1.28, +1.02] | no separation |
| trend_with_pos | 31 / 39% / +0.02R | 39 / 41% / +0.04R | -0.01R [-1.16, +1.14] | no separation |
| trend_with_strong | 19 / 32% / -0.19R | 51 / 43% / +0.11R | -0.30R [-1.57, +0.96] | no separation |
| not_extended | 27 / 44% / +0.19R | 43 / 37% / -0.07R | +0.25R [-0.93, +1.43] | no separation |
| near_ema20 | 11 / 55% / +0.50R | 59 / 37% / -0.06R | +0.56R [-1.05, +2.17] | no separation |
| htf_with | 32 / 38% / -0.02R | 38 / 42% / +0.07R | -0.09R [-1.23, +1.06] | no separation |
| htf_not_against | 32 / 38% / -0.02R | 38 / 42% / +0.07R | -0.09R [-1.23, +1.06] | no separation |
| london_ny_hours | 64 / 38% / -0.05R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 60 / 45% / +0.19R | 10 / 10% / -0.91R | +1.10R [-0.06, +2.27] | HYPOTHESIS: trades that pass it do better |
| not_monday | 56 / 41% / +0.07R | 14 / 36% / -0.13R | +0.20R [-1.17, +1.58] | no separation |

## trend_pullback: 19 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 14 / 43% / +0.01R | 5 / 0% / -1.14R | n/a | too few |
| vol_not_high | 15 / 40% / -0.08R | 4 / 0% / -1.10R | n/a | too few |
| vol_mid | 12 / 42% / -0.06R | 7 / 14% / -0.69R | n/a | too few |
| trend_with_pos | 16 / 38% / -0.14R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 16 / 38% / -0.14R | 3 / 0% / -1.11R | n/a | too few |
| not_extended | 15 / 33% / -0.18R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 13 / 31% / -0.18R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 16 / 38% / -0.14R | 3 / 0% / -1.11R | n/a | too few |
| htf_not_against | 16 / 38% / -0.14R | 3 / 0% / -1.11R | n/a | too few |
| london_ny_hours | 15 / 33% / -0.28R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 15 / 40% / -0.08R | 4 / 0% / -1.08R | n/a | too few |
| not_monday | 14 / 14% / -0.67R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
