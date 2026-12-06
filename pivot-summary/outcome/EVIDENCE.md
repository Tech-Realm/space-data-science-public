# Evidence: pivot-summary

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check pivot-summary`.

## Checks

```yaml
checks:
  - name: pivot-fixture
    run: "python3 code/pivot.py outcome/fixtures/s.csv --rows region --cols month --value amount"
    expect_regex: "\\| region \\| Feb \\| Jan \\|\\n\\|---\\|---:\\|---:\\|\\n\\| North \\| 150 \\| 120 \\|\\n\\| South \\| 60 \\| 80 \\|"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |

## Inputs (fixtures)

- `outcome/fixtures/s.csv`

