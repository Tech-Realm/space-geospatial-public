# geospatial-toolkit

**Saves:** Looking for and vetting 5 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine geospatial jobs an agent otherwise rewrites each time.

This pack merges 5 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `bounding-box-and-centroid` | summarise a set of points: bounding box, centroid and a GeoJSON bbox ready for map fitBounds | `tools/bounding-box-and-centroid/spec/SPEC.md` |
| `csv-to-geojson` | convert a CSV of locations into a valid GeoJSON FeatureCollection ready for any web map | `tools/csv-to-geojson/spec/SPEC.md` |
| `distance-matrix` | compute great-circle (haversine) distances between points and the nearest neighbour of each | `tools/distance-matrix/spec/SPEC.md` |
| `point-in-polygon` | assign each point to the GeoJSON zone polygon that contains it (delivery zones, districts) | `tools/point-in-polygon/spec/SPEC.md` |
| `polygon-area-perimeter` | measure the area and perimeter of GeoJSON polygons in square metres and metres | `tools/polygon-area-perimeter/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
