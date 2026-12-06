#!/usr/bin/env python3
"""usage: abtest.py --na 1000 --ca 100 --nb 1000 --cb 130 [--alpha 0.05]"""
import argparse, math
ap = argparse.ArgumentParser()
for k in ("na", "ca", "nb", "cb"): ap.add_argument("--" + k, type=int, required=True)
ap.add_argument("--alpha", type=float, default=0.05); a = ap.parse_args()
pa, pb = a.ca / a.na, a.cb / a.nb; p = (a.ca + a.cb) / (a.na + a.nb)
se = math.sqrt(p * (1 - p) * (1 / a.na + 1 / a.nb)); z = (pb - pa) / se
pval = math.erfc(abs(z) / math.sqrt(2))
se2 = math.sqrt(pa * (1 - pa) / a.na + pb * (1 - pb) / a.nb); lo, hi = (pb - pa) - 1.96 * se2, (pb - pa) + 1.96 * se2
print("rate_a %.4f rate_b %.4f lift %+.1f%%" % (pa, pb, (pb / pa - 1) * 100))
print("z %.3f p %.4f ci95 [%.4f, %.4f]" % (z, pval, lo, hi))
print("significant %s" % ("yes" if pval < a.alpha else "no"))
