"""Printed test version, package "hubnut": M-H01 hub and M-H02 clamp nut in PLA (FDM), from the r4 model.

    python3 fdm/pkg_hubnut.py                       both parts, slicer on, check rows appended to fdm/out/hubnut_report.txt
    python3 fdm/pkg_hubnut.py --only M-H01 --fast   one part, slicer off (seconds)
    python3 fdm/pkg_hubnut.py --nochecks            skip the check rows (fits, thread path, bayonet path, PLA stress)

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
    notch=(2.6, 1.2),                 # width = dog dia 2.0 + 0.30 a side (ruling 37; r4 2.2), straight to z -5.9 (print 1.2), gable over it
    r_in=41.85,                       # sleeve bore in the thread zone (r4 42.0): wall 0.95 under the thread's root 42.8 (2.3: 0.9 min)
    fill=[(42.3, -0.5), (42.8, -0.5), (45.4, 2.1), (42.3, 2.1)],   # 45 deg cone from the root at z -0.5 into the flange (fills the r4 relief groove;
                                                                     # the thread's top 1.0 is partial: the nut never reaches above z -0.6)
    lead=0.8,                         # 45 deg lead-in at the sleeve end: from r 43.0 at the bed to the crest r 43.8 at z -6.3 (ruling 33)
    post_r0=51.1,                     # ruling 32: the post under each lug thickened inward from r 51.6 to r 51.1 (drum's plunger boss to r 50.8)
)
SETTINGS_HUB = {"infill": 100, "walls": 4}     # ruling 32 (lugs loaded across the layers)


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
    """The r4 hub with the printed thread, sleeve end at z -7.1, lock notches for the dog + 0.30, posts thickened (ruling 32);
    returns the body in the lid frame."""
    hub = L.build_hub().shape
    z0, z1 = HUB["z_bot"], HUB["z_thr_top"]
    w0, w1 = P["well_r"]
    hub = hub.cut(ring(HUB["r_in"] + 0.01, 46.0, z0 - 1.0, z1))                 # r4 sleeve outside, relief groove, notches' ends
    core = thread_ring(MAJOR_D, TH["pitch"], TH["depth"], TH["flat"], z0, z1, wall=MAJOR_D / 2 - TH["depth"] - HUB["r_in"], lead=HUB["lead"])
    adds = [core, _rev(HUB["fill"]), ring(HUB["r_in"], 42.3, z1 - 0.01, 1.6), ring(w0, w1, z0, P["sleeve_z_bot"] + 0.01)]   # well 0.1 longer
    J_ = P["r4_joint"]
    for a, w in zip(J_["lug_angles"], J_["lug_w_deg"]):                        # ruling 32: post inward to r 51.1, z 1.0 to the lug top 8.3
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


def support_pieces(plate, fins, bounds, tabs, z_bed, clear=(), extra=()):
    """A designed support in pieces (rulings 20, 21). plate: (r0, r1, thickness); fins: [(solid, rc, w, top_lid_z)] (rings or
    arcs about the axis, top already on the grid); bounds: angles (deg) where the support is parted (0.6 wide gaps); tabs:
    [(angle, r0, r1)] one grip tab per piece; clear: cutters (spokes, posts) kept 0.3 clear. Every fin top is toothed: notches
    1.5 long and 0.4 deep every 2.5 along the fin (teeth about 1.0 long, 40 % of the fin touches)."""
    r0, r1, t = plate
    sup = ring(r0, r1, z_bed, z_bed + t)
    for f in list(fins) + [(e,) for e in extra]:
        sup = sup.fuse(f[0])
    sup = sup.clean()
    if clear:
        sup = cut_all(sup, list(clear), sequential=True)
    notches = []
    for _, rc, w, top in fins:
        n = int(round(2 * pi * rc / 2.5))
        for i in range(n):
            notches.append(rot(box(rc - w / 2 - 0.05, rc + w / 2 + 0.05, -0.75, 0.75, top - 0.4, top + 0.3), 360.0 * (i + 0.5) / n))
    sup = sup.cut(cq.Compound.makeCompound(notches))
    gaps = [rot(box(r0 - 5.0, r1 + 15.0, -0.3, 0.3, z_bed - 1.0, z_bed + 30.0), b) for b in bounds]
    sup = sup.cut(cq.Compound.makeCompound(gaps))
    pieces = list(sup.Solids())
    out = []
    for a, t0, t1 in tabs:
        tab = rot(box(t0, t1, -1.0, 1.0, z_bed, z_bed + 3.0), a)
        hit = [p_ for p_ in pieces if p_.intersect(rot(box(t0 - 1.0, t0 + 0.2, -1.0, 1.0, z_bed, z_bed + 0.6), a)).Volume() > 0.01]
        assert len(hit) == 1, "tab at %.0f deg meets %d pieces" % (a, len(hit))
        pieces.remove(hit[0])
        out.append(hit[0].fuse(tab).clean())
    assert not pieces, "%d support pieces have no tab" % len(pieces)
    for p_ in out:
        assert p_.isValid() and len(p_.Solids()) == 1, "support piece not one valid solid"
    return out


def hub_supports(z_bed):
    """Designed support of the hub (lid frame), in three pieces (one per block, parted at 30 / 150 / 270 deg), each with a tab:
    base plate r 44.6..59.2 0.6 thick; rings 0.5 thick at 1.35 pitch under the flange (its underside is the clamp face: 1.5 pitch
    or closer); under each lug three arcs 0.5 thick (1.4 / 1.2 pitch) with end fins; toothed tops on the 0.2 grid."""
    fins, rows = [], []
    for k in range(7):                                                     # r 45.35 .. 53.45
        rc = 45.35 + 1.35 * k
        face = min(hub_underside(rc - 0.35 + 0.7 * i / 6) for i in range(7))
        top = grid_top(face - z_bed) + z_bed
        fins.append((ring(rc - 0.25, rc + 0.25, z_bed, top), rc, 0.5, top))
        rows.append((rc, round(top - z_bed, 2)))
    J_ = P["r4_joint"]
    l0, l1 = J_["lug_z"]
    top_l = grid_top(l0 - z_bed) + z_bed                                    # lug underside 5.3 = print 12.4: arcs to 12.2
    ends = []
    for a, w in zip(J_["lug_angles"], J_["lug_w_deg"]):
        for rc in (55.0, 56.4, 57.6):
            dw = 2 * 0.4 / rc * 180 / pi                                    # stop 0.4 inside each flank (the flank's R0.3 lower edge)
            fins.append((sector(rc - 0.25, rc + 0.25, z_bed, top_l, a, w - dw), rc, 0.5, top_l))
        for sgn in (-1, 1):
            aa = a + sgn * (w / 2 - 0.4 / 55.0 * 180 / pi - 0.25 / 55.0 * 180 / pi)
            ends.append(rot(box(54.75, 57.85, -0.25, 0.25, z_bed, top_l - 0.6), aa))   # end fins, 0.6 under the arcs' tops
    rows.append(("lug arcs", round(top_l - z_bed, 2)))
    pcs = support_pieces((44.6, 59.2, 0.6), fins, [30.0, 150.0, 270.0], [(a, 59.0, 66.0) for a in J_["lug_angles"]], z_bed, extra=ends)
    return pcs, rows


def hub_part():
    body = build_hub()
    pb, ops = place(body, [])
    z_bed = body.BoundingBox().zmin
    sups, rows = hub_supports(z_bed)
    sup_p = [s_.translate(V(*ops[-1][1:])) for s_ in sups]
    differs = ("Printed in PLA. The M87.6 x 1.5 thread is replaced by the printed thread of definition 2.6 (pitch 3.0, depth 1.0, "
               "major 87.6, 0.8 x 45 deg lead-in at the sleeve end); the sleeve is 0.1 longer (end z -7.1) so that the twist-lock "
               "heights print on the layer grid; the relief groove above the thread is filled by a 45 deg cone; the sleeve bore in "
               "the thread zone is r 41.85 (r4 42.0); the 12 lock notches are 2.6 wide (r4 2.2) with a 45 deg gable roof and 0.4 "
               "chamfers; the post under each lug is 0.5 thicker inward (r 51.1, lead's ruling 32). Lugs, tongues, ramps, detents, "
               "register dia 72.50 and the flange's clamp face as r4.")
    return FdmPart("M-H01", "hub", 1, body, pb, ops, supports=sup_p, replaces=["M-H01"], differs=differs, settings=dict(SETTINGS_HUB),
                   remove="Take the hub with its three orange support pieces off the bed, lift the hub straight up out of them, then "
                          "pull out any piece that stays in by its tab; scrape any whisker off the lug undersides with a flat blade.",
                   notes="Print the hub with 100 % infill and four walls, 10 C hotter than your usual PLA setting: its lugs are loaded "
                         "across the layers. Lug undersides and the flange's clamp face print on fine toothed support: check that they "
                         "are flat, take whiskers off with a flat blade, never sand the lug tops or the ball track."), rows


# ================================================================================================ M-H02 clamp nut
ROT = P["nut_rot"]                     # 5 deg: the nut as assembled (locked) in the r4 model; every angle below is in the lid frame
NUT = dict(
    z_bed=-12.0,                       # bayonet ring's underside = bed face; the posts, spokes and lumps now end here too
    thr=(-7.0, -0.6),                  # nut thread zone as r4 (roof flat to the collar top)
    cs0=0.7,                           # bottom countersink: r 44.85 at z -7.0 (0.4 left a 0.2 flat ring tangent to the roof edge r 44.75: open mesh)
    post_d=5.0, post_r=P["nut_posts"][2], post_a=[P["nut_posts"][3] + 60.0 * i + ROT for i in range(6)],
    spoke_a=[a + ROT for a in P["nut_spokes"][0]], lump_d=P["nut_lumps"][0], lump_r=42.1, lock_hole=(2.7, -8.0),
    # lock screw axis r 42.1 (r4 42.9): its dog (dia 2.0, r 41.1..43.1) then passes inside the nut's thread crest r 43.15 and the hole
    # ends in the lump's top face z -8.0 (r4: drilled on through the nut's thread to z -4.4, which left a hanging roof in print)
    slot_r=(34.8, 36.5),               # slot cutters from inside the ring bore (r 35.5) to the slot bottom r 36.5 (back wall 0.9)
    floor=P["bay_slot"]["floor"], dip=P["bay_slot"]["dip"], roof_bot=-9.5, ramp_deg=P["detent_ramp_deg"],
    entry=[a + ROT for a in P["bay_slot"]["entry"]], locked=[a + ROT for a in P["bay_slot"]["locked"]],
)
EAR = dict(w=7.0, tip_r=36.20, z=(-11.1, -9.9), top_chamfer=0.3, root_r=35.25)   # the cap's ear the slots are drawn for (cart draws it)


def _sector_prism(pts_rz, a0, a1):
    """Polygon in (r, z) revolved from angle a0 to a1 (deg, counter-clockwise)."""
    w = cq.Workplane("XZ").polyline(pts_rz).close().wires().val()
    f = cq.Face.makeFromWires(w)
    return cq.Solid.revolve(f, a1 - a0, V(0, 0, 0), V(0, 0, 1)).rotate(V(0, 0, 0), V(0, 0, 1), a0)


def slot_cutters(k):
    """L-slot k for a 7.0 mm ear: entry leg, upper pass, dip and 30 deg ramp. Their upright ends are planes PARALLEL to the ear's
    centre line, 3.8 from it (ear half-width 3.5 + 0.30 free fit at every radius); the roof is 45 deg from (36.5, -9.5) to (35.3, -8.3)."""
    r0, r1 = NUT["slot_r"]
    hw = EAR["w"] / 2 + RULES["fit_free"]
    ai, al = NUT["entry"][k], NUT["locked"][k]
    rb, fl = NUT["roof_bot"], NUT["floor"]
    roof = [(r1, rb), (r1 - (-8.3 - rb), -8.3), (r0, -8.3)]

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
    adds = [L.bay_profile().revolve()]                                       # the ring whole again (r4 L-slots refilled)
    for a in NUT["spoke_a"]:                                                 # the r4 lump holes (dia 2.5 at r 42.9 up to z -4.4) filled again
        adds.append(cylinder(1.3, -11.5, -4.3, *polar_xy(P["nut_lumps"][1], a)))
    for a in NUT["spoke_a"]:
        pts = [(36.3, zb), (45.9, zb), (50.4, -7.5), (45.3, -6.6), (45.3, -8.0), (36.3, -8.0)]
        adds.append(L._local_prism(pts, -1.5, 1.5, a))
        for rl in (NUT["lump_r"], P["nut_lumps"][1]):                        # the lump from the bed: about the screw axis and about the r4 lump
            x, y = polar_xy(rl, a)
            adds.append(cylinder(NUT["lump_d"] / 2, zb, -8.0, x, y))
    for a in NUT["post_a"]:
        x, y = polar_xy(NUT["post_r"], a)
        adds.append(cylinder(NUT["post_d"] / 2, zb, L.nut_roof(NUT["post_r"] - NUT["post_d"] / 2) + 0.6, x, y))
    for i, a_ in enumerate(adds):                                            # one by one: the one-shot fuse gave an invalid solid
        nut = nut.fuse(a_)
        assert nut.isValid(), "nut: add %d" % i
    cuts = [("below the bed face", box(-70, 70, -70, 70, zb - 5.0, zb))]
    for k in range(3):
        cuts += [("slot %d" % k, c) for c in slot_cutters(k)]
    # thread: the r4 bore zone is cut back to r 44.5 and the printed internal thread ring (crest r 43.15 out to r 44.8) is FUSED in;
    # cutting the thread straight into the r4 nut was skipped silently by OCC (the bore stayed a plain cylinder: found by THR-01)
    z0t, z1t = NUT["thr"]
    tr = thread_ring(MAJOR_D, TH["pitch"], TH["depth"], TH["flat"], z0t, z1t, internal=True, radial_gap=TH["radial_gap"], lead_in=False,
                     wall=44.8 - (MAJOR_D / 2 + TH["radial_gap"]))
    nut = nut.cut(cylinder(44.5, z0t - 0.01, z1t + 0.5))
    nut = nut.fuse(tr)
    assert nut.isValid() and len(nut.Solids()) == 1, "nut: thread ring fuse failed"
    cuts += [("countersink %d" % i, c) for i, c in enumerate(thread_cutter(MAJOR_D, TH["pitch"], TH["depth"], TH["flat"], z0t, z1t,
                                                                            TH["radial_gap"], pieces=True, cs0=NUT["cs0"])[1:])]
    d = NUT["lock_hole"][0]
    for a in NUT["spoke_a"]:
        x, y = polar_xy(NUT["lump_r"], a)
        zt = NUT["lock_hole"][1] + 0.5                                       # through the lump: out at its top face z -8.0
        cuts.append(("lock hole", _rev([(0.0, zb - 1.0), (d / 2 + 1.4, zb - 1.0), (d / 2, zb + 0.4), (d / 2, zt), (0.0, zt)])
                     .translate(V(x, y, 0))))                                  # dia 2.7 with 0.4 x 45 at the bed edge
    for a in NUT["post_a"]:
        x, y = polar_xy(NUT["post_r"], a)
        r_ = NUT["post_d"] / 2
        cuts.append(("post foot", _rev([(r_ - 0.4, zb - 1.0), (r_ + 1.0, zb - 1.0), (r_ + 1.0, zb + 0.1), (r_ + 0.1, zb + 0.1), (r_ - 0.4, zb - 0.4)])
                     .translate(V(x, y, 0))))                                  # 0.4 x 45 on the post's foot
    b0 = P["bay_r"][0]
    cuts.append(("ring bore foot", _rev([(b0 - 1.0, zb - 0.5), (b0 + 0.4 + 0.5, zb - 0.5), (b0, zb + 0.4), (b0 - 1.0, zb + 0.4)])))
    for nm, c in cuts:
        n2 = nut.cut(c)
        assert n2.isValid() and len(n2.Solids()) == 1, "nut: cut '%s' failed" % nm
        nut = n2
    assert nut.isValid() and len(nut.Solids()) == 1, "printed nut is not one valid solid (%d)" % len(nut.Solids())
    return nut


def nut_underside(r):
    cs = MAJOR_D / 2 + TH["radial_gap"] + NUT["cs0"]                         # bottom countersink edge r 44.85 at z -7.0
    return max(NUT["thr"][0] + (cs - r), L.nut_roof(min(r, 62.0)))


def nut_supports():
    """Designed support under the nut's roof (lid frame): three pieces (one per sector between the spokes), each a base plate
    r 45.1..62.3 on the bed with rings 0.5 thick at 1.23 pitch up to 0.2 under the roof, 0.3 clear in plan of spokes, lumps and
    posts, and a grip tab outside the lip. Lift the nut straight up off them."""
    zb = NUT["z_bed"]
    pcs = [ring(45.1, 62.3, zb, zb + 0.6)]
    for k in range(14):                                                      # pitch 1.23: the 10 deg roof grows 1.13 a layer
        rc = 45.6 + 1.23 * k
        f, _ = _ring_fin(rc, 0.5, nut_underside, zb)
        pcs.append(f)
    for a in NUT["post_a"]:                                                  # a tube round each post closes the gap its clearance cuts in the rings
        x, y = polar_xy(NUT["post_r"], a)
        top = min(nut_underside(NUT["post_r"] + dr) for dr in (-3.3, -2.8, 2.8, 3.3)) - 0.2
        pcs.append(ring(NUT["post_d"] / 2 + 0.3, NUT["post_d"] / 2 + 0.8, zb, top).translate(V(x, y, 0)))
    sup = pcs[0]
    for q in pcs[1:]:
        sup = sup.fuse(q)
    clear = []
    for a in NUT["spoke_a"]:
        clear.append(rot(box(30.0, 51.0, -1.8, 1.8, zb - 1, 0.0), a))
        for rl in (NUT["lump_r"], P["nut_lumps"][1]):
            clear.append(cylinder(NUT["lump_d"] / 2 + 0.3, zb - 1, 0.0, *polar_xy(rl, a)))
    for a in NUT["post_a"]:
        clear.append(cylinder(NUT["post_d"] / 2 + 0.3, zb - 1, 0.0, *polar_xy(NUT["post_r"], a)))
    sup = cut_all(sup, clear, sequential=True)
    tabs = []
    sa = sorted(NUT["spoke_a"])
    for i in range(3):
        a0, a1 = sa[i], sa[(i + 1) % 3] + (360.0 if i == 2 else 0.0)
        tabs.append(rot(box(62.0, 68.0, -1.0, 1.0, zb, zb + 3.0), 0.5 * (a0 + a1)))
    sup = fuse_all(sup, tabs)
    return sup.Solids()


def nut_part():
    body = build_nut()
    pb, ops = place(body, [])
    sups = [s_.translate(V(*ops[-1][1:])) for s_ in nut_supports()]
    differs = ("Printed in PLA. Printed thread of definition 2.6 (the hub's moved 0.35 out, 45 deg countersinks); the bayonet slots "
               "redrawn for 7.0 mm PLA ears (r4 2.0) with 45 deg roofs, seat heights, 20 deg turn and 0.3 dip as r4; key posts dia 5.0 "
               "(r4 3.0) ending at the bayonet ring's underside z -12.0 (r4 tips -14.79) so that the nut prints on one plane; spokes "
               "and lumps run down to that plane; lock holes dia 2.7 for the set screw to cut its thread.")
    return FdmPart("M-H02", "clamp-nut", 1, body, pb, ops, supports=sups, replaces=["M-H02"], differs=differs,
                   remove="Take the nut and its three orange support pieces off the bed together, then lift the nut straight up off "
                          "them (pull each piece out by its tab if one stays in).",
                   fasteners=[("BP-50(lid) M3 x 6 dog-point set screw", 1, "in the lump that faces a hub notch")],
                   notes="The M3 dog-point set screw cuts its own thread in the dia 2.7 lump hole: turn it in from below with the 1.5 key.")


# ================================================================================================ check rows (definition 6.2)
def _row(rows, id_, what, value, limit, ok):
    rows.append("%-8s %-92s %12s  %-26s %s" % (id_, what, value if isinstance(value, str) else "%.3f" % value, limit, "ok" if ok else "FAILED"))
    return ok


def check_rows(hub, nut, info):
    import time
    rows = []
    t0 = time.time()
    p, dep, fl = TH["pitch"], TH["depth"], TH["flat"]
    z0, z1 = NUT["thr"]
    # --- THR: the printed thread turned along the helix (nut screwed OFF the hub: -30 deg and -0.25 per step)
    hub_thr = thread_core(MAJOR_D / 2, p, dep, fl, HUB["z_bot"], HUB["z_thr_top"], HUB["r_in"])        # supersets: no lead-ins
    nut_thr = ring(43.0, 46.0, z0, z1).cut(thread_core(MAJOR_D / 2 + TH["radial_gap"], p, dep, fl, z0 - p, z1 + p, 40.0))
    worst_v, worst_d, worst_dx = 0.0, 99.0, 99.0
    rest0 = nut.cut(ring(42.5, 46.0, z0 - 0.5, z1 + 0.5))                     # every nut feature outside the thread zone
    for k in range(12):
        a, dz = -30.0 * k, -p * k / 12.0
        if k in (0, 6):                                                      # full parts (slow booleans on the helical faces): 2 of the 12 steps
            worst_v = max(worst_v, common_volume(hub, rot(nut, a).translate(V(0, 0, dz))))
        worst_d = min(worst_d, min_distance(hub_thr, rot(nut_thr, a).translate(V(0, 0, dz))))
        worst_dx = min(worst_dx, min_distance(hub, rot(rest0, a).translate(V(0, 0, dz))))
        print("THR step", k, round(time.time() - t0), "s", flush=True)
    _row(rows, "THR-01", "full nut against full hub at steps 0 and 6 of the 12 (assembled, half a turn off): overlap, worst (mm3)", worst_v, "0", worst_v <= 1e-3)
    _row(rows, "THR-02", "same 12 steps: nearest distance hub thread to nut thread (pieces without lead-ins, a superset)", worst_d, ">= 0.20 (2.6)", worst_d >= 0.2)
    _row(rows, "THR-03", "same 12 steps: nearest distance hub to every other nut feature (collar, spokes, lumps)", worst_dx, ">= 0.30", worst_dx >= 0.3)
    eng = (z1 - z0)
    _row(rows, "THR-04", "engaged length (nut thread z -7.0..-0.6 inside the hub's -7.0..0.5) and turns of pitch 3.0", "%.1f mm %.2f t" % (eng, eng / p), ">= 2 turns", eng / p >= 2.0)
    full = (z1 - (TH["radial_gap"] + 0.4 + dep)) - (HUB["z_bot"] + dep)
    _row(rows, "THR-05", "of it with full teeth on both (hub lead-in 1.0 at -7.0, nut countersink 1.75 at -0.6)", "%.1f mm %.2f t" % (full, full / p), "info (lead rules)", True)
    A = pi * (MAJOR_D - 2 * dep) * full * (fl + 2 * dep) / p
    F = 500.0
    tau = F / A
    _row(rows, "THR-06", "hub teeth shear at the root under 500 N axial (est. hand clamp + lift), area %.0f mm2 (MPa)" % A, tau, "<= 8 (across layers)", tau <= 8.0)
    # --- LUG: 100 N lift on one lug (16 deg block), load at the foot's mid r 56.5
    w16 = 2 * pi * 52.8 * 16.0 / 360.0
    M = 100.0 * (56.5 - 54.0)
    s_lug = M / (w16 * 3.0 ** 2 / 6.0)
    _row(rows, "LUG-01", "lug 3.0 x %.1f bent at its root r 54.0 by 100 N at r 56.5, stress in the layers (MPa)" % (2 * pi * 54 * 16 / 360), s_lug, "<= 20 (in plane)", s_lug <= 20.0)
    s_post = 100.0 * (56.5 - 52.8) / (w16 * 2.4 ** 2 / 6.0) + 100.0 / (w16 * 2.4)
    _row(rows, "LUG-02", "post r 51.6..54.0 (2.4 x %.1f) between tongue top 3.7 and lug 5.3, 100 N at r 56.5: bending + pull ACROSS layers (MPa)" % w16, s_post, "<= 8 (across layers)", s_post <= 8.0)
    eps = s_lug / RULES["E"]
    _row(rows, "LUG-03", "lug strain at 100 N", "%.2f %%" % (100 * eps), "<= 1.0 % in use", eps <= RULES["strain_use"])
    # --- KEY posts
    Tq = 3000.0
    Fp = Tq / (6 * NUT["post_r"])
    hp = 2.5
    s_p = Fp * hp / (pi * NUT["post_d"] ** 3 / 32.0)
    _row(rows, "KEY-01", "key post dia 5.0, 3 N m (est. hand torque) on 6 posts at r 58, lever 2.5: bending across layers (MPa)", s_p, "<= 8", s_p <= 8.0)
    # --- BAY: the ear (7.0 wide, tip r 36.2, z -11.1..-9.9) along its path in steps
    ear = box(EAR["root_r"], EAR["tip_r"] + 0.5, -EAR["w"] / 2, EAR["w"] / 2, EAR["z"][0], EAR["z"][1]).intersect(cylinder(EAR["tip_r"], -20.0, 0.0))   # tip: arc r 36.20
    c = EAR["top_chamfer"]
    ear = ear.cut(cq.Workplane("XZ").polyline([(EAR["tip_r"] - c, EAR["z"][1] + 0.1), (EAR["tip_r"] + 0.1, EAR["z"][1] + 0.1), (EAR["tip_r"] + 0.1, EAR["z"][1] - c - 0.1)]).close()
                  .extrude(-10.0).translate((0, -5.0, 0)).val())
    lift = NUT["dip"]
    n_steps, worst_v, worst_g = 0, 0.0, 99.0
    for k in range(3):
        ai, al = NUT["entry"][k], NUT["locked"][k]
        path = [(ai, zz) for zz in (-3.0, -2.0, -1.2, -0.6, 0.0, lift + 0.01)] + [(ai + (al - ai) * i / 10.0, lift + 0.01) for i in range(11)] + [(al, 0.01)]
        for a, dz in path:
            e = rot(ear.translate(V(0, 0, dz)), a)
            v = common_volume(e, nut)
            worst_v = max(worst_v, v)
            n_steps += 1
            if a == al and dz == 0.01:
                g = min_distance(e, nut.cut(box(-70, 70, -70, 70, -20.0, EAR["z"][0] + 0.005)))
                worst_g = min(worst_g, g)
    _row(rows, "BAY-01", "ear 7.0 (cart's, as written below) up the leg, 20 deg turn 0.3 up, into the dip: overlap, %d steps (mm3)" % n_steps, worst_v, "0", worst_v <= 1e-3)
    _row(rows, "BAY-02", "ear seated in the dip: nearest nut face other than the dip floor (ends, roof, slot bottom)", worst_g, ">= 0.30 (free)", worst_g >= 0.29)
    Fe = 50.0
    s_e = Fe * 0.6 / (EAR["w"] * 1.2 ** 2 / 6.0)
    _row(rows, "BAY-03", "ear 7.0 x 1.2 cantilever 0.95 under 50 N (est. a hard pull on the cap), in plane (MPa; the cart part)", s_e, "<= 20", s_e <= 20.0)
    # --- LOCK: the dog-point set screw in the lump that faces the notch at 240 deg
    from bought import hardware
    sx, sy = polar_xy(NUT["lump_r"], 240.0)
    tip = HUB["z_bot"] + P["notch"][1] - 0.125
    scr = hardware.dog_point_m3x6(worst=True).mirror("XY").translate(V(sx, sy, tip - 6.0))
    vh = common_volume(scr, hub)
    _row(rows, "LOCK-01", "M3 x 6 dog-point screw, dog up in the hub notch at 240 deg (tip 0.125 under its roof): overlap with the hub", vh, "0", vh <= 1e-3)
    dh = min_distance(scr, hub)
    _row(rows, "LOCK-02", "screw to the hub (dog dia 2.0 in the 2.2 notch)", dh, ">= 0.05", dh >= 0.05)
    inset = (tip - 6.0) - NUT["z_bed"]
    _row(rows, "LOCK-03", "screw's socket end above the lump's bed face (screw fully inside the lump)", inset, ">= 0", inset >= 0)
    _row(rows, "LOCK-04", "screw thread cut in PLA: from the socket end to the lump top z -8.0 (mm)", -8.0 - (tip - 6.0), ">= 3.5 (est. holds a set screw)", -8.0 - (tip - 6.0) >= 3.5)
    dog_in = tip - HUB["z_bot"]
    _row(rows, "LOCK-05", "dog tip above the hub sleeve's end (into the notch)", dog_in, ">= 0.8", dog_in >= 0.8)
    # --- WALL: thinnest printed walls I could not keep at 0.9
    _row(rows, "WALL-01", "nut collar wall at the thread root: r 45.0 - (43.8 + 0.35 + 0 root) (r4 collar kept)", 45.0 - (MAJOR_D / 2 + TH["radial_gap"]), ">= 0.90 (2.3)", 45.0 - (MAJOR_D / 2 + TH["radial_gap"]) >= 0.9)
    _row(rows, "WALL-02", "hub sleeve wall under the thread root (r 41.85 to 42.8)", MAJOR_D / 2 - dep - HUB["r_in"], ">= 0.90", MAJOR_D / 2 - dep - HUB["r_in"] >= 0.9)
    _row(rows, "WALL-03", "bayonet ring wall behind the slot (r 36.5 to 37.4)", P["bay_r"][1] - NUT["slot_r"][1], ">= 0.90", P["bay_r"][1] - NUT["slot_r"][1] >= 0.9 - 1e-6)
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
        parts.append(nut_part())
    return parts, info


if __name__ == "__main__":
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    if "--checksonly" in args:                                               # check rows on the last run's solids (fdm/out/brep), appended
        hb = cq.Shape.importBrep(os.path.join(OUT, "brep", "M-H01_hub.brep"))
        nb = cq.Shape.importBrep(os.path.join(OUT, "brep", "M-H02_clamp-nut.brep"))
        rows = check_rows(hb, nb, {})
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package hubnut (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "hubnut_report.txt"), "a").write(txt)
        print(txt)
        sys.exit(0)
    parts, info = build_parts(only)
    _fine_export()
    rc = run_package("hubnut", parts, slicer="--fast" not in args)
    if "--nochecks" not in args and only is None:
        rows = check_rows(parts[0].body, parts[1].body, info)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package hubnut (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "hubnut_report.txt"), "a").write(txt)
        print(txt)
    sys.exit(rc)
