# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 111 (45 won, 66 lost). Average win +1.58R, average loss -1.13R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 35
- faded (was +1.0R or better, then lost): 17
- timed out: 2
- other: 12; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 67 / 37% / -0.15R | 44 / 45% / +0.16R | -0.31R [-1.19, +0.56] | no separation |
| vol_not_high | 88 / 43% / +0.06R | 23 / 30% / -0.38R | +0.44R [-0.48, +1.37] | no separation |
| vol_mid | 54 / 43% / +0.01R | 57 / 39% / -0.07R | +0.08R [-0.77, +0.92] | no separation |
| trend_with_pos | 65 / 42% / -0.03R | 46 / 39% / -0.03R | +0.00R [-0.87, +0.87] | no separation |
| trend_with_strong | 52 / 38% / -0.12R | 59 / 42% / +0.05R | -0.18R [-1.02, +0.66] | no separation |
| not_extended | 52 / 42% / +0.06R | 59 / 39% / -0.11R | +0.17R [-0.67, +1.02] | no separation |
| near_ema20 | 28 / 39% / +0.05R | 83 / 41% / -0.06R | +0.11R [-0.91, +1.12] | no separation |
| htf_with | 67 / 40% / -0.06R | 44 / 41% / +0.02R | -0.08R [-0.96, +0.80] | no separation |
| htf_not_against | 67 / 40% / -0.06R | 44 / 41% / +0.02R | -0.08R [-0.96, +0.80] | no separation |
| london_ny_hours | 90 / 40% / -0.04R | 21 / 43% / +0.03R | -0.08R [-1.11, +0.96] | no separation |
| not_friday | 95 / 44% / +0.10R | 16 / 19% / -0.80R | +0.90R [+0.05, +1.74] | HYPOTHESIS: trades that pass it do better |
| not_monday | 91 / 38% / -0.06R | 20 / 50% / +0.11R | -0.17R [-1.25, +0.91] | no separation |

## asia_breakout: 72 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 40 / 28% / -0.36R | 32 / 56% / +0.54R | -0.89R [-1.99, +0.21] | no separation |
| vol_not_high | 57 / 44% / +0.13R | 15 / 27% / -0.31R | +0.45R [-0.84, +1.73] | no separation |
| vol_mid | 32 / 38% / -0.04R | 40 / 42% / +0.11R | -0.15R [-1.28, +0.99] | no separation |
| trend_with_pos | 31 / 39% / +0.02R | 41 / 41% / +0.05R | -0.03R [-1.17, +1.11] | no separation |
| trend_with_strong | 19 / 32% / -0.19R | 53 / 43% / +0.12R | -0.31R [-1.57, +0.95] | no separation |
| not_extended | 29 / 45% / +0.20R | 43 / 37% / -0.07R | +0.27R [-0.89, +1.42] | no separation |
| near_ema20 | 11 / 55% / +0.50R | 61 / 38% / -0.04R | +0.54R [-1.06, +2.15] | no separation |
| htf_with | 32 / 38% / -0.02R | 40 / 42% / +0.09R | -0.10R [-1.24, +1.03] | no separation |
| htf_not_against | 32 / 38% / -0.02R | 40 / 42% / +0.09R | -0.10R [-1.24, +1.03] | no separation |
| london_ny_hours | 66 / 38% / -0.03R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 62 / 45% / +0.20R | 10 / 10% / -0.91R | +1.11R [-0.05, +2.27] | HYPOTHESIS: trades that pass it do better |
| not_monday | 58 / 41% / +0.08R | 14 / 36% / -0.13R | +0.21R [-1.15, +1.58] | no separation |

## trend_pullback: 21 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 14 / 43% / +0.01R | 7 / 0% / -1.14R | n/a | too few |
| vol_not_high | 17 / 35% / -0.20R | 4 / 0% / -1.10R | n/a | too few |
| vol_mid | 12 / 42% / -0.06R | 9 / 11% / -0.79R | +0.73R [-0.93, +2.39] | no separation |
| trend_with_pos | 18 / 33% / -0.25R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 18 / 33% / -0.25R | 3 / 0% / -1.11R | n/a | too few |
| not_extended | 17 / 29% / -0.30R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 15 / 27% / -0.31R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 18 / 33% / -0.25R | 3 / 0% / -1.11R | n/a | too few |
| htf_not_against | 18 / 33% / -0.25R | 3 / 0% / -1.11R | n/a | too few |
| london_ny_hours | 17 / 29% / -0.38R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 17 / 35% / -0.21R | 4 / 0% / -1.08R | n/a | too few |
| not_monday | 16 / 12% / -0.73R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
