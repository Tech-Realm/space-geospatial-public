# Evidence: polygon-area-perimeter

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check polygon-area-perimeter`.

## Checks

```yaml
checks:
  - name: km-square
    run: "python3 code/area.py outcome/fixtures/sq.geojson"
    expect_regex: "km-square area_m2 (99\\d{4}|100\\d{4}) area_ha (99\\.\\d\\d|100\\.\\d\\d) perimeter_m (399\\d|400\\d)"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T10:13:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:58:36 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:58:37 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:58:37 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:10:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:10:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:10:13 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |

## Inputs (fixtures)

- `outcome/fixtures/sq.geojson`

