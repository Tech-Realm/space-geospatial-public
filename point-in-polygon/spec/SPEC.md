# Assign each point to the GeoJSON zone polygon that contains it (delivery zones, districts)

## Goal

Assign each point to the GeoJSON zone polygon that contains it (delivery zones, districts).

## Steps

1. Draw or export zones as GeoJSON (geojson.io, QGIS).
2. Run pip.py with your points.
3. Review OUTSIDE points: gaps between zones or bad coordinates.

## Edge cases

- Holes (inner rings) are excluded, as the fixture shows.
- Points exactly on a shared edge may land in either zone.

## Don'ts

- Don't swap GeoJSON [lon, lat] order.

## Routes (free first)

1. `python-stdlib`: `code/pip.py` (no install).
2. `gdal-ogr` (free): GDAL/OGR for format conversion and reprojection at scale (brew install gdal)
