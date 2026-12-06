#!/usr/bin/env python3
"""usage: pip.py zones.geojson points.csv [--prop name]"""
import argparse, csv, json
ap = argparse.ArgumentParser(); ap.add_argument("zones"); ap.add_argument("points"); ap.add_argument("--prop", default="name"); a = ap.parse_args()
def inside(x, y, ring):
    c = False; j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][:2]; xj, yj = ring[j][:2]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
def contains(geom, x, y):
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    return any(inside(x, y, p[0]) and not any(inside(x, y, h) for h in p[1:]) for p in polys)
Z = json.load(open(a.zones))["features"]
for r in csv.DictReader(open(a.points)):
    x, y = float(r["lon"]), float(r["lat"])
    z = next((f["properties"][a.prop] for f in Z if contains(f["geometry"], x, y)), "OUTSIDE")
    print("%s %s" % (r["id"], z))
