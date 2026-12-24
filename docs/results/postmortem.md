# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 131 (49 won, 82 lost). Average win +1.57R, average loss -1.10R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 41
- faded (was +1.0R or better, then lost): 20
- timed out: 5
- other: 16; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 78 / 36% / -0.15R | 53 / 40% / -0.02R | -0.14R [-0.93, +0.66] | no separation |
| vol_not_high | 104 / 38% / -0.06R | 27 / 33% / -0.24R | +0.18R [-0.67, +1.02] | no separation |
| vol_mid | 60 / 40% / -0.04R | 71 / 35% / -0.15R | +0.11R [-0.65, +0.87] | no separation |
| trend_with_pos | 77 / 38% / -0.09R | 54 / 37% / -0.11R | +0.02R [-0.77, +0.80] | no separation |
| trend_with_strong | 62 / 35% / -0.15R | 69 / 39% / -0.05R | -0.10R [-0.85, +0.66] | no separation |
| not_extended | 67 / 36% / -0.10R | 64 / 39% / -0.10R | -0.00R [-0.76, +0.76] | no separation |
| near_ema20 | 39 / 33% / -0.09R | 92 / 39% / -0.10R | +0.00R [-0.84, +0.85] | no separation |
| htf_with | 79 / 39% / -0.05R | 52 / 35% / -0.17R | +0.12R [-0.67, +0.91] | no separation |
| htf_not_against | 79 / 39% / -0.05R | 52 / 35% / -0.17R | +0.12R [-0.67, +0.91] | no separation |
| london_ny_hours | 107 / 36% / -0.12R | 24 / 42% / +0.03R | -0.15R [-1.08, +0.78] | no separation |
| not_friday | 111 / 41% / -0.00R | 20 / 20% / -0.61R | +0.60R [-0.24, +1.44] | no separation |
| not_monday | 110 / 35% / -0.14R | 21 / 52% / +0.15R | -0.30R [-1.32, +0.72] | no separation |

## asia_breakout: 81 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 44 / 27% / -0.36R | 37 / 51% / +0.37R | -0.73R [-1.77, +0.31] | no separation |
| vol_not_high | 66 / 41% / +0.04R | 15 / 27% / -0.31R | +0.35R [-0.91, +1.62] | no separation |
| vol_mid | 36 / 36% / -0.08R | 45 / 40% / +0.02R | -0.10R [-1.16, +0.97] | no separation |
| trend_with_pos | 33 / 39% / +0.05R | 48 / 38% / -0.07R | +0.12R [-0.96, +1.19] | no separation |
| trend_with_strong | 20 / 35% / -0.08R | 61 / 39% / -0.00R | -0.08R [-1.31, +1.15] | no separation |
| not_extended | 36 / 39% / +0.01R | 45 / 38% / -0.05R | +0.06R [-1.00, +1.13] | no separation |
| near_ema20 | 14 / 50% / +0.35R | 67 / 36% / -0.10R | +0.46R [-1.00, +1.91] | no separation |
| htf_with | 35 / 40% / +0.06R | 46 / 37% / -0.08R | +0.14R [-0.93, +1.21] | no separation |
| htf_not_against | 35 / 40% / +0.06R | 46 / 37% / -0.08R | +0.14R [-0.93, +1.21] | no separation |
| london_ny_hours | 75 / 36% / -0.09R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 70 / 41% / +0.08R | 11 / 18% / -0.66R | +0.73R [-0.61, +2.07] | no separation |
| not_monday | 67 / 39% / -0.00R | 14 / 36% / -0.13R | +0.13R [-1.21, +1.48] | no separation |

## trend_pullback: 28 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 17 / 35% / -0.07R | 11 / 0% / -1.14R | +1.07R [+0.08, +2.07] | HYPOTHESIS: trades that pass it do better |
| vol_not_high | 23 / 26% / -0.40R | 5 / 0% / -0.88R | n/a | too few |
| vol_mid | 14 / 36% / -0.14R | 14 / 7% / -0.83R | +0.69R [-0.62, +2.00] | no separation |
| trend_with_pos | 25 / 24% / -0.42R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 24 / 25% / -0.38R | 4 / 0% / -1.13R | n/a | too few |
| not_extended | 24 / 21% / -0.45R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 22 / 18% / -0.47R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 23 / 26% / -0.34R | 5 / 0% / -1.15R | n/a | too few |
| htf_not_against | 23 / 26% / -0.34R | 5 / 0% / -1.15R | n/a | too few |
| london_ny_hours | 24 / 21% / -0.51R | 4 / 25% / -0.34R | n/a | too few |
| not_friday | 22 / 27% / -0.37R | 6 / 0% / -0.93R | n/a | too few |
| not_monday | 23 / 9% / -0.76R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
