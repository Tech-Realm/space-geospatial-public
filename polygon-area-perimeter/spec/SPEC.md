# Measure the area and perimeter of GeoJSON polygons in square metres and metres

## Goal

Measure the area and perimeter of GeoJSON polygons in square metres and metres.

## Steps

1. Export the plot/zone as GeoJSON (WGS84).
2. Run area.py.
3. For legal/survey areas use a projected CRS and surveyor data instead.

## Edge cases

- Self-intersecting polygons give wrong areas; fix geometry first.
- Large polygons (country-size): use an ellipsoidal library (pyproj Geod).

## Don'ts

- Don't quote these numbers as cadastral survey figures.

## Routes (free first)

1. `python-stdlib`: `code/area.py` (no install).
2. `gdal-ogr` (free): GDAL/OGR for format conversion and reprojection at scale (brew install gdal)
