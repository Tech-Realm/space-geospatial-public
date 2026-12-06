#!/usr/bin/env python3
"""usage: extent.py points.csv"""
import csv, math, sys
P = [(float(r["lat"]), float(r["lon"])) for r in csv.DictReader(open(sys.argv[1]))]
la = [p[0] for p in P]; lo = [p[1] for p in P]
x = sum(math.cos(math.radians(a)) * math.cos(math.radians(b)) for a, b in P); y = sum(math.cos(math.radians(a)) * math.sin(math.radians(b)) for a, b in P)
z = sum(math.sin(math.radians(a)) for a, _ in P)
clat = math.degrees(math.atan2(z, math.hypot(x, y))); clon = math.degrees(math.atan2(y, x))
print("bbox [%.4f, %.4f, %.4f, %.4f]" % (min(lo), min(la), max(lo), max(la)))
print("centroid %.4f %.4f" % (clat, clon))
