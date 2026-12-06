#!/usr/bin/env python3
"""usage: area.py polygons.geojson"""
import json, math, sys
R = 6371008.8
def ring_area(c):
    s = 0.0
    for i in range(len(c) - 1):
        lo1, la1 = map(math.radians, c[i][:2]); lo2, la2 = map(math.radians, c[i + 1][:2])
        s += (lo2 - lo1) * (2 + math.sin(la1) + math.sin(la2))
    return abs(s * R * R / 2)
def hav(a, b):
    lo1, la1, lo2, la2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))
for f in json.load(open(sys.argv[1]))["features"]:
    rings = f["geometry"]["coordinates"]
    area = ring_area(rings[0]) - sum(ring_area(h) for h in rings[1:])
    per = sum(hav(rings[0][i], rings[0][i + 1]) for i in range(len(rings[0]) - 1))
    print("%s area_m2 %.0f area_ha %.2f perimeter_m %.0f" % (f["properties"].get("name", "?"), area, area / 1e4, per))
