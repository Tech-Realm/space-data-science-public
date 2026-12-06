# Decide if an A/B test result is significant with a two-proportion z-test and a confidence interval

## Goal

Decide if an A/B test result is significant with a two-proportion z-test and a confidence interval.

## Steps

1. Fix the sample size and the metric before the test starts.
2. When the test ends, run abtest.py with the counts.
3. Report lift with its CI, not just 'significant'.

## Edge cases

- Peeking repeatedly inflates false positives; use a fixed horizon.
- Small counts (<10 conversions per arm) make the normal approximation poor.

## Don'ts

- Don't stop the test the moment p < 0.05.

## Routes (free first)

1. `python-stdlib`: `code/abtest.py` (no install).
