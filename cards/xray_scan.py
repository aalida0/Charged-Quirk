#!/usr/bin/env python3
"""Straight-ray material scan of a QuirkPheno card: integrated X/X0 (and, for +lam shells, lambda_I) versus eta along rays from the
origin, per volume group (det=).  A card consistency check (V1), not a validation against the public ATLAS profile.
usage: xray_scan.py card [eta ...]   (default 0 0.5 1 1.5 2 2.5)

Radiation and nuclear interaction lengths are PDG values in g/cm2 (approximations of the Geant4 numbers, ~1-3%); the thickness of a
'+x0:' shell is converted with the same table, so for tracker shells X/X0 reproduces the card target by construction and the scan checks
the geometry (z extents, mirrors, overlaps of the target budget)."""
import math
import re
import sys
from collections import defaultdict

X0 = {"G4_Si": 21.82, "G4_Be": 65.19, "G4_C": 42.70, "G4_Al": 24.01, "G4_Cu": 12.86, "G4_KAPTON": 40.56, "G4_Ti": 16.16, "G4_Nb": 12.45,
      "G4_Pb": 6.37, "G4_lAr": 19.55, "G4_Fe": 13.84, "G4_PLASTIC_SC_VINYLTOLUENE": 43.79, "G4_STAINLESS-STEEL": 13.84,
      "G4_AIR": 36.62, "G4_Galactic": 1e30}
LAM = {"G4_Fe": 132.1, "G4_PLASTIC_SC_VINYLTOLUENE": 83.3, "G4_Pb": 199.6, "G4_lAr": 119.7, "G4_Al": 107.2, "G4_Cu": 137.3,
       "G4_C": 85.8, "G4_KAPTON": 85.0, "G4_Ti": 124.9, "G4_Nb": 143.0, "G4_Si": 108.4, "G4_Be": 77.8, "G4_STAINLESS-STEEL": 132.1,
       "G4_AIR": 90.0, "G4_Galactic": 1e30}
RHO = {"G4_Si": 2.329, "G4_Be": 1.848, "G4_C": 2.0, "G4_Al": 2.699, "G4_Cu": 8.96, "G4_KAPTON": 1.42, "G4_Ti": 4.54, "G4_Nb": 8.57,
       "G4_Pb": 11.35, "G4_lAr": 1.396, "G4_Fe": 7.874, "G4_PLASTIC_SC_VINYLTOLUENE": 1.032, "G4_STAINLESS-STEEL": 8.0, "G4_AIR": 1.205e-3,
       "G4_Galactic": 1e-25}
mat = {m: (RHO[m], X0[m] / RHO[m], LAM[m] / RHO[m]) for m in X0}  # density, X0 [cm], lambda_I [cm]
vols = []

for line in open(sys.argv[1]):
    line = line.split("#")[0].split()
    if not line:
        continue
    if line[0] == "mix":
        name, rho, rest = line[1], float(line[2]), line[3:]
        wx = sum(float(f) / X0[m] for m, f in zip(rest[::2], rest[1::2]))
        wl = sum(float(f) / LAM[m] for m, f in zip(rest[::2], rest[1::2]))
        X0[name], LAM[name] = 1 / wx, 1 / wl
        mat[name] = (rho, X0[name] / rho, LAM[name] / rho)
    elif line[0] == "tube":
        name, m = line[1], line[2]
        rmin = float(line[3])
        def ext(tok, base):
            if tok.startswith("+"):
                k, v = tok[1:].split(":"); v = float(v)
                return base + {"x0": v * mat[m][1], "lam": v * mat[m][2], "cm": v, "um": v * 1e-4}[k]
            return float(tok)
        rmax = ext(line[4], rmin)
        zmin = float(line[5]); zmax = ext(line[6], zmin)
        opts = line[7:]
        det = [o[4:] for o in opts if o.startswith("det=")][0]
        vols.append((name, m, rmin, rmax, zmin, zmax, det, "mirror" in opts))

etas = [float(e) for e in sys.argv[2:]] or [0, 0.5, 1, 1.5, 2, 2.5]
print("eta   " + "  ".join("%10s" % k for k in ["total X/X0", "tracker", "(Si only)"]) + "   by group (X/X0)")
for eta in etas:
    th = 2 * math.atan(math.exp(-eta)); st, ct = math.sin(th), math.cos(th)
    grp = defaultdict(float); tot = 0.0; trk = 0.0; si = 0.0
    for name, m, rmin, rmax, zmin, zmax, det, mir in vols:
        if m in ("G4_Galactic", "G4_AIR"):
            continue
        for sgn in ((1, -1) if mir else (1,)):
            lo, hi = rmin / st, rmax / st
            z0, z1 = sorted((sgn * zmin, sgn * zmax))
            if abs(ct) > 1e-9:
                a, b = sorted((z0 / ct, z1 / ct))  # eta >= 0: ct > 0, a ray only meets the copy at z > 0
                lo, hi = max(lo, a), min(hi, b)
            elif not (z0 <= 0 <= z1):
                continue
            path = max(hi - lo, 0.0)
            x = path / mat[m][1]
            if x <= 0:
                continue
            grp[det] += x; tot += x
            if rmax < 120:
                trk += x
            if m == "G4_Si":
                si += x
    print("%4.1f  %10.4f  %10.4f  %10.4f   %s" % (eta, tot, trk, si, "  ".join("%s %.3f" % kv for kv in sorted(grp.items()))))
