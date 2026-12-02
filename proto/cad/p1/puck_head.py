"""PanHalo P1 - puck: the grip head, round r4 (definitions proto/docs/r4/R4_head.md and R4_head_light_port.md, both
revision B, closed; brief 10.31 and 10.35; parameters P["r4_head"] = params_r4_head.py).

  M-G01 head base      hidden: floor on the collar, a full-diameter FOOT (z 36.5-38.5) that the fingers lift on, a rim wall
                       inside the cap, four keys, four crush lands that centre the locked cap (brief 10.44 item 2), the bolt's guide with its spring tongue, four posts with M2 inserts, the
                       pack pocket's ribs and stops, the USB-C port's closed shroud (block, channel, band and brow)
  M-G09 latch bolt     (new) slides radially in the guide; its square flanks are the cap's hard stop both ways; released by
                       a 1.3 mm hex key pushed in through a dia 2.0 pinhole in the cap's side wall (brief 10.38 item 1)
  M-G02 head cap       ONE black cup: plate with the conical button hole, the 45 deg chamfer with three window slots, the
                       wall down to z 39.0 (0.5 shadow line over the foot), four pads with coned helical pockets, the latch
                       pad with the bolt's slot, the USB opening with strap notch and anchor recess, one even ring of raised grip ribs
  M-G03 button         sealed TPU 88A insert (MJF, dyed black, brief 10.54) pressed into the cap's cone (face dia 12, 0.5 under the top)
  M-G06 light tray     laser-sintered white nylon 12 (brief 10.54) on the board: hoop, inner walls, end walls, a baffle before every LED (brief 10.35), lugs, the
                       perforated floor sheet with the pads that stop the cap's plate (brief 10.38 item 2)
  M-G08 window seg.    (new) three identical laser-sintered white nylon 12 bars in the cap's slots: the lit chamfer
  M-G07 USB cover      TPU 88A stopper (MJF, dyed black) with the notch-filling tongue, strap and anchor flange
  M-G05 spreader plate (cut back at the bolt's guide), BP-56 sponge disc (replaces the aerogel), BP-57 silicone, the pack,
  M-S02 spacers, the M3 screws 91292A112 with washers 93475A210 into the collar's inserts (puck_top), the M2 inserts
  94459A120 (BP-71) in the posts and the M2 flat heads 92125A052 through the tray's lugs and the board.
Frame: lid frame (r from the axis, z up, angles counter-clockwise from +x seen from above; +y = USB side, -y = cook).
The cap is modelled LOCKED. Deviations from the definitions are listed in proto/docs/r4/HANDOVER_head.md; the corrections after the
independent check and the geometry audit (brief 10.38, 10.40) are R4["fix"] in params_r4_head.py and section 9 of the hand-over.
"""
import os
import sys
from math import atan2, ceil, cos, degrees, hypot, pi, radians, sin, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import params_r4_head  # noqa: E402
from bought import battery  # noqa: E402
from bought import fasteners as F  # noqa: E402
from lib import Part, Profile, box, common_volume, compound, cut_all, cylinder, fuse_all, poly_profile, ring, sector  # noqa: E402
from params import P  # noqa: E402
from puck_lib import stadium_y, ycyl  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
R = P["r4_head"]
OUT = params_r4_head.R4["out"]                         # brief 10.54 item 2: the four small parts outsourced (SLS PA12 white, MJF TPU 88A black)
L = params_r4_head.light()
H = P["head"]                                          # r3 values still used: floor bosses, recess
Z_FLOOR_TOP = 38.5
Z_PLATE = (39.0, 39.5)
Z_PACK = 39.5 + 0.06
SPACER_H = 2.95
SIL_WASHER = 0.8
G = P["contact_gap"]
POSTS = [(sx * R["post_xy"], sy * R["post_xy"]) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
GROUPS = L["groups_deg"]
T20 = tan(radians(R["cone_deg"]))
TURN = R["turn_deg"]
R_ARC = 38.45                                          # the pads' and pockets' mm-to-degree radius (the definition's mm2deg)
KW = degrees(R["key_w"] / 2.0 / 38.3)                  # key half width (deg)
PD = degrees(4.3 / R_ARC)                              # pocket's closed end: 4.3 mm clockwise of the key's centre
SW_DEG = degrees(R["stop_wall"] / R_ARC)
EW_DEG = degrees(R["end_wall"] / R_ARC)
M2_INSERT, M2_SCREW = R["m2_insert"][0], R["m2_screw"][0]
M3_SCREW, M3_WASHER = R["m3_screw"][0], "93475A210"


def sec(r0, r1, z0, z1, a0, a1):
    return sector(r0, r1, z0, z1, 0.5 * (a0 + a1), a1 - a0)


def rev(points, a0, a1):
    """Revolve an (r, z) polygon from angle a0 to a1 (deg, counter-clockwise)."""
    w = cq.Wire.makePolygon([V(r, 0, z) for r, z in points], close=True)
    s = cq.Solid.revolve(cq.Face.makeFromWires(w), a1 - a0, O, Z)
    return s.rotate(O, Z, a0)


def loft_rz(fn, a0, a1, n=5):
    """Loft through n (r, z) polygons fn(angle) placed on vertical half planes from a0 to a1: helical, coned faces."""
    ws = []
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1.0)
        c, s = cos(radians(a)), sin(radians(a))
        ws.append(cq.Wire.makePolygon([V(r * c, r * s, z) for r, z in fn(a)], close=True))
    return cq.Solid.makeLoft(ws, False)


def pad_span(K):
    """Locked angular span of the pad of the key at K: stop wall, pocket, entry channel, end wall."""
    return K - PD - SW_DEG, K + TURN + PD + EW_DEG


def z_lip(r, phi, K):
    """Top of the cap's lip (cone 20 deg falling outward, helix 0.05 mm/deg): 41.9 at r 37.7 at the pocket's closed end."""
    return R["key_z"][0] - R["lift_ramp"][0] * (phi - (K - PD)) - T20 * (r - R["pad_r_in"])


def z_key(r, psi, K):
    """Underside of a key (same cone and helix): 41.9 at r 37.7 at its stop-side (clockwise) flank."""
    return R["key_z"][0] - R["lift_ramp"][0] * (psi - (K - KW)) - T20 * (r - R["pad_r_in"])


def kidney(expand=0.0, z0=36.0, z1=40.0):
    """The two kidney slots inside the neck's bore (r3, unchanged) [arch 3.6]."""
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


# ============================================================================================ M-G01 head base
def key_solid(K):
    tip, kr = R["key_tip_r"], R["fix"]["key_root_r"]           # HG-9: root at r 33.5 (no 0.15 slit beside the floor screw's clearance)
    zs, rs = R["key_step"]
    zt = R["key_z"][1]
    rf = R["key_foot_r"]

    Rf = R["fix"]["root_R"]
    a20 = radians(R["cone_deg"])
    tl = Rf / tan(radians(45.0 - R["cone_deg"] / 2.0))                 # tangent length in the 70 deg corner (0.714 for R0.5)

    def sect(psi):
        zc = z_key(rf, psi, K)
        cxr, czr = rf + Rf, zc - tl                                       # fillet centre: R0.5 between the block's face r 37.4 and the coned underside (10.38 item 4)
        arc = [(cxr + Rf * cos(radians(a)), czr + Rf * sin(radians(a))) for a in (180.0, 152.5, 125.0, 97.5)]
        tp = (rf + tl * cos(a20), zc - tl * sin(a20))
        return [(kr, 38.2), (rf, 38.2)] + arc + [tp, (tip, z_key(tip, psi, K)), (tip, zt), (rs, zt), (rs, zs), (kr, zs)]
    return loft_rz(sect, K - KW, K + KW)


def guide_and_tongue():
    """Bolt guide (r 34.0-37.4, 168-192 deg) with its radial pocket, open at the top and at the back; the spring tongue
    printed with it (as printed: free, 0.4 into the bolt's place = its preload) and rooted 20 mm away in the rim wall.
    F-head (10.38 item 1, 10.40 item 1): no roof; the bolt's lug stops on the guide's back face (3.4 thick); the outer face
    is cut back where the release rod's tip passes when the cap is turned open (F2)."""
    _, r1, a0, a1, z0, z1 = R["guide"]
    X = R["fix"]
    rg = X["guide_r_in"]
    la = R["latch_deg"]
    hw = R["guide_pocket_w"] / 2.0
    rt0, rt1, zt0, zt1, tl = X["tongue"]
    a_free = la - degrees(hw / rt1)                     # free end just past the bolt's clockwise flank
    a_root = a_free + degrees(tl / (0.5 * (rt0 + rt1)))
    g = sec(rg, r1, z0 - 0.3, z1, a0, a1)               # guide body: 0.6 behind the free tongue (HG-6)
    g = fuse_all(g, [sec(rt0, rt1, zt0, zt1, a_free, a_root),                        # tongue 1.2 x 8.0, 20 free
                     sec(rt0, R["base_rim_r_pad"] - 0.2, zt0, zt1, a_root - 3.0, a_root)])   # its root: an arm into the rim wall, above the spreader plate
    nx, ny = R["spreader_notch"]
    g = g.cut(box(-nx, 0.0, -20.0, 20.0, z0 - 1.0, Z_PLATE[1] + 0.1))                  # nothing of the guide inside x -30.5 at the plate's level
    cr, ca0, ca1, cz0, cz1 = X["guide_cutback"]
    nr, na0, na1, nz0, nz1 = X["rim_notch"]
    pk = box(-(r1 + 0.2), -(rg - 0.5), -hw, hw, R["bolt"][4] - 0.1, z1 + 0.5)
    pe = [e for e in pk.Edges() if abs(e.BoundingBox().zmax - (R["bolt"][4] - 0.1)) < 1e-6 and e.BoundingBox().xlen > 1.0]
    pk = pk.fillet(X["root_R"], pe)                                                    # R0.5 in the pocket's two bottom corners (10.38 item 4)
    cuts = [pk,                                                                         # pocket 5.3 wide, open at the top and at the back
            sec(cr, 39.0, cz0, cz1, ca0, ca1),                                         # F2: the rod's path while the cap turns open
            sec(nr, 39.0, nz0, nz1, na0, na1)]
    return g, cuts


def crush_lands(zone=False):
    """Brief 10.44 item 2 (check F9): four crush lands on the stepped-in rim wall (r 37.40), one behind each of the cap's four
    pads, under the pad's end wall when locked. Plan: the lead-in rises at 30 deg to the wall face on the clockwise side (where
    the pad comes from) and crosses the pad face's radius r 37.70 1.95 deg clockwise of the pad's leading edge, so that the pad
    rides on only in the last 1.95 deg of the 12 deg turn; then a top 1.0 wide at r 37.80 (0.10 into the pad's face, class R);
    square counter-clockwise end, 0.17 deg inside the leading edge. Height: z 39.5 (the pad face's lower edge) to 44.5 (the
    wall's top). zone=True returns, per land, the sector outside the wall that holds only the land (check rows)."""
    w, pr, lead, a_c, z0, z1 = R["fix"]["crush_land"]
    rw, rf = R["base_rim_r_pad"], R["pad_r_in"]                 # 37.40 wall face, 37.70 pad face
    rt = rw + pr                                                  # 37.80
    t30 = tan(radians(lead))
    out = []
    for K in R["key_deg"]:
        le = pad_span(K)[1]                                       # the pad's leading (counter-clockwise) edge, locked
        ac = radians(le - a_c)                                    # where the lead-in crosses r 37.70
        a_f = ac - (rf - rw) / t30 / (0.5 * (rf + rw))            # foot of the lead-in on the wall face (0.52 mm before)
        a_t0 = ac + (rt - rf) / t30 / (0.5 * (rt + rf))           # start of the top (0.17 mm after)
        a_t1 = a_t0 + w / rt                                      # end of the top (1.0 mm at r 37.80)
        if zone:
            out.append(sec(rw + 0.002, rt + 0.3, z0 - 0.2, z1 + 0.1, degrees(a_f) - 0.3, degrees(a_t1) + 0.3))
            continue
        ri = rw - 0.15                                            # buried 0.15 in the wall (fuses)
        pt = lambda r, a: (r * cos(a), r * sin(a))                # noqa: E731
        am = 0.5 * (a_t0 + a_t1)
        wp = (cq.Workplane("XY").workplane(offset=z0).moveTo(*pt(ri, a_f)).lineTo(*pt(rw, a_f)).lineTo(*pt(rt, a_t0))
              .threePointArc(pt(rt, am), pt(rt, a_t1)).lineTo(*pt(ri, a_t1)).threePointArc(pt(ri, 0.5 * (a_f + a_t1)), pt(ri, a_f)).close())
        out.append(wp.extrude(z1 - z0).val())
    return out


def shroud():
    """USB-C shroud (light-port B2): front block on the floor, channel for the shell, cheeks, shelf, back web, band, brow."""
    hw = L["shroud_half_w"]
    rf = L["shroud_face_r"]
    y0 = L["shroud_block_y0"]
    sw, sz0, sz1, sy = L["shell"]
    c = L["shell_clear"]
    cx = sw / 2 + c                                     # 4.62
    zch = sz0 - c                                       # 47.44
    ct, cy0, _ = L["shroud_cheek"]
    wy0, wy1 = L["shroud_web_y"]
    X = R["fix"]
    cz1 = X["port_wall_top"]                            # F3: cheeks, web and fins to 0.05 under the board (was 50.5)
    zb = 38.2
    block = box(-hw, hw, y0, 40.0, zb, 50.9).intersect(cylinder(rf, zb - 1, 52))
    cheeks = [box(s * cx if s > 0 else -cx - ct, cx + ct if s > 0 else -cx, X["cheek_plus_y0"] if s > 0 else cy0, y0 + 0.01, zb, cz1) for s in (1, -1)]   # the +x cheek starts behind the supply wire's entry into J3 (F11b)
    shelf = box(-cx - ct, cx + ct, cy0, y0 + 0.01, zch - 1.0, zch)
    web = box(-cx, cx, wy0, wy1, zb, cz1)
    fill = box(-cx, cx, wy1 - 0.01, y0 + 0.01, zb, zch - 1.0 + 0.01)                  # HG-2: solid back to the web under the shelf (no sealed hollow)
    fx, fy0, fy1 = X["back_fins"]
    fins = [box(s * fx if s > 0 else -cx - 0.01, cx if s > 0 else -fx, fy0, fy1, zch - 0.01, cz1) for s in (1, -1)]   # F3: a line in a side slit ends on them; +x fin flush with the web's face x 4.62 (brief 10.48 item 3: the 0.01 sliver beside the +x cheek's start is gone)
    band = box(-hw, hw, 30.0, 40.0, 50.9 - 0.01, L["shroud_z"][1]).intersect(ring(L["band_r_in"], rf, 50.0, 54.0))
    fr0, fz0, fr1, fz1 = L["corner_fillet"]
    band = band.intersect(rev([(30.0, 40.0), (fr1 + fz1 - 0.3 * 2 ** 0.5 - 40.0, 40.0), (30.0, fr1 + fz1 - 0.3 * 2 ** 0.5 - 30.0)], 60.0, 120.0))   # 0.3 under the cap's 45 deg corner fillet (it ran into it)
    s = fuse_all(block, cheeks + [shelf, web, band, fill] + fins)
    zbr = L["brow_z0"]
    li = L["brow_leadin"]
    yw = L["band_r_in"] - 0.6                                                           # 36.85: the shell's front when the board is lowered 1.2 forward is at 36.75
    chan = box(-cx, cx, wy1, yw, zch, 51.0)                                             # behind the window: the channel, open up to the board (the shell drops in here)
    zs = 0.5 * (sz0 + sz1)
    win = stadium_y(sw + 2 * c, (sz1 - sz0) + 2 * c, yw - 0.01, 40.0, zs).intersect(box(-cx, cx, yw - 0.1, 40.1, zch - 0.1, zbr))   # F3: the window follows the shell's stadium 0.15 off (no open corners)
    xl = (sw - (sz1 - sz0)) / 2 + ((((sz1 - sz0) / 2 + c) ** 2 - (zbr - zs) ** 2) ** 0.5)  # half width of the window at the brow (3.41)
    lead = rev([(L["band_r_in"] - 0.01, zbr - 0.01), (L["band_r_in"] + li, zbr - 0.01), (L["band_r_in"] - 0.01, zbr + li)], 70.0, 110.0) \
        .intersect(box(-xl, xl, 30.0, 40.0, zbr - 0.1, zbr + 1.0))                     # HG-3 / F4: revolved lead-in on the brow's back lower edge (no fin)
    return cut_all(s, [chan, win, lead])


def build_base():
    zu = R["z_under"]
    fz0, fz1 = R["foot_z"]
    rin = R["foot_inner_r"]
    r1 = R["head_r"]
    e = R["foot_edge_R"]
    pr = Profile("head base").pt(0.0, zu).pt(rin, zu).pt(rin, fz0).pt(r1, fz0, e).pt(r1, fz1).pt(0.0, fz1)
    body = pr.revolve()
    m0, m1, md = R["fix"]["moat"]
    body = body.cut(ring(m0, m1, fz1 - md, fz1 + 0.1))                                # capillary break under the cap's wall: r 38.5-39.0, lip outside it 1.0 (HG-5, F7)
    body = body.cut(cylinder(R["recess"][0] / 2, Z_FLOOR_TOP - R["recess"][1], Z_FLOOR_TOP + 0.5))
    zb = Z_FLOOR_TOP - 0.6                                                              # every feature starts inside the floor (z 37.9; in the recess it stands on its floor)
    adds = []
    bd, bh, bhole = H["bosses"]
    for x, y in P["collar_nuts"][0]:
        adds.append(cylinder(bd / 2, zb, zu + bh, x, y))
    keep = cylinder(R["post_trim_r"], zb - 1, 60.0)                                   # stationary: inside r 37.4 below the board
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    for sx in (1, -1):
        for sy in (1, -1):
            x0, x1 = sorted((X0 + sx * pr_["x"][0], X0 + sx * (pr_["x"][1] if sx < 0 else pr_["x"][1] + 3.0)))
            y0, y1 = sorted((sy * pr_["y"][0], sy * pr_["y"][1]))
            adds.append(box(x0, x1, y0, y1, zb, P["pocket"][2]).intersect(keep))
            sx0, sx1 = sorted((X0 + sx * pr_["stop_x"], X0 + sx * (pr_["stop_x"] + pr_["t"])))
            sy0, sy1 = sorted((sy * v for v in (pr_["stop_y"] if sx < 0 else pr_["stop_y_plus"])))
            adds.append(box(sx0, sx1, sy0, sy1, zb, P["pocket"][2]).intersect(keep))
    for x, y in POSTS:
        adds.append(cylinder(R["post_d"] / 2, zb, R["post_top_z"], x, y).intersect(keep))
    # rim wall: r 37.2-38.2, stepped in to r 36.4-37.4 where a pad passes or sits, open over the pack's end
    t, rz0, rz1 = R["rim_wall"]
    rw = ring(R["base_rim_r"] - t, R["base_rim_r"], zb, rz1)
    ranges = [(pad_span(K)[0] - TURN - 1.0, pad_span(K)[1] + 1.0) for K in R["key_deg"]] + [(R["latch_pad_deg"][0] - TURN - 1.0, R["latch_pad_deg"][1] + 1.0)]
    rw = cut_all(rw, [sec(R["base_rim_r_pad"], 39.0, zb - 0.1, rz1 + 0.1, a0, a1) for a0, a1 in ranges] + [sec(35.0, 39.0, zb - 0.1, rz1 + 0.1, *R["rim_wall_gap_deg"])])
    adds.append(rw)
    adds += [sec(R["base_rim_r_pad"] - t, R["base_rim_r_pad"], zb, rz1, a0, a1) for a0, a1 in ranges]
    adds += [key_solid(K) for K in R["key_deg"]]
    sr0, sr1, sz1, sa0, sa1, sz2, sa2 = R["fix"]["skirt_0deg"]
    adds += [sec(sr0, sr1, zb, sz1, sa0, sa1), sec(sr0, sr1, zb, sz2, sa1 - 0.01, sa2)]   # F13: black skirt in the shadow line where the rim wall is open over the pack's end
    adds += crush_lands()                                                               # 10.44 item 2 (F9): four crush lands centre the locked cap (no side play)
    g, gcuts = guide_and_tongue()
    adds.append(g)
    adds.append(shroud())
    body = fuse_all(body, adds)
    cuts = kidney(0.0, zu - 0.1, Z_FLOOR_TOP + 0.1)
    for x, y in P["collar_nuts"][0]:
        cuts.append(cylinder(bhole / 2, zu - 0.1, zu + bh + 0.1, x, y))
        cuts.append(cylinder(4.0, zu + bh, 50.0, x, y))                                 # room for the washer and the screw head (the key at 54.5 etc. stands beside it)
    for x, y in POSTS:
        cuts.append(F.insert_hole_cutter(M2_INSERT, x, y, z_open=R["post_top_z"] + 0.01, up=False, extra_depth=0.01))
    cuts += gcuts                                                                       # (the r4 rev B release hole in the foot is deleted: 10.38 item 1)
    body = cut_all(body, cuts)
    return body, pr


# ============================================================================================ M-G09 latch bolt
def build_bolt(pushed=0.0):
    """M-G09: a plain block with a chamfered tip (10.38 item 1) and a lug under its inner end, the outward stop (HG-1)."""
    w, h, ri, rt, z0 = R["bolt"]
    zt = z0 + h
    lr, lz = R["fix"]["bolt_lug"]
    body = box(-rt - 0.5, -ri, -w / 2, w / 2, z0, zt).intersect(cylinder(rt, z0 - 1, zt + 1))
    be = [e for e in body.Edges() if abs(e.BoundingBox().zmax - z0) < 1e-6 and e.BoundingBox().ylen < 1e-6 and e.BoundingBox().xlen > 1.0]
    body = body.chamfer(R["fix"]["bolt_edge_chamfer"], None, be)                     # 0.3 x 45 on its two bottom long edges: clears the pocket's R0.5 roots
    if R["fix"].get("bolt_lug_round_in"):                                            # brief 10.48 item 3 (final check F6): 1.0 thick all across
        lug = box(-lr - 0.5, -ri + 0.3, -w / 2, w / 2, lz, z0).intersect(cylinder(lr, lz - 1, z0 + 1)).cut(cylinder(ri, lz - 1, z0 + 1))   # top flush with the bolt's underside (no 0.01 step)
    else:
        lug = box(-lr - 0.5, -ri, -w / 2, w / 2, lz, z0 + 0.01).intersect(cylinder(lr, lz - 1, z0 + 1))
    b = body.fuse(lug)
    c = R["bolt_chamfer"]
    ch = cq.Workplane("XZ").polyline([(-rt - 0.5, zt - c - 0.5), (-rt + c + 0.5, zt + 0.5), (-rt - 0.5, zt + 0.5)]).close().extrude(w, both=True).val()
    b = b.cut(ch)
    return b.translate(V(pushed, 0, 0)) if pushed else b


# ============================================================================================ M-G02 head cap
def cap_profile():
    r0, r1 = R["cap_wall_r"]
    zc = R["cap_bottom_z"]
    zp0, zp1 = R["cap_plate_z"]
    hr0, hr1 = R["btn_hole_r"]
    cr0, cz0, cr1, cz1 = L["chamfer"]
    fr0, fz0, fr1, fz1 = L["corner_fillet"]
    pr = Profile("head cap")
    pr.pt(hr0, zp0).pt(fr0, fz0).pt(fr1, fz1).pt(r0, zc).pt(r1, zc, R["cap_edge_R"]).pt(cr0, cz0, 0.2).pt(cr1, cz1, 0.2).pt(hr1, zp1)
    return pr


def pocket_cut(K):
    rp, rk = R["pad_r_in"] - 0.15, R["pocket_r"]
    zr = R["pocket_z"][1]

    X = R["fix"]
    rr, rd = X["lip_relief"]
    Rp = X["pocket_R"]
    tp_ = Rp / tan(radians(45.0 - R["cone_deg"] / 2.0))
    a20 = radians(R["cone_deg"])

    def sect(phi):
        zl = z_lip(rk, phi, K)
        cxp, czp = rk - Rp, zl + tp_                                      # R0.2 in the pocket's inside corner (the key's tip leaves 0.35)
        arc = [(cxp + Rp * cos(radians(a)), czp + Rp * sin(radians(a))) for a in (277.5, 305.0, 332.5)]
        return [(rp, z_lip(rp, phi, K) - rd), (rr, z_lip(rr, phi, K)), (rk - tp_ * cos(a20), zl + tp_ * sin(a20))] + arc + [(rk, czp), (rk, zr), (rp, zr)]
    lip_end = K + TURN - PD                                                              # the entry channel's clockwise edge
    pk = loft_rz(sect, K - PD, lip_end)
    chan = sec(rp, rk, R["cap_bottom_z"] - 0.1, zr, lip_end - 0.01, K + TURN + PD)
    return pk.fuse(chan)


def grip_ribs():
    """Brief 10.44 item 3 / 10.40 item 10 (check F12): one even ring of fine raised ribs on the cap's outer face, 0.25 proud,
    0.7 wide, every 3 deg from 0 deg, z 40.0 to 51.0, interrupted only at the USB opening (no rib whose width reaches its span)
    and by a plain disc of dia 4 round the pinhole. Raised ribs thin no skin, so they run over the pockets. Returns the ribs,
    each 0.1 buried in the wall (they fuse), the disc already cut out."""
    pr, w, pitch, z0, z1, (g0, g1), dd = R["fix"]["grip_ring"]
    r1 = R["cap_wall_r"][1]
    hw = degrees(w / 2.0 / r1)
    disc = pinhole(d=dd, r0=r1 - 0.5, r1=r1 + 1.0)
    out = []
    for i in range(int(round(360.0 / pitch))):
        a = i * pitch
        if a + hw > g0 and a - hw < g1:
            continue                                                                    # the USB opening
        rb = box(r1 - 0.1, r1 + pr, -w / 2.0, w / 2.0, z0, z1).rotate(O, Z, a)
        if abs(a - R["fix"]["pinhole"][0]) < 10.0:
            rb = rb.cut(disc)                                                           # the plain disc round the pinhole
        out.append(rb)
    return out


def grip_grooves():
    """(Superseded by grip_ribs, brief 10.44 item 3; not built.) Brief 10.35 item 8: fine vertical grooves in the wall's outer
    face where the wall is whole (never over a pocket, the bolt slot, the port or its relief)."""
    gp = R["r35"]["grip"]
    m = gp["margin_deg"]
    banned = [(K - PD - m, K + TURN + PD + m) for K in R["key_deg"]]
    sl = degrees(R["latch_slot"][0] / 2 / 38.35)
    banned += [(R["latch_deg"] - sl - m, R["latch_deg"] + sl + m), (76.0, 113.0)]
    out = []
    a = 0.0
    while a < 360.0:
        ok = all(not (lo <= a <= hi or lo <= a + 360 <= hi or lo <= a - 360 <= hi) for lo, hi in banned)
        if ok:
            r1 = R["cap_wall_r"][1]
            g = box(r1 - gp["depth"], r1 + 1.0, -gp["width"] / 2, gp["width"] / 2, gp["z"][0], gp["z"][1]).rotate(O, Z, a)
            out.append(g)
        a += gp["pitch_deg"]
    return out


def pinhole(d=None, r0=38.9, r1=40.6):
    """Release hole through the cap's side wall at the bolt slot's centre (cap frame, locked), radial (10.38 item 1)."""
    a, z, dd = R["fix"]["pinhole"]
    s = cq.Solid.makeCylinder((d or dd) / 2, r1 - r0, V(r0, 0, z), V(1, 0, 0))
    return s.rotate(O, Z, a)


def release_rod(tip_r=None, d=None):
    """The 1.3 mm hex key (dia 1.5 over its corners) pushed in through the pinhole until its tip is at tip_r (check rows)."""
    a, z, _ = R["fix"]["pinhole"]
    dd, tr = R["fix"]["rod"]
    tr = tip_r or tr
    s = cq.Solid.makeCylinder((d or dd) / 2, 46.0 - tr, V(tr, 0, z), V(1, 0, 0))
    return s.rotate(O, Z, a)


def window_slot(gdeg, grow=0.0):
    """Slot through the chamfer in a lit arc: the band between two 45 deg lines square to the chamfer (light-port A2.3)."""
    lo, hi = 13.18 - grow, 16.0 + grow                  # z - r of the lower and the upper lip
    pts = [(38.2, 38.2 + lo), (40.3, 40.3 + lo), (38.9 + 0.6, 38.9 + 0.6 + hi), (37.3, 37.3 + hi)]
    h = L["win_half_deg"]
    return rev(pts, gdeg - h, gdeg + h)


def usb_cuts():
    w, h, zc = L["port_open"]
    nw, nd = L["strap_notch"]
    aw, ah, ad = L["anchor_recess"]
    ad = OUT["anchor_depth"]                                                             # brief 10.54 item 2: 0.7 deep, 0.8 of wall behind it
    cw, cb, cr = OUT["counterbore"]
    z_lo = zc - h / 2
    cuts = [stadium_y(w, h, 30.0, 42.0, zc),
            stadium_y(w + 2 * cw, h + cb, 30.0, cr, zc - cb / 2).intersect(cylinder(cr, 30, 60)),   # counterbore for the cover's bead: outer lip r 39.2-40.0 (0.8)
            box(-nw / 2, nw / 2, 30.0, 42.0, z_lo - nd, z_lo + 0.5),                       # strap notch in the opening's lower edge
            box(-aw / 2, aw / 2, 30.0, 0.0 + 38.5 + ad, z_lo - nd - 0.45, z_lo - nd - 0.45 + ah).intersect(cylinder(38.5 + ad, 30, 60))]   # anchor recess, 1.0 of wall stays
    ur, ua0, ua1, uz0, uz1 = R["usb_relief"]
    cuts.append(sec(R["cap_wall_r"][0] - 0.2, ur, uz0 - 0.1, uz1, ua0, ua1))
    return cuts


def build_cap(ribs=True):
    pr = cap_profile()
    body = pr.revolve()
    zc = R["cap_bottom_z"]
    rp = R["pad_r_in"]
    ri = R["cap_wall_r"][0]
    pad = [(rp, zc + 0.5), (rp + 0.5, zc), (ri + 0.1, zc), (ri + 0.1, 51.5), (ri, 51.5), (rp, R["pad_top_z"])]
    adds = [rev(pad, *pad_span(K)) for K in R["key_deg"]]
    lpad = [(rp, zc + 1.0), (rp + 0.9, zc + 0.1), (ri + 0.1, zc + 0.1), (ri + 0.1, 51.5), (ri, 51.5), (rp, R["latch_pad_top_z"])]
    adds.append(rev(lpad, *R["latch_pad_deg"]))
    if ribs:
        adds += grip_ribs()                                                             # 10.44 item 3: the even ring of raised grip ribs (the grooves in patches are gone)
    # (the three r3 snap lips under the plate are deleted: HG-4, 10.40 item 2; the button holds itself by its bead)
    body = fuse_all(body, adds)
    cuts = [pocket_cut(K) for K in R["key_deg"]]
    sw, sz0, sz1 = R["latch_slot"]
    cuts.append(box(-40.0, -30.0, -sw / 2, sw / 2, sz0, sz1).intersect(ring(rp - 0.2, R["pocket_r"], 30, 60)))
    cuts += [window_slot(g) for g in GROUPS]
    body = cut_all(body, cuts)
    for c in usb_cuts() + [pinhole()]:                                                   # overlapping tools: one at a time (the pinhole of 10.38 item 1 overlaps the bolt's slot)
        body = body.cut(c)
    return body, pr


# ============================================================================================ M-G03 button (TPU insert)
def build_button():
    """TPU insert: stiff centre, flexing membrane, skirt with a retaining bead that snaps under the plate's hole (10.40 item 2)."""
    b = poly_profile(list(OUT["btn_section"]), "button").revolve()                     # brief 10.56 item 1: TPU 88A, centre r 3.9, membrane 0.6 r 3.9-10.8; skirt 0.8, bead 0.4 x 0.6
    *arcs, zr = OUT["btn_relief"]
    for a0, a1 in arcs:
        b = b.cut(sec(10.5, 12.5, 52.0, zr, a0, a1))                                    # skirt ends at z 53.3 over Q4, Q5, Q7 (10.26 item 3), at home and through the 12 deg turn (10.58 item 2)
        b = b.cut(sec(11.6, 12.5, 52.0, 53.7, a0, a1))                                  # and no bead there (it would be 0.3, under the 0.6 rule)
    return b


# ============================================================================================ M-G06 light tray, M-G08 window segment
def tray_group(gdeg, leds):
    r0, r1 = L["tray_wall_r"]
    zt = OUT["tray_top_z"]                                 # brief 10.54 item 2: level with the pads (0.30 under the plate)
    z0 = 51.9 + G
    e0, e1 = OUT["end_wall_deg"]                         # brief 10.54 item 2: end walls 1.35 deg = 0.81 at r 34.5 (were 1.2 deg = 0.72)
    b0, b1 = OUT["baffle_r"]                               # brief 10.58 item 1: baffles 0.70 (r 36.70-37.40), 0.30 inside the cap's pads as they pass
    bh = L["baffle_half_len"]
    s0, s1 = R["r35"]["floor_strips_mm"]
    rl = L["led_r"]
    parts = [sec(r0, r1, z0, zt, gdeg - e1, gdeg + e1)]
    for s in (1, -1):
        parts.append(sec(r0, b1, z0, zt, gdeg + s * e0 if s > 0 else gdeg - e1, gdeg + e1 if s > 0 else gdeg - e0))
    for a in leds:
        ac = gdeg + a
        parts.append(sector(b0, b1, z0, zt, ac, 2 * degrees(bh / rl)))
        for s in (1, -1):
            am = ac + s * degrees(0.5 * (s0 + s1) / rl)
            parts.append(sector(r1 - 0.05, b0 + 0.05, z0, z0 + OUT["strip_t"], am, degrees((s1 - s0) / rl)))
    return parts


def sheet_windows_from_board(subs, r_in=None, r_out=None):
    """10.38 item 2: the plan boxes of every part on the head board's top face that the tray's floor sheet must clear,
    read from the board model's parts (Part.subs of M-E01). Used to write R4['fix']['sheet_windows'] and by row LP-21."""
    X = R["fix"]
    t, ri, ro, cl = X["sheet"]
    r_in, r_out = r_in or ri, r_out or ro + 0.15
    rows = []
    for s in subs:
        n, sh = (s["name"], s["shape"]) if isinstance(s, dict) else s
        if " board " in n:
            continue
        bb = sh.BoundingBox()
        if bb.zmin < 51.85:
            continue
        x0, x1, y0, y1 = bb.xmin - cl, bb.xmax + cl, bb.ymin - cl, bb.ymax + cl
        rmin = hypot(min(max(0, x0), x1), min(max(0, y0), y1))
        rmax = max(hypot(x, y) for x in (x0, x1) for y in (y0, y1))
        if rmin < r_out and rmax > r_in:
            rows.append((n.split()[0][3:], round(bb.xmin, 2), round(bb.xmax, 2), round(bb.ymin, 2), round(bb.ymax, 2), round(bb.zmax, 2)))
    return rows


def sheet_and_pads(z0):
    """The tray's floor (10.38 item 2): one perforated sheet 0.4 on the board inside the light ring, a window 0.4 clear
    round every part, open inside r 13 (under the button); pads dia 2.0 standing on it wherever it is whole, tops 0.2 under
    the plate (the cap's press stop), on rings r 14 to 33, 4 mm apart or more wherever the sheet is whole. Returns (sheet, pads, centres)."""
    X = R["fix"]
    t, ri, ro, cl = OUT["sheet"]                                                        # brief 10.54 item 2: sheet 0.8
    pd, ptop, _, (pr0, pr1) = OUT["pad"]                                                # pad tops 0.30 under the plate
    rects = [(x0 - cl, x1 + cl, y0 - cl, y1 + cl) for _, x0, x1, y0, y1, _ in X["sheet_windows"]]
    if X.get("sheet_min_web"):
        rects = sheet_web_bridges(rects, ri, ro + 0.1, X["sheet_min_web"])                           # brief 10.48 item 3: no web under 0.8
    if OUT.get("sheet_open"):
        sheet = sheet_solid(sheet_polygon(rects, ri, ro + 0.5), z0, t)                                # brief 10.54 item 2: every web under 0.8 removed by construction; out to r 34.95, inside the hoop (no slit at its face)
    else:
        wins = [box(a0, a1, b0, b1, z0 - 0.1, z0 + t + 0.1) for a0, a1, b0, b1 in rects]
        sheet = ring(ri, ro + 0.1, z0, z0 + t).cut(fuse_all(wins[0], wins[1:]))                     # windows fused first (overlapping cutters in one compound can be skipped silently)
    if X.get("sheet_min_web") and len(sheet.Solids()) > 1:
        sheet = max(sheet.Solids(), key=lambda s_: s_.Volume())                                      # a scrap cut off by the bridges is not printed
    keep_out = list(rects) + [(x - R["lug_d"] / 2 - 0.3, x + R["lug_d"] / 2 + 0.3, y - R["lug_d"] / 2 - 0.3, y + R["lug_d"] / 2 + 0.3) for x, y in POSTS]

    def free(x, y, m=pd / 2 + 0.05):
        if not (ri + m <= hypot(x, y) <= ro - m):
            return False
        return all(x + m <= a0 or x - m >= a1 or y + m <= b0 or y - m >= b1 for a0, a1, b0, b1 in keep_out)
    centres = []
    nr = 9
    for i in range(nr):                                                                 # rings every 2.4 mm from r 14 to 33, candidates every 1 mm along each
        r = pr0 + (pr1 - pr0) * i / (nr - 1.0)
        n = int(ceil(2 * pi * r / 1.0))
        for k in range(n):
            a = 2 * pi * (k + 0.5 * (i % 2)) / n
            x, y = r * cos(a), r * sin(a)
            if free(x, y) and all(hypot(x - u, y - v) >= 4.0 for u, v in centres):    # pads 4.0 apart or more, wherever the sheet is whole
                centres.append((x, y))
    # beside every tall part (0.9 high or more: L1, the transistors, U3) one pad on each side where the sheet is whole, so that the plate
    # cannot sag onto it under a press (HEAD-M14)
    for _, x0, x1, y0, y1, zt in X["sheet_windows"]:
        if zt < 52.85:
            continue
        xc, yc = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(0, 13):
                d = 0.25 * k + pd / 2 + cl + 0.05
                x = (x1 + d) if dx > 0 else (x0 - d) if dx < 0 else xc
                y = (y1 + d) if dy > 0 else (y0 - d) if dy < 0 else yc
                if free(x, y):
                    if all(hypot(x - u, y - v) >= 2.5 for u, v in centres):
                        centres.append((x, y))
                    break
    if X.get("sheet_min_web"):
        centres = [(x, y) for x, y in centres if common_volume(cylinder(pd / 2 - 0.05, z0 + 0.1, z0 + t - 0.1, x, y), sheet) > 0.9 * pi * (pd / 2 - 0.05) ** 2 * (t - 0.2)]
    pads = [cylinder(pd / 2, z0 + t - 0.01, ptop, x, y) for x, y in centres]
    return sheet, pads, centres


def sheet_polygon(rects, r_in, r_out, mw=None):
    """Brief 10.54 item 2: the floor sheet in plan (shapely): the ring r_in..r_out less the part windows (with the openings and bridges of
    sheet_web_bridges) and the lugs' holes, then OPENED by half the smallest web (shrunk and grown again by mw / 2): every web, peninsula
    or wedge of the sheet narrower than mw is gone, and the sheet's outer corners get a round of mw / 2. Islands that do not reach the
    hoop (r_out) are dropped (they would lie loose). Returns a shapely (Multi)Polygon."""
    from shapely.geometry import Point, box as sbox
    from shapely.ops import unary_union
    mw = mw or OUT["sheet_open"]
    ann = Point(0, 0).buffer(r_out, 64).difference(Point(0, 0).buffer(r_in, 64))
    cut = unary_union([sbox(a0, b0, a1, b1) for a0, a1, b0, b1 in rects] + [Point(x, y).buffer(R["lug_d"] / 2 - 0.01, 64) for x, y in POSTS])
    mat = ann.difference(cut)
    opened = mat.buffer(-mw / 2, 4).buffer(mw / 2, 4).intersection(mat).simplify(0.01)
    geoms = [g for g in getattr(opened, "geoms", [opened]) if g.area > 1.0 and g.exterior.distance(Point(0, 0).buffer(r_out, 64).exterior) < 0.05]
    return unary_union(geoms)


def sheet_solid(poly, z0, t):
    """Extrude a shapely (Multi)Polygon from z0 by t (the floor sheet)."""
    sols = []
    for g in getattr(poly, "geoms", [poly]):
        outer = cq.Wire.makePolygon([V(x, y, z0) for x, y in list(g.exterior.coords)[:-1]], close=True)
        inner = [cq.Wire.makePolygon([V(x, y, z0) for x, y in list(h.coords)[:-1]], close=True) for h in g.interiors]
        f = cq.Face.makeFromWires(outer, inner)
        sols.append(cq.Solid.extrudeLinear(f, V(0, 0, t)))
    return sols[0] if len(sols) == 1 else fuse_all(sols[0], sols[1:])


ALL_PAIRS = True                                         # brief 10.54 item 2: a thin web between two windows of the same joined group is bridged too (the scan found 0.02 to 0.34 there)


def sheet_web_bridges(rects, r_in, r_out, mw):
    """Brief 10.48 item 3 (final check F6): the floor sheet keeps no web under mw. A window closer than mw to the sheet's open centre
    (r_in) or its outer edge (r_out) is opened to it; then, while two windows (or joined groups of windows) that are not joined
    leave a web under mw between them, a bridge rectangle joins them (the two windows become one hole). Returns the window
    rectangles (x0, x1, y0, y1) with the openings and bridges added."""
    rs = list(rects)
    for a0, a1, b0, b1 in rects:
        cx = 0.0 if a0 <= 0.0 <= a1 else (a0 if a0 > 0 else a1)
        cy = 0.0 if b0 <= 0.0 <= b1 else (b0 if b0 > 0 else b1)
        rn = hypot(cx, cy)
        if rn > 0.0 and 0.0 < rn - r_in < mw:                                   # a web to the open centre: open the window towards it
            e = rn - r_in + 0.3
            rs.append((min(a0, a0 - cx / rn * e), max(a1, a1 - cx / rn * e), min(b0, b0 - cy / rn * e), max(b1, b1 - cy / rn * e)))
        fx, fy = max(((x, y) for x in (a0, a1) for y in (b0, b1)), key=lambda p: hypot(*p))
        rx = hypot(fx, fy)
        if 0.0 < r_out - rx < mw:                                               # a web to the outer edge: open the window outwards
            e = r_out - rx + 0.3
            rs.append((min(a0, a0 + fx / rx * e), max(a1, a1 + fx / rx * e), min(b0, b0 + fy / rx * e), max(b1, b1 + fy / rx * e)))

    def gaps(a, c):
        return max(c[0] - a[1], a[0] - c[1]), max(c[2] - a[3], a[2] - c[3])
    done, nb = set(), len(rs)                                                   # pairs already bridged; inside one group only the windows and openings (not the bridges) are paired
    while True:
        comp = list(range(len(rs)))

        def root(k):
            while comp[k] != k:
                comp[k] = comp[comp[k]]
                k = comp[k]
            return k
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                gx, gy = gaps(rs[i], rs[j])
                if gx <= 1e-6 and gy <= 1e-6:
                    comp[root(i)] = root(j)
        found = None
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                gx, gy = gaps(rs[i], rs[j])
                if gx <= 1e-6 and gy <= 1e-6:
                    continue                                                    # they overlap or touch: one hole
                if root(i) == root(j) and (not ALL_PAIRS or (i, j) in done or j >= nb):
                    continue
                if hypot(max(gx, 0.0), max(gy, 0.0)) < mw:
                    a, c = rs[i], rs[j]
                    bx = (max(a[0], c[0]), min(a[1], c[1])) if gx < 0 else (min(a[1], c[1]) - 0.02, max(a[0], c[0]) + 0.02)
                    by = (max(a[2], c[2]), min(a[3], c[3])) if gy < 0 else (min(a[3], c[3]) - 0.02, max(a[2], c[2]) + 0.02)
                    found = (bx[0], bx[1], by[0], by[1])
                    done.add((i, j))
                    break
            if found:
                break
        if not found:
            return rs
        rs.append(found)


def build_tray():
    r0, r1 = L["tray_wall_r"]
    z0 = 51.9 + G
    body = ring(r0, r1, z0, max(L["tray_hoop_z1"], z0 + OUT["sheet"][0]))               # brief 10.54 item 2: the hoop between the chambers 0.8 tall (was 0.57)
    sheet, pads, _ = sheet_and_pads(z0)
    adds = [sheet] + pads
    for g in GROUPS:
        adds += tray_group(g, R["r35"]["front_led_deg"] if g == 270.0 else R["r35"]["white_led_deg"])
    lt = R["lug_t"]
    for x, y in POSTS:
        lug = cylinder(R["lug_d"] / 2, z0, z0 + lt - G, x, y).intersect(cylinder(R["lug_trim_r"], 50, 56))
        a = degrees(atan2(y, x))
        arm = box(0, 40, -1.5, 1.5, z0, z0 + OUT["arm_t"]).rotate(O, Z, a).intersect(ring(r1 - 0.1, hypot(x, y), 50, 56))
        adds += [lug, arm]
    body = fuse_all(body, adds)
    cd, _, hd = L["lug_csk"]
    zt = z0 + lt - G
    d_csk = F.csk_seat(M2_SCREW, 0.05)
    cuts = []
    for x, y in POSTS:
        cuts.append(cylinder(hd / 2, z0 - 0.1, zt + 0.1, x, y))
        cuts.append(cq.Solid.makeCone(d_csk / 2 + 0.3, hd / 2, d_csk / 2 + 0.3 - hd / 2, V(x, y, zt + 0.3), V(0, 0, -1)))
    body = cut_all(body, cuts)
    fr0, fz0, fr1, fz1 = L["corner_fillet"]
    cz = fr1 + fz1 - OUT["fillet_gap"] * 2 ** 0.5
    return body.intersect(rev([(1.0, 50.0), (cz - 50.0, 50.0), (30.0, cz - 30.0), (1.0, cz - 30.0)], 0.0, 360.0))   # 0.30 under the cap's corner fillet as it turns over the walls (the sheet and pads inside r 30 kept)


def build_segment(gdeg):
    """One window segment M-G08 in its slot over the group at gdeg (even wall: the slot's real thickness, brief 10.35)."""
    c_out = L["chamfer"][0] + L["chamfer"][1] - L["seg_under_flush"] * 2 ** 0.5     # r + z of the outer face (92.26)
    ri = OUT["seg_inner_r"]                             # brief 10.54 item 2: r 37.91 (0.51 to the baffles, r 37.40 since brief 10.58)
    zr = 53.5
    lo = 13.18 + 0.03
    r_l = (c_out - lo) / 2.0
    pts = [(ri, L["seg_inner_z0"] + G), (ri, zr), (c_out - zr, zr), (r_l, c_out - r_l), (L["seg_inner_z0"] + G - lo, L["seg_inner_z0"] + G)]
    h = L["win_half_deg"] - degrees(OUT["seg_end_gap"] / 38.5)   # brief 10.54 item 2: 0.35 a end, no end fit (held by adhesive)
    seg = rev(pts, gdeg - h, gdeg + h)
    if OUT.get("seg_hold") == "adhesive":
        return seg
    rp_, rw, cs = R["fix"]["seg_ribs"]                  # 10.38 item 4: crush ribs on the two ends press on the slot's ends: the segment cannot fall out
    dth = degrees(rp_ / 38.5)
    ribs = []
    for c in cs:
        band = rev([(36.5, 36.5 + c - rw / 2), (41.0, 41.0 + c - rw / 2), (41.0, 41.0 + c + rw / 2), (36.5, 36.5 + c + rw / 2)], gdeg - h - 1.0, gdeg + h + 1.0)
        for a0, a1 in ((gdeg + h - 0.01, gdeg + h + dth), (gdeg - h - dth, gdeg - h + 0.01)):
            ribs.append(rev(pts, a0, a1).intersect(band))
    return fuse_all(seg, ribs)


# ============================================================================================ M-G07 USB cover
def cover_parts(state="closed"):
    """'closed': fitted (stopper in the opening, tongue in the strap notch, strap and anchor flange behind it); 'open': pulled
    out and hanging on its strap under the port (pictures only); 'print': the closed shape as it lies on the bed."""
    w, h, zc = L["port_open"]
    nw, nd = L["strap_notch"]
    tw, th = L["cover_tongue"]
    sw_, st, sl_ = L["strap"]
    aw, ah, at = L["anchor"]
    r_in = R["cap_wall_r"][0] + G
    r_out = R["cap_wall_r"][1] - L["seg_under_flush"]
    c_out = L["chamfer"][0] + L["chamfer"][1] - 0.1 * 2 ** 0.5
    env = cylinder(r_out, 40, 56).cut(cylinder(r_in, 39, 57)).intersect(cq.Solid.makeCone(c_out, c_out - 56.0, 56.0, V(0, 0, 0), Z))   # 0.1 under the wall and the chamfer
    z_lo = zc - h / 2
    cg = OUT["cover_body_gap"]
    stop = stadium_y(w - 2 * cg, h - 2 * cg, 30.0, 42.0, zc).intersect(env)
    cw, cb, cr = OUT["counterbore"]
    bg = OUT["cover_bead_gap"]
    bead = stadium_y(w + 2 * cw - 2 * bg, h + cb - 2 * bg, 30.0, 42.0, zc - cb / 2).intersect(ring(r_in, cr - G, 30, 60))   # brief 10.54 item 2: bead behind the outer lip
    stop = stop.fuse(bead)
    nwid, nhh, ndp = L["cover_nail"]
    ndp = OUT["cover_nail_depth"]                                                       # brief 10.54 item 2: 0.55 deep, 0.82 of TPU behind it (was 0.8 deep: 0.57)
    stop = stop.cut(box(-nwid / 2, nwid / 2, r_out - ndp, 42.0, zc + h / 2 - nhh, zc + h / 2 + 1.0))
    tongue = box(-tw / 2, tw / 2, 30.0, 42.0, z_lo - th, z_lo + 0.1).intersect(env)
    X = R["fix"]
    fw, fz0, fz1, ft = X["cover_flange"]
    ft = OUT["cover_flange_t"]                                                          # brief 10.54 item 2: 0.64 (0.8 cannot fit, the wall behind keeps 0.8)
    st = OUT["cover_strap_t"]                                                           # 0.8
    arc = lambda r0, r1, hw, z0, z1: box(-hw, hw, 0.0, 45.0, z0, z1).intersect(ring(r0, r1, z0 - 1, z1 + 1))   # noqa: E731  (bent to the cap's radius)
    strap = arc(r_in, r_in + st, sw_ / 2, z_lo - nd + G, z_lo)                          # HG-8: 0.6 thick, only inside the notch (z 43.12 up)
    flange = arc(r_in, r_in + ft, fw / 2, fz0, fz1)                                     # F8: 0.45 constant (was flat: 0.23 at its ends); its top overlaps the stopper's round
    closed = fuse_all(stop, [tongue, strap, flange])
    if state == "closed":
        return closed
    if state == "print":
        return closed.translate(V(0, 0, -zc))
    # HG-11: pulled out, the stopper hangs upside down outside the wall below the port, on the strap that runs out through
    # the notch from the flange: one body (flange, strap through the notch, stopper)
    zh = z_lo - nd + G
    hang = fuse_all(stop, [tongue]).rotate(V(0, 40.45, zh + st / 2), V(1, 40.45, zh + st / 2), 180.0)
    strap_o = box(-sw_ / 2, sw_ / 2, r_in, 41.3, zh, zh + st)
    return fuse_all(flange, [strap_o, hang])


def usb_plug_envelope():
    """A USB-C plug as it sits when charging: overmould 12.35 x 6.5 (UNCONFIRMED: recalled from the Type-C cable
    specification) 25 long with its face at the bore (y 38.5), and the plug's metal shell 8.25 x 2.4 in the socket."""
    _, sz0, sz1, sy = L["shell"]
    zc = 0.5 * (sz0 + sz1)
    boot = stadium_y(12.35, 6.5, 38.5, 63.5, L["port_open"][2])
    shell = stadium_y(8.25, 2.4, sy - 6.15, 38.5, zc)
    return boot, shell


# ============================================================================================ M-G05 spreader plate
def plate_outline(z0, z1, expand=0.0):
    d, hw, cr = P["up14"]["plate"]
    d = min(d, 2 * (R["base_rim_r_pad"] - R["rim_wall"][0] - 0.2))                     # r4: dia 72.4, 0.2 inside the rim wall where it steps in (r 36.4); r3 dia 73.6
    r = d / 2 + expand
    hw = hw + expand
    s = cylinder(r, z0, z1).intersect(box(-r - 1, r + 1, -hw, hw, z0, z1))
    try:
        es = [e for e in s.Edges() if abs(e.BoundingBox().zlen - (z1 - z0)) < 1e-6 and e.BoundingBox().xlen < 1e-6]
        f = s.fillet(cr, es)
        if f.isValid():
            s = f
    except Exception:  # noqa
        pass
    nx, ny = R["spreader_notch"]
    return s.cut(box(-60, -nx, -ny, ny, z0 - 1, z1 + 1))                                 # cut back at the bolt's guide (R4_head 8)


def stop_cuts(z0, z1, sw):
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    xc = X0 - (pr_["stop_x"] + pr_["t"] / 2)
    yi = pr_["stop_y"][0] - 0.6
    out = [fuse_all(box(xc - sw / 2, xc + sw / 2, min(s * (yi + sw / 2), s * 30.0), max(s * (yi + sw / 2), s * 30.0), z0, z1),
                    [cylinder(sw / 2, z0, z1, xc, s * (yi + sw / 2))]) for s in (1, -1)]
    xp = X0 + (pr_["stop_x"] + pr_["t"] / 2)
    yn = pr_["stop_y_plus"][1] + 0.6
    out.append(fuse_all(box(xp - sw / 2, 45.0, -yn + sw / 2, yn - sw / 2, z0, z1),
                        [box(xp, 45.0, -yn, yn, z0, z1), cylinder(sw / 2, z0, z1, xp, yn - sw / 2), cylinder(sw / 2, z0, z1, xp, -yn + sw / 2)]))
    return out


def build_plate():
    return cut_all(plate_outline(*Z_PLATE), stop_cuts(Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1, P["plate"][2]))


# ============================================================================================ build
def build(Pp=None):
    parts = []
    PA = P["rho"]["PA12"]
    base, bpr = build_base()
    parts.append(Part("M-G01", "head-base", "Head base (hidden but for its foot): floor on the collar, foot dia 80 x 2.0 (z 36.5-38.5) with a 0.5 capillary groove "
                      "(r 38.5-39.0, lip 1.0), rim wall 1.0 (z to 44.5, open at -33..+33 deg with a black skirt), four keys 8.0 wide to r 38.85 with 20 deg coned "
                      "helical undersides and R0.5 roots, four crush lands 1.0 x 0.40 on the stepped-in wall behind the pads (centre the locked cap), the bolt's guide (r 34.0-37.4, its back face the bolt's stop) with its 20 mm spring tongue, four posts "
                      "dia 8 with M2 insert holes 3.3 x 4.7, pack ribs and stops, the USB shroud (solid block, window round the shell, cheeks, web and fins to "
                      "z 50.85, band 0.75 with brow at z 50.95)", "puck", "MJF", "MJF PA12, black, matte", shape=base, density=PA, profiles=[bpr], asm_step="C1",
                      asm_dir=(0, 0, -1), asm_with="head", owner="puck", qty=2, rules=dict(wall=0.75, hole=2.0),
                      notes="Order 2 (brief 10.35 item 7: the M2 inserts sit beside 0.82 of nylon; the second is the spare). Band 0.75 under the 1.0 MJF wall: ruled 10.31 item 9."))
    parts.append(Part("M-G09", "latch-bolt", "Latch bolt 5.0 x 9.5 (z 40.4-49.9), r 33.0 to its tip r 39.0 (out), a lug under its inner end (r 33.0-34.0, to z 38.6) "
                      "that stops on the guide's back face, 1.0 x 45 top outer chamfer; released by the 1.3 mm hex key through the cap's pinhole", "puck", "MJF", "MJF PA12, black, matte", shape=build_bolt(),
                      density=PA, asm_step="C1", asm_dir=(0, 0, -1), asm_with="head", owner="puck", qty=2, rules=dict(wall=1.0),
                      notes="New (R4_head 3.3; brief 10.35 item 6, 10.38 item 1, 10.40 item 1). Order 2 with the base. Put in from above before the board; the board keeps it in."))
    cap, cpr = build_cap()
    parts.append(Part("M-G02", "head-cap", "Head cap: one black cup, plate 1.0 (z 53.6-54.6) with the conical button hole, 45 deg x 2.2 chamfer with three window "
                      "slots (+-35 deg at 0, 180, 270), wall r 38.5-40.0 from z 39.0, four pads with coned helical pockets (0.8 skin), latch pad with the bolt's "
                      "slot and the dia 2.0 release pinhole, USB opening 13.2 x 7.3 with strap notch and anchor recess, bore relief r 38.9 at 94-110 deg, an even ring of grip ribs "
                      "0.25 x 0.7 every 3 deg (z 40-51, open at the port, plain disc dia 4 round the pinhole)", "puck", "MJF",
                      "MJF PA12, black, matte", shape=cap, density=PA, profiles=[cpr], asm_step="C6", asm_dir=(0, 0, -1), asm_with="head-board", owner="puck",
                      rules=dict(wall=0.55, hole=2.0, gap=0.5),
                      notes="Turns 12 deg counter-clockwise to lock. Skin 0.8 outside the pockets and the lips 0.55 at the slot: ruled / on the printing supplier's question list."))
    parts.append(Part("M-G03", "button", "Button: sealed TPU 88A insert, dyed black, face dia 12 at z 54.1 (0.5 under the top), centre r 6.0 0.55 thick (0.15 over the switch), "
                      "ring 0.8 from r 6.0 to 10.8 (top 54.45), cone seat in the plate's hole, skirt 0.8 with a retaining bead 0.4 proud and 0.6 tall under the hole "
                      "(none over Q4, Q5, Q7)", "puck", "MJF_TPU", "MJF TPU 88A (95A if offered), dyed black",
                      shape=build_button(), density=1.2, asm_step="C5", asm_dir=(0, 0, -1), asm_with="head-cap", owner="puck", rules=dict(wall=0.55),
                      notes="Brief 10.54 item 2: outsourced. The centre is 0.55 (face 0.5 under the top and 0.15 over the switch are both fixed): under the 0.8 rule, lead to rule."))
    parts.append(Part("M-G06", "light-tray", "Light tray: laser-sintered nylon 12, natural white, on the board, hoop r 34.5-35.3, inner walls and end walls to z 53.3, a baffle 5.0 x 0.70 "
                      "(r 36.70-37.40: brief 10.58) before each of the 18 white LEDs (brief 10.35), floor strips 0.8, four countersunk lugs, a perforated floor sheet 0.8 with pads dia 2.0 0.3 under the plate",
                      "puck", "SLS_PA12", "SLS nylon 12 (PA 2200), natural white, as sintered (no dye, no coating)",
                      shape=build_tray(), density=0.93, asm_step="C4", asm_dir=(0, 0, -1), asm_with="head-board", owner="puck", rules=dict(wall=0.7, hole=1.5, gap=0.5),
                      notes="Brief 10.54 item 2: outsourced. The 18 baffles are 0.70 (brief 10.58 item 1); every other wall and sheet 0.8. Floor sheet and pads: brief 10.38 item 2; its part windows are read from the board model (R4['fix']['sheet_windows'], row LP-21)."))
    segs = [build_segment(g) for g in GROUPS]
    parts.append(Part("M-G08", "window-segments", "3 window segments (identical, symmetric): laser-sintered white nylon 12 bars in the chamfer's slots, outer face 0.1 under the chamfer, "
                      "inner face r 37.91 from z 51.9 to 53.5 (0.81 wide or more), 0.35 short of each slot end, fixed with two dots of clear silicone adhesive each", "puck", "SLS_PA12",
                      "SLS nylon 12 (PA 2200), natural white, as sintered (no dye, no coating)",
                      shape=compound(segs), density=0.93, asm_step="C5", asm_dir=(0, 0, -1), asm_with="head-cap", owner="puck", qty=3, rules=dict(wall=0.8),
                      notes="Brief 10.54 item 2: outsourced; crush ribs deleted (no fit can hold over +-0.3 on both parts): lead to rule the adhesive."))
    parts.append(Part("M-G07", "usb-cover", "USB-C cover: TPU 88A stopper, dyed black, 13.1 x 7.2 x 1.4 in the 13.2 x 7.3 opening, 0.1 under flush, a bead 0.6 proud at both ends and "
                      "the bottom that sits behind the opening's 0.8 outer lip, nail scallop in its top edge, tongue 4.0 x 2.3 that fills the strap notch, strap 4.0 x 0.8 and anchor flange "
                      "8.4 x 0.64 (arcs bent to the cap's radius) in the wall's recess (tethered)", "puck", "MJF_TPU",
                      "MJF TPU 88A (95A if offered), dyed black", shape=cover_parts("closed"), density=1.2, asm_step="C5", asm_dir=(0, -1, 0), asm_with="head-cap",
                      owner="puck", rules=dict(wall=0.6), notes="Brief 10.54 item 2: outsourced. Nothing of it inside r 38.5 (LP-12). Fitted into the cap on the bench and stays there."))
    parts.append(Part("M-G05", "spreader-plate", "Spreader plate 0.5 (z 39.0-39.5): a strip of a dia 72.4 disc, 34.8 wide, cut back to x -30.5 for |y| < 9.0 at the bolt's guide",
                      "puck", "SHEET", "5052 aluminium 0.5, laser cut, deburred; polyimide tape on top", shape=build_plate(), density=P["rho"]["AL"], asm_step="C2",
                      asm_dir=(0, 0, -1), asm_with="head", owner="puck", rules=dict(wall=0.5, hole=2.2)))
    sd, st = R["sponge"]
    z_s = Z_FLOOR_TOP - R["recess"][1] + G
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    rib_cuts = [box(min(X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)), max(X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)),
                    sy * 18.25 - 1.0, sy * 18.25 + 1.0, 37.0, 40.0) for sx in (1, -1) for sy in (1, -1)]
    rib_cuts += [box(X0 - pr_["stop_x"] - pr_["t"] - 0.5, X0 - pr_["stop_x"] + 0.5, -pr_["stop_y"][1] - 0.5, pr_["stop_y"][1] + 0.5, 37.0, 40.0)]
    sponge = cut_all(cylinder(sd / 2, z_s, z_s + st), kidney(0.5, 37.0, 40.0) + rib_cuts)
    parts.append(Part("BP-56", "sponge-disc", "Closed-cell silicone sponge disc dia 53 x 0.8 in the floor's recess (replaces the aerogel disc, brief 10.16 item 1), "
                      "cut open over the kidney slots", "puck", "CUT", "closed-cell silicone sponge 0.8 (purchase line 24)", shape=sponge, density=0.3,
                      asm_step="C2", asm_with="head", owner="puck", bought=True))
    (sr0, _), _ = P["head_sil_ring"]
    sil = ring(sr0, P["up14"]["plate"][0] / 2, Z_FLOOR_TOP + G, Z_PLATE[0] - G).intersect(plate_outline(37.0, 41.0))
    sil = cut_all(sil, stop_cuts(37.0, 41.0, P["plate"][2]))
    parts.append(Part("BP-57", "head-silicone-ring", "Silicone 0.5 under the plate's two ends on the outer floor, cut with the plate as the template (also cut back at the guide)",
                      "puck", "CUT", "solid silicone 0.5", shape=sil, density=P["rho"]["SIL"], asm_step="C2", asm_with="head", owner="puck", bought=True))
    pk = battery.pack("BP-52", worst=True, leads=False).rotate(O, Z, 180.0).translate(V(X0, 0, Z_PACK))
    parts.append(Part("BP-52", "pack", "Jauch LP103450JH+PCM+PTC, 1,920 mAh, 54 x 34.5 x 10.5 (listed) on the plate, wire end at -x", "puck", "BOUGHT", "bought",
                      shape=pk, fixed_mass=35.0, asm_step="C3", asm_dir=(0, 0, -1), asm_with="head", level="envelope", owner="puck", bought=True))
    zu = R["z_under"]
    hw = [cylinder(2.5, zu + G, zu + G + SPACER_H, x, y).cut(cylinder(1.6, zu - 1, zu + 5, x, y)) for x, y in P["collar_nuts"][0]]
    parts.append(Part("M-S02", "floor-spacer", "Head-floor spacer dia 5.0 x 2.95, bore 3.2 (x4 in the floor bosses, on the collar's inserts): the clamp runs through steel",
                      "puck", "CNC_STEEL", "stainless steel SUS304, no finish", shape=compound(hw), density=P["rho"]["SS"], asm_step="C1", asm_with="head", owner="puck",
                      qty=4, level="real", rules=dict(wall=0.9, hole=3.2)))
    zb = zu + H["bosses"][1]
    sw_ = [cylinder(4.0, zb + G, zb + SIL_WASHER, x, y).cut(cylinder(1.6, zb - 1, zb + 2, x, y)) for x, y in P["collar_nuts"][0]]
    parts.append(Part("BP-57", "floor-washers", "4 silicone washers dia 8 (two 0.5 layers, 0.8 squeezed) on the floor bosses", "puck", "CUT", "silicone",
                      shape=compound(sw_), density=P["rho"]["SIL"], asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    zw = zb + SIL_WASHER + G
    tw_ = F.WASHERS[M3_WASHER][2]
    cs = []
    for x, y in P["collar_nuts"][0]:
        cs.append(F.washer_solid(M3_WASHER, x, y, zw))
        cs.append(F.solid(M3_SCREW, x, y, zw + tw_ + G, up=False))
    parts.append(Part("BP-16", "collar-screws", F.title(M3_SCREW, 4) + " with " + F.title(M3_WASHER, 4) + ", from inside the head into the collar's M3 inserts (puck_top BP-70)",
                      "puck", "BOUGHT", F.material(M3_SCREW), shape=compound(cs), fixed_mass=4 * (F.mass(M3_SCREW) + F.mass(M3_WASHER)), asm_step="C1",
                      asm_with="head", owner="puck", bought=True, qty=4))
    ins = [F.insert_solid(M2_INSERT, x, y, z_open=R["post_top_z"], up=False) for x, y in POSTS]
    parts.append(Part("BP-71", "post-inserts", F.title(M2_INSERT, 4) + " in the base's posts, flush with the post tops (z 50.9)", "puck", "BOUGHT",
                      "brass (McMaster-Carr %s)" % M2_INSERT, shape=compound(ins), fixed_mass=4 * F.mass(M2_INSERT), asm_step="C0", asm_dir=(0, 0, -1), asm_with="head",
                      owner="puck", bought=True, qty=4, unconfirmed=["94459A120: OD 3.7 est., pack size UNCONFIRMED (R13)"]))
    z_lug = 51.9 + R["lug_t"]
    ts = [F.solid(M2_SCREW, x, y, z_lug - 0.05, up=False) for x, y in POSTS]
    parts.append(Part("BP-59", "tray-screws", F.title(M2_SCREW, 4) + " through the tray's lugs and the board into the post inserts; heads 0.05 under the lug tops "
                      "(hidden under the cap)", "puck", "BOUGHT", F.material(M2_SCREW), shape=compound(ts), fixed_mass=4 * F.mass(M2_SCREW), asm_step="C4",
                      asm_with="head-board", owner="puck", bought=True, qty=4))
    cover_open = Part("M-G07", "usb-cover-open", "USB-C cover drawn open (hanging on its strap below the port): for the pictures and the plug check only", "puck",
                      "MJF_TPU", "MJF TPU 88A, dyed black", shape=cover_parts("open"), density=1.2, owner="puck", variant="open", order=0)
    one_spacer = cylinder(2.5, 0.0, SPACER_H).cut(cylinder(1.6, -1.0, SPACER_H + 1.0))
    return parts, dict(part_frame={"M-S02:floor-spacer": one_spacer, "M-G07:usb-cover": cover_parts("print"), "M-G08:window-segments": segs[0]},
                       show={"usb-cover-open": cover_open}, variants={"usb-cover-open": cover_open}, bolt_in=build_bolt(R["bolt_travel"]))


if __name__ == "__main__":
    if "--sheet-windows" in sys.argv:                                                     # 10.38 item 2: regenerate R4["fix"]["sheet_windows"] from the live board model
        import boards
        hb = next(p for p in boards.build()[0] if p.name == "head-board")
        for r in sheet_windows_from_board(hb.subs):
            print("            (%r, %.2f, %.2f, %.2f, %.2f, %.2f)," % r)
        sys.exit(0)
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        n = len(p.shape.Solids())
        print("%-7s %-18s valid %s %2d bod. %6.2f g  x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), n, p.mass(), bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
