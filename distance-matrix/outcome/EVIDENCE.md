# Evidence: distance-matrix

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check distance-matrix`.

## Checks

```yaml
checks:
  - name: distances-fixture
    run: "python3 code/distances.py outcome/fixtures/p.csv"
    expect_regex: "Lahore nearest Islamabad 2[67]\\d\\.\\d km[\\s\\S]*Lahore-Karachi 10[23]\\d\\.\\d km"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:15 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:15 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:15 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:13:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:58:32 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:58:32 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:58:32 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:10:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T18:10:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T18:10:11 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.29 |

## Inputs (fixtures)

- `outcome/fixtures/p.csv`

