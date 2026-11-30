"""V-cart independent check of the r4 cartridge package: measurements on a fresh build of the real solids.

    cd proto/docs/r4/check/cart && python3 vc_measure.py        -> vc_measure.txt, vc_measure.json (this folder)

Validity, shells (closed cavities), tool round trip, the frame's profile read from planar sections, wall thickness by ray
casting, every fit of the definition's table 2.2 (cold, measured; hot and worst computed from the measured cold value),
overlap and smallest distance of every cartridge part against every lower-lid part, flow sections (thin shells / slabs,
r4 and r3 by the same method), masses, height, spoke / tab / hook stresses from real cross-sections, r3 -> r4 boolean
differences of the cap and the basket. Writes nothing into the model folder.
"""
import json
import math
import os
import subprocess
import sys
import time

from vc_common import CAD, OUT, V, box, build_retry, disc_free_area, log, plane_section, ring, rot, rza, shell_free_area, vol, wall_thickness

import cadquery as cq  # noqa: E402

SCR = os.environ.get("VC_SCRATCH", "/tmp/claude-0/-home-user-PanHalo/80a5c16f-7489-518b-8071-7e48a3ca7124/scratchpad")
R3B = os.path.join(SCR, "r3brep")
f = open(os.path.join(OUT, "vc_measure.txt"), "w")
J = {}
t0 = time.time()
parts, D = build_retry()
log(f, "build %.0f s" % (time.time() - t0))
from params import P  # noqa: E402
Q = P["r4_lid"]
rd = P["nut_rot"]
by = {}
for p in parts:
    by.setdefault(p.pn, []).append(p)


def one(pn, name=None):
    return [p for p in by[pn] if name is None or p.name == name][0]


un = lambda s: rot(s, -rd)  # noqa: E731   lid placement -> cap frame (0 deg spoke on +x)
cap, bk = un(one("M-C01").shape), un(one("M-K01").shape)
c10, c11, g11 = un(one("M-C10").shape), un(one("M-C11").shape), un(one("G11").shape)
pack = un(one("BP-05").shape)
honey, cloth = un(one("BP-06", "carbon-honeycomb").shape), un(one("BP-06", "carbon-cloth-discs").shape)
mesh = un(one("BP-28").shape)
CART = [("M-C10", c10), ("M-C11", c11), ("G11", g11), ("BP-05", pack), ("BP-06 honeycomb", honey), ("BP-06 cloth", cloth)]

# ------------------------------------------------------------------ 1. validity, shells, volumes, masses
log(f, "\n== 1. validity (lid placement), shells per solid (a closed cavity shows as a 2nd shell), volume, mass")
J["parts"] = {}
for p in parts:
    if p.shape is None:
        continue
    s = p.shape
    sh = [len(x.Shells()) for x in s.Solids()]
    J["parts"][p.pn + " " + p.name] = dict(n=len(s.Solids()), valid=s.isValid(), shells=max(sh) if sh else 0, vol=s.Volume(), mass=p.mass(),
                                          process=p.process, asm_with=p.asm_with, asm_step=p.asm_step)
    log(f, "  %-7s %-22s solids %2d valid %-5s max shells %d  vol %10.2f mm3  mass %7.2f g  %-8s asm_with %-8s step %s" % (
        p.pn, p.name, len(s.Solids()), s.isValid(), max(sh) if sh else 0, s.Volume(), p.mass(), p.process, p.asm_with, p.asm_step))
tools = D["lid_tools"]["variants"]
for k, p in tools.items():
    s = p.shape
    log(f, "  tool %-7s %-22s solids %d valid %s shells %s vol %.1f  process %s" % (p.pn, p.name, len(s.Solids()), s.isValid(),
                                                                                [len(x.Shells()) for x in s.Solids()], s.Volume(), p.process))
from review.r4_tools import roundtrip  # noqa: E402
rt = roundtrip(list(tools.values()), outdir=os.path.join(SCR, "rt_tools"), verbose=False)
J["tool_roundtrip"] = [list(r) for r in rt]
for r in rt:
    log(f, "  round trip tool %s %s: solids %d valid %s vol %.2f -> %.2f ok %s" % (r[0], r[1], r[3], r[4], r[5], r[6], r[7]))

# ------------------------------------------------------------------ 2. the frame's profile from planar sections
log(f, "\n== 2. M-C10 profile read from planar sections through the axis (cap frame; vertices r, z)")


def profile(shape, a, rmin=0.0):
    s = rot(shape, -a)
    pl = cq.Face.makePlane(400, 400, V(0, 0, 0), V(0, 1, 0))
    sec = s.intersect(pl)
    pts = sorted({(round(v.X, 3), round(v.Z, 3)) for v in sec.Vertices() if v.X > rmin})
    return pts, sec


for a, nm in ((45.0, "45 deg (ring, cup, between spokes)"), (0.0, "0 deg (spoke)"), (90.0, "90 deg (tab)")):
    pts, sec = profile(c10, a)
    log(f, "  %s: %d faces, %d vertices" % (nm, len(sec.Faces()), len(pts)))
    log(f, "   " + " ".join("(%.2f,%.2f)" % p for p in pts))
    J["profile_%d" % a] = pts

# ------------------------------------------------------------------ 3. wall thickness (ray method)
log(f, "\n== 3. smallest wall by ray casting (exit face roughly opposite: walls, not corners)")
J["walls"] = {}
for nm, s, lim in (("M-C10", c10, 1.0), ("M-C11", c11, 1.0),
                   ("M-K01 band region r73-76 z-28..-24", bk.intersect(ring(73.0, 76.5, -28.5, -23.5)), 0.8),
                   ("M-C01 chimney top r32-36 z5..8.3", cap.intersect(ring(32.0, 36.5, 5.0, 8.4)), 0.8)):
    w = wall_thickness(s)
    w.sort(key=lambda t: t[0])
    below = [t for t in w if t[0] < lim - 0.01]
    J["walls"][nm] = dict(n=len(w), min=w[0][0] if w else None, below=len(below), worst=[(round(t, 3),) + tuple(round(x, 2) for x in rza(c)) for t, c in w[:12]])
    log(f, "  %-38s rays %5d  min %.3f  below %.1f: %d" % (nm, len(w), w[0][0] if w else -1, lim, len(below)))
    seen = []
    for t, c in w[:400]:
        r_, a_, z_ = rza(c)
        key = (round(r_), round(a_ / 5), round(z_))
        if key in seen:
            continue
        seen.append(key)
        log(f, "     t %.3f at r %.2f, %.1f deg, z %.2f" % (t, r_, a_, z_))
        if len(seen) >= 12:
            break

# ------------------------------------------------------------------ 4. overlaps and smallest distances, installed (lid placement)
log(f, "\n== 4. installed: overlap volume and smallest distance of every cartridge part to every lower-lid part")
L = {pn: p for pn, p in [(p.pn + " " + p.name, p) for p in parts if p.shape is not None]}
mine_keys = ["M-C10 cartridge-frame", "M-C11 cartridge-top-grid", "G11 cartridge-lip", "BP-05 pleat-pack", "BP-06 carbon-honeycomb", "BP-06 carbon-cloth-discs"]
J["installed"] = {}
worst = 0.0
for i, a in enumerate(mine_keys):
    sa = L[a].shape
    for b, pb in L.items():
        if b == a or (b in mine_keys and mine_keys.index(b) < i):
            continue
        if pb.group not in ("lid",) and pb.owner not in ("lid",):
            continue
        sb = pb.shape
        bba, bbb = sa.BoundingBox(), sb.BoundingBox()
        if bba.xmax < bbb.xmin - 5 or bbb.xmax < bba.xmin - 5 or bba.zmax < bbb.zmin - 5 or bbb.zmax < bba.zmin - 5:
            continue
        v = vol(sa, sb)
        d = sa.distance(sb)
        worst = max(worst, v)
        J["installed"][a + " / " + b] = (v, d)
        if d < 3.0 or v > 1e-4:
            log(f, "  %-26s / %-30s overlap %9.4f mm3  distance %.3f" % (a, b, v, d))
log(f, "  largest overlap %.4f mm3" % worst)

# ------------------------------------------------------------------ 5. the fits of table 2.2, measured all round (cold), hot and worst computed
log(f, "\n== 5. fits (cold, measured all round by smallest distance between the two faces' regions); hot 104 C and worst computed")
A_AL, A_PA, A_PA_HI, DT = 23.6e-6, 110e-6, 150e-6, 84.0


def dist(a, ra, za, b, rb, zb):
    x = a.intersect(ring(ra[0], ra[1], za[0], za[1]))
    y = b.intersect(ring(rb[0], rb[1], zb[0], zb[1]))
    return x.distance(y)


fits = []


def fit(nm, cold, r_al, r_pa, tol_pa, tol_al, radial=True, note=""):
    if radial:   # nylon inside aluminium: the gap closes hot by (a_pa r_pa - a_al r_al) dT
        hot = cold - (A_PA * r_pa - A_AL * r_al) * DT
        worst = cold - tol_pa - tol_al - (A_PA_HI * (r_pa + tol_pa) - A_AL * r_al) * DT
    else:        # axial: nylon length r_pa against aluminium length r_al
        hot = cold - (A_PA * r_pa - A_AL * r_al) * DT
        worst = cold - tol_pa - tol_al - (A_PA_HI * r_pa - A_AL * r_al) * DT
    fits.append(dict(fit=nm, cold=round(cold, 3), hot=round(hot, 3), worst=round(worst, 3), note=note))
    log(f, "  %-62s cold %6.3f  hot %6.3f  worst %6.3f   %s" % (nm, cold, hot, worst, note))


fit("ribs to the skirt bore r 70.85", dist(c10, (68.5, 69.2), (-24.8, -21.7), cap, (70.5, 71.4), (-26.8, -21.6)), 70.85, 69.0, 0.21, 0.0,
    note="tol: print +0.21 on r (0.3 % of 138); bore +0.05/0 opens it")
fit("ring wall to the skirt bore", dist(c10, (68.3, 68.45), (-31.0, -24.8), cap, (70.5, 71.4), (-27.0, -21.6)), 70.85, 68.4, 0.21, 0.0)
fit("flange r 72.5 to the basket's bore r 73.65", dist(c10, (72.0, 72.6), (-31.1, -29.4), bk, (73.4, 74.2), (-31.0, -26.0)), 73.65, 72.5, 0.22, 0.0,
    note="bore 147.3 +0.1/0 opens it")
fit("tab outer face to the ledge's inner edge r 71.0", dist(c10, (69.0, 69.9), (-35.4, -31.02), bk, (70.9, 71.6), (-32.3, -30.9)), 71.0, 69.85, 0.21, 0.0)
fit("tab / hook to the basket (any face below)", min(dist(c10, (65.4, 69.9), (-35.4, -31.02), bk, (60, 74), (-40, -31.06)), 99), 5.8, 5.8, 0.3, 0.0, radial=False,
    note="axial: frame 4.3 below the flange vs aluminium")
fit("cup to the chimney bore r 33.75", dist(c10, (32.9, 33.3), (-13.0, 4.0), cap, (33.6, 34.2), (-13.0, 4.0)), 33.75, 33.25, 0.15, 0.15,
    note="bore dia 67.5 untoleranced on the M-C01 spec: ISO 2768-m +-0.3 -> 0.15 on r")
ringtop = c10.intersect(ring(67.25, 68.35, -21.6, -21.2)).BoundingBox().zmax
roof = cap.intersect(ring(67.7, 68.3, -21.2, -20.0)).BoundingBox().zmin
fit("ring top to the cap's inner roof (axial up stop)", roof - ringtop, 9.6, 9.6, 0.3, 0.05, radial=False, note="ring 9.6 high +-0.3")
cuptop = c10.intersect(ring(32.3, 33.2, 3.0, 6.0)).BoundingBox().zmax
stops = cap.intersect(ring(29.0, 33.7, 4.0, 9.0))
fit("cup top to the plug stops (axial)", stops.BoundingBox().zmin - cuptop, 37.0, 35.95, 0.3, 0.1, radial=False, note="stop underside +-0.1 on the spec")
fl_top = c10.intersect(ring(70.0, 72.4, -30.0, -29.0)).BoundingBox().zmax
sk_end = cap.intersect(ring(71.0, 72.9, -28.5, -26.0)).BoundingBox().zmin
fit("flange top to the skirt's end face (fingernail slot, axial)", sk_end - fl_top, 4.0, 1.5, 0.3, 0.1, radial=False)
fl_bot = c10.intersect(ring(71.1, 72.4, -31.5, -30.0)).BoundingBox().zmin
ledge = bk.intersect(ring(71.1, 72.4, -32.5, -30.5)).BoundingBox().zmax
log(f, "  flange underside above the ledge top: %.3f (it lies on it: frame floats %.3f to %.3f axially)" % (fl_bot - ledge, fl_bot - ledge, fl_bot - ledge + roof - ringtop))
lap = 72.5 - bk.intersect(ring(70.5, 73.0, -31.2, -31.0)).BoundingBox().xmin if False else None
ledge_in = min(rza((v.X, v.Y, v.Z))[0] for v in bk.intersect(ring(70.0, 73.6, -31.2, -31.0)).Vertices())
log(f, "  flange overlap on the ledge (ledge inner r %.3f): %.3f; at the worst print (-0.22 on r): %.3f" % (ledge_in, 72.5 - ledge_in, 72.5 - 0.22 - ledge_in))
sp_cap = []
for r in [35.6 + 0.5 * k for k in range(62)]:
    if r > 66.5:
        break
    sp = c10.intersect(box(r - 0.01, r + 0.01, -1.0, 1.0, -21.0, -13.0))
    cp = cap.intersect(box(r - 0.01, r + 0.01, -1.0, 1.0, -21.0, -10.0))
    if sp.Solids() and cp.Solids():
        sp_cap.append((cp.BoundingBox().zmin - sp.BoundingBox().zmax, r))
sp_all = c10.intersect(ring(35.3, 66.5, -21.0, -13.5))
log(f, "  spokes to the cap's underside: smallest vertical %.3f at r %.1f; smallest normal distance %.3f" % (min(sp_cap)[0], min(sp_cap)[1], sp_all.distance(cap)))
J["fits"] = fits
J["spoke_cap"] = (min(sp_cap), sp_all.distance(cap))
lip_d = g11.distance(cap)
log(f, "  lip G11 as drawn to the cap: %.3f (drawn folded, contact gap); developed outer r %.3f -> squeeze %.3f on the bore r %.3f" % (
    lip_d, D["lid_cartridge"]["cart"]["lip_r_dev"], D["lid_cartridge"]["cart"]["lip_r_dev"] - P["skirt"][1] / 2, P["skirt"][1] / 2))
gb = g11.BoundingBox()
log(f, "  lip G11 bounding box z %.3f..%.3f, r max %.3f; tip point %s" % (gb.zmin, gb.zmax, gb.xmax, D["lid_cartridge"]["cart"]["lip_tip"]))
bore_end = min(v.Z for v in cap.intersect(ring(70.8, 70.9, -28.0, -25.0)).Vertices())
log(f, "  skirt bore at r 70.85 reaches down to z %.3f (the bore's straight part ends before the edge round)" % bore_end)

# ------------------------------------------------------------------ 6. flow sections (same method on r4 and r3)
log(f, "\n== 6. flow sections, thin shells and slabs on the real solids (cm2)")
obst4 = [cap, c10, pack, c11, honey, cloth, g11]
r3 = {}
if os.path.isdir(R3B):
    for fn in os.listdir(R3B):
        if fn.endswith(".brep"):
            r3[fn[:-5]] = un(cq.Shape.importBrep(os.path.join(R3B, fn)))
    log(f, "  r3 parts read back from the r3 worktree export: %d" % len(r3))
obst3 = [s for k, s in r3.items() if k.split("__")[0] in ("M-C01", "M-C04", "BP-05", "BP-06", "G7", "G8")]


def cap_floor(capshape, r):
    x = capshape.intersect(ring(r - 0.05, r + 0.05, -21.0, 9.0))
    return x.BoundingBox().zmin if x.Solids() else None


J["flow"] = []
for r in (32.2, 33.31, 34.0, 35.0, 35.6, 36.5, 38.0, 40.0, 42.0, 45.0, 50.0, 55.0, 60.0, 64.0):
    z1 = -13.75 if r < 35.25 else cap_floor(cap, r)
    a4, g4 = shell_free_area(obst4, r, -21.0, z1)
    row = dict(r=r, z=(-21.0, z1), r4=round(a4, 3), gross=round(g4, 3))
    if obst3:
        z13 = -13.75 if r < 35.25 else cap_floor(r3["M-C01__cap"], r)
        a3, g3 = shell_free_area(obst3, r, -21.0, z13)
        row["r3"] = round(a3, 3)
    J["flow"].append(row)
    log(f, "  clean plenum shell r %5.2f z %.2f..%.2f: r4 %.2f (gross %.2f)%s" % (r, -21.0, z1, a4, g4, ("   r3 %.2f  (%+.1f %%)" % (row["r3"], 100 * (a4 / row["r3"] - 1))) if "r3" in row else ""))
c0 = Q["c10_cup_r"][0]
for nm, z in (("floor grid (mid-thickness)", -13.25), ("top grid (mid-thickness)", 4.35 + 0.03), ("carbon face (honeycomb mid-height)", -4.5)):
    a, g = disc_free_area([c10, c11], c0, z)
    log(f, "  %-36s disc r %.2f at z %.2f: open %.2f of %.2f" % (nm, c0, z, a, g))
    J["flow"].append(dict(what=nm, open=round(a, 3), gross=round(g, 3)))
# what the air leaving the cup's top grid meets: the plug stops (slab between the grid and the chimney top)
a, g = disc_free_area([cap], 33.7, 6.5)
log(f, "  slab z 6.5 inside the chimney (plug stops), r < 33.7: open %.2f of %.2f" % (a, g))
# the dirty side: shells between the basket and the pack's dirty face, r 40 to 67 (r3 the same method)
for r in (45.0, 50.0, 55.0, 60.0, 62.0, 64.0, 66.0):
    x = bk.intersect(ring(r - 0.05, r + 0.05, -45.0, -31.0))
    zb = x.BoundingBox().zmax if x.Solids() else -45.0
    a4, g4 = shell_free_area([bk, c10, pack, mesh], r, zb, -31.0)
    s3 = ""
    if r3:
        o3 = [s for k, s in r3.items() if k.split("__")[0] in ("M-K01", "M-C04", "BP-05", "BP-28")]
        a3, _ = shell_free_area(o3, r, zb, -31.0)
        s3 = "   r3 %.2f" % a3
    log(f, "  dirty plenum shell r %4.1f z %.2f..-31.0: r4 %.2f (gross %.2f)%s" % (r, zb, a4, g4, s3))

# ------------------------------------------------------------------ 7. r3 -> r4 differences of the cap and the basket
log(f, "\n== 7. r3 -> r4 boolean differences (r3 from the r3 worktree export)")
for pn, nm, s4 in (("M-C01", "cap", cap), ("M-K01", "basket", bk)):
    k = "%s__%s" % (pn, nm)
    if k not in r3:
        log(f, "  %s: no r3 export" % pn)
        continue
    s3 = r3[k]
    lost, gain = s3.cut(s4), s4.cut(s3)
    lb, gb_ = lost.BoundingBox(), gain.BoundingBox()
    lr = max(rza((v.X, v.Y, v.Z))[0] for v in lost.Vertices()) if lost.Vertices() else 0
    lrm = min(rza((v.X, v.Y, v.Z))[0] for v in lost.Vertices()) if lost.Vertices() else 0
    gr = max(rza((v.X, v.Y, v.Z))[0] for v in gain.Vertices()) if gain.Vertices() else 0
    grm = min(rza((v.X, v.Y, v.Z))[0] for v in gain.Vertices()) if gain.Vertices() else 0
    log(f, "  %s: removed %.3f mm3 (z %.2f..%.2f, r %.2f..%.2f); added %.3f mm3 (z %.2f..%.2f, r %.2f..%.2f); mass r3 %.2f g -> r4 %.2f g" % (
        pn, lost.Volume(), lb.zmin, lb.zmax, lrm, lr, gain.Volume(), gb_.zmin, gb_.zmax, grm, gr, s3.Volume() * 2.7e-3, s4.Volume() * 2.7e-3))
lead = cap.intersect(ring(33.0, 36.0, 6.0, 8.3))
pts = sorted({(round(rza((v.X, v.Y, v.Z))[0], 3), round(v.Z, 3)) for v in profile(cap, 15.0)[1].Vertices() if 33.0 < v.X < 36.0 and v.Z > 5.0})
log(f, "  cap chimney top, section at 15 deg, vertices (r, z) above z 5: %s" % pts)
J["chimney_top"] = pts

# ------------------------------------------------------------------ 8. masses, height
log(f, "\n== 8. masses and height")
for k in mine_keys + ["M-C01 cap", "M-K01 basket"]:
    log(f, "  %-28s %.2f g" % (k, L[k].mass()))
hz = subprocess.run([sys.executable, "params.py"], cwd=CAD, capture_output=True, text=True)
hl = [l_ for l_ in hz.stdout.splitlines() if "height" in l_.lower()]
log(f, "  python3 params.py exit %d; %s" % (hz.returncode, " | ".join(hl[:3])))
J["height"] = hl[:3]

# ------------------------------------------------------------------ 9. strength from real sections
log(f, "\n== 9. strength from cross-sections cut from M-C10 (cap frame; the 0 deg spoke on +x)")
spoke = c10.intersect(box(33.0, 64.6, -6.0, 6.0, -21.0 + 1e-3, 0.0))     # spoke above the pack's tips, without the web and cup
secs = []
for k in range(0, 63):
    x = 33.30 + 0.5 * k
    if x > 64.45:
        x = 64.45
    s = plane_section(spoke, x)
    if s:
        secs.append((x, s))
    if x >= 64.45:
        break
log(f, "  spoke sections (x, A mm2, depth zmin..zmax, width, I_bend mm4, Z_min mm3):")
for x, s in secs[::4] + [secs[-1]]:
    c = max(s["zmax"] - s["zc"], s["zc"] - s["zmin"])
    log(f, "    r %.2f  A %.2f  z %.2f..%.2f (%.2f)  w %.2f  I %.2f  Z %.2f" % (x, s["A"], s["zmin"], s["zmax"], s["zmax"] - s["zmin"], s["ymax"] - s["ymin"], s["Iy"], s["Iy"] / c))
# guided (cup end, x0) - fixed (web end, x1) beam, load F at the cup end; M(x) = M0 - F (x - x0); slope continuity: int M / EI = 0
xs = [x for x, _ in secs]
Is = [s["Iy"] for _, s in secs]
cs = [max(s["zmax"] - s["zc"], s["zc"] - s["zmin"]) for _, s in secs]
x0 = xs[0]
i1 = sum((xs[i + 1] - xs[i]) * 0.5 * (1 / Is[i] + 1 / Is[i + 1]) for i in range(len(xs) - 1))
ix = sum((xs[i + 1] - xs[i]) * 0.5 * ((xs[i] - x0) / Is[i] + (xs[i + 1] - x0) / Is[i + 1]) for i in range(len(xs) - 1))
m0_per_F = ix / i1


def spoke_stress(F_spoke):
    best = (0, 0)
    for x, I, c in zip(xs, Is, cs):
        M = abs(m0_per_F * F_spoke - F_spoke * (x - x0))
        s = M * c / I
        if s > best[0]:
            best = (s, x)
    return best


J["strength"] = {}
m_cup = (honey.Volume() * 0.3e-3 + cloth.Volume() * 2.4e-3 + c11.Volume() * 1.01e-3 + c10.intersect(ring(0, 33.3, -14.0, 6.0)).Volume() * 1.01e-3)
cases = [("10 N push on the cup (hand, 20 C)", 10.0 / 3, 16.0, "definition 8.1: 6.8 MPa; limit a third of 48 MPa"),
         ("30 N thumb on the cup (20 C)", 30.0 / 3, 48.0, "definition 20.5 MPa; breaks at 48"),
         ("cup + carbon %.0f g x 3 (shock, 110 C)" % m_cup, m_cup * 9.81e-3 * 3 / 3, 12.0, "brief 10.15 shock limit"),
         ("cup + carbon x 1 (long term, 110 C)", m_cup * 9.81e-3 / 3, 3.0, "brief 10.15 long-term limit"),
         ("pack + carbon pressure, filter due 191 Pa on the pack + 35 Pa carbon, all on the spokes (long, 110 C)",
          (191e-6 * math.pi * 64.5 ** 2 + 35e-6 * math.pi * 32.25 ** 2) / 3, 3.0, "conservative: the potting carries part")]
for nm, F, lim, note in cases:
    s, x = spoke_stress(F)
    J["strength"][nm] = dict(F_spoke=F, stress=s, at=x, limit=lim)
    log(f, "  spoke, %-70s F/spoke %.3f N -> %.2f MPa at r %.1f (limit %.0f)  %s" % (nm, F, s, x, lim, note))
log(f, "  (guided-fixed beam over r %.2f..%.2f with the real I(r); moment at the cup %.3f x F x L)" % (xs[0], xs[-1], m0_per_F / (xs[-1] - x0)))
# tab and hook
for zc, nm in ((-31.3, "tab just under the flange (root)"), (-33.2, "tab at the hook's root (z -33.2)")):
    pl = cq.Face.makePlane(400, 400, V(0, 0, zc), V(0, 0, 1))
    sec = c10.intersect(box(60.0, 72.0, -10.0, 10.0, -36.0, -30.9) if False else rot(box(60.0, 72.0, -10.0, 10.0, -36.0, -30.9), 90.0)).intersect(pl)
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    g = GProp_GProps()
    for fc in sec.Faces():
        gg = GProp_GProps()
        BRepGProp.SurfaceProperties_s(fc.wrapped, gg)
        g.Add(gg)
    A_ = g.Mass()
    cy = g.CentreOfMass().Y()                    # tab at 90 deg: radius = y
    Ir = g.MatrixOfInertia().Value(1, 1)         # plane z = const: I_xx = int (y - yc)^2 dA: bending by a radial moment (tab at 90 deg: y = radius)
    bb = sec.BoundingBox()
    c_in, c_out = cy - bb.ymin, bb.ymax - cy
    log(f, "  %s: A %.2f mm2, radial extent %.2f..%.2f (centroid r %.2f), width %.2f, I %.2f mm4" % (nm, A_, bb.ymin, bb.ymax, cy, bb.xmax - bb.xmin, Ir))
    for Fn, lab, lim in ((25.5 * 3, "pull 51 N on two tabs x 3 (definition), fingernail at r 66.25", 12.0), (25.5, "the same x 1 (a normal pull, 20 C)", 16.0)):
        e = cy - 66.25
        s_in = Fn / A_ + Fn * e * c_in / Ir
        s_out = Fn / A_ - Fn * e * c_out / Ir
        J["strength"]["%s, %s" % (nm, lab)] = dict(inner=s_in, outer=s_out)
        log(f, "     %-62s tension %.2f + bending (e %.2f): inner face %.2f MPa, outer face %.2f MPa (limit %.0f)" % (lab, Fn / A_, e, s_in, s_out, lim))
    if zc > -32:
        arm = zc - (-35.3)
        s_p = 30.0 * arm * max(c_in, c_out) / Ir
        log(f, "     radial pinch 10 N x 3 at the tab's tip (arm %.1f): %.2f MPa (definition 8.8; limit 12)" % (arm, s_p))
        J["strength"]["tab pinch"] = s_p
# hook lip as a cantilever: section at r 66.95 (its root on the tab), load 26 N x 3 at mid reach
plh = cq.Face.makePlane(400, 400, V(0, 66.5, 0), V(0, 1, 0))
hs = c10.intersect(rot(box(60.0, 72.0, -10.0, 10.0, -36.0, -32.0), 90.0)).intersect(plh)
g = GProp_GProps()
for fc in hs.Faces():
    gg = GProp_GProps()
    BRepGProp.SurfaceProperties_s(fc.wrapped, gg)
    g.Add(gg)
bb = hs.BoundingBox()
Ih = g.MatrixOfInertia().Value(1, 1)       # plane y = const: I_xx = int (z - zc)^2 dA
zc_ = g.CentreOfMass().Z()
ch = max(bb.zmax - zc_, zc_ - bb.zmin)
for Fn, lab in ((78.0, "26 N on one hook x 3"), (26.0, "26 N x 1")):
    s_h = Fn * 0.75 * ch / Ih
    log(f, "  hook lip at r 66.5 (moment of its root r 67.0): A %.2f, z %.2f..%.2f, width %.2f; %s at 0.75 reach: %.2f MPa (definition 6.1)" % (g.Mass(), bb.zmin, bb.zmax, bb.xmax - bb.xmin, lab, s_h))
J["walltime"] = time.time() - t0
json.dump(J, open(os.path.join(OUT, "vc_measure.json"), "w"), indent=1, default=str)
log(f, "\ndone %.0f s" % (time.time() - t0))
