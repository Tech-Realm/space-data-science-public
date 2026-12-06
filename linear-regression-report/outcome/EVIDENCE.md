# Evidence: linear-regression-report

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check linear-regression-report`.

## Checks

```yaml
checks:
  - name: exact-line
    run: "python3 code/regress.py outcome/fixtures/ad.csv --x ad_spend --y sales"
    expect_regex: "n 5 slope 2\\.0000 intercept 3\\.0000 r2 1\\.0000"
  - name: noisy
    run: "python3 code/regress.py outcome/fixtures/noisy.csv --x x --y y"
    expect_regex: "slope 1\\.9000 intercept 0\\.3000 r2 0\\.9"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T00:17:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T00:17:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T10:11:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |

## Inputs (fixtures)

- `outcome/fixtures/ad.csv`
- `outcome/fixtures/noisy.csv`

