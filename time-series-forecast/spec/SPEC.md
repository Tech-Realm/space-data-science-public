# Forecast the next periods of a series with moving average and simple exponential smoothing baselines, scored by MAE

## Goal

Forecast the next periods of a series with moving average and simple exponential smoothing baselines, scored by MAE.

## Steps

1. Put the series in period order.
2. Run forecast.py; it scores each baseline on the last --holdout points.
3. Use the best baseline, or beat it with a fancier model before trusting that model.

## Edge cases

- Strong seasonality: use a seasonal naive baseline (same period last cycle).
- Short series (< 2x holdout) give unreliable scores.

## Don'ts

- Don't report a forecast without its holdout error.

## Routes (free first)

1. `python-stdlib`: `code/forecast.py` (no install).
