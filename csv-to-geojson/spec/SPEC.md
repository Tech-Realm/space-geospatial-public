# Convert a CSV of locations into a valid GeoJSON FeatureCollection ready for any web map

## Goal

Convert a CSV of locations into a valid GeoJSON FeatureCollection ready for any web map.

## Steps

1. Make sure lat/lon are decimal degrees WGS84.
2. Run csv2geojson.py.
3. Drop the file into geojson.io or a Leaflet/MapLibre map to eyeball it.

## Edge cases

- Addresses without coordinates need geocoding first (maps space).
- Degrees-minutes-seconds strings must be converted first.

## Don'ts

- Don't publish customer home locations; aggregate or jitter first.

## Routes (free first)

1. `python-stdlib`: `code/csv2geojson.py` (no install).
2. `gdal-ogr` (free): GDAL/OGR for format conversion and reprojection at scale (brew install gdal)
