# Evidence: cohort-retention

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check cohort-retention`.

## Checks

```yaml
checks:
  - name: cohort-fixture
    run: "python3 code/cohorts.py outcome/fixtures/e.csv"
    expect_regex: "\\| 2026-09 \\| 3 \\| 100% \\| 33% \\| 33% \\|\\n\\| 2026-10 \\| 2 \\| 100% \\| 50% \\|"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T10:11:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |

## Inputs (fixtures)

- `outcome/fixtures/e.csv`

