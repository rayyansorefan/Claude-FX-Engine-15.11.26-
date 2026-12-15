# Live post-mortem (written by code; nothing here changes a trade)

Finished live trades: 100 (41 won, 59 lost). Average win +1.57R, average loss -1.12R.

## What the losses have in common
- wrong from the start (never more than +0.4R ahead): 31
- faded (was +1.0R or better, then lost): 15
- timed out: 2
- other: 11; path unknown: 0

## Conditions compared, all strategies pooled

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 63 / 37% / -0.17R | 37 / 49% / +0.24R | -0.42R [-1.36, +0.52] | no separation |
| vol_not_high | 78 / 44% / +0.07R | 22 / 32% / -0.35R | +0.42R [-0.55, +1.38] | no separation |
| vol_mid | 51 / 41% / -0.02R | 49 / 41% / -0.01R | -0.01R [-0.90, +0.88] | no separation |
| trend_with_pos | 57 / 42% / -0.01R | 43 / 40% / -0.03R | +0.01R [-0.90, +0.92] | no separation |
| trend_with_strong | 44 / 39% / -0.12R | 56 / 43% / +0.06R | -0.19R [-1.07, +0.70] | no separation |
| not_extended | 45 / 42% / +0.07R | 55 / 40% / -0.09R | +0.16R [-0.74, +1.06] | no separation |
| near_ema20 | 24 / 42% / +0.12R | 76 / 41% / -0.06R | +0.18R [-0.91, +1.28] | no separation |
| htf_with | 58 / 41% / -0.04R | 42 / 40% / +0.00R | -0.04R [-0.96, +0.87] | no separation |
| htf_not_against | 58 / 41% / -0.04R | 42 / 40% / +0.00R | -0.04R [-0.96, +0.87] | no separation |
| london_ny_hours | 81 / 41% / -0.02R | 19 / 42% / -0.01R | -0.01R [-1.08, +1.06] | no separation |
| not_friday | 84 / 45% / +0.13R | 16 / 19% / -0.80R | +0.93R [+0.07, +1.79] | HYPOTHESIS: trades that pass it do better |
| not_monday | 80 / 39% / -0.05R | 20 / 50% / +0.11R | -0.16R [-1.25, +0.93] | no separation |

## asia_breakout: 67 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 40 / 28% / -0.36R | 27 / 59% / +0.62R | -0.98R [-2.13, +0.17] | HYPOTHESIS: trades that pass it do WORSE |
| vol_not_high | 52 / 44% / +0.14R | 15 / 27% / -0.31R | +0.45R [-0.85, +1.76] | no separation |
| vol_mid | 32 / 38% / -0.04R | 35 / 43% / +0.11R | -0.15R [-1.32, +1.02] | no separation |
| trend_with_pos | 28 / 39% / +0.04R | 39 / 41% / +0.04R | +0.01R [-1.18, +1.19] | no separation |
| trend_with_strong | 16 / 31% / -0.20R | 51 / 43% / +0.11R | -0.31R [-1.66, +1.04] | no separation |
| not_extended | 27 / 44% / +0.19R | 40 / 38% / -0.06R | +0.25R [-0.95, +1.44] | no separation |
| near_ema20 | 11 / 55% / +0.50R | 56 / 38% / -0.05R | +0.55R [-1.06, +2.17] | no separation |
| htf_with | 29 / 38% / -0.00R | 38 / 42% / +0.07R | -0.08R [-1.25, +1.10] | no separation |
| htf_not_against | 29 / 38% / -0.00R | 38 / 42% / +0.07R | -0.08R [-1.25, +1.10] | no separation |
| london_ny_hours | 61 / 38% / -0.04R | 6 / 67% / +0.87R | n/a | too few |
| not_friday | 57 / 46% / +0.21R | 10 / 10% / -0.91R | +1.12R [-0.05, +2.30] | HYPOTHESIS: trades that pass it do better |
| not_monday | 53 / 42% / +0.08R | 14 / 36% / -0.13R | +0.22R [-1.16, +1.60] | no separation |

## trend_pullback: 18 trades

| condition | pass: n / win / mean | fail: n / win / mean | difference (range) | verdict |
|---|---|---|---|---|
| vol_not_low | 13 / 38% / -0.14R | 5 / 0% / -1.14R | n/a | too few |
| vol_not_high | 14 / 36% / -0.22R | 4 / 0% / -1.10R | n/a | too few |
| vol_mid | 11 / 36% / -0.25R | 7 / 14% / -0.69R | n/a | too few |
| trend_with_pos | 15 / 33% / -0.28R | 3 / 0% / -1.11R | n/a | too few |
| trend_with_strong | 15 / 33% / -0.28R | 3 / 0% / -1.11R | n/a | too few |
| not_extended | 14 / 29% / -0.33R | 4 / 25% / -0.71R | n/a | too few |
| near_ema20 | 12 / 25% / -0.35R | 6 / 33% / -0.54R | n/a | too few |
| htf_with | 15 / 33% / -0.28R | 3 / 0% / -1.11R | n/a | too few |
| htf_not_against | 15 / 33% / -0.28R | 3 / 0% / -1.11R | n/a | too few |
| london_ny_hours | 15 / 33% / -0.28R | 3 / 0% / -1.11R | n/a | too few |
| not_friday | 14 / 36% / -0.23R | 4 / 0% / -1.08R | n/a | too few |
| not_monday | 13 / 8% / -0.87R | 5 / 80% / +0.77R | n/a | too few |


Correction: 36 comparisons were made in this report. SUPPORTED = 30+ trades on each side and p <= 0.05/36 (Bonferroni, so the chance of ANY false finding in the whole report is at most 5%). HYPOTHESIS = 8+ trades each side and Benjamini-Hochberg false-discovery rate 10%: shown for interest only, never acted on. The range shown is Bonferroni-corrected. Even a SUPPORTED condition is only a candidate: it must also pass the offline validation on unseen history before it can become an entry filter.
