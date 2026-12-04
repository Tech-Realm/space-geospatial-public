#!/usr/bin/env python3
"""usage: csv2geojson.py in.csv out.geojson [--lat lat] [--lon lon]"""
import argparse, csv, json
ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out"); ap.add_argument("--lat", default="lat"); ap.add_argument("--lon", default="lon"); a = ap.parse_args()
feats, bad = [], 0
for r in csv.DictReader(open(a.inp)):
    try: la, lo = float(r[a.lat]), float(r[a.lon])
    except ValueError: bad += 1; continue
    if not (-90 <= la <= 90 and -180 <= lo <= 180): bad += 1; continue
    feats.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [lo, la]},
                  "properties": {k: v for k, v in r.items() if k not in (a.lat, a.lon)}})
json.dump({"type": "FeatureCollection", "features": feats}, open(a.out, "w"))
print("features %d skipped %d first %s" % (len(feats), bad, feats[0]["geometry"]["coordinates"] if feats else None))
