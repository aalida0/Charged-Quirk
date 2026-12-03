#!/usr/bin/env python3
"""Writes the minimal ATLAS-like tracker card for the QuirkPheno card grammar (lengths in cm, field in tesla).

Central, simplified, public-information model of the Run-2 ATLAS inner detector: beam pipe, IBL + 3 pixel barrel layers,
4 SCT barrel layers (one effective sensitive shell per layer), effective passive support/services, a TRT-region passive shell,
2 T solenoid field.  Optional: pixel/SCT endcap disks (provisional positions), effective solenoid and calorimeter shells.
This is NOT an ATLAS simulation; see cards/README.md for sources, status of every number and limitations.

  [A1] ATLAS, JINST 3 (2008) S08003          [A2] ATLAS, JINST 12 (2017) P12009 (ID material, Run 2)
  [A3] ATLAS, EPJC 80 (2020) 1194 (ID alignment, Table 1)   [A4] IBL, arXiv:1803.00844   [A5] SCT Run 2, arXiv:2109.02591
  [P1] PDG atomic and nuclear properties of materials
"""
import argparse

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--out", default="atlas_like.card")
ap.add_argument("--tk-scale", type=float, default=1.0, help="scale of the passive tracker material (X/X0)")
ap.add_argument("--support", choices=["default", "alt"], default="default",
                help="default: QuirkPheno C/Al/Cu/Kapton mixture; alt: Al-richer mixture (material-composition variation)")
ap.add_argument("--endcaps", action="store_true", help="add pixel and SCT endcap disks (provisional positions)")
ap.add_argument("--outer", choices=["none", "effective"], default="effective",
                help="effective: solenoid + homogenised EM and Tile barrel shells (central only, not validated); none: tracker only")
ap.add_argument("--field", choices=["on", "none"], default="on")
a = ap.parse_args()

MM = 0.1       # mm -> cm
UM = 1e-4      # um -> cm
X0_SI = 9.37   # cm [P1]
X0_BE = 35.28  # cm [P1]

L = []
w = L.append


def tube(name, mat, rmin, rmax, zmin, zmax, det, layer=0, sens=False, calo=False, mirror=False):
    opts = "det=%s" % det + (" layer=%d" % layer if layer else "") + (" sens" if sens else "") + \
           (" calo" if calo else "") + (" mirror" if mirror else "")
    f = lambda v: v if isinstance(v, str) else "%.5f" % v
    w("tube %-10s %-24s %10s %12s %10s %12s %s" % (name, mat, f(rmin), f(rmax), f(zmin), f(zmax), opts))


def passive(x0_total, t_um):
    """X0_passive = X0_total - t_Si / X0_Si; the inclusive budget must exceed the active silicon."""
    x = x0_total - t_um * UM / X0_SI
    assert x > 0, (x0_total, t_um)
    return x


tag = "tk%.2f_%s_%s_%s" % (a.tk_scale, a.support, "endcaps" if a.endcaps else "central", a.outer)
w("# Minimal ATLAS-like tracker card, written by make_atlas_like.py (%s)" % tag)
w("# central, simplified, public inputs; NOT an ATLAS simulation (cards/README.md). Lengths in cm, field in T.")
w("# '+x0:v' / '+lam:v' / '+cm:v' / '+um:v' = thickness from the inner edge")
w("world 900 1150 G4_AIR")
w("checkOverlaps 1")
if a.support == "default":
    w("mix TkSupport 1.8 G4_C 0.55 G4_Al 0.15 G4_Cu 0.20 G4_KAPTON 0.10  # QuirkPheno proxy: a model choice, not the ATLAS composition")
else:
    w("mix TkSupport 2.2 G4_Al 0.45 G4_C 0.30 G4_Cu 0.15 G4_KAPTON 0.10  # alternative composition for the material-robustness check")
w("mix CoilMix 2.81 G4_Al 0.86 G4_Cu 0.08 G4_Ti 0.03 G4_Nb 0.03        # Al-stabilised conductor (as the CMS-like card)")
if a.outer == "effective":
    # volume fractions chosen to give X0(EMMix) ~ 2.1 cm (Pb 24%) and a Tile-like 4.7:1 steel:scintillator volume ratio
    w("mix EMMix 3.75 G4_Pb 0.716 G4_lAr 0.284                             # homogenised Pb/LAr, not the accordion")
    w("mix TileMix 6.67 G4_Fe 0.973 G4_PLASTIC_SC_VINYLTOLUENE 0.027       # homogenised steel/scintillator")

s = a.tk_scale

# ---------------- beam pipe [A2]: Be, inner radius 23.5 mm, 0.8 mm; vacuum inside (central section, approximate length)
w("# beam pipe [A2]")
tube("PIPE_VAC", "G4_Galactic", 0, 23.5 * MM, -1100, 1100, "PIPE")
tube("PIPE", "G4_Be", 23.5 * MM, "+um:800", -300, 300, "PIPE")
tube("PIPEFWD", "G4_STAINLESS-STEEL", 23.5 * MM, "+cm:0.15", 300.1, 1100, "PIPE", mirror=True)  # approximate, as the CMS-like card

# ---------------- pixel barrel [A1,A2,A3,A4]: nominal radii taken as the sensor mid-plane, shell = r -/+ t/2
w("# pixel barrel: IBL 200 um, other layers 250 um; inclusive X/X0 targets (incl. silicon): IBL 0.015, others 0.0345 [A1,A2,A4]")
pix = [("IBL", 33.25, 200, 33.0, 0.015), ("PXB1", 50.5, 250, 40.05, 0.0345), ("PXB2", 88.5, 250, 40.05, 0.0345),
       ("PXB3", 122.5, 250, 40.05, 0.0345)]
for i, (n, r, t, hz, xt) in enumerate(pix, 1):
    rin = (r * MM) - 0.5 * t * UM
    tube(n, "G4_Si", rin, "+um:%d" % t, -hz, hz, "PXB", i, sens=True)
    tube(n + "S", "TkSupport", rin + t * UM + 0.02, "+x0:%.5f" % (passive(xt, t) * s), -hz, hz, "TKSUP", i)
tube("PIXSERV", "TkSupport", 20.0, "+x0:%.5f" % (0.011 * s), -75, 75, "TKSUP")  # pixel-SCT services [A1], seed

# ---------------- SCT barrel [A1,A3,A5]: one effective 570 um shell per layer (two 285 um sides = ONE crossing)
w("# SCT barrel: one effective sensitive shell of 570 um per layer (two sides, one space-point); inclusive 0.0215 X0 per layer [A1,A5]")
for i, r in enumerate([299.0, 371.0, 443.0, 514.0], 1):
    rin = (r * MM) - 0.5 * 570 * UM
    tube("SCT%d" % i, "G4_Si", rin, "+um:570", -74.9, 74.9, "SCT", i, sens=True)
    tube("SCT%dS" % i, "TkSupport", rin + 570 * UM + 0.1, "+x0:%.5f" % (passive(0.0215, 570) * s), -74.9, 74.9, "TKSUP", i)

# ---------------- TRT region [A1]: effective passive shell, Run-1-derived target 0.264 X0 (no straws, no hits)
w("# TRT region: effective passive shell [A1]")
tube("TRT", "TkSupport", 55.4, "+x0:%.5f" % (0.264 * s), -71.2, 71.2, "TKSUP")

# ---------------- endcaps (provisional): pixel disks [A1,A3], SCT disks (z from the geometry survey, to be confirmed with [A5])
if a.endcaps:
    w("# pixel endcap disks |z| = 495, 580, 650 mm, r 89-150 mm, 250 um + support [A1,A3] (effective annuli)")
    for i, z in enumerate([49.5, 58.0, 65.0], 1):
        tube("PXF%d" % i, "G4_Si", 8.9, 15.0, z, "+um:250", "PXF", i, sens=True, mirror=True)
        tube("PXF%dS" % i, "TkSupport", 8.9, 15.0, z + 0.03, "+x0:%.5f" % (passive(0.0345, 250) * s), "TKSUP", i, mirror=True)
    w("# SCT endcap disks, nine per side; z from the earlier survey and the ring radii 275-560 mm are PROVISIONAL (not verified against [A5])")
    for i, z in enumerate([85.38, 93.40, 109.15, 129.99, 139.97, 177.14, 211.52, 250.50, 272.02], 1):
        tube("SCF%d" % i, "G4_Si", 27.5, 56.0, z, "+um:570", "SCF", i, sens=True, mirror=True)
        tube("SCF%dS" % i, "TkSupport", 27.5, 56.0, z + 0.07, "+x0:%.5f" % (passive(0.0215, 570) * s), "TKSUP", i, mirror=True)

# ---------------- effective outer shells (opt-in, central only, thicknesses from the public X0 / lambda_I depths) [A1]
if a.outer == "effective":
    w("# solenoid (0.66 X0 effective, r ~ 123 cm), EM barrel (22 X0 from r = 150 cm, |eta| < 1.475), Tile barrel (7.4 lambda_I from r = 228 cm)")
    tube("COIL", "CoilMix", 123.0, "+x0:0.66", -290, 290, "COIL")
    tube("EMB", "EMMix", 150.0, "+x0:22", -316, 316, "EMB", calo=True, sens=True)
    tube("TILE", "TileMix", 228.0, "+lam:7.4", -264, 264, "TILE", calo=True, sens=True)

# ---------------- field: 2 T in the inner detector volume r < 115 cm, |z| < 270 cm [A1,A3]
w("# field: Bz[T] rmin rmax |z|min |z|max")
if a.field == "on":
    w("field 2.0 0 115 0 270")

# ---------------- boundaries: first exit of each quirk; exits through z beyond the modelled barrel are unmodelled regions
w("# boundaries: name r |z|")
bd = [("PIX", 15.0, 41.0), ("SCT", 56.0, 76.0), ("TRK", 115.0, 270.0)]
if a.outer == "effective":
    bd += [("ECALIN", 150.0, 316.0), ("HCALIN", 228.0, 264.0), ("CALOOUT", 425.0, 264.0)]
for b in bd:
    w("boundary %s %.1f %.1f" % b)

open(a.out, "w").write("\n".join(L) + "\n")
print("wrote", a.out, tag)
