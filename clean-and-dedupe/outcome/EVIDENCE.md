# Evidence: clean-and-dedupe

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check clean-and-dedupe`.

## Checks

```yaml
checks:
  - name: dedupe-fixture
    run: "mkdir -p out && python3 code/clean.py outcome/fixtures/m.csv out/clean.csv --key email && cat out/clean.csv"
    expect_regex: "in 3 out 2 dropped 1[\\s\\S]*Ali Khan,ali@example.com,03001112222"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |

## Inputs (fixtures)

- `outcome/fixtures/m.csv`

