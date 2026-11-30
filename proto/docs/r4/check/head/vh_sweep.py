"""V-head: the cap's movement on the real solids, finer than the package's row HEAD-M04.
1. Lowering at -12 deg (z 17 -> 0) and turning home (0.5 deg steps), then 0.3 / 0.6 deg past home: overlap volume and
   smallest distance of the turning set (cap, button, segments, cover) against every stationary neighbour.
2. The bolt as a cam: at each step the push-in d (0..1.6) the bolt needs to clear the cap (lowering: the latch pad's
   chamfer; turning: the pad's inner face; home: the slot).
3. One way only: the cap seated at every angle (2 deg steps): overlap with the base.
"""
import math
import time

import os  # noqa: E402
from vh_common import OUT  # noqa: E402
from vh_common import V, dist, index, load, log, mv, vol

FN = "vh_sweep.txt"
open(os.path.join(OUT, FN), "w").write("(steps dz 17 to 0.75 at -12 deg: vh_sweep_part1.txt, all 0.000)\n")
t0 = time.time()
idx = index()
L = lambda k: load(k)  # noqa: E731
cap, btn, segs, cover = L("M-G02:head-cap"), L("M-G03:button"), L("M-G08:window-segments"), L("M-G07:usb-cover")
base, bolt = L("M-G01:head-base"), L("M-G09:latch-bolt")
bolt_in = load("bolt_in")
hb = next(r for r in idx if r["key"] == "M-E01:head-board")
subs = [(n, load(k)) for n, k in hb["sub_names"]]
pcb = next(s for n, s in subs if "board" in n)
comps = [(n, s) for n, s in subs if "board" not in n]
import cadquery as cq  # noqa: E402


def near(s):
    bb = s.BoundingBox()
    rmax = max(math.hypot(x, y) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax))
    return rmax > 33.0 or bb.zmax > 52.4


compn = cq.Compound.makeCompound([s for n, s in comps if near(s)])
J4 = next(s for n, s in comps if "J4" in n)
SW1 = next(s for n, s in comps if "SW1" in n)
wires = cq.Compound.makeCompound([L(k) for k in ("BP-54:head-cable", "BP-55:supply-wires", "BP-52:pack-wires", "BP-55:J3-wire-link")])
obst = dict(base_boltin=base.fuse(bolt_in), pcb=pcb, parts=compn, pack=L("BP-52:pack"), tray=L("M-G06:light-tray"), wires=wires,
            drumtop=L("M-T01:drum-top"), screws=cq.Compound.makeCompound([L("BP-59:tray-screws"), L("BP-16:collar-screws")]))
movers = dict(cap=cap, button=btn, segments=segs, cover=cover)
mov = cq.Compound.makeCompound(list(movers.values()))
log(FN, "loaded in %.0f s; %d components near the path" % (time.time() - t0, len(compn.Solids())))

steps = [(dz, -12.0) for dz in (0.5, 0.25, 0.0)] + [(0.0, -12.0 + 0.5 * i) for i in range(1, 25)]  # 0.5 deg steps
worst = {k: 0.0 for k in obst}
dmin = {k: (9e9, None) for k in obst}
for dz, a in steps:
    m = mv(mov, dz=dz, ang=a)
    row = []
    for k, o in obst.items():
        v = vol(m, o)
        worst[k] = max(worst[k], v)
        row.append("%s %.3f" % (k, v))
        if (dz, a) in ((0.0, -12.0), (0.0, -6.0), (0.0, -1.0), (0.0, 0.0)) and k != "drumtop":
            d = dist(m, o)
            if d < dmin[k][0]:
                dmin[k] = (d, (dz, a))
    log(FN, "step dz %5.2f ang %6.2f  overlap mm3: %s" % (dz, a, ", ".join(row)))
log(FN, "WORST overlap over the sweep (mm3): " + ", ".join("%s %.4f" % (k, v) for k, v in worst.items()))
log(FN, "SMALLEST distance, last 1 mm and the turn: " + ", ".join("%s %.3f at %s" % (k, d, w) for k, (d, w) in dmin.items()))
# which turning part is closest to the parts and to the base
for k in ("parts", "base_boltin", "tray", "pcb"):
    d, w = dmin[k]
    if w is None:
        continue
    for mk, ms in movers.items():
        log(FN, "   at %s: %s to %s %.3f" % (w, mk, k, dist(mv(ms, dz=w[0], ang=w[1]), obst[k])))

# bolt as a cam
log(FN, "BOLT CAM: push-in needed to clear the cap (mm; >1.6 = jams)")


def need(dz, a):
    c = mv(cap, dz=dz, ang=a)
    for i in range(0, 34):
        d = 0.05 * i
        if vol(c, bolt.translate(V(d, 0, 0))) < 1e-4:
            return d
    return 99.0


for dz in (3.0, 2.5, 2.0, 1.75, 1.5, 1.25, 1.0, 0.75, 0.5, 0.25, 0.0):
    log(FN, "  lowering dz %.2f at -12: push-in %.2f" % (dz, need(dz, -12.0)))
for a in (-11.0, -9.0, -6.0, -3.0, -1.0, -0.6, -0.4, -0.2, 0.0):
    log(FN, "  turning ang %.2f: push-in %.2f" % (a, need(0.0, a)))
# past home in both directions with the bolt out (bolt = first stop; keys 0.3 mm later)
for a in (0.1, 0.2, 0.3, 0.45, 0.6, 0.9):
    c = mv(cap, ang=a)
    log(FN, "  past home +%.2f deg (closing): bolt %.3f mm3, base %.3f mm3" % (a, vol(c, bolt), vol(c, base)))
for a in (-0.1, -0.2, -0.3, -0.45, -0.6):
    c = mv(cap, ang=a)
    log(FN, "  back from home %.2f deg (opening): bolt %.3f mm3, base %.3f mm3" % (a, vol(c, bolt), vol(c, base)))
# lift play when locked: cap moved up until it meets the keys; down until the plate meets... (no pads drawn)
for dz in (0.02, 0.05, 0.1):
    log(FN, "  locked, cap lifted %.2f: overlap with base %.3f mm3" % (dz, vol(mv(cap, dz=dz), base)))
for dz in (-0.1, -0.3, -0.6, -1.0):
    c = mv(cap, dz=dz)
    log(FN, "  locked, cap pressed down %.2f: base %.3f, tray %.3f, parts %.3f, pcb %.3f mm3" % (dz, vol(c, base), vol(c, obst["tray"]), vol(c, compn), vol(c, pcb)))
# sideways free play of the locked cap (bolt out): move in x and y until it touches the base
for ax, (ux, uy) in (("+x", (1, 0)), ("-x", (-1, 0)), ("+y", (0, 1)), ("-y", (0, -1)), ("+45", (0.7071, 0.7071))):
    free = None
    for i in range(1, 41):
        d = 0.025 * i
        if vol(mv(cap, dx=ux * d, dy=uy * d), base.fuse(bolt)) > 1e-3:
            free = d - 0.025
            break
    log(FN, "  locked cap: free sideways play toward %s = %.3f mm (until it meets base or bolt)" % (ax, free if free is not None else 1.0))

# one way only
log(FN, "ONE WAY ONLY: cap seated at angle a (relative to the right entry angle -12): overlap with the base")
bad = []
for i in range(0, 120):
    a = -12.0 + 3.0 * i
    v = vol(mv(cap, ang=a), base)
    if v < 0.01:
        bad.append(a)
log(FN, "  angles where the cap can seat (overlap < 0.01 mm3): %s" % bad)
log(FN, "done in %.0f s" % (time.time() - t0))
