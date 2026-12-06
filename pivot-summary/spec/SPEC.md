# Summarise a CSV by one or two columns (sum, count, mean) into a markdown pivot table

## Goal

Summarise a CSV by one or two columns (sum, count, mean) into a markdown pivot table.

## Steps

1. Choose the question (e.g. sales by region by month).
2. Run pivot.py with rows/cols/value/agg.
3. Paste the markdown into the report.

## Edge cases

- Missing combinations show as empty cells, not zero.
- Non-numeric values in the value column fail loudly.

## Don'ts

- Don't average averages; pivot from raw rows.

## Routes (free first)

1. `python-stdlib`: `code/pivot.py` (no install).
2. `pandas` (free): same job in pandas for large files (pip install pandas)
