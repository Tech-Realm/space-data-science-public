# Fit a simple linear regression on two CSV columns and report slope, intercept and R-squared

## Goal

Fit a simple linear regression on two CSV columns and report slope, intercept and R-squared.

## Steps

1. Plot or eyeball the data first; check the relation looks linear.
2. Run regress.py.
3. Report slope with units and R^2; don't extrapolate far outside the data.

## Edge cases

- Outliers dominate OLS; check residuals.
- Constant x gives division by zero (no fit possible).

## Don'ts

- Don't read correlation as causation.

## Routes (free first)

1. `python-stdlib`: `code/regress.py` (no install).
2. `pandas` (free): same job in pandas for large files (pip install pandas)
