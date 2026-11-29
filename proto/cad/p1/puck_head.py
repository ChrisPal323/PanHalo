"""PanHalo P1 - puck: the grip head after brief 10.14 (appearance corrections, 29 November).

  M-G01 head base      floor with the dia 54 recess and two kidney slots, 4 floor bosses, pack pocket ribs and end stops, 4 posts
                       with M2 nut slots, a low lip inside the cap's skirt, the USB-C port's inner surround (two cheeks and a web)
  M-G02 head cap       ONE printed cup that is the whole visible head: top plate with 18 light slits, the side wall down to the
                       shadow line at the head's foot, the USB-C opening (a stadium wholly in this part), 4 seat bosses on the board
  M-G06 light arcs     three identical translucent diffuser arcs pressed into pockets in the cap's underside, over the LEDs
  M-G07 USB cover      soft cover (TPU), flush in the opening, tethered through the opening by a strap with a toggle bar
  M-G03 button cap, M-G05 spreader plate, the aerogel disc and silicone pads, the pack, the floor screws with their spacers and
  washers, the cap screws and M2 nuts. The head board M-E01 is placed by boards.py (released STEP; the boards do not change).

Source: architecture r2 3.1 (stack), 3.6 (head), 3.8 (wires); brief 10.10 item 5 (nothing is added to the head's stack);
brief 10.14 items 1, 2, 5, 6; audits review/AUDIT_looks.md (L-2, L-3, L-10, L-12) and review/AUDIT_geometry.md (G-1, G-5, G-10,
G-11, G-12, G-24). Sizes: params P["up14"] (new) and the definition's keys (unchanged stack: floor 37.0-38.5, plate 39.0-39.5,
pack from 39.56, board 50.9-51.9, cap plate 53.1-54.6, button cap 53.4-54.4).
Readings: P-9 (superseded: the plate is a strip between the ribs), P-10 the button cap's tab legs are 1.0 thick and only the
feet hang into the board's slots. P-11 the cap is located by its four screws and by the base's lip (0.3); it sits ONLY on its
four bosses on the board (one load path, as the definition's ring). P-12 light slits on a regular 12 deg rhythm with the four
screws: screw, six slits, screw, six slits, screw, six slits, screw; the back quarter (USB side) is plain.
"""
import os
import sys
from math import atan2, cos, degrees, hypot, radians, sin, sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import battery  # noqa: E402
from fits import M2, M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402
from puck_lib import arc_slot, fuse_seq, nut_slot, stadium_y, ycyl  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
H = P["head"]
U = P["up14"]
Z_FLOOR_TOP = H["z0"] + H["floor"]                    # 38.5
Z_PLATE = (39.0, 39.5)
Z_PACK = 39.5 + 0.06                                  # polyimide tape on the plate
SPACER_H = 2.95                                       # M-S02 turned to 2.95 +-0.05: 0.05 under the 3.0 boss [arch 3.6: 2.5 + shims; brief 10.11]
RIB_YC = 0.5 * sum(P["pocket_ribs"]["y"])            # pocket ribs' centre line (18.25 for the Jauch pack)
SIL_WASHER = 0.8                                      # two 0.5 layers squeezed (est.)
Z_BOARD_TOP = P["hb"]["z"][1]                         # 51.9
POSTS = P["head_posts"][0]
GROUPS = (0.0, 180.0, 270.0)                          # LED groups (right, left, front): one light arc each
SCREW_HEAD_UNDER = 0.05                               # cap screw heads 0.05 under the top face


def kidney(expand=0.0, z0=36.0, z1=40.0):
    """The two kidney slots inside the neck's bore: |y| from 21.25 (|x| < 6) / 21.75 out to r 26, |x| <= 14 [arch 3.6]."""
    k = P["kidney"]
    rb = P["neck"][1] + expand
    out = []
    for s in (1, -1):
        b = box(-k["x_cut"] - expand, k["x_cut"] + expand, 0, 30, z0, z1)
        inner = fuse_all(box(-k["x_mid"], k["x_mid"], k["y_in"] - expand, 30, z0, z1),
                         [box(-k["x_cut"] - expand, k["x_cut"] + expand, k["y_in_out"] - expand, 30, z0, z1)])
        sl = b.intersect(inner).intersect(cylinder(rb, z0, z1))
        out.append(sl if s > 0 else sl.mirror("XZ"))
    return out


def post_slot_dir(x, y):
    """Direction (deg) in which a post's M2 nut slot opens: along the wall, towards the middle of its D-space (x = 0)."""
    a = degrees(atan2(y, x))
    return a + (90.0 if x * y > 0 else -90.0)


# ============================================================================================ M-G01 head base
def base_profile():
    r1, z0 = H["r"], H["z0"]
    Rb, zr = U["base_R"], U["base_rim_z"]
    (lr0, lr1), lz = U["lip"]
    e = U["edge_R"]
    a = radians(-45.0)
    pr = Profile("head base")
    pr.pt(0.0, z0).pt(r1 - Rb, z0)
    pr.arc((r1 - Rb + Rb * cos(a), z0 + Rb + Rb * sin(a)), (r1, z0 + Rb))      # R1.3 on the bottom outer edge (was a 1.0 chamfer)
    pr.pt(r1, zr, min(e, zr - z0 - Rb))                                        # 0.2 land, edge broken at the shadow line
    pr.pt(lr1, zr)                                                             # rim top under the cap's skirt
    pr.pt(lr1, lz, e)                                                          # lip inside the skirt (0.3 clear), lead-in round
    pr.pt(lr0, lz)
    pr.pt(lr0, Z_FLOOR_TOP)
    pr.pt(0.0, Z_FLOOR_TOP)
    return pr


def build_base():
    z0 = H["z0"]
    pr = base_profile()
    body = pr.revolve()
    zb = Z_FLOOR_TOP - 0.6                                                     # every added feature starts inside the floor (z 37.9)
    # 1 the recess for the aerogel disc FIRST (audit G-1: ribs and stops then stand on its floor; G-10: no nick in the bosses)
    body = body.cut(cylinder(H["recess"][0] / 2, Z_FLOOR_TOP - H["recess"][1], Z_FLOOR_TOP + 0.5))
    adds = []
    bd, bh, bhole = H["bosses"]
    for x, y in P["collar_nuts"][0]:
        adds.append(cylinder(bd / 2, zb, z0 + bh, x, y))
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]                                                             # pocket centre x (brief 10.12: the Jauch pack)
    r_in = U["lip"][0][1]                                                      # nothing of the base outside r 38.2 above the rim
    keep = cylinder(r_in, zb - 1, 60.0)
    for sx in (1, -1):
        for sy in (1, -1):
            x0, x1 = sorted((X0 + sx * pr_["x"][0], X0 + sx * (pr_["x"][1] if sx < 0 else pr_["x"][1] + 3.0)))   # +x ribs run into the lip
            y0, y1 = sorted((sy * pr_["y"][0], sy * pr_["y"][1]))
            adds.append(box(x0, x1, y0, y1, zb, P["pocket"][2]).intersect(keep))   # nothing outside r 38.2 (the lip's outer face)
            sx0, sx1 = sorted((X0 + sx * pr_["stop_x"], X0 + sx * (pr_["stop_x"] + pr_["t"])))
            sy0, sy1 = sorted((sy * v for v in (pr_["stop_y"] if sx < 0 else pr_["stop_y_plus"])))
            adds.append(box(sx0, sx1, sy0, sy1, zb, P["pocket"][2]).intersect(keep))
    ptop = P["head_posts"][2]
    for x, y in POSTS:
        adds.append(cylinder(U["post_d"] / 2, zb, ptop, x, y).intersect(keep))
    # the USB-C port's inner surround: two cheeks beside the socket and a web behind and under it, so that only black shows
    # in the open port; the cheeks' lower front is cut away for the cover's strap and toggle bar
    u = U["usb"]
    cx0, cx1 = u["cheek_x"]
    for s in (1, -1):
        ch = box(min(s * cx0, s * cx1), max(s * cx0, s * cx1), u["cheek_y0"], 39.0, zb, u["cheek_z1"]).intersect(keep)
        ch = ch.cut(box(-10, 10, u["cheek_y0"] + 2.8, 40.0, Z_FLOOR_TOP - 0.01, u["notch_z"]))   # notch down to the floor: the cheek's front stays clear of the lip's round
        adds.append(ch)
    adds.append(box(-cx1, cx1, u["cheek_y0"], u["cheek_y0"] + 1.0, zb, u["web_z1"]))   # back wall 0.16 behind the socket's rear pins (y 30.16), up to 0.05 under the board
    # face plate round the socket's mouth (audit L-3): 1.0 thick at y 36.55-37.55 behind the cap's opening, so that only black nylon
    # and the socket's face show in the open port; a window round the socket (0.3 clear), a slot for the cover's strap
    (fr0, fr1), (fx, fz0, fz1), (wx, wz0), (sx, sz0, sz1) = u["face_plate"]
    face = box(-fx, fx, fr0, fr1, fz0, fz1)                                   # flat, front y 37.55 (r 38.15 at its ends: inside the lip's radius)
    face = cut_all(face, [box(-wx, wx, 0.0, 45.0, wz0, fz1 + 1.0), box(-sx, sx, 0.0, 45.0, sz0, sz1)])
    adds.append(face)
    body = fuse_all(body, adds)
    cuts = kidney(0.0, z0 - 0.1, Z_FLOOR_TOP + 0.1)
    for x, y in P["collar_nuts"][0]:
        cuts.append(cylinder(bhole / 2, z0 - 0.1, z0 + bh + 0.1, x, y))
    _, _, _, phole, pdepth, (_, nh, nz0, nz1), _ = P["head_posts"]
    bumps = []
    for x, y in POSTS:
        cuts.append(cylinder(phole / 2, ptop - pdepth, ptop + 0.1, x, y))
        c, b = nut_slot(x, y, post_slot_dir(x, y), U["post_nut_af"], nz0, nz1, 6.0)
        cuts.append(c)
        bumps += b
    body = cut_all(body, cuts)
    body = fuse_all(body, bumps)
    return body, pr


# ============================================================================================ M-G02 head cap
def cap_profile():
    w0, w1 = U["cap_wall"]
    zs = U["cap_skirt_z"]
    zp0, zp1 = U["cap_plate"]
    R, e, rb = U["cap_top_R"], U["edge_R"], U["cap_bore_r"]
    a = radians(45.0)
    pr = Profile("head cap")
    pr.pt(rb, zp0).pt(w0, zp0)                                                 # plate underside
    pr.pt(w0, zs + e).pt(w0 + e, zs)                                           # skirt inner face with a lead-in chamfer over the lip
    pr.pt(w1, zs, e)                                                           # skirt edge at the shadow line, R0.3
    pr.pt(w1, zp1 - R)
    pr.arc((w1 - R + R * cos(a), zp1 - R + R * sin(a)), (w1 - R, zp1))         # R2.0 on the outer top edge
    pr.pt(rb, zp1, e)                                                          # top face to the bore, R0.3
    return pr


def boss_solid(x, y, z0, z1):
    """Seat boss dia 7 on the board round a screw, run out to the cap's wall (no slit between boss and wall)."""
    d = U["cap_boss"][0]
    a = degrees(atan2(y, x))
    r = hypot(x, y)
    b = fuse_all(cylinder(d / 2, z0, z1, x, y), [rot(box(r, U["cap_wall"][0] + 0.3, -d / 2, d / 2, z0, z1), a)])
    return b.intersect(cylinder(U["cap_wall"][0] + 0.2, z0 - 1, z1 + 1))


def usb_opening(grow=0.0, y0=36.0, y1=42.0):
    u = U["usb"]
    return stadium_y(u["w"] + 2 * grow, u["h"] + 2 * grow, y0, y1, u["zc"])


def build_cap():
    pr = cap_profile()
    body = pr.revolve()
    zp0, zp1 = U["cap_plate"]
    w0 = U["cap_wall"][0]
    bd, bh, cskd, band = U["cap_boss"]
    zb = Z_BOARD_TOP + P["contact_gap"]
    (pr0, pr1), ph, pz = U["arc_pocket"]
    rib_in = pr0 - 1.0                                                         # low rib 1.0 (MJF wall) that deepens the pocket's inner wall to the arc's thickness
    z_arc0 = U["arc"][2][0]
    adds = [boss_solid(x, y, zb, zp0 + 0.1) for x, y in POSTS]
    for g in GROUPS:
        adds.append(sector(rib_in, pr0, z_arc0 + 0.05, zp0 + 0.1, g, 2 * ph))
    body = fuse_all(body, adds)
    cuts = []
    for g in GROUPS:                                                           # pockets for the light arcs: ceiling z 53.6 (1.0 of nylon above)
        cuts.append(sector(pr0, pr1, zp0 - 1.0, pz, g, 2 * ph))            # outer face r 38.0: 1.0 of nylon over it under the R2 top round
    sw, sl, sr = U["slit"]
    for a in U["slit_deg"]:                                                    # 18 light slits through the 1.0 web
        cuts.append(arc_slot(sr, sw, a, sl, pz - 0.2, zp1 + 0.5))
    for x, y in POSTS:                                                         # M2 countersunk from above, head 0.05 under the face
        cuts.append(cylinder(1.2, zb - 0.5, zp1 + 0.5, x, y))
        cuts.append(cylinder(cskd / 2, zp1 - band, zp1 + 0.5, x, y))
        cuts.append(cq.Solid.makeCone(2.0, 1.2, 0.8, V(x, y, zp1 - band), V(0, 0, -1)))
    body = cut_all(body, cuts, sequential=True)
    # crush ribs on each pocket's inner wall (class R) and the key web in each pocket's counter-clockwise outer corner
    proud, n = U["arc_crush"]
    extra = []
    for g in GROUPS:
        for k in range(n):
            a = g + (k - (n - 1) / 2.0) * 24.0 + 12.0 * 0                      # between LED windows: -24, 0, +24 deg
            a = g + (-24.0, 0.0, 24.0)[k]
            tri = cq.Workplane("XY").workplane(offset=z_arc0 + 0.2).polyline([(pr0 - 0.4, -0.5), (pr0 - 0.4, 0.5), (pr0 + proud, 0.0)]).close().extrude(pz - z_arc0 - 0.15).val()   # no face shared with the rib's underside
            extra.append(rot(tri, a))
        key = cq.Workplane("XY").workplane(offset=zp0).polyline([(pr1 + 0.3, 0.0), (pr1 - 2.0, 0.0), (pr1 + 0.3, -2.3)]).close().extrude(pz - zp0 + 0.2).val()
        extra.append(rot(key, g + ph).intersect(cylinder(pr1 + 0.2, 50, 56)))   # key: fills the pocket's ccw outer corner (2 x 2), inside the pocket, from the plate's underside up
    body = fuse_seq(body, extra)
    # the USB-C port: a stadium wholly in this part, outer edge rounded
    body = body.cut(usb_opening())
    body = _round_port_edge(body)
    return body, pr


def _round_port_edge(body):
    """R0.5 on the opening's outer edge (fillet on the wall's outside; a 45 deg flare if OCC refuses the fillet)."""
    u = U["usb"]
    r1 = U["cap_wall"][1]
    try:
        es = []
        for e in body.Edges():
            bb = e.BoundingBox()
            if bb.ymin > 38.9 and abs(bb.center.x) < u["w"] / 2 + 0.1 and u["zc"] - u["h"] / 2 - 0.1 < bb.zmin and bb.zmax < u["zc"] + u["h"] / 2 + 0.1:
                c = e.positionAt(0.5)
                if abs(hypot(c.x, c.y) - r1) < 0.02:
                    es.append(e)
        if es:
            f = body.fillet(u["R_out"], es)
            if f.isValid() and abs(f.Volume() - body.Volume()) < 5.0:
                return f
    except Exception as ex:  # noqa
        print("port edge fillet refused (%s): flare used" % type(ex).__name__)
    a, hh = (u["w"] - u["h"]) / 2.0, u["h"] / 2.0
    flare = []
    for dy, g in ((0.0, 0.5), (0.25, 0.25)):
        flare.append(stadium_y(u["w"] + 2 * g, u["h"] + 2 * g, 40.0 - 0.5 + dy - 0.6, 42.0, u["zc"]).intersect(
            cylinder(r1 + 1, 40, 60).cut(cylinder(r1 - 0.5 + dy, 40, 60))))
    return cut_all(body, flare)


# ============================================================================================ M-G06 light arcs
def build_arc_one():
    """One light arc about 0 deg (the right LED group). Identical for the three groups: symmetric windows (the wide pair
    at +-19.5 deg covers an LED at 18 and one at 21: D14 sits at 249 = 270 - 21)."""
    (r0, r1), ph, (z0, z1), zwin = U["arc"]
    body = sector(r0, r1, z0, z1, 0.0, 2 * ph)
    cuts = []
    r_led = P["led"][0]
    for a, ln in U["arc_windows"]:
        for s in (1, -1):
            cuts.append(sector(r_led - 1.0, r_led + 1.0, z0 - 0.5, zwin, s * a, degrees(ln / r_led)))
    # key: the counter-clockwise outer corner is cut at 45 deg (2.3): the arc cannot go into its pocket upside down
    rp = U["arc_pocket"][0][1]
    key = cq.Workplane("XY").workplane(offset=z0 - 0.5).polyline([(rp + 0.5, 0.5), (rp - 3.0, 0.5), (rp + 0.5, -3.0)]).close().extrude(z1 - z0 + 1.0).val()   # 0.5 clear of the cap's key
    cuts.append(rot(key, ph))
    body = cut_all(body, cuts)
    fa, fl, fw, fz = U["arc_foot"]
    feet = [sector(r_led - fw / 2 - 0.1, r_led + fw / 2 - 0.1, fz, z0 + 0.3, s * fa, degrees(fl / r_led)) for s in (1, -1)]   # ends 0.3 inside the arc's ends
    return fuse_all(body, feet)


# ============================================================================================ M-G07 USB cover
def cover_parts(state="closed"):
    """The soft cover. 'closed': as fitted (the stopper squeezed to the opening, flush with the head's side, the strap folded
    under the socket, the toggle bar behind the wall below the opening). 'open': pulled out and hanging on its strap below
    the port. 'print': as printed, free size (stopper 0.1 larger per side), flat, the inner face on the bed (own frame: x along
    the opening, y up the head, z out of the head)."""
    u = U["usb"]
    w, h, zc, ys = u["w"], u["h"], u["zc"], u["seat_y"]
    sw_, st, sl_ = u["strap"]
    bw, bh_, bt = u["bar"]
    nw, nh_, nd = u["nail"]
    r_face = U["cap_wall"][1] - 0.1                                            # 0.1 under flush so that it never stands proud
    g = P["contact_gap"]
    if state == "print":
        f = u["fit"]
        stop = stadium_y(w + 2 * f, h + 2 * f, 0.0, 3.0, 0.0).intersect(cylinder(r_face, -20, 20).translate(V(0, -ys, 0)).rotate(O, V(1, 0, 0), 0))
        # own frame: build in the head's frame about the port centre, then lay it on its inner face
        stop = stadium_y(w + 2 * f, h + 2 * f, ys, 41.0, zc).intersect(cylinder(r_face, zc - 10, zc + 10))
        stop = stop.cut(_nail(zc - h / 2 - f, r_face, nw, nh_, nd))
        strap = box(-sw_ / 2, sw_ / 2, ys, ys + st, zc - h / 2 - f - sl_, zc - h / 2 - f + 0.6)
        bar = box(-bw / 2, bw / 2, ys, ys + bt, zc - h / 2 - f - sl_ - bh_ / 2, zc - h / 2 - f - sl_ + bh_ / 2)
        s = fuse_all(stop, [strap, bar])
        return s.translate(V(0, -ys, -zc)).rotate(O, V(1, 0, 0), 90.0)         # inner face on z = 0, the head's up along +y... (x, z_head, -y) -> (x, y, z)
    stop = stadium_y(w - 2 * g, h - 2 * g, ys + g, 41.0, zc).intersect(cylinder(r_face, zc - 10, zc + 10))
    stop = stop.cut(_nail(zc - h / 2, r_face, nw, nh_, nd))
    zb0 = zc - h / 2                                                           # 45.5: the opening's lower edge
    if state == "closed":
        z_hi = (zb0 + 0.15, zb0 + 0.15 + st)                                   # strap leaves the stopper's lower inner edge, runs in under the socket,
        y_in = ys - 4.9                                                        # turns down and comes back to the bar behind the wall below the opening
        z_lo = (zb0 - 2.6, zb0 - 2.6 + st)
        strap = fuse_all(box(-sw_ / 2, sw_ / 2, y_in, ys + 0.4, z_hi[0], z_hi[1]),
                         [box(-sw_ / 2, sw_ / 2, y_in, y_in + st, z_lo[0], z_hi[1]),
                          box(-sw_ / 2, sw_ / 2, y_in, ys - 0.45 - bt + 0.3, z_lo[0], z_lo[1])])
        yb = ys - 0.45 - bt                                                    # the bar's back face 0.45 inside the socket's mouth line: its ends clear the skirt (r 38.5)
        bar = box(-bw / 2, bw / 2, yb, yb + bt, z_lo[0] - bh_ / 2 + st / 2, z_lo[0] + bh_ / 2 + st / 2)
        return fuse_all(stop, [strap, bar])
    # open: the stopper pulled out and hanging upside down on its strap outside the head, below the port; the strap runs from the
    # toggle bar (caught behind the wall below the opening) up, out over the opening's lower edge and down the head's side
    y_bar = ys - 0.45 - bt                                                     # as closed: the bar's ends clear the skirt (r 38.5)
    y_out = U["cap_wall"][1] + 0.05 + st                                       # the strap's outer leg 0.05 off the head's side
    z_end = zb0 - 2.2
    strap = fuse_all(box(-sw_ / 2, sw_ / 2, y_bar, y_out, zb0 + 0.02, zb0 + 0.02 + st),
                     [box(-sw_ / 2, sw_ / 2, y_bar, y_bar + st, zb0 - 1.6, zb0 + 0.02 + st),
                      box(-sw_ / 2, sw_ / 2, y_out - st, y_out, z_end, zb0 + 0.02 + st)])
    bar = box(-bw / 2, bw / 2, y_bar, y_bar + bt, zb0 - 1.6 - bh_, zb0 - 1.6 + 0.2)
    sb = stop.BoundingBox()
    hang = stop.rotate(V(0, 0, zc), V(0, 1, zc), 180.0)                        # upside down (the scallop at the top)
    hang = hang.translate(V(0, y_out - 0.3 - sb.ymin, z_end + 0.3 - hang.BoundingBox().zmax))   # its inner face on the strap's leg, 0.3 overlap
    return fuse_all(hang, [strap, bar])


def _nail(z_edge, r_face, nw, nh_, nd):
    """Fingernail scallop in the cover's lower edge: nw wide, nh_ tall, nd deep, round ends."""
    c = box(-nw / 2 + nh_ / 2, nw / 2 - nh_ / 2, r_face - nd, r_face + 1.0, z_edge - 1.0, z_edge + nh_)
    return fuse_all(c, [ycyl(nh_, r_face - nd, r_face + 1.0, s * (nw / 2 - nh_ / 2), z_edge) for s in (1, -1)])


def usb_plug_envelope():
    """A USB-C plug as it sits when charging: overmould 12.35 x 6.5 (the Type-C cable specification's largest recommended
    overmould, recalled, not re-read: UNCONFIRMED) 25 long with its face 0.5 in front of the socket's mouth, and the plug's
    metal shell 8.25 x 2.4 x 6.65 in the socket."""
    u = U["usb"]
    pw, ph_ = u["plug"]
    boot = stadium_y(pw, ph_, u["seat_y"] + 0.5, u["seat_y"] + 25.5, u["zc"])
    shell = stadium_y(8.25, 2.4, u["seat_y"] - 6.15, u["seat_y"] + 0.5, u["zc"])
    return boot, shell


# ============================================================================================ M-G03 button cap, M-G05 plate
def build_button():
    d, t, (z0, z1), (tw, tang, tr, free), gap = P["cap"]
    e = U["edge_R"]
    body = Profile("button cap").pt(0.0, z0).pt(d / 2, z0).pt(d / 2, z1, e).pt(0.0, z1).revolve()
    tabs = []
    zf1 = U["cap_plate"][0] - free                                            # foot top 0.5 under the cap's plate
    for a in tang:
        leg = box(d / 2 - 1.1, d / 2 - 0.1, -tw / 2, tw / 2, zf1, z0 + 0.3)     # audit G-12: the legs stay inside r 23.6 and run 0.3 into the cap
        foot = box(d / 2 - 0.5, tr, -tw / 2, tw / 2, zf1 - 1.0, zf1)
        tabs.append(rot(fuse_all(leg, [foot]), a))
    return fuse_all(body, tabs)


def plate_outline(z0, z1, expand=0.0):
    """The spreader plate's outline: a disc dia 73.6 cut to a strip |y| <= 17.4 between the pocket ribs, corners R1.0 (audit G-5)."""
    d, hw, cr = U["plate"]
    r = d / 2 + expand
    hw = hw + expand
    s = cylinder(r, z0, z1).intersect(box(-r - 1, r + 1, -hw, hw, z0, z1))
    try:
        es = [e for e in s.Edges() if abs(e.BoundingBox().zlen - (z1 - z0)) < 1e-6 and e.BoundingBox().xlen < 1e-6]
        f = s.fillet(cr, es)
        if f.isValid():
            return f
    except Exception:  # noqa
        pass
    return s


def stop_cuts(z0, z1, sw):
    """Openings for the two end stops: a slot for the -x stop, an open notch for the +x stop."""
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    xc = X0 - (pr_["stop_x"] + pr_["t"] / 2)
    yi = pr_["stop_y"][0] - 0.6                                               # notch bottom: 0.6 inside the stop's inner end (y 10.0)
    out = [fuse_all(box(xc - sw / 2, xc + sw / 2, s * yi - (sw / 2 if s > 0 else -sw / 2) if False else min(s * (yi + sw / 2), s * 30.0),
                        max(s * (yi + sw / 2), s * 30.0), z0, z1), [cylinder(sw / 2, z0, z1, xc, s * (yi + sw / 2))]) for s in (1, -1)]   # two notches open to the long edges, round bottoms (laser)
    xp = X0 + (pr_["stop_x"] + pr_["t"] / 2)
    yn = pr_["stop_y_plus"][1] + 0.6
    out.append(fuse_all(box(xp - sw / 2, 45.0, -yn + sw / 2, yn - sw / 2, z0, z1),
                        [box(xp, 45.0, -yn, yn, z0, z1), cylinder(sw / 2, z0, z1, xp, yn - sw / 2), cylinder(sw / 2, z0, z1, xp, -yn + sw / 2)]))
    return out


def build_plate():
    sw = P["plate"][2]
    body = plate_outline(*Z_PLATE)
    return cut_all(body, stop_cuts(Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1, sw))


def build(Pp=None):
    parts = []
    base, bpr = build_base()
    parts.append(Part("M-G01", "head-base", "Head base dia 80 (hidden inside the cap but for its 1.5 foot): floor 1.5 with the dia 54 x 0.5 recess, two kidney slots, "
                      "4 floor bosses dia 8 with dia 5.2 holes, pocket ribs and end stops to z 44.5, 4 posts dia 8 with side-entry M2 nut slots, lip r 37.1-38.2 "
                      "to z 39.2 inside the cap's skirt, R1.3 bottom edge, the USB-C port's inner surround (two cheeks, a web and a face plate round the socket's mouth)",
                      "puck", "MJF", "MJF PA12, black, matte", shape=base, density=P["rho"]["PA12"], profiles=[bpr], asm_step="C1", asm_dir=(0, 0, -1),
                      asm_with="head", owner="puck", rules=dict(wall=1.0, hole=P["head_posts"][3]),
                      notes="Pocket 55.0 x 35.5 between ribs and stops, centred x +6.5 (class K to the Jauch pack, brief 10.12). Floor underside to post tops 13.9; "
                            "recess depth 0.5. One body (audit G-1). Brief 10.14: the side wall is now part of the cap M-G02."))
    cap, cpr = build_cap()
    parts.append(Part("M-G02", "head-cap", "Head cap: ONE printed cup, the whole visible head: top plate z 53.1-54.6 with 18 light slits 1.2 x 5.0 on r 36.33, "
                      "wall r 38.5-40 down to z 39.0, R2.0 top edge, USB-C opening (stadium 13.4 x 7.5), 4 seat bosses dia 7 on the board with M2 countersinks, "
                      "3 pockets r 34-38 for the light arcs (1.0 of nylon over them)", "puck", "MJF", "MJF PA12, black, matte", shape=cap, density=P["rho"]["PA12"],
                      profiles=[cpr], asm_step="C5", asm_dir=(0, 0, -1), asm_with="head-board", owner="puck", rules=dict(wall=1.0, hole=2.4, gap=U["slit"][0]),
                      notes="Sits ONLY on its four bosses (one load path, as the definition's ring); shadow line 0.5 to the base rim and to the button cap. "
                            "Boss face to top face 2.70: the head's height (brief 10.14 item 6). Replaces the polycarbonate top ring."))
    one = build_arc_one()
    parts.append(Part("M-G06", "light-arcs", "3 light arcs (diffusers), identical: r 34.45-37.95 (3.5 wide) x 72 deg x 0.85, six LED windows 0.45 under the top, two feet, "
                      "one keyed corner; pressed into the cap's pockets over the LED groups at 0, 180 and 270 deg", "puck", "RESIN", "translucent resin (JLC3DP SLA) or natural PETG "
                      "(home FDM): light diffuser, hidden under the cap", shape=compound([rot(one, g) for g in GROUPS]), density=1.2, asm_step="C5",
                      asm_dir=(0, 0, -1), asm_with="head-board", owner="puck", qty=3, rules=dict(wall=0.45),
                      notes="0.45 thick over each LED, 0.85 between: the slit glows along its length instead of showing the LED as a point. Not glued: held by "
                            "three crush ribs in each pocket, by the cap above and by its two feet 0.1 over the board. Keyed: one corner cut."))
    parts.append(Part("M-G03", "button-cap", "Button cap dia 47.4 x 1.0 (z 53.4-54.4) resting on the switch, 3 tabs 2.2 wide reaching r 25.9 under the cap (0.5 free), "
                      "R0.3 top edge", "puck", "MJF", "MJF PA12, black, matte", shape=build_button(), density=P["rho"]["PA12"], asm_step="C5", asm_dir=(0, 0, -1),
                      asm_with="head-board", owner="puck", rules=dict(wall=1.0), notes="Centre pad 1.00-1.05: checked and filed on arrival (arch 3.1, 6.2). P-10."))
    parts.append(Part("M-G05", "spreader-plate", "Spreader plate 0.5 (z 39.0-39.5): a strip of a dia 73.6 disc, 34.8 wide between the pocket ribs, corners R1.0, "
                      "one end-stop slot and one open notch 2.2 wide", "puck", "SHEET", "5052 aluminium 0.5, laser cut, deburred, edges broken, bright; polyimide tape on top",
                      shape=build_plate(), density=P["rho"]["AL"], asm_step="C2", asm_dir=(0, 0, -1), asm_with="head", owner="puck", rules=dict(wall=0.5, hole=2.2),
                      notes="Audit G-5: no window, boss hole or post notch any more (the plate's lands beyond the ribs hung on 0.3 webs); every web 0.5 or more."))
    ad, at = P["aerogel"]
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    rib_cuts = [box(min(X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)), max(X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)),
                    sy * RIB_YC - 1.0, sy * RIB_YC + 1.0, 37.0, 40.0) for sx in (1, -1) for sy in (1, -1)]
    rib_cuts += [box(X0 - pr_["stop_x"] - pr_["t"] - 0.5, X0 - pr_["stop_x"] + 0.5, -pr_["stop_y"][1] - 0.5,
                     pr_["stop_y"][1] + 0.5, 37.0, 40.0)]                      # the -x end stop stands in the recess: cut the disc round it
    aer = cut_all(cylinder(ad / 2, Z_FLOOR_TOP - H["recess"][1] + P["contact_gap"], Z_FLOOR_TOP - H["recess"][1] + at - P["contact_gap"]), kidney(0.5, 37.0, 40.0) + rib_cuts)
    parts.append(Part("BP-56", "aerogel-disc", "Aerogel disc dia 53 x 1.0 in the floor's recess, cut open over the kidney slots", "puck", "CUT", "aerogel sheet 1.0",
                      shape=aer, density=0.2, asm_step="C2", asm_with="head", owner="puck", bought=True))
    (sr0, _), st = P["head_sil_ring"]
    sil = ring(sr0, U["plate"][0] / 2, Z_FLOOR_TOP + P["contact_gap"], Z_PLATE[0] - P["contact_gap"]).intersect(plate_outline(37.0, 41.0))
    sil = cut_all(sil, stop_cuts(37.0, 41.0, P["plate"][2]))
    parts.append(Part("BP-57", "head-silicone-ring", "Silicone 0.5 under the plate's two ends on the outer floor (r 27 to the plate's edge), cut with the plate as the template",
                      "puck", "CUT", "solid silicone 0.5", shape=sil, density=P["rho"]["SIL"], asm_step="C2", asm_with="head", owner="puck", bought=True))
    pk = battery.pack("BP-52", worst=True, leads=False).rotate(V(0, 0, 0), V(0, 0, 1), 180.0).translate(V(P["pocket_ribs"]["x0"], 0, Z_PACK))   # wire end at -x, nearest E1-J2
    parts.append(Part("BP-52", "pack", "Jauch LP103450JH+PCM+PTC, 1,920 mAh, 60 C, 54 x 34.5 x 10.5 (listed) on the plate, wire end at -x; "
                      "its two 70 mm wires push into E1-J2", "puck", "BOUGHT", "bought",
                      shape=pk, fixed_mass=35.0, asm_step="C3", asm_dir=(0, 0, -1), asm_with="head", level="envelope", owner="puck", bought=True))
    hw = []
    z_sp0 = H["z0"] + P["contact_gap"]
    for x, y in P["collar_nuts"][0]:
        hw.append(cylinder(2.5, z_sp0, z_sp0 + SPACER_H, x, y).cut(cylinder(1.6, z_sp0 - 1, z_sp0 + SPACER_H + 1, x, y)))
    parts.append(Part("M-S02", "floor-spacer", "Head-floor spacer dia 5.0 x 2.95, bore 3.2 (x4 in the floor bosses, on the collar top): the clamp runs through steel",
                      "puck", "CNC_STEEL", "stainless steel SUS304, no finish (as machined, deburred)", shape=compound(hw), density=P["rho"]["SS"],
                      asm_step="C1", asm_with="head", owner="puck", qty=4, level="real", rules=dict(wall=0.9, hole=3.2),
                      notes="Length 2.95 +-0.05 (0.05 under the 3.0 boss at nominal, flush at worst); replaces the 2.5 spacer and its shims of arch 3.6 "
                            "(brief 10.11 item 1: turned part; one length, no shims)."))
    zb = H["z0"] + H["bosses"][1]
    sw_ = []
    for x, y in P["collar_nuts"][0]:
        sw_.append(cylinder(4.0, zb + P["contact_gap"], zb + SIL_WASHER, x, y).cut(cylinder(1.6, zb - 1, zb + 2, x, y)))
    parts.append(Part("BP-57", "floor-washers", "4 silicone washers dia 8 (two 0.5 layers, 0.8 squeezed) on the floor bosses", "puck", "CUT", "silicone",
                      shape=compound(sw_), density=P["rho"]["SIL"], asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    cs = []
    zw = zb + SIL_WASHER + P["contact_gap"]
    for x, y in P["collar_nuts"][0]:
        cs.append(M3.washer_solid(x, y, zw))
        cs.append(M3.screw_solid("shcs", 8.0, x, y, zw + M3.washer[2] + P["contact_gap"], up=False))
    parts.append(Part("BP-16", "collar-screws", "4 x M3 x 8 socket cap ISO 4762 with washers from inside the head into the collar nuts", "puck", "BOUGHT", "A2",
                      shape=compound(cs), fixed_mass=4 * (M3.mass("shcs", 8.0) + 0.1), asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    ts, nuts = [], []
    z_top = U["cap_plate"][1] - SCREW_HEAD_UNDER
    _, _, _, _, _, (_, nh, nz0, nz1), _ = P["head_posts"]
    for x, y in POSTS:
        ts.append(M2.screw_solid("csk", 8.0, x, y, z_top, up=False))
        nuts.append(M2.nut_solid(x, y, nz0 + 0.15).rotate(V(x, y, 0), V(x, y, 1), post_slot_dir(x, y)))
    parts.append(Part("BP-59", "cap-screws", "4 x M2 x 8 countersunk, BLACK, through the cap's bosses and the board into the posts' M2 nuts; heads 0.05 under the top face, "
                      "placed in the slit rhythm at 45, 135, 225 and 315 deg", "puck", "BOUGHT", "A2 stainless steel, black (black-oxide or black-coated)",
                      shape=compound(ts), fixed_mass=4 * M2.mass("csk", 8.0), asm_step="C5", asm_with="head-board", owner="puck", bought=True, qty=4))
    parts.append(Part("BP-59", "post-nuts", "4 x M2 hex nuts ISO 4032 in the posts' side slots (held by two snap bumps)", "puck", "BOUGHT", "A2", shape=compound(nuts),
                      fixed_mass=4 * 0.1, asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    parts.append(Part("M-G07", "usb-cover", "USB-C cover: soft stopper flush in the cap's opening (stadium 13.4 x 7.5), fingernail scallop in its lower edge, strap 4 x 0.45 x 11 "
                      "with a toggle bar 16 x 2 x 1.2 behind the wall under the opening (tethered: it cannot be lost)", "puck", "FDM_TPU",
                      "TPU 95A flexible filament, black (home FDM or JLC3DP)", shape=cover_parts("closed"), density=1.2, asm_step="C6", asm_dir=(0, -1, 0),
                      asm_with="usb-cover", owner="puck", rules=dict(wall=0.6),
                      notes="Stays shut by its fit (printed 0.1 larger per side than the opening). Seats on the socket's mouth and the base's two cheeks. "
                            "Fit it last; pull it out before the cap is lifted off."))
    one_spacer = cylinder(2.5, 0.0, SPACER_H).cut(cylinder(1.6, -1.0, SPACER_H + 1.0))      # one spacer in its own frame (STEP, drawing)
    cover_open = Part("M-G07", "usb-cover-open", "USB-C cover drawn open (hanging on its strap below the port): for the pictures and the plug check only", "puck",
                      "FDM_TPU", "TPU 95A flexible filament, black", shape=cover_parts("open"), density=1.2, owner="puck", variant="open", order=0)
    z_top = U["arc"][2][1]
    one_print = one.rotate(O, V(1, 0, 0), 180.0).translate(V(0, 0, z_top))       # one arc lying on its top face, feet up (as printed)
    return parts, dict(part_frame={"M-S02:floor-spacer": one_spacer, "M-G06:light-arcs": one_print, "M-G07:usb-cover": cover_parts("print")},
                       show={"usb-cover-open": cover_open}, variants={"usb-cover-open": cover_open})


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        n = len(p.shape.Solids())
        print("%-7s %-18s valid %s %2d bod. %6.2f g  x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), n, p.mass(), bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
