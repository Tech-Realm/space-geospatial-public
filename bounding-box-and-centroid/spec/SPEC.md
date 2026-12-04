# Summarise a set of points: bounding box, centroid and a GeoJSON bbox ready for map fitBounds

## Goal

Summarise a set of points: bounding box, centroid and a GeoJSON bbox ready for map fitBounds.

## Steps

1. Run extent.py on your points.
2. Use bbox with map.fitBounds; centroid as the default map centre.

## Edge cases

- Points spanning the antimeridian give a misleading bbox.
- Centroid of points is not the centre of the area they cover.

## Don'ts

- Don't average raw longitudes across +/-180.

## Routes (free first)

1. `python-stdlib`: `code/extent.py` (no install).
