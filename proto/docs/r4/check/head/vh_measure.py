"""V-head: static measurements on the built solids (cache): overlaps, fits, closure, bolt, release, sections for strength,
tool access, masses. Results in vh_measure.txt."""
import math
import time

import cadquery as cq

import os  # noqa: E402
from vh_common import OUT  # noqa: E402
from vh_common import (V, box, cyl, dist, face_inertia, index, inside, load, log, mv, pol, radial_extent, sector, vertical_extent, vol)

FN = "vh_measure.txt"
open(os.path.join(OUT, FN), "w").close()
t0 = time.time()
idx = index()
K = {r["key"]: r for r in idx}
L = load
cap, btn, segs, cover = L("M-G02:head-cap"), L("M-G03:button"), L("M-G08:window-segments"), L("M-G07:usb-cover")
base, bolt, tray, plate = L("M-G01:head-base"), L("M-G09:latch-bolt"), L("M-G06:light-tray"), L("M-G05:spreader-plate")
bolt_in = load("bolt_in")
hb = K["M-E01:head-board"]
subs = [(n, load(k)) for n, k in hb["sub_names"]]
pcb = next(s for n, s in subs if "board" in n)
comps = [(n, s) for n, s in subs if "board" not in n]
J4 = next(s for n, s in comps if "J4" in n)
pack = L("BP-52:pack")
dt = L("M-T01:drum-top")

SKIP12 = os.environ.get("SKIP12") == "1"
# ------------------------------------------------------------------ 1. static overlaps
if SKIP12:
    log(FN, "(sections 1 and 2 keys: see vh_measure_part1.txt)")
head = ["M-G01:head-base", "M-G09:latch-bolt", "M-G02:head-cap", "M-G03:button", "M-G06:light-tray", "M-G08:window-segments", "M-G07:usb-cover",
        "M-G05:spreader-plate", "BP-56:sponge-disc", "BP-57:head-silicone-ring", "BP-52:pack", "M-S02:floor-spacer", "BP-57:floor-washers",
        "BP-16:collar-screws", "BP-71:post-inserts", "BP-59:tray-screws"]
neigh = ["M-T01:drum-top", "BP-70:collar-inserts", "BP-54:head-cable", "BP-55:supply-wires", "BP-52:pack-wires", "BP-55:J3-wire-link"]
S = {k: L(k) for k in head + neigh}
allowed = [{"BP-71", "M-G01"}, {"BP-59", "BP-71"}, {"BP-16", "BP-70"}, {"BP-16", "M-S02"}, {"BP-70", "M-T01"}]
log(FN, "1. STATIC OVERLAPS (mm3), every pair over 0.001 (screw-in-insert and insert-in-boss pairs marked 'by design')")
ks = head + neigh
for i, a in enumerate(ks if not SKIP12 else []):
    for b in ks[i + 1:]:
        if a in neigh and b in neigh:
            continue
        v = vol(S[a], S[b])
        if v > 1e-3:
            tag = "by design" if {a.split(":")[0], b.split(":")[0]} in allowed else "FAULT?"
            log(FN, "   %-28s / %-28s %.4f  %s" % (a, b, v, tag))
worst = []
for k in (head if not SKIP12 else []):
    for n, s in comps:
        v = vol(S[k], s)
        if v > 1e-4:
            worst.append("%s/%s %.4f" % (k, n, v))
    v = vol(S[k], pcb)
    if v > 1e-4:
        worst.append("%s/PCB %.4f" % (k, v))
log(FN, "   head parts vs board components and bare board: %s" % (worst or "none"))

# ------------------------------------------------------------------ 2. closure measured on the solids
log(FN, "2. CLOSURE")
KD = (54.5, 131.0, 229.0, 305.5)
for Kd in (KD if not SKIP12 else []):
    # key tip radius at mid key height, pad inner face (lip) radius under the key, lip top and key underside at r 37.75 and 38.8
    tip = radial_extent(base, Kd, 46.0, 39.5, 37.0, step=0.002)
    lip_in = radial_extent(cap, Kd, 40.0, 36.5, 39.5, step=0.002)
    kz_root = vertical_extent(base, 37.75, Kd, 40.0, 44.0, step=0.002)
    kz_tip = vertical_extent(base, 38.80, Kd, 40.0, 44.0, step=0.002)
    lz_root = vertical_extent(cap, 37.75, Kd, 43.5, 39.5, step=0.002)
    lz_tip = vertical_extent(cap, 38.80, Kd, 43.5, 39.5, step=0.002)
    pocket_floor = radial_extent(cap, Kd, 46.0, 38.2, 40.5, step=0.002)
    skin = 40.0 - pocket_floor if pocket_floor else -1
    log(FN, "   key %5.1f: tip r %.3f, lip inner r %.3f -> hooked overlap %.3f; key underside z %.3f (r 37.75) / %.3f (r 38.80) drop %.3f = %.1f deg; lip top %.3f / %.3f; gap %.3f / %.3f; pocket floor r %.3f -> skin %.3f"
        % (Kd, tip, lip_in, tip - lip_in, kz_root, kz_tip, kz_root - kz_tip, math.degrees(math.atan((kz_root - kz_tip) / 1.05)), lz_root, lz_tip,
           kz_root - lz_root, kz_tip - lz_tip, pocket_floor, skin))
    # lip overlap along the key's width (the helix): sample 5 angles across the key
    w = []
    for da in (-5.5, -3.0, 0.0, 3.0, 5.5):
        kz = vertical_extent(base, 38.0, Kd + da, 40.0, 44.0, step=0.005)
        lz = vertical_extent(cap, 38.0, Kd + da, 43.5, 39.0, step=0.005)
        w.append("%+.1f:%s" % (da, "%.3f" % (kz - lz) if kz and lz else "-"))
    log(FN, "      key-to-lip gap across the key (deg from centre: mm) %s" % " ".join(w))
# cap wall / pads to the rim wall all round (radial gap at z 42.0 and 44.0; 1 deg steps)
log(FN, "   radial gap cap-to-base at z 40.0 / 42.0 / 44.0 (smallest over each 10 deg arc, 1 deg steps; '-' = no base there)")
rows = []
for a10 in ([] if SKIP12 else range(0, 360, 30)):
    g = {40.0: 9, 42.0: 9, 44.0: 9}
    for a in (a10 + 5, a10 + 15, a10 + 25):
        for z in g:
            rc = radial_extent(cap, a, z, 36.8, 40.5, step=0.01)
            rb = radial_extent(base, a, z, 39.5, 30.0, step=0.01)
            if rc and rb and rb < rc:
                g[z] = min(g[z], rc - rb)
    rows.append("%3d-%3d: %s" % (a10, a10 + 30, " / ".join("%.2f" % g[z] if g[z] < 9 else "-" for z in sorted(g))))
for i in range(0, len(rows), 4):
    log(FN, "      " + "   ".join(rows[i:i + 4]))
# shadow line all round
sl = []
for a in (0, 90, 180, 300):
    zc = vertical_extent(cap, 39.8, a, 38.0, 41.0, step=0.002)
    zf = vertical_extent(base, 39.8, a, 39.5, 36.0, step=0.002)
    if zc and zf:
        sl.append(zc - zf)
log(FN, "   shadow line cap bottom to foot top at r 39.8, every 15 deg: min %.3f max %.3f" % (min(sl), max(sl)))
ft = []
for r in (36.0, 37.0, 38.0, 38.5, 39.0, 39.5, 39.8):
    zt = vertical_extent(base, r, 0.0, 39.5, 35.0, step=0.002)
    zb = vertical_extent(base, r, 0.0, 35.0, 39.5, step=0.002)
    ft.append("r %.1f: %.2f" % (r, (zt - zb) if zt and zb else -1))
log(FN, "   foot thickness at 0 deg: " + ", ".join(ft))

# ------------------------------------------------------------------ 3. bolt
log(FN, "3. BOLT")
bb = bolt.BoundingBox()
log(FN, "   bolt bbox x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f, volume %.1f mm3" % (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax, bolt.Volume()))
# slot: y extent of the cap's slot at r 38.5, z 45
yl = [y * 0.005 for y in range(-700, 701) if not inside(cap, -38.5, y * 0.005, 45.0)]
log(FN, "   cap slot at r 38.5 z 45: y %.3f..%.3f (width %.3f); bolt width %.3f -> flank gaps %.3f / %.3f" % (min(yl), max(yl), max(yl) - min(yl), bb.ymax - bb.ymin, min(yl) - bb.ymin * -1 * -1 if False else bb.ymin - min(yl), max(yl) - bb.ymax))
sf = radial_extent(cap, 180.0, 45.0, 37.8, 40.5, step=0.002)
log(FN, "   slot floor r %.3f; bolt tip r %.3f -> %.3f; skin outside the slot %.3f" % (sf, -bb.xmin, sf + bb.xmin, 40.0 - sf))
zs0 = vertical_extent(cap, 38.4, 180.0, 39.0, 52.0, step=0.005, want="first_out")
zs1 = vertical_extent(cap, 38.4, 180.0, 52.0, 39.0, step=0.005, want="first_out")
log(FN, "   slot z %.3f..%.3f; bolt z %.3f..%.3f" % (zs0, zs1, bb.zmin, bb.zmax))
# engaged flank area: bolt flank (y = +-2.5) inside the slot's flank (r 37.7..sf, z zs0..zs1)
fl = bolt.intersect(box(-45, -30, bb.ymax - 0.05, bb.ymax, 30, 60)).intersect(cyl(sf, zs0, zs1).cut(cyl(37.7, 30, 60)))
A_fl = fl.Volume() / 0.05
log(FN, "   engaged flank area (bolt face inside r 37.70..%.2f, z of the slot): %.2f mm2" % (sf, A_fl))
gl = [y * 0.005 for y in range(-700, 701) if not inside(base, -35.0, y * 0.005, 45.0)]
log(FN, "   guide pocket at r 35.0 z 45: y %.3f..%.3f -> flank gaps %.3f / %.3f" % (min(gl), max(gl), bb.ymin - min(gl), max(gl) - bb.ymax))
log(FN, "   bolt to cap %.3f, bolt to base %.3f, bolt pushed in to cap %.3f" % (dist(bolt, cap), dist(bolt, base), dist(bolt_in, cap)))
log(FN, "   bolt pushed in 1.6: tip r %.3f; latch pad inner face r %.3f" % (-bolt_in.BoundingBox().xmin, radial_extent(cap, 186.0, 45.0, 36.0, 39.5, step=0.002)))
# guide block outer face radius at 170 and 190 deg, z 45
log(FN, "   guide block outer face r at 170 / 190 deg, z 45: %.3f / %.3f" % (radial_extent(base, 170.0, 45.0, 39.0, 30.0, step=0.002), radial_extent(base, 190.0, 45.0, 39.0, 30.0, step=0.002)))
# release (as modelled): rod dia 1.3 and 1.5 pushed up through the foot hole at r 37.0 and at the hole's outer side
for d_rod in (1.3, 1.5):
    for rc in (37.0, 37.35 if d_rod == 1.3 else 37.25):
        x = -rc
        ztop = None
        for i in range(0, 200):
            z = 36.0 + 0.02 * i
            rod = cyl(d_rod / 2, 30.0, z, x, 0.0)
            if vol(rod, bolt) > 1e-5 or vol(rod, base) > 1e-5:
                ztop = z
                break
        what = "bolt" if ztop and vol(cyl(d_rod / 2, 30.0, ztop, x, 0.0), bolt) > 1e-5 else "base"
        log(FN, "   release rod dia %.1f at r %.2f pushed up: stops at z %.2f on the %s" % (d_rod, rc, ztop or -1, what))
# 10.38 alternative: a radial rod dia 1.5 through the cap's wall at 180 deg, z = bolt mid height, tip at r 37.4; cap turned clockwise
zm = 0.5 * (bb.zmin + bb.zmax)
for tip_r in (37.4, 37.55):
    rod = cq.Solid.makeCylinder(0.75, 45.0 - tip_r, V(-tip_r, 0, zm), V(-1, 0, 0))
    worst_v, worst_a = 0.0, None
    for i in range(0, 25):
        a = -0.5 * i
        v = vol(mv(rod, ang=a), base)
        if v > worst_v:
            worst_v, worst_a = v, a
    dmin_ = min(dist(mv(rod, ang=-0.5 * i), base) for i in range(0, 25, 2))
    log(FN, "   10.38 pinhole: rod dia 1.5 at z %.2f with its tip at r %.2f, cap turned 0 to -12 deg: worst overlap with the base %.4f mm3 at %s deg; smallest distance %.3f" % (zm, tip_r, worst_v, worst_a, dmin_))

# ------------------------------------------------------------------ 4. sections for strength
log(FN, "4. SECTIONS (real solids)")
# lip contact area under a lift: overlap volume of the cap lifted 0.02 above lock / 0.02 (plan area in contact)
for dz in (0.02, 0.04):
    v = vol(mv(cap, dz=dz + 0.012), base)
    log(FN, "   cap lifted %.3f past the lip-on-key position: overlap with the keys %.3f mm3 -> contact plan area about %.1f mm2 (4 keys)" % (dz, v, v / dz))
# key stop faces: cap turned past home 0.3 deg (bolt contact) +0.3 deg more: overlap with keys
for a in (0.6, 0.75):
    v = vol(mv(cap, ang=a), base)
    log(FN, "   cap turned %.2f deg past home: overlap with the base (keys) %.4f mm3" % (a, v))
# base: chord sections x = +16, +20, +25 (pack side, rim wall open) and x = -20 (bolt side); y = +-20
for pt, n in (((16.0, 0, 40), (1, 0, 0)), ((20.0, 0, 40), (1, 0, 0)), ((25.0, 0, 40), (1, 0, 0)), ((30.0, 0, 40), (1, 0, 0)), ((-20.0, 0, 40), (-1, 0, 0)),
              ((0, 20.0, 40), (0, 1, 0)), ((0, -20.0, 40), (0, -1, 0))):
    A, c, M, faces = face_inertia(base, pt, n)
    # second moment about the horizontal axis in the plane through the centroid: for a plane x = const it is the axis y -> Iyy? use M(3,3)? take I about axis
    # parallel to the plane's tangent (horizontal): the inertia matrix entry for that axis
    if abs(n[0]) > 0.5:
        Ih = M.Value(2, 2)      # about the y axis (horizontal, in the plane x = const)
    else:
        Ih = M.Value(1, 1)      # about the x axis
    # bending about the horizontal in-plane axis uses I = integral (z - zc)^2 dA; the inertia matrix of a planar area about the y axis = integral (x^2 + z^2)
    # with x = const plane through the centroid that is integral (z - zc)^2 dA + 0 -> correct for x-planes; same for y-planes about x
    zs = [v.Z for f in faces for v in f.Vertices()]
    ytop = max(zs) - c[2]
    ybot = c[2] - min(zs)
    log(FN, "   base section %s n %s: area %.1f mm2, centroid z %.2f, I %.1f mm4, fibres +%.2f / -%.2f mm -> W %.1f / %.1f mm3" % (pt, n, A, c[2], Ih, ytop, ybot, Ih / ytop, Ih / ybot))
# bolt guide root (r 31 to 37.4) at the bolt's mid height: section by the plane z = 45 inside 165..195 deg
g = base.intersect(sector(30.0, 37.6, 30.0, 60.0, 160.0, 200.0))
A = g.intersect(box(-60, 60, -60, 60, 44.99, 45.01)).Volume() / 0.02
log(FN, "   bolt guide block at z 45 (160-200 deg): area %.1f mm2" % A)
# guide's root at the floor: horizontal section just above the floor top (z 38.6) and above the plate (z 39.7)
for z in (38.6, 39.7, 40.5):
    A = g.intersect(box(-60, 60, -60, 60, z - 0.01, z + 0.01)).Volume() / 0.02
    log(FN, "   bolt guide block section at z %.1f: %.1f mm2" % (z, A))
# cap: horizontal sections of the wall at z 40, 45, 50 (whole ring), and the skin over each pocket
for z in (39.5, 40.5, 42.0, 45.0, 50.0, 52.0):
    A = cap.intersect(box(-60, 60, -60, 60, z - 0.01, z + 0.01)).Volume() / 0.02
    log(FN, "   cap section at z %.1f: %.1f mm2" % (z, A))

# ------------------------------------------------------------------ 5. other fits
log(FN, "5. OTHER FITS")
log(FN, "   button to cap: overlap %.4f mm3, distance %.3f" % (vol(btn, cap), dist(btn, cap)))
for i, s in enumerate(segs.Solids()):
    log(FN, "   window segment %d to cap: overlap %.4f, distance %.3f; to tray %.3f" % (i, vol(s, cap), dist(s, cap), dist(s, tray)))
log(FN, "   cover to cap: overlap %.4f, distance %.3f" % (vol(cover, cap), dist(cover, cap)))
log(FN, "   base to J4 shell %.3f; base to pcb %.3f; cap to pcb %.3f; cap to J4 %.3f" % (dist(base, J4), dist(base, pcb), dist(cap, pcb), dist(cap, J4)))
log(FN, "   spreader plate to base %.3f (overlap %.4f); silicone ring to base %.3f" % (dist(plate, base), vol(plate, base), dist(S["BP-57:head-silicone-ring"], base)))
log(FN, "   pack to base %.3f; pack to cap %.3f; pack to bolt pushed in %.3f" % (dist(pack, base), dist(pack, cap), dist(pack, bolt_in)))
under = [(n, s) for n, s in comps if s.BoundingBox().zmax < 50.95]
dd = sorted((dist(base, s), n) for n, s in under)[:5]
log(FN, "   base to the board's underside parts, 5 nearest: %s" % ", ".join("%s %.3f" % (n, d) for d, n in dd))
top = [(n, s) for n, s in comps if s.BoundingBox().zmin > 51.85]
dd = sorted((dist(cap, s), n) for n, s in top)[:5]
log(FN, "   cap to the board's top parts, 5 nearest: %s" % ", ".join("%s %.3f" % (n, d) for d, n in dd))
dd = sorted((dist(tray, s), n) for n, s in top)[:3]
log(FN, "   tray to the board's top parts, 3 nearest: %s" % ", ".join("%s %.3f" % (n, d) for d, n in dd))
dd = sorted((dist(btn, s), n) for n, s in top)[:3]
log(FN, "   button to the board's top parts, 3 nearest: %s" % ", ".join("%s %.3f" % (n, d) for d, n in dd))
# plate underside: anything under it? (cap plate rests on tray pads; pads not drawn)
log(FN, "   cap to tray (static) %.3f; cap lowered 0.2: overlap with tray %.4f" % (dist(cap, tray), vol(mv(cap, dz=-0.2), tray)))
# finger room
zdt = max(vertical_extent(dt, r, a, 36.4, 20.0, step=0.01) or 0 for r in (36.0, 37.0, 38.0, 39.0, 39.9) for a in (0.0, 90.0, 180.0, 270.0))
log(FN, "   finger room: foot underside 36.5 - drum top max z under r 36-40 (four directions) %.2f = %.2f" % (zdt, 36.5 - zdt))

# ------------------------------------------------------------------ 6. tool access (assembly)
log(FN, "6. TOOL ACCESS")
ins3 = L("BP-70:collar-inserts")
for s in ins3.Solids():
    c = s.Center()
    probe = cyl(4.5 / 2, 37.2, 80.0, c.x, c.y)               # iron tip 92160A227 (shank 1/4 in, tip about dia 4.5 est.) straight down onto the collar
    log(FN, "   M3 insert at (%.1f, %.1f): iron path above the bare drum top: overlap with drum top %.4f mm3" % (c.x, c.y, vol(probe, dt)))
scr = L("BP-16:collar-screws")
for s in scr.Solids():
    c = s.Center()
    bbs = s.BoundingBox()
    if bbs.xlen > 6.5:
        continue
    key = cyl(2.5 / 2, bbs.zmax - 2.0, 75.0, c.x, c.y)
    log(FN, "   M3 screw at (%.1f, %.1f) z top %.2f: 2.5 key straight down, base only: overlap with base %.4f, with bolt %.4f" % (c.x, c.y, bbs.zmax, vol(key.cut(s), base), vol(key, bolt)))
pins = L("BP-71:post-inserts")
for s in pins.Solids():
    c = s.Center()
    probe = cyl(3.6 / 2, 51.0, 80.0, c.x, c.y)
    log(FN, "   M2 insert at (%.1f, %.1f): iron path above the bare base: overlap with base %.4f" % (c.x, c.y, vol(probe, base)))
for s in L("BP-59:tray-screws").Solids():
    c = s.Center()
    key = cyl(0.65, s.BoundingBox().zmax - 0.8, 75.0, c.x, c.y)
    log(FN, "   M2 tray screw at (%.1f, %.1f): 1.3 key straight down (cap off): overlap with tray %.4f, board parts %.4f" % (c.x, c.y, vol(key, tray), max(vol(key, s2) for n, s2 in top)))
# masses
log(FN, "7. MASSES (g, model)")
tot = 0.0
for k in head:
    m = K[k]["mass"]
    tot += m
    log(FN, "   %-28s %7.2f" % (k, m))
log(FN, "   head parts total %.1f g" % tot)
log(FN, "done in %.0f s" % (time.time() - t0))
