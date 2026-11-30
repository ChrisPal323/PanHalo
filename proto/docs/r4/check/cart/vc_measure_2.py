"""V-cart independent check, part 2 (sections 7 to 9 of vc_measure.py, re-run after its section 7 stopped on an empty difference).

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
f = open(os.path.join(OUT, "vc_measure_2.txt"), "w")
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

r3 = {}
if os.path.isdir(R3B):
    for fn in os.listdir(R3B):
        if fn.endswith(".brep"):
            r3[fn[:-5]] = un(cq.Shape.importBrep(os.path.join(R3B, fn)))
L = {pn: p for pn, p in [(p.pn + " " + p.name, p) for p in parts if p.shape is not None]}
mine_keys = ["M-C10 cartridge-frame", "M-C11 cartridge-top-grid", "G11 cartridge-lip", "BP-05 pleat-pack", "BP-06 carbon-honeycomb", "BP-06 carbon-cloth-discs"]


def profile(shape, a, rmin=0.0):
    s = rot(shape, -a)
    pl = cq.Face.makePlane(400, 400, V(0, 0, 0), V(0, 1, 0))
    sec = s.intersect(pl)
    pts = sorted({(round(v.X, 3), round(v.Z, 3)) for v in sec.Vertices() if v.X > rmin})
    return pts, sec


def bbz(x):
    return (x.BoundingBox().zmin, x.BoundingBox().zmax) if x.Solids() else (float("nan"), float("nan"))


# ------------------------------------------------------------------ 7. r3 -> r4 differences of the cap and the basket
log(f, "\n== 7. r3 -> r4 boolean differences (r3 from the r3 worktree export)")
for pn, nm, s4 in (("M-C01", "cap", cap), ("M-K01", "basket", bk)):
    k = "%s__%s" % (pn, nm)
    if k not in r3:
        log(f, "  %s: no r3 export" % pn)
        continue
    s3 = r3[k]
    lost, gain = s3.cut(s4), s4.cut(s3)
    lb, gb_ = bbz(lost), bbz(gain)
    lr = max(rza((v.X, v.Y, v.Z))[0] for v in lost.Vertices()) if lost.Vertices() else 0
    lrm = min(rza((v.X, v.Y, v.Z))[0] for v in lost.Vertices()) if lost.Vertices() else 0
    gr = max(rza((v.X, v.Y, v.Z))[0] for v in gain.Vertices()) if gain.Vertices() else 0
    grm = min(rza((v.X, v.Y, v.Z))[0] for v in gain.Vertices()) if gain.Vertices() else 0
    log(f, "  %s: removed %.3f mm3 (z %.2f..%.2f, r %.2f..%.2f); added %.3f mm3 (z %.2f..%.2f, r %.2f..%.2f); mass r3 %.2f g -> r4 %.2f g" % (
        pn, lost.Volume(), lb[0], lb[1], lrm, lr, gain.Volume(), gb_[0], gb_[1], grm, gr, s3.Volume() * 2.7e-3, s4.Volume() * 2.7e-3))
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
json.dump(J, open(os.path.join(OUT, "vc_measure_2.json"), "w"), indent=1, default=str)
log(f, "\ndone %.0f s" % (time.time() - t0))
