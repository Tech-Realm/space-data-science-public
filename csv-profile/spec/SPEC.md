# Profile a CSV: row count, types, missing values, distinct counts and min/mean/max per column

## Goal

Profile a CSV: row count, types, missing values, distinct counts and min/mean/max per column.

## Steps

1. Run `python3 code/profile.py data.csv` before any analysis.
2. Note columns with high missing rates or unexpected types.
3. Decide cleaning rules (drop, impute, cast) and write them down.

## Edge cases

- Numbers with thousands separators or currency symbols read as text.
- Very large files: use the pandas route.

## Don'ts

- Don't impute before you know why values are missing.

## Routes (free first)

1. `python-stdlib`: `code/profile.py` (no install).
2. `pandas` (free): same job in pandas for large files (pip install pandas)
