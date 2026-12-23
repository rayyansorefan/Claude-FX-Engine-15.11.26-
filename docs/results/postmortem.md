# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 126 (49 won, 77 lost). Average win +1.57R, average loss -1.09R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 39
- faded (was +1.0R or better, then lost): 19
- timed out: 5
- other: 14; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 77 / 36% / -0.14R | 49 / 43% / +0.08R | -0.22R [-1.04, +0.60] | no separation |
| vol_not_high | 99 / 40% / -0.00R | 27 / 33% / -0.24R | +0.23R [-0.62, +1.08] | no separation |
| vol_mid | 60 / 40% / -0.04R | 66 / 38% / -0.07R | +0.03R [-0.75, +0.81] | no separation |
| trend_with_pos | 74 / 39% / -0.05R | 52 / 38% / -0.06R | +0.01R [-0.79, +0.82] | no separation |
| trend_with_strong | 59 / 37% / -0.10R | 67 / 40% / -0.01R | -0.09R [-0.86, +0.69] | no separation |
| not_extended | 63 / 38% / -0.03R | 63 / 40% / -0.08R | +0.05R [-0.73, +0.83] | no separation |
| near_ema20 | 36 / 36% / -0.00R | 90 / 40% / -0.08R | +0.07R [-0.81, +0.95] | no separation |
| htf_with | 76 / 41% / -0.01R | 50 / 36% / -0.13R | +0.12R [-0.69, +0.93] | no separation |
| htf_not_against | 76 / 41% / -0.01R | 50 / 36% / -0.13R | +0.12R [-0.69, +0.93] | no separation |
| london_ny_hours | 103 / 38% / -0.08R | 23 / 43% / +0.07R | -0.16R [-1.11, +0.80] | no separation |
| not_friday | 106 / 42% / +0.05R | 20 / 20% / -0.61R | +0.66R [-0.19, +1.51] | no separation |
| not_monday | 105 / 36% / -0.10R | 21 / 52% / +0.15R | -0.25R [-1.28, +0.78] | no separation |

## asia_breakout: 79 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 44 / 27% / -0.36R | 35 / 54% / +0.47R | -0.82R [-1.88, +0.23] | no separation |
| vol_not_high | 64 / 42% / +0.08R | 15 / 27% / -0.31R | +0.39R [-0.87, +1.66] | no separation |
| vol_mid | 36 / 36% / -0.08R | 43 / 42% / +0.08R | -0.16R [-1.23, +0.92] | no separation |
| trend_with_pos | 33 / 39% / +0.05R | 46 / 39% / -0.02R | +0.06R [-1.02, +1.15] | no separation |
| trend_with_strong | 20 / 35% / -0.08R | 59 / 41% / +0.04R | -0.12R [-1.36, +1.12] | no separation |
| not_extended | 34 / 41% / +0.09R | 45 / 38% / -0.05R | +0.14R [-0.95, +1.23] | no separation |
| near_ema20 | 13 / 54% / +0.48R | 66 / 36% / -0.09R | +0.57R [-0.92, +2.06] | no separation |
| htf_with | 35 / 40% / +0.06R | 44 / 39% / -0.03R | +0.09R [-0.99, +1.17] | no separation |
| htf_not_against | 35 / 40% / +0.06R | 44 / 39% / -0.03R | +0.09R [-0.99, +1.17] | no separation |
| london_ny_hours | 73 / 37% / -0.06R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 68 / 43% / +0.12R | 11 / 18% / -0.66R | +0.77R [-0.57, +2.12] | no separation |
| not_monday | 65 / 40% / +0.04R | 14 / 36% / -0.13R | +0.17R [-1.18, +1.52] | no separation |

## trend_pullback: 26 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 17 / 35% / -0.07R | 9 / 0% / -1.14R | +1.08R [+0.08, +2.08] | HYPOTHESIS: trades that pass it do better |
| vol_not_high | 21 / 29% / -0.34R | 5 / 0% / -0.88R | n/a | too few |
| vol_mid | 14 / 36% / -0.14R | 12 / 8% / -0.79R | +0.64R [-0.74, +2.03] | no separation |
| trend_with_pos | 23 / 26% / -0.35R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 22 / 27% / -0.31R | 4 / 0% / -1.13R | n/a | too few |
| not_extended | 22 / 23% / -0.39R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 20 / 20% / -0.41R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 21 / 29% / -0.27R | 5 / 0% / -1.15R | n/a | too few |
| htf_not_against | 21 / 29% / -0.27R | 5 / 0% / -1.15R | n/a | too few |
| london_ny_hours | 22 / 23% / -0.46R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 20 / 30% / -0.29R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 21 / 10% / -0.73R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
