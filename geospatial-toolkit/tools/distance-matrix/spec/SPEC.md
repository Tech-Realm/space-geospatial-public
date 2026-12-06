# Compute great-circle (haversine) distances between points and the nearest neighbour of each

## Goal

Compute great-circle (haversine) distances between points and the nearest neighbour of each.

## Steps

1. Put points in a CSV with WGS84 lat/lon (decimal degrees).
2. Run distances.py.
3. For road distance or travel time use a routing engine (maps space).

## Edge cases

- Lat/lon swapped is the most common bug; sanity-check one known pair.
- Antimeridian crossings work with haversine; planar maths does not.

## Don'ts

- Don't use straight-line distance for delivery ETAs.

## Routes (free first)

1. `python-stdlib`: `code/distances.py` (no install).
