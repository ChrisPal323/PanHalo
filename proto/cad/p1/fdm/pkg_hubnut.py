"""Printed test version, package "hubnut": M-H01 hub and M-H02 clamp nut in PLA (FDM), from the r4 model.

    python3 fdm/pkg_hubnut.py                       both parts, slicer on, fast check rows appended to fdm/out/hubnut_report.txt
    python3 fdm/pkg_hubnut.py --thread              second command (ruling 38): the thread rows on the last run's BREPs (~30 min)
    python3 fdm/pkg_hubnut.py --checksonly          the fast check rows alone on the last run's BREPs
    python3 fdm/pkg_hubnut.py --only M-H01 --fast   one part, slicer off
    python3 fdm/pkg_hubnut.py --nochecks            skip the check rows;  --reuse: bodies from the last BREPs (support work only)

The r4 builders (lid_hub_nut.build_hub, build_nut) give the parts; this module replaces the M87.6 x 1.5 thread by the printed
thread of definition 2.6, redraws the bayonet for PLA, the key posts, the lock lump, and adds the designed supports.
Frame: the r4 lid frame (z 0 = glass outer surface at r 46). Nut angles: the nut as assembled (r4 nut_rot 5 deg).

thread_ring() is imported by the tools package (fit test M-X20).
"""
import os
import sys
from math import cos, floor, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import RULES, FdmPart, OUT, place, run_package  # noqa: E402
from lib import box, common_volume, cut_all, cylinder, fuse_all, min_distance, polar_xy, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402

TH = RULES["thread"]                     # pitch 3.0, depth 1.0, flanks 45, flats 0.5, radial gap 0.35
MAJOR_D = P["thread"]["major"]           # 87.6 as r4
J = P["r4_joint"]


# ================================================================================================ the printed thread (2.6)
def _section_wire(r_major, pitch, depth, flat, n=16):
    """Plane section (z = 0) of a single-start right-hand thread: r(theta) = root + profile(u), u = (-theta / 360 x pitch) mod pitch.
    Profile along u: crest flat, flank down, root flat, flank up (flank axial length = (pitch - 2 flat) / 2).
    Four edges: crest arc, root arc, two flank splines (Archimedean)."""
    r_root = r_major - depth
    a = (pitch - 2 * flat) / 2.0                         # axial length of one flank
    t_up = 360.0 * a / pitch                             # theta spans of the four pieces (flank up first, from theta 0 = crest end)
    t_rt = 360.0 * flat / pitch
    t_dn = t_up

    def pt(th, r):
        return V(r * cos(radians(th)), r * sin(radians(th)), 0.0)
    th0 = 0.0
    th1 = th0 + t_up                                     # flank from major (th0) down to root (th1)
    th2 = th1 + t_rt                                     # root arc
    th3 = th2 + t_dn                                     # flank root -> major
    # th3 .. 360: crest arc
    e = []
    e.append(cq.Edge.makeSpline([pt(th0 + (th1 - th0) * i / n, r_major - depth * i / n) for i in range(n + 1)]))
    e.append(cq.Edge.makeThreePointArc(pt(th1, r_root), pt(0.5 * (th1 + th2), r_root), pt(th2, r_root)))
    e.append(cq.Edge.makeSpline([pt(th2 + (th3 - th2) * i / n, r_root + depth * i / n) for i in range(n + 1)]))
    e.append(cq.Edge.makeThreePointArc(pt(th3, r_major), pt(0.5 * (th3 + 360.0), r_major), pt(360.0, r_major)))
    return cq.Wire.assembleEdges(e)


def thread_core(r_major, pitch, depth, flat, z0, z1, r_in, step_deg=15.0):
    """Solid between the cylinder r_in and the thread surface, z0..z1: a loft through the plane section turned 15 deg per
    pitch / 24 of height (a twist sweep was tried first: its surfaces gave a false 0.0 in BRepExtrema). Phase anchored at z = 0, so
    that a hub and a nut built with the same pitch mate wherever they are cut."""
    w0 = _section_wire(r_major, pitch, depth, flat)
    n = max(2, int(round((z1 - z0) / (pitch * step_deg / 360.0))))
    ws = []
    for k in range(n + 1):
        z = z0 + (z1 - z0) * k / n
        ws.append(w0.rotate(V(0, 0, 0), V(0, 0, 1), 360.0 * z / pitch).translate(V(0, 0, z)))
    s = cq.Solid.makeLoft(ws, False)
    return s.cut(cylinder(r_in, z0 - 1.0, z1 + 1.0))


def _rev(pts):
    """Solid of revolution of a closed (r, z) polygon about the z axis."""
    w = cq.Workplane("XZ").polyline(pts).close().wires().val()
    return cq.Solid.revolve(cq.Face.makeFromWires(w), 360.0, V(0, 0, 0), V(0, 0, 1))


def thread_ring(major_d, pitch, depth, flat, z0, z1, internal=False, radial_gap=0.0, lead_in=True, wall=2.0, lead=0.8, root_cap=None):
    """The printed thread of definition 2.6 as a ring solid (thread axis = z axis).
    internal=False: external thread (hub): material from (root - wall) out to the thread surface; 45 deg lead-in at z0 from
                    r (major - lead) at the face up to the full major 'lead' higher (ruling 33: lead 0.8 at most), and at z1 when
                    lead_in == "both".
    internal=True:  internal thread (nut): material from the thread surface moved radial_gap outward, out to (major + gap + wall);
                    45 deg countersinks at both ends (thread_cutter); root_cap: the nut's root is cut flat at this radius.
    The nut's thread is the hub's thread moved radial_gap (0.50, ruling 36) outward in radius: flank gap = 0.50 x sin 45 = 0.35."""
    rM = major_d / 2.0
    r_root = rM - depth
    if not internal:
        s = thread_core(rM, pitch, depth, flat, z0, z1, r_root - wall)
        if lead_in:                                       # 45 deg chamfer (cut: intersect fails on the loft)
            rs = rM - lead
            s = s.cut(_rev([(rs - 1.0, z0 - 1.0), (rM + 2.0, z0 - 1.0), (rM + 2.0, z0 + (rM + 2.0 - rs)), (rs, z0)]))
            if lead_in == "both":
                s = s.cut(_rev([(rs - 1.0, z1 + 1.0), (rM + 2.0, z1 + 1.0), (rM + 2.0, z1 - (rM + 2.0 - rs)), (rs, z1)]))
        return s
    g = radial_gap
    r_out = rM + g + wall
    body = ring(r_root + g - 0.5, r_out, z0, z1)
    return body.cut(thread_cutter(major_d, pitch, depth, flat, z0, z1, g, lead_in, root_cap=root_cap))


def thread_cutter(major_d, pitch, depth, flat, z0, z1, radial_gap, lead_in=True, cs=None, pieces=False, cs0=None, root_cap=None, lead=0.8):
    """What an internal thread removes: the external thread core moved radial_gap outward (its outer flat cut at root_cap when
    given), run one pitch past both ends, with 45 deg countersinks at the faces z0 and z1 that reach the nut's crest 'lead' from
    the face (ruling 33: 0.8 at most). cs / cs0 (old form): countersink radius at the face = major + gap + cs."""
    rM = major_d / 2.0 + radial_gap
    r_root = rM - depth                                   # the nut's crest radius
    c = thread_core(rM, pitch, depth, flat, z0 - pitch, z1 + pitch, r_root - 3.0)
    if root_cap is not None:
        c = c.cut(ring(root_cap, rM + 2.0, z0 - pitch - 1.0, z1 + pitch + 1.0))
    if lead_in:
        R = r_root + lead if cs is None else rM + cs      # countersink radius at the top face z1
        R0 = r_root + lead if cs0 is None else rM + cs0   # at z0
        cones = [_rev([(0, z0 - 1.0), (R0 + 1.0, z0 - 1.0), (R0, z0), (R0 - (R0 - r_root + 0.5), z0 + (R0 - r_root + 0.5)), (0, z0 + (R0 - r_root + 0.5))]),
                 _rev([(0, z1 + 1.0), (R + 1.0, z1 + 1.0), (R, z1), (R - (R - r_root + 0.5), z1 - (R - r_root + 0.5)), (0, z1 - (R - r_root + 0.5))])]
        return [c] + cones if pieces else fuse_all(c, cones)
    return [c] if pieces else c


# ================================================================================================ M-H01 hub
import lid_hub_nut as L  # noqa: E402

HUB = dict(
    z_bot=-7.1,                       # sleeve end = bed face, 0.1 longer than r4 (-7.0) so that every twist-lock height is on the 0.2
                                      # grid from the bed (C-hubnut-7): hub top 3.7, lug underside 5.3, lug top 8.3 = print 10.8, 12.4, 15.4
    z_thr_top=0.5,                    # the r4 thread's top (relief groove 0.5..1.5 filled by a 45 deg cone)
    notch_r0=40.8,                    # the 12 notches run in to r 40.8 (r4 to the bore 42.0): the lock dog sits at r 41.1..43.1
    notch=(2.6, 1.4),                 # width = dog dia 2.0 + 0.30 a side (ruling 37; r4 2.2), straight to z -5.7 (print 1.4), 45 deg gable
                                      # over it (apex z -4.4): the dog's top edge (z -6.0) keeps 0.42 from the gable (1.2 gave 0.28)
    r_in=41.85,                       # sleeve bore in the thread zone (r4 42.0): wall 0.95 under the thread's root 42.8 (2.3: 0.9 min)
    fill=[(42.3, -0.5), (42.8, -0.5), (45.4, 2.1), (42.3, 2.1)],   # 45 deg cone from the root at z -0.5 into the flange (fills the r4 relief groove;
                                                                     # the thread's top 1.0 is partial: the nut never reaches above z -0.6)
    lead=0.8,                         # 45 deg lead-in at the sleeve end: from r 43.0 at the bed to the crest r 43.8 at z -6.3 (ruling 33)
    post_r0=51.4,                     # ruling 56 (was 51.1 by ruling 32, r4 51.6): the post under each lug 0.2 thicker inward, 0.60 to the drum's plunger boss (r 50.8)
)
SETTINGS_HUB = {"infill": 99, "walls": 4}      # ruling 32 (lugs loaded across the layers): 100 % in effect; PrusaSlicer refuses its
                                               # default gyroid pattern at 100 % (slicecheck error), 99 % gyroid is solid for this part


def grid_top(face_print_z):
    """Top of a designed support under a face whose lowest point over the fin is at print z face_print_z: the part's first
    layer there is the one whose mid-plane lies above the face; the support ends one empty layer (0.2) under that layer's bottom,
    on the 0.2 grid (rulings 21 and 14)."""
    h = RULES["layer"]
    k = int(floor(face_print_z / h - 0.5 + 1e-6)) + 1
    return round(h * (k - 1), 3)


def hub_underside(r):
    """z of the printed hub's flange underside at radius r (what the support carries), r 44.8 to 54.0 (lid frame)."""
    fu0, fu1 = P["hub_flange_under"]
    gc, gw, gd = P["hub_spring_groove"]
    if r < 43.8 + (1.5 - 0.5):
        return 0.5 + (r - 43.8)                                         # the 45 deg cone (self-supporting)
    if r < gc - gw / 2:
        return P["relief_groove"][2]                                    # flat z 1.5
    if r < gc + gw / 2:
        return L.groove_bottom(r)                                       # spring groove floor 1.7 .. 0.42
    return L._cone(fu0, fu1, min(r, 54.0))                              # clamp cone to (54.0, -0.93)


def build_hub():
    """The r4 hub with the printed thread, sleeve end at z -7.1, lock notches for the dog + 0.30, posts thickened (rulings 32, 56);
    returns the body in the lid frame."""
    hub = L.build_hub().shape
    z0, z1 = HUB["z_bot"], HUB["z_thr_top"]
    w0, w1 = P["well_r"]
    hub = hub.cut(ring(HUB["r_in"] + 0.01, 46.0, z0 - 1.0, z1))                 # r4 sleeve outside, relief groove, notches' ends
    core = thread_ring(MAJOR_D, TH["pitch"], TH["depth"], TH["flat"], z0, z1, wall=MAJOR_D / 2 - TH["depth"] - HUB["r_in"], lead=HUB["lead"])
    adds = [core, _rev(HUB["fill"]), ring(HUB["r_in"], 42.3, z1 - 0.01, 1.6), ring(w0, w1, z0, P["sleeve_z_bot"] + 0.01)]   # well 0.1 longer
    J_ = P["r4_joint"]
    for a, w in zip(J_["lug_angles"], J_["lug_w_deg"]):                        # rulings 32, 56: post inward to r 51.4, z 1.0 to the lug top 8.3
        adds.append(sector(HUB["post_r0"], J_["stem_r"][0] + 0.05, 1.0, J_["lug_z"][1], a, w))
    hub = fuse_all(hub, adds)
    n, t, a0, (rr0, rr1), _ = P["hub_rib"]
    r_n = HUB["notch_r0"]                                                      # notch inner end r 40.8 (the dog at r 42.1: 41.1..43.1)
    nw, nd = HUB["notch"]
    legs = [rot(box(rr0 - 0.2, r_n + 0.01, -t / 2, t / 2, z0, P["hub_rib_z0"] + 0.05), a0 + 360.0 * i / n) for i in range(n)]
    hub = fuse_all(hub, legs)                                                  # ribs run down to the bed (r4 underside z -5.8 hung over the notches)
    gable = cq.Workplane("YZ").polyline([(-nw / 2, z0 + nd - 0.01), (nw / 2, z0 + nd - 0.01), (0.0, z0 + nd + nw / 2)]).close().extrude(44.5 - r_n).val().translate(V(r_n, 0, 0))
    c = RULES["foot_chamfer"]
    foot = cq.Workplane("YZ").polyline([(-nw / 2 - c - 0.5, z0 - 0.5), (nw / 2 + c + 0.5, z0 - 0.5), (nw / 2, z0 + c), (-nw / 2, z0 + c)]).close().extrude(45.5 - r_n).val().translate(V(r_n, 0, 0))
    notch = box(r_n, 44.5, -nw / 2, nw / 2, z0 - 0.5, z0 + nd).fuse(gable).fuse(foot)   # 2.6 x 1.2, 45 deg gable roof, 0.4 x 45 on the bed edges
    notches = [rot(notch, 360.0 * i / P["notch_n"]) for i in range(P["notch_n"])]
    cham = _rev([(w0 - 0.5, z0 - 0.5), (w0 + 0.4 + 0.5, z0 - 0.5), (w0, z0 + 0.4)])            # 0.4 x 45 on the well bore's bed edge
    hub = cut_all(hub, notches + [cham], sequential=True)
    assert hub.isValid() and len(hub.Solids()) == 1, "printed hub is not one valid solid"
    return hub


def support_pieces(plate, fins, bounds, tabs, z_bed, clear=(), extra=(), notch_extra=()):
    """A designed support in pieces (rulings 20, 21). plate: (r0, r1, thickness); fins: [(solid, rc, w, top_lid_z[, (a, w_deg)])]
    rings or arcs about the axis under LEVEL faces, top on the grid: toothed, notches 1.5 long and 0.4 deep every 2.5 along the fin
    (teeth about 1.0 long, 40 % of the fin touches), staggered between neighbours, a full tooth at arc ends and beside each gap;
    extra: fins under SLOPED faces and other solids, not toothed (a toothed fin under the 16 to 17 deg clamp cone and spring groove
    left bands of the face hanging: printcheck 375 to 721 slope faults; under a sloped face the fin's flat top meets the face only
    along its low edge, one empty layer under it); bounds: angles (deg) where the support is parted (0.4 wide gaps); tabs:
    [(angle, r0, r1)] one grip tab per piece; clear: cutters (spokes, posts) kept 0.3 clear."""
    r0, r1, t = plate
    gap = 0.4                                                                 # pieces 0.4 apart: printcheck's 0.25 reach covers the strip
    solids, n_notch = [], 0
    for j, f in enumerate(fins):                                              # each fin toothed on its own (one cut of ~900 notches failed)
        so, rc, w, top = f[:4]
        t_lo, t_hi = top if isinstance(top, tuple) else (top, top)
        ph = 0.5 if j % 2 else 0.0                                            # neighbouring fins' notches staggered half a pitch
        span = f[4] if len(f) > 4 else None                                   # (centre, width deg) of an arc fin; None: a full ring
        n = int(round(2 * pi * rc / 2.5))
        notches = []
        for i in range(n):
            a = 360.0 * (i + 0.5 + ph) / n + 0.37 * j
            if span is not None:
                d = (a - span[0] + 180.0) % 360.0 - 180.0
                if abs(d) * pi / 180.0 * rc > span[1] / 2 * pi / 180.0 * rc - 1.4:   # keep 0.65 of tooth at each arc end
                    continue
            if any(abs((a - b_ + 180.0) % 360.0 - 180.0) * pi / 180.0 * rc < 0.75 + gap / 2 + 0.6 for b_ in bounds):
                continue                                                      # a full tooth beside every parting gap
            notches.append(rot(box(rc - w / 2 - 0.05, rc + w / 2 + 0.05, -0.75, 0.75, t_lo - 0.4, t_hi + 0.3), a))
        for s1 in so.Solids():
            s2 = s1.cut(cq.Compound.makeCompound(notches)) if notches else s1
            assert s2.isValid() and abs(s2.Volume()) > 0.5 * abs(s1.Volume()), "fin %d: notch cut failed" % j
            solids.append(s2)
        n_notch += len(notches)
    for e in extra:
        for s1 in e.Solids():
            hit = [c_ for c_ in notch_extra if c_.BoundingBox().xmin < s1.BoundingBox().xmax and c_.BoundingBox().xmax > s1.BoundingBox().xmin
                   and c_.BoundingBox().ymin < s1.BoundingBox().ymax and c_.BoundingBox().ymax > s1.BoundingBox().ymin]
            s2 = s1.cut(cq.Compound.makeCompound(hit)) if hit else s1
            assert s2.isValid(), "extra: notch cut failed"
            solids.append(s2)
            n_notch += len(hit)
    print("  support: %d notches cut" % n_notch, flush=True)
    sup = ring(r0, r1, z_bed, z_bed + t)
    for i, so in enumerate(solids):                                            # fins start 0.3 into the plate (no coplanar bottoms)
        s2 = sup.fuse(so)
        assert s2.isValid(), "support fuse failed at solid %d" % i
        sup = s2
    if clear:
        sup = cut_all(sup, list(clear), sequential=True)
    gaps = [rot(box(r0 - 5.0, r1 + 15.0, -gap / 2, gap / 2, z_bed - 1.0, z_bed + 30.0), b) for b in bounds]
    for g_ in gaps:
        v0 = sup.Volume()
        s2 = sup.cut(g_)
        if abs(s2.Volume() - v0) < 1.0:                                       # OCC skipped the cut: try again on the solids one by one
            print("  support: gap cut skipped (common %.1f mm3, %s, %d solids, valid %s)" % (sup.intersect(g_).Volume(), type(sup).__name__, len(sup.Solids()), sup.isValid()), flush=True)
        sup = s2
    pieces = list(sup.Solids())
    print("  support: %d pieces before tabs, volumes %s" % (len(pieces), [round(p_.Volume()) for p_ in pieces]), flush=True)
    out = []
    for a, t0, t1 in tabs:
        tab = rot(box(t0, t1, -1.0, 1.0, z_bed, z_bed + 3.0).fuse(box(t0 - 1.5, t0 + 0.1, -1.0, 1.0, z_bed, z_bed + t)), a)
        hit = [p_ for p_ in pieces if p_.intersect(rot(box(t0 - 1.0, t0 + 0.2, -1.0, 1.0, z_bed, z_bed + 0.6), a)).Volume() > 0.01]
        assert len(hit) == 1, "tab at %.0f deg meets %d pieces" % (a, len(hit))
        pieces.remove(hit[0])
        out.append(hit[0].fuse(tab))
    assert not pieces, "%d support pieces have no tab" % len(pieces)
    for p_ in out:
        assert p_.isValid() and len(p_.Solids()) == 1, "support piece not one valid solid"
    return out


def hub_supports(z_bed):
    """Designed support of the hub (lid frame), in three pieces (one per block, parted at 30 / 150 / 270 deg), each with a tab:
    base plate r 44.6..59.2 0.6 thick; rings 0.5 thick at 1.0 pitch under the flange (its underside is the clamp face: 1.5 pitch
    or closer); under each lug three arcs 0.5 thick (1.4 / 1.2 pitch) with end fins; tops on the 0.2 grid, toothed under level
    faces (lug undersides, the flat ring z 1.5)."""
    fins, rows = [], []
    plain = []                                                             # fins under a sloped face: no teeth (see support_pieces)
    for k in range(7):                                                     # r 45.35 .. 53.45, pitch 1.35
        rc = 45.35 + 1.35 * k
        fs = [hub_underside(rc - 0.25 + 0.5 * i / 5) for i in range(6)]
        top = grid_top(min(fs) - z_bed) + z_bed
        f = ring(rc - 0.25, rc + 0.25, z_bed + 0.3, top)
        level = max(fs) - min(fs) < 0.01
        (fins.append((f, rc, 0.5, top)) if level else plain.append(f))
        rows.append((rc, round(top - z_bed, 2), "level" if level else "sloped"))
    J_ = P["r4_joint"]
    l0, l1 = J_["lug_z"]
    top_l = grid_top(l0 - z_bed) + z_bed                                    # lug underside 5.3 = print 12.4: arcs to 12.2
    ends = []
    for a, w in zip(J_["lug_angles"], J_["lug_w_deg"]):
        for rc in (55.0, 56.4, 57.6):
            dw = 2 * 0.4 / rc * 180 / pi                                    # stop 0.4 inside each flank (the flank's R0.3 lower edge)
            fins.append((sector(rc - 0.25, rc + 0.25, z_bed + 0.3, top_l, a, w - dw), rc, 0.5, top_l, (a, w - dw)))
        for sgn in (-1, 1):
            aa = a + sgn * (w / 2 - 0.4 / 55.0 * 180 / pi - 0.25 / 55.0 * 180 / pi)
            ends.append(rot(box(54.75, 57.85, -0.25, 0.25, z_bed + 0.3, top_l - 0.6), aa))   # end fins, 0.6 under the arcs' tops
    rows.append(("lug_arcs", round(top_l - z_bed, 2), "level"))
    pcs = support_pieces((44.6, 59.2, 0.6), fins, [30.0, 150.0, 270.0], [(a, 59.0, 66.0) for a in J_["lug_angles"]], z_bed, extra=ends + plain)
    return pcs, rows


def _reuse(name, build):
    """--reuse (while iterating on supports only): take the body from the last run's BREP instead of building it again."""
    f = os.path.join(OUT, "brep", name + ".brep")
    if "--reuse" in sys.argv and os.path.exists(f):
        return cq.Shape.importBrep(f).Solids()[0]
    return build()


def hub_part():
    body = _reuse("M-H01_hub", build_hub)
    print("hub body built", flush=True)
    pb, ops = place(body, [])
    z_bed = body.BoundingBox().zmin
    sups, rows = hub_supports(z_bed)
    sup_p = [s_.translate(V(*ops[-1][1:])) for s_ in sups]
    differs = ("Printed in PLA. The M87.6 x 1.5 thread is replaced by the printed thread of definition 2.6 (pitch 3.0, depth 1.0, "
               "major 87.6, 0.8 x 45 deg lead-in at the sleeve end); the sleeve is 0.1 longer (end z -7.1) so that the twist-lock "
               "heights print on the layer grid; the relief groove above the thread is filled by a 45 deg cone; the sleeve bore in "
               "the thread zone is r 41.85 (r4 42.0); the 12 lock notches are 2.6 wide (r4 2.2) with a 45 deg gable roof and 0.4 "
               "chamfers; the post under each lug is 0.2 thicker inward (r 51.4, lead's rulings 32 and 56). Lugs, tongues, ramps, detents, "
               "register dia 72.50 and the flange's clamp face as r4.")
    return FdmPart("M-H01", "hub", 1, body, pb, ops, supports=sup_p, replaces=["M-H01"], differs=differs, settings=dict(SETTINGS_HUB),
                   remove="Take the hub with its three orange support pieces off the bed, lift the hub straight up out of them, then "
                          "pull out any piece that stays in by its tab; scrape any whisker off the lug undersides with a flat blade.",
                   notes="Print the hub with 99 % gyroid (or 100 % rectilinear) infill and four walls, 10 C hotter than your usual PLA setting: its lugs are loaded "
                         "across the layers. Lug undersides and the flange's clamp face print on fine toothed support: check that they "
                         "are flat, take whiskers off with a flat blade, never sand the lug tops or the ball track."), rows


# ================================================================================================ M-H02 clamp nut
ROT = P["nut_rot"]                     # 5 deg: the nut as assembled (locked) in the r4 model; every angle below is in the lid frame
NUT = dict(
    z_bed=-12.0,                       # bayonet ring's underside = bed face; the posts, spokes and lumps now end here too
    thr=(-7.0, -0.6),                  # nut thread zone as r4 (roof flat to the collar top)
    root_cap=44.15,                    # the nut's thread root cut flat at r 44.15 (gap 0.50 would put it at 44.30): collar wall 0.85 (ruling 34),
                                       # hub crest to nut root 0.35 in radius (0.05 left with both parts 0.15 fat)
    lead=0.8,                          # countersinks (ruling 33): 45 deg from r 44.10 at both faces to the crest r 43.30, 0.8 from the face
                                       # (a cone from the root r 44.15 met the root cylinder on the face edge: open mesh)
    post_d=5.0, post_r=P["nut_posts"][2], post_a=[P["nut_posts"][3] + 60.0 * i + ROT for i in range(6)],
    post_skin=0.6,                     # the posts end 0.6 under the nut's top cone (C-hubnut-1: they broke through the clamp face)
    spoke_a=[a + ROT for a in P["nut_spokes"][0]], lump_d=P["nut_lumps"][0], lump_r=42.1, lock_hole=(2.7, -8.0),
    # lock screw axis r 42.1 (r4 42.9): its dog (dia 2.0, r 41.1..43.1) then passes inside the nut's thread crest r 43.30 and the hole
    # ends in the lump's top face z -8.0 (r4: drilled on through the nut's thread to z -4.4, which left a hanging roof in print)
    bore_r=34.95,                      # ruling 49 (follow-up 2 December): the bayonet ring's bore r 34.95 (r4 35.5): the ring grows 0.55
                                       # inward, so that each ear bears on about 1.15 of floor (chimney r 34.75: locating gap 0.20)
    slot_hw=3.80,                      # every upright end face of a slot is a plane parallel to the ear's centre line, 3.80 from it
                                       # (closed 11:42 for the 7.0 ear; kept for the cart's 6.8 ear of ruling 49: 0.40 a flank)
    slot_r=(34.8, 36.5),               # slot cutters from inside the ring bore (r 34.95) to the slot bottom r 36.5 (back wall 0.9)
    floor=P["bay_slot"]["floor"], dip=0.4, roof_bot=-9.6, ramp_deg=P["detent_ramp_deg"],
    # upper pass floor -10.8 (print 1.2), dip floor -11.2 (print 0.8, 0.4 deep: ruling 39), roof from -9.6 (print 2.4): on the grid
    entry=[a + ROT for a in P["bay_slot"]["entry"]], locked=[a + ROT for a in P["bay_slot"]["locked"]],
)
EAR = dict(w=6.8, tip_r=36.10, z=(-11.2, -10.0), top_chamfer=0.3, root_r=34.75)   # the cap's ear the slots are drawn for (cart draws it);
                                                                                   # ruling 49: 6.8 wide, tip r 36.10, on a chimney r 34.75
CHIM = dict(r=(33.75, 34.75), z=(-11.6, P["chim_z"][1]))   # proxy chimney (ruling 49): r 34.75 from just under the ears to its top z 8.25


def _sector_prism(pts_rz, a0, a1):
    """Polygon in (r, z) revolved from angle a0 to a1 (deg, counter-clockwise)."""
    w = cq.Workplane("XZ").polyline(pts_rz).close().wires().val()
    f = cq.Face.makeFromWires(w)
    return cq.Solid.revolve(f, a1 - a0, V(0, 0, 0), V(0, 0, 1)).rotate(V(0, 0, 0), V(0, 0, 1), a0)


def slot_cutters(k):
    """L-slot k for a 7.0 mm ear: entry leg, upper pass, dip and 30 deg ramp. Their upright ends are planes PARALLEL to the ear's
    centre line, 3.8 from it (ear half-width 3.5 + 0.30 free fit at every radius); the roof is 45 deg from (36.5, -9.6) to (35.2, -8.3)."""
    r0, r1 = NUT["slot_r"]
    hw = NUT["slot_hw"]                                                      # 3.80 (drawn for the 7.0 ear + 0.30; kept for the 6.8 ear: 0.40)
    ai, al = NUT["entry"][k], NUT["locked"][k]
    rb, fl = NUT["roof_bot"], NUT["floor"]
    roof = [(r1, rb), (r1 - (-8.3 - rb), -8.3), (r0, -8.3)]                 # 45 deg from (36.5, -9.6) to (35.2, -8.3)

    def flat(prof, a, y0=-hw, y1=hw):                                       # a prism of the (r, z) profile between two planes parallel to angle a
        return _sector_prism(prof, a - 12.0, a + 12.0).intersect(rot(box(25.0, 45.0, y0, y1, -30.0, 10.0), a))
    up = [(r0, fl), (r1, fl)] + roof
    leg = flat([(r0, NUT["z_bed"] - 1.0), (r1, NUT["z_bed"] - 1.0)] + roof, ai)
    mid = _sector_prism(up, ai, al)
    ends = [flat(up, ai), flat(up, al)]
    d = NUT["dip"]
    hr = hw + 0.3                                                            # the ramp's foot 0.3 further: the ear's lower corner keeps 0.3 from the 30 deg ramp
    dip = flat([(r0, fl - d), (r1, fl - d), (r1, fl + 0.1), (r0, fl + 0.1)], al, -hr, hw)
    L_ = (d + 0.1) / tan(radians(NUT["ramp_deg"]))                           # 30 deg ramp on the dip's clockwise end
    tri = cq.Workplane("YZ").polyline([(-hr, fl - d), (-hr, fl + 0.1), (-hr - L_, fl + 0.1)]).close().extrude(r1 - r0 + 0.4).val()
    ramp = tri.translate(V(r0 - 0.2, 0, 0)).rotate(V(0, 0, 0), V(0, 0, 1), al)
    return [leg, mid] + ends + [dip, ramp]


def build_nut():
    nut, _ = L.build_nut()                                                   # r4 nut, turned on nut_rot (assembled)
    zb = NUT["z_bed"]
    adds = [L.bay_profile().revolve(),                                       # the ring whole again (r4 L-slots refilled)
            ring(NUT["bore_r"], P["bay_r"][0] + 0.3, zb, P["bay_z"][1])]     # ruling 49: grown 0.55 inward to the bore r 34.95
    for a in NUT["spoke_a"]:                                                 # the r4 lump holes (dia 2.5 at r 42.9 up to z -4.4) filled again
        adds.append(cylinder(1.3, -11.5, -4.3, *polar_xy(P["nut_lumps"][1], a)))
    for a in NUT["spoke_a"]:
        pts = [(36.3, zb), (45.9, zb), (50.4, -7.5), (45.3, -6.6), (45.3, -8.0), (36.3, -8.0)]
        adds.append(L._local_prism(pts, -1.5, 1.5, a))
        for rl in (NUT["lump_r"], P["nut_lumps"][1]):                        # the lump from the bed: about the screw axis and about the r4 lump
            x, y = polar_xy(rl, a)
            adds.append(cylinder(NUT["lump_d"] / 2, zb, -8.0, x, y))
    sk = NUT["post_skin"]
    above = _rev([(50.0, L.nut_top(50.0) - sk), (66.0, L.nut_top(66.0) - sk), (66.0, 5.0), (50.0, 5.0)])   # everything 0.6 under the top cone and up
    for a in NUT["post_a"]:
        x, y = polar_xy(NUT["post_r"], a)
        adds.append(cylinder(NUT["post_d"] / 2, zb, L.nut_roof(NUT["post_r"] - NUT["post_d"] / 2) + 0.6, x, y).cut(above))
    for i, a_ in enumerate(adds):                                            # one by one: the one-shot fuse gave an invalid solid
        nut = nut.fuse(a_)
        assert nut.isValid(), "nut: add %d" % i
    cuts = [("below the bed face", box(-70, 70, -70, 70, zb - 5.0, zb))]
    for k in range(3):
        cuts += [("slot %d" % k, c) for c in slot_cutters(k)]
    # thread: the r4 bore zone is cut back to r 44.75 and the printed internal thread ring (crest r 43.30 out to r 44.75) is FUSED in;
    # cutting the thread straight into the r4 nut was skipped silently by OCC (the bore stayed a plain cylinder: found by THR-01)
    z0t, z1t = NUT["thr"]
    tr = thread_ring(MAJOR_D, TH["pitch"], TH["depth"], TH["flat"], z0t, z1t, internal=True, radial_gap=TH["radial_gap"], lead_in=False,
                     wall=44.75 - (MAJOR_D / 2 + TH["radial_gap"]), root_cap=NUT["root_cap"])   # out to the roof's crease r 44.75 (44.8 left open edges there)
    nut = nut.cut(cylinder(44.75, z0t - 0.3, z1t + 0.5))                      # to the roof's crease r 44.75 (44.5 left a sliver of the r4 sight
                                                                              # notch at 40 deg: open mesh) and 0.3 down into the spokes' and lumps' tops
    nut = nut.fuse(tr)
    assert nut.isValid() and len(nut.Solids()) == 1, "nut: thread ring fuse failed"
    cuts += [("countersink %d" % i, c) for i, c in enumerate(thread_cutter(MAJOR_D, TH["pitch"], TH["depth"], TH["flat"], z0t, z1t,
                                                                            TH["radial_gap"], pieces=True, lead=NUT["lead"])[1:])]
    d = NUT["lock_hole"][0]
    for a in NUT["spoke_a"]:
        x, y = polar_xy(NUT["lump_r"], a)
        zt = NUT["lock_hole"][1] + 0.5                                       # through the lump: out at its top face z -8.0
        cuts.append(("lock hole", _rev([(0.0, zb - 1.0), (d / 2 + 1.4, zb - 1.0), (d / 2, zb + 0.4), (d / 2, zt), (0.0, zt)])
                     .translate(V(x, y, 0))))                                  # dia 2.7 with 0.4 x 45 at the bed edge
    for a in NUT["post_a"]:
        x, y = polar_xy(NUT["post_r"], a)
        r_ = NUT["post_d"] / 2
        cuts.append(("post foot", _rev([(r_ - 0.9, zb - 0.5), (r_ + 0.6, zb - 0.5), (r_ + 0.6, zb + 1.0)])
                     .translate(V(x, y, 0))))                                  # 0.4 x 45 on the post's foot: from r 2.1 at the bed face to the
                                                                               # post's r 2.5 at 0.4 up (ruling 46, C-tools-9; the old cutter
                                                                               # lay outside the post above the bed face and cut nothing)
    b0 = NUT["bore_r"]
    cuts.append(("ring bore foot", _rev([(b0 - 1.0, zb - 0.5), (b0 + 0.4 + 0.5, zb - 0.5), (b0, zb + 0.4), (b0 - 1.0, zb + 0.4)])))
    for nm, c in cuts:
        n2 = nut.cut(c)
        assert n2.isValid() and len(n2.Solids()) == 1, "nut: cut '%s' failed" % nm
        nut = n2
    assert nut.isValid() and len(nut.Solids()) == 1, "printed nut is not one valid solid (%d)" % len(nut.Solids())
    return nut


def nut_underside(r):
    cs = MAJOR_D / 2 - TH["depth"] + TH["radial_gap"] + NUT["lead"]           # bottom countersink edge r 44.10 at z -7.0
    return max(NUT["thr"][0] + (cs - r), L.nut_roof(min(r, 62.0)))


def nut_supports():
    """Designed support under the nut's roof (lid frame) in six pieces (parted at the three spokes and half way between them),
    each with a grip tab outside the lip (from r 62.4: 0.4 from the lip's edge): base plate r 44.0..62.3 0.6 thick; a ring under
    the flat r 44.10..44.75 at z -7.0 and rings 0.5 thick at 1.15 pitch up to one empty layer under the roof, on the 0.2 grid;
    a tube round each post; tops on the grid, toothed under the level flat at z -7.0; 0.3 clear in plan of spokes, lumps and posts.
    Lift the nut straight up off them."""
    zb = NUT["z_bed"]
    fins, rows = [], []
    plain = []
    for rc in [44.45] + [45.65 + 1.15 * k for k in range(15)]:             # pitch 1.15 (the 10 deg roof grows 1.12 a layer)
        fs = [nut_underside(rc - 0.25 + 0.5 * i / 5) for i in range(6)]
        top = grid_top(min(fs) - zb) + zb
        f = ring(rc - 0.25, rc + 0.25, zb + 0.3, top)
        level = max(fs) - min(fs) < 0.01
        (fins.append((f, rc, 0.5, top)) if level else plain.append(f))
        rows.append((round(rc, 2), round(top - zb, 2), "level" if level else "sloped"))
    tubes, tnotch = [], []
    for a in NUT["post_a"]:                                                  # a tube round each post closes the gap its clearance cuts in the rings
        x, y = polar_xy(NUT["post_r"], a)
        face = min(nut_underside(NUT["post_r"] + dr) for dr in (-3.4, -2.8, 2.8, 3.4))
        top = grid_top(face - zb) + zb
        ro = NUT["post_d"] / 2
        tubes.append(ring(ro + 0.3, ro + 0.8, zb + 0.3, top - 0.2).translate(V(x, y, 0)))   # 0.2 under the rings it crosses (coplanar tops left open edges)
    clear = []
    for a in NUT["spoke_a"]:
        clear.append(rot(box(30.0, 51.0, -1.8, 1.8, zb - 1, 0.0), a))
        for rl in (NUT["lump_r"], P["nut_lumps"][1]):
            clear.append(cylinder(NUT["lump_d"] / 2 + 0.3, zb - 1, 0.0, *polar_xy(rl, a)))
    for a in NUT["post_a"]:
        clear.append(cylinder(NUT["post_d"] / 2 + 0.3, zb - 1, 0.0, *polar_xy(NUT["post_r"], a)))
    sa = sorted(NUT["spoke_a"])
    bounds = []
    for i in range(3):
        a0, a1 = sa[i], sa[(i + 1) % 3] + (360.0 if i == 2 else 0.0)
        bounds += [a0, 0.5 * (a0 + a1)]
    bb = sorted(bounds) + [sorted(bounds)[0] + 360.0]
    tabs = [(0.5 * (bb[i] + bb[i + 1]), 62.4, 68.0) for i in range(6)]
    pcs = support_pieces((44.0, 62.3, 0.6), fins, bounds, tabs, zb, clear=clear, extra=tubes + plain)
    return pcs, rows


def nut_part():
    body = _reuse("M-H02_clamp-nut", build_nut)
    print("nut body built", flush=True)
    pb, ops = place(body, [])
    sl, rows = nut_supports()
    sups = [s_.translate(V(*ops[-1][1:])) for s_ in sl]
    differs = ("Printed in PLA. Printed thread of definition 2.6 (the hub's moved 0.50 out, root cut flat at r 44.15, 45 deg "
               "countersinks); the bayonet slots redrawn for 7.0 mm PLA ears (r4 2.0) with 45 deg roofs, 20 deg turn as r4, dip 0.4 "
               "deep (r4 0.3) so that it prints on the layer grid; the bayonet ring's bore r 34.95 (r4 35.5, lead's ruling 49) so "
               "that each PLA ear bears on about 1.15 of floor; key posts dia 5.0 (r4 3.0) with a 0.4 x 45 chamfer at the foot, ending "
               "at the bayonet ring's underside "
               "z -12.0 (r4 tips -14.79) so that the nut prints on one plane, and 0.6 under the top cone; spokes and lumps run down "
               "to that plane; lock holes dia 2.7 for the set screw to cut its thread; the r4 sight notches in the bore's underside "
               "are gone (the printed thread ring fills that zone out to r 44.75).")
    return FdmPart("M-H02", "clamp-nut", 1, body, pb, ops, supports=sups, replaces=["M-H02"], differs=differs,
                   remove="Take the nut with its six orange support pieces off the bed, lift the nut straight up off them, then pull "
                          "out any piece that stays in by its tab.",
                   fasteners=[("BP-50(lid) M3 x 6 dog-point set screw", 1, "in the lump that faces a hub notch")],
                   notes="The M3 dog-point set screw cuts its own thread in the dia 2.7 lump hole: turn it in from below with the 1.5 key."), rows


# ================================================================================================ check rows (definition 6.2)
def _row(rows, id_, what, value, limit, ok):
    rows.append("%-8s %-92s %12s  %-26s %s" % (id_, what, value if isinstance(value, str) else "%.3f" % value, limit, "ok" if ok else "FAILED"))
    return ok


def _brep(name):
    f = os.path.join(OUT, "brep", name + ".brep")
    return cq.Shape.importBrep(f) if os.path.exists(f) else None


def thread_pieces(nut_gap=None, root_cap=None):
    """The two thread zones as built in the parts (hub: lead-in at the sleeve end; nut: root cap and both countersinks)."""
    g = TH["radial_gap"] if nut_gap is None else nut_gap
    rc = NUT["root_cap"] if root_cap is None else root_cap
    p, dep, fl = TH["pitch"], TH["depth"], TH["flat"]
    hub_thr = thread_ring(MAJOR_D, p, dep, fl, HUB["z_bot"], HUB["z_thr_top"], wall=MAJOR_D / 2 - dep - HUB["r_in"], lead=HUB["lead"])
    z0, z1 = NUT["thr"]
    nut_thr = thread_ring(MAJOR_D, p, dep, fl, z0, z1, internal=True, radial_gap=g, lead_in=False, wall=44.8 - (MAJOR_D / 2 + g), root_cap=rc)
    for c in thread_cutter(MAJOR_D, p, dep, fl, z0, z1, g, pieces=True, lead=NUT["lead"])[1:]:
        nut_thr = nut_thr.cut(c)
    return hub_thr, nut_thr


def thread_rows(hub, nut, steps=12):
    """THR rows (slow: about 2 min a step): run alone with --thread (ruling 38)."""
    import time
    rows, t0 = [], time.time()
    p = TH["pitch"]
    hub_thr, nut_thr = thread_pieces()
    worst_d = 99.0
    for k in range(steps):                                                   # one turn in 12 steps, nut screwed OFF (-30 deg, -0.25 each)
        a, dz = -360.0 / steps * k, -p * k / steps
        d = min_distance(hub_thr, rot(nut_thr, a).translate(V(0, 0, dz)))
        worst_d = min(worst_d, d)
        print("THR step", k, round(d, 3), round(time.time() - t0), "s", flush=True)
    _row(rows, "THR-01", "nut thread zone turned along the helix, 12 steps of one turn (30 deg, 0.25): nearest distance to the hub's thread zone", worst_d, ">= 0.30 (ruling 36)", worst_d >= 0.30 - 1e-3)
    v0 = common_volume(hub, nut)
    _row(rows, "THR-02", "full nut against full hub, assembled (step 0): overlap (mm3)", v0, "0", v0 <= 1e-3)
    # both parts 0.15 fat on every face: a 45 deg flank 0.15 out = 0.212 in radius on each part; modelled as the nut's thread moved
    # only 0.50 - 2 x 0.212 = 0.076 out from the hub's and its root cap 0.30 lower (crest gaps understated: conservative)
    _, nut_fat = thread_pieces(nut_gap=TH["radial_gap"] - 2 * 0.15 / sin(radians(45.0)), root_cap=NUT["root_cap"] - 0.30)
    dg = min_distance(hub_thr, nut_fat)
    _row(rows, "THR-03", "both parts 0.15 fat on every face (equivalent nut thread gap 0.076, root cap 43.85): nearest distance, assembled", dg, "> 0 (still turns)", dg > 1e-3)
    rest0 = nut.cut(ring(42.5, 44.9, NUT["thr"][0] - 0.01, NUT["thr"][1] + 0.01))
    hub_rest = hub.cut(ring(42.0, 44.5, HUB["z_bot"] - 0.1, HUB["z_thr_top"]))
    worst_dx = 99.0
    for k in (0, 3, 6, 9):
        worst_dx = min(worst_dx, min_distance(hub_rest, rot(rest0, -30.0 * k).translate(V(0, 0, -p * k / 12.0))))
    _row(rows, "THR-04", "steps 0, 3, 6, 9: hub without its thread zone to the nut without its thread zone (collar, spokes, lumps)", worst_dx, ">= 0.30", worst_dx >= 0.3 - 1e-3)
    rows.append("thread rows: %.0f s" % (time.time() - t0))
    return rows


def check_rows(hub, nut, info):
    """Fast rows (a few minutes): fits, lock, bayonet path, PLA stress, walls, master faces, supports. The thread rows: thread_rows."""
    import time
    rows = []
    t0 = time.time()
    p, dep, fl = TH["pitch"], TH["depth"], TH["flat"]
    z0, z1 = NUT["thr"]
    full = (z1 - NUT["lead"]) - (z0 + NUT["lead"])                          # the hub is full from -6.3 (lead-in 0.8 from -7.1): the nut's ends decide
    _row(rows, "THR-05", "thread zone overlap nut -7.0..-0.6 in hub -7.1..0.5 (turns of 3.0)", "%.1f mm %.2f t" % (z1 - z0, (z1 - z0) / p), ">= 2 turns (2.6)", (z1 - z0) / p >= 2.0)
    _row(rows, "THR-06", "of it full form on both: nut countersinks 0.8 at -7.0 and -0.6 (hub full above -6.3)", "%.2f mm %.2f t" % (full, full / p), "info (ruling 33: 1.8)", True)
    A = pi * (MAJOR_D - 2 * dep) * full * (fl + 2 * dep * tan(radians(45.0)) * 0.5) / p
    F = 500.0
    tau = F / A
    _row(rows, "THR-07", "hub teeth shear at the root under 500 N axial (est. firm hand clamp + lift), area %.0f mm2 (MPa)" % A, tau, "<= 8 (across layers)", tau <= 8.0)
    wall = 45.0 - NUT["root_cap"]
    _row(rows, "THR-08", "hub crest r 43.80 to nut root r %.2f (root cut flat), nominal" % NUT["root_cap"], NUT["root_cap"] - MAJOR_D / 2, ">= 0.30", NUT["root_cap"] - MAJOR_D / 2 >= 0.3)
    # --- LUG: 100 N lift on one lug (16 deg block), load at the foot's mid r 56.5
    w16 = 2 * pi * 52.8 * 16.0 / 360.0
    M = 100.0 * (56.5 - 54.0)
    s_lug = M / (w16 * 3.0 ** 2 / 6.0)
    _row(rows, "LUG-01", "lug 3.0 x %.1f bent at its root r 54.0 by 100 N at r 56.5, stress in the layers (MPa)" % (2 * pi * 54 * 16 / 360), s_lug, "<= 20 (in plane)", s_lug <= 20.0)
    tp = 54.0 - HUB["post_r0"]
    wp = 2 * pi * (54.0 + HUB["post_r0"]) / 2 * 16.0 / 360.0
    s_post = 100.0 * (56.5 - (54.0 + HUB["post_r0"]) / 2) / (wp * tp ** 2 / 6.0) + 100.0 / (wp * tp)
    _row(rows, "LUG-02", "post r %.1f..54.0 (%.1f x %.1f), 100 N at r 56.5, lever from the post's middle: bending + pull ACROSS layers (MPa)" % (HUB["post_r0"], tp, wp), s_post,
         "ruling 56: about 25 accepted (<= 26)", s_post <= 26.0)
    F8 = 100.0 * 8.0 / s_post
    _row(rows, "LUG-03", "lift on one lug that keeps the post at 8 MPa across the layers (N); lid weight 10 N on three lugs", F8, "info (> 10 N)", F8 > 10.0)
    eps = s_lug / RULES["E"]
    _row(rows, "LUG-04", "lug strain at 100 N", "%.2f %%" % (100 * eps), "<= 1.0 % in use", eps <= RULES["strain_use"])
    # --- KEY posts: 3 N m carried by two of the six posts (a printed key with play)
    Tq = 3000.0
    Fp = Tq / (2 * NUT["post_r"])
    hp = 1.8
    s_p = Fp * hp / (pi * NUT["post_d"] ** 3 / 32.0)
    _row(rows, "KEY-01", "key post dia 5.0, 3 N m (est. hand torque) on 2 of 6 posts at r 58, lever 1.8: bending across layers (MPa)", s_p, "<= 8", s_p <= 8.0)
    # --- NUT against the printed dome and its master faces (C-hubnut-1)
    sk = NUT["post_skin"]
    above = _rev([(45.0, L.nut_top(45.0)), (62.5, L.nut_top(62.5)), (62.5, 5.0), (45.0, 5.0)])
    va = common_volume(nut, above) - common_volume(L.build_nut()[0], above)   # r4 has 1.08 mm3 there (the collar foot's R0.2)
    _row(rows, "NUT-01", "nut material above the top cone r 45..62.5, printed minus r4 (the clamp face on the dome; posts 0.6 under it)", va, "0 mm3", abs(va) <= 1e-3)
    dome = _brep("M-D01_dome")
    if dome is not None:
        vd = common_volume(nut, dome)
        _row(rows, "NUT-02", "nut against the printed dome M-D01 (rim's BREP): overlap (mm3)", vd, "0", vd <= 1e-3)
        vh = common_volume(hub, dome)
        _row(rows, "HUB-01", "hub against the printed dome M-D01: overlap (mm3)", vh, "0", vh <= 1e-3)
    else:
        rows.append("NUT-02 / HUB-01: fdm/out/brep/M-D01_dome.brep missing: not run")
    # --- the thickened posts against the printed lower drum through its turn (rulings 32, 56: 0.60 expected; drum locked = r4 place)
    drum = _brep("M-FW01_lower-drum")
    J_ = P["r4_joint"]
    adds = cq.Compound.makeCompound([sector(HUB["post_r0"], J_["stem_r"][0] + 0.05, 1.0, J_["lug_z"][1], a, w) for a, w in zip(J_["lug_angles"], J_["lug_w_deg"])])
    if drum is not None:
        dmin, n_ = 99.0, 0
        for da in [0.0, 3.0, 6.0, 10.0, 15.0, 20.0, 25.0, 30.0]:
            for dz in (0.0, 0.4):
                dmin = min(dmin, min_distance(adds, rot(drum, da).translate(V(0, 0, dz))))
                n_ += 1
        _row(rows, "HUB-02", "post thickening r %.1f..51.6 against the printed lower drum turned 0..30 deg out of lock, z 0 / +0.4 (%d steps)" % (HUB["post_r0"], n_), dmin, ">= 0.60 (ruling 56)", dmin >= 0.6 - 1e-3)
        vdr = common_volume(hub, drum)
        _row(rows, "HUB-03", "hub against the printed lower drum, locked: overlap (mm3)", vdr, "0", vdr <= 1e-3)
    else:
        rows.append("HUB-02/03: fdm/out/brep/M-FW01_lower-drum.brep missing: not run")
    # --- KEY-02: the 0.4 x 45 chamfer at each post's bed-face end (ruling 46, C-tools-9), measured on the solid: the post's section
    # at the bed face and 0.4 up (a full dia 5.0 post is 19.63 mm2; dia 4.2 at the bed face is 13.85 mm2)
    zb_ = NUT["z_bed"]
    ka = []
    for a in NUT["post_a"]:
        x, y = polar_xy(NUT["post_r"], a)
        cyl = lambda z0_, z1_: cylinder(NUT["post_d"] / 2 + 0.5, z0_, z1_, x, y)   # noqa: E731
        ka.append((common_volume(nut, cyl(zb_, zb_ + 0.02)) / 0.02, common_volume(nut, cyl(zb_ + 0.40, zb_ + 0.42)) / 0.02,
                   common_volume(nut, cyl(zb_ + 0.6, zb_ + 0.62)) / 0.02))
    a0_ = min(k_[0] for k_ in ka)
    a0x = max(k_[0] for k_ in ka)
    a6 = min(k_[2] for k_ in ka)
    d0 = 2 * sqrt(a0x / pi)
    _row(rows, "KEY-02", "6 key posts: section at the bed face %.2f..%.2f mm2 (dia %.2f), at +0.4 %.2f, at +0.6 %.2f mm2 (dia 5.0 = 19.63)"
         % (a0_, a0x, d0, min(k_[1] for k_ in ka), a6), "%.2f" % d0, "dia 4.2 +-0.05 (0.4 x 45)", abs(d0 - 4.2) <= 0.05 and abs(a6 - pi * 6.25) <= 0.1)
    # --- BAY: the ear (ruling 49: 6.8 wide, tip r 36.10, z -11.2..-10.0, on a chimney r 34.75) along its path in steps
    ear = box(EAR["root_r"] - 0.3, EAR["tip_r"] + 0.5, -EAR["w"] / 2, EAR["w"] / 2, EAR["z"][0], EAR["z"][1]).intersect(
        ring(EAR["root_r"] - 0.3, EAR["tip_r"], -20.0, 0.0))
    c, tr_, zt_ = EAR["top_chamfer"], EAR["tip_r"], EAR["z"][1]
    ear = ear.cut(_rev([(tr_ - c - 0.1, zt_ + 0.1), (tr_ + 1.0, zt_ + 0.1), (tr_ + 1.0, zt_ - c - 1.0)]))   # 0.3 x 45 along the tip's arc
    chim = ring(CHIM["r"][0], CHIM["r"][1], CHIM["z"][0], CHIM["z"][1])
    lift = NUT["dip"]
    n_steps, worst_v, worst_g, worst_r = 0, 0.0, 99.0, 99.0
    nut_nofloor = nut.cut(box(-70, 70, -70, 70, -20.0, EAR["z"][0] + 0.005))
    for k in range(3):
        ai, al = NUT["entry"][k], NUT["locked"][k]
        path = [(ai, zz) for zz in (-3.0, -2.0, -1.2, -0.6, 0.0, lift + 0.01)] + [(ai + (al - ai) * i / 10.0, lift + 0.01) for i in range(11)] + [(al, 0.01)]
        for a, dz in path:
            e = rot(ear.translate(V(0, 0, dz)), a)
            v = common_volume(e, nut) + common_volume(chim.translate(V(0, 0, dz)), nut)
            worst_v = max(worst_v, v)
            n_steps += 1
            if dz == lift + 0.01 and a != ai:
                worst_r = min(worst_r, min_distance(e, nut.cut(box(-70, 70, -70, 70, -20.0, EAR["z"][0] + lift + 0.005))))
            if a == al and dz == 0.01:
                worst_g = min(worst_g, min_distance(e, nut_nofloor))
    _row(rows, "BAY-01", "proxy cap (ear 6.8, tip r 36.10, chimney r 34.75) up the leg, 20 deg turn 0.4 up, into the dip: overlap, %d steps (mm3)" % n_steps, worst_v, "0", worst_v <= 1e-3)
    _row(rows, "BAY-02", "ear seated in the dip: nearest nut face other than the dip floor (ends, roof, slot bottom)", worst_g, ">= 0.30 (free)", worst_g >= 0.29)
    _row(rows, "BAY-03", "ear riding on the upper floor through the turn: nearest nut face other than the floor (roof, sides)", worst_r, ">= 0.30 (free)", worst_r >= 0.29)
    old = box(35.0, 36.7, -3.5, 3.5, EAR["z"][0], EAR["z"][1]).intersect(ring(35.0, 36.20, -20.0, 0.0))   # the closed 7.0 ear, tip r 36.20
    d_old = min(min_distance(rot(old.translate(V(0, 0, 0.01)), al_), nut_nofloor) for al_ in NUT["locked"])
    _row(rows, "BAY-10", "slots kept as closed: the old 7.0 ear (tip r 36.20) seated, nearest nut face other than the dip floor (ends 3.80, bottom r 36.50)", d_old,
         "0.30 +-0.01", abs(d_old - 0.30) <= 0.01)
    dch = min(min_distance(chim.translate(V(0, 0, dz)), nut) for dz in (-3.0, 0.0, lift + 0.01))
    _row(rows, "BAY-05", "proxy chimney r 34.75 to the nut (ring bore r %.2f), below / seated / riding" % NUT["bore_r"], dch, ">= 0.20 (locating)", dch >= 0.2 - 2e-3)
    dhub = min(min_distance(chim.translate(V(0, 0, dz)), hub) for dz in (0.0, lift + 0.01))
    _row(rows, "BAY-06", "proxy chimney r 34.75 (to z 8.25) to the printed hub (well bore r 35.45), seated / riding", dhub, ">= 0.30", dhub >= 0.3 - 2e-3)

    def bearing(k, shift, tip_short=0.0):
        """Floor under a seated ear k: the ear moved 'shift' inward along its centre line (cap off centre), its tip 'tip_short'
        shorter; returns (area mm2, smallest radial overlap at the centre line and at both flanks)."""
        al = NUT["locked"][k]
        e0 = ear.cut(ring(EAR["tip_r"] - tip_short, 60.0, -20.0, 0.0)) if tip_short else ear
        e = rot(e0.translate(V(-shift, 0, -0.1)), al)                       # 0.1 down: the overlap with the nut is the floor under it
        area = common_volume(e, nut) / 0.1
        ov = 99.0
        for y in (-EAR["w"] / 2 + 0.1, 0.0, EAR["w"] / 2 - 0.1):
            sl = rot(box(30.0, 40.0, y - 0.05, y + 0.05, -20.0, 0.0), al)
            ov = min(ov, common_volume(e.intersect(sl), nut) / (0.1 * 0.1))
        return area, ov
    b_n = [bearing(k, 0.0) for k in range(3)]
    b_o = [bearing(k, 0.20) for k in range(3)]
    b_w = [bearing(k, 0.35 + 0.15, 0.15) for k in range(3)]
    _row(rows, "BAY-07", "floor under each seated ear, nominal: bearing area %s mm2, radial overlap (bore r 34.95 to tip r 36.10)" % "/".join("%.1f" % b[0] for b in b_n),
         min(b[1] for b in b_n), ">= 0.5 (ruling 49)", min(b[1] for b in b_n) >= 0.5)
    _row(rows, "BAY-08", "same, cap 0.20 off centre away from the ear (its locating gap): area %s mm2, overlap" % "/".join("%.1f" % b[0] for b in b_o),
         min(b[1] for b in b_o), ">= 0.5 (ruling 49)", min(b[1] for b in b_o) >= 0.5)
    _row(rows, "BAY-09", "same, ear tip 0.15 short, bore 0.15 large (the cap then shifts 0.35 + 0.15 relative): area %s mm2, overlap" % "/".join("%.1f" % b[0] for b in b_w),
         min(b[1] for b in b_w), ">= 0.5 (ruling 49)", min(b[1] for b in b_w) >= 0.5 - 2e-3)
    Fe = 50.0
    lev = 0.5 * (NUT["bore_r"] + EAR["tip_r"]) - EAR["root_r"]              # chimney face r 34.75 to the middle of the bearing strip
    Wz = EAR["w"] * 1.2 ** 2 / 6.0
    s_e = Fe * lev / Wz
    _row(rows, "BAY-04", "ear 6.8 x 1.2, root r 34.75, lever %.2f to the middle of its floor: in-plane bending at 50 N on ONE ear (est. a hard "
         "pull; beam theory, conservative for L/h %.2f); 20 MPa is reached at %.0f N on one ear; shear %.1f MPa (cart's part: info)"
         % (lev, lev / 1.2, 20.0 * Wz / lev, Fe / (EAR["w"] * 1.2)), s_e, "info (20 in plane)", True)
    # --- BORE: the 0.55 of ring grown inward (r 34.95 to 35.5, z -12.0 to -8.3) against every printed part in fdm/out/brep
    grown = nut.intersect(ring(NUT["bore_r"] - 0.1, P["bay_r"][0], NUT["z_bed"] - 0.1, P["bay_z"][1] + 0.1))
    gb = grown.BoundingBox()
    dmin_b, near_b, cart_b = 99.0, "-", []
    for f_ in sorted(os.listdir(os.path.join(OUT, "brep"))):
        nm_ = f_[:-5]
        if not f_.endswith(".brep") or nm_ in ("M-H02_clamp-nut", "M-D01_dome-test-slice", "M-D02_seat-ring_for-320-bed") or nm_.startswith("M-X"):
            continue                                                         # tools and fit test are not in the lid; the slice and the 320 ring are spares
        sh = _brep(nm_)
        bb = sh.BoundingBox()
        if bb.xmin > gb.xmax + 1 or bb.xmax < gb.xmin - 1 or bb.ymin > gb.ymax + 1 or bb.ymax < gb.ymin - 1 or bb.zmin > gb.zmax + 1 or bb.zmax < gb.zmin - 1:
            continue
        d_ = min_distance(grown, sh)
        v_ = common_volume(grown, sh) if d_ < 1e-3 else 0.0
        if nm_.startswith("M-C"):
            cart_b.append("%s %.3f / %.2f mm3" % (nm_, d_, v_))
            continue
        if d_ < dmin_b:
            dmin_b, near_b = d_, nm_
    _row(rows, "BORE-01", "nut ring grown to r %.2f (vol %.0f mm3): nearest printed part of other packages (%s)" % (NUT["bore_r"], grown.Volume(), near_b), dmin_b, ">= 0.20", dmin_b >= 0.2 - 2e-3)
    rows.append("BORE-02  info: grown ring against the cart's printed BREPs (cart adapts, ruling 49): %s" % ("; ".join(cart_b) or "none near"))
    # --- LOCK: the dog-point set screw in the lump that faces the notch at 240 deg, its end flush with the lump's underside
    from bought import hardware
    sx, sy = polar_xy(NUT["lump_r"], 240.0)
    tip = NUT["z_bed"] + 6.0
    scr = hardware.dog_point_m3x6(worst=True).mirror("XY").translate(V(sx, sy, tip - 6.0))
    vh = common_volume(scr, hub)
    _row(rows, "LOCK-01", "M3 x 6 dog-point screw, end flush with the lump's underside, dog up in the hub notch at 240 deg: overlap with the hub", vh, "0", vh <= 1e-3)
    dh = min_distance(scr, hub)
    _row(rows, "LOCK-02", "screw to the hub (dog dia 2.0 in the 2.6 notch: 0.30 a side, ruling 37)", dh, ">= 0.30 (bought)", dh >= 0.3 - 2e-3)
    _row(rows, "LOCK-03", "dog tip (z %.1f) under the foot of the notch's gable z %.1f" % (tip, HUB["z_bot"] + HUB["notch"][1]), HUB["z_bot"] + HUB["notch"][1] - tip, ">= 0", HUB["z_bot"] + HUB["notch"][1] - tip >= 0)
    _row(rows, "LOCK-04", "screw thread cut in PLA: from the socket end to the lump top z -8.0 (mm)", -8.0 - (tip - 6.0), ">= 3.5 (est. holds a set screw)", -8.0 - (tip - 6.0) >= 3.5)
    dog_in = tip - HUB["z_bot"]
    _row(rows, "LOCK-05", "dog tip above the hub sleeve's end (into the notch)", dog_in, ">= 0.8", dog_in >= 0.8)
    vn = common_volume(scr, nut)
    _row(rows, "LOCK-06", "screw against the nut (the screw cuts its thread in the dia 2.7 hole: the thread's own crush is not modelled)", "%.2f" % vn, "info", True)
    # --- WALL
    _row(rows, "WALL-01", "nut collar wall at the thread root: r 45.0 - %.2f (root cut flat; r4 collar kept)" % NUT["root_cap"], wall, ">= 0.85 (ruling 34)", wall >= 0.85 - 1e-6)
    _row(rows, "WALL-02", "hub sleeve wall under the thread root (r 41.85 to 42.8)", MAJOR_D / 2 - dep - HUB["r_in"], ">= 0.90", MAJOR_D / 2 - dep - HUB["r_in"] >= 0.9)
    _row(rows, "WALL-03", "bayonet ring wall behind the slot (r 36.5 to 37.4)", P["bay_r"][1] - NUT["slot_r"][1], ">= 0.90", P["bay_r"][1] - NUT["slot_r"][1] >= 0.9 - 1e-6)
    wr = (37.4 - (36.5 - (-9.3 - NUT["roof_bot"]))) * sin(radians(45.0))
    _row(rows, "WALL-04", "bayonet ring: slot roof (45 deg from r 36.5, z %.1f) to the ring's outer 1 x 45 chamfer, normal" % NUT["roof_bot"], wr, "info (r4 shape; 0.78 before)", True)
    # --- AIR (ruling 11): the open annulus inside the hub's sleeve at z -3.0 (between the well r 36.6 and the bore), on the solids
    t = 0.2
    def open_area(h, r_out):
        return pi * (r_out ** 2 - 36.6 ** 2) - common_volume(h, ring(36.6, r_out, -3.1, -3.1 + t)) / t
    a_p = open_area(hub, HUB["r_in"])
    a_4 = open_area(L.build_hub().shape, P["sleeve_r_in"])
    _row(rows, "AIR-01", "open annulus in the hub's sleeve at z -3.0: printed %.0f mm2 against r4 %.0f mm2 (%%)" % (a_p, a_4), 100.0 * (a_p / a_4 - 1.0), ">= -5 (ruling 11)", a_p / a_4 - 1.0 >= -0.05)
    # --- supports (rulings 20, 21): tops on the 0.2 grid
    for nm, key in (("hub", "hub_support_rows"), ("nut", "nut_support_rows")):
        rr = info.get(key)
        if rr:
            off = [x for x in rr if abs(x[1] / 0.2 - round(x[1] / 0.2)) > 1e-3]
            _row(rows, "SUP-" + nm, "%s fin tops, print z (t = toothed, under a level face): %s" % (nm, ", ".join("%.1f%s" % (x[1], "t" if x[2] == "level" else "") for x in rr)),
                 "%d off grid" % len(off), "0 off", not off)
    rows.append("check rows: %.0f s" % (time.time() - t0))
    return rows


# ================================================================================================ main
def _fine_export():
    """The helical flanks need a finer STL than tools.export's default (0.01 / 0.1 rad): at the default the long facets of the
    lofted thread surfaces read as 60 deg slopes in printcheck (a 7.5 mm thread ring alone: 5 slope faults at 0.01 / 0.1, none at
    0.005 / 0.03). This wraps tools.export for THIS process only (tools.py is not edited); the lead's release must export
    M-H01 and M-H02 at 0.005 / 0.03 too (hand-over, open points)."""
    import fdm.tools as T
    if getattr(T.export, "_hubnut", False):
        return
    base = T.export

    def export(p, tol=0.005, ang=0.03):
        return base(p, tol, ang)
    export._hubnut = True
    T.export = export


def build_parts(only=None):
    parts, info = [], {}
    if only in (None, "M-H01"):
        p, rows = hub_part()
        parts.append(p)
        info["hub_support_rows"] = rows
    if only in (None, "M-H02"):
        p, rows = nut_part()
        parts.append(p)
        info["nut_support_rows"] = rows
    return parts, info


if __name__ == "__main__":
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    if "--checksonly" in args or "--thread" in args:                         # rows on the last run's solids (fdm/out/brep), appended
        hb = cq.Shape.importBrep(os.path.join(OUT, "brep", "M-H01_hub.brep"))
        nb = cq.Shape.importBrep(os.path.join(OUT, "brep", "M-H02_clamp-nut.brep"))
        if "--thread" in args:
            rows, title = thread_rows(hb, nb), "thread rows of package hubnut (second command, ruling 38)"
        else:
            info = {}
            for k_ in ("hub", "nut"):
                f_ = os.path.join(OUT, "hubnut_%s_support_tops.txt" % k_)
                if os.path.exists(f_):
                    info[k_ + "_support_rows"] = [(l_.split()[0], float(l_.split()[1]), l_.split()[2]) for l_ in open(f_).read().split("\n") if l_.strip()]
            rows, title = check_rows(hb, nb, info), "check rows of package hubnut"
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\n%s (id, what is measured, value, limit, ok)\n" % title + "\n".join(rows) + "\n%s: %d FAILED\n" % (title.split(" of ")[0], bad)
        open(os.path.join(OUT, "hubnut_report.txt"), "a").write(txt)
        print(txt)
        sys.exit(1 if bad else 0)
    parts, info = build_parts(only)
    for k_ in ("hub", "nut"):
        if info.get(k_ + "_support_rows"):
            open(os.path.join(OUT, "hubnut_%s_support_tops.txt" % k_), "w").write("\n".join("%s %.2f %s" % (str(x[0]).replace(" ", "_"), x[1], x[2]) for x in info[k_ + "_support_rows"]) + "\n")
    _fine_export()
    rc = run_package("hubnut", parts, slicer="--fast" not in args)
    if "--nochecks" not in args and only is None:
        rows = check_rows(parts[0].body, parts[1].body, info)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package hubnut (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "hubnut_report.txt"), "a").write(txt)
        print(txt)
        rc = rc or (1 if bad else 0)
    sys.exit(rc)
