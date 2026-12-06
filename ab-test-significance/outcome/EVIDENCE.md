# Evidence: ab-test-significance

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check ab-test-significance`.

## Checks

```yaml
checks:
  - name: ab-significant
    run: "python3 code/abtest.py --na 1000 --ca 100 --nb 1000 --cb 130"
    expect_regex: "lift \\+30\\.0%\\nz 2\\.\\d+ p 0\\.0[34]\\d\\d[\\s\\S]*significant yes"
  - name: ab-not-significant
    run: "python3 code/abtest.py --na 200 --ca 20 --nb 200 --cb 24"
    expect_regex: "significant no"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T10:11:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.52 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:56:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:08:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |

