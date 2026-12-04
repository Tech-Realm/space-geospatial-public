# Evidence: bounding-box-and-centroid

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check bounding-box-and-centroid`.

## Checks

```yaml
checks:
  - name: extent-fixture
    run: "python3 code/extent.py outcome/fixtures/pts.csv"
    expect_regex: "bbox \\[74\\.0000, 31\\.0000, 75\\.0000, 32\\.0000\\]\\ncentroid 31\\.50\\d\\d 74\\.5000"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:14 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:13:00 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:58:29 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:58:29 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:58:29 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:10:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:10:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:10:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |

## Inputs (fixtures)

- `outcome/fixtures/pts.csv`

