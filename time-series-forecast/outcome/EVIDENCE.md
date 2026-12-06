# Evidence: time-series-forecast

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check time-series-forecast`.

## Checks

```yaml
checks:
  - name: forecast-fixture
    run: "python3 code/forecast.py outcome/fixtures/y.csv"
    expect_regex: "mae naive 1\\.667\\nmae moving_average 1\\.333\\nmae ses 1\\.\\d+\\nbest moving_average forecast 14\\.00, 14\\.00, 14\\.00"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:11:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |

## Inputs (fixtures)

- `outcome/fixtures/y.csv`

