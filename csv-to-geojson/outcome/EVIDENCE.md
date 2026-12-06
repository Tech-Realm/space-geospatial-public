# Evidence: csv-to-geojson

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check csv-to-geojson`.

## Checks

```yaml
checks:
  - name: geojson-fixture
    run: "mkdir -p out && python3 code/csv2geojson.py outcome/fixtures/shops.csv out/shops.geojson"
    expect_regex: "features 2 skipped 2 first \\[74\\.35, 31\\.52\\]"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:17:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:15 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T10:13:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:58:31 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T17:58:31 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:58:31 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:10:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.36 |
| 2026-12-04T18:10:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:10:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.6 |

## Inputs (fixtures)

- `outcome/fixtures/shops.csv`

