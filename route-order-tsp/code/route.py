#!/usr/bin/env python3
"""usage: route.py stops.csv   (first row = depot; straight-line km)"""
import csv, math, sys
R = 6371.0088
P = [(r["name"], float(r["lat"]), float(r["lon"])) for r in csv.DictReader(open(sys.argv[1]))]
def d(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[2], b[1], b[2]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))
L = lambda t: sum(d(P[t[i]], P[t[i + 1]]) for i in range(len(t) - 1))
t = [0]; left = set(range(1, len(P)))
while left:
    n = min(left, key=lambda j: d(P[t[-1]], P[j])); t.append(n); left.remove(n)
t.append(0); nn = L(t); better = True
while better:
    better = False
    for i in range(1, len(t) - 2):
        for k in range(i + 1, len(t) - 1):
            nt = t[:i] + t[i:k + 1][::-1] + t[k + 1:]
            if L(nt) < L(t) - 1e-9: t, better = nt, True
print("order " + " > ".join(P[i][0] for i in t))
print("nn_km %.2f opt_km %.2f improved %s" % (nn, L(t), "yes" if L(t) < nn - 1e-9 else "no"))
