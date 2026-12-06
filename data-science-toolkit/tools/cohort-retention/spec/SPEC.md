# Build a monthly cohort retention table from user activity events

## Goal

Build a monthly cohort retention table from user activity events.

## Steps

1. Export one row per user activity (login, order) with a date.
2. Run cohorts.py.
3. Read down each column: is month-N retention improving for newer cohorts?

## Edge cases

- Users with activity before the export window look like new users.
- Use weekly cohorts for fast-moving products (change the bucketing).

## Don'ts

- Don't mix signup and activity definitions between periods.

## Routes (free first)

1. `python-stdlib`: `code/cohorts.py` (no install).
