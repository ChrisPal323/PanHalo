"""PanHalo P1 - lower lid: the cartridge. Cap with chimney M-C01, nozzle ring M-C02 (acetal, the only ring), six pads S4,
filter frame M-C04 with its comb, pleat pack BP-05, frame band G7, carbon plug BP-06 with its wrap G8, basket cord S5.

Source: lid definition 4.5 (cap), 4.6 (rings), 4.7 (frame), 2.2 (S4, S5, G7, G8), 2.3 (BP-05, BP-06), 10 (joint),
11.2 steps 12 to 17; brief 10.9, 10.10 item 2, 10.12 (simplification: no magnets, no pockets, no 1.5 mm ring, no PEEK ring);
P1_r2_lid_numbers.json (ear.*, ring.*, pad.*, frame.*).
Every height is the LOCKED state (ears in the detent), 3.0 mm glass. The cartridge hangs on the nut, so it is turned with the
nut (params nut_rot) and moves down with it on thicker glass (lid_hub_nut.nut_shift). Angles below are the cap's own frame.

CAP M-C01, 6061-T6 from bar dia 155 x 40 (or plate), black anodise Type II, NO bead blasting. Lathe from above and from below;
mill from above (ears' flanks, the engraved lines and LOCK text); mill from below (keys).
  Plug stops: the definition's three bosses (270, 30, 150 deg; 5.5 wide; r 29.6 to the chimney wall; z 5.75 to 8.25) are the
       carbon plug's top seat (plug top z 5.75). Brief 10.12 removes the magnets and their pockets and keeps the plug's seat, so
       the bosses stay, plain. The full magnet ring of correction L-3 is gone with the magnets: the carbon face is the
       definition's 33.65 cm2 again (the ring had cut it to 27.5).
  The acetal ring with its bore sized for 15 C (dia 137.68) is the only nozzle ring (brief 10.10 item 2, 10.12 item 4). A PEEK
  ring from an outside shop is only what a later gas test would need; it is not modelled or ordered.
  RL-3 the comb bars at y +-30 are 124.7 long: they carry the notches of the folds they cross (40, not 46). Since the audit of
       29 Nov (G-14) the notches are plain slots 1.0 wide x 1.0 deep (a dia 1.0 end mill; a sharp V would pinch the 0.45 media,
       and the earlier 0.6 flat needed a 0.6 cutter), the last tooth is 0.8 wide, and the bars are joined to the frame under
       the wall's bottom face over their whole width.
"""
import os
import sys
from math import asin, atan2, cos, degrees, pi, radians, sin, sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import soft  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, rect_profile, rot, sector  # noqa: E402
from lid_lib import arc_slot, stroke, tab_solid  # noqa: E402
from params import GL_CZ, P, glass_under  # noqa: E402

G = P["contact_gap"]
(R0C, Z0C), (R1C, Z1C) = P["cap_cone"]


def floor(r):
    """Slot floor of the cap (the cone through (42, -13.5) and (74, -17.9)) [lid 4.5]."""
    return Z0C + (Z1C - Z0C) * (r - R0C) / (R1C - R0C)


# ============================================================================================ cap M-C01
def cap_profile():
    c0, c1 = P["chim_r"]
    zc0, zc1 = P["chim_z"]
    rd, (rz0, rz1) = P["land_relief"]                     # 0.25 deep from z -20.4 (the flat) up to -17.9: the ring's bead runs in it
    assert abs(P["land_d"] / 2 - 68.8) < 1e-9 and abs(rz0 - P["cap_flat"][0]) < 1e-9
    pr = Profile("cap with chimney M-C01")
    # the chimney's top inner corner is left square in the model: the three plug stops stand flush in it (drawing: break 0.2)
    pts = [((c0, zc0), 0.2), ((c0, zc1), 0.0), ((c1, zc1), 0.2), ((c1, -12.7), 0.5), ((40.0, -12.7), 0.0), ((42.0, -13.5), 0.0),
           ((68.8, floor(68.8)), 0.15), ((68.8, rz1), 0.0), ((68.8 - rd, rz1), 0.0), ((68.8 - rd, rz0), 0.0),      # land, then its relief (turned)
           ((71.2, -20.4), 0.2), ((71.2, -21.4), 0.5), ((75.5, -21.4), 0.3),
           ((75.5, -22.2), 0.3), ((73.0, -22.2), 0.5), ((73.0, -27.0), 0.3), ((70.85, -27.0), 0.2), ((70.85, -21.4), 0.2),
           ((69.2, -21.4), 0.2), ((69.2, -21.0), 0.2), ((67.6, -21.0), 0.2), ((67.6, -18.22), 0.5), ((42.0, -14.7), 0.0),
           ((38.0, -14.5), 0.0), ((c1, zc0), 0.0)]
    for (r, z), f in pts:
        pr.pt(r, z, f)
    return pr


def engrave(tool, depth, r0, r1):
    """Constant-depth engraving of a vertical tool into the slot-floor cone between r0 and r1."""
    shell = poly_profile([(r0, floor(r0) + 0.05), (r1, floor(r1) + 0.05), (r1, floor(r1) - depth), (r0, floor(r0) - depth)], "engrave").revolve()
    return tool.intersect(shell)


def _ear(angle):
    """Ear 2.0 wide x 1.3 high x 1.1 proud [lid 4.5], lower corners R0.3; where its flanks meet the chimney the cutter leaves R0.5."""
    z0, z1 = P["ears"][2]
    e = tab_solid(P["chim_r"][1], P["ears"][3], P["ears"][1] / 2, P["cap_root_R"]["ear"], z0, z1)
    low = [ed for ed in e.Edges() if abs(ed.BoundingBox().zmax - z0) < 1e-6 and abs(ed.BoundingBox().zmin - z0) < 1e-6
           and ed.BoundingBox().xlen > 0.2 and abs(ed.Center().y) > 0.5 and ed.Center().x > P["chim_r"][1] + 0.02]
    try:
        f = e.fillet(P["ear_R"], low)
        e = f if f.isValid() else e
    except Exception:  # noqa  (keep the plain ear if OCC refuses)
        pass
    return rot(e, angle)


def key_z():
    """Keys z range: the definition's -24.2 to -22.2, with the underside raised to the cord groove's top (-24.1): the groove is
    turned right across the key ring, so nothing of a key can stand below it (audit G-16: a 0.1 x 0.7 lip)."""
    z0, z1 = P["cap_keys"][3]
    gw, _, gz = P["cord_groove"]
    return max(z0, gz + gw / 2), z1


def _key(angle):
    w = P["cap_keys"][1]
    z0, z1 = key_z()
    k = tab_solid(P["skirt"][0] / 2, P["cap_keys"][2], w / 2, P["cap_root_R"]["key"], z0, z1)
    k = cq.Workplane(obj=k).edges("|Z and >X").fillet(0.2).val()
    return rot(k, angle)


# single-line letters: cutter centre-lines in (u, v), u along the reading direction, v up, on a cell W wide and H tall.
# Each entry: (points, closed). An arm that starts on a stem starts 0.06 inside it, so that no two cutter paths end on the same point.
def _glyphs(W, H):
    c = 0.28 * W
    return {
        "L": [([(0, H), (0, 0), (0.85 * W, 0)], False)],
        "O": [([(c, 0), (W - c, 0), (W, c), (W, H - c), (W - c, H), (c, H), (0, H - c), (0, c)], True)],
        "C": [([(W, H - c), (W - c, H), (c, H), (0, H - c), (0, c), (c, 0), (W - c, 0), (W, c)], False)],
        "K": [([(0, 0), (0, H)], False), ([(0.06, 0.40 * H), (W, H)], False), ([(0.30 * W, 0.40 * H + 0.30 * 0.60 * H), (W, 0)], False)],
    }


def lock_text_layout():
    """LOCK and its arrow on the cap's slot floor, cap frame. The text starts at the start angle and reads towards +theta
    (counter-clockwise seen from above), letter tops towards the axis: the right way up for someone looking at the near side of
    the ring, and the way the cartridge turns to lock. The arrow follows on the same radius and points the same way.
    Returns the letter paths [(xy points, closed)], the arrow (shaft angles, head outline xy), the radial band, the end angle."""
    txt, H, _, a_start, r_mid = P["cart_lock_text"]
    sw, W, gap = P["cap_engrave"]
    G_ = _glyphs(W, H)
    r_base = r_mid + H / 2.0                               # letter feet on the larger radius, tops towards the axis

    def at(u, v):
        return polar_xy(r_base - v, a_start + degrees(u / r_mid))
    paths = []
    u0 = 0.0
    for ch in txt:
        for line, closed in G_[ch]:
            paths.append(([at(u0 + u, v) for u, v in line], closed))
        u0 += W + sw + gap                                 # stroke edges of neighbouring letters stand `gap` apart
    L, _ = P["lid_marks_arrow"]
    ua, ub = u0 + 0.6, u0 + 0.6 + L
    hl, hw = 2.2, 0.85                                     # head: a small solid triangle (its corners are the cutter's radius)
    head = [at(ub - sw / 2, H / 2.0), at(ub - hl, H / 2.0 + hw), at(ub - hl, H / 2.0 - hw)]
    shaft = (a_start + degrees(ua / r_mid), a_start + degrees((ub - 0.6 * hl) / r_mid))    # the shaft ends inside the head
    return paths, (shaft, head), (r_mid - H / 2.0 - sw / 2, r_mid + H / 2.0 + sw / 2), a_start + degrees(ub / r_mid)


def lock_text_tool():
    paths, (shaft, head), rr, _ = lock_text_layout()
    sw = P["cap_engrave"][0]
    r_mid = P["cart_lock_text"][4]
    sol = [stroke(pts, sw, -24.0, -12.0, closed=closed) for pts, closed in paths]
    sol.append(arc_slot(r_mid, sw / 2, shaft[0], shaft[1], -24.0, -12.0))
    sol.append(stroke(head, sw, -24.0, -12.0, filled=True))
    tool = sol[0]
    for s in sol[1:]:
        tool = tool.fuse(s)
    return tool, rr


def build_cap():
    pr = cap_profile()
    body = pr.revolve()
    adds = [_ear(a) for a in P["ears"][0]] + [_key(a) for a in P["cap_keys"][0]]
    c0 = P["chim_r"][0]
    bz0, bz1 = P["mag_boss"][3]
    # three plug stops (the carbon plug's top seat, z 5.75): the definition's three bosses at 270, 30, 150 deg, 5.5 wide, from
    # r 29.6 to the chimney wall, now plain (no magnet pockets) [lid 4.5; brief 10.12]
    adds += [rot(tab_solid(c0, P["mag_boss"][1], P["mag_boss"][2] / 2, P["cap_root_R"]["stop"], bz0, bz1), a) for a in P["mag_boss"][0]]
    body = fuse_all(body, adds)
    # cord groove: 2.2 wide, bottom dia 143.3, centre z -25.2 (turned; the keys' underside is its top, see _key)
    gw, gd, gz = P["cord_groove"]
    body = body.cut(rect_profile(gd / 2, P["cap_keys"][2] + 0.5, gz - gw / 2, gz + gw / 2).revolve())      # right across the keys, as the lathe cuts it
    # three engraved lines on the slot floor (lock marks) and the LOCK text with an arrow
    ma, md, ml, (mr0, mr1) = P["cap_marks"]
    w = P["cap_engrave"][0]
    marks = [engrave(rot(stroke([(mr0 + w / 2, 0.0), (mr1 - w / 2, 0.0)], w, -24.0, -10.0), a), md, mr0 - 0.5, mr1 + 0.5) for a in ma]
    tool, (tr0, tr1) = lock_text_tool()
    marks.append(engrave(tool, P["cart_lock_text"][2], tr0 - 0.5, tr1 + 0.5))
    body = cut_all(body, marks)
    return body, pr


# ============================================================================================ nozzle rings
def ring_profile(bore_d, bead_d, gap):
    rb, rbe = bore_d / 2, bead_d / 2
    z_crest = -16.54 + (P["nozzle_gap"] - gap)               # M-C02b: crest 0.5 higher
    zb = P["ring_profile"][-1][1]                            # -19.4
    hb, ch = P["ring_bead_h"], P["ring_bead_chamfer"]
    pr = Profile("nozzle ring %.1f" % gap)
    pr.pt(rb, floor(rb)).pt(74.0, -17.9).pt(75.5, z_crest).pt(76.0, z_crest - 0.6, 0.2).pt(75.5, z_crest - 1.2)
    pr.pt(75.5, zb, 0.2).pt(rbe + ch, zb).pt(rbe, zb + ch).pt(rbe, zb + hb).pt(rb, zb + hb)
    return pr, z_crest


def rib_solid(angle, z_crest):
    n, w, a0, (r0, r1) = P["ring_ribs"]
    Ri = P["gl_R"] - P["gl_t"]                               # 169.0: the rib tops lie on this sphere, centred as the glass
    ball = cq.Solid.makeSphere(Ri, V(0, 0, GL_CZ), angleDegrees1=-90, angleDegrees2=90)
    r_crest = P["ring_profile"][2][0]                        # 75.5: the rib's outer end lies on the crest's own radius (audit G-17:
    #                                                          ending 0.05 short of it left a V-groove 0.05 x 0.05 at each rib's foot)
    b = box(r0, r_crest + 1.0, -w / 2, w / 2, -18.6, -13.0).intersect(ball).intersect(cylinder(r_crest, -19.0, -12.0))
    try:
        top = [e for e in b.Edges() if e.Center().z > floor(r1) + 0.3 and abs(abs(e.Center().y) - w / 2) < 1e-3
               and not (e.BoundingBox().xlen < 0.5 and e.Center().x > r_crest - 0.5)]
        b = b.fillet(P["ring_rib_R"], top)
    except Exception:  # noqa  (keep the plain rib)
        pass
    return rot(b, angle)


def build_ring(material, gap=None):
    gap = P["nozzle_gap"] if gap is None else gap
    bore = P["ring_bore"][material]
    pr, z_crest = ring_profile(bore, P["ring_bead_d"][material], gap)
    body = pr.revolve()
    n, w, a0, _ = P["ring_ribs"]
    body = fuse_all(body, [rib_solid(a0 + 360.0 * i / n, z_crest) for i in range(n)])
    return body, pr, z_crest


# ============================================================================================ frame M-C04 and pack
def frame_profile():
    f0, f1 = P["frame_r"]
    z0, z1 = P["frame_z"]
    (fl0, fl1), (fz0, fz1) = P["frame_flange"]
    gw, gd, (gz0, gz1) = P["frame_band_groove"]
    pr = Profile("filter frame M-C04")
    # the wall's inner bottom corner is square in the model: the comb bars pass under the wall there (drawing: break 0.2)
    pr.pt(f0, z0, 0.0).pt(fl1, z0, 0.2).pt(fl1, fz1, 0.2).pt(f1, fz1, 0.5).pt(f1, gz0).pt(f1 - gd, gz0).pt(f1 - gd, gz1)
    pr.pt(f1, gz1).pt(f1, z1).pt(f0, z1, 0.2)
    return pr


def pleat_x():
    n, pitch, _ = P["pleat"]
    r = P["pack_r"]
    bottoms = [-r + pitch / 2 + pitch * k for k in range(n)]
    tops = [-r + pitch * k for k in range(n + 1)]
    return bottoms, tops


def build_frame():
    """Frame with its two comb bars [lid 4.7], the bars built as they are machined (audit G-14):
      lower strip  z -32.0 to -31.0, the bar's full length; it passes UNDER the wall's bottom face (z -31.0) and ends flush with the
                   wall's outside (r 70.1), 0.9 inside the basket's ledge: the bar hangs from the wall over its whole width
      upper strip  z -31.0 to -30.0, only between the last slots (|x| <= xe): beyond it the bar's top is the wall's bottom plane, so
                   the pack's outer folds lie on it and nothing meets the wall's face in a knife edge
      slots        1.0 wide x 1.0 deep (dia 1.0 end mill) at the pack's bottom folds x = -67.5 + 3k that the bar crosses; the tooth
                   after the last slot is 0.8 wide."""
    pr = frame_profile()
    body = pr.revolve()
    bw, (bz0, bz1), by, nn, nd, pitch = P["comb"]
    f0, f1 = P["frame_r"]
    z_wall = P["frame_z"][0]                              # -31.0: wall bottom = pack underside
    sw, tooth = P["comb_slot"]
    bottoms, _ = pleat_x()
    lim = sqrt(f0 ** 2 - (by + bw / 2) ** 2) - sw / 2 - tooth - 0.5      # the last slot and its tooth stay 0.5 clear of the wall
    xs_ = [x for x in bottoms if abs(x) <= lim]
    xe = max(abs(x) for x in xs_) + sw / 2 + tooth
    outer = cylinder(f1, bz0 - 1.0, bz1 + 1.0)
    bars = []
    for y in (-by, by):
        lower = box(-80.0, 80.0, y - bw / 2, y + bw / 2, bz0, z_wall).intersect(outer)
        upper = box(-xe, xe, y - bw / 2, y + bw / 2, z_wall, bz1)
        slots = [box(x - sw / 2, x + sw / 2, y - bw / 2 - 0.5, y + bw / 2 + 0.5, bz1 - nd, bz1 + 0.5) for x in xs_]
        upper = cut_all(upper, slots, sequential=False)
        bars.append(lower.fuse(upper))
    body = fuse_all(body, bars)
    assert body.isValid() and len(body.Solids()) == 1, "frame: the comb bars are not one body with the frame"
    return body, pr, len(xs_)


def build_pack():
    """Pleat pack BP-05 folded from flat media: 46 pleats at 3.0 pitch, 10 deep, media 0.45, as a zigzag sheet in the r 69.0 disc."""
    n, pitch, tm = P["pleat"]
    z0, z1 = P["pack_z"]
    bottoms, tops = pleat_x()
    xs = sorted([(x, z0) for x in bottoms] + [(x, z1) for x in tops])
    h = tm / 2

    def offset_line(p, q, s):
        dx, dz = q[0] - p[0], q[1] - p[1]
        L = sqrt(dx * dx + dz * dz)
        nx, nz = -dz / L * s, dx / L * s
        return (p[0] + nx, p[1] + nz), (q[0] + nx, q[1] + nz)

    def inter(l1, l2):
        (x1, y1), (x2, y2) = l1
        (x3, y3), (x4, y4) = l2
        d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
        return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)

    def side(s):
        lines = [offset_line(xs[i], xs[i + 1], s) for i in range(len(xs) - 1)]
        pts = [lines[0][0]] + [inter(lines[i], lines[i + 1]) for i in range(len(lines) - 1)] + [lines[-1][1]]
        return pts
    up, dn = side(h), side(-h)
    poly = up + dn[::-1]
    sheet = cq.Workplane("XZ").polyline(poly).close().extrude(-160.0).translate((0, -80.0, 0)).val()
    disc = cylinder(P["pack_r"], z0, z1 - G)
    return sheet.intersect(disc)


# ============================================================================================ assembly of the cartridge
def build(Pp=None, shift=0.0):
    rd = P["nut_rot"]

    def place(s):
        s = rot(s, rd)
        return s.translate(V(0, 0, -shift)) if shift else s
    cap, cap_pr = build_cap()
    parts = [Part("M-C01", "cap", "Cartridge cap with chimney: 3 machined ears, 3 plug stops inside the chimney top, "
                  "land dia 137.60 with relief, pad ledge, skirt dia 146.0 with the cord groove, 3 keys, 3 engraved lock lines and LOCK", "lid",
                  "CNC_AL", "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting", shape=place(cap), density=P["rho"]["AL"],
                  profiles=[cap_pr], asm_step="L17", asm_dir=(0, 0, 1), asm_turn=P["cart_turn"], asm_with="cartridge", level="real", owner="lid",
                  rules=dict(wall=0.8, hole=0.0),
                  notes="Chimney dia 70.50 0/-0.05; land dia 137.60 0/-0.05; skirt dia 146.0 0/-0.1; cord groove bottom dia 143.3 +-0.05; "
                        "ledge to the ears' underside +-0.05. Three plug stops 5.5 wide r 29.6-33.75 z 5.75-8.25 at 270/30/150 (the carbon plug's seat; no pockets, brief 10.12).")]
    variants = {}
    rings = {}
    frames = {"M-C01:cap": cap}                            # own frames (definition angles, no modelling gaps) for STEP and drawings
    body, pr, z_crest = build_ring("acetal", None)
    rings["acetal"] = (body, z_crest)
    frames["M-C02:nozzle-ring"] = body
    parts.append(Part("M-C02", "nozzle-ring", "Nozzle ring 2.0 mm, acetal POM-C, bore dia 137.68 (sized for 15 C): the only ring; 12 ribs 1.5 wide on the glass",
                      "lid", "CNC_PLASTIC", "acetal copolymer POM-C (JLCCNC), black", shape=place(body.translate(V(0, 0, -G))), density=P["rho"]["POM"],
                      profiles=[], asm_step="L13", asm_dir=(0, 0, 1), asm_with="ring", level="real", owner="lid", order=1,
                      rules=dict(wall=1.5, hole=0.0),
                      notes="Rib height above the lip crest %.2f +-0.05 on all 12 ribs (inspection report); bore %.2f +0.05/0; bead inside %.2f, 0.3 tall; "
                            "travel when locked 1.2 up, 1.0 down." % (P["nozzle_gap"], P["ring_bore"]["acetal"], P["ring_bead_d"]["acetal"])))
    # pads S4: six 8 mm pieces of the 2 x 3 tube bonded on the ledge, squeezed 1.0 when locked
    n, L, r, a0, sq = P["s4_pads"]
    z_l = P["cap_ledge"][0] + G
    z_t = P["ring_profile"][-1][1] - G - G
    pads = soft.pads(n, L, P["pad_free"], r, z_l, a0, P["pad_free"] - (z_t - z_l))
    parts.append(Part("S4", "ring-pads", "Six nozzle-ring pads S4: 8 mm pieces of the 2 x 3 tube (BP-44) bonded with RTV108 on the cap's ledge, "
                      "squeezed 1.0 when locked", "lid", "CUT", "silicone tube 2 x 3", shape=place(pads), density=P["rho"]["SIL"],
                      fixed_mass=n * 3.14159 / 4 * 5.0 * L * P["rho"]["SIL"] / 1000.0, asm_step="L12", asm_with="cartridge", level="real",
                      owner="lid", bought=True))
    # carbon plug and its wrap
    hr, hz0, hz1 = P["honey"]
    parts.append(Part("BP-06", "carbon-plug", "Carbon plug, first build [brief 10.13 item 2; REVIEW R-4]: two discs dia 67 cut with scissors from a cut-to-fit activated-carbon pad about 10 mm thick, stacked (drawn as dia 66 x 19.5 inside the G8 wrap; the pad squeezes); later upgrade: honeycomb 100 x 100 x 20 cored to dia 66", "lid", "BOUGHT",
                      "activated-carbon honeycomb", shape=place(cylinder(hr, hz0, hz1 - G)), fixed_mass=24.5, asm_step="L12",
                      asm_dir=(0, 0, 1), asm_with="carbon", level="real", owner="lid", bought=True,
                      unconfirmed=["BP-06 pad thickness 'about 10 mm' (two discs make 19 to 21 when stacked, est.; the plug stops and the cord hold it)"]))
    g8t, (g8w, g8l) = P["g8_t"], P["g8"][1:]
    parts.append(Part("G8", "carbon-wrap", "Carbon wrap G8: 0.8 silicone (BP-45) 19 x 210 round the plug, a slip fit; three dabs of DOWSIL 748",
                      "lid", "CUT", "silicone rubber", shape=place(rect_profile(hr + G, hr + G + g8t, hz0 + G, hz0 + g8w - G).revolve()),
                      density=P["rho"]["SIL"], asm_step="L12", asm_with="carbon", level="real", owner="lid", bought=True))
    # frame with its comb, the pack, the band
    frame, fpr, n_notch = build_frame()
    frames["M-C04:filter-frame"] = frame
    parts.append(Part("M-C04", "filter-frame", "Filter frame: wall r 69.2-70.1, flange to r 73.0 (the G10 face), band groove 0.1 deep, two comb bars "
                      "at y +-30 with %d slots each" % n_notch, "lid", "CNC_AL", "aluminium 6061-T6, clear anodise Type II, NO bead blasting",
                      shape=place(frame.translate(V(0, 0, -G))), density=P["rho"]["AL"], profiles=[fpr], asm_step="L14", asm_dir=(0, 0, 1),
                      asm_with="frame", level="real", owner="lid", rules=dict(wall=min(0.8, P["comb_slot"][1]), web=P["comb"][0], gap=P["comb_slot"][0]),
                      notes="Flange underside flat within 0.1. Comb slots %.1f wide x 1.0 deep at the pack's bottom folds (x = -67.5 + 3k), reading RL-3; "
                            "the bars pass under the wall's bottom face and end flush with its outside; beyond the last slot their top is the "
                            "wall's bottom plane." % P["comb_slot"][0]))
    parts.append(Part("BP-05", "pleat-pack", "Pleat pack: flat filter media (first build: the media of a MERV 13 furnace filter with NO wire backing, cut off its old folds and laid flat; later glass-fibre F7-F8) folded on the press M-X02, 46 pleats at 3.0, 10 deep, cut to dia 138 [REVIEW R-4] "
                      "with M-X01, potted into the frame with DOWSIL 748", "lid", "BOUGHT", "glass-fibre filter media 0.45", shape=place(build_pack().translate(V(0, 0, -G))),
                      fixed_mass=21.0, asm_step="L14", asm_with="frame", level="real", owner="lid", bought=True,
                      unconfirmed=["BP-05 media thickness 0.45 and its stiffness for 3.0 mm pleats (R5; est.)"]))
    gw, gd, (gz0, gz1) = P["frame_band_groove"]
    f1 = P["frame_r"][1] - gd
    parts.append(Part("G7", "frame-band", "Frame band G7: 0.8 silicone (BP-45) 4.5 x 440 in two pieces in the frame's groove: a slip fit in the skirt",
                      "lid", "CUT", "silicone rubber", shape=place(rect_profile(f1 + G, f1 + P["g7"][0] - G, gz0 + 0.1, gz1 - 0.1).revolve().translate(V(0, 0, -G))),
                      density=P["rho"]["SIL"], asm_step="L14", asm_with="frame", level="real", owner="lid", bought=True))
    # basket cord in the skirt's groove (the basket's bore is line to line with it)
    gw_, gdia, gz = P["cord_groove"]
    cr = gdia / 2 + P["s5_cord"][0] / 2
    cord = cq.Workplane("XZ").moveTo(cr, gz).circle(P["s5_cord"][0] / 2 - G).revolve(360.0, (0, 0, 0), (0, 1, 0)).val()
    parts.append(Part("S5", "basket-cord", "Basket cord S5: 2.0 silicone cord, red 232 C (BP-46), 456 mm joined in the groove with RTV108", "lid",
                      "CUT", "silicone cord 70 Shore A", shape=place(cord), density=P["rho"]["SIL"], asm_step="L16", asm_with="cartridge",
                      level="real", owner="lid", bought=True))
    return parts, dict(variants=variants, part_frame=frames, ring_crest={k: v[1] for k, v in rings.items()},
                       comb_notches=n_notch, shift=shift)


if __name__ == "__main__":
    parts, D = build()
    for p in parts + list(D["variants"].values()):
        bb = p.shape.BoundingBox()
        print("%-7s %-18s valid %s %7.1f g  z %.2f..%.2f r %.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.zmin, bb.zmax, bb.xmax))
    print({k: v for k, v in D.items() if k != "variants"})
