# Evidence: csv-profile

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check csv-profile`.

## Checks

```yaml
checks:
  - name: profile-fixture
    run: "python3 code/profile.py outcome/fixtures/d.csv"
    expect_regex: "rows 4\\nid numeric missing=0 distinct=4 min=1 mean=2\\.5 max=4\\ncity text missing=1 distinct=2\\nage numeric missing=1 distinct=3 min=25 mean=31\\.6667 max=40"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:56:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T18:08:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |

## Inputs (fixtures)

- `outcome/fixtures/d.csv`

