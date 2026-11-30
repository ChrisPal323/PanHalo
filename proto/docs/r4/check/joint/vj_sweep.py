"""V-joint independent check: the whole upper lid moved onto the whole lower lid (overlap at every step).

Moving: every part of puck_drum, puck_top, puck_fan (the upper lid below the head), except the sprung balls of BP-72 (their
bodies are checked separately). Fixed: every part of lid_hub_nut, lid_glass, lid_cartridge, lid_basket.
States: lowering at the entry angle; the free turn on the lug tops (0.4 low); the ramps (height rising 0.4 from 14 to 3 deg);
locked; the drum off centre by 0.45 mm (lug end against the thick wall) while lowering; the drum set down at wrong angles.

    python3 proto/docs/r4/check/joint/vj_sweep.py   -> vj_sweep.txt
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import common_volume, bb_overlap, compound, cylinder, polar_xy  # noqa
from params import P  # noqa
import r4_checks_joint as RJ  # noqa

J = P["r4_joint"]
LINES = []


def out(s=""):
    print(s, flush=True)
    LINES.append(s)
    open(os.path.join(OUT, "vj_sweep.txt"), "w").write("\n".join(LINES) + "\n")


UP = ["puck_drum", "puck_top", "puck_fan"]
LO = ["lid_hub_nut", "lid_glass", "lid_cartridge", "lid_basket"]
parts, _ = build_retry(UP + LO)
mods = {}
import assembly  # noqa
up, lo = [], []
for p in parts:
    if p.shape is None or p.pn.startswith("KO-"):
        continue
    if p.group == "lid":
        lo.append(p)
    else:
        if p.pn == "BP-72":
            continue
        up.append(p)
out("moving (upper lid, %d parts): %s" % (len(up), ", ".join(p.pn + ":" + p.name for p in up)))
out("fixed (lower lid, %d parts): %s" % (len(lo), ", ".join(p.pn + ":" + p.name for p in lo)))
hub = [p for p in lo if p.pn == "M-H01"][0].shape

# pairs that can meet anywhere in the movement (moving bbox stretched 25 mm up)
pairs = []
for a in up:
    ba = a.shape.BoundingBox()
    for b in lo:
        bb = b.shape.BoundingBox()
        if ba.xmin - 2 < bb.xmax and bb.xmin < ba.xmax + 2 and ba.ymin - 2 < bb.ymax and bb.ymin < ba.ymax + 2 and ba.zmin - 2 < bb.zmax and bb.zmin < ba.zmax + 25:
            pairs.append((a, b))
out("pairs that can meet: %d" % len(pairs))


def state(phi, dz, dx=0.0, dy=0.0, tol=0.02):
    worst, hits = 0.0, []
    for a, b in pairs:
        s = a.shape.rotate(O, Z, phi) if phi else a.shape
        if dz or dx or dy:
            s = s.translate(V(dx, dy, dz))
        v = common_volume(s, b.shape)
        if v > tol:
            hits.append("%s/%s %.3f" % (a.pn + ":" + a.name, b.pn + ":" + b.name, v))
        worst = max(worst, v)
    return worst, hits


T = J["turn"]
rows = []
for dz in (20, 16, 12, 10, 8, 7, 6, 5, 4, 3.5, 3, 2.5, 2, 1.5, 1, 0.7, 0.4, 0.2, 0.0, -0.2, -0.4):
    w, h = state(T, float(dz))
    rows.append(("lower phi 30 dz %+.1f" % dz, w, h))
    out("lower at phi 30, dz %+5.1f: worst %.4f mm3 %s" % (dz, w, "; ".join(h)))
k = 0.0
while k <= T + 1e-6:
    phi = T - k
    if phi >= 14.0:
        dz = -0.4
    elif phi >= 3.0:
        dz = -0.4 * (phi - 3.0) / 11.0
    else:
        dz = 0.0
    w, h = state(phi, dz)
    rows.append(("turn phi %.1f dz %+.3f" % (phi, dz), w, h))
    out("turn phi %4.1f dz %+.3f: worst %.4f mm3 %s" % (phi, dz, w, "; ".join(h)))
    w2, h2 = state(phi, 0.0)
    out("turn phi %4.1f dz +0.000 (held at the locked height): worst %.4f mm3 %s" % (phi, w2, "; ".join(h2)))
    k += 0.5
# plunger bodies (true cylinders) along the real path
pb = RJ.plunger_bodies()
k = 0.0
wb = []
while k <= T + 1e-6:
    phi = T - k
    dz = -0.4 if phi >= 14 else (-0.4 * (phi - 3.0) / 11.0 if phi >= 3 else 0.0)
    wb.append((phi, dz, common_volume(pb.rotate(O, Z, phi).translate(V(0, 0, dz)), hub)))
    k += 0.5
out("plunger bodies on the real path (0.4 low on the free turn, rising on the ramps): worst %.4f mm3 at %s" % (max(x[2] for x in wb), [x for x in wb if x[2] == max(y[2] for y in wb)][0][:2]))
# off centre by 0.45 in 8 directions, lowering at phi 30
for d in range(0, 360, 45):
    dx, dy = polar_xy(0.45, float(d))
    first = None
    for dz in (6, 5, 4, 3.5, 3, 2.75, 2.5, 2.25, 2, 1.75, 1.5, 1.25, 1, 0.75, 0.5, 0.25, 0.0):
        w, h = state(T, float(dz), dx, dy, tol=1e-4)
        if h:
            first = (dz, h)
            break
    out("off centre 0.45 toward %3d deg, lowering at phi 30: first contact %s" % (d, ("at dz %+.2f: %s" % (first[0], "; ".join(first[1]))) if first else "none down to the locked height"))
# set down at wrong angles: the lowest free height
for phi in (10.0, 45.0, 60.0, 90.0, 120.0, 150.0, 200.0, 250.0, 300.0):
    lo_, hi_ = -0.4, 14.0
    if state(T + phi, lo_)[1] == []:
        out("set down at phi %.0f (from the entry angle): reaches dz %.2f without contact" % (phi, lo_))
        continue
    for _ in range(12):
        m = 0.5 * (lo_ + hi_)
        if state(T + phi, m, tol=1e-4)[1]:
            lo_ = m
        else:
            hi_ = m
    out("set down at %.0f deg past the entry angle: stands at dz %.2f (locked height 0): %s" % (phi, hi_, "high" if hi_ > 1.0 else "LOW"))
out("done")
