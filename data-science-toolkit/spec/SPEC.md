# data-science-toolkit

**Saves:** Looking for and vetting 7 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine data science jobs an agent otherwise rewrites each time.

This pack merges 7 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `ab-test-significance` | decide if an A/B test result is significant with a two-proportion z-test and a confidence interval | `tools/ab-test-significance/spec/SPEC.md` |
| `clean-and-dedupe` | clean a CSV: trim whitespace, normalise case and phone/email formats, and drop duplicate records | `tools/clean-and-dedupe/spec/SPEC.md` |
| `cohort-retention` | build a monthly cohort retention table from user activity events | `tools/cohort-retention/spec/SPEC.md` |
| `csv-profile` | profile a CSV: row count, types, missing values, distinct counts and min/mean/max per column | `tools/csv-profile/spec/SPEC.md` |
| `linear-regression-report` | fit a simple linear regression on two CSV columns and report slope, intercept and R-squared | `tools/linear-regression-report/spec/SPEC.md` |
| `pivot-summary` | summarise a CSV by one or two columns (sum, count, mean) into a markdown pivot table | `tools/pivot-summary/spec/SPEC.md` |
| `time-series-forecast` | forecast the next periods of a series with moving average and simple exponential smoothing baselines, scored by MAE | `tools/time-series-forecast/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
