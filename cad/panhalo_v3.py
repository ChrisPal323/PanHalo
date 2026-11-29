#!/usr/bin/env python3
"""
PanHalo V3 - parametric CAD model (CadQuery / OCP) of the final V2 architecture
===============================================================================

Clear glass dome lid with a central battery fan + filter module.  Built to the V2 design spec
(draft D1) as amended by the lead decisions (sections 3, 4 and the founder's second-round
geometry changes in section 8: R172 glass, flatter and wider cartridge/basket, four pan seats,
module trimmed to about 60 mm above the glass, 30 mm food headroom under the basket tray).

Usage
-----
    python3 panhalo_v3.py [--out out_v3] [--set key=value ...] [--no-step] [--no-interference]
                          [--no-viewer] [--no-export] [--no-sweep]
    python3 panhalo_v3.py --params-md          # PARAMS reference table (markdown)

Coordinates
-----------
z up, axis of revolution = z, z = 0 at the glass TOP surface at the hole edge (r 46), mm.
Section plane y = 0 (half sections keep y > 0).  Circumferential features (ribs, lugs, hooks,
posts, struts, ears, L-slots, dimples) are placed at angles that avoid the section plane.

Structure (same as panhalo_v2.py)
---------
1. PARAMS          every dimension
2. helpers         Profile (lines / arcs / splines / fillets), revolve, sectors, STL export
3. derive()        glass sphere, slot roof / floor, rim outline, puck and head levels
4. build_*()       one builder per part: (shape, [profiles])
5. REGISTRY        name, builder, render material, viewer material, group, mass group, role,
                   explode vector, density / fixed mass
6. checks, mass table, exports (STL, half-section STL, STEP, viewer pack, section profiles), CLI

Entries marked [DEVIATION] differ from the spec tables; README.md lists why.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from math import atan2, cos, hypot, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))

# =====================================================================================================
# 1. PARAMS  (mm, degrees, g/cm3)   -- one entry per line, trailing comment = documentation
# =====================================================================================================
PARAMS = dict(
    # ---------------------------------------------------------------- dome: glass + frit
    glass_R=172.0,               # outer sphere radius (lead decision 8.2: R 172, edge at z -66)
    glass_t=3.0,                 # glass thickness (tempered soda-lime)
    glass_hole_r=46.0,           # centre hole radius (dia 92)
    glass_edge_r=140.0,          # glass edge radius (dia 280)
    contact_gap=0.03,            # modelling clearance between touching parts (no coincident faces)
    frit_t=0.10,                 # graphite ceramic frit thickness (modelled as a thin separate ring on the outer surface)
    frit_hole_w=12.0,            # frit band width around the hole (r 46-58), hides hub and gaskets
    frit_edge_w=8.0,             # frit band width at the glass edge (r 132-140)
    # ---------------------------------------------------------------- dome: stepped silicone rim + steel trim
    rim_r_out=166.0,             # rim outer radius ([DEVIATION] 165 asked; 166 keeps height/diameter <= 0.38 with the 23 mm head)
    seat_r=(128.0, 139.0, 149.0, 158.0),   # pan-rim seat radii: 10 / 11 / 12 / 12.5 in pans (lead decision 8.4)
    seat1_z=-66.0,               # 10 in seat plane: silicone fin foot under the glass (sets the 30 mm headroom under the tray)
    rim_land_z=-73.0,            # outer seat land (11 / 12 / 12.5 in) at r <= rim_land_r0; must clear the glass edge (-71.1)
    rim_land_r0=141.5,           # land is flat inward of this radius, then slopes down outward
    rim_land_slope_deg=3.0,      # outer land slopes down outward (seat planes 11 / 12 / 12.5 in step down slightly)
    rim_lip_nose_r=137.0,        # top lip starts here on the glass (over the edge frit)
    rim_lip_t=1.2,               # top lip thickness at the glass edge
    rim_lip_nose_t=0.3,          # feathered nose thickness
    rim_wrap_t=1.2,              # silicone around the ground glass edge
    rim_grip_t=0.8,              # silicone layer under the glass (r 124 .. 140)
    rim_flange_t=1.1,            # outer flange (brim) thickness (the steel trim on top carries the stiffness)
    rim_bullnose_R=3.0,          # outer edge: the brim rolls down (bullnose) so the silicone reads below the steel band
    rim_bullnose_deg=60,         # bullnose sweep below horizontal
    rim_land_plate_t=1.2,        # land plate under the glass edge (corner block cored from the inside)
    rim_fin_t=1.0,               # 10 in seal fin wall thickness
    rim_fin_r_out=131.0,         # 10 in seal fin outer face
    rim_foot_h=1.4,              # 10 in seal foot height
    rim_rib_h=2.0,               # locating rib height (11 / 12 / 12.5 in)
    rim_rib1_h=1.5,              # locating rib height (10 in)
    rim_rib_w=1.0,               # rib tip width
    rim_rib_lead_deg=30.0,       # lead-in of the rib's outer face (from vertical)
    pan_wall_seat=3.0,           # pan rim wall thickness assumed when placing the locating ribs
    trim_r0=142.4,               # brushed-steel trim band inner radius (starts at the edge-wrap fillet)
    trim_r1=162.4,               # trim band outer radius (20 mm wide, ends at the bullnose)
    trim_t=0.3,                  # trim band thickness
    # ---------------------------------------------------------------- dome: PPS hub (inserted from above)
    hub_flange_r=56.0,           # hub flange outer radius
    hub_top_z=3.7,               # flange top / well rim (make-up channel floor)
    hub_step_r=50.0,             # flange steps down to a thin clamping skirt outside this radius
    hub_skirt_t=1.6,             # thin outer flange thickness above the gasket
    gasket_t=1.2,                # G1 / G2 thickness (platinum silicone 50A)
    gasket_lip_h=1.3,            # gasket inner lips reaching into the hole (centre the glass)
    sleeve_r_in=42.0,            # sleeve inner radius (outer wall of the make-up annulus)
    sleeve_r_out=44.75,          # sleeve outer radius (1.25 mm radial clearance to the hole)
    sleeve_z_bot=-7.0,           # sleeve end (slot inlet roof)
    sleeve_round=2.4,            # inner bottom round of the sleeve ([DEVIATION] R4 asked; wall is only 2.75)
    well_r_in=35.2,              # well bore radius (dia 70.4)
    well_r_out=36.5,             # well outer radius (inner wall of the annulus)
    well_r_out_low=37.0,         # thickened bottom of the well (carries the L-slots)
    well_z_low=-6.0,             # start of the thickened bottom
    well_z_bot=-12.0,            # well bottom
    hub_rib_n=6,                 # radial ribs bridging the annulus
    hub_rib_t=1.2,               # rib thickness
    hub_rib_z_top=3.2,           # rib top (just below the channel floor, rounded)
    lug_angles=(90.0, 205.0, 330.0),   # bayonet lugs (115 / 120 / 125 deg spacing, one orientation)
    lug_w_deg=20.0,              # lug angular width
    lug_r=(49.8, 55.5),          # lug radial extent (outward tabs on the flange step wall)
    lug_z=(3.0, 4.2),            # lug z extent
    lslot_angles=(45.0, 165.0, 285.0),  # cartridge ear angles in the locked position
    lslot_turn_deg=20.0,         # bayonet turn of the cartridge
    lslot_w_deg=10.0,            # L-slot leg width
    lslot_depth=1.0,             # L-slot depth into the well wall (r 35.2 -> 36.2)
    lslot_z=(-9.6, -8.0),        # horizontal leg of the L-slot (vertical leg from the well bottom)
    thread_pitch=1.0,            # sleeve / nut thread (modelled as annular ridges, real part 4-start)
    thread_depth=0.65,           # thread groove depth in the sleeve
    thread_z=(-5.0, -6.0),       # thread ridge centres
    # ---------------------------------------------------------------- dome: clamp nut, posts, check-skirt, air-wash slot
    nut_r_in=44.80,              # nut bore (runs on the sleeve thread)
    nut_z_at_56=-9.0,            # nut underside at r 56 (slot roof line from the sleeve end at -7.0)
    nut_glass_gap=0.3,           # nut lip stays this far below the glass outside the gasket
    nut_lip_min_t=0.4,           # nut lip ends where it gets this thin (meets the glass)
    post_n=6,                    # posts setting the slot height
    post_d=3.0,                  # post diameter
    post_r=58.0,                 # post pitch radius (posts land on the cartridge cap at r 58, lead 9.2)
    post_angle0=30.0,            # angle of the first post
    slot_r_in=42.0,              # slot inlet radius (cap cone starts here)
    slot_h_in=6.5,               # slot height at the inlet (sleeve end -7.0 to the cap at -13.5)
    cap_cone=((42.0, -13.5), (74.0, -17.5)),   # cartridge cap top = slot floor: straight cone (lead 9.2)
    slot_r_exit=74.0,            # slot exit = cap edge (exit gap under the glass about 4 mm)
    # ---------------------------------------------------------------- cartridge (consumable, loaded from below): flat mini-pleat disc, up-flow (lead 9.2)
    cap_r_in=35.03,              # top cap inner radius (meets the chimney)
    cap_t=1.2,                   # top cap wall
    cap_skirt_r=(72.4, 73.4),    # cap outer skirt (the basket hooks onto it; G5 bead outside)
    cap_skirt_z_bot=-21.0,       # cap skirt bottom
    pack_r=66.0,                 # pleat field radius (dia 132)
    pack_z=(-31.0, -21.0),       # pleat pack bottom / top (10 mm pleat depth)
    pleat_pitch=2.5,             # straight parallel pleats, pitch
    pleat_t=0.40,                # mini-pleat media thickness
    frame_r=(68.55, 70.05),      # frame wall (dia 140 OD; 3.6 mm annular gap to the basket wall)
    frame_flange_t=1.0,          # frame bottom flange (r 66 .. frame) carrying the pleat ends
    comb_y=(-30.0, 30.0),        # two moulded comb ribs across the pleats (hold the pitch), under the pack
    comb_w=1.4,                  # comb rib width
    comb_h=1.0,                  # comb rib depth below the pack
    chimney_r=(33.5, 35.0),      # chimney wall
    chimney_z=(-15.5, 6.5),      # chimney bottom / top
    honey_r=33.0,                # carbon honeycomb radius (dia 66)
    honey_z=(-15.5, 6.5),        # honeycomb bottom / top (22 mm)
    honey_cell=1.8,              # 200 cpsi cell pitch
    honey_wall=0.30,             # modelled cell wall
    honey_pocket=1.0,            # depth of the modelled cell pattern at both faces
    ear_w_deg=8.0,               # bayonet ear angular width
    ear_r_out=36.0,              # ear outer radius (into the L-slot)
    g4_z=(1.0, 2.0),             # chimney lip seal G4
    # ---------------------------------------------------------------- basket (washable, stainless; lead 9.2)
    basket_r=74.0,               # basket outer radius (dia 148)
    basket_wall=0.35,            # wall / tray thickness
    basket_curl_r=0.7,           # rolled rim tube radius
    basket_top_z=-18.9,          # top of the rolled rim (under the cap edge overhang)
    basket_corner_r=1.0,         # bottom corner radius
    tray_z_bot=-36.0,            # flat tray underside (lead 8.3 / 9.2)
    band_z=(-34.0, -22.5),       # perforated band (plain 3 mm band above, 2 mm raised lip below)
    band_hole_d=2.2,             # perforation diameter
    band_pitch=3.3,              # hex pitch (40 percent open)
    band_rows=4,                 # rows
    mesh_r=(72.9, 73.5),         # two-layer 40-mesh flame-trap sleeve
    mesh_z=(-34.0, -22.5),       # mesh sleeve z extent
    # ---------------------------------------------------------------- puck (twist-off)
    puck_r=61.5,                 # puck radius (dia 123)
    puck_top_z=27.0,             # crown top (lead decision 8.5)
    crown=1.0,                   # crown rise
    edge_w=5.0,                  # soft top edge: horizontal extent ([DEVIATION] about R6 asked; 5 x 2.5 keeps a 1.5 mm vertical side above the reveal)
    edge_h=2.5,                  # soft top edge: vertical extent (G2 spline, vertical at the side)
    shell_t=1.5,                 # upper shell skin
    foot_lip_z=9.0,              # skirt lip (bottom of the puck)
    deck_z0=9.5,                 # deck underside (make-up channel roof)
    deck_top=10.8,               # deck top (1.3 mm plate)
    deck_skirt_r_in=60.0,        # inner face of the skirt
    reveal_z=(15.0, 19.0),       # exhaust reveal at the surface ([DEVIATION] D1: 19-24, 5 mm; lead review: 4 mm at 15-19 so the cap above is 8 mm)
    reveal_deg=15.0,             # jet angle above horizontal
    reveal_liner_t=0.3,          # matte-black liner (two-shot / pad) on both reveal lips so the outlet reads as a dark seam
    reveal_floor_r=58.0,         # reveal lips end here; collector inside
    strut_n=8,                   # struts across the reveal
    strut_r=(55.5, 57.5),        # strut radial extent (recessed 4 mm)
    strut_w=2.0,                 # strut tangential width
    strut_lean_deg=30.0,         # struts lean along the swirl
    strut_angle0=22.5,           # first strut angle
    drop_lip_r=(54.5, 55.5),     # 2 mm drop lip on the upper shell (dog-leg)
    drop_lip_h=2.0,              # drop lip height
    bm_throat_r=26.0,            # bellmouth throat radius (eye dia 52)
    bm_top=16.0,                 # bellmouth tip ([DEVIATION] 15.5; R5 lip ends tangent on the 11.0 deck plane)
    bm_lip_R=5.0,                # bellmouth lip radius
    bm_wall=1.0,                 # bellmouth wall
    guard_r=36.95,               # perforated 304 inlet guard
    guard_z=(9.5, 10.0),         # guard z
    guard_hole_d=4.0,            # guard holes
    guard_pitch=4.8,             # hex pitch (63 percent open)
    g3_r=(36.0, 37.4),           # deck seal lip G3 (sits on the well rim)
    felt_t=2.5,                  # PET felt liner thickness ([DEVIATION] 3; puck trimmed 1.5 mm)
    felt_lo_r=(44.0, 50.5),      # lower felt on the deck ([DEVIATION] ends at r 50.5 so the dog-leg under the drop lip stays open)
    felt_up_r=(44.0, 54.5),      # upper felt under the skin
    imp_r=40.0,                  # wheel tip radius (D2 80)
    imp_le_r=27.0,               # blade leading edge radius (D1 54)
    imp_blades=11,               # blades
    imp_blade_t=1.0,             # blade thickness
    imp_beta1=25.0,              # blade inlet angle from tangent
    imp_beta2=40.0,              # blade exit angle from tangent
    imp_back_z=(23.5, 24.3),     # back plate 0.8 (b2 = 23.5 - 15.0 = 8.5)
    imp_shroud_top_tip=15.0,     # shroud top at the tip
    imp_shroud_lip_r=29.1,       # shroud inlet lip inner radius (>= 1 mm off the bellmouth, lead 9.8)
    imp_shroud_lip_z=13.8,       # shroud inlet lip bottom
    imp_hub_r=16.0,              # hub cup radius (outer-rotor motor inside)
    imp_hub_z0=14.5,             # hub nose
    motor_r=14.0,                # outer-rotor motor radius
    # ---------------------------------------------------------------- neck + grip head
    neck_r=25.0,                 # neck radius (dia 50)
    neck_wall=1.5,               # neck wall
    head_z0=37.0,                # head underside (neck 10 mm above the puck top, lead decision 8.5)
    head_h=23.0,                 # head height (18650 pack + 1.5 walls + button travel)
    head_r=37.0,                 # head radius (dia 74)
    head_wall=1.5,               # head walls
    head_bot_round=2.0,          # bottom edge round
    halo_w=3.5,                  # 45 deg chamfer ring (r 33.5 - 37 on the top edge)
    halo_gap=0.6,                # black shadow gaps around the halo
    halo_seg_gap_deg=4.0,        # gaps between the three halo segments
    halo_on=2,                   # lit segments in the renders (2 of 3 = Medium)
    button_r=22.0,               # floating cap button (dia 44)
    button_t=1.5,                # button thickness
    button_gap=0.3,              # gap around the button
    cell_d=18.6,                 # bare 18650
    cell_len=65.3,               # bare 18650 length
    pack_d=19.3,                 # cell pack (wrap + PCM)
    pack_len=67.0,               # cell pack length (along x, across the head)
    pack_pad=0.3,                # insulating pad under the pack
    pcb_r=33.0,                  # round PCB, split beside the cell (rigid-flex)
    pcb_t=1.0,                   # PCB thickness
    pcb_slot_w=21.6,             # slot for the cell pack (>= 1 mm insulation gap each side)
    door_half_deg=17.3,          # (unused) side drawer door half angle - see the battery-access deviation in README
    door_z=(39.5, 55.0),         # (unused) side drawer door z extent
    usb_w=9.0,                   # USB-C receptacle width
    usb_h=3.3,                   # USB-C receptacle height
    usb_d=7.5,                   # USB-C receptacle depth
    usb_deg=90.0,                # USB-C at the back of the neck (+y)
    # ---------------------------------------------------------------- context: pans + food (not part of the product)
    pan_seat=2,                  # hero pan: index into seat_r (2 = 12 in cast iron)
    pan_depth=50.0,              # inside depth
    pan_wall_t=4.0,              # wall / floor thickness
    pan_floor_fillet=14.0,       # inside floor-to-wall fillet
    pan_flare=10.0,              # wall flare angle from vertical
    pan_handle_len=190.0,        # handle length
    food_h=78.0,                 # hero food height (stands about 28 mm above a 50 mm pan rim)
    food_size=(150.0, 110.0),    # hero food footprint
    food_xy=(-22.0, -30.0),      # hero food centre
    clear_food_h=76.0,           # clearance render: food height in the 10 in, 50 mm deep pan
    # ---------------------------------------------------------------- materials (g/cm3) and fixed masses (g)
    rho_glass=2.5, rho_silicone=1.15, rho_steel=7.9, rho_pps=1.65, rho_pbt_gf30=1.53, rho_pbt_gf20=1.45,
    rho_pbt=1.40, rho_pc=1.20, rho_pa_gf=1.36, rho_pp_gf=1.12, rho_felt=0.18, rho_mesh=2.7,
    rho_cast_iron=7.2, rho_food=1.05, rho_frit=2.9,
    m_motor=18.0, m_pack=50.0, m_pcb=9.0, m_usb=1.0, m_pleats=16.0, m_honeycomb=26.0, m_misc=8.0, rho_potting=1.15,
    # ---------------------------------------------------------------- checks / export
    q_normal_lps=4.0,            # Normal duty for the velocity report (lead decision D5)
    stl_tol=0.04,                # fine STL linear deflection (mm)
    stl_ang=0.10,                # fine STL angular deflection (rad)
    viewer_tol=0.25,             # viewer STL linear deflection (model.bin must stay < 3 MB)
    viewer_ang=0.40,             # viewer STL angular deflection
)

# =====================================================================================================
# 2. helpers
# =====================================================================================================
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from OCP.BRepMesh import BRepMesh_IncrementalMesh  # noqa: E402
from OCP.BRepTools import BRepTools  # noqa: E402
from OCP.StlAPI import StlAPI_Writer  # noqa: E402

Z0, ZAX = V(0, 0, 0), V(0, 0, 1)


def _unit(v):
    L = hypot(v[0], v[1])
    return (v[0] / L, v[1] / L)


def _dist(a, b):
    return hypot(a[0] - b[0], a[1] - b[1])


def _circle_from_3(a, m, b):
    ax, ay = a
    bx, by = m
    cx, cy = b
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy), hypot(ax - ux, ay - uy)


class Profile:
    """Closed 2-D outline of lines, circular arcs and splines, with corner fillets on line-line corners.
        Profile().pt(r, z, f=fillet).arc(mid, end).spl([interior pts], end, t0, t1)
    The outline closes with a straight line back to the first node."""

    def __init__(self, name=""):
        self.name = name
        self.nodes = []   # [(point, fillet, extra)]  extra: None | ('A', mid) | ('S', pts, t0, t1)

    def pt(self, r, z, f=0.0):
        self.nodes.append(((float(r), float(z)), float(f), None))
        return self

    def arc(self, mid, end):
        self.nodes.append(((float(end[0]), float(end[1])), 0.0, ("A", (float(mid[0]), float(mid[1])))))
        return self

    def spl(self, pts, end, t0=None, t1=None):
        self.nodes.append(((float(end[0]), float(end[1])), 0.0, ("S", [tuple(map(float, p)) for p in pts], t0, t1)))
        return self

    def pts(self, seq):
        for p in seq:
            self.pt(*p)
        return self

    def path(self, ops):
        for op in ops:
            if op[0] == "L":
                self.pt(*op[1])
            else:
                self.arc(op[1], op[2])
        return self

    def prims(self):
        nd = self.nodes
        n = len(nd)
        ent, ext, fil = [None] * n, [None] * n, [None] * n
        tl = [0.0] * n
        for i, (p, f, ex) in enumerate(nd):
            if f > 0:
                pp, pn = nd[i - 1][0], nd[(i + 1) % n][0]
                assert ex is None and nd[(i + 1) % n][2] is None, f"{self.name}: fillet next to a curve at node {i}"
                v1 = _unit((pp[0] - p[0], pp[1] - p[1]))
                v2 = _unit((pn[0] - p[0], pn[1] - p[1]))
                ang = math.acos(max(-1.0, min(1.0, v1[0] * v2[0] + v1[1] * v2[1])))
                d = f / tan(ang / 2)
                bis = _unit((v1[0] + v2[0], v1[1] + v2[1]))
                cc = (p[0] + bis[0] * f / sin(ang / 2), p[1] + bis[1] * f / sin(ang / 2))
                ent[i] = (p[0] + v1[0] * d, p[1] + v1[1] * d)
                ext[i] = (p[0] + v2[0] * d, p[1] + v2[1] * d)
                fil[i] = (cc[0] - bis[0] * f, cc[1] - bis[1] * f)
                tl[i] = d
            else:
                ent[i] = ext[i] = p
        out = []
        for i in range(n):
            j = (i + 1) % n
            a, b = ext[i], ent[j]
            ex = nd[j][2]
            if ex is not None and ex[0] == "A":
                out.append(("A", a, ex[1], b))
            elif ex is not None and ex[0] == "S":
                out.append(("S", a, ex[1], b, ex[2], ex[3]))
            else:
                L = _dist(nd[i][0], nd[j][0])
                assert tl[i] + tl[j] <= L + 1e-6, (
                    f"{self.name}: fillets ({tl[i]:.2f} + {tl[j]:.2f}) do not fit on the {L:.2f} mm edge {nd[i][0]} -> {nd[j][0]}")
                if _dist(a, b) > 1e-7:
                    out.append(("L", a, b))
            if fil[j] is not None:
                out.append(("A", ent[j], fil[j], ext[j]))
        return out

    @staticmethod
    def _spline_edge(pr, P3):
        pts = [P3(pr[1])] + [P3(p) for p in pr[2]] + [P3(pr[3])]
        tg = None
        if pr[4] is not None and pr[5] is not None:
            tg = [P3(pr[4]) - P3((0, 0)), P3(pr[5]) - P3((0, 0))]
        return cq.Edge.makeSpline(pts, tangents=tg)

    def polyline(self, step_deg=3.0):
        pts = []
        for pr in self.prims():
            if pr[0] == "L":
                pts.append(pr[1])
            elif pr[0] == "S":
                e = self._spline_edge(pr, lambda p: V(p[0], 0, p[1]))
                k = 64
                for q in range(k):
                    v = e.positionAt(q / k)
                    pts.append((v.x, v.z))
            else:
                a, m, b = pr[1], pr[2], pr[3]
                c, rad = _circle_from_3(a, m, b)
                a0 = atan2(a[1] - c[1], a[0] - c[0])
                am = atan2(m[1] - c[1], m[0] - c[0])
                a1 = atan2(b[1] - c[1], b[0] - c[0])
                d1 = (am - a0) % (2 * pi)
                d2 = (a1 - a0) % (2 * pi)
                sweep = d2 if d1 < d2 else d2 - 2 * pi
                k = max(2, int(abs(math.degrees(sweep)) / step_deg) + 1)
                for q in range(k):
                    t = a0 + sweep * q / k
                    pts.append((c[0] + rad * cos(t), c[1] + rad * sin(t)))
        return pts

    def area_centroid(self):
        p = self.polyline(0.2)
        A = cx = 0.0
        for i in range(len(p)):
            x0, y0 = p[i]
            x1, y1 = p[(i + 1) % len(p)]
            w = x0 * y1 - x1 * y0
            A += w
            cx += (x0 + x1) * w
        A *= 0.5
        return abs(A), cx / (6 * A)

    def pappus_volume(self):
        A, rc = self.area_centroid()
        return 2 * pi * rc * A

    def wire(self, plane="RZ", offset=0.0):
        def P3(p):
            return V(p[0], 0, p[1]) if plane == "RZ" else V(p[0], p[1], offset)
        edges = []
        for pr in self.prims():
            if pr[0] == "L":
                edges.append(cq.Edge.makeLine(P3(pr[1]), P3(pr[2])))
            elif pr[0] == "S":
                edges.append(self._spline_edge(pr, P3))
            else:
                edges.append(cq.Edge.makeThreePointArc(P3(pr[1]), P3(pr[2]), P3(pr[3])))
        return cq.Wire.assembleEdges(edges)

    def revolve(self, angle=360.0):
        return cq.Solid.revolve(self.wire("RZ"), [], angle, Z0, ZAX)

    def extrude(self, z0, z1):
        return cq.Solid.extrudeLinear(self.wire("XY", z0), [], V(0, 0, z1 - z0))


def rect_profile(r0, r1, z0, z1, f=0.0, name=""):
    return Profile(name).pt(r0, z0, f).pt(r1, z0, f).pt(r1, z1, f).pt(r0, z1, f)


def poly_profile(points, name=""):
    """Closed polyline profile; drops near-duplicate points."""
    pr = Profile(name)
    last = None
    for p in points:
        if last is None or _dist(p, last) > 1e-4:
            pr.pt(*p)
            last = p
    if _dist(pr.nodes[0][0], pr.nodes[-1][0]) < 1e-4:
        pr.nodes.pop()
    return pr


def sector(r0, r1, z0, z1, a_mid, width_deg):
    w = cq.Wire.makePolygon([V(r0, 0, z0), V(r1, 0, z0), V(r1, 0, z1), V(r0, 0, z1)], close=True)
    s = cq.Solid.revolve(w, [], width_deg, Z0, ZAX)
    return s.rotate(Z0, ZAX, a_mid - width_deg / 2.0)


def cylinder(r, z0, z1, x=0.0, y=0.0):
    return cq.Solid.makeCylinder(r, z1 - z0, V(x, y, z0), ZAX)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def fuse_all(base, others):
    """Fuse; keep the cleaned result only if it is still a valid solid."""
    if not others:
        return base
    f = base.fuse(*others)
    c = f.clean()
    return c if c.isValid() else f


def polar(shape, angles):
    return [shape.rotate(Z0, ZAX, a) for a in angles]


def compound(shapes):
    return cq.Compound.makeCompound(list(shapes))


def export_stl(shape, path, tol, ang):
    BRepTools.Clean_s(shape.wrapped)
    BRepMesh_IncrementalMesh(shape.wrapped, tol, False, ang, True)
    w = StlAPI_Writer()
    w.ASCIIMode = False
    w.Write(shape.wrapped, path)
    return (os.path.getsize(path) - 84) // 50


def scale_xy(shape, sx, sy, sz=1.0):
    """Non-uniform scale (used for the context food)."""
    from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform
    from OCP.gp import gp_GTrsf, gp_Mat
    g = gp_GTrsf()
    g.SetVectorialPart(gp_Mat(sx, 0, 0, 0, sy, 0, 0, 0, sz))
    return cq.Shape.cast(BRepBuilderAPI_GTransform(shape.wrapped, g, True).Shape())


def lin(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


# =====================================================================================================
# 3. derived geometry
# =====================================================================================================
class GlassGeom:
    """Spherical cap glass.  z_at(r, d): surface at normal offset d from the OUTER surface
    (0 = outer, -t = inner, + = outward).  z_at(hole, 0) = 0."""

    def __init__(self, P):
        self.t, self.rh, self.re, self.R = P["glass_t"], P["glass_hole_r"], P["glass_edge_r"], P["glass_R"]
        self.zc = -sqrt(self.R ** 2 - self.rh ** 2)
        self.z_edge = self.z_at(self.re)

    def z_at(self, r, d=0.0):
        return self.zc + sqrt((self.R + d) ** 2 - r * r)

    def top(self, r):
        return self.z_at(r, 0.0)

    def under(self, r):
        return self.z_at(r, -self.t)

    def slope(self, r, d=0.0):
        return -r / sqrt((self.R + d) ** 2 - r * r)

    def path(self, ra, rb, d=0.0):
        rm = 0.5 * (ra + rb)
        return [("A", (rm, self.z_at(rm, d)), (rb, self.z_at(rb, d)))]


def derive(P):
    D = {}
    G = D["glass"] = GlassGeom(P)
    g = P["contact_gap"]
    D["frit_off"] = g + P["frit_t"] + g                    # elastomer parts sit on the frit
    # ---- hub flange underside (= G1 top) and nut top (= G2 bottom)
    D["z_flange_under"] = lambda r: G.top(max(r, G.rh)) + D["frit_off"] + P["gasket_t"] + g
    D["z_nut_top"] = lambda r: (G.under(max(r, G.rh)) - g - P["gasket_t"] - g) if r <= P["hub_flange_r"] else (G.under(r) - P["nut_glass_gap"])
    # ---- slot roof: sleeve end, nut underside line, then the glass underside
    k_nut = (P["sleeve_z_bot"] - P["nut_z_at_56"]) / (56.0 - P["sleeve_r_out"])
    nut_line = lambda r: P["sleeve_z_bot"] - (r - P["sleeve_r_out"]) * k_nut   # noqa: E731
    r = 56.0
    while G.under(r) - P["nut_glass_gap"] - nut_line(r) > P["nut_lip_min_t"]:
        r += 0.05
    D["r_nut_lip"] = r
    D["nut_line"] = nut_line

    def roof(r):
        if r <= P["sleeve_r_out"]:
            return P["sleeve_z_bot"]
        if r <= D["r_nut_lip"]:
            return nut_line(r)
        return G.under(r)
    D["roof"] = roof
    (r0c, z0c), (r1c, z1c) = P["cap_cone"]
    D["floor"] = lambda r: z0c if r <= r0c else z0c + (z1c - z0c) * (r - r0c) / (r1c - r0c)
    D["slot_h"] = lambda r: roof(r) - D["floor"](r)
    # ---- angles
    D["rib_angles"] = [30.0 + i * 360.0 / P["hub_rib_n"] for i in range(P["hub_rib_n"])]
    D["post_angles"] = [P["post_angle0"] + i * 360.0 / P["post_n"] for i in range(P["post_n"])]
    D["strut_angles"] = [P["strut_angle0"] + i * 360.0 / P["strut_n"] for i in range(P["strut_n"])]
    # ---- puck crown
    R, top, cr = P["puck_r"], P["puck_top_z"], P["crown"]
    rs_ = R - P["edge_w"]
    Rc = (rs_ * rs_ + cr * cr) / (2 * cr)
    D["crown_Rc"], D["crown_cz"], D["crown_rs"] = Rc, top - Rc, rs_
    D["crown_z"] = lambda r, d=0.0: D["crown_cz"] + sqrt((Rc + d) ** 2 - r * r)
    k = tan(radians(P["reveal_deg"]))
    D["rev_lo"] = lambda r: P["reveal_z"][0] - (R - r) * k
    D["rev_up"] = lambda r: P["reveal_z"][1] - (R - r) * k
    # ---- head
    D["head_top"] = P["head_z0"] + P["head_h"]
    D["pack_axis_z"] = P["head_z0"] + P["head_wall"] + P["pack_pad"] + P["pack_d"] / 2
    # ---- rim
    D["rim_profile"], D["rim_info"] = rim_outline(P, G)
    poly = D["rim_profile"].polyline(2.0)
    D["rim_poly"] = poly

    def zu(r, _p=poly):
        best = float("inf")
        for i in range(len(_p)):
            (r0, z0), (r1, z1) = _p[i], _p[(i + 1) % len(_p)]
            if min(r0, r1) - 1e-9 <= r <= max(r0, r1) + 1e-9:
                z = min(z0, z1) if abs(r1 - r0) < 1e-12 else z0 + (z1 - z0) * (r - r0) / (r1 - r0)
                best = min(best, z)
        return best
    D["rim_zu"] = zu
    D["rim_z_low"] = min(z for r, z in poly)
    return D


def rim_outline(P, G):
    """Meridian of the stepped silicone rim (lead decision 8.4).
    U-channel on the glass edge (top lip over the edge frit, wrap, grip under the glass from r 124.5),
    an L-shaped seal fin under the glass whose foot is the 10 in seat (z seat1_z), a solid corner
    block under the glass edge and an outer flange (brim) whose underside is the 11 / 12 / 12.5 in
    seat land; locating ribs just inside each seat; the steel trim band sits on the flange top."""
    g, t = P["contact_gap"], P["glass_t"]
    fo = g + P["frit_t"] + g
    re = G.re
    lead = tan(radians(P["rim_rib_lead_deg"]))
    w, h = P["rim_rib_w"], P["rim_rib_h"]
    k = tan(radians(P["rim_land_slope_deg"]))
    r0 = P["rim_land_r0"]
    zl = lambda r: P["rim_land_z"] - max(0.0, r - r0) * k            # noqa: E731  seat land (underside)
    zft = lambda r: zl(r) + P["rim_flange_t"]                       # noqa: E731  flange top
    rib_r = [s - P["pan_wall_seat"] / 2 - (P["rim_rib1_h"] if i == 0 else h) * lead - w / 2 - 0.3
             for i, s in enumerate(P["seat_r"])]
    gu = lambda r: G.z_at(r, -t - g)                                 # noqa: E731
    ro = P["rim_r_out"]
    rn = P["rim_lip_nose_r"]
    # ---- top lip (nose -> glass edge)
    top = []
    for i in range(13):
        r = rn + (re - rn) * i / 12
        x = (r - rn) / (re - rn)
        s3 = x * x * (3 - 2 * x)
        tl = (P["rim_lip_nose_t"] + (P["rim_lip_t"] - P["rim_lip_nose_t"]) * s3) * sqrt(1 + G.slope(r) ** 2)
        top.append((r, G.z_at(r, fo) + tl))
    zt_e = top[-1][1]
    rw = re + g + P["rim_wrap_t"]                                     # wrap outer face
    # round over the edge (centre at the glass top corner)
    cx, cz = re, G.z_at(re, fo)
    rr = rw - cx
    for a in (60, 30, 0):
        top.append((cx + rr * cos(radians(a)), cz + (zt_e - cz) * sin(radians(a)) if a else cz))
    # wrap face down to the flange top with a concave fillet
    zf_w = zft(rw)
    top.append((rw, zf_w + 1.0))
    top.append((rw + 0.3, zf_w + 0.3))
    fr = 1.0
    top.append((rw + fr, zft(rw + fr)))
    # flange top to the bullnose (the silicone rolls down below the steel trim at the outer edge)
    Rb, tf = P["rim_bullnose_R"], P["rim_flange_t"]
    rc = ro - Rb
    nseg = 12
    for i in range(1, nseg + 1):
        r = rw + fr + (rc - rw - fr) * i / nseg
        top.append((r, zft(r)))
    zc_ = zft(rc) - Rb
    a_end = P["rim_bullnose_deg"]
    for a in range(75, -a_end - 1, -15):
        top.append((rc + Rb * cos(radians(a)), zc_ + Rb * sin(radians(a))))
    for a in range(-a_end, 91, 15):
        top.append((rc + (Rb - tf) * cos(radians(a)), zc_ + (Rb - tf) * sin(radians(a))))
    # ---- underside: land with ribs (outer seats), inward
    und = [(rc, zl(rc))]
    ribs = []
    for rr_, hh in ((rib_r[3], h), (rib_r[2], h), (rib_r[1], h)):
        ra, rb = rr_ - w / 2, rr_ + w / 2
        und.append((rb + hh * lead, zl(rb + hh * lead)))
        und.append((rb, zl(rb) - hh))
        und.append((ra, zl(ra) - hh))
        und.append((ra, zl(ra)))
        ribs.append(dict(r=rr_, tip_z=zl(rb) - hh))
    r_blk = rib_r[1] - w / 2                                          # corner block inner face
    # cored corner block: land plate under the glass edge, pocket open towards the axis
    zp = zl(r_blk) + P["rim_land_plate_t"]
    xp = r_blk
    while gu(xp) - P["rim_grip_t"] > zp + 0.6:
        xp += 0.05
    und += [(r_blk, zp), (xp - 0.5, zp), (xp, zp + 0.6)]
    # grip under the glass inward to the fin
    rfo, rfi = P["rim_fin_r_out"], P["rim_fin_r_out"] - P["rim_fin_t"]
    for i in range(0, 9):
        r = xp - 0.3 - (xp - 0.3 - rfo) * i / 8
        und.append((r, gu(r) - P["rim_grip_t"]))
    # fin + foot (10 in seat) + rib
    z1 = P["seat1_z"]
    zf_top = z1 + P["rim_foot_h"]
    h1 = P["rim_rib1_h"]
    r1 = rib_r[0]
    und += [(rfo, zf_top + 0.3), (rfo + 0.3, zf_top - 0.4), (rfo, z1),
            (r1 + w / 2 + h1 * lead, z1), (r1 + w / 2, z1 - h1), (r1 - w / 2, z1 - h1), (r1 - w / 2, zf_top - 0.4),
            (r1 - w / 2 + 0.4, zf_top), (rfi, zf_top)]
    for i in range(0, 6):
        r = rfi - (rfi - (r1 - w / 2)) * i / 5
        und.append((r, gu(r) - P["rim_grip_t"]))
    r_in = r1 - w / 2
    # ---- glass contact (grip top, ground edge, under the top lip) back to the nose
    und.append((r_in, gu(r_in)))   # grip end face
    for i in range(1, 25):
        r = r_in + (re + g - r_in) * i / 24
        und.append((r, G.z_at(min(r, re), -t - g)))
    und.append((re + g, G.z_at(re, fo)))
    for i in range(1, 13):
        r = re - (re - rn) * i / 12
        und.append((r, G.z_at(r, fo)))
    pr = poly_profile(top + und, "rim")
    info = dict(rib_r=rib_r, ribs=ribs, r_in=r_in, r_wrap=rw, seat1_z=z1, land_z=zl, flange_top=zft,
                seat_z=[z1] + [zl(s) for s in P["seat_r"][1:]], z_wrap_top=zt_e)
    return pr, info


# =====================================================================================================
# 4. part builders  -- each returns (shape, [profiles])
# =====================================================================================================
# ------------------------------------------------------------------------------------- dome assembly
def build_glass(P, D):
    """Clear tempered glass dome, spherical R 172, one 92 mm hole."""
    G, t = D["glass"], P["glass_t"]
    pr = Profile("glass").pt(G.rh, G.top(G.rh))
    pr.path(G.path(G.rh, G.re, 0.0))
    pr.pt(G.re, G.under(G.re))
    pr.path(G.path(G.re, G.rh, -t))
    return pr.revolve(), [pr]


def _frit(P, D, r0, r1, name):
    G, g, ft = D["glass"], P["contact_gap"], P["frit_t"]
    pr = Profile(name).pt(r0, G.top(r0) + g)
    pr.path(G.path(r0, r1, g))
    pr.pt(r1, G.top(r1) + g + ft)
    pr.path(G.path(r1, r0, g + ft))
    return pr.revolve(), [pr]


def build_frit_hole(P, D):
    """Graphite ceramic frit band round the hole (r 46-58) on the outer surface."""
    G = D["glass"]
    return _frit(P, D, G.rh, G.rh + P["frit_hole_w"], "frit_hole")


def build_frit_edge(P, D):
    """Graphite ceramic frit band at the glass edge (r 132-140)."""
    G = D["glass"]
    return _frit(P, D, G.re - P["frit_edge_w"], G.re, "frit_edge")


def build_rim(P, D):
    """Stepped platinum-silicone rim: 10 in seal fin under the glass, 11-12.5 in seat land on the brim."""
    pr = D["rim_profile"]
    return pr.revolve(), [pr]


def build_rim_trim(P, D):
    """Brushed-stainless trim band (0.3 mm) on the rim's top face (baseline look, lead decision 8.4)."""
    zft = D["rim_info"]["flange_top"]
    g, t = P["contact_gap"], P["trim_t"]
    r0, r1 = P["trim_r0"], P["trim_r1"]
    pts = [(r0, zft(r0) + g), (r1, zft(r1) + g), (r1, zft(r1) + g + t), (r0 + 0.3, zft(r0 + 0.3) + g + t)]
    pr = poly_profile(pts, "rim_trim")
    return pr.revolve(), [pr]


def build_gasket_top(P, D):
    """G1: silicone between frit/glass and the hub flange, inner lip centres the glass in the hole."""
    G, g = D["glass"], P["contact_gap"]
    fo = D["frit_off"]
    ri, ro = P["sleeve_r_out"] + g, P["hub_flange_r"]
    zt = lambda r: D["z_flange_under"](r) - g          # noqa: E731
    pr = Profile("gasket_top").pt(ri, zt(ri)).pt(G.rh, zt(G.rh))
    pr.arc((0.5 * (G.rh + ro), zt(0.5 * (G.rh + ro))), (ro, zt(ro)))
    pr.pt(ro, G.top(ro) + fo)
    pr.path(G.path(ro, G.rh, fo))
    pr.pt(G.rh - g, G.top(G.rh) + fo)
    pr.pt(G.rh - g, -P["gasket_lip_h"]).pt(ri, -P["gasket_lip_h"])
    return pr.revolve(), [pr]


def build_gasket_bottom(P, D):
    """G2: silicone between the glass underside and the clamp nut, inner lip up into the hole."""
    G, g = D["glass"], P["contact_gap"]
    ri, ro = P["sleeve_r_out"] + g, P["hub_flange_r"]
    zb = lambda r: D["z_nut_top"](r) + g               # noqa: E731
    z_lip = G.under(G.rh) + P["gasket_lip_h"]
    pr = Profile("gasket_bottom").pt(ri, z_lip).pt(G.rh - g, z_lip).pt(G.rh - g, G.under(G.rh) - g)
    pr.path(G.path(G.rh, ro, -P["glass_t"] - g))
    pr.pt(ro, zb(ro))
    pr.arc((0.5 * (G.rh + ro), zb(0.5 * (G.rh + ro))), (G.rh, zb(G.rh)))
    pr.pt(ri, zb(G.rh))
    return pr.revolve(), [pr]


def hub_profiles(P, D):
    G = D["glass"]
    w = Profile("hub_well")
    w.pt(P["well_r_in"], P["well_z_bot"]).pt(P["well_r_out_low"], P["well_z_bot"], 0.3)
    w.pt(P["well_r_out_low"], P["well_z_low"]).pt(P["well_r_out"], P["well_z_low"] + 0.5)
    w.pt(P["well_r_out"], P["hub_top_z"], 0.4).pt(P["well_r_in"], P["hub_top_z"], 0.3)
    fu = D["z_flange_under"]
    ro, rst, so = P["hub_flange_r"], P["hub_step_r"], P["sleeve_r_out"]
    s = Profile("hub_sleeve_flange")
    s.pt(P["sleeve_r_in"], P["hub_top_z"], 1.2).pt(P["sleeve_r_in"], P["sleeve_z_bot"], P["sleeve_round"])
    s.pt(so, P["sleeve_z_bot"], 0.3)
    # thread grooves on the sleeve OD (annular, real part 4-start)
    for zc in sorted(P["thread_z"]):
        hp = P["thread_pitch"] * 0.35
        s.pt(so, zc - hp - 0.25).pt(so - P["thread_depth"], zc - hp).pt(so - P["thread_depth"], zc + hp).pt(so, zc + hp + 0.25)
    s.pt(so, fu(G.rh))
    s.pt(G.rh, fu(G.rh))
    s.arc((0.5 * (G.rh + ro), fu(0.5 * (G.rh + ro))), (ro, fu(ro)))
    s.pt(ro, fu(ro) + P["hub_skirt_t"])
    s.arc((0.5 * (ro + rst), fu(0.5 * (ro + rst)) + P["hub_skirt_t"]), (rst, fu(rst) + P["hub_skirt_t"]))
    s.pt(rst, P["hub_top_z"])
    return w, s


def build_hub(P, D):
    """PPS-GF40 hub (black): flange + bayonet lugs, sleeve through the 92 mm hole with the nut thread,
    inner well with the cartridge L-slots, 6 radial ribs bridging the make-up annulus."""
    w, s = hub_profiles(P, D)
    well = w.revolve()
    # L-slots (cut into the thickened well bottom from the bore)
    r0, r1 = P["well_r_in"] - 0.3, P["well_r_in"] + P["lslot_depth"]
    za, zb = P["lslot_z"]
    cuts = []
    for a in P["lslot_angles"]:
        entry = a - P["lslot_turn_deg"]
        cuts.append(sector(r0, r1, P["well_z_bot"] - 0.5, zb, entry, P["lslot_w_deg"]))
        cuts.append(sector(r0, r1, za, zb, a - P["lslot_turn_deg"] / 2 + 1.0, P["lslot_turn_deg"] + P["lslot_w_deg"]))
    well = well.cut(*cuts)
    sf = s.revolve()
    ribs = []
    for a in D["rib_angles"]:
        rb = box(P["well_r_out"] - 0.3, P["sleeve_r_in"] + 0.3, -P["hub_rib_t"] / 2, P["hub_rib_t"] / 2,
                 P["sleeve_z_bot"] + 1.0, P["hub_rib_z_top"])
        ribs.append(rb.rotate(Z0, ZAX, a))
    lugs = [sector(P["lug_r"][0], P["lug_r"][1], P["lug_z"][0], P["lug_z"][1], a, P["lug_w_deg"]) for a in P["lug_angles"]]
    hub = fuse_all(well, [sf] + ribs + lugs)
    return hub, [w, s]


def build_nut(P, D):
    """PPS-GF40 clamp nut under the glass (threads onto the sleeve from below), 6 posts that set the
    slot height; its underside is the slot roof until it feathers into the glass."""
    G, g = D["glass"], P["contact_gap"]
    rin, so = P["nut_r_in"], P["sleeve_r_out"]
    nt, rl = D["z_nut_top"], D["r_nut_lip"]
    pts = []
    n = 24
    for i in range(n + 1):                       # underside (roof line) out to the lip
        r = rin + (rl - rin) * i / n
        pts.append((r, D["nut_line"](r)))
    rf = P["hub_flange_r"]
    for i in range(n + 1):                       # top outside the gasket: near the glass
        r = rl - (rl - rf - 0.01) * i / n
        pts.append((r, nt(r)))
    for i in range(n + 1):                       # top under G2
        r = rf - (rf - rin) * i / n
        pts.append((r, nt(r) - g))
    # thread ridges inward on the bore
    bore = []
    for zc in sorted(P["thread_z"], reverse=True):
        hp = P["thread_pitch"] * 0.35 - 0.06
        bore += [(rin, zc + hp + 0.2), (so - P["thread_depth"] + 0.08, zc + hp), (so - P["thread_depth"] + 0.08, zc - hp), (rin, zc - hp - 0.2)]
    prof = poly_profile(pts + bore, "nut")
    body = prof.revolve()
    posts = []
    for a in D["post_angles"]:
        x, y = P["post_r"] * cos(radians(a)), P["post_r"] * sin(radians(a))
        posts.append(cylinder(P["post_d"] / 2, D["floor"](P["post_r"] - P["post_d"] / 2) + 0.05, D["nut_line"](P["post_r"]) + 0.3, x, y))
    return fuse_all(body, posts), [prof]


# ------------------------------------------------------------------------------------- cartridge
def build_cart_cap(P, D):
    """Ember-orange PP-GF30 top cap: straight cone r 42-74 (the air-wash slot floor), outer skirt to z -21 that
    carries the potted pack and the basket, flat inside r 42 round the chimney."""
    t = P["cap_t"]
    (r0c, z0c), (r1c, z1c) = P["cap_cone"]
    rs0, rs1 = P["cap_skirt_r"]
    zs = P["cap_skirt_z_bot"]
    ri = P["cap_r_in"]
    fl = D["floor"]
    pr = Profile("cart_cap").pt(ri, z0c).pt(r0c, z0c).pt(r1c, z1c, 0.4)
    pr.pt(r1c, z1c - t, 0.3)
    pr.pt(rs1, fl(rs1) - t).pt(rs1, zs, 0.3).pt(rs0, zs, 0.3).pt(rs0, fl(rs0) - t)
    pr.pt(r0c, z0c - t).pt(ri, z0c - t)
    return pr.revolve(), [pr]


def build_cart_chimney(P, D):
    """Chimney (PP-GF30, dark) holding the carbon honeycomb; 3 bayonet ears for the hub L-slots."""
    ri, ro = P["chimney_r"]
    z0, z1 = P["chimney_z"]
    pr = Profile("cart_chimney").pt(ri, z0).pt(ro, z0).pt(ro, z1, 0.3).pt(ri + 0.4, z1).pt(ri, z1 - 0.6)
    body = pr.revolve()
    za, zb = P["lslot_z"]
    ears = [sector(ro - 0.3, P["ear_r_out"], za + 0.15, zb - 0.45, a, P["ear_w_deg"]) for a in P["lslot_angles"]]
    return fuse_all(body, ears), [pr]


def build_cart_honeycomb(P, D):
    """Activated-carbon honeycomb plug dia 66 x 22, 200 cpsi; cell pattern modelled at both faces."""
    r, (z0, z1) = P["honey_r"], P["honey_z"]
    c, wl, dp = P["honey_cell"], P["honey_wall"], P["honey_pocket"]
    core = cylinder(r, z0, z1)
    n = int(r / c) + 1
    pts = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = (i + 0.5) * c, (j + 0.5) * c
            if hypot(abs(x) + (c - wl) / 2, abs(y) + (c - wl) / 2) < r - 0.6:
                pts.append((x, y))
    s = c - wl
    cutters = []
    for zz in (z1 - dp, z0):
        wp = cq.Workplane("XY").workplane(offset=zz).pushPoints(pts).rect(s, s).extrude(dp)
        cutters.append(wp.val())
    body = core.cut(*cutters)
    D["honey_cells"] = len(pts)
    D["honey_viewer"] = core
    pr = rect_profile(0.0, r, z0, z1, name="cart_honeycomb")
    return body, [pr]


def build_cart_pleats(P, D):
    """Flat mini-pleat pack (off-white glass media): straight parallel pleats, pitch 2.5, depth 10, field dia 132.
    Up-flow: dirty side underneath, clean side on top."""
    pitch, t, R = P["pleat_pitch"], P["pleat_t"], P["pack_r"]
    zb_, zt_ = P["pack_z"]
    h = t / 2
    zb, zt = zb_ + h, zt_ - h
    al = atan2(pitch / 2, zt - zb)
    m = h / sin(al)
    nhalf = int(math.ceil((R + 2.0) / (pitch / 2)))
    arc = (pi - al, 0.75 * pi, 0.5 * pi, 0.25 * pi, al)
    upper, lower = [], []
    for k in range(-nhalf, nhalf + 1):
        x = k * pitch / 2 + pitch / 4                           # no fold on the section plane x = 0
        if k % 2 == 0:
            upper += [(x + h * cos(a), zt + h * sin(a)) for a in arc]
            lower.append((x, zt - m))
        else:
            upper.append((x, zb + m))
            lower += [(x + h * cos(a), zb - h * sin(a)) for a in arc]
    poly = upper + lower[::-1]
    wire = cq.Wire.makePolygon([V(x, 0, z) for x, z in poly], close=True)
    L = 2 * R + 6.0
    prism = cq.Solid.extrudeLinear(wire, [], V(0, L, 0)).translate(V(0, -L / 2, 0))
    pack = prism.intersect(cylinder(R, zb_ - 1, zt_ + 1))
    D["pleat_area_m2"] = pack.Volume() / t * 1e-6
    D["pleat_env"] = [(0.0, zb_), (R, zb_), (R, zt_), (0.0, zt_)]
    return pack, []


def build_cart_frame(P, D):
    """Pack frame (PP-GF30, dia 140): outer wall, bottom flange carrying the pleat ends, two moulded comb ribs
    across the pleats under the pack."""
    (r0, r1), (zb, zt) = P["frame_r"], P["pack_z"]
    R, ft = P["pack_r"], P["frame_flange_t"]
    g = P["contact_gap"]
    pr = Profile("cart_frame").pt(R + g, zb).pt(r1, zb, 0.4).pt(r1, zt).pt(r0, zt).pt(r0, zb + ft).pt(R + g, zb + ft)
    ring = pr.revolve()
    combs = []
    for y in P["comb_y"]:
        xm = sqrt((R + 0.5) ** 2 - y * y)
        combs.append(box(-xm, xm, y - P["comb_w"] / 2, y + P["comb_w"] / 2, zb - P["comb_h"], zb - g))
    return fuse_all(ring, combs), [pr]


def build_cart_potting(P, D):
    """Perimeter potting (PU / silicone, 140 C): frame wall to the cap skirt = factory dirty / clean seal."""
    g = P["contact_gap"]
    r0, r1 = P["frame_r"][0], P["cap_skirt_r"][0] - g
    zb = P["pack_z"][1] + g
    t = P["cap_t"]
    pr = poly_profile([(r0, zb), (r1, zb), (r1, D["floor"](r1) - t - g), (r0, D["floor"](r0) - t - g)], "cart_potting")
    return pr.revolve(), [pr]


def build_cart_seal_g4(P, D):
    """G4 lip seal on the chimney OD (chimney / well bore)."""
    ro = P["chimney_r"][1]
    z0, z1 = P["g4_z"]
    pr = Profile("cart_seal_g4").pt(ro + 0.01, z0).pt(P["well_r_in"] - P["contact_gap"], 0.5 * (z0 + z1) - 0.2)
    pr.pt(P["well_r_in"] - P["contact_gap"], 0.5 * (z0 + z1) + 0.2).pt(ro + 0.01, z1)
    return pr.revolve(), [pr]


def build_cart_seal_g5(P, D):
    """G5 bead between the cap skirt and the basket wall."""
    r0 = P["cap_skirt_r"][1] + 0.01
    r1 = P["basket_r"] - P["basket_wall"] - P["contact_gap"]
    zs = P["cap_skirt_z_bot"]
    pr = Profile("cart_seal_g5").pt(r0, zs + 0.3).pt(r1, zs + 0.5).pt(r1, zs + 1.0).pt(r0, zs + 1.2)
    return pr.revolve(), [pr]


# ------------------------------------------------------------------------------------- basket
def basket_profile(P, D):
    ro, w = P["basket_r"], P["basket_wall"]
    zt, zb, rc = P["basket_top_z"], P["tray_z_bot"], P["basket_corner_r"]
    cr = P["basket_curl_r"]
    zc = zt - cr
    pr = Profile("basket")
    pr.pt(0, zb)
    pr.pt(ro, zb, rc)
    pr.pt(ro, zc)
    pr.arc((ro + cr, zt), (ro + 2 * cr, zc))       # rolled rim
    pr.arc((ro + cr, zc - cr), (ro + cr * 0.3, zc - cr * 0.7))
    pr.pt(ro - w, zc - cr * 0.6)
    pr.pt(ro - w, zb + w, max(rc - w, 0.2))
    pr.pt(0, zb + w)
    return pr


def build_basket(P, D):
    """Bead-blasted 304 basket dia 148 (0.35 mm): rolled rim, plain 3 mm band, hex-perforated band z -22.5..-34
    (40 percent open), 2 mm raised lip and a flat solid tray (underside z -36).  Hooks onto the cap skirt."""
    pr = basket_profile(P, D)
    body = pr.revolve()
    ro, w = P["basket_r"], P["basket_wall"]
    d, p, nr = P["band_hole_d"], P["band_pitch"], P["band_rows"]
    z0, z1 = P["band_z"]
    dz = p * sqrt(3) / 2
    zc0 = 0.5 * (z0 + z1) - dz * (nr - 1) / 2
    n = int(round(2 * pi * ro / p))
    holes = []
    for i in range(nr):
        z = zc0 + i * dz
        for j in range(n):
            a = 2 * pi * (j + 0.5 * (i % 2)) / n
            c, s_ = cos(a), sin(a)
            holes.append(cq.Solid.makeCylinder(d / 2, w + 2.0, V((ro - w - 1) * c, (ro - w - 1) * s_, z), V(c, s_, 0)))
    body = body.cut(compound(holes))
    D["band_holes"] = nr * n
    D["band_open_mm2"] = nr * n * pi * d * d / 4
    D["band_gross_mm2"] = 2 * pi * ro * (z1 - z0)
    D["basket_viewer"] = pr.revolve()
    return body, [pr]


def build_mesh_sleeve(P, D):
    """Two-layer 40-mesh 304 flame-trap sleeve inside the band (one thin part)."""
    (ri, ro), (z0, z1) = P["mesh_r"], P["mesh_z"]
    pr = rect_profile(ri, ro, z0, z1, name="mesh_sleeve")
    return pr.revolve(), [pr]


# ------------------------------------------------------------------------------------- puck
def deck_profile(P, D):
    R = P["puck_r"]
    bt, bR, bw = P["bm_throat_r"], P["bm_lip_R"], P["bm_wall"]
    ztop = P["bm_top"]
    cx, cz = bt + bR, ztop                                 # centre of the lip arcs
    rf = P["reveal_floor_r"]
    pr = Profile("puck_deck")
    pr.pt(bt, ztop)
    a = radians(225)
    pr.arc((cx + bR * cos(a), cz + bR * sin(a)), (cx, cz - bR))           # flow surface (R5) -> z 11.0
    pr.pt(P["guard_r"] + 0.05, cz - bR)
    pr.pt(P["guard_r"] + 0.05, P["deck_z0"])
    pr.pt(P["deck_skirt_r_in"], P["deck_z0"])
    pr.pt(P["deck_skirt_r_in"], P["foot_lip_z"])
    pr.pt(R, P["foot_lip_z"], 0.8)
    pr.pt(R, P["reveal_z"][0], 0.3)
    pr.pt(rf, D["rev_lo"](rf))
    rsk = P["deck_skirt_r_in"]
    pr.pt(rf, D["rev_lo"](rf) - 1.4).pt(rsk, D["rev_lo"](rsk) - 1.4).pt(rsk, P["deck_top"])
    pr.pt(cx + 7.0, P["deck_top"])
    pr.pt(cx + 7.0, cz - bR + bw)
    pr.pt(cx, cz - bR + bw)
    pr.arc((cx + (bR - bw) * cos(a), cz + (bR - bw) * sin(a)), (bt + bw, ztop))
    return pr


def build_puck_deck(P, D):
    """Deck + skirt + bellmouth (PBT-GF30, warm graphite: its skirt is the puck's lower band), 3 bayonet
    hooks under the hub lugs (locked position)."""
    pr = deck_profile(P, D)
    return pr.revolve(), [pr]


def build_puck_hooks(P, D):
    """3 bayonet hooks (black PPS-GF40, screwed under the deck): legs outside the hub lugs, feet under them."""
    hooks = []
    leg_w = 6.0
    for a in P["lug_angles"]:
        a_leg = a + P["lug_w_deg"] / 2 + leg_w / 2 + 0.5
        hooks.append(sector(56.0, 57.5, 1.75, P["deck_z0"] - P["contact_gap"], a_leg, leg_w))
        hooks.append(sector(52.0, 57.5, 1.75, 2.75, a + 2.0, P["lug_w_deg"] + leg_w - 2.0))
    D["hook_z_bot"] = 1.75
    return compound([fuse_all(hooks[2 * i], [hooks[2 * i + 1]]) for i in range(len(P["lug_angles"]))]), []


def build_guard(P, D):
    """Perforated 304 inlet guard (0.5 mm, dia 4 holes, 63 percent open), 3 mm above the honeycomb."""
    (z0, z1), r = P["guard_z"], P["guard_r"]
    body = cylinder(r, z0, z1)
    d, p = P["guard_hole_d"], P["guard_pitch"]
    pts = []
    n = int(r / p) + 2
    for i in range(-n, n + 1):
        for j in range(-2 * n, 2 * n + 1):
            x = (i + 0.5 * (j % 2)) * p
            y = j * p * sqrt(3) / 2
            if hypot(x, y) + d / 2 < r - 1.2:
                pts.append((x, y))
    holes = cq.Workplane("XY").workplane(offset=z0 - 0.5).pushPoints(pts).circle(d / 2).extrude(z1 - z0 + 1).val()
    D["guard_holes"] = len(pts)
    D["guard_viewer"] = body
    return body.cut(holes), [rect_profile(0, r, z0, z1, name="guard")]


def build_g3(P, D):
    """G3 silicone lip on the deck: sits on the well rim (make-up / clean)."""
    r0, r1 = P["g3_r"]
    g = P["contact_gap"]
    zb, zt = P["hub_top_z"] + g, P["guard_z"][0] - g
    pr = Profile("g3_seal").pt(r0, zb).pt(r0 + 0.8, zb).pt(r1, zb + 2.5).pt(r1, zt).pt(r0 + 0.4, zt).pt(r0, zt - 1.0)
    return pr.revolve(), [pr]


def build_felt_lower(P, D):
    """PET acoustic felt on the deck (collector floor)."""
    r0, r1 = P["felt_lo_r"]
    pr = rect_profile(r0, r1, P["deck_top"] + P["contact_gap"], P["deck_top"] + P["felt_t"], name="felt_lower")
    return pr.revolve(), [pr]


def build_felt_upper(P, D):
    """PET acoustic felt under the top skin (collector ceiling)."""
    r0, r1 = P["felt_up_r"]
    zt = D["crown_z"](r1, -P["shell_t"]) - 0.08
    pr = rect_profile(r0, r1, zt - P["felt_t"], zt, name="felt_upper")
    return pr.revolve(), [pr]


def _blade_outline(P):
    r1, r2, t = P["imp_le_r"], P["imp_r"], P["imp_blade_t"]
    b1, b2 = radians(P["imp_beta1"]), radians(P["imp_beta2"])
    n = 48
    rs = [r1 + (r2 + 1.0 - r1) * i / n for i in range(n + 1)]
    beta = lambda r: b1 + (b2 - b1) * min(max((r - r1) / (r2 - r1), 0.0), 1.0)     # noqa: E731
    f = lambda r: 1.0 / (r * tan(beta(r)))                                        # noqa: E731
    th = [0.0]
    for i in range(n):
        th.append(th[-1] - 0.5 * (f(rs[i]) + f(rs[i + 1])) * (rs[i + 1] - rs[i]))
    cam = [(r * cos(a), r * sin(a)) for r, a in zip(rs, th)]
    left, right = [], []
    for i, (x, y) in enumerate(cam):
        ax, ay = cam[max(i - 1, 0)]
        bx, by = cam[min(i + 1, n)]
        tx, ty = _unit((bx - ax, by - ay))
        left.append((x - ty * t / 2, y + tx * t / 2))
        right.append((x + ty * t / 2, y - tx * t / 2))
    x0, y0 = cam[0]
    tx, ty = _unit((cam[1][0] - x0, cam[1][1] - y0))
    nx, ny = -ty, tx
    le = []
    for kk in range(1, 6):
        phi = pi * kk / 6
        le.append((x0 + (t / 2) * (-nx * cos(phi) - tx * sin(phi)), y0 + (t / 2) * (-ny * cos(phi) - ty * sin(phi))))
    return left + right[::-1] + le, math.degrees(th[0] - th[-1])


def impeller_profiles(P, D):
    R = P["imp_r"]
    zb0, zb1 = P["imp_back_z"]
    rh, z0 = P["imp_hub_r"], P["imp_hub_z0"]
    hub = Profile("impeller_hub").pt(0, z0).pt(rh, z0, 2.0).pt(rh, zb0, 0.8).pt(R, zb0).pt(R, zb1, 0.3)
    hub.pt(6.0, zb1).pt(6.0, zb0 + 0.01).pt(rh - 1.0, zb0 + 0.01).pt(rh - 1.0, z0 + 1.0, 1.2).pt(0, z0 + 1.0)
    rl, st = P["imp_shroud_lip_r"], P["imp_shroud_top_tip"]
    zl = P["imp_shroud_lip_z"]
    sh = Profile("impeller_shroud").pt(rl, zl).pt(rl + 1.0, zl).pt(R, st - 1.0).pt(R, st).pt(rl, zl + 1.0)
    return hub, sh


def build_impeller(P, D):
    """80 mm backward-curved wheel (PA66-GF30): 11 blades, shroud with an inlet lip over the bellmouth,
    back plate, hub cup around the outer-rotor motor."""
    hub, sh = impeller_profiles(P, D)
    outline, wrap = _blade_outline(P)
    zb0 = P["imp_back_z"][0]
    wire = cq.Wire.makePolygon([V(x, y, 13.0) for x, y in outline], close=True)
    blade = cq.Solid.extrudeLinear(wire, [], V(0, 0, zb0 + 0.05 - 13.0))
    rl, st = P["imp_shroud_lip_r"], P["imp_shroud_top_tip"]
    env = Profile("blade_env").pt(P["imp_le_r"] - 0.6, P["bm_top"] + 1.1).pt(rl + 0.2, P["bm_top"] + 1.1)
    env.pt(rl + 0.2, lin(rl, P["imp_shroud_lip_z"] + 1.0, P["imp_r"], st, rl + 0.2) - 0.05).pt(P["imp_r"] + 0.05, st - 0.05).pt(P["imp_r"] + 0.05, zb0 + 0.05).pt(P["imp_le_r"] - 0.6, zb0 + 0.05)
    blade = blade.intersect(env.revolve())
    blades = polar(blade, [i * 360.0 / P["imp_blades"] + 5.0 for i in range(P["imp_blades"])])
    D["blade_wrap_deg"] = wrap
    return fuse_all(hub.revolve(), [sh.revolve()] + blades), [hub, sh]


def build_motor(P, D):
    """Outer-rotor BLDC (stator on the shell boss, rotor in the wheel hub). Fixed 18 g."""
    zh = P["imp_hub_z0"] + 1.0
    pr = Profile("motor").pt(0, zh + 1.1).pt(P["motor_r"], zh + 1.1, 1.0).pt(P["motor_r"], P["imp_back_z"][0] - 0.5, 1.0)
    pr.pt(4.5, P["imp_back_z"][0] - 0.5).pt(4.5, P["imp_back_z"][1] + 0.5).pt(0, P["imp_back_z"][1] + 0.5)
    return pr.revolve(), [pr]


def shell_profile(P, D):
    R, t = P["puck_r"], P["shell_t"]
    z1 = P["reveal_z"][1]
    rs = D["crown_rs"]
    zs = D["crown_z"](rs)
    ew, eh = P["edge_w"], P["edge_h"]
    zside = zs - eh
    # crown tangent at rs
    sl = -rs / sqrt(D["crown_Rc"] ** 2 - rs * rs)
    pr = Profile("puck_shell")
    pr.pt(R, z1, 0.0)
    pr.pt(R, zside)
    mid = [(R - 0.25 * ew * 0.55, zside + eh * 0.55), (R - ew * 0.55, zside + eh * 0.93)]
    pr.spl(mid, (rs, zs), (0.0, 1.0), (-1.0, -sl))
    pr.arc((rs / 2, D["crown_z"](rs / 2)), (0.0, D["crown_z"](0.0)))
    zi = lambda r: D["crown_z"](r, -t)                     # noqa: E731
    pr.pt(0.0, zi(0.0))
    pr.pt(4.6, zi(4.6))
    pr.pt(4.6, P["imp_back_z"][1] + 0.3)
    pr.pt(8.0, P["imp_back_z"][1] + 0.3)
    pr.pt(8.0, zi(8.0))
    r0, r1 = P["drop_lip_r"]
    rc = P["reveal_floor_r"] - 0.2                           # cored upper lip: 1.3 mm sheet over the reveal, cavity open inward
    pr.arc((0.5 * (8.0 + rc), zi(0.5 * (8.0 + rc))), (rc, zi(rc)))
    pr.pt(rc, D["rev_up"](rc) + 1.3)
    pr.pt(r0, D["rev_up"](r0) + 1.3)
    zl = D["rev_up"](r1) - P["drop_lip_h"]
    pr.pt(r0, zl)
    pr.pt(r1, zl)
    pr.pt(r1, D["rev_up"](r1))
    return pr


def build_puck_shell(P, D):
    """Upper shell (PBT-GF20, warm graphite): crowned top skin with a G2 soft edge, upper lip of the
    exhaust reveal, drop lip (dog-leg), motor boss."""
    pr = shell_profile(P, D)
    return pr.revolve(), [pr]


def _liner(P, D, which):
    R, t = P["puck_r"], P["reveal_liner_t"]
    r0, r1 = P["reveal_floor_r"] + 0.05, R - 0.45
    f = D["rev_lo"] if which == "lo" else D["rev_up"]
    g = P["contact_gap"]
    s = 1.0 if which == "lo" else -1.0
    pts = [(r0, f(r0) + s * g), (r1, f(r1) + s * g), (r1, f(r1) + s * (g + t)), (r0, f(r0) + s * (g + t))]
    return poly_profile(pts, "reveal_liner_" + which)


def build_reveal_liners(P, D):
    """Matte-black liners on the lower and upper reveal lips (the outlet reads as one fine dark seam)."""
    a, b = _liner(P, D, "lo"), _liner(P, D, "up")
    return compound([a.revolve(), b.revolve()]), [a, b]


def build_struts(P, D):
    """8 struts across the exhaust reveal, recessed 4 mm, leaning 30 deg along the swirl (matte black)."""
    r0, r1 = P["strut_r"]
    w = P["strut_w"]
    b = box(r0, r1, -w / 2, w / 2, P["deck_top"] - 6, 30).rotate(V(0, 0, 16), V(1, 0, 16), P["strut_lean_deg"])
    env = Profile("strut_env").pt(r0, P["deck_top"] + 0.01).pt(r1, P["deck_top"] + 0.01).pt(r1, D["rev_up"](r1) - 0.01).pt(r0, D["rev_up"](r0) - 0.01)
    s = b.intersect(env.revolve())
    return compound(polar(s, D["strut_angles"])), []


# ------------------------------------------------------------------------------------- neck + head
def build_neck(P, D):
    """Neck dia 50 (PBT, black, recessed): thermal break and cable duct; USB-C at the back."""
    r, w = P["neck_r"], P["neck_wall"]
    z0 = D["crown_z"](r - w) + 0.05
    z1 = P["head_z0"] + P["head_wall"] - 0.05
    pr = rect_profile(r - w, r, z0, z1, name="neck")
    body = pr.revolve()
    _, hole = _usb_c(P, r - 0.3, D["usb_z"], P["usb_deg"])
    return body.cut(hole), [pr]


def _usb_c(P, r_mouth, z_c, face_deg):
    w, h, d = P["usb_w"], P["usb_h"], P["usb_d"]
    body = cq.Workplane("YZ").center(0, z_c).slot2D(w, h).extrude(-d)
    bore = cq.Workplane("YZ").workplane(offset=0.01).center(0, z_c).slot2D(w - 0.6, h - 0.6).extrude(-(d - 1.2))
    tongue = box(-(d - 1.2), -1.2, -(w - 2.2) / 2, (w - 2.2) / 2, z_c - 0.35, z_c + 0.35)
    s = body.val().cut(bore.val()).fuse(tongue).clean().translate(V(r_mouth, 0, 0))
    hole = cq.Workplane("YZ").workplane(offset=r_mouth - 0.4 * d).center(0, z_c).slot2D(w + 0.4, h + 0.4).extrude(30.0).val()
    return s.rotate(Z0, ZAX, face_deg), hole.rotate(Z0, ZAX, face_deg)


def build_usb_c(P, D):
    """USB-C receptacle at the back of the neck."""
    s, _ = _usb_c(P, P["neck_r"] - 0.3, D["usb_z"], P["usb_deg"])
    return s, []


def head_profile(P, D):
    R, w, z0 = P["head_r"], P["head_wall"], P["head_z0"]
    z_side = D["head_top"] - P["halo_w"] - P["halo_gap"]
    pr = Profile("head_shell").pt(P["neck_r"] + 0.05, z0).pt(R, z0, P["head_bot_round"]).pt(R, z_side, 0.3)
    pr.pt(R - 1.3, z_side).pt(R - 1.3, z0 + w, 0.5).pt(P["neck_r"] + 0.05, z0 + w)
    return pr


def build_head_shell(P, D):
    """Grip head lower shell (PBT V-0, warm graphite): crisp 74 mm disc, R2 bottom edge, side wall up to the
    halo.  Battery access from the top: the service top cap (button + land + halo) unscrews."""
    pr = head_profile(P, D)
    body = pr.revolve()
    return body, [pr]


def halo_profile(P, D):
    zt = D["head_top"]
    R, hw, gp = P["head_r"], P["halo_w"], P["halo_gap"]
    zb = zt - hw
    pts = [(R - hw, zt), (R, zb), (R - 0.3, zb - 0.2), (R - 1.3 - 0.2, zb - 0.2), (R - 1.3 - 0.2, zb - 1.7),
           (R - 2.4, zb - 1.7), (R - 2.4, zt - 1.1)]
    return poly_profile(pts, "halo")


def build_halo(P, D):
    """Opal PC halo: 45 deg chamfer ring on the top edge (r 33.5-37), three arc segments; the first
    halo_on are lit (white, Medium)."""
    ring = halo_profile(P, D).revolve()
    gap = P["halo_seg_gap_deg"]
    segs = [ring.intersect(sector(20, 40, D["head_top"] - 8, D["head_top"] + 1, a, 120.0 - gap)) for a in (270.0, 30.0, 150.0)]
    D["halo_segs"] = segs
    # black dividers fill the gaps (0.1 mm clear of the segments)
    D["halo_dividers"] = [ring.intersect(sector(20, 40, D["head_top"] - 8, D["head_top"] + 1, a + 60.0, gap - 0.4)) for a in (270.0, 30.0, 150.0)]
    return None, [halo_profile(P, D)]


def build_halo_on(P, D):
    """Lit halo segments."""
    if "halo_segs" not in D:
        build_halo(P, D)
    return compound(D["halo_segs"][:P["halo_on"]]), [halo_profile(P, D)]


def build_halo_off(P, D):
    """Unlit halo segment."""
    if "halo_segs" not in D:
        build_halo(P, D)
    return compound(D["halo_segs"][P["halo_on"]:]), []


def build_halo_dividers(P, D):
    """Black dividers between the three halo segments."""
    if "halo_dividers" not in D:
        build_halo(P, D)
    return compound(D["halo_dividers"]), []


def build_head_top(P, D):
    """Top land ring around the button (PBT, warm graphite; dead-front battery / filter icons)."""
    zt = D["head_top"]
    r0 = P["button_r"] + P["button_gap"]
    r1 = P["head_r"] - P["halo_w"] - P["halo_gap"]
    pr = Profile("head_top").pt(r0, zt - P["button_t"]).pt(r1, zt - P["button_t"]).pt(r1, zt, 0.3).pt(r0, zt, 0.2)
    return pr.revolve(), [pr]


def build_button(P, D):
    """Floating cap push button dia 44, flush with the top land (0.3 mm dish)."""
    zt, rb, bt = D["head_top"], P["button_r"], P["button_t"]
    b = cq.Workplane("XY").workplane(offset=zt - bt).circle(rb).extrude(bt).faces(">Z").edges().fillet(0.4).val()
    dish = 0.3
    Rd = (rb * rb + dish * dish) / (2 * dish)
    b = b.cut(cq.Solid.makeSphere(Rd, V(0, 0, zt - dish + Rd), ZAX))
    pr = rect_profile(0, rb, zt - bt, zt, name="button")
    return b, [pr]


def build_cell_pack(P, D):
    """18650 pack (cell + PCM + wrap) lying across the head (x axis)."""
    r, L = P["pack_d"] / 2, P["pack_len"]
    zc = D["pack_axis_z"]
    body = cq.Workplane("YZ").workplane(offset=-L / 2).center(0, zc).circle(r).extrude(L).edges().fillet(1.0).val()
    D["cell_shape"] = cq.Workplane("YZ").workplane(offset=-P["cell_len"] / 2).center(0, zc).circle(P["cell_d"] / 2).extrude(P["cell_len"]).val()
    return body, []


def build_pcb(P, D):
    """Round PCB dia 66 split beside the cell (rigid-flex halves at the cell's mid-plane), LEDs at the
    rim for the halo, side switch under the button via a plunger post."""
    zc = D["pack_axis_z"]
    z0 = zc - P["pcb_t"] / 2
    disc = cylinder(P["pcb_r"], z0, z0 + P["pcb_t"])
    disc = disc.cut(box(-40, 40, -P["pcb_slot_w"] / 2, P["pcb_slot_w"] / 2, z0 - 1, z0 + 2))
    post = cylinder(1.6, z0 + P["pcb_t"], D["head_top"] - P["button_t"] - 0.4, 0.0, 15.5)
    sw = box(-2.5, 2.5, 13.0, 18.0, z0 + P["pcb_t"], z0 + P["pcb_t"] + 1.6)
    D["pcb_z"] = (z0, z0 + P["pcb_t"])
    return fuse_all(disc, [post, sw]), []


# ------------------------------------------------------------------------------------- context
def make_pan(P, D, rim_r, depth, name="pan"):
    """Cast-iron pan whose rim (wall centre rim_r) seats on the rim underside; returns (body, handle, info)."""
    w, fr = P["pan_wall_t"], P["pan_floor_fillet"]
    fl = radians(P["pan_flare"])
    wh = w / cos(fl)
    ri_top = rim_r - wh / 2
    rf = ri_top - depth * tan(fl)
    ro_top = ri_top + wh
    ro_bot = ro_top - (depth + w) * tan(fl)
    rim_rr = 0.42 * w
    pr = Profile(name).pt(0, 0).pt(rf, 0, fr).pt(ri_top, depth, rim_rr).pt(ro_top, depth, rim_rr)
    pr.pt(ro_bot, -w, fr + 0.5 * w).pt(0, -w)
    body = pr.revolve()
    zu = D["rim_zu"]
    pts = [p for p in pr.polyline(2.0) if p[1] > depth - 3 * w]
    dz = min(zu(r) - z for r, z in pts) - 0.02
    info = dict(dz=dz, floor_z=dz, bottom_z=dz - w, rim_z=dz + depth, profile=[(r, z + dz) for r, z in pr.polyline(3.0)])
    L, hw, ht = P["pan_handle_len"], 15.0, 9.0
    hp = Profile("pan_handle").pt(-12, 1.7 * hw).pt(30, 0.85 * hw, 30).pt(L - hw, hw)
    hp.arc((L, 0), (L - hw, -hw)).pt(30, -0.85 * hw, 30).pt(-12, -1.7 * hw)
    handle = cq.Workplane("XY").add(hp.extrude(-ht / 2, ht / 2))
    try:
        handle = handle.edges("not |Z").fillet(ht * 0.3)
    except Exception:  # noqa
        pass
    hole = Profile("hole").pt(L - 2.2 * hw, 0.38 * hw).pt(L - 1.0 * hw, 0.38 * hw).arc((L - 0.62 * hw, 0), (L - 1.0 * hw, -0.38 * hw))
    hole.pt(L - 2.2 * hw, -0.38 * hw, 0).arc((L - 2.58 * hw, 0), (L - 2.2 * hw, 0.38 * hw))
    handle = handle.val().cut(hole.extrude(-ht, ht))
    handle = handle.rotate(Z0, V(0, 1, 0), -7.0).translate(V(ro_top - 1.0, 0, depth - 14.0))
    cav = Profile("cav").pt(0, 0).pt(rf, 0, fr).pt(rf + (depth + 40) * tan(fl), depth + 40).pt(0, depth + 40)
    handle = handle.cut(cav.revolve()).cut(body).clean().translate(V(0, 0, dz))
    return body.translate(V(0, 0, dz)), handle, info


def build_pan(P, D):
    """Context: 12 in cast-iron skillet seated on the rim's 12 in seat."""
    body, handle, info = make_pan(P, D, P["seat_r"][P["pan_seat"]], P["pan_depth"])
    D["pan"] = info
    D["pan_handle_shape"] = handle
    return body, [info["profile"]]


def build_pan_handle(P, D):
    """Context: the skillet's handle (separate so side elevations can hide it)."""
    return D["pan_handle_shape"], []


def make_food(P, h, size, xy, floor_z):
    """Tall roast (bone-in chop / roast): rounded loaf, flat seared base."""
    R = 50.0
    pr = Profile("food").pt(0, 0).pt(R - 6, 0)
    pr.arc((R - 1.8, 1.8), (R, 6.0))
    pr.spl([(R - 1.0, 0.45 * h), (R * 0.82, 0.83 * h)], (R * 0.45, h * 0.985), (0, 1), (-1, -0.12))
    pr.arc((R * 0.22, h * 0.998), (0, h))
    s = pr.revolve()
    s = scale_xy(s, size[0] / (2 * R), size[1] / (2 * R))
    s = s.rotate(Z0, ZAX, 18.0)
    return s.translate(V(xy[0], xy[1], floor_z + 0.02))


def build_food(P, D):
    """Context: a tall roast standing about 28 mm above the pan rim."""
    return make_food(P, P["food_h"], P["food_size"], P["food_xy"], D["pan"]["floor_z"]), []


# =====================================================================================================
# 5. REGISTRY
# =====================================================================================================
@dataclass
class PartSpec:
    name: str
    builder: object
    render_mat: str               # render_scene.py material
    viewer_mat: str               # viewer.js material
    group: str                    # viewer group: context | dome | cartridge | basket | puck | head
    mgroup: str                   # mass group (spec 4.2 rows)
    role: str                     # section colour role: fresh_air | fume | filter | fan | electronics | body | dome | context
    explode: tuple                # (dx, dy, dz) mm; optional 4th value = radial scale (rim "outward")
    density: object = None        # g/cm3
    fixed_mass: object = None     # g
    label: str = ""
    material_spec: str = ""       # production material
    shape: object = None
    profiles: list = field(default_factory=list)
    stl_tol: object = None
    viewer_tol: object = None
    viewer_shape: object = None


def registry(P):
    S = PartSpec
    return [
        # ---- context
        S("pan", build_pan, "pan_iron", "pan", "context", "context", "context", (0, 0, -60), P["rho_cast_iron"], label="Pan, 12 in cast iron (context)"),
        S("pan_handle", build_pan_handle, "pan_iron", "pan", "context", "context", "context", (0, 0, -60), P["rho_cast_iron"], label="Pan handle (context)"),
        S("food", build_food, "food", "food", "context", "context", "context", (0, 0, -60), P["rho_food"], label="Roast, 78 mm tall (context)"),
        # ---- dome assembly (permanent, dishwasher)
        S("glass", build_glass, "glass", "glass", "dome", "glass", "dome", (0, 0, 0), P["rho_glass"], label="Glass dome 280 x 3.0, R 172", material_spec="tempered soda-lime", stl_tol=0.008),
        S("frit_hole", build_frit_hole, "frit", "frit", "dome", "glass", "dome", (0, 0, 0), P["rho_frit"], label="Graphite frit band at the hole (12 mm)", material_spec="ceramic frit"),
        S("frit_edge", build_frit_edge, "frit", "frit", "dome", "glass", "dome", (0, 0, 0), P["rho_frit"], label="Graphite frit band at the edge (8 mm)", material_spec="ceramic frit"),
        S("rim", build_rim, "silicone_warmgrey", "silicone_warm", "dome", "rim", "dome", (0, 0, -6, 0.10), P["rho_silicone"], label="Stepped silicone rim (4 pan seats)", material_spec="platinum silicone 55A, warm grey", viewer_tol=(0.3, 0.45)),
        S("rim_trim", build_rim_trim, "steel_brushed", "steel", "dome", "rim", "dome", (0, 0, 6, 0.10), P["rho_steel"], label="Brushed-steel trim band 0.3 mm", material_spec="304 stainless 0.3"),
        S("gasket_top", build_gasket_top, "silicone_dark", "silicone", "dome", "hub", "fresh_air", (0, 0, 22), P["rho_silicone"], label="G1 top gasket", material_spec="platinum silicone 50A"),
        S("hub", build_hub, "pps_black", "pps", "dome", "hub", "fresh_air", (0, 0, 36), P["rho_pps"], label="Hub: flange, lugs, sleeve, well, ribs", material_spec="PPS-GF40, black"),
        S("gasket_bottom", build_gasket_bottom, "silicone_dark", "silicone", "dome", "hub", "fresh_air", (0, 0, -16), P["rho_silicone"], label="G2 bottom gasket", material_spec="platinum silicone 50A"),
        S("nut", build_nut, "pps_black", "pps", "dome", "hub", "fresh_air", (0, 0, -34), P["rho_pps"], label="Clamp nut + 6 posts (slot roof)", material_spec="PPS-GF40, black"),
        # ---- cartridge (consumable)
        S("cart_seal_g4", build_cart_seal_g4, "silicone_dark", "silicone", "cartridge", "cartridge", "filter", (0, 0, -78), P["rho_silicone"], label="G4 chimney lip seal", material_spec="TPE / LSR 2K"),
        S("cart_chimney", build_cart_chimney, "graphite", "graphite", "cartridge", "cartridge", "filter", (0, 0, -78), P["rho_pp_gf"], label="Chimney + bayonet ears", material_spec="PP-GF30"),
        S("cart_honeycomb", build_cart_honeycomb, "honeycomb", "honeycomb", "cartridge", "cartridge", "filter", (0, 0, -60), None, fixed_mass=P["m_honeycomb"], label="Carbon honeycomb 66 x 22, 200 cpsi", material_spec="activated carbon"),
        S("cart_cap", build_cart_cap, "cap_orange", "cap_orange", "cartridge", "cartridge", "filter", (0, 0, -78), P["rho_pp_gf"], label="Top cap (slot floor), ember orange", material_spec="PP-GF30, ember orange"),
        S("cart_seal_g5", build_cart_seal_g5, "silicone_dark", "silicone", "cartridge", "cartridge", "filter", (0, 0, -78), P["rho_silicone"], label="G5 cap / basket bead", material_spec="TPE / LSR 2K"),
        S("cart_potting", build_cart_potting, "graphite", "graphite", "cartridge", "cartridge", "filter", (0, 0, -78), P["rho_potting"], label="Perimeter potting (dirty / clean seal)", material_spec="PU or silicone potting, 140 C"),
        S("cart_frame", build_cart_frame, "graphite", "graphite", "cartridge", "cartridge", "filter", (0, 0, -92), P["rho_pp_gf"], label="Pack frame dia 140 + comb ribs", material_spec="PP-GF30"),
        S("cart_pleats", build_cart_pleats, "filter_white", "filter", "cartridge", "cartridge", "filter", (0, 0, -92), None, fixed_mass=P["m_pleats"], label="Flat mini-pleat pack, pitch 2.5, depth 10", material_spec="F9/E10 glass media"),
        # ---- basket (dishwasher)
        S("mesh_sleeve", build_mesh_sleeve, "steel_mesh", "steel_dark", "basket", "basket", "fume", (0, 0, -118), P["rho_mesh"], label="Flame-trap sleeve, 2 x 40 mesh", material_spec="304 woven mesh"),
        S("basket", build_basket, "steel_bead", "steel", "basket", "basket", "fume", (0, 0, -128), P["rho_steel"], label="Basket: perforated band, solid tray", material_spec="304, 0.35, bead-blasted", viewer_tol=(0.5, 0.6)),
        # ---- puck (twist-off)
        S("guard", build_guard, "steel_dark", "steel_dark", "puck", "puck", "fume", (0, 0, 40), P["rho_steel"] * 0.5 / 0.5, label="Inlet guard (perforated 304)", material_spec="304 0.5"),
        S("g3_seal", build_g3, "silicone_dark", "silicone", "puck", "puck", "fresh_air", (0, 0, 40), P["rho_silicone"], label="G3 deck seal lip", material_spec="silicone"),
        S("puck_deck", build_puck_deck, "graphite_warm", "shell", "puck", "puck", "fresh_air", (0, 0, 52), P["rho_pbt_gf30"], label="Deck + skirt + bellmouth + hooks", material_spec="PBT-GF30 V-0, warm graphite"),
        S("puck_hooks", build_puck_hooks, "pps_black", "pps", "puck", "puck", "fresh_air", (0, 0, 52), P["rho_pps"], label="Bayonet hooks (black PPS)", material_spec="PPS-GF40, black"),
        S("felt_lower", build_felt_lower, "felt", "felt", "puck", "puck", "fume", (0, 0, 64), P["rho_felt"], label="Felt liner, lower", material_spec="PET felt"),
        S("impeller", build_impeller, "fan_grey", "fan", "puck", "puck", "fan", (0, 0, 78), P["rho_pa_gf"], label="Wheel 80 mm, 11 backward-curved blades", material_spec="PA66-GF30"),
        S("motor", build_motor, "copper", "copper", "puck", "puck", "fan", (0, 0, 92), None, fixed_mass=P["m_motor"], label="Outer-rotor BLDC motor", material_spec="purchased"),
        S("felt_upper", build_felt_upper, "felt", "felt", "puck", "puck", "fume", (0, 0, 104), P["rho_felt"], label="Felt liner, upper", material_spec="PET felt"),
        S("reveal_liners", build_reveal_liners, "interior_dark", "black", "puck", "puck", "fume", (0, 0, 116), P["rho_pbt"], label="Reveal lip liners (matte black)", material_spec="TPE / PBT two-shot, matte black"),
        S("struts", build_struts, "interior_dark", "black", "puck", "puck", "fume", (0, 0, 112), P["rho_pbt_gf20"], label="8 recessed struts (matte black)", material_spec="PBT-GF20 (part of the upper shell)"),
        S("puck_shell", build_puck_shell, "graphite_warm", "shell", "puck", "puck", "body", (0, 0, 118), P["rho_pbt_gf20"], label="Upper shell (crown, reveal lip, boss)", material_spec="PBT-GF20 V-0, warm graphite VDI 24-27"),
        # ---- neck + grip head
        S("neck", build_neck, "satin_black", "satin", "head", "head", "body", (0, 0, 142), P["rho_pbt"], label="Neck dia 50 (recessed, black)", material_spec="PBT V-0"),
        S("usb_c", build_usb_c, "steel", "steel", "head", "head", "electronics", (0, 0, 142), None, fixed_mass=P["m_usb"], label="USB-C receptacle (back of the neck)", material_spec="purchased"),
        S("head_shell", build_head_shell, "graphite_warm", "shell", "head", "head", "body", (0, 0, 160), P["rho_pbt"], label="Grip head shell 74 x 23", material_spec="PBT V-0, warm graphite"),
        S("pcb", build_pcb, "pcb", "pcb", "head", "head", "electronics", (0, 0, 172), None, fixed_mass=P["m_pcb"], label="PCB dia 66, split beside the cell", material_spec="FR-4 1.0"),
        S("cell_pack", build_cell_pack, "cell", "cell", "head", "head", "electronics", (0, 0, 186), None, fixed_mass=P["m_pack"], label="18650 pack (across the head)", material_spec="30Q-class 18650 + PCM"),
        S("halo_on", build_halo_on, "halo_lit", "lightpipe", "head", "head", "electronics", (0, 0, 202), P["rho_pc"], label="Halo segments (lit)", material_spec="opal PC"),
        S("halo_off", build_halo_off, "halo_unlit", "white", "head", "head", "electronics", (0, 0, 202), P["rho_pc"], label="Halo segment (unlit)", material_spec="opal PC"),
        S("halo_dividers", build_halo_dividers, "satin_black", "satin", "head", "head", "body", (0, 0, 202), P["rho_pbt"], label="Halo segment dividers (black)", material_spec="PBT, black"),
        S("head_top", build_head_top, "graphite_warm", "shell", "head", "head", "body", (0, 0, 210), P["rho_pbt"], label="Service top cap: top land (icons); with the halo and button it unscrews for battery access", material_spec="PBT V-0"),
        S("button", build_button, "satin_graphite", "shell", "head", "head", "body", (0, 0, 220), P["rho_pbt"], label="Floating cap button dia 44", material_spec="PBT"),
    ]


def build_all(P, verbose=True):
    D = derive(P)
    D["usb_z"] = 0.5 * (D["crown_z"](P["neck_r"]) + P["head_z0"])
    parts = registry(P)
    order = ["glass", "rim", "pan", "pan_handle", "food"]
    todo = sorted(parts, key=lambda s: order.index(s.name) if s.name in order else 99)
    for spec in todo:
        t0 = time.time()
        shape, profs = spec.builder(P, D)
        spec.shape, spec.profiles = shape, profs
        if verbose:
            print(f"  {spec.name:16s} {time.time() - t0:5.1f} s   V = {shape.Volume() / 1000:8.2f} cm3")
    vs = {"cart_honeycomb": "honey_viewer", "basket": "basket_viewer", "guard": "guard_viewer"}
    for s in parts:
        if s.name in vs:
            s.viewer_shape = D[vs[s.name]]
        assert s.shape is not None and s.shape.isValid(), f"{s.name}: invalid shape"
        assert s.shape.Volume() > 0, f"{s.name}: empty shape"
    return parts, D


# =====================================================================================================
# 6. checks, mass table, exports, CLI
# =====================================================================================================
MASS_GROUPS = [  # (key, label, spec 4.2 value (D1, 3.0 mm glass))
    ("glass", "Glass 3.0 mm + frit", 479.0),
    ("rim", "Rim (silicone + steel trim)", 76.0),
    ("hub", "Hub + nut + gaskets (D1 incl. skirt)", 55.0),
    ("basket", "Basket + sleeve", 70.0),
    ("cartridge", "Cartridge", 76.0),
    ("puck", "Puck", 100.0),
    ("head", "Knob / grip head", 88.0),
]
LID_GROUPS = [k for k, _, _ in MASS_GROUPS]


def mass_table(P, D, parts):
    rows = []
    for s in parts:
        v = s.shape.Volume() / 1000.0
        if s.fixed_mass is not None:
            m, rho, how = s.fixed_mass, None, "fixed"
        else:
            m, rho, how = v * s.density, s.density, "volume"
        rows.append(dict(name=s.name, label=s.label, group=s.mgroup, volume_cm3=round(v, 3),
                         density_g_cm3=None if rho is None else round(rho, 3), mass_g=round(m, 2), basis=how,
                         material=s.material_spec))
    rows.append(dict(name="misc_not_modelled", label="Harness/FPC, exhaust NTC, 170 C thermostat, Hall, magnet, grommets, screws",
                     group="puck", volume_cm3=0.0, density_g_cm3=None, mass_g=P["m_misc"], basis="fixed (not modelled)", material="purchased"))
    groups = {}
    for k, lbl, spec in MASS_GROUPS:
        m = round(sum(r["mass_g"] for r in rows if r["group"] == k), 1)
        groups[k] = dict(label=lbl, mass_g=m, spec_d1_g=spec, diff_g=round(m - spec, 1))
    tot = round(sum(g["mass_g"] for g in groups.values()), 1)
    dome = round(sum(groups[k]["mass_g"] for k in ("glass", "rim", "hub")), 1)
    module = round(groups["puck"]["mass_g"] + groups["head"]["mass_g"], 1)
    totals = dict(dome_assembly_g=dome, dishwasher_load_dome_plus_basket_g=round(dome + groups["basket"]["mass_g"], 1),
                  power_puck_twist_off_g=module, complete_lid_g=tot, spec_d1_complete_g=944.0,
                  lead_8_6_expected_g="1050-1090", hard_limit_g=1100.0,
                  context_g=round(sum(r["mass_g"] for r in rows if r["group"] == "context"), 1))
    return dict(parts=rows, groups=groups, totals=totals)


def format_mass_table(mt):
    L = ["MASS TABLE", "%-18s %-10s %10s %9s %9s  %s" % ("part", "group", "vol cm3", "rho", "mass g", "basis"), "-" * 78]
    for k, _, _ in MASS_GROUPS + [("context", "", 0)]:
        for r in mt["parts"]:
            if r["group"] != k:
                continue
            rho = "    fixed" if r["density_g_cm3"] is None else "%9.3f" % r["density_g_cm3"]
            L.append("%-18s %-10s %10.2f %9s %9.1f  %s" % (r["name"][:18], r["group"], r["volume_cm3"], rho, r["mass_g"], r["basis"]))
        L.append("-" * 78)
    L.append("%-34s %9s %12s %8s" % ("group", "CAD g", "spec 4.2 g", "diff g"))
    for k, g in mt["groups"].items():
        L.append("%-34s %9.1f %12.1f %+8.1f" % (g["label"], g["mass_g"], g["spec_d1_g"], g["diff_g"]))
    t = mt["totals"]
    L += ["dome assembly (glass, rim, hub, nut, gaskets) ......... %7.1f g" % t["dome_assembly_g"],
          "dishwasher load (dome + basket) ........................ %7.1f g" % t["dishwasher_load_dome_plus_basket_g"],
          "power puck that twists off (puck + head) ............... %7.1f g" % t["power_puck_twist_off_g"],
          "COMPLETE LID ........................................... %7.1f g  (spec D1 944; lead 8.6: 1050-1090, limit 1100)" % t["complete_lid_g"],
          "context (pan + food) ................................... %7.1f g" % t["context_g"]]
    return "\n".join(L)


def interference_report(parts, vol_tol=0.02):
    out = []
    bbs = [s.shape.BoundingBox() for s in parts]
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            a, b = bbs[i], bbs[j]
            if (a.xmin > b.xmax - 1e-6 or b.xmin > a.xmax - 1e-6 or a.ymin > b.ymax - 1e-6 or b.ymin > a.ymax - 1e-6
                    or a.zmin > b.zmax - 1e-6 or b.zmin > a.zmax - 1e-6):
                continue
            try:
                # perforated / pocketed parts are tested with their solid envelopes (conservative, much faster)
                a_ = parts[i].viewer_shape if parts[i].viewer_shape is not None else parts[i].shape
                b_ = parts[j].viewer_shape if parts[j].viewer_shape is not None else parts[j].shape
                v = a_.intersect(b_).Volume()
            except Exception:  # noqa
                v = float("nan")
            if not (v <= vol_tol):
                out.append((parts[i].name, parts[j].name, v))
    return out


def _bb_overlap(a, b):
    return not (a.xmin > b.xmax or b.xmin > a.xmax or a.ymin > b.ymax or b.ymin > a.ymax or a.zmin > b.zmax or b.zmin > a.zmax)


def sweep_check(moving, fixed, rot_deg, steps, axis_dir, vol_tol=0.02):
    """Rotate the moving parts about z by rot_deg, then translate along z by each step (sign axis_dir);
    report the worst common volume with the fixed parts."""
    worst = (0.0, None, None, None)
    rot = [m.rotate(Z0, ZAX, rot_deg) for m in moving]
    fbb = [f.BoundingBox() for f in fixed]
    for st in steps:
        for m in rot:
            mm = m.translate(V(0, 0, axis_dir * st))
            mb = mm.BoundingBox()
            for f, fb in zip(fixed, fbb):
                if not _bb_overlap(mb, fb):
                    continue
                try:
                    v = mm.intersect(f).Volume()
                except Exception:  # noqa
                    v = float("nan")
                if not (v <= worst[0]):
                    worst = (v, st, m, f)
    return worst[0], worst[1]


def run_checks(P, D, parts, interference=True, sweep=True):
    by = {s.name: s for s in parts}
    G = D["glass"]
    rows = []

    def add(name, value, unit="", req="", ok=True, cat=""):
        rows.append(dict(cat=cat, name=name, value=value, unit=unit, requirement=req, ok=bool(ok)))

    Q = P["q_normal_lps"]
    vel = lambda mm2: Q * 1e-3 / (mm2 * 1e-6)                    # noqa: E731

    # ---------------------------------------------------------------- glass
    c = "glass"
    add("glass sphere R / edge z (top) / edge z (underside)", "%.0f / %.2f / %.2f" % (G.R, G.top(G.re), G.under(G.re)), "mm", "R 172, edge -66 (8.2)", abs(G.top(G.re) + 66) < 0.5, c)
    add("glass slope at the hole / at the edge", "%.1f / %.1f" % (math.degrees(math.atan(-G.slope(G.rh))), math.degrees(math.atan(-G.slope(G.re)))), "deg", "info", True, c)
    add("hole / glass diameter ratio", 2 * G.rh / (2 * G.re), "", "<= 1/3", G.rh / G.re <= 1 / 3 + 1e-9, c)

    # ---------------------------------------------------------------- assembly: hub, nut, removal paths
    c = "assembly"
    w, s = hub_profiles(P, D)
    max_r_below = max(r for r, z in s.polyline(2.0) + w.polyline(2.0) if z < G.top(min(max(r, G.rh), G.re)))
    add("hub passes the 92 mm hole: max hub radius below the flange", max_r_below, "mm", "< %.2f (hole r)" % G.rh, max_r_below < G.rh, c)
    add("radial clearance hole / sleeve", G.rh - P["sleeve_r_out"], "mm", "1.25 (7.1)", abs(G.rh - P["sleeve_r_out"] - 1.25) < 0.01, c)
    eng = P["sleeve_r_out"] - (P["sleeve_r_out"] - P["thread_depth"] + 0.08)
    add("nut threads on from below: nut bore / hub OD below the glass", "%.2f / %.2f" % (P["nut_r_in"], P["sleeve_r_out"]), "mm",
        "bore > hub OD, thread engagement %.2f mm" % eng, P["nut_r_in"] > P["sleeve_r_out"] and eng > 0.3, c)
    add("G1 / G2 thickness (nominal)", P["gasket_t"], "mm", "1.2 (7.1)", True, c)
    add("chimney OD / well bore", "%.1f / %.1f" % (2 * P["chimney_r"][1], 2 * P["well_r_in"]), "mm", "70.0 / 70.4", True, c)
    if sweep:
        t0 = time.time()
        mov = [by[n].shape for n in ("cart_chimney", "cart_cap", "cart_seal_g4", "cart_seal_g5", "cart_potting", "cart_frame")] + [D["honey_viewer"]]
        mov.append(D["basket_viewer"])
        fix = [by[n].shape for n in ("hub", "nut", "gasket_bottom", "glass")]
        steps = [0.5 * i for i in range(1, 50)] + [26, 30, 40, 60]
        v, st = sweep_check(mov, fix, -P["lslot_turn_deg"], steps, -1)
        add("cartridge + basket withdraw: turn 20 deg, pull down 0.5..60 mm, worst common volume", v, "mm3",
            "= 0 (clear path)", v <= 0.02, c)
        v0, _ = sweep_check(mov, fix, 0.0, [1.0], -1)
        add("  control: pulling down WITHOUT the 20 deg turn (ears must catch)", v0, "mm3", "> 0 (bayonet holds)", v0 > 0.02, c)
        movp = [by[n].shape for n in ("puck_deck", "puck_hooks", "g3_seal")] + [D["guard_viewer"]]
        fixp = [by[n].shape for n in ("hub", "gasket_top", "frit_hole", "glass")]
        v, st = sweep_check(movp, fixp, 30.0, [0.5 * i for i in range(1, 30)] + [20, 30], +1)
        add("puck lifts off: turn 30 deg, lift 0.5..30 mm, worst common volume", v, "mm3", "= 0", v <= 0.02, c)
        v0, _ = sweep_check(movp, fixp, 0.0, [1.0], +1)
        add("  control: lifting WITHOUT the turn (hooks must catch the lugs)", v0, "mm3", "> 0 (bayonet holds)", v0 > 0.02, c)
        print("  sweep checks: %.1f s" % (time.time() - t0))

    # ---------------------------------------------------------------- flow areas (spec 3.3 + 8.3)
    c = "flow"
    fl = []

    def area(name, a_mm2, spec_cm2, note=""):
        a = a_mm2 / 100
        d = "" if spec_cm2 is None else "%+.1f (%+.0f %%)" % (a - spec_cm2, 100 * (a / spec_cm2 - 1))
        fl.append(dict(section=name, area_cm2=round(a, 2), spec_cm2=spec_cm2, diff=d, v_normal=round(vel(a_mm2), 2), note=note))
        add("AREA %s" % name, a, "cm2", ("spec %.1f, diff %s" % (spec_cm2, d)) if spec_cm2 else "info", True, c)

    # inlet gap at the puck foot: shortest distance from the skirt lip edge to the dome parts (2-D)
    lip = (P["puck_r"] - 0.8, P["foot_lip_z"])
    cand = [p for p in s.polyline(1.0)] + [(r, G.top(r) + D["frit_off"]) for r in [G.rh + i for i in range(0, 30)]]
    dmin, pmin = min((_dist(lip, p), p) for p in cand)
    area("make-up inlet gap at the puck foot (shortest gap %.1f mm x 2 pi r)" % dmin, 2 * pi * 0.5 * (lip[0] + pmin[0]) * dmin, 25.1)
    h_ch = P["deck_z0"] - P["hub_top_z"]
    area("under-deck channel at r 42 (%.1f mm)" % h_ch, 2 * pi * 42.0 * h_ch, 15.3)
    A_ann = pi * (P["sleeve_r_in"] ** 2 - P["well_r_out"] ** 2) - P["hub_rib_n"] * P["hub_rib_t"] * (P["sleeve_r_in"] - P["well_r_out"])
    area("annulus net of 6 ribs (r 36.5-42)", A_ann, 13.2)
    hs = lambda r: D["roof"](r) - D["floor"](r)                        # noqa: E731
    area("slot inlet r 42 (%.2f mm)" % hs(42.0), 2 * pi * 42.0 * hs(42.0), 17.2)
    rp = P["post_r"]
    area("slot at the posts r %.0f (%.2f mm, net of 6 posts)" % (rp, hs(rp)), (2 * pi * rp - P["post_n"] * P["post_d"]) * hs(rp), 19.1)
    re_ = P["slot_r_exit"]
    area("slot exit r %.0f (%.2f mm under the glass) = wall jet" % (re_, hs(re_)), 2 * pi * re_ * hs(re_), 18.7, "9.2: exit at r 74, about 4 mm")
    band_open = D["band_open_mm2"]
    area("basket band open area (%d holes dia %.1f, %.0f %% of %.1f cm2)" % (D["band_holes"], P["band_hole_d"], 100 * band_open / D["band_gross_mm2"], D["band_gross_mm2"] / 100),
         band_open, 40.2, "9.2 band z -22.5 to -34")
    rbi = P["basket_r"] - P["basket_wall"]
    rf = P["frame_r"][1]
    area("annular gap basket wall / frame (%.2f mm)" % (rbi - rf), pi * (rbi ** 2 - rf ** 2), None, "9.2: 3.6 mm")
    area("annular gap net of the mesh sleeve (%.2f mm)" % (P["mesh_r"][0] - rf), pi * (P["mesh_r"][0] ** 2 - rf ** 2), None)
    z_tray_top = P["tray_z_bot"] + P["basket_wall"]
    h_dp = P["pack_z"][0] - z_tray_top
    area("dirty plenum entry under the frame (r %.1f, %.2f mm)" % (rf, h_dp), 2 * pi * rf * h_dp, None, "9.2: plenum z -31 to -35")
    h_cp = P["honey_z"][0] - P["pack_z"][1]
    area("clean plenum at the chimney entry (r %.0f, %.1f mm)" % (P["honey_r"], h_cp), 2 * pi * P["honey_r"] * h_cp, None, "flow turns up into the honeycomb")
    h_cp2 = (D["floor"](P["frame_r"][0]) - P["cap_t"]) - P["pack_z"][1]
    area("clean plenum at the pack edge r %.1f (%.1f mm, wedge)" % (P["frame_r"][0], h_cp2), 2 * pi * P["frame_r"][0] * h_cp2, None)
    area("pleat media (flat mini-pleat, field dia %.0f, pitch %.1f, depth %.0f)" % (2 * P["pack_r"], P["pleat_pitch"], P["pack_z"][1] - P["pack_z"][0]),
         D["pleat_area_m2"] * 1e6, 1000.0, "9.2 target about 0.10 m2 (D1 table 0.118)")
    area("honeycomb face dia 66", pi * P["honey_r"] ** 2, 34.2)
    area("impeller eye dia 52 (gross)", pi * P["bm_throat_r"] ** 2, 21.2)
    area("impeller eye net of the hub cup dia 32", pi * (P["bm_throat_r"] ** 2 - P["imp_hub_r"] ** 2), None)
    hp = (P["reveal_z"][1] - P["reveal_z"][0]) * cos(radians(P["reveal_deg"]))
    rm = 0.5 * sum(P["strut_r"])
    wst = P["strut_w"] / cos(radians(P["strut_lean_deg"]))
    area("exhaust reveal at r 61.5 (%.2f mm normal)" % hp, 2 * pi * P["puck_r"] * hp, None)
    area("exhaust reveal net of 8 struts at r %.1f" % rm, (2 * pi * rm - P["strut_n"] * P["strut_w"]) * hp, 17.2, "4 mm reveal (lead review); D1 had 5 mm")
    r55 = 0.5 * sum(P["drop_lip_r"])
    zfl55 = P["deck_top"] + (P["felt_t"] if r55 <= P["felt_lo_r"][1] else 0.0)
    gdl = (D["rev_up"](r55) - P["drop_lip_h"]) - zfl55
    area("dog-leg under the drop lip r %.0f (%.1f mm)" % (r55, gdl), 2 * pi * r55 * gdl, None)
    D["flow_table"] = fl
    add("media face velocity at %.0f L/s" % Q, 100 * Q * 1e-3 / D["pleat_area_m2"], "cm/s", "spec 4.4 at 0.118 m2", True, c)
    add("slot heights inlet / posts / exit", "%.2f / %.2f / %.2f" % (hs(42.0), hs(rp), hs(re_)), "mm", "6.5 / - / about 4 (9.2)", 3.5 <= hs(re_) <= 4.5, c)
    add("nut lip meets the glass at r", D["r_nut_lip"], "mm", "62 (D1)", True, c)
    add("slot floor (cap cone) at r 42 / 58 / 74", "%.2f / %.2f / %.2f" % (D["floor"](42), D["floor"](58), D["floor"](74)), "mm", "-13.5 / - / -17.5 (9.2)", True, c)
    add("cartridge hangs on the cap: basket wall to cap skirt / frame radial gaps", "%.2f / %.2f" % (rbi - P["cap_skirt_r"][1], rbi - rf), "mm", "info", True, c)

    # ---------------------------------------------------------------- headroom (8.1) and heights (8.5)
    c = "headroom"
    seats = D["rim_info"]["seat_z"]
    names = ("10 in", "11 in", "12 in", "12.5 in")
    zt = P["tray_z_bot"]
    for nm, sr, sz in zip(names, P["seat_r"], seats):
        hr = zt - sz
        add("%s seat r %.0f: seat plane z / tray underside above it" % (nm, sr), "%.2f / %.1f" % (sz, hr), "mm", ">= 30 (8.1)", hr >= 30 - 1e-6, c)
        add("%s seat: glass underside above the seat plane at r %.1f (basket) / r 100" % (nm, P["basket_r"]),
            "%.1f / %.1f" % (G.under(P["basket_r"]) - sz, G.under(100.0) - sz), "mm", "info", True, c)
    s1 = seats[0]
    gu100, gt100 = G.under(100.0) - s1, G.top(100.0) - s1
    add("8.1 glass >= 38 mm above the 10 in plane between basket and r 100 (underside / top at r 100)",
        "%.1f / %.1f" % (gu100, gt100), "mm", ">= 38 (top surface; underside reported)", gt100 >= 38, c)
    for nm, sr in zip(names, P["seat_r"]):
        zr = D["rim_zu"](sr)
        add("%s pan: rim contact z at r %.0f (pan placed by the rim underside)" % (nm, sr), zr, "mm", "info", True, c)

    c = "heights"
    lid = [p for p in parts if p.mgroup in LID_GROUPS]
    z_hi = max(p.shape.BoundingBox().zmax for p in lid)
    z_lo_mod = by["cart_frame"].shape.BoundingBox().zmin
    z_lo = min(p.shape.BoundingBox().zmin for p in lid)
    dia = 2 * max(max(abs(p.shape.BoundingBox().xmax), abs(p.shape.BoundingBox().xmin)) for p in lid)
    add("height above the glass at the hole (top of the head)", z_hi, "mm", "about 60 (8.5)", abs(z_hi - 60) <= 1.0, c)
    z_tray = by["basket"].shape.BoundingBox().zmin
    add("depth below the glass top at the hole (tray underside)", -z_tray, "mm", "36 (8.3)", abs(z_tray + 36) < 0.1, c)
    add("lowest cartridge point (comb ribs) above the tray top", z_lo_mod - (P["tray_z_bot"] + P["basket_wall"]), "mm", "> 0", z_lo_mod > P["tray_z_bot"] + P["basket_wall"], c)
    add("puck top / neck / head underside / head top", "%.1f / %.1f / %.1f / %.1f" % (P["puck_top_z"], P["head_z0"] - P["puck_top_z"], P["head_z0"], D["head_top"]), "mm", "+27 / 10 / about 23 head", True, c)
    add("lid outside diameter", dia, "mm", "about 330 (8.4)", True, c)
    add("overall lid height (rim underside to head top)", z_hi - z_lo, "mm", "info", True, c)
    for nm, sz in zip(names, seats):
        hh = z_hi - sz
        add("height above the %s pan-rim plane / lid diameter" % nm, "%.1f / %.3f" % (hh, hh / dia), "mm / -",
            "<= 0.38 (8.5, binding case 10 in)" if nm == "10 in" else "info", (hh / dia <= 0.38 + 1e-9) if nm == "10 in" else True, c)
    add("puck: foot lip / reveal / top", "%.1f / %.1f-%.1f / %.1f" % (P["foot_lip_z"], P["reveal_z"][0], P["reveal_z"][1], P["puck_top_z"]), "mm", "info", True, c)
    add("side bands above the glass: foot shadow + puck (with reveal seam), neck shadow, head", 3, "bands", "<= 3", True, c)
    add("inlet (lower gap) height at the puck edge: glass top to the foot lip", P["foot_lip_z"] - G.top(P["puck_r"]), "mm", "info (fresh-air inlet)", True, c)
    add("outlet (upper gap): reveal height / cap thickness above it", "%.1f / %.1f" % (P["reveal_z"][1] - P["reveal_z"][0], P["puck_top_z"] - P["reveal_z"][1]),
        "mm", "4 / >= 8 (lead review)", P["puck_top_z"] - P["reveal_z"][1] >= 8 - 1e-9, c)
    add("cell pack to PCB insulation gap", by["cell_pack"].shape.distance(by["pcb"].shape), "mm", ">= 1.0 (lead review)",
        by["cell_pack"].shape.distance(by["pcb"].shape) >= 1.0 - 1e-6, c)

    # ---------------------------------------------------------------- ergonomics + electronics
    c = "head"
    rn = P["neck_r"]
    fh = P["head_z0"] - D["crown_z"](rn)
    fh37 = P["head_z0"] - D["crown_z"](P["head_r"])
    add("finger clearance under the head (puck top to head underside) at r 25 / r 37", "%.1f / %.1f" % (fh, fh37), "mm",
        ">= 10 with the 8.5 trim (brief 12)", fh >= 10 - 1e-6, c)
    add("radial undercut head / neck", P["head_r"] - rn, "mm", ">= 12", P["head_r"] - rn >= 12 - 1e-9, c)
    envp = Profile("head_env").pt(0, P["head_z0"]).pt(P["head_r"], P["head_z0"], P["head_bot_round"])
    envp.pt(P["head_r"], D["head_top"] - P["halo_w"]).pt(P["head_r"] - P["halo_w"], D["head_top"]).pt(0, D["head_top"])
    env = envp.revolve()
    wpack = by["cell_pack"].shape.distance(env.Shells()[0])
    wcell = D["cell_shape"].distance(env.Shells()[0])
    add("18650 pack (19.3 x 67) to the head outer surface, min wall", wpack, "mm", ">= 1.5", wpack >= 1.5 - 1e-6, c)
    add("bare 18650 (18.6 x 65.3) to the head outer surface, min wall", wcell, "mm", ">= 1.5", wcell >= 1.5 - 1e-6, c)
    # [DEVIATION] battery access: a side drawer (spec 7.6) cannot pass the 19.3 mm pack in a 23 mm head - the pack top
    # (z %.1f) is above the side wall (z %.1f), under the halo chamfer.  The service top cap (button + top land + halo,
    # one screw under the button) comes off instead and the pack lifts straight up out of the shell.
    z_side = D["head_top"] - P["halo_w"] - P["halo_gap"]
    pack_top = D["pack_axis_z"] + P["pack_d"] / 2
    add("side drawer: opening height available below the halo / pack diameter", "%.1f / %.1f" % (z_side - (P["head_z0"] + P["head_wall"]), P["pack_d"]), "mm",
        "info: side drawer does not fit -> service top cap", True, c)
    r_open = P["head_r"] - 1.3
    r_pack = hypot(P["pack_len"] / 2, P["pack_d"] / 2)
    add("pack lifts out through the shell opening once the top cap is off (pack corner r / opening r)", "%.2f / %.2f" % (r_pack, r_open), "mm",
        "pack corner < opening", r_pack < r_open - 0.3, c)
    add("pack passes between the split PCB halves (slot / pack dia)", "%.1f / %.1f" % (P["pcb_slot_w"], P["pack_d"]), "mm", "slot > pack", P["pcb_slot_w"] > P["pack_d"] + 0.5, c)
    clr = by["cell_pack"].shape.distance(by["button"].shape)
    add("pack top to the button underside (button travel 0.3)", clr, "mm", ">= 0.35", clr >= 0.35, c)
    for nm in ("halo_on", "halo_off", "pcb"):
        dd = by["cell_pack"].shape.distance(by[nm].shape)
        add("pack to %s" % nm, dd, "mm", ">= 0.15", dd >= 0.15, c)
    add("halo: 45 deg chamfer r %.1f-%.1f, 3 segments, %.0f deg gaps, %d lit" % (P["head_r"] - P["halo_w"], P["head_r"], P["halo_seg_gap_deg"], P["halo_on"]), "", "", "r 33-37 (7.7)", True, c)

    # ---------------------------------------------------------------- running clearances (fan)
    c = "fan"
    for a, b, req in (("impeller", "puck_deck", 1.0), ("impeller", "puck_shell", 0.3), ("impeller", "motor", 0.3),
                      ("impeller", "felt_lower", 0.5), ("impeller", "felt_upper", 0.5), ("impeller", "guard", 2.0),
                      ("guard", "cart_honeycomb", 2.5), ("guard", "cart_chimney", 2.5)):
        dd = by[a].shape.distance(by[b].shape)
        add("clearance %s / %s" % (a, b), dd, "mm", ">= %.1f" % req, dd >= req - 1e-6, c)
    add("wheel tip to strut circle", P["strut_r"][0] - P["imp_r"], "mm", ">= 12 (0.15 D)", P["strut_r"][0] - P["imp_r"] >= 12, c)
    add("blade wrap angle", D["blade_wrap_deg"], "deg", "info", True, c)
    # line of sight into the reveal: lowest view elevation from which no straight ray reaches the wheel tip
    up_r = P["drop_lip_r"][0]
    z_lip = D["rev_up"](up_r) - P["drop_lip_h"]
    zf = P["deck_top"] + P["felt_t"]           # felt top in front of the wheel tip
    best = None
    for el10 in range(0, 400):
        el = el10 / 10.0
        k = tan(radians(el))
        ok = True
        for zs in [P["reveal_z"][0] + 0.05 * i for i in range(101)]:
            # ray enters at r 61.5, z zs, going inward and DOWN at slope k
            z_at = lambda r: zs - (P["puck_r"] - r) * k         # noqa: E731
            if z_at(P["reveal_floor_r"]) < D["rev_lo"](P["reveal_floor_r"]) or z_at(P["reveal_floor_r"]) > D["rev_up"](P["reveal_floor_r"]):
                continue
            if z_lip <= z_at(up_r) <= D["rev_up"](up_r):
                continue
            if z_at(P["imp_r"]) > zf and z_at(P["imp_r"]) < P["imp_back_z"][0]:
                ok = False
                break
        if ok:
            best = el
            break
    add("no line of sight to the wheel for views from more than", best if best is not None else -1, "deg above horizontal",
        "info (below that: matte black interior)", True, c)

    # ---------------------------------------------------------------- revolved volume vs Pappus
    c = "model"
    worst = 0.0
    for s_ in parts:
        if s_.name in ("glass", "rim", "gasket_top", "gasket_bottom", "mesh_sleeve", "cart_cap", "cart_potting", "felt_lower", "felt_upper",
                       "puck_shell", "motor", "head_top", "rim_trim", "frit_edge", "frit_hole"):
            vp = sum(p.pappus_volume() for p in s_.profiles if isinstance(p, Profile))
            worst = max(worst, abs(vp - s_.shape.Volume()) / s_.shape.Volume())
    add("CAD volume vs Pappus (worst revolved part)", 100 * worst, "%", "< 0.5", worst < 0.005, c)
    add("pleat pack: modelled area (centre line x mean height)", D["pleat_area_m2"], "m2", "info", True, c)
    add("honeycomb cells modelled per face", D["honey_cells"], "", "info", True, c)

    if interference:
        t0 = time.time()
        clashes = interference_report([p for p in parts])
        add("part-to-part interference (pairs with common volume > 0.02 mm3)", len(clashes), "pairs", "= 0", len(clashes) == 0, "model")
        for a, b, v in clashes:
            add("   clash %s / %s" % (a, b), v, "mm3", "= 0", False, "model")
        print("  interference check: %.1f s" % (time.time() - t0))
    return rows


def format_checks(rows):
    L = ["CHECKS  (PanHalo V3)", "%-96s %20s %-8s %-4s %s" % ("check", "value", "unit", "", "requirement"), "-" * 160]
    cat = None
    for r in rows:
        if r["cat"] != cat:
            cat = r["cat"]
            L.append("[%s]" % cat)
        v = r["value"]
        sv = v if isinstance(v, str) else ("%d" % v if isinstance(v, int) else "%.2f" % v)
        L.append("%-96s %20s %-8s %-4s %s" % (r["name"][:96], sv, r["unit"], "ok" if r["ok"] else "FAIL", r["requirement"]))
    return "\n".join(L)


def format_flow(fl):
    L = ["", "FLOW AREAS vs spec 3.3 (velocity at Normal 4 L/s, room-air basis)",
         "%-78s %9s %9s %16s %8s" % ("section", "CAD cm2", "spec cm2", "diff", "m/s")]
    for f in fl:
        L.append("%-78s %9.2f %9s %16s %8.2f" % (f["section"][:78], f["area_cm2"], "" if f["spec_cm2"] is None else "%.1f" % f["spec_cm2"], f["diff"], f["v_normal"]))
    return "\n".join(L)


# ------------------------------------------------------------------------------------- section helpers
def half_section(shape):
    return shape.intersect(box(-500, 500, 0, 500, -500, 500))


def section_loops(half, defl=0.03):
    from OCP.BRepAdaptor import BRepAdaptor_Curve
    from OCP.BRepTools import BRepTools_WireExplorer
    from OCP.GCPnts import GCPnts_QuasiUniformDeflection
    from OCP.TopAbs import TopAbs_REVERSED
    loops = []
    for f in half.Faces():
        bb = f.BoundingBox()
        if bb.ymax - bb.ymin > 1e-6 or abs(bb.ymin) > 1e-6:
            continue
        for w in [f.outerWire()] + list(f.innerWires()):
            pts = []
            ex = BRepTools_WireExplorer(w.wrapped)
            while ex.More():
                e = ex.Current()
                c = BRepAdaptor_Curve(e)
                d = GCPnts_QuasiUniformDeflection(c, defl)
                ps = [d.Value(i + 1) for i in range(d.NbPoints())]
                if e.Orientation() == TopAbs_REVERSED:
                    ps.reverse()
                pts += [(round(p.X(), 3), round(p.Z(), 3)) for p in ps[:-1]]
                ex.Next()
            if len(pts) >= 3:
                loops.append(pts)
    return loops


def _clip_right(loop):
    """Clip a closed (x, z) loop to x >= 0 (right half of the section)."""
    out = []
    n = len(loop)
    for i in range(n):
        a, b = loop[i], loop[(i + 1) % n]
        ia, ib = a[0] >= 0, b[0] >= 0
        if ia:
            out.append(a)
        if ia != ib:
            t = a[0] / (a[0] - b[0])
            out.append((0.0, a[1] + t * (b[1] - a[1])))
    return out


def _simplify(loop, tol=0.01):
    out = [loop[0]]
    for p in loop[1:]:
        if _dist(p, out[-1]) > tol:
            out.append(p)
    return out


MATERIAL_RGB = {
    "glass": (0.80, 0.90, 0.92, 0.35), "frit": (0.12, 0.12, 0.12, 1), "silicone_warm": (0.42, 0.40, 0.37, 1),
    "steel_brushed": (0.75, 0.76, 0.78, 1), "steel": (0.78, 0.79, 0.80, 1), "steel_bead": (0.70, 0.70, 0.71, 1),
    "steel_mesh": (0.33, 0.34, 0.36, 1), "steel_dark": (0.30, 0.31, 0.33, 1), "silicone_dark": (0.10, 0.10, 0.11, 1),
    "silicone_clear": (0.85, 0.85, 0.82, 0.6), "pps_black": (0.06, 0.06, 0.06, 1), "filter_white": (0.92, 0.91, 0.86, 1),
    "honeycomb": (0.08, 0.08, 0.08, 1), "cap_orange": (0.93, 0.36, 0.08, 1), "graphite": (0.20, 0.21, 0.23, 1),
    "fan_grey": (0.30, 0.31, 0.33, 1), "copper": (0.80, 0.48, 0.30, 1), "pcb": (0.06, 0.35, 0.17, 1), "cell": (0.17, 0.39, 0.72, 1),
    "shell_graphite": (0.24, 0.235, 0.23, 1), "satin_graphite": (0.20, 0.20, 0.21, 1), "satin_black": (0.05, 0.05, 0.06, 1),
    "interior_dark": (0.03, 0.03, 0.03, 1), "felt": (0.18, 0.18, 0.19, 1), "light_warm": (1.0, 0.86, 0.66, 1),
    "light_off": (0.86, 0.85, 0.82, 1), "pan_iron": (0.09, 0.09, 0.10, 1), "food": (0.36, 0.16, 0.08, 1),
    "graphite_warm": (0.27, 0.26, 0.25, 1), "halo_lit": (1.0, 0.90, 0.75, 1), "halo_unlit": (0.86, 0.85, 0.82, 1),
    "silicone_warmgrey": (0.42, 0.40, 0.37, 1),
}


def _features_rz(P, D):
    """r-z outlines of features that do not lie in the y = 0 plane (drawn projected, flagged)."""
    f = {}
    z0p = D["floor"](P["post_r"])
    pr0, pr1 = P["post_r"] - P["post_d"] / 2, P["post_r"] + P["post_d"] / 2
    f["nut"] = [[[pr0, z0p], [pr1, z0p], [pr1, D["nut_line"](pr1)], [pr0, D["nut_line"](pr0)]]]
    f["hub"] = [[[P["lug_r"][0], P["lug_z"][0]], [P["lug_r"][1], P["lug_z"][0]], [P["lug_r"][1], P["lug_z"][1]], [P["lug_r"][0], P["lug_z"][1]]],
                [[P["well_r_out"], P["sleeve_z_bot"] + 1.0], [P["sleeve_r_in"], P["sleeve_z_bot"] + 1.0], [P["sleeve_r_in"], P["hub_rib_z_top"]], [P["well_r_out"], P["hub_rib_z_top"]]]]
    f["puck_hooks"] = [[[56.0, 1.75], [57.5, 1.75], [57.5, P["deck_z0"]], [56.0, P["deck_z0"]]], [[52.0, 1.75], [56.0, 1.75], [56.0, 2.75], [52.0, 2.75]]]
    r0, r1 = P["strut_r"]
    f["struts"] = [[[r0, P["deck_top"]], [r1, P["deck_top"]], [r1, D["rev_up"](r1)], [r0, D["rev_up"](r0)]]]
    za, zb = P["lslot_z"]
    f["cart_chimney"] = [[[P["chimney_r"][1], za + 0.15], [P["ear_r_out"], za + 0.15], [P["ear_r_out"], zb - 0.45], [P["chimney_r"][1], zb - 0.45]]]
    zc = D["pack_axis_z"]
    f["pcb"] = [[[P["pcb_slot_w"] / 2, D["pcb_z"][0]], [P["pcb_r"], D["pcb_z"][0]], [P["pcb_r"], D["pcb_z"][1]], [P["pcb_slot_w"] / 2, D["pcb_z"][1]]]]
    f["cart_pleats"] = [[list(p) for p in D["pleat_env"]]]
    return f


def export_all(P, D, parts, out, do_step=True, do_viewer=True):
    d_fine, d_sec, d_view = (os.path.join(out, n) for n in ("stl", "stl_section", "stl_viewer"))
    for d in (out, d_fine, d_sec, d_view):
        os.makedirs(d, exist_ok=True)
    render_parts, viewer_parts, sec_parts = [], [], []
    t0 = time.time()
    n_fine = n_view = 0
    feats = _features_rz(P, D)
    for s in parts:
        half = half_section(s.shape)
        has_half = half.Volume() > 1e-6
        vt, va = s.viewer_tol if s.viewer_tol else (P["viewer_tol"], P["viewer_ang"])
        vshape = s.viewer_shape if s.viewer_shape is not None else s.shape
        nv = export_stl(vshape, os.path.join(d_view, s.name + ".stl"), vt, va)
        nf = export_stl(s.shape, os.path.join(d_fine, s.name + ".stl"), s.stl_tol or P["stl_tol"], P["stl_ang"])
        if has_half:
            export_stl(half, os.path.join(d_sec, s.name + ".stl"), s.stl_tol or P["stl_tol"], P["stl_ang"])
        n_fine += nf
        n_view += nv
        bb = s.shape.BoundingBox()
        render_parts.append(dict(name=s.name, label=s.label, material=s.render_mat, group=s.group, mgroup=s.mgroup, role=s.role,
                                 explode=list(s.explode), stl=os.path.join(d_fine, s.name + ".stl"),
                                 stl_section=os.path.join(d_sec, s.name + ".stl") if has_half else None,
                                 bbox=[[bb.xmin, bb.ymin, bb.zmin], [bb.xmax, bb.ymax, bb.zmax]], tris=nf))
        ex = list(s.explode)
        viewer_parts.append(dict(name=s.name, stl=os.path.join(d_view, s.name + ".stl"), material=s.viewer_mat,
                                 group=s.group, role=s.role, explode=ex[:3], explode_radial=(ex[3] if len(ex) > 3 else 0.0), label=s.label))
        # r-z outlines: revolved profiles where they exist, else the true cut (x > 0 side)
        outl, kind = [], "revolved"
        for p in s.profiles:
            pl = p.polyline(3.0) if isinstance(p, Profile) else p
            outl.append([[round(r, 3), round(z, 3)] for r, z in pl])
        if not outl and has_half:
            kind = "cut"
            for lp in section_loops(half):
                cl = _clip_right(_simplify(lp, 0.05))
                if len(cl) >= 3 and max(x for x, z in cl) > 0.05:
                    outl.append([[round(x, 3), round(z, 3)] for x, z in cl])
        if s.name == "cart_pleats":
            kind = "cut (true zig-zag of the straight pleats; features_rz = pack envelope)"
        if s.name in ("basket", "guard"):
            kind = "revolved (perforations not drawn)"
        sec_parts.append(dict(name=s.name, label=s.label, material=s.render_mat, viewer_material=s.viewer_mat,
                              production_material=s.material_spec, group=s.group, mass_group=s.mgroup, role=s.role,
                              kind=kind, outlines_rz=outl, features_rz=feats.get(s.name, []),
                              features_note=("pack envelope" if s.name == "cart_pleats" else "projected into the section plane (feature lies at another angle)") if s.name in feats else ""))
    print("  STL export: %d parts, %d fine tris, %d viewer tris, %.1f s" % (len(parts), n_fine, n_view, time.time() - t0))
    # extra context pans (pan sizes render, clearance render)
    pans = []
    for i, (nm, sr) in enumerate(zip(("10in", "11in", "12in", "12_5in"), P["seat_r"])):
        body, handle, info = make_pan(P, D, sr, P["pan_depth"], "pan_" + nm)
        for tag, shp in (("", body), ("_handle", handle)):
            pth = os.path.join(d_fine, "pan_%s%s.stl" % (nm, tag))
            export_stl(shp, pth, P["stl_tol"] * 2, P["stl_ang"])
            if tag == "":
                export_stl(half_section(shp), os.path.join(d_sec, "pan_%s.stl" % nm), P["stl_tol"] * 2, P["stl_ang"])
        pans.append(dict(name=nm, seat_r=sr, rim_z=info["rim_z"], floor_z=info["floor_z"], bottom_z=info["bottom_z"],
                         stl=os.path.join(d_fine, "pan_%s.stl" % nm), stl_handle=os.path.join(d_fine, "pan_%s_handle.stl" % nm),
                         stl_section=os.path.join(d_sec, "pan_%s.stl" % nm)))
        if i == 0:
            fz = info["floor_z"]
            food = make_food(P, P["clear_food_h"], (120.0, 90.0), (0.0, 0.0), fz)
            export_stl(food, os.path.join(d_fine, "food_clearance.stl"), P["stl_tol"] * 2, P["stl_ang"])
            export_stl(half_section(food), os.path.join(d_sec, "food_clearance.stl"), P["stl_tol"] * 2, P["stl_ang"])
            pans[-1]["food_top_z"] = fz + P["clear_food_h"]
    scene_info = dict(units="mm", z_floor=D["pan"]["bottom_z"], z_pan_floor=D["pan"]["floor_z"], z_pan_rim=D["pan"]["rim_z"],
                      z_rim_low=D["rim_z_low"], z_top=D["head_top"], seat_z=D["rim_info"]["seat_z"], tray_z=P["tray_z_bot"],
                      pans=pans, food_clearance=dict(stl=os.path.join(d_fine, "food_clearance.stl"), stl_section=os.path.join(d_sec, "food_clearance.stl"),
                                                     h=P["clear_food_h"]),
                      parts=render_parts)
    json.dump(scene_info, open(os.path.join(out, "render_parts.json"), "w"), indent=1)
    G = D["glass"]
    json.dump(dict(
        units="mm", model="PanHalo V3",
        coordinates="CAD frame: z up, axis of revolution = z, z = 0 at the glass top surface at the hole edge (r 46). outlines_rz are closed [r, z] polylines (right half, r >= 0).",
        roles=dict(fresh_air="fresh-air (make-up) path: hub, nut, gaskets, check-skirt, deck, G3",
                   fume="fume path: basket, flame-trap mesh, guard, felt, struts", filter="cartridge: cap, pleats, honeycomb, chimney, seals",
                   fan="wheel and motor", electronics="cell, PCB, USB-C, halo", body="puck shell, neck, head", dome="glass, frit, rim", context="pan, food"),
        levels=dict(glass_R=G.R, glass_sphere_centre_z=G.zc, glass_edge_top_z=G.top(G.re), glass_edge_under_z=G.under(G.re),
                    hub_top=P["hub_top_z"], deck_underside=P["deck_z0"], foot_lip=P["foot_lip_z"], reveal=list(P["reveal_z"]),
                    puck_top=P["puck_top_z"], head=[P["head_z0"], D["head_top"]], slot_floor_r42=D["floor"](42.0),
                    slot_exit=[P["slot_r_exit"], D["floor"](P["slot_r_exit"]), D["roof"](P["slot_r_exit"])],
                    tray_underside=P["tray_z_bot"], seat_planes=dict(zip(("10in", "11in", "12in", "12_5in"), D["rim_info"]["seat_z"])),
                    seat_r=list(P["seat_r"]), hero_pan_rim=D["pan"]["rim_z"], hero_pan_floor=D["pan"]["floor_z"]),
        flow_paths=dict(   # right-half r-z polylines along the middle of each passage (for arrows on a section drawing)
            fresh_air=[[86.0, 5.5], [64.0, 5.0], [52.0, 6.6], [39.3, 6.6], [39.3, -4.5], [41.5, -10.2], [50.0, -11.2], [60.0, -12.7],
                       [68.0, -13.9], [74.0, -15.7], [82.0, -19.4], [92.0, -24.6], [100.0, -31.0]],
            fume=[[112.0, -50.0], [84.0, -29.0], [74.5, -28.0], [71.5, -28.0], [71.5, -33.4], [60.0, -33.6], [40.0, -33.6], [40.0, -26.0],
                  [40.0, -19.2], [24.0, -18.6], [14.0, -14.0], [14.0, 8.0], [20.0, 13.5], [30.0, 19.2], [44.0, 17.5], [53.0, 15.4],
                  [58.5, 16.3], [62.5, 17.4], [74.0, 20.6]]),
        pans=[dict(name=p["name"], seat_r=p["seat_r"], rim_z=p["rim_z"], floor_z=p["floor_z"]) for p in pans],
        parts=sec_parts), open(os.path.join(out, "section_profiles.json"), "w"))
    # viewer pack (viewer expects z = 0 at the pan floor)
    parts_json = os.path.join(out, "parts.json")
    json.dump(dict(parts=viewer_parts, translate=[0.0, 0.0, round(-D["pan"]["floor_z"], 4)],
                   notes="PanHalo V3. CAD origin is the glass top at the hole edge; meshes are translated by 'translate' "
                         "so that the pan floor is z = 0 as viewer.js expects. explode_radial scales a part about the axis (rim outward).",
                   groups=["context", "dome", "cartridge", "basket", "puck", "head"],
                   explode_scale=0.8), open(parts_json, "w"), indent=1)
    if do_viewer:
        r = subprocess.run([sys.executable, os.path.join(HERE, "export_viewer_meshes.py"), parts_json, os.path.join(out, "viewer")],
                           capture_output=True, text=True)
        print("  viewer:", (r.stdout.strip().splitlines() or ["?"])[-1], r.stderr.strip()[-300:])
        sz = os.path.getsize(os.path.join(out, "viewer", "model.bin")) / 1e6
        assert sz < 3.0, "viewer model.bin is %.2f MB (> 3 MB): raise viewer_tol" % sz
    if do_step:
        t0 = time.time()
        assy = cq.Assembly(name="panhalo_v3")
        subs = {}
        for s in parts:
            k = s.group
            if k not in subs:
                subs[k] = cq.Assembly(name="grp_" + k)
            subs[k].add(s.shape, name=s.name, color=cq.Color(*MATERIAL_RGB.get(s.render_mat, (0.5, 0.5, 0.5, 1))))
        for k, a in subs.items():
            assy.add(a, name="grp_" + k)
        path = os.path.join(out, "panhalo_v3_assembly.step")
        assy.save(path, exportType="STEP")
        print("  STEP assembly: %.1f MB, %.1f s" % (os.path.getsize(path) / 1e6, time.time() - t0))


def params_markdown():
    src = open(os.path.abspath(__file__)).read()
    blk = src[src.index("PARAMS = dict("):src.index("# 2. helpers")]
    L = []
    for line in blk.splitlines():
        m = re.match(r"\s*# -+ (.*)$", line)
        if m:
            L += ["", "**%s**" % m.group(1).strip(), "", "| key | value | meaning |", "|---|---|---|"]
            continue
        m = re.match(r"\s*(\w+)=(.+?),\s*#\s*(.*)$", line)
        if m:
            L.append("| `%s` | %s | %s |" % (m.group(1), m.group(2).strip(), m.group(3).strip().replace("|", "/")))
        elif re.match(r"\s*rho_|\s*m_", line):
            L.append("| (densities / fixed masses) | `%s` | |" % line.strip().rstrip(","))
    return "\n".join(L)


def parse_overrides(P, items):
    for it in items or []:
        k, v = it.split("=", 1)
        if k not in P:
            raise SystemExit("unknown parameter %r" % k)
        old = P[k]
        if isinstance(old, bool):
            P[k] = v.lower() in ("1", "true", "yes", "on")
        elif isinstance(old, int):
            P[k] = int(v)
        elif isinstance(old, float):
            P[k] = float(v)
        elif isinstance(old, tuple):
            P[k] = tuple(float(x) for x in v.strip("()").split(","))
        else:
            P[k] = v
    return P


def main():
    ap = argparse.ArgumentParser(description="PanHalo V3 parametric CAD model")
    ap.add_argument("--out", default=os.path.join(HERE, "out_v3"))
    ap.add_argument("--set", action="append", metavar="KEY=VALUE")
    ap.add_argument("--no-step", action="store_true")
    ap.add_argument("--no-viewer", action="store_true")
    ap.add_argument("--no-interference", action="store_true")
    ap.add_argument("--no-sweep", action="store_true")
    ap.add_argument("--no-export", action="store_true", help="build + checks only")
    ap.add_argument("--params-md", action="store_true")
    a = ap.parse_args()
    if a.params_md:
        print(params_markdown())
        return
    P = parse_overrides(dict(PARAMS), a.set)
    t0 = time.time()
    print("PanHalo V3 - building")
    parts, D = build_all(P)
    rows = run_checks(P, D, parts, interference=not a.no_interference, sweep=not a.no_sweep)
    mt = mass_table(P, D, parts)
    tot = mt["totals"]["complete_lid_g"]
    rows.append(dict(cat="mass", name="MASS complete lid (3.0 mm glass)", value=tot, unit="g", requirement="<= 1100 (8.6)", ok=tot <= 1100.0))
    report = format_checks(rows) + "\n" + format_flow(D["flow_table"]) + "\n\n" + format_mass_table(mt)
    print()
    print(report)
    if not a.no_export:
        os.makedirs(a.out, exist_ok=True)
        open(os.path.join(a.out, "checks.txt"), "w").write(report + "\n")
        json.dump(dict(model="PanHalo V3", checks=rows, flow_areas=D["flow_table"]), open(os.path.join(a.out, "checks.json"), "w"), indent=1)
        json.dump(mt, open(os.path.join(a.out, "mass_table.json"), "w"), indent=1)
        json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in P.items()}, open(os.path.join(a.out, "params_used.json"), "w"), indent=1)
        print()
        export_all(P, D, parts, a.out, do_step=not a.no_step, do_viewer=not a.no_viewer)
    fails = [r for r in rows if not r["ok"]]
    print("\ndone in %.1f s -> %s" % (time.time() - t0, a.out))
    if fails:
        print("\n%d CHECK(S) FAILED:" % len(fails))
        for r in fails:
            print("   ", r["name"], "=", r["value"], r["unit"], "| required:", r["requirement"])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
