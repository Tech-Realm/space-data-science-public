# Clean a CSV: trim whitespace, normalise case and phone/email formats, and drop duplicate records

## Goal

Clean a CSV: trim whitespace, normalise case and phone/email formats, and drop duplicate records.

## Steps

1. Profile the file first (csv-profile).
2. Pick the key columns that identify one real-world record.
3. Run clean.py and spot-check dropped rows.

## Edge cases

- Fuzzy duplicates (typos) need a similarity pass; this does exact-after-normalising.
- Title-casing breaks names like 'McDonald'.

## Don'ts

- Don't overwrite the source file; write a new one.

## Routes (free first)

1. `python-stdlib`: `code/clean.py` (no install).
2. `pandas` (free): same job in pandas for large files (pip install pandas)
