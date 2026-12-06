#!/usr/bin/env python3
"""usage: regress.py data.csv --x col --y col"""
import argparse, csv
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--x", required=True); ap.add_argument("--y", required=True); a = ap.parse_args()
pts = [(float(r[a.x]), float(r[a.y])) for r in csv.DictReader(open(a.csv)) if r[a.x] and r[a.y]]
n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
sxy = sum((x - mx) * (y - my) for x, y in pts); sxx = sum((x - mx) ** 2 for x, _ in pts)
b = sxy / sxx; c = my - b * mx
ssr = sum((y - (b * x + c)) ** 2 for x, y in pts); sst = sum((y - my) ** 2 for _, y in pts)
print("n %d slope %.4f intercept %.4f r2 %.4f" % (n, b, c, 1 - ssr / sst))
