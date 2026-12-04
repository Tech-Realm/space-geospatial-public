#!/usr/bin/env python3
"""usage: distances.py points.csv"""
import csv, math, sys
R = 6371.0088
def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[2], b[1], b[2]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))
P = [(r["name"], float(r["lat"]), float(r["lon"])) for r in csv.DictReader(open(sys.argv[1]))]
for a in P:
    others = [(hav(a, b), b[0]) for b in P if b is not a]
    d, n = min(others); print("%s nearest %s %.1f km" % (a[0], n, d))
for i, a in enumerate(P):
    for b in P[i + 1:]: print("%s-%s %.1f km" % (a[0], b[0], hav(a, b)))
