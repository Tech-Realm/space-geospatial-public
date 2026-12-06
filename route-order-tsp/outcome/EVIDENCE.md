# Evidence: route-order-tsp

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check route-order-tsp`.

## Checks

```yaml
checks:
  - name: route-fixture
    run: "python3 code/route.py outcome/fixtures/stops.csv"
    expect_regex: "order Depot > [\\s\\S]* > Depot\\nnn_km [\\d.]+ opt_km (3\\d|4[0-4])\\.\\d\\d"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:16 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:17 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:17 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T10:13:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:58:38 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T17:58:38 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:58:38 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:10:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T18:10:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:10:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.18 |

## Inputs (fixtures)

- `outcome/fixtures/stops.csv`

