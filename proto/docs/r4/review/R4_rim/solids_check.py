"""Review of proto/docs/r4/R4_rim.md: test the definition's r4 rim against the r3 model's neighbours and the bought screw of
proto/cad/p1/bought/fasteners.py (the only source of fastener geometry, brief 10.23). The r4 rings are built with the
definition's own builders (that is what is under test); everything else comes from the model modules, unchanged.
    python3 proto/docs/r4/review/R4_rim/solids_check.py        (about 2 to 3 minutes)
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
LID = os.path.normpath(os.path.join(HERE, "..", "..", "lid"))
CAD = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD); sys.path.insert(0, LID)
import rim_r4_check as D                       # the definition's builders (not run as a script)
import assembly
from bought import fasteners as F
from lib import common_volume, min_distance, polar_xy, cylinder
from cadquery import Vector as V

res = []
def row(name, val, note=""):
    s = "%-90s %s  %s" % (name, val, note); res.append(s); print(s, flush=True)

parts, _, _ = assembly.build(verbose=False, only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_tools"])
by = {p.pn: p for p in parts}
seat4, _, _ = D.build_seat_ring_r4()
top4, _, _ = D.build_top_ring_r4()
a0 = D.ANG[0]; x, y = polar_xy(D.RS, a0)

# 1. the bought screw (fasteners.py) seated in the r4 countersink: find the lowest head-top z with no overlap
lo, hi = D.Z_WEB_BOT - 0.0, D.Z_WEB_BOT + 1.0      # z of the head's flat top; up = into the part
def ov(z): return common_volume(F.solid("92125A128", x, y, z, up=True), seat4)
for _ in range(18):
    mid = 0.5 * (lo + hi)
    if ov(mid) > 1e-3: hi = mid
    else: lo = mid
z_seat = lo
row("fasteners.py 92125A128 seated in the r4 csk dia 6.8: head top under the seat ring's underside", "%.3f mm" % (z_seat - D.Z_WEB_BOT), "(definition 0.20)")
scr = F.solid("92125A128", x, y, z_seat, up=True)
row("  its tip z / definition's tip z -62.80", "%.2f" % (z_seat + 8.0))
row("  common volume with the r4 top ring (thread only, definition 10.69)", "%.2f mm3" % common_volume(scr, top4))
row("  head socket depth fasteners.py vs definition's screw", "%.1f vs 1.2 mm" % F.get("92125A128").socket_depth)
row("fasteners.csk_seat('92125A128', 0.2) (do not use to size this countersink)", "%.2f mm" % F.csk_seat("92125A128", 0.2))

# 2. the r4 rings and screw against every other lower-lid part of the r3 model
screws = [F.solid("92125A128", *polar_xy(D.RS, a), z_seat, up=True) for a in D.ANG]
skip = {"M-D02", "M-D05", "BP-17"}
worst = []
def near(shape):                               # bounding box reaches the rim's zone (r 120 to 170, z -75 to -57)?
    bb = shape.BoundingBox()
    rmax = max(abs(bb.xmin), abs(bb.xmax), abs(bb.ymin), abs(bb.ymax)) * 1.4143
    return rmax > 118.0 and bb.zmin < -56.0 and bb.zmax > -76.0
far = [p.pn for p in parts if p.pn not in skip and not near(p.shape)]
row("lower-lid parts whose bounding box stays clear of the rim zone (not tested further)", "%d of %d" % (len(far), len(parts) - 3))
for p in parts:
    if p.pn in skip or p.pn in far: continue
    for nm, s in (("seat ring r4", seat4), ("top ring r4", top4), ("screw", screws[0])):
        cv = common_volume(p.shape, s); md = min_distance(p.shape, s)
        worst.append((md, p.pn, p.name, nm, cv))
worst.sort()
for md, pn, name, nm, cv in worst[:10]:
    row("  %-6s %-22s to %-13s: least distance / common volume" % (pn, name[:22], nm), "%.3f / %.3f" % (md, cv))
bad = [w for w in worst if w[4] > 0.02 and w[1] not in ("S1",)]
row("lower-lid parts overlapping the r4 rim (> 0.02 mm3), S1 excepted", "%d" % len(bad))

# 3. tube S3 to the top ring (r3 and r4, the model's nominal glass)
row("tube S3 to top ring: r3 / r4 (lid definition: 0.9 of room)", "%.3f / %.3f mm" % (min_distance(by["S3"].shape, by["M-D05"].shape), min_distance(by["S3"].shape, top4)))
row("glass to top ring r4", "%.3f mm" % min_distance(by["M-D01"].shape if "M-D01" in by else parts[0].shape, top4))

# 4. hex key 2.0 from below along every screw axis (S1 off): a dia 2.31 rod (across corners) from 15 below up to the socket
hits = 0
for a in D.ANG:
    xa, ya = polar_xy(D.RS, a)
    rod = cylinder(2.31 / 2, D.Z_WEB_BOT - 15.0, z_seat - 0.05, xa, ya)
    for p in parts:
        if p.pn in ("S1", "BP-17", "M-D02", "M-D05"): continue
        if common_volume(rod, p.shape) > 1e-3: hits += 1
    if common_volume(rod, seat4) > 1e-3: hits += 1
row("hex key path from below to each of the 12 heads, S1 off: parts in the way", "%d" % hits)

# 5. what a ruler laid across a head rests on: the two lips (z -72.0) against the head top
row("ruler across the recess: rests on the lips at z / head top z / gap under the ruler", "-72.00 / %.2f / %.2f mm" % (z_seat, z_seat - (-72.0)))
open(os.path.join(HERE, "solids_check.out"), "w").write("\n".join(res) + "\n")
