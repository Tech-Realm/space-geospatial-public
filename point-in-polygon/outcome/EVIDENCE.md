# Evidence: point-in-polygon

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check point-in-polygon`.

## Checks

```yaml
checks:
  - name: pip-fixture
    run: "python3 code/pip.py outcome/fixtures/zones.geojson outcome/fixtures/pts.csv"
    expect_regex: "p1 ZoneA\\np2 ZoneB\\np3 OUTSIDE\\np4 OUTSIDE"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:13:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:58:34 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.38 |
| 2026-12-04T17:58:35 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T17:58:35 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:10:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.53 |
| 2026-12-04T18:10:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:10:12 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.22 |

## Inputs (fixtures)

- `outcome/fixtures/pts.csv`
- `outcome/fixtures/zones.geojson`

