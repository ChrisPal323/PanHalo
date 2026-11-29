#!/usr/bin/env python3
"""
PanHalo V2 - parametric CAD model (CadQuery / OCP)
==================================================

A fume-capturing pan lid: clear glass dome + compact central fan/filter module ("puck").

Usage
-----
    python3 panhalo_v2.py --out /home/user/panhalo/cad/out_v2 [--handle grip|pill]
                          [--set key=value ...] [--no-step] [--no-interference] [--no-viewer]
    python3 panhalo_v2.py --params-md          # print the PARAMS reference table (markdown)

Coordinates
-----------
z up, axis of revolution = z, z = 0 at the glass TOP surface at the edge of the central hole,
negative z is below.  The section plane is y = 0 (half sections keep y > 0).  Units: mm.
Angles of circumferential features (tabs, lugs, hooks, posts, struts) are chosen so that nothing
but revolved geometry lies in the section plane.

Structure of this file
----------------------
1. PARAMS            every dimension (the lead engineer's provisional numbers, verbatim where possible)
2. helpers           2-D profile class (lines / arcs / corner fillets), revolve, sectors, STL export
3. derive()          derived stack-up values (glass sphere, seat auto-fit, rim cone, ...)
4. build_*()         one function per part
5. HANDLE VARIANTS   isolated: build_handle_grip() (default) / build_handle_pill()
6. REGISTRY          name, builder, materials, group, explode vector, density for every part
7. checks, mass table, exports (STL / half-section STL / STEP / viewer / section profiles), CLI

Entries marked [ADDED] or [DEVIATION] are not in the provisional dimension list: they are the
minimum changes needed to make the provisional numbers physically consistent (see README.md).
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
    # ---------------------------------------------------------------- dome: glass
    glass_t=3.2,                 # glass thickness
    glass_hole_r=56.0,           # radius of the single central hole
    glass_edge_r=135.0,          # radius of the glass edge (V2b: 125 -> 135, dia 270)
    glass_edge_drop=40.0,        # outer surface at the glass edge is this far below the outer surface at the hole edge
    glass_seat_flat_r=0.0,       # [ADDED option] 0 = pure spherical cap (as specified). > hole radius: flat seat land out to this radius, then blend + sphere
    glass_seat_blend_r=18.0,     # [ADDED option] blend radius between flat seat land and sphere (only used if glass_seat_flat_r > 0)
    contact_gap=0.03,            # [ADDED] modelling clearance between glass and elastomer parts (avoids coincident faces / z-fighting)
    # ---------------------------------------------------------------- dome: silicone rim (V2b: slim stepped rim)
    rim_r_out=161.0,             # outer radius of the rim (edge bead)
    rim_lip_overlap=6.0,         # radial overlap of the top lip on the glass (U-channel, top leg)
    rim_lip_t=1.4,               # top lip thickness at the glass edge (normal to the glass)
    rim_lip_nose_t=0.35,         # feathered nose thickness where the lip leaves the glass (tangential start)
    rim_grip_overlap=14.5,       # radial overlap of the grip under the glass (spec "about 12"; extended so the 10 in rib forms its inner end)
    rim_grip_t=1.4,              # silicone under the glass and around the ground glass edge
    rim_web_t=2.0,               # skirt web thickness
    rim_slope_deg=9.0,           # skirt top slopes DOWN outward by this angle
    rim_skirt_lift=1.5,          # skirt underside meets the edge wrap this far above the glass bottom corner (the hidden "step")
    rim_blend_k=3.5,             # smooth-max width (mm) of the S transition glass-tangent lip -> 9 deg skirt
    rim_step_fillet=1.2,         # concave round between the edge-wrap wall and the skirt underside
    rim_bead_d=3.5,              # rounded edge bead diameter
    rim_rib_r=(121.0, 133.0, 144.0),  # locating ribs (drop just inside the rims of 10 in, 11 in / 28 cm and 12 in / 30 cm pans)
    rim_rib_h=2.5,               # rib height below the local underside
    rim_rib_w=1.0,               # rib tip width
    rim_rib_lead_deg=30.0,       # lead-in of the rib's outer face (from vertical); the pan rim slides down it onto the land
    # ---------------------------------------------------------------- context: pan + food (not part of the product)
    pan_rim_r=149.0,             # pan rim radius (centre of the rim wall): 12 in / 30 cm cast iron skillet, lands just outside the r 144 rib
    pan_depth=50.0,              # inside depth
    pan_floor_r=120.0,           # inside floor radius
    pan_wall_t=4.0,              # wall / floor thickness
    pan_floor_fillet=14.0,       # inside floor-to-wall fillet
    pan_handle_len=190.0,        # handle length beyond the rim
    pan_handle_w=30.0,           # handle width
    pan_handle_t=9.0,            # handle thickness
    pan_handle_rise_deg=7.0,     # handle rises outward by this angle
    pan_handle_drop=10.0,        # handle centre line leaves the wall this far below the rim top (must clear the overhanging rim skirt)
    steak_l=150.0,               # steak length (x)
    steak_w=100.0,               # steak width (y)
    steak_h=26.0,                # steak thickness
    steak_xy=(-14.0, -30.0),     # steak centre on the pan floor (off-centre, towards the camera side)
    # ---------------------------------------------------------------- dome: collar / gasket / clamp stack
    gasket_top_r_in=56.5,        # top gasket inner radius
    gasket_top_r_out=59.0,       # top gasket outer radius (V2b: hidden under the collar flange lip)
    collar_r_in=53.3,            # collar bore radius (flange inner radius = sleeve inner radius)
    collar_flange_r_out=60.0,    # collar flange outer radius (V2b: <= 60, inside the puck footprint)
    collar_flange_z0=1.2,        # collar flange underside (= top of top gasket; gasket is nominally z 0..1.2)
    collar_flange_t=0.4,         # collar flange sheet thickness (V2b: 1.2 -> 0.4, z 1.2 .. 1.6)
    collar_sleeve_t=0.4,         # collar sleeve wall (V2b: 1.2 -> 0.4, r 53.3 .. 53.7)
    collar_lip_gap=0.6,          # [V2b] downturned flange lip stops this far above the glass (hides the top gasket)
    collar_inlet_round=1.0,      # round on the bore's top edge (inlet of the make-up-air annulus)
    gasket_bot_r_in=56.5,        # bottom gasket inner radius
    gasket_bot_r_out=61.0,       # bottom gasket outer radius
    clamp_z_top=-5.7,            # NOMINAL top of clamp ring (= bottom of bottom gasket); shifted down by seat auto-fit
    clamp_t=0.4,                 # clamp ring sheet thickness (V2b: 1.3 -> 0.4); sleeve ends flush with its underside
    clamp_r_in=53.7,             # clamp ring inner radius (= collar sleeve OD)
    clamp_r_out=64.0,            # clamp ring outer radius (V2b: 65 -> 64; exit area kept by the 4.06 gap)
    seat_auto_fit=True,          # [ADDED] lower the under-glass stack just enough that the bottom gasket keeps gasket_bot_t_min on the real glass
    gasket_bot_t_min=1.0,        # [ADDED] minimum bottom-gasket thickness used by seat auto-fit
    airwash_gap=4.06,            # air-wash slot height (V2b: 4.0 -> 4.06 keeps the 13.7 cm2 throat at the thinner sleeve's OD)
    deflector_r_in=47.0,         # deflector ring inner radius
    deflector_r_out=65.0,        # deflector ring outer radius (V2b: 67 -> 65)
    deflector_t=0.4,             # deflector ring sheet thickness (V2b: 1.0 -> 0.4)
    deflector_curl_r=4.0,        # centre-line radius of the soft downward curl at the outer edge (0 = flat)
    deflector_curl_deg=40.0,     # angle the curl turns downward
    post_n=6,                    # number of posts holding the deflector
    post_d=3.0,                  # post diameter
    post_r=60.0,                 # post pitch radius
    post_angle0=30.0,            # angle of first post (deg)
    lug_n=3,                     # [ADDED] inward lugs in the collar bore: 3 rest lugs (basket tabs) + 3 bayonet lugs
    lug_depth=4.0,               # [ADDED] radial depth of the lugs (r 49.3 .. 53.3)
    lug_z0=0.2,                  # [ADDED] lug underside
    lug_t=0.8,                   # [ADDED] lug thickness (top = z 1.0 = seat of the basket tabs)
    lug_rest_deg=24.0,           # [ADDED] angular width of the rest lugs
    lug_bayonet_deg=20.0,        # [ADDED] angular width of the bayonet lugs
    lug_bayonet_offset=60.0,     # [ADDED] bayonet lugs are offset by this angle from the rest lugs
    # ---------------------------------------------------------------- basket + mesh sleeve
    basket_r_out=46.0,           # basket outer radius
    basket_wall=0.4,             # basket wall / tray thickness (V2b: 0.5 -> 0.4)
    basket_z_top=1.0,            # top of basket cylinder
    basket_z_bot=-38.0,          # underside of the solid bottom tray
    basket_corner_r=1.0,         # outer radius of the bottom corner
    basket_tab_n=3,              # hanger tabs
    basket_tab_r_out=53.0,       # hanger tab outer radius
    basket_tab_deg=20.0,         # hanger tab angular width
    basket_tab_t=0.8,            # hanger tab thickness (z 1.0 .. 1.8)
    basket_tab_angle0=30.0,      # angle of first hanger tab (rest lugs sit at the same angles)
    band_z0=-37.0,               # perforated band bottom
    band_z1=-23.0,               # perforated band top
    band_hole_d=2.5,             # perforation diameter
    band_holes_per_row=60,       # perforations per row
    band_rows=4,                 # rows (staggered)
    sleeve_r_in=43.6,            # mesh sleeve inner radius
    sleeve_r_out=45.3,           # mesh sleeve outer radius
    sleeve_z_bot=-37.5,          # mesh sleeve bottom (rests on the tray)
    sleeve_z_top=-23.0,          # mesh sleeve top
    sleeve_hem_h=1.0,            # [ADDED] solid hem on top of the mesh sleeve = seat for the cartridge (closes the 1 mm gap to z -22)
    # ---------------------------------------------------------------- filter cartridge
    cart_frame_r_in=41.5,        # frame ring inner radius (= pleat pack radius)
    cart_frame_r_out=44.8,       # frame ring outer radius
    cart_z_bot=-22.0,            # frame / pleat bottom
    cart_z_top=6.0,              # frame top
    pleat_pitch=3.0,             # pleat pitch (peak to peak)
    pleat_depth=24.0,            # pleat depth (z -22 .. +2)
    pleat_media_t=0.45,          # media thickness
    pleat_carbon_frac=1.0 / 3.0, # lower fraction of the pleat depth rendered dark (carbon-loaded layer)
    cart_gasket_r_in=38.0,       # top gasket ring inner radius
    cart_gasket_t=2.0,           # top gasket ring thickness (z 6 .. 8, seals against the fan deck)
    cart_tab_len=13.0,           # pull tab length (radially inward from the gasket)
    cart_tab_w=11.0,             # pull tab width
    cart_tab_t=1.0,              # pull tab thickness
    cart_tab_angle=90.0,         # pull tab angular position
    # ---------------------------------------------------------------- puck: fan deck
    puck_r=61.0,                 # outer radius of the puck (one pebble: lower ring and cap flush)
    deck_z0=8.0,                 # fan deck underside (= shell bottom = top of the intake shadow gap)
    deck_t=2.5,                  # fan deck plate thickness (z 8 .. 10.5)
    deck_r=57.0,                 # fan deck radius
    bellmouth_r=23.0,            # inlet throat radius
    bellmouth_lip_r=3.0,         # rounded inlet lip radius
    bellmouth_lip_top=11.4,      # top of the raised inlet lip (0.6 below the impeller shroud)
    hook_n=3,                    # bayonet hooks
    hook_r_in=49.5,              # hook inner radius
    hook_r_out=52.0,             # hook outer radius
    hook_deg=18.0,               # total angular width of a hook (leg + foot)
    hook_leg_deg=6.0,            # [ADDED] angular width of the vertical leg (rest of hook_deg is the foot)
    hook_z_bot=3.0,              # NOMINAL bottom of the hooks (as specified). Used only if hook_engage is False
    hook_engage=True,            # [DEVIATION] True: L-shaped hooks reach under the collar's bayonet lugs (z -0.8); False: plain blocks to hook_z_bot
    hook_foot_t=0.8,             # [ADDED] thickness of the hook foot
    hook_foot_gap=0.2,           # [ADDED] vertical clearance between hook foot and lug underside
    # ---------------------------------------------------------------- puck: impeller + motor
    imp_r=40.0,                  # impeller outer radius (dia 80)
    imp_shroud_r_in=24.0,        # bottom shroud ring inner radius (eye)
    imp_shroud_z0=12.0,          # bottom shroud ring underside
    imp_shroud_t=1.0,            # bottom shroud ring thickness (z 12 .. 13)
    imp_back_z0=26.0,            # back-plate underside
    imp_back_t=1.2,              # back-plate thickness (z 26 .. 27.2)
    imp_blades=11,               # number of backward-curved blades
    imp_blade_t=1.2,             # blade thickness
    imp_blade_r_in=25.0,         # blade leading-edge radius
    imp_blade_beta1_deg=22.0,    # blade inlet angle from tangent
    imp_blade_beta2_deg=30.0,    # blade exit angle from tangent
    imp_hub_r=19.0,              # hub cup outer radius (motor rotor)
    imp_hub_z0=14.0,             # hub cup bottom (nose)
    imp_hub_wall=1.2,            # hub cup wall
    imp_hub_nose_r=3.0,          # round on the hub nose
    motor_stator_r=15.0,         # motor stator radius (inside the hub cup)
    motor_mass_g=30.0,           # motor mass, fixed
    top_plate_z0=28.0,           # structural top plate underside
    top_plate_t=2.0,             # top plate thickness (z 28 .. 30)
    top_plate_r=57.0,            # top plate radius
    # ---------------------------------------------------------------- puck: outer shell (EXTERIOR STYLING)
    shell_wall=1.5,              # shell wall thickness (V2b: 2.0 -> 1.5, PC/ABS)
    exhaust_z0=17.5,             # exhaust slot bottom at the outer surface (V2b: 15.5 -> 17.5, centred on the impeller outlet; taller lower body)
    exhaust_z1=22.5,             # exhaust slot top at the outer surface (= bottom edge of the cap)
    cap_z_shoulder=34.8,         # top of the cap where the crown meets the edge radius
    cap_crown=1.4,               # crown rise at the centre (large crown radius)
    cap_edge_r=10.0,             # top-edge fillet of the pebble
    shell_bottom_edge_r=2.5,     # soft round on the bottom edge of the pebble
    slot_edge_r=0.5,             # small round on both outer lips of the exhaust slot
    slot_jet_deg=14.0,           # [V2b] both slot lips slope up outward: the jet leaves this far above horizontal
    slot_lip_r_in=55.5,          # [V2b] inner radius of the dark vent-lip inserts that continue the sloped lips
    slot_lip_t=1.0,              # [V2b] vent-lip insert thickness
    strut_n=6,                   # struts bridging the exhaust slot
    strut_w=3.0,                 # strut tangential width
    strut_depth=3.0,             # strut radial depth
    strut_recess=6.0,            # [V2b] strut outer face sits this far behind the puck's outer surface
    strut_angle0=30.0,           # angle of first strut
    # ---------------------------------------------------------------- handle (EXTERIOR STYLING, isolated builders)
    handle="grip",               # 'grip' (default, round head on a neck) or 'pill' (CLI --handle)
    button_d=14.0,               # button cap diameter
    button_t=1.5,                # button cap thickness
    button_gap=0.25,             # shadow gap around the button
    pcb_l=45.0,                  # PCB length (x)
    pcb_w=30.0,                  # PCB width (y)
    pcb_t=1.6,                   # PCB thickness
    pcb_standoff=0.8,            # PCB height above the top plate
    usb_w=9.0,                   # USB-C receptacle width
    usb_h=3.3,                   # USB-C receptacle height
    usb_d=7.5,                   # USB-C receptacle depth
    cell_d=18.5,                 # cell diameter (18650 and 18500)
    pill_len=82.0,               # pill grip length (x)
    pill_w=30.0,                 # pill grip width (y)
    pill_h=24.0,                 # pill grip height
    pill_top_r=7.5,              # pill top edge radius
    pill_bot_r=6.0,              # pill bottom edge radius
    pill_wall=2.0,               # pill housing wall
    pill_neck_h=9.0,             # recessed neck height above the crown (V2b: 6 -> 9 so fingertips hook under the grip)
    pill_neck_inset=5.0,         # neck is this much smaller than the grip on every side (10 mm smaller overall)
    pill_cell_len=65.0,          # 18650 length
    pill_usb_end=1,              # USB-C receptacle in the neck's +x (1) or -x (-1) end, under the grip overhang
    pill_cell_shift_x=0.0,       # cell shift along x (V2b: 0, the USB-C moved into the neck)
    pill_cell_mass_g=47.0,       # 18650 mass, fixed
    grip_d=70.2,                 # grip head diameter (66-70 asked; 70.2 is the minimum that gives the crosswise 18650 a 1.5 mm wall at its ends)
    grip_h=24.5,                 # grip head height (flat underside to flat top face)
    grip_top_r=5.5,              # grip head top edge fillet
    grip_bot_r=4.0,              # grip head bottom edge fillet (small: the underside is the finger hook)
    grip_wall=1.5,               # grip housing wall
    grip_neck_d=48.0,            # neck diameter (radial undercut under the head = (grip_d - grip_neck_d) / 2)
    grip_neck_h=12.5,            # neck height: cap crown to the head's underside (clear finger height)
    grip_cell_len=65.2,          # 18650 length (lies crosswise, along x)
    grip_pcb_d=58.0,             # round PCB under the cell
    grip_pcb_gap=0.5,            # PCB above the head floor
    grip_pcb_t=1.0,              # round PCB thickness (1.0 mm FR4)
    grip_cell_gap=0.6,           # cell above the PCB
    grip_button_d=32.0,          # flush round push button in the centre of the top face
    grip_button_t=1.5,           # push button cap thickness
    grip_button_gap=0.3,         # shadow gap around the button
    grip_light_d=46.0,           # mean diameter of the three-segment light ring on the top face
    grip_light_w=2.5,            # light ring radial width
    grip_light_depth=2.0,        # light pipe depth below the top face
    grip_light_gap_deg=7.0,      # gap between the three arc segments
    grip_light_on=2,             # number of lit segments in the renders (2 of 3 = medium speed)
    grip_usb_deg=90.0,           # USB-C in the neck, facing +y (the back, under the head's overhang)
    pill_light_seg=(6.0, 1.4),   # pill: three-segment light bar on the top face, segment length and gap (x), beside the button
    # ---------------------------------------------------------------- materials: densities (g/cm3)
    rho_glass=2.5,               # glass
    rho_silicone=1.15,           # silicone
    rho_steel=7.9,               # stainless steel
    rho_pa66gf=1.36,             # PA66-GF (fan deck, top plate, impeller)
    rho_shell=1.15,              # ABS/PC shell + handle
    rho_filter=0.25,             # effective density of cartridge frame + media, applied to the cartridge ENVELOPE volume
    rho_pcb=1.9,                 # PCB
    rho_lightpipe=1.2,           # PC light pipe
    rho_cast_iron=7.2,           # context pan
    rho_food=1.05,               # context steak
    usb_mass_g=0.6,              # USB-C receptacle mass, fixed
    # ---------------------------------------------------------------- checks / export
    q_nominal_lps=5.0,           # nominal fan flow used only to print section velocities in the checks report
    stl_tol=0.04,                # fine STL linear deflection (absolute, mm) for renders
    stl_ang=0.10,                # fine STL angular deflection (rad)
    viewer_tol=0.25,             # coarse STL linear deflection for the web viewer (packed model.bin must stay < 3 MB)
    viewer_ang=0.40,             # coarse STL angular deflection (rad)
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


def arc_through(c, rad, a0, a1):
    """Mid and end point of the arc centre c, radius rad from angle a0 to a1 (radians, from +r axis)."""
    am = 0.5 * (a0 + a1)
    return (c[0] + rad * cos(am), c[1] + rad * sin(am)), (c[0] + rad * cos(a1), c[1] + rad * sin(a1))


def _circle_from_3(a, m, b):
    """Centre and radius of the circle through three 2-D points."""
    ax, ay = a
    bx, by = m
    cx, cy = b
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy), hypot(ax - ux, ay - uy)


class Profile:
    """Closed 2-D outline made of straight lines and circular arcs, with corner fillets.

    Used for (r, z) half sections (revolve) and for plan outlines (x, y) (extrude).
        Profile().pt(r, z, f=fillet).pt(...).arc(mid, end).pt(...)
    The outline closes with a straight line from the last node back to the first.  A fillet may only
    be placed on a node whose two neighbouring segments are straight.
    """

    def __init__(self, name=""):
        self.name = name
        self.nodes = []   # [(point, fillet_radius, arc_mid or None)]

    def pt(self, r, z, f=0.0):
        self.nodes.append(((float(r), float(z)), float(f), None))
        return self

    def arc(self, mid, end):
        self.nodes.append(((float(end[0]), float(end[1])), 0.0, (float(mid[0]), float(mid[1]))))
        return self

    def path(self, ops):
        """Append ops produced by e.g. GlassGeom.path(): ('L', end) / ('A', mid, end)."""
        for op in ops:
            if op[0] == "L":
                self.pt(*op[1])
            else:
                self.arc(op[1], op[2])
        return self

    # -- resolve fillets -> primitive list ------------------------------------------------------------
    def prims(self):
        nd = self.nodes
        n = len(nd)
        ent, ext, fil, tl = [None] * n, [None] * n, [None] * n, [0.0] * n
        for i, (p, f, mid) in enumerate(nd):
            if f > 0:
                pp, pn = nd[i - 1][0], nd[(i + 1) % n][0]
                assert mid is None and nd[(i + 1) % n][2] is None, f"{self.name}: fillet next to an arc at node {i}"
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
            if nd[j][2] is not None:
                out.append(("A", a, nd[j][2], b))
            else:
                L = _dist(nd[i][0], nd[j][0])
                assert tl[i] + tl[j] <= L + 1e-6, (
                    f"{self.name}: fillets ({tl[i]:.2f} + {tl[j]:.2f}) do not fit on the {L:.2f} mm edge "
                    f"{nd[i][0]} -> {nd[j][0]}")
                if _dist(a, b) > 1e-7:
                    out.append(("L", a, b))
            if fil[j] is not None:
                out.append(("A", ent[j], fil[j], ext[j]))
        return out

    # -- discretised polyline (for JSON, area checks) --------------------------------------------------
    def polyline(self, step_deg=3.0):
        pts = []
        for pr in self.prims():
            if pr[0] == "L":
                pts.append(pr[1])
            else:
                a, m, b = pr[1], pr[2], pr[3]
                c, rad = _circle_from_3(a, m, b)
                a0 = atan2(a[1] - c[1], a[0] - c[0])
                am = atan2(m[1] - c[1], m[0] - c[0])
                a1 = atan2(b[1] - c[1], b[0] - c[0])
                # choose the sweep direction that passes through the mid point
                d1 = (am - a0) % (2 * pi)
                d2 = (a1 - a0) % (2 * pi)
                sweep = d2 if d1 < d2 else d2 - 2 * pi
                k = max(2, int(abs(math.degrees(sweep)) / step_deg) + 1)
                for q in range(k):
                    t = a0 + sweep * q / k
                    pts.append((c[0] + rad * cos(t), c[1] + rad * sin(t)))
        return pts

    def area_centroid(self):
        p = self.polyline(1.0)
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

    # -- CAD ------------------------------------------------------------------------------------------
    def wire(self, plane="RZ", offset=0.0):
        """plane 'RZ': points are (r, z) in the y = 0 plane.  plane 'XY': points are (x, y) at z = offset."""
        def P3(p):
            return V(p[0], 0, p[1]) if plane == "RZ" else V(p[0], p[1], offset)
        edges = []
        for pr in self.prims():
            if pr[0] == "L":
                edges.append(cq.Edge.makeLine(P3(pr[1]), P3(pr[2])))
            else:
                edges.append(cq.Edge.makeThreePointArc(P3(pr[1]), P3(pr[2]), P3(pr[3])))
        return cq.Wire.assembleEdges(edges)

    def revolve(self, angle=360.0):
        return cq.Solid.revolve(self.wire("RZ"), [], angle, Z0, ZAX)

    def extrude(self, z0, z1):
        return cq.Solid.extrudeLinear(self.wire("XY", z0), [], V(0, 0, z1 - z0))


def rect_profile(r0, r1, z0, z1, f=0.0, name=""):
    return Profile(name).pt(r0, z0, f).pt(r1, z0, f).pt(r1, z1, f).pt(r0, z1, f)


def sector(r0, r1, z0, z1, a_mid, width_deg):
    """Annular sector r0..r1, z0..z1 centred on angle a_mid (deg) with angular width width_deg."""
    w = cq.Wire.makePolygon([V(r0, 0, z0), V(r1, 0, z0), V(r1, 0, z1), V(r0, 0, z1)], close=True)
    s = cq.Solid.revolve(w, [], width_deg, Z0, ZAX)
    return s.rotate(Z0, ZAX, a_mid - width_deg / 2.0)


def cylinder(r, z0, z1, x=0.0, y=0.0):
    return cq.Solid.makeCylinder(r, z1 - z0, V(x, y, z0), ZAX)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def fuse_all(base, others):
    return base.fuse(*others).clean() if others else base


def polar(shape, angles):
    return [shape.rotate(Z0, ZAX, a) for a in angles]


def export_stl(shape, path, tol, ang):
    """Binary STL with ABSOLUTE linear deflection (cadquery's own exporter uses a relative one)."""
    BRepTools.Clean_s(shape.wrapped)
    BRepMesh_IncrementalMesh(shape.wrapped, tol, False, ang, True)
    w = StlAPI_Writer()
    w.ASCIIMode = False
    w.Write(shape.wrapped, path)
    return (os.path.getsize(path) - 84) // 50


# =====================================================================================================
# 3. derived geometry
# =====================================================================================================
class GlassGeom:
    """Meridian of the glass dome.  z_at(r, d) = z of the surface at normal offset d from the OUTER
    surface (d = 0 outer surface, d = -t inner surface, +ve = outward)."""

    def __init__(self, P):
        self.t = P["glass_t"]
        self.rh, self.re, drop = P["glass_hole_r"], P["glass_edge_r"], P["glass_edge_drop"]
        rf = P["glass_seat_flat_r"]
        if rf <= self.rh:
            # pure spherical cap through (rh, 0) and (re, -drop), centre on the axis
            self.flat = False
            lo, hi = -1.0e5, -1.0
            f = lambda zc: hypot(self.rh, zc) - hypot(self.re, drop + zc)   # noqa: E731
            for _ in range(200):                      # bisection ("solve the sphere numerically")
                mid = 0.5 * (lo + hi)
                if f(mid) > 0:
                    lo = mid
                else:
                    hi = mid
            self.zc = 0.5 * (lo + hi)
            self.R = hypot(self.rh, self.zc)
            zc_exact = (self.rh ** 2 - self.re ** 2 - drop ** 2) / (2 * drop)
            assert abs(self.zc - zc_exact) < 1e-6
        else:
            # flat seat land (z = 0) out to rf, blend arc rb, then sphere through (re, -drop) tangent to the blend
            self.flat = True
            self.rf, self.rb = rf, P["glass_seat_blend_r"]
            rb = self.rb
            assert rb > self.t + 1.0, "blend radius must exceed the glass thickness"
            f = lambda zc: hypot(rf, zc + rb) + rb - hypot(self.re, drop + zc)   # noqa: E731
            lo, hi = -1.0e5, -rb
            assert f(lo) > 0 > f(hi), "no tangent sphere for this flat land / blend radius"
            for _ in range(200):
                mid = 0.5 * (lo + hi)
                if f(mid) > 0:
                    lo = mid
                else:
                    hi = mid
            self.zc = 0.5 * (lo + hi)
            self.R = hypot(self.re, drop + self.zc)
            k = self.R / (self.R - rb)                 # tangent point of blend and sphere (outer surface)
            self.rT = rf * k
        self.z_edge = self.z_at(self.re, 0.0)
        assert abs(self.z_edge + drop) < 1e-6

    def _rT(self, d):
        return self.rf + (self.rT - self.rf) * (self.rb + d) / self.rb

    def z_at(self, r, d=0.0):
        if not self.flat:
            return self.zc + sqrt((self.R + d) ** 2 - r * r)
        if r <= self.rf:
            return d
        if r <= self._rT(d):
            return -self.rb + sqrt((self.rb + d) ** 2 - (r - self.rf) ** 2)
        return self.zc + sqrt((self.R + d) ** 2 - r * r)

    def slope(self, r, d=0.0):
        h = 1e-4
        return (self.z_at(r + h, d) - self.z_at(r - h, d)) / (2 * h)

    def path(self, ra, rb_, d=0.0):
        """Profile ops along the offset surface from radius ra to radius rb_ (exact lines / arcs)."""
        if not self.flat:
            rm = 0.5 * (ra + rb_)
            return [("A", (rm, self.z_at(rm, d)), (rb_, self.z_at(rb_, d)))]
        brk = [self.rf, self._rT(d)]
        lo, hi = min(ra, rb_), max(ra, rb_)
        stops = [lo] + [b for b in brk if lo + 1e-9 < b < hi - 1e-9] + [hi]
        if ra > rb_:
            stops = stops[::-1]
        ops = []
        for a, b in zip(stops[:-1], stops[1:]):
            rm = 0.5 * (a + b)
            if max(a, b) <= self.rf + 1e-9:
                ops.append(("L", (b, self.z_at(b, d))))
            else:
                ops.append(("A", (rm, self.z_at(rm, d)), (b, self.z_at(b, d))))
        return ops


def _smax(a, b, k):
    """Polynomial smooth maximum (C1); equals max(a, b) when |a - b| >= k."""
    if k <= 0:
        return max(a, b)
    h = max(k - abs(a - b), 0.0) / k
    return max(a, b) + h * h * k / 4.0


def _ray_hit(poly, p0, d):
    """First intersection of the ray p0 + s*d (s > 0) with the open polyline poly -> (segment index, point)."""
    best = None
    for i in range(len(poly) - 1):
        a, b = poly[i], poly[i + 1]
        ex, ez = b[0] - a[0], b[1] - a[1]
        den = d[0] * (-ez) - d[1] * (-ex)
        if abs(den) < 1e-12:
            continue
        rx, rz = a[0] - p0[0], a[1] - p0[1]
        s_ = (rx * (-ez) - rz * (-ex)) / den
        u = (d[0] * rz - d[1] * rx) / den
        if s_ > 1e-6 and -1e-9 <= u <= 1 + 1e-9 and (best is None or s_ < best[0]):
            best = (s_, i, (p0[0] + s_ * d[0], p0[1] + s_ * d[1]))
    assert best is not None, "rib lead-in does not meet the rim underside"
    return best[1], best[2]


def rim_outline(P, G):
    """Meridian of the slim stepped silicone rim (V2b).

    U-channel on the glass edge: feathered top lip (rim_lip_overlap onto the glass, tangential start),
    rim_grip_t around the ground edge and under the glass; a web (rim_web_t) whose top leaves the glass
    tangentially and eases (smooth max = concave S) onto a rim_slope_deg downward slope, ending in a
    rim_bead_d edge bead at rim_r_out.  Underneath: the edge wrap hangs below the skirt (hidden step),
    3 locating ribs with a lead-in on their outer face.  Returns (Profile, info dict)."""
    g, t = P["contact_gap"], P["glass_t"]
    re, rl = G.re, G.re - P["rim_lip_overlap"]
    tg, tw, k = P["rim_grip_t"], P["rim_web_t"], tan(radians(P["rim_slope_deg"]))
    rho = g + tg                                          # wrap radius around the glass bottom corner
    zcb = G.z_at(re, -t)                                  # glass bottom corner
    rw = re + rho                                         # outer face of the edge wrap
    zsu0 = zcb + P["rim_skirt_lift"]
    zsu = lambda r: zsu0 - (r - rw) * k                   # noqa: E731  skirt underside line
    ztl = lambda r: zsu(r) + tw * sqrt(1 + k * k)          # noqa: E731  skirt top line
    Rb = P["rim_bead_d"] / 2
    rcb = P["rim_r_out"] - Rb
    zcb_ = 0.5 * (zsu(rcb) + ztl(rcb))                    # bead centre

    def sph(r, d=0.0):                                    # glass sphere, extrapolated past the edge
        return G.zc + sqrt((G.R + d) ** 2 - r * r)

    def lip_t(r):                                         # vertical lip thickness: nose -> full lip (smoothstep)
        x = min(max((r - rl) / (re - rl), 0.0), 1.0)
        s3 = x * x * (3 - 2 * x)
        sl = G.slope(min(r, re - 1e-3))
        return (P["rim_lip_nose_t"] + (P["rim_lip_t"] - P["rim_lip_nose_t"]) * s3) * sqrt(1 + sl * sl) + g

    def ztop(r):
        a = sph(r) + lip_t(r)
        z = _smax(a, ztl(r), P["rim_blend_k"])
        if abs(r - rcb) < Rb:                             # bead: smooth max with the bead's upper half
            z = _smax(z, zcb_ + sqrt(Rb * Rb - (r - rcb) ** 2), 0.6)
        return z

    def zbot_skirt(r):
        z = zsu(r)
        if abs(r - rcb) < Rb:
            z = -_smax(-z, -(zcb_ - sqrt(Rb * Rb - (r - rcb) ** 2)), 0.6)
        return z

    # ---- top: nose -> bead (dense polyline)
    top = []
    n = int((rcb - rl) / 0.5)
    for i in range(n + 1):
        r = rl + (rcb - rl) * i / n
        top.append((r, ztop(r)))
    bead = [(rcb + Rb * cos(a), zcb_ + Rb * sin(a)) for a in [radians(90 - 7.5 * j) for j in range(1, 24)]]
    # ---- underside, from the bead inward (base outline without ribs)
    und = []
    n = int((rcb - rw) / 0.8)
    rf = P["rim_step_fillet"]
    cr = rw + rf                                          # concave round wrap wall / skirt underside
    cz = zsu(cr) - rf * sqrt(1 + k * k)
    tz_wall = cz
    tp_sk = (cr + rf * k / sqrt(1 + k * k), cz + rf / sqrt(1 + k * k))   # tangent point on the skirt underside
    for i in range(n + 1):
        r = rcb - (rcb - tp_sk[0]) * i / n
        und.append((r, zbot_skirt(r)))
    a0, a1 = atan2(tp_sk[1] - cz, tp_sk[0] - cr), pi
    for j in range(1, 8):
        a = a0 + (a1 - a0) * j / 8
        und.append((cr + rf * cos(a), cz + rf * sin(a)))
    und.append((rw, tz_wall))
    sl = G.slope(re - 1e-3, -t)
    an = atan2(-1.0, sl)                                  # outward (downward, towards the axis) normal of the glass underside
    for j in range(13):                                   # wrap around the glass bottom corner: angle 0 -> an
        a = 0.0 + (an - 0.0) * j / 12
        und.append((re + rho * cos(a), zcb + rho * sin(a)))
    rg = P["rim_rib_r"][0] - P["rim_rib_w"] / 2           # grip inner end = inner face of the first rib
    assert abs((re - rg) - P["rim_grip_overlap"]) < 0.051, "rim_grip_overlap must put the grip end at the first rib (%.2f)" % (re - rg)
    r_n = re + rho * cos(an)
    n = max(2, int((r_n - rg) / 0.5))
    for i in range(1, n + 1):
        r = r_n - (r_n - rg) * i / n
        und.append((r, G.z_at(r, -t - rho)))
    # ---- ribs (inserted into the underside)
    lead = radians(P["rim_rib_lead_deg"])
    h, w = P["rim_rib_h"], P["rim_rib_w"]

    def z_on(poly, r):
        for i in range(len(poly) - 1):
            (r0, z0), (r1, z1) = poly[i], poly[i + 1]
            if min(r0, r1) <= r <= max(r0, r1) and abs(r1 - r0) > 1e-9:
                return i, z0 + (z1 - z0) * (r - r0) / (r1 - r0)
        raise AssertionError("rib outside the rim underside: r = %.2f" % r)
    ribs = []
    for rc in sorted(P["rim_rib_r"], reverse=True):
        ra, rb_ = rc - w / 2, rc + w / 2
        ja, za = z_on(und, ra) if ra > und[-1][0] + 1e-6 else (len(und) - 1, und[-1][1])
        _, zc_ = z_on(und, rc)
        ztip = zc_ - h
        ii, X = _ray_hit(und[:ja + 2] if ja + 2 <= len(und) else und, (rb_, ztip), (sin(lead), cos(lead)))
        und = und[:ii + 1] + [X, (rb_, ztip), (ra, ztip), (ra, za)] + und[ja + 1:]
        ribs.append(dict(r=rc, tip_z=ztip, land_r=X[0]))
    # ---- assemble: top (nose -> bead), bead, underside (bead -> grip end), grip end face, glass contact arcs
    pr = Profile("rim")
    pts = top + bead + und
    clean = [pts[0]]
    for p in pts[1:]:
        if _dist(p, clean[-1]) > 1e-4:
            clean.append(p)
    for p in clean:
        pr.pt(*p)
    pr.pt(rg, G.z_at(rg, -t - g))                         # grip end face up to the glass underside
    pr.path(G.path(rg, re + g, -t - g))                   # groove: under the glass
    pr.pt(re + g, G.z_at(re + g, g))                      # groove: ground glass edge
    pr.path(G.path(re + g, rl, g))                        # groove: on top of the glass, back to the nose
    info = dict(r_grip=rg, r_wrap=rw, z_wrap_bot=zcb - rho, z_skirt_under_at_wrap=zsu0, ribs=ribs,
                z_top_at_edge=ztop(re), z_top_at_out=ztop(rcb), z_bead_centre=zcb_)
    return pr, info


def derive(P):
    """Derived stack-up values.  Returns the context dict D shared by all builders."""
    D = {}
    G = D["glass"] = GlassGeom(P)
    g, t = P["contact_gap"], P["glass_t"]

    # --- seat auto-fit: the provisional clamp stack assumes a flat glass; on the real (sloping) glass the
    #     bottom gasket / clamp ring would intersect it.  Lower the under-glass stack by the minimum needed.
    n = 40
    rs = [P["gasket_bot_r_in"] + (P["gasket_bot_r_out"] - P["gasket_bot_r_in"]) * i / n for i in range(n + 1)]
    z_need = min(G.z_at(r, -t) for r in rs) - g - P["gasket_bot_t_min"]          # gasket keeps its minimum thickness
    rs2 = [P["gasket_bot_r_out"] + (P["clamp_r_out"] - P["gasket_bot_r_out"]) * i / 10 for i in range(11)]
    z_need = min(z_need, min(G.z_at(r, -t) for r in rs2) - 0.3)                  # clamp ring clears the glass
    shift = min(0.0, z_need - P["clamp_z_top"])
    shift = -math.ceil(-shift * 10 - 1e-9) / 10.0                                 # round down to 0.1 mm
    if not P["seat_auto_fit"]:
        shift = 0.0
    D["seat_shift"] = shift
    D["seat_conflict"] = z_need - P["clamp_z_top"]        # < 0 : nominal stack intersects the glass
    D["z_clamp_top"] = P["clamp_z_top"] + shift
    D["z_clamp_bot"] = D["z_clamp_top"] - P["clamp_t"]
    D["z_sleeve_bot"] = D["z_clamp_bot"]
    D["z_defl_top"] = D["z_clamp_bot"] - P["airwash_gap"]
    D["z_defl_bot"] = D["z_defl_top"] - P["deflector_t"]
    D["z_flange_top"] = P["collar_flange_z0"] + P["collar_flange_t"]

    # --- slim stepped silicone rim (outline is pure 2-D; the pan placement and checks need its underside)
    D["rim_profile"], D["rim_info"] = rim_outline(P, G)
    poly = D["rim_profile"].polyline(2.0)
    D["rim_poly"] = poly

    def zu(r, _p=poly):
        """Lowest z of the rim outline at radius r (its underside incl. ribs); +inf outside the rim."""
        best = float("inf")
        for i in range(len(_p)):
            (r0, z0), (r1, z1) = _p[i], _p[(i + 1) % len(_p)]
            if min(r0, r1) - 1e-9 <= r <= max(r0, r1) + 1e-9:
                z = z0 if abs(r1 - r0) < 1e-12 else z0 + (z1 - z0) * (r - r0) / (r1 - r0)
                best = min(best, z if abs(r1 - r0) >= 1e-12 else min(z0, z1))
        return best
    D["rim_zu"] = zu
    D["rim_z_low"] = min(z for r, z in poly)

    # --- circumferential feature angles (kept out of the y = 0 section plane)
    D["tab_angles"] = [P["basket_tab_angle0"] + i * 360.0 / P["basket_tab_n"] for i in range(P["basket_tab_n"])]
    D["lug_rest_angles"] = list(D["tab_angles"])
    D["lug_bay_angles"] = [a + P["lug_bayonet_offset"] for a in D["lug_rest_angles"]]
    # hooks (locked position): foot under the bayonet lug, leg against the lug's low-angle side
    D["hook_leg_angles"] = [a - P["lug_bayonet_deg"] / 2 - P["hook_leg_deg"] / 2 for a in D["lug_bay_angles"]]
    D["post_angles"] = [P["post_angle0"] + i * 360.0 / P["post_n"] for i in range(P["post_n"])]
    D["strut_angles"] = [P["strut_angle0"] + i * 360.0 / P["strut_n"] for i in range(P["strut_n"])]

    # --- puck levels
    D["z_deck_top"] = P["deck_z0"] + P["deck_t"]
    D["z_cap_top"] = P["cap_z_shoulder"] + P["cap_crown"]
    D["z_top_plate_top"] = P["top_plate_z0"] + P["top_plate_t"]
    D["cart_gasket_top"] = P["cart_z_top"] + P["cart_gasket_t"]
    return D


# =====================================================================================================
# 4. part builders  -- each returns (shape, [profiles])   (profiles = revolved half-section outlines)
# =====================================================================================================
# ------------------------------------------------------------------------------------- dome assembly
def build_glass(P, D):
    """Clear glass dome: closed thin solid (spherical cap with one central hole)."""
    G, t = D["glass"], P["glass_t"]
    pr = Profile("glass").pt(G.rh, G.z_at(G.rh, 0))
    pr.path(G.path(G.rh, G.re, 0.0))                 # outer surface, hole -> edge
    pr.pt(G.re, G.z_at(G.re, -t))                    # ground edge (cylindrical)
    pr.path(G.path(G.re, G.rh, -t))                  # inner surface, edge -> hole
    return pr.revolve(), [pr]


def build_rim(P, D):
    """Slim stepped silicone rim (V2b): U-channel on the glass edge, tangential top lip easing to a
    9 deg skirt with an edge bead, hidden edge-wrap step and 3 locating ribs underneath."""
    pr = D["rim_profile"]
    return pr.revolve(), [pr]


def build_gasket_top(P, D):
    """Top gasket (silicone) between glass and collar flange.  Conformal to the glass: on a spherical
    glass it becomes a wedge (nominal 1.2 mm at the hole edge)."""
    G, g = D["glass"], P["contact_gap"]
    ri, ro, z1 = P["gasket_top_r_in"], P["gasket_top_r_out"], P["collar_flange_z0"]
    pr = Profile("gasket_top").pt(ri, z1).pt(ri, G.z_at(ri, g))
    pr.path(G.path(ri, ro, g))
    pr.pt(ro, z1)
    D["gasket_top_t"] = (z1 - G.z_at(ri, g), z1 - G.z_at(ro, g))
    return pr.revolve(), [pr]


def build_collar(P, D):
    """Stainless collar, spun from 0.4 mm sheet: sleeve + thin flange whose outer edge turns down towards
    the glass so the top gasket is hidden (V2b).  Clamped permanently in the glass hole.
    [ADDED] inward lugs in the bore: rest lugs for the basket tabs and bayonet lugs for the puck hooks."""
    G = D["glass"]
    ri, ts, tf = P["collar_r_in"], P["collar_sleeve_t"], P["collar_flange_t"]
    rf, z0, z1, zb = P["collar_flange_r_out"], P["collar_flange_z0"], D["z_flange_top"], D["z_sleeve_bot"]
    zlip = G.z_at(rf, 0.0) + P["collar_lip_gap"]
    D["z_collar_lip"] = zlip
    pr = Profile("collar").pt(ri, zb).pt(ri + ts, zb).pt(ri + ts, z0)
    pr.pt(rf - tf, z0).pt(rf - tf, zlip).pt(rf, zlip).pt(rf, z1, 0.5).pt(ri, z1, P["collar_inlet_round"])
    body = pr.revolve()
    lugs = []
    if P["lug_n"] > 0:
        lz0, lz1 = P["lug_z0"], P["lug_z0"] + P["lug_t"]
        for a in D["lug_rest_angles"]:
            lugs.append(sector(ri - P["lug_depth"], ri + 0.2, lz0, lz1, a, P["lug_rest_deg"]))
        for a in D["lug_bay_angles"]:
            lugs.append(sector(ri - P["lug_depth"], ri + 0.2, lz0, lz1, a, P["lug_bayonet_deg"]))
    return fuse_all(body, lugs), [pr]

def build_gasket_bottom(P, D):
    """Bottom gasket (silicone) between glass underside and clamp ring (conformal to the glass)."""
    G, g, t = D["glass"], P["contact_gap"], P["glass_t"]
    ri, ro, zc = P["gasket_bot_r_in"], P["gasket_bot_r_out"], D["z_clamp_top"]
    pr = Profile("gasket_bottom").pt(ri, zc).pt(ro, zc).pt(ro, G.z_at(ro, -t - g))
    pr.path(G.path(ro, ri, -t - g))
    D["gasket_bot_t"] = (G.z_at(ri, -t - g) - zc, G.z_at(ro, -t - g) - zc)
    return pr.revolve(), [pr]


def build_clamp_ring(P, D):
    """Stainless clamp ring fixed on the sleeve under the glass; its underside is the roof of the air-wash slot."""
    pr = Profile("clamp_ring").pt(P["clamp_r_in"], D["z_clamp_bot"]).pt(P["clamp_r_out"], D["z_clamp_bot"], 0.2)
    pr.pt(P["clamp_r_out"], D["z_clamp_top"], 0.2).pt(P["clamp_r_in"], D["z_clamp_top"])
    return pr.revolve(), [pr]


def build_deflector(P, D):
    """Stainless deflector ring with a soft downward curl, on posts below the clamp ring.  The gap
    between clamp ring and deflector is the 360 deg air-wash slot."""
    zt, t, ri, ro = D["z_defl_top"], P["deflector_t"], P["deflector_r_in"], P["deflector_r_out"]
    Rc, ang = P["deflector_curl_r"], radians(P["deflector_curl_deg"])
    pr = Profile("deflector")
    if Rc > 0:
        rs = ro - (Rc + t / 2) * sin(ang)                 # radius where the curl starts
        cz = zt - t / 2 - Rc
        pt = lambda rho, phi: (rs + rho * sin(phi), cz + rho * cos(phi))   # noqa: E731
        pr.pt(ri, zt - t).pt(ri, zt).pt(rs, zt)
        pr.arc(pt(Rc + t / 2, ang / 2), pt(Rc + t / 2, ang))
        pr.pt(*pt(Rc - t / 2, ang))
        pr.arc(pt(Rc - t / 2, ang / 2), (rs, zt - t))
        D["z_defl_low"] = pt(Rc - t / 2, ang)[1]
    else:
        pr.pt(ri, zt - t).pt(ro, zt - t).pt(ro, zt).pt(ri, zt)
        D["z_defl_low"] = zt - t
    ring = pr.revolve()
    posts = []
    for a in D["post_angles"]:
        x, y = P["post_r"] * cos(radians(a)), P["post_r"] * sin(radians(a))
        posts.append(cylinder(P["post_d"] / 2, zt - 0.5 * t, D["z_clamp_bot"], x, y))
    return fuse_all(ring, posts), [pr]


# ------------------------------------------------------------------------------------- basket / filter
def build_basket(P, D):
    """Stainless basket: deep-drawn cup with solid bottom tray, perforated inlet band, 3 hanger tabs."""
    ro, w, zt, zb, rc = P["basket_r_out"], P["basket_wall"], P["basket_z_top"], P["basket_z_bot"], P["basket_corner_r"]
    pr = Profile("basket").pt(0, zb).pt(ro, zb, rc).pt(ro, zt).pt(ro - w, zt)
    pr.pt(ro - w, zb + w, max(rc - w, 0.2)).pt(0, zb + w)
    body = pr.revolve()
    tabs = [sector(ro - w, P["basket_tab_r_out"], zt, zt + P["basket_tab_t"], a, P["basket_tab_deg"])
            for a in D["tab_angles"]]
    body = fuse_all(body, tabs)
    # perforated band: one compound cut
    rows, n, d = P["band_rows"], P["band_holes_per_row"], P["band_hole_d"]
    pitch_z = (P["band_z1"] - P["band_z0"]) / rows
    assert d < pitch_z and d < 2 * pi * ro / n, "perforations overlap"
    assert P["band_z0"] + (pitch_z - d) / 2 >= zb + rc - 1e-9, "perforations run into the bottom corner radius"
    holes = []
    for i in range(rows):
        z = P["band_z0"] + (i + 0.5) * pitch_z
        for j in range(n):
            a = 2 * pi * (j + 0.5 * (i % 2)) / n               # staggered; even rows have a hole centred on the section plane
            c, s = cos(a), sin(a)
            holes.append(cq.Solid.makeCylinder(d / 2, w + 2.0, V((ro - w - 1) * c, (ro - w - 1) * s, z), V(c, s, 0)))
    body = body.cut(*holes)
    D["band_open_mm2"] = rows * n * pi * d * d / 4
    D["band_area_mm2"] = 2 * pi * ro * (P["band_z1"] - P["band_z0"])
    return body, [pr]


def build_mesh_sleeve(P, D):
    """Washable mesh sleeve inside the perforated band (rendered as dark steel) with a solid top hem
    that the cartridge stands on."""
    ri, ro, zb, zt = P["sleeve_r_in"], P["sleeve_r_out"], P["sleeve_z_bot"], P["sleeve_z_top"] + P["sleeve_hem_h"]
    pr = Profile("mesh_sleeve").pt(ri, zb).pt(ro, zb, 0.6).pt(ro, zt).pt(ri, zt)     # round clears the basket's corner radius
    return pr.revolve(), [pr]


def build_cart_frame(P, D):
    """Cartridge frame ring (plastic)."""
    pr = Profile("cart_frame").pt(P["cart_frame_r_in"], P["cart_z_bot"]).pt(P["cart_frame_r_out"], P["cart_z_bot"], 0.6)
    pr.pt(P["cart_frame_r_out"], P["cart_z_top"]).pt(P["cart_frame_r_in"], P["cart_z_top"])
    return pr.revolve(), [pr]


def _pleat_pack(P, D):
    """Zig-zag pleat pack (straight parallel pleats, fold lines along y), clipped to the frame bore."""
    if "pleat_pack" in D:
        return D["pleat_pack"]
    pitch, depth, t, R = P["pleat_pitch"], P["pleat_depth"], P["pleat_media_t"], P["cart_frame_r_in"]
    h = t / 2
    zb, zt = P["cart_z_bot"] + h, P["cart_z_bot"] + depth - h        # centre-line valley / peak levels
    al = atan2(pitch / 2, zt - zb)                                   # half angle of a fold
    m = h / sin(al)                                                  # inner mitre distance
    assert 2 * m < zt - zb, "pleats too tight for this media thickness"
    nhalf = int(math.ceil((R + 2.0) / (pitch / 2)))
    xs = [k * pitch / 2 for k in range(-nhalf, nhalf + 1)]
    arc = (pi - al, 0.75 * pi, 0.5 * pi, 0.25 * pi, al)
    upper, lower = [], []
    for k, x in zip(range(-nhalf, nhalf + 1), xs):
        if k % 2 == 0:                                               # peak
            upper += [(x + h * cos(a), zt + h * sin(a)) for a in arc]
            lower.append((x, zt - m))
        else:                                                        # valley
            upper.append((x, zb + m))
            lower += [(x + h * cos(a), zb - h * sin(a)) for a in arc]
    poly = upper + lower[::-1]
    wire = cq.Wire.makePolygon([V(x, 0, z) for x, z in poly], close=True)
    L = 2 * R + 6.0
    prism = cq.Solid.extrudeLinear(wire, [], V(0, L, 0)).translate(V(0, -L / 2, 0))
    pack = prism.intersect(cylinder(R, P["cart_z_bot"] - 1, P["cart_z_bot"] + depth + 1))
    D["pleat_pack"] = pack
    D["pleat_poly"] = poly
    D["pleat_z_split"] = P["cart_z_bot"] + depth * P["pleat_carbon_frac"]
    D["pleat_media_area_m2"] = pack.Volume() / t * 1e-6
    return pack


def build_cart_pleats(P, D):
    """Upper (white) part of the pleated media."""
    pack = _pleat_pack(P, D)
    zs = D["pleat_z_split"]
    return pack.intersect(box(-60, 60, -60, 60, zs, 60)), []


def build_cart_pleats_carbon(P, D):
    """Lower (dark, carbon-loaded) part of the pleated media."""
    pack = _pleat_pack(P, D)
    zs = D["pleat_z_split"]
    return pack.intersect(box(-60, 60, -60, 60, -80, zs)), []


def build_cart_gasket(P, D):
    """Cartridge top gasket ring: seals the cartridge against the fan deck."""
    pr = rect_profile(P["cart_gasket_r_in"], P["cart_frame_r_out"], P["cart_z_top"], D["cart_gasket_top"], 0.4,
                      name="cart_gasket")
    return pr.revolve(), [pr]


def build_cart_pull_tab(P, D):
    """Small pull tab moulded onto the cartridge gasket, lying flat above the pleats."""
    L, w, t, ri = P["cart_tab_len"], P["cart_tab_w"], P["cart_tab_t"], P["cart_gasket_r_in"]
    zc = 0.5 * (P["cart_z_top"] + D["cart_gasket_top"])
    r_end = ri - L + w / 2
    tab = box(r_end, ri + 1.0, -w / 2, w / 2, zc - t / 2, zc + t / 2)
    tab = tab.fuse(cylinder(w / 2, zc - t / 2, zc + t / 2, r_end, 0.0)).clean()
    tab = tab.cut(cylinder(0.24 * w, zc - t, zc + t, r_end, 0.0))
    tab = tab.intersect(cylinder(ri, zc - t, zc + t))
    return tab.rotate(Z0, ZAX, P["cart_tab_angle"]), []


# ------------------------------------------------------------------------------------- puck internals
def build_fan_deck(P, D):
    """Fan deck (PA66-GF): plate with bellmouth inlet + 3 bayonet hooks hanging into the collar bore."""
    z0, z1, R = P["deck_z0"], D["z_deck_top"], P["deck_r"]
    rb, rl, zl = P["bellmouth_r"], P["bellmouth_lip_r"], P["bellmouth_lip_top"]
    pr = Profile("fan_deck").pt(R, z0).pt(rb, z0, rl).pt(rb, zl, 0.3).pt(rb + 2.0, zl, 0.4)
    pr.pt(rb + 2.0 + (zl - z1), z1, 0.5).pt(R, z1)
    body = pr.revolve()
    hooks = []
    leg, foot = P["hook_leg_deg"], P["hook_deg"] - P["hook_leg_deg"]
    if P["hook_engage"]:
        zf1 = P["lug_z0"] - P["hook_foot_gap"]
        zf0 = zf1 - P["hook_foot_t"]
        for a in D["hook_leg_angles"]:
            hooks.append(sector(P["hook_r_in"], P["hook_r_out"], zf0, z0 + 0.2, a, leg))
            hooks.append(sector(P["hook_r_in"], P["hook_r_out"], zf0, zf1, a + leg / 2 + foot / 2 - 0.01, foot + 0.02))
        D["hook_z_bot"] = zf0
    else:
        for a in D["hook_leg_angles"]:
            hooks.append(sector(P["hook_r_in"], P["hook_r_out"], P["hook_z_bot"], z0 + 0.2, a, P["hook_deg"]))
        D["hook_z_bot"] = P["hook_z_bot"]
    return fuse_all(body, hooks), [pr]


def _blade_outline(P):
    """Plan outline of one backward-curved blade (blade angle varies linearly from beta1 to beta2)."""
    r1, r2, t = P["imp_blade_r_in"], P["imp_r"], P["imp_blade_t"]
    b1, b2 = radians(P["imp_blade_beta1_deg"]), radians(P["imp_blade_beta2_deg"])
    n = 48
    rs = [r1 + (r2 + 1.0 - r1) * i / n for i in range(n + 1)]
    beta = lambda r: b1 + (b2 - b1) * min(max((r - r1) / (r2 - r1), 0.0), 1.0)     # noqa: E731
    f = lambda r: 1.0 / (r * tan(beta(r)))                                        # noqa: E731
    th = [0.0]
    for i in range(n):
        th.append(th[-1] - 0.5 * (f(rs[i]) + f(rs[i + 1])) * (rs[i + 1] - rs[i]))  # theta decreases with r
    cam = [(r * cos(a), r * sin(a)) for r, a in zip(rs, th)]
    left, right = [], []
    for i, (x, y) in enumerate(cam):
        ax, ay = cam[max(i - 1, 0)]
        bx, by = cam[min(i + 1, n)]
        tx, ty = _unit((bx - ax, by - ay))
        left.append((x - ty * t / 2, y + tx * t / 2))
        right.append((x + ty * t / 2, y - tx * t / 2))

    def clip(poly):
        out = []
        for i, p in enumerate(poly):
            if hypot(*p) <= r2:
                out.append(p)
                continue
            q = poly[i - 1]
            lo, hi = 0.0, 1.0
            for _ in range(50):
                mid = 0.5 * (lo + hi)
                if hypot(q[0] + (p[0] - q[0]) * mid, q[1] + (p[1] - q[1]) * mid) > r2:
                    hi = mid
                else:
                    lo = mid
            out.append((q[0] + (p[0] - q[0]) * lo, q[1] + (p[1] - q[1]) * lo))
            break
        return out

    left, right = clip(left), clip(right)
    x0, y0 = cam[0]
    tx, ty = _unit((cam[1][0] - x0, cam[1][1] - y0))
    nx, ny = -ty, tx
    le = []
    for kk in range(1, 6):
        phi = pi * kk / 6
        le.append((x0 + (t / 2) * (-nx * cos(phi) - tx * sin(phi)), y0 + (t / 2) * (-ny * cos(phi) - ty * sin(phi))))
    wrap = math.degrees(th[0] - th[-1])
    return left + right[::-1] + le, wrap


def build_impeller(P, D):
    """Backward-curved centrifugal impeller (PA-GF): shroud ring + blades + back-plate + hub cup."""
    R, zs0, zs1 = P["imp_r"], P["imp_shroud_z0"], P["imp_shroud_z0"] + P["imp_shroud_t"]
    zb0, zb1 = P["imp_back_z0"], P["imp_back_z0"] + P["imp_back_t"]
    rh, zh, wh = P["imp_hub_r"], P["imp_hub_z0"], P["imp_hub_wall"]
    hub = Profile("impeller_hub").pt(0, zh).pt(rh, zh, P["imp_hub_nose_r"]).pt(rh, zb0, 0.8).pt(R, zb0)
    hub.pt(R, zb1).pt(rh - wh, zb1).pt(rh - wh, zh + wh, max(P["imp_hub_nose_r"] - wh, 0.3)).pt(0, zh + wh)
    shroud = Profile("impeller_shroud").pt(P["imp_shroud_r_in"], zs0, 0.4).pt(R, zs0).pt(R, zs1)
    shroud.pt(P["imp_shroud_r_in"], zs1, 0.4)
    outline, wrap = _blade_outline(P)
    wire = cq.Wire.makePolygon([V(x, y, zs1 - 0.1) for x, y in outline], close=True)
    blade = cq.Solid.extrudeLinear(wire, [], V(0, 0, zb0 - zs1 + 0.2))
    nb = P["imp_blades"]
    blades = polar(blade, [i * 360.0 / nb for i in range(nb)])
    D["blade_wrap_deg"] = wrap
    return fuse_all(hub.revolve(), [shroud.revolve()] + blades), [hub, shroud]


def build_motor(P, D):
    """Outer-rotor BLDC motor (stator + bearing tube + mounting flange), hangs from the top plate into
    the impeller hub cup.  Mass is a fixed 30 g."""
    rs, zt = P["motor_stator_r"], P["top_plate_z0"]
    zh = P["imp_hub_z0"] + P["imp_hub_wall"]
    zb1 = P["imp_back_z0"] + P["imp_back_t"]
    rfl = P["imp_hub_r"] - P["imp_hub_wall"] - 1.3
    pr = Profile("motor").pt(0, zh + 0.6).pt(4.5, zh + 0.6).pt(4.5, zh + 1.6).pt(rs, zh + 1.6, 1.0)
    pr.pt(rs, zb1 - 2.0, 1.0).pt(6.0, zb1 - 2.0).pt(6.0, zb1 - 0.8).pt(rfl, zb1 - 0.8).pt(rfl, zt).pt(0, zt)
    return pr.revolve(), [pr]


def build_top_plate(P, D):
    """Structural top plate (PA66-GF) that closes the fan chamber and carries motor, PCB and cap."""
    pr = Profile("top_plate").pt(0, P["top_plate_z0"]).pt(P["top_plate_r"], P["top_plate_z0"])
    pr.pt(P["top_plate_r"], D["z_top_plate_top"], 1.0).pt(0, D["z_top_plate_top"])
    return pr.revolve(), [pr]


def build_struts(P, D):
    """Slim struts (posts from fan deck to top plate) that bridge the exhaust slot, recessed strut_recess
    behind the puck's outer surface (dark) so the slot reads as one continuous shadow line."""
    r1 = P["puck_r"] - P["strut_recess"]
    r0 = r1 - P["strut_depth"]
    assert r1 <= P["slot_lip_r_in"] and r1 <= P["top_plate_r"], "struts must sit inside the vent lips"
    wdeg = math.degrees(P["strut_w"] / (0.5 * (r0 + r1)))
    s = [sector(r0, r1, D["z_deck_top"], P["top_plate_z0"], a, wdeg) for a in D["strut_angles"]]
    return cq.Compound.makeCompound(s), []

def _slot_lines(P):
    """Sloped slot lips: z of the lower / upper lip surface at radius r (rise slot_jet_deg outward)."""
    R, k = P["puck_r"], tan(radians(P["slot_jet_deg"]))
    lo = lambda r: P["exhaust_z0"] - (R - r) * k          # noqa: E731
    up = lambda r: P["exhaust_z1"] - (R - r) * k          # noqa: E731
    return lo, up


def build_shell_lower(P, D):
    """Lower ring of the pebble (same material, flush with the cap): soft bottom round, top face sloped
    up outward at slot_jet_deg (lower lip of the exhaust slot)."""
    R, w = P["puck_r"], P["shell_wall"]
    z0 = P["deck_z0"]
    lo, _ = _slot_lines(P)
    pr = Profile("shell_lower").pt(P["deck_r"], z0).pt(R, z0, P["shell_bottom_edge_r"]).pt(R, lo(R), P["slot_edge_r"])
    pr.pt(R - w, lo(R - w)).pt(R - w, D["z_deck_top"]).pt(P["deck_r"], D["z_deck_top"])
    return pr.revolve(), [pr]


def build_vent_lip_lower(P, D):
    """[V2b] Dark insert continuing the lower slot lip inward (ramp at slot_jet_deg); a thin sloped ring
    bonded into the lower ring's inner wall."""
    R, w, t, ri = P["puck_r"], P["shell_wall"], P["slot_lip_t"], P["slot_lip_r_in"]
    lo, _ = _slot_lines(P)
    k = sqrt(1 + tan(radians(P["slot_jet_deg"])) ** 2)
    pr = Profile("vent_lip_lower").pt(ri, lo(ri) - t * k).pt(R - w, lo(R - w) - t * k).pt(R - w, lo(R - w)).pt(ri, lo(ri), 0.4)
    return pr.revolve(), [pr]


def build_vent_lip_upper(P, D):
    """[V2b] Dark insert continuing the upper slot lip inward, bonded into the cap's inner wall."""
    R, w, t, ri = P["puck_r"], P["shell_wall"], P["slot_lip_t"], P["slot_lip_r_in"]
    _, up = _slot_lines(P)
    k = sqrt(1 + tan(radians(P["slot_jet_deg"])) ** 2)
    pr = Profile("vent_lip_upper").pt(ri, up(ri), 0.4).pt(R - w, up(R - w)).pt(R - w, up(R - w) + t * k).pt(ri, up(ri) + t * k)
    return pr.revolve(), [pr]


def _cap_profiles(P, D):
    """Outer and inner meridian of the crowned cap: cylinder + edge radius + crown sphere."""
    R, w, Re = P["puck_r"], P["shell_wall"], P["cap_edge_r"]
    zs, crown, z_top = P["cap_z_shoulder"], P["cap_crown"], D["z_cap_top"]
    rs = R - Re
    Rc = (rs * rs + crown * crown) / (2 * crown) if crown > 1e-6 else 1e6      # crown sphere radius
    cz = z_top - Rc                                                             # crown centre (on axis)
    zf = cz + sqrt((Rc - Re) ** 2 - rs * rs)                                    # edge-fillet centre height
    kk = Rc / (Rc - Re)
    T = (rs * kk, cz + (zf - cz) * kk)                                          # tangent point fillet / crown
    aT = atan2(T[1] - zf, T[0] - rs)
    D["cap"] = dict(Rc=Rc, cz=cz, zf=zf, rs=rs, T=T, aT=aT)
    return Rc, cz, zf, rs, T, aT


def cap_z(P, D, r, d=0.0):
    """z of the cap's outer surface at radius r (d = normal offset, -wall = inner surface)."""
    Rc, cz, zf, rs, T, aT = _cap_profiles(P, D)
    Re = P["cap_edge_r"]
    rT = rs + (T[0] - rs) * (Re + d) / Re
    if r <= rT:
        return cz + sqrt((Rc + d) ** 2 - r * r)
    return zf + sqrt(max((Re + d) ** 2 - (r - rs) ** 2, 0.0))


def _cap_outer_solid(P, D):
    """Filled solid bounded by the cap's outer surface (used to trim the handle neck / halo ring)."""
    if "cap_solid" in D:
        return D["cap_solid"]
    R, Re = P["puck_r"], P["cap_edge_r"]
    Rc, cz, zf, rs, T, aT = _cap_profiles(P, D)
    pr = Profile("cap_fill").pt(0, 0.0).pt(R, 0.0).pt(R, zf)
    pr.arc(*arc_through((rs, zf), Re, 0.0, aT))
    pr.arc((0.5 * T[0], cz + sqrt(Rc ** 2 - (0.5 * T[0]) ** 2)), (0, cz + Rc))
    D["cap_solid"] = pr.revolve()
    return D["cap_solid"]


def build_shell_cap(P, D):
    """Upper part of the pebble: large crown radius, 10 mm top-edge fillet, bottom edge sloped at slot_jet_deg."""
    R, w, Re = P["puck_r"], P["shell_wall"], P["cap_edge_r"]
    Rc, cz, zf, rs, T, aT = _cap_profiles(P, D)
    _, up = _slot_lines(P)
    Ti = (rs + (T[0] - rs) * (Re - w) / Re, zf + (T[1] - zf) * (Re - w) / Re)
    pr = Profile("shell_cap").pt(R - w, up(R - w)).pt(R, up(R), P["slot_edge_r"]).pt(R, zf)
    pr.arc(*arc_through((rs, zf), Re, 0.0, aT))                                              # outer edge radius
    pr.arc((0.5 * T[0], cz + sqrt(Rc ** 2 - (0.5 * T[0]) ** 2)), (0, cz + Rc))              # outer crown
    pr.pt(0, cz + Rc - w)
    pr.arc((0.5 * Ti[0], cz + sqrt((Rc - w) ** 2 - (0.5 * Ti[0]) ** 2)), Ti)                # inner crown
    mid, end = arc_through((rs, zf), Re - w, aT, 0.0)
    pr.arc(mid, end)                                                                         # inner edge radius
    cap = pr.revolve()
    opening = D["handle_opening"](P, D) if D.get("handle_opening") else None                 # cable / light-pipe opening
    if opening is not None:
        cap = cap.cut(opening)
    return cap, [pr]


# ------------------------------------------------------------------------------------- context
def build_pan(P, D):
    """Context: 12 in cast-iron skillet.  Its rim lands on the rim underside just outside the r 144 rib."""
    rr, depth, rf, w, fr = P["pan_rim_r"], P["pan_depth"], P["pan_floor_r"], P["pan_wall_t"], P["pan_floor_fillet"]
    # inner wall line from (rf, 0) to (ri_top, depth); wh = horizontal wall thickness; rim centre radius = rr
    ri_top = rr - w / 2
    for _ in range(8):
        fl = atan2(ri_top - rf, depth)                  # wall flare angle from vertical
        wh = w / cos(fl)
        ri_top = rr - wh / 2
    ro_top = ri_top + wh
    ro_bot = ro_top - (depth + w) * tan(fl)             # outer wall is parallel to the inner wall
    rim_r = 0.42 * w
    pr = Profile("pan").pt(0, 0).pt(rf, 0, fr).pt(ri_top, depth, rim_r).pt(ro_top, depth, rim_r)
    pr.pt(ro_bot, -w, fr + 0.5 * w).pt(0, -w)
    body = pr.revolve()
    # place: highest approach of the rim to the sealing cone -> contact (minus a hair)
    zu = D["rim_zu"]
    pts = [p for p in pr.polyline(2.0) if p[1] > depth - 3 * w]
    dz = min(zu(r) - z for r, z in pts) - 0.02
    assert D["rim_info"]["r_grip"] <= rr <= P["rim_r_out"], "pan rim outside the rim's underside"
    D["pan_dz"] = dz
    D["pan_floor_z"] = dz
    D["pan_bottom_z"] = dz - w
    D["pan_rim_z"] = dz + depth
    # handle (plan outline in local x from the wall)
    L, hw, ht = P["pan_handle_len"], P["pan_handle_w"] / 2, P["pan_handle_t"]
    hp = Profile("pan_handle").pt(-12, 1.7 * hw).pt(30, 0.85 * hw, 30).pt(L - hw, hw)
    hp.arc((L, 0), (L - hw, -hw)).pt(30, -0.85 * hw, 30).pt(-12, -1.7 * hw)
    handle = cq.Workplane("XY").add(hp.extrude(-ht / 2, ht / 2))
    try:
        handle = handle.edges("not |Z").fillet(ht * 0.3)
    except Exception as e:  # noqa
        print("  (pan handle fillet skipped:", str(e)[:60], ")")
    hole = Profile("hole").pt(L - 2.2 * hw, 0.38 * hw).pt(L - 1.0 * hw, 0.38 * hw).arc((L - 0.62 * hw, 0), (L - 1.0 * hw, -0.38 * hw))
    hole.pt(L - 2.2 * hw, -0.38 * hw, 0).arc((L - 2.58 * hw, 0), (L - 2.2 * hw, 0.38 * hw))
    handle = handle.val().cut(hole.extrude(-ht, ht))
    handle = handle.rotate(Z0, V(0, 1, 0), -P["pan_handle_rise_deg"]).translate(V(ro_top - 1.0, 0, depth - P["pan_handle_drop"]))
    cav = Profile("pan_cavity").pt(0, 0).pt(rf, 0, fr).pt(rf + (depth + 40) * tan(fl), depth + 40).pt(0, depth + 40)
    handle = handle.cut(cav.revolve())
    D["pan_handle_shape"] = handle.cut(body).clean().translate(V(0, 0, dz))         # separate context part (hidden in the side elevation)
    pan = body.translate(V(0, 0, dz))
    D["pan_profile"] = [(r, z + dz) for r, z in pr.polyline(3.0)]
    return pan, [D["pan_profile"]]


def build_pan_handle(P, D):
    """Context: the skillet's handle (built by build_pan, kept as its own part so shots can hide it)."""
    return D["pan_handle_shape"], []


def build_steak(P, D):
    """Context: a steak on the pan floor, off-centre."""
    a, b, h = P["steak_l"] / 2, P["steak_w"] / 2, P["steak_h"]
    pts = [(1.00, 0.02), (0.83, 0.62), (0.30, 0.98), (-0.38, 0.90), (-0.88, 0.50), (-1.00, -0.12),
           (-0.72, -0.74), (-0.10, -1.00), (0.55, -0.86), (0.92, -0.48)]
    try:
        s = cq.Workplane("XY").spline([(x * a, y * b) for x, y in pts], periodic=True).close().extrude(h)
        s = s.edges().fillet(min(0.36 * h, 10.0)).val()
        assert s.isValid() and s.Volume() > 0
    except Exception as e:  # noqa
        print("  (steak spline failed, using ellipse:", str(e)[:60], ")")
        s = cq.Workplane("XY").ellipse(a, b).extrude(h).edges().fillet(min(0.36 * h, 10.0)).val()
    x, y = P["steak_xy"]
    return s.translate(V(x, y, D["pan_floor_z"])), []


# =====================================================================================================
# 5. HANDLE VARIANTS  (isolated on purpose: exterior styling will change)
#    A handle builder returns a list of PartSpec plus fills D["handle"] with metrics for the checks.
#    Interface to the rest of the model:  D["z_cap_top"], cap_z(), _cap_outer_solid(), D["z_top_plate_top"].
#    D["handle_opening"] may be set to a function returning the solid to cut out of the cap.
# =====================================================================================================
def _stadium(length, width, z0, z1, r_top=0.0, r_bot=0.0):
    """Extruded stadium (plan: length x width, semicircular ends, long axis x) with edge radii."""
    wp = cq.Workplane("XY").workplane(offset=z0).slot2D(length, width).extrude(z1 - z0)
    if r_top > 0:
        wp = wp.faces(">Z").edges().fillet(r_top)
    if r_bot > 0:
        wp = wp.faces("<Z").edges().fillet(r_bot)
    return wp.val()


def _cell(P, length, x0, z_axis):
    """Li-ion cell lying along x, from x0 to x0 + length (positive button at +x)."""
    r = P["cell_d"] / 2
    body = cq.Workplane("YZ").workplane(offset=x0).center(0, z_axis).circle(r).extrude(length - 1.0)
    body = body.edges().fillet(0.9)
    cap = cq.Workplane("YZ").workplane(offset=x0 + length - 1.2).center(0, z_axis).circle(3.2).extrude(1.2)
    return body.val().fuse(cap.val()).clean()


def _usb_c(P, r_mouth, z_c, face_deg):
    """USB-C receptacle whose mouth faces the direction face_deg (deg from +x) at radius r_mouth from the
    axis; the body extends inward.  Returns (receptacle, cutter for the opening in the housing)."""
    w, h, d = P["usb_w"], P["usb_h"], P["usb_d"]
    body = cq.Workplane("YZ").center(0, z_c).slot2D(w, h).extrude(-d)
    bore = cq.Workplane("YZ").workplane(offset=0.01).center(0, z_c).slot2D(w - 0.6, h - 0.6).extrude(-(d - 1.2))
    tongue = box(-(d - 1.2), -1.2, -(w - 2.2) / 2, (w - 2.2) / 2, z_c - 0.35, z_c + 0.35)
    s = body.val().cut(bore.val()).fuse(tongue).clean().translate(V(r_mouth, 0, 0))
    hole = cq.Workplane("YZ").workplane(offset=r_mouth - 0.4 * d).center(0, z_c).slot2D(w + 0.5, h + 0.5).extrude(30.0).val()
    return s.rotate(Z0, ZAX, face_deg), hole.rotate(Z0, ZAX, face_deg)


def _button(P, x, z_top):
    d, t = P["button_d"], P["button_t"]
    b = cq.Workplane("XY").workplane(offset=z_top - t).center(x, 0).circle(d / 2).extrude(t)
    b = b.faces(">Z").edges().fillet(0.35).val()
    dish_r = 60.0                                               # shallow dish for the fingertip
    dish = cq.Solid.makeSphere(dish_r, V(x, 0, z_top + dish_r - 0.35), ZAX)
    return b.cut(dish)


def _pcb(P, D):
    L, w, t = P["pcb_l"], P["pcb_w"], P["pcb_t"]
    z0 = D["z_top_plate_top"] + P["pcb_standoff"]
    s = cq.Workplane("XY").workplane(offset=z0).rect(L, w).extrude(t).edges("|Z").fillet(2.0).val()
    D["pcb_z"] = (z0, z0 + t)
    return s


def _light_parts(P, segs, n_on):
    """Split light-pipe segments into (lit, unlit) compounds for the renders (n_on lit = speed indicator)."""
    on = cq.Compound.makeCompound(segs[:n_on]) if n_on > 0 else None
    off = cq.Compound.makeCompound(segs[n_on:]) if n_on < len(segs) else None
    return on, off


def _light_specs(P, on, off, z_ex, label):
    out = []
    if on is not None:
        out.append(PartSpec("light_on", on, "light_warm", "lightpipe", "module", "puck", (0, 0, z_ex), P["rho_lightpipe"],
                            label=label + " (lit segments)"))
    if off is not None:
        out.append(PartSpec("light_off", off, "light_off", "white", "module", "puck", (0, 0, z_ex), P["rho_lightpipe"],
                            label=label + " (unlit segment)"))
    return out



def build_handle_pill(P, D):
    """Pill handle: horizontal capsule grip on a recessed neck (9 mm, fingertips hook under the grip).
    Top face: flush push button + three-segment light bar (speed indicator).  USB-C in the neck's +x end,
    under the grip's overhang.  No light band under the grip (the neck is a plain shadow)."""
    L, W, H, wall = P["pill_len"], P["pill_w"], P["pill_h"], P["pill_wall"]
    inset, zc = P["pill_neck_inset"], D["z_cap_top"]
    zg0 = zc + P["pill_neck_h"]
    zg1 = zg0 + H
    capfill = _cap_outer_solid(P, D)
    grip_outer = _stadium(L, W, zg0, zg1, P["pill_top_r"], P["pill_bot_r"])
    neck_outer = _stadium(L - 2 * inset, W - 2 * inset, zc - 8.0, zg0 + 0.6)
    envelope = grip_outer.fuse(neck_outer).clean()
    cavity = _stadium(L - 2 * wall, W - 2 * wall, zg0 + wall, zg1 - wall,
                      max(P["pill_top_r"] - wall, 0.5), max(P["pill_bot_r"] - wall, 0.5))
    passage = _stadium(L - 2 * inset - 2 * wall, W - 2 * inset - 2 * wall, zc - 9.0, zg0 + wall + 0.5)
    cl, r = P["pill_cell_len"], P["cell_d"] / 2
    z_axis = zg0 + wall + 0.5 + r
    cell = _cell(P, cl, -cl / 2 - P["pill_cell_shift_x"], z_axis)
    end = 1 if P["pill_usb_end"] >= 0 else -1
    z_usb = zc + 0.55 * P["pill_neck_h"]
    usb, usb_hole = _usb_c(P, (L - 2 * inset) / 2 - 0.3, z_usb, 0.0 if end > 0 else 180.0)
    pocket = cylinder(P["button_d"] / 2 + P["button_gap"], zg1 - P["button_t"] - 0.1, zg1 + 2, 0.0, 0)
    button = _button(P, 0.0, zg1)
    # three-segment light bar on the top face, beside the button (towards -x, away from the USB end)
    sl, sg = P["pill_light_seg"]
    w_l, dep = P["grip_light_w"], 1.5
    x = P["button_d"] / 2 + P["button_gap"] + 3.0
    segs = []
    for i in range(3):
        seg = _stadium(sl, w_l, zg1 - dep, zg1).translate(V(-end * (x + sl / 2), 0, 0))
        segs.append(seg)
        x += sl + sg
    housing = envelope.cut(cavity, passage, usb_hole, pocket, capfill, *segs).clean()
    D["handle_opening"] = lambda P, D: _stadium(L - 2 * inset - 2 * wall - 2.0, W - 2 * inset - 2 * wall - 2.0,
                                                 zc - 10.0, zc + 5.0)
    room_h = H - 2 * wall - P["cell_d"]
    z_in = cap_z(P, D, hypot(P["pcb_l"] / 2, P["pcb_w"] / 2), -P["shell_wall"])
    pcb = _pcb(P, D)
    checks = [
        ("PCB under the cell inside the grip (cavity %.1f wide, %.1f spare height)" % (W - 2 * wall, room_h),
         "fits" if (P["pcb_w"] <= W - 2 * wall - 1.0 and room_h >= P["pcb_t"] + 1.0) else "no", "",
         "info: PCB is modelled in the cap cavity under the neck", True),
        ("PCB top to cap inner skin (at PCB corner)", z_in - D["pcb_z"][1], "mm", ">= 0.8", z_in - D["pcb_z"][1] >= 0.8),
        ("finger height under the pill grip (crown to grip underside)", zg0 - zc, "mm", "info (>= 9 asked)", zg0 - zc >= 9 - 1e-9),
        ("radial undercut grip / neck (each side)", inset, "mm", "info", True),
    ]
    D["handle"] = dict(kind="pill", z_top=zg1, z_head=(zg0, zg1), envelope=envelope, cell=cell, cell_len=cl, checks=checks)
    z_ex = 330.0
    on, off = _light_parts(P, segs, P["grip_light_on"])
    return [
        PartSpec("pcb", pcb, "pcb", "pcb", "module", "puck", (0, 0, z_ex - 60), P["rho_pcb"], label="PCB (charger, driver, LEDs)"),
        PartSpec("handle_housing", housing, "shell_graphite", "black", "module", "puck", (0, 0, z_ex), P["rho_shell"], label="Handle housing (pill grip + neck)"),
        PartSpec("usb_c", usb, "steel", "steel", "module", "puck", (0, 0, z_ex - 20), None, fixed_mass=P["usb_mass_g"], label="USB-C receptacle"),
        PartSpec("cell_18650", cell, "cell", "cell", "module", "puck", (0, 0, z_ex + 44), None, fixed_mass=P["pill_cell_mass_g"], label="18650 Li-ion cell"),
        PartSpec("button", button, "satin_graphite", "satin", "module", "puck", (0, 0, z_ex + 60), P["rho_shell"], label="Push button"),
    ] + _light_specs(P, on, off, z_ex + 56, "Speed light bar")


def build_handle_grip(P, D):
    """Default handle (V2b): round grip head on a slim neck - the handle you lift the lid by.
    Head dia grip_d x grip_h; neck grip_neck_d x grip_neck_h gives >= 10 mm radial undercut and >= 12 mm
    finger height.  Top face: flush round push button + three-segment light ring (speed indicator).
    Inside the head: 18650 crosswise above a round PCB.  USB-C in the neck at the back."""
    Rk, H, wall = P["grip_d"] / 2, P["grip_h"], P["grip_wall"]
    rn, zc = P["grip_neck_d"] / 2, D["z_cap_top"]
    zg0 = zc + P["grip_neck_h"]
    zg1 = zg0 + H
    capfill = _cap_outer_solid(P, D)
    outer = Profile("grip").pt(0, zg0).pt(Rk, zg0, P["grip_bot_r"]).pt(Rk, zg1, P["grip_top_r"]).pt(0, zg1)
    inner = Profile("grip_cavity").pt(0, zg0 + wall).pt(Rk - wall, zg0 + wall, max(P["grip_bot_r"] - wall, 0.5))
    inner.pt(Rk - wall, zg1 - wall, max(P["grip_top_r"] - wall, 0.5)).pt(0, zg1 - wall)
    grip_outer = outer.revolve()
    neck_outer = cylinder(rn, zc - 8.0, zg0 + 0.6)
    envelope = grip_outer.fuse(neck_outer).clean()
    passage = cylinder(rn - wall - 0.5, zc - 9.0, zg0 + wall + 0.5)
    cl, r = P["grip_cell_len"], P["cell_d"] / 2
    z_pcb0 = zg0 + wall + P["grip_pcb_gap"]
    pcb = cylinder(P["grip_pcb_d"] / 2, z_pcb0, z_pcb0 + P["grip_pcb_t"])
    D["pcb_z"] = (z_pcb0, z_pcb0 + P["grip_pcb_t"])
    z_axis = z_pcb0 + P["grip_pcb_t"] + P["grip_cell_gap"] + r
    cell = _cell(P, cl, -(cl - 1.0) / 2, z_axis)                 # can body centred; the + button pokes 1 mm further
    z_usb = zc + 0.5 * P["grip_neck_h"]
    usb, usb_hole = _usb_c(P, rn - 0.3, z_usb, P["grip_usb_deg"])
    # flush push button (centre of the top face), very shallow dish
    rb, bt = P["grip_button_d"] / 2, P["grip_button_t"]
    pocket = cylinder(rb + P["grip_button_gap"], zg1 - bt - 0.1, zg1 + 2)
    button = cq.Workplane("XY").workplane(offset=zg1 - bt).circle(rb).extrude(bt).faces(">Z").edges().fillet(0.3).val()
    dish = 0.35
    Rd = (rb * rb + dish * dish) / (2 * dish)
    button = button.cut(cq.Solid.makeSphere(Rd, V(0, 0, zg1 - dish + Rd), ZAX))
    # three-segment light ring on the top face
    rl0, rl1 = P["grip_light_d"] / 2 - P["grip_light_w"] / 2, P["grip_light_d"] / 2 + P["grip_light_w"] / 2
    gap = P["grip_light_gap_deg"]
    seg_centres = [270.0, 30.0, 150.0]                     # first lit segment faces the front (-y)
    segs = [sector(rl0, rl1, zg1 - P["grip_light_depth"], zg1, a, 120.0 - gap) for a in seg_centres]
    housing = envelope.cut(inner.revolve(), passage, usb_hole, pocket, capfill, *segs).clean()
    D["handle_opening"] = lambda P, D: cylinder(rn - wall - 1.5, zc - 10.0, zc + 5.0)
    # handle-specific checks
    zz = D["pcb_z"]
    rf_in = max(P["grip_bot_r"] - wall, 0.5)
    def r_inner(z):                                        # head inner wall radius at height z (bottom fillet)
        zc_f = zg0 + wall + rf_in
        if z >= zc_f:
            return Rk - wall
        return Rk - wall - rf_in + sqrt(max(rf_in ** 2 - (zc_f - z) ** 2, 0.0))
    pcb_clear = min(r_inner(zz[0]), r_inner(zz[1])) - P["grip_pcb_d"] / 2
    h_finger = zg0 - cap_z(P, D, rn)
    checks = [
        ("round PCB (dia %.0f) to head inner wall" % P["grip_pcb_d"], pcb_clear, "mm", ">= 0.5", pcb_clear >= 0.5),
        ("cell top to light pipe / button underside", (zg1 - max(P["grip_light_depth"], bt)) - (z_axis + r), "mm", ">= 0.2",
         (zg1 - max(P["grip_light_depth"], bt)) - (z_axis + r) >= 0.2),
        ("radial undercut head / neck (finger hook)", Rk - rn, "mm", ">= 10", Rk - rn >= 10 - 1e-9),
        ("finger height under the head (at the neck)", h_finger, "mm", ">= 12", h_finger >= 12 - 1e-9),
        ("light ring mean diameter / width", "%.1f / %.1f" % (P["grip_light_d"], P["grip_light_w"]), "mm", "44-48 / about 2.5", True),
    ]
    D["handle"] = dict(kind="grip", z_top=zg1, z_head=(zg0, zg1), envelope=envelope, cell=cell, cell_len=cl, checks=checks)
    z_ex = 330.0
    on, off = _light_parts(P, segs, P["grip_light_on"])
    return [
        PartSpec("pcb", pcb, "pcb", "pcb", "module", "puck", (0, 0, z_ex - 10), P["rho_pcb"], label="PCB (round, charger, driver, LEDs)"),
        PartSpec("handle_housing", housing, "shell_graphite", "black", "module", "puck", (0, 0, z_ex), P["rho_shell"], label="Grip housing (head + neck)", profiles=[outer]),
        PartSpec("usb_c", usb, "steel", "steel", "module", "puck", (0, 0, z_ex - 25), None, fixed_mass=P["usb_mass_g"], label="USB-C receptacle"),
        PartSpec("cell_18650", cell, "cell", "cell", "module", "puck", (0, 0, z_ex + 30), None, fixed_mass=P["pill_cell_mass_g"], label="18650 Li-ion cell"),
        PartSpec("button", button, "satin_graphite", "satin", "module", "puck", (0, 0, z_ex + 62), P["rho_shell"], label="Push button (flush, top face)"),
    ] + _light_specs(P, on, off, z_ex + 55, "Speed light ring")


HANDLE_BUILDERS = {"grip": build_handle_grip, "pill": build_handle_pill}


# =====================================================================================================
# 6. REGISTRY
# =====================================================================================================
@dataclass
class PartSpec:
    name: str
    shape: object                 # cadquery Shape (None until built when a builder is given)
    render_mat: str               # material name in render_scene.py
    viewer_mat: str               # material name in the web viewer
    group: str                    # viewer group: context | dome | module
    subassy: str                  # mass roll-up: context | dome | filter | puck
    explode: tuple                # explode vector (mm)
    density: object               # g/cm3 or None when fixed_mass is used
    fixed_mass: object = None     # g
    label: str = ""
    profiles: list = field(default_factory=list)   # revolved half-section outlines (Profile or [(r, z)])
    builder: object = None
    stl_tol: object = None        # per-part override of the fine linear deflection
    viewer_tol: object = None     # per-part override of the viewer linear deflection (tol, ang)
    notes: str = ""


def registry(P):
    """Static part table: name, builder, render material, viewer material, viewer group, mass sub-assembly,
    explode vector (mm), density (g/cm3)."""
    S, st, sil = PartSpec, P["rho_steel"], P["rho_silicone"]
    return [
        # ---- context (not part of the product)
        S("pan", None, "pan_iron", "pan", "context", "context", (0, 0, -70), P["rho_cast_iron"], builder=build_pan, label="Pan (context)"),
        S("pan_handle", None, "pan_iron", "pan", "context", "context", (0, 0, -70), P["rho_cast_iron"], builder=build_pan_handle, label="Pan handle (context)"),
        S("steak", None, "food", "food", "context", "context", (0, 0, -70), P["rho_food"], builder=build_steak, label="Steak (context)"),
        # ---- dome assembly (dishwasher safe, permanently assembled)
        S("glass", None, "glass", "glass", "dome", "dome", (0, 0, 0), P["rho_glass"], builder=build_glass, label="Glass dome", stl_tol=0.008),
        S("rim", None, "silicone_warm", "silicone_warm", "dome", "dome", (0, 0, -30), sil, builder=build_rim, label="Silicone rim (slim, stepped)",
          viewer_tol=(0.35, 0.5)),
        S("gasket_top", None, "silicone_dark", "silicone", "dome", "dome", (0, 0, 10), sil, builder=build_gasket_top, label="Top gasket"),
        S("collar", None, "steel_black_pvd", "graphite", "dome", "dome", (0, 0, 22), st, builder=build_collar, label="Collar (flange + sleeve, 0.4 mm, black PVD)"),
        S("gasket_bottom", None, "silicone_dark", "silicone", "dome", "dome", (0, 0, -14), sil, builder=build_gasket_bottom, label="Bottom gasket"),
        S("clamp_ring", None, "steel_brushed", "steel", "dome", "dome", (0, 0, -26), st, builder=build_clamp_ring, label="Clamp ring (0.5 mm)"),
        S("deflector", None, "steel_brushed", "steel", "dome", "dome", (0, 0, -40), st, builder=build_deflector, label="Deflector ring + posts (0.5 mm)"),
        # ---- basket + filter (lift out)
        S("basket", None, "steel_brushed", "steel", "module", "filter", (0, 0, 66), st, builder=build_basket, label="Basket (perforated band, solid tray)",
          viewer_tol=(0.8, 0.9)),
        S("mesh_sleeve", None, "steel_mesh", "steel_dark", "module", "filter", (0, 0, 112), st * 0.35, builder=build_mesh_sleeve, label="Mesh sleeve",
          notes="density = 35 % of solid steel (woven mesh)"),
        S("cart_pleats_carbon", None, "carbon", "carbon", "module", "filter", (0, 0, 124), None, builder=build_cart_pleats_carbon, label="Pleated media (carbon-loaded part)"),
        S("cart_pleats", None, "filter_white", "filter", "module", "filter", (0, 0, 124), None, builder=build_cart_pleats, label="Pleated media"),
        S("cart_frame", None, "graphite", "graphite", "module", "filter", (0, 0, 160), None, builder=build_cart_frame, label="Cartridge frame (charcoal: reads as shadow through the intake gap)"),
        S("cart_gasket", None, "silicone_dark", "silicone", "module", "filter", (0, 0, 170), sil, builder=build_cart_gasket, label="Cartridge gasket"),
        S("cart_pull_tab", None, "accent", "silicone_grey", "module", "filter", (0, 0, 170), sil, builder=build_cart_pull_tab, label="Pull tab"),
        # ---- puck (twists off)
        S("shell_lower", None, "shell_graphite", "black", "module", "puck", (0, 0, 186), P["rho_shell"], builder=build_shell_lower, label="Pebble, lower ring"),
        S("vent_lip_lower", None, "interior_dark", "black", "module", "puck", (0, 0, 196), P["rho_shell"], builder=build_vent_lip_lower, label="Vent lip insert, lower (dark)"),
        S("fan_deck", None, "graphite", "graphite", "module", "puck", (0, 0, 206), P["rho_pa66gf"], builder=build_fan_deck, label="Fan deck (bellmouth, bayonet hooks)"),
        S("struts", None, "graphite", "graphite", "module", "puck", (0, 0, 214), P["rho_pa66gf"], builder=build_struts, label="Struts (recessed, bridge the exhaust slot)"),
        S("impeller", None, "fan_grey", "fan", "module", "puck", (0, 0, 232), P["rho_pa66gf"], builder=build_impeller, label="Impeller (backward-curved)"),
        S("motor", None, "copper", "copper", "module", "puck", (0, 0, 250), None, fixed_mass=P["motor_mass_g"], builder=build_motor, label="Motor"),
        S("top_plate", None, "graphite", "graphite", "module", "puck", (0, 0, 262), P["rho_pa66gf"], builder=build_top_plate, label="Top plate"),
        S("vent_lip_upper", None, "interior_dark", "black", "module", "puck", (0, 0, 284), P["rho_shell"], builder=build_vent_lip_upper, label="Vent lip insert, upper (dark)"),
        S("shell_cap", None, "shell_graphite", "black", "module", "puck", (0, 0, 300), P["rho_shell"], builder=build_shell_cap, label="Pebble, upper cap"),
    ]


def build_all(P, verbose=True):
    """Build every part.  Returns (parts, D)."""
    D = derive(P)
    parts = registry(P)
    # the handle is built first: it defines the opening in the cap and the handle metrics
    t0 = time.time()
    handle_parts = HANDLE_BUILDERS[P["handle"]](P, D)
    if verbose:
        print(f"  handle[{P['handle']}] built in {time.time() - t0:.1f} s")
    order = ["glass", "rim", "pan", "pan_handle", "steak"]        # pan needs the rim underside, steak needs the pan
    todo = sorted(parts, key=lambda s: order.index(s.name) if s.name in order else 99)
    for spec in todo:
        t0 = time.time()
        shape, profs = spec.builder(P, D)
        spec.shape, spec.profiles = shape, profs
        if verbose:
            print(f"  {spec.name:20s} built in {time.time() - t0:5.1f} s   V = {shape.Volume() / 1000:8.2f} cm3")
    parts += handle_parts
    for s in parts:
        assert s.shape is not None and s.shape.isValid(), f"{s.name}: invalid shape"
        assert s.shape.Volume() > 0, f"{s.name}: empty shape"
    return parts, D


# =====================================================================================================
# 7. checks, mass table, exports, CLI
# =====================================================================================================
LID_SUBASSY = ("dome", "filter", "puck")
CART_ENVELOPE_PARTS = ("cart_frame", "cart_pleats", "cart_pleats_carbon")
SUBASSY_LABEL = {"dome": "dome assembly (glass, rim, collar stack, deflector)",
                 "filter": "basket + mesh sleeve + cartridge (lift out)",
                 "puck": "module that twists off (puck + handle)",
                 "context": "context (pan, food) - not part of the product"}


def mass_table(P, D, parts):
    """Volume / density / mass per part and sub-assembly totals."""
    rows = []
    env_v = pi * P["cart_frame_r_out"] ** 2 * (P["cart_z_top"] - P["cart_z_bot"]) / 1000.0      # cm3
    cart_mass = P["rho_filter"] * env_v
    cart_solid = sum(s.shape.Volume() for s in parts if s.name in CART_ENVELOPE_PARTS) / 1000.0
    for s in parts:
        v = s.shape.Volume() / 1000.0
        if s.name in CART_ENVELOPE_PARTS:
            m, rho, how = cart_mass * v / cart_solid, cart_mass / cart_solid, "envelope"
        elif s.fixed_mass is not None:
            m, rho, how = s.fixed_mass, None, "fixed"
        else:
            m, rho, how = v * s.density, s.density, "volume"
        rows.append(dict(name=s.name, label=s.label, subassy=s.subassy, volume_cm3=round(v, 3),
                         density_g_cm3=None if rho is None else round(rho, 3), mass_g=round(m, 2), basis=how))
    tot = {k: round(sum(r["mass_g"] for r in rows if r["subassy"] == k), 1) for k in ("dome", "filter", "puck", "context")}
    totals = {
        "a_module_twist_off_g": tot["puck"],
        "a2_module_incl_basket_and_cartridge_g": round(tot["puck"] + tot["filter"], 1),
        "basket_and_cartridge_g": tot["filter"],
        "b_dome_assembly_g": tot["dome"],
        "b2_dome_assembly_incl_basket_g": round(tot["dome"] + sum(r["mass_g"] for r in rows if r["name"] in ("basket", "mesh_sleeve")), 1),
        "c_whole_lid_g": round(tot["dome"] + tot["filter"] + tot["puck"], 1),
        "context_pan_and_food_g": tot["context"],
        "cartridge_envelope_cm3": round(env_v, 1),
        "cartridge_frame_plus_media_g": round(cart_mass, 1),
    }
    return dict(handle=P["handle"], parts=rows, totals=totals)


def format_mass_table(mt):
    L = ["MASS TABLE  (handle = %s)" % mt["handle"],
         "%-20s %-8s %11s %10s %9s  %s" % ("part", "subassy", "volume cm3", "rho g/cm3", "mass g", "basis"),
         "-" * 74]
    for sub in ("dome", "filter", "puck", "context"):
        for r in mt["parts"]:
            if r["subassy"] != sub:
                continue
            rho = "   fixed" if r["density_g_cm3"] is None else "%8.3f" % r["density_g_cm3"]
            L.append("%-20s %-8s %11.2f %10s %9.1f  %s" % (r["name"], r["subassy"], r["volume_cm3"], rho, r["mass_g"], r["basis"]))
        L.append("-" * 74)
    t = mt["totals"]
    L += ["(a) module that twists off (puck + handle) ............ %7.1f g" % t["a_module_twist_off_g"],
          "    basket + mesh sleeve + cartridge (lift out) ....... %7.1f g" % t["basket_and_cartridge_g"],
          "    (a) incl. basket and cartridge .................... %7.1f g" % t["a2_module_incl_basket_and_cartridge_g"],
          "(b) dome assembly (glass, rim, collar stack) .......... %7.1f g" % t["b_dome_assembly_g"],
          "    (b) incl. basket + mesh sleeve (dishwasher load) .. %7.1f g" % t["b2_dome_assembly_incl_basket_g"],
          "(c) whole lid ......................................... %7.1f g" % t["c_whole_lid_g"],
          "    context: pan + steak .............................. %7.1f g" % t["context_pan_and_food_g"],
          "note: cartridge frame + media = %.2f g/cm3 x %.1f cm3 envelope = %.1f g, split pro rata"
          % (0.0 if not t["cartridge_envelope_cm3"] else t["cartridge_frame_plus_media_g"] / t["cartridge_envelope_cm3"],
             t["cartridge_envelope_cm3"], t["cartridge_frame_plus_media_g"])]
    return "\n".join(L)


def interference_report(parts, vol_tol=0.02):
    """Pairwise boolean intersection of all parts whose bounding boxes overlap.  Returns [(a, b, mm3)]."""
    out = []
    bbs = [s.shape.BoundingBox() for s in parts]
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            a, b = bbs[i], bbs[j]
            if (a.xmin > b.xmax - 1e-6 or b.xmin > a.xmax - 1e-6 or a.ymin > b.ymax - 1e-6 or b.ymin > a.ymax - 1e-6
                    or a.zmin > b.zmax - 1e-6 or b.zmin > a.zmax - 1e-6):
                continue
            try:
                v = parts[i].shape.intersect(parts[j].shape).Volume()
            except Exception:  # noqa
                v = float("nan")
            if not (v <= vol_tol):
                out.append((parts[i].name, parts[j].name, v))
    return out


def run_checks(P, D, parts, interference=True):
    """Sanity checks.  Returns (rows, failures); rows = [(name, value, unit, requirement, ok)]."""
    by = {s.name: s for s in parts}
    G = D["glass"]
    rows = []

    def add(name, value, unit="", req="", ok=True):
        rows.append((name, value, unit, req, bool(ok)))

    Q = P["q_nominal_lps"]
    vel = lambda mm2: Q * 1e-3 / (mm2 * 1e-6)                                   # noqa: E731  m/s

    # ---- geometry of the glass / seat
    slope_hole = math.degrees(math.atan(-G.slope(G.rh + 1e-3)))
    add("glass sphere radius (outer)", G.R, "mm", "info (V2b: edge r 135, 40 mm drop)")
    add("glass slope at hole edge", slope_hole, "deg", "info (0 would be a flat seat)")
    add("glass slope at glass edge", math.degrees(math.atan(-G.slope(G.re - 1e-3))), "deg", "info")
    add("NOMINAL clamp stack vs glass (negative = intersects glass)", D["seat_conflict"], "mm", ">= 0 for the provisional numbers to fit",
        D["seat_conflict"] >= -1e-9 or P["seat_auto_fit"])
    add("seat auto-fit: under-glass stack lowered by", -D["seat_shift"], "mm", "info (0 = provisional z values used)")
    add("top gasket thickness inner / outer", "%.2f / %.2f" % D["gasket_top_t"], "mm", ">= 0.8", min(D["gasket_top_t"]) >= 0.8)
    add("bottom gasket thickness inner / outer", "%.2f / %.2f" % D["gasket_bot_t"], "mm", ">= 0.8", min(D["gasket_bot_t"]) >= 0.8)
    add("glass hole to sleeve radial clearance", G.rh - (P["collar_r_in"] + P["collar_sleeve_t"]), "mm", ">= 1.0",
        G.rh - (P["collar_r_in"] + P["collar_sleeve_t"]) >= 1.0)

    # ---- 1 cartridge in basket
    r_basket_in = P["basket_r_out"] - P["basket_wall"]
    clr = r_basket_in - P["cart_frame_r_out"]
    add("cartridge radial clearance in basket", clr, "mm", ">= 0.7", clr >= 0.7 - 1e-9)
    add("mesh sleeve radial clearance in basket", r_basket_in - P["sleeve_r_out"], "mm", ">= 0.1", r_basket_in - P["sleeve_r_out"] >= 0.1 - 1e-9)
    seat_gap = P["cart_z_bot"] - (P["sleeve_z_top"] + P["sleeve_hem_h"])
    add("cartridge seat gap above mesh-sleeve hem", seat_gap, "mm", "= 0 (cartridge stands on the hem)", abs(seat_gap) < 1e-6)
    add("cartridge gasket to fan deck gap", P["deck_z0"] - D["cart_gasket_top"], "mm", "= 0 (sealed)", abs(P["deck_z0"] - D["cart_gasket_top"]) < 1e-6)
    add("hanger tab seat: tab underside - rest lug top", P["basket_z_top"] - (P["lug_z0"] + P["lug_t"]), "mm", "= 0",
        P["lug_n"] == 0 or abs(P["basket_z_top"] - (P["lug_z0"] + P["lug_t"])) < 1e-6)

    # ---- 2 make-up air path
    r_sl, r_b = P["collar_r_in"], P["basket_r_out"]
    A_ann = pi * (r_sl ** 2 - r_b ** 2)
    tab_block = P["basket_tab_n"] * radians(P["basket_tab_deg"]) / 2 * (min(P["basket_tab_r_out"], r_sl) ** 2 - r_b ** 2)
    lug_block = (P["lug_n"] * radians(P["lug_bayonet_deg"]) / 2 * (r_sl ** 2 - (r_sl - P["lug_depth"]) ** 2)) if P["lug_n"] else 0.0
    hook_block = P["hook_n"] * radians(P["hook_deg"]) / 2 * (P["hook_r_out"] ** 2 - P["hook_r_in"] ** 2)
    A_ann_net = A_ann - tab_block - max(lug_block, hook_block)
    add("annulus area collar sleeve / basket (gross)", A_ann / 100, "cm2", "info")
    add("annulus net of tabs + lugs/hooks", A_ann_net / 100, "cm2", ">= air-wash slot throat", A_ann_net >= 2 * pi * (r_sl + P["collar_sleeve_t"]) * P["airwash_gap"])
    h_in = P["deck_z0"] - D["z_flange_top"]
    A_in = 2 * pi * P["puck_r"] * h_in
    A_in_throat = 2 * pi * r_sl * h_in
    add("intake shadow gap height", h_in, "mm", "info")
    add("intake gap area at puck edge (r = %.0f)" % P["puck_r"], A_in / 100, "cm2", ">= 20", A_in >= 2000)
    add("collar flange inside the puck footprint (flange r / puck r)", "%.1f / %.1f" % (P["collar_flange_r_out"], P["puck_r"]), "mm",
        "flange r <= 60 and < puck r", P["collar_flange_r_out"] <= 60 + 1e-9 and P["collar_flange_r_out"] < P["puck_r"])
    add("top gasket hidden under the flange lip (gasket r_out / lip inner r)", "%.1f / %.1f" % (P["gasket_top_r_out"], P["collar_flange_r_out"] - P["collar_flange_t"]),
        "mm", "gasket inside the lip", P["gasket_top_r_out"] <= P["collar_flange_r_out"] - P["collar_flange_t"] - 0.2)
    add("intake throat at collar bore (r = %.1f)" % r_sl, A_in_throat / 100, "cm2", "info")
    gap = P["airwash_gap"]
    A_aw_exit = 2 * pi * P["clamp_r_out"] * gap
    A_aw_posts = 2 * pi * P["post_r"] * gap - P["post_n"] * P["post_d"] * gap
    A_aw_throat = 2 * pi * (r_sl + P["collar_sleeve_t"]) * gap
    add("air-wash slot area at exit (r = %.0f)" % P["clamp_r_out"], A_aw_exit / 100, "cm2", "info")
    add("air-wash slot net at post circle", A_aw_posts / 100, "cm2", "info")
    add("air-wash slot throat at sleeve OD", A_aw_throat / 100, "cm2", "info (smallest section of the make-up path)")
    A_leak = pi * (P["deflector_r_in"] ** 2 - r_b ** 2)
    add("leak gap deflector ID / basket", A_leak / 100, "cm2", "< 25 % of slot throat (short-circuit to band)", A_leak < 0.25 * A_aw_throat)
    z_exit_glass = G.z_at(P["clamp_r_out"], -P["glass_t"])
    add("glass underside above slot roof at exit", z_exit_glass - D["z_clamp_bot"], "mm", "> 0 (jet meets the descending glass)", z_exit_glass > D["z_clamp_bot"])

    # ---- 3 fume path
    add("perforated band open area (%d holes d %.1f)" % (P["band_rows"] * P["band_holes_per_row"], P["band_hole_d"]), D["band_open_mm2"] / 100, "cm2", "info")
    add("perforated band open fraction", 100 * D["band_open_mm2"] / D["band_area_mm2"], "%", "info")
    add("pleated media area", D["pleat_media_area_m2"] * 1e4, "cm2", "info")
    add("cartridge face area (r <= %.1f)" % P["cart_frame_r_in"], pi * P["cart_frame_r_in"] ** 2 / 100, "cm2", "info")
    A_bell = pi * P["bellmouth_r"] ** 2
    hub_c = (P["imp_hub_r"] - P["imp_hub_nose_r"], P["imp_hub_z0"] + P["imp_hub_nose_r"])       # centre of the hub nose round
    sh = (P["imp_shroud_r_in"], P["imp_shroud_z0"] + P["imp_shroud_t"])
    gap_eye = hypot(sh[0] - hub_c[0], sh[1] - hub_c[1]) - P["imp_hub_nose_r"]
    A_eye = pi * (sh[0] + hub_c[0] + P["imp_hub_nose_r"] * (sh[0] - hub_c[0]) / (gap_eye + P["imp_hub_nose_r"])) * gap_eye
    A_blade_in = 2 * pi * P["imp_blade_r_in"] * (P["imp_back_z0"] - P["imp_shroud_z0"] - P["imp_shroud_t"])
    add("bellmouth throat area", A_bell / 100, "cm2", "info")
    add("impeller eye throat (hub nose to shroud lip)", A_eye / 100, "cm2", "info (smallest section of the fume path)")
    add("impeller blade inlet area", A_blade_in / 100, "cm2", "info")
    h_ex = P["exhaust_z1"] - P["exhaust_z0"]
    h_perp = h_ex * cos(radians(P["slot_jet_deg"]))
    A_ex = 2 * pi * P["slot_lip_r_in"] * h_perp                     # smallest section: inner edge of the vent lips
    A_ex_ref = 1732.0                                                # V2 draft: slot minus struts at the shell inner wall
    r_st_out = P["puck_r"] - P["strut_recess"]
    r_st_in = r_st_out - P["strut_depth"]
    A_ex_st = 2 * pi * (0.5 * (r_st_in + r_st_out)) * h_perp - P["strut_n"] * P["strut_w"] * h_perp
    add("exhaust slot height (vertical / normal to the %.0f deg jet)" % P["slot_jet_deg"], "%.1f / %.2f" % (h_ex, h_perp), "mm", "about 5", True)
    add("exhaust slot area at the vent-lip inner edge (r = %.1f)" % P["slot_lip_r_in"], A_ex / 100, "cm2",
        "within 10 %% of V2 (%.1f)" % (A_ex_ref / 100), abs(A_ex / A_ex_ref - 1) <= 0.10)
    add("exhaust area at the strut circle, same slot height, minus struts", A_ex_st / 100, "cm2", "info (the diffuser is taller there)")
    add("jet angle above horizontal (both lips sloped)", P["slot_jet_deg"], "deg", "10-15", 10 <= P["slot_jet_deg"] <= 15)
    add("strut recess behind the puck surface", P["strut_recess"], "mm", ">= 6", P["strut_recess"] >= 6 - 1e-9)
    add("exhaust slot within impeller outlet height", "%.1f..%.1f in %.1f..%.1f" % (P["exhaust_z0"], P["exhaust_z1"], P["imp_shroud_z0"], P["imp_back_z0"]),
        "mm", "slot inside blade span", P["exhaust_z0"] - (P["puck_r"] - P["slot_lip_r_in"]) * tan(radians(P["slot_jet_deg"])) >= P["imp_shroud_z0"]
        and P["exhaust_z1"] <= P["imp_back_z0"] + P["imp_back_t"])
    add("impeller tip to strut circle clearance", r_st_in - P["imp_r"], "mm", ">= 8 (vaneless diffuser)", r_st_in - P["imp_r"] >= 8)
    add("shroud / inlet-lip running clearance", P["imp_shroud_z0"] - P["bellmouth_lip_top"], "mm", ">= 0.5", P["imp_shroud_z0"] - P["bellmouth_lip_top"] >= 0.5 - 1e-9)
    add("back-plate / top-plate running clearance", P["top_plate_z0"] - P["imp_back_z0"] - P["imp_back_t"], "mm", ">= 0.6",
        P["top_plate_z0"] - P["imp_back_z0"] - P["imp_back_t"] >= 0.6 - 1e-9)
    for nm, a in (("perforated band", D["band_open_mm2"]), ("impeller eye", A_eye), ("exhaust slot", A_ex),
                  ("annulus (net)", A_ann_net), ("air-wash slot throat", A_aw_throat)):
        add("velocity at %.1f L/s through %s" % (Q, nm), vel(a), "m/s", "info")
    add("media face velocity at %.1f L/s" % Q, 100 * Q * 1e-3 / D["pleat_media_area_m2"], "cm/s", "info")

    # ---- 4 handle / electronics
    H = D["handle"]
    wall = H["cell"].distance(H["envelope"].Shells()[0])
    add("cell to handle outer surface (min wall)", wall, "mm", ">= 1.5", wall >= 1.5)
    for row in H["checks"]:
        add(*row)
    clr = by["top_plate"].shape.distance(by["shell_cap"].shape)
    add("top plate edge to the pebble's inner skin (10 mm top fillet)", clr, "mm", ">= 0.5", clr >= 0.5)

    # ---- 5 overall
    lid = [s for s in parts if s.subassy in LID_SUBASSY]
    z_hi = max(s.shape.BoundingBox().zmax for s in lid)
    z_lo_mod = min(by[n].shape.BoundingBox().zmin for n in ("basket", "deflector", "mesh_sleeve"))
    z_lo = min(s.shape.BoundingBox().zmin for s in lid)
    add("overall height above glass (z = 0 at hole edge)", z_hi, "mm", "info")
    add("puck height above glass (cap top)", D["z_cap_top"], "mm", "info")
    add("depth below glass top (basket tray underside)", -z_lo_mod, "mm", "info")
    add("depth below glass underside at hole", G.z_at(G.rh, -P["glass_t"]) - z_lo_mod, "mm", "info")
    add("overall lid height (rim underside to handle top)", z_hi - z_lo, "mm", "info")
    zh0, zh1 = H["z_head"]
    add("puck: base / slot / top (z)", "%.1f / %.1f-%.1f / %.1f" % (P["deck_z0"], P["exhaust_z0"], P["exhaust_z1"], D["z_cap_top"]), "mm", "info")
    add("handle head underside / top (z)", "%.1f / %.1f" % (zh0, zh1), "mm", "info")
    add("overall lid diameter", 2 * P["rim_r_out"], "mm", "info")
    add("glass diameter", 2 * G.re, "mm", "info")
    ri = D["rim_info"]
    for rb in ri["ribs"]:
        add("rim rib r = %.0f: tip z, land starts at r" % rb["r"], "%.2f / %.1f" % (rb["tip_z"], rb["land_r"]), "mm", "info", True)
    m_rim = by["rim"].shape.Volume() / 1000 * P["rho_silicone"]
    add("silicone rim mass", m_rim, "g", "<= 120", m_rim <= 120)
    add("pan rim contact height (z of pan rim top)", D["pan_rim_z"], "mm", "info")
    h_floor = P["basket_z_bot"] - D["pan_floor_z"]
    add("basket bottom above pan floor (%.0f mm deep pan)" % P["pan_depth"], h_floor, "mm", ">= 40", h_floor >= 40)
    add("basket bottom above steak top", h_floor - P["steak_h"], "mm", ">= 15", h_floor - P["steak_h"] >= 15)
    for nm, rp in (("10 in", 125.0), ("11 in / 28 cm", 139.0), ("12 in / 30 cm", 149.0)):
        add("basket bottom above floor of a 50 deep %s pan (rim r = %.0f)" % (nm, rp), P["basket_z_bot"] - (D["rim_zu"](rp) - P["pan_depth"]), "mm", ">= 40",
            P["basket_z_bot"] - (D["rim_zu"](rp) - P["pan_depth"]) >= 40)

    # ---- 6 revolved volume cross-check (CAD vs Pappus) for purely revolved parts
    worst = 0.0
    for s in parts:
        if s.name in ("glass", "rim", "gasket_top", "gasket_bottom", "clamp_ring", "mesh_sleeve", "cart_frame", "cart_gasket",
                      "shell_lower", "top_plate", "motor", "vent_lip_lower", "vent_lip_upper"):
            vp = sum(p.pappus_volume() for p in s.profiles)
            worst = max(worst, abs(vp - s.shape.Volume()) / s.shape.Volume())
    add("CAD volume vs Pappus (worst revolved part)", 100 * worst, "%", "< 0.2", worst < 0.002)

    # ---- 7 interference
    if interference:
        t0 = time.time()
        clashes = interference_report(parts)
        add("part-to-part interference (pairs with common volume)", len(clashes), "pairs", "= 0", len(clashes) == 0)
        for a, b, v in clashes:
            add("   clash %s / %s" % (a, b), v, "mm3", "= 0", False)
        print("  interference check: %.1f s" % (time.time() - t0))
    fails = [r for r in rows if not r[4]]
    return rows, fails


def format_checks(rows, P):
    L = ["SANITY CHECKS  (handle = %s)" % P["handle"], "%-62s %14s %-5s %-4s %s" % ("check", "value", "unit", "", "requirement"), "-" * 120]
    for name, val, unit, req, ok in rows:
        sval = val if isinstance(val, str) else ("%d" % val if isinstance(val, int) else "%.2f" % val)
        L.append("%-62s %14s %-5s %-4s %s" % (name, sval, unit, "ok" if ok else "FAIL", req))
    return "\n".join(L)


# ------------------------------------------------------------------------------------- section helpers
def half_section(shape):
    """Part cut by the plane y = 0, keeping the y > 0 half."""
    return shape.intersect(box(-500, 500, 0, 500, -500, 500))


def section_loops(half, defl=0.03):
    """Closed (x, z) loops of the cut faces (faces of the half-section lying in the plane y = 0)."""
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
                pts += [(round(p.X(), 4), round(p.Z(), 4)) for p in ps[:-1]]
                ex.Next()
            if len(pts) >= 3:
                loops.append(pts)
    return loops


MATERIAL_RGB = {  # colours for the STEP assembly
    "glass": (0.80, 0.90, 0.92, 0.35), "silicone_black": (0.05, 0.05, 0.05, 1), "silicone_dark": (0.10, 0.10, 0.11, 1),
    "silicone_grey": (0.42, 0.43, 0.45, 1), "steel_brushed": (0.75, 0.76, 0.78, 1), "steel": (0.78, 0.79, 0.80, 1),
    "steel_mesh": (0.33, 0.34, 0.36, 1), "white": (0.88, 0.88, 0.86, 1), "filter_white": (0.92, 0.91, 0.86, 1),
    "carbon": (0.08, 0.08, 0.08, 1), "accent": (0.95, 0.45, 0.12, 1), "matte_black": (0.03, 0.03, 0.03, 1),
    "satin_black": (0.05, 0.05, 0.06, 1), "graphite": (0.20, 0.21, 0.23, 1), "fan_grey": (0.30, 0.31, 0.33, 1),
    "copper": (0.80, 0.48, 0.30, 1), "pcb": (0.06, 0.35, 0.17, 1), "cell": (0.17, 0.39, 0.72, 1),
    "halo": (1.0, 0.65, 0.30, 1), "steel_black_pvd": (0.10, 0.10, 0.11, 1), "shell_graphite": (0.15, 0.155, 0.165, 1),
    "satin_graphite": (0.18, 0.18, 0.19, 1), "silicone_warm": (0.38, 0.36, 0.34, 1), "interior_dark": (0.03, 0.03, 0.03, 1),
    "light_warm": (1.0, 0.85, 0.62, 1), "light_off": (0.80, 0.79, 0.76, 1), "pan_iron": (0.09, 0.09, 0.10, 1), "food": (0.36, 0.16, 0.08, 1),
}


def export_all(P, D, parts, out, do_step=True, do_viewer=True):
    """Write STLs (fine / half-section / viewer), STEP assembly, parts.json, section_profiles.json."""
    d_fine, d_sec, d_view = (os.path.join(out, n) for n in ("stl", "stl_section", "stl_viewer"))
    for d in (out, d_fine, d_sec, d_view):
        os.makedirs(d, exist_ok=True)
    render_parts, viewer_parts, sec_parts = [], [], []
    t0 = time.time()
    n_fine = n_view = 0
    for s in parts:
        half = half_section(s.shape)
        has_half = half.Volume() > 1e-6
        # coarse first, fine second: both from a clean triangulation
        vt, va = s.viewer_tol if s.viewer_tol else (P["viewer_tol"], P["viewer_ang"])
        nv = export_stl(s.shape, os.path.join(d_view, s.name + ".stl"), vt, va)
        nf = export_stl(s.shape, os.path.join(d_fine, s.name + ".stl"), s.stl_tol or P["stl_tol"], P["stl_ang"])
        if has_half:
            export_stl(half, os.path.join(d_sec, s.name + ".stl"), s.stl_tol or P["stl_tol"], P["stl_ang"])
        n_fine += nf
        n_view += nv
        bb = s.shape.BoundingBox()
        render_parts.append(dict(name=s.name, label=s.label, material=s.render_mat, group=s.group, subassy=s.subassy,
                                 explode=list(s.explode), stl=os.path.join(d_fine, s.name + ".stl"),
                                 stl_section=os.path.join(d_sec, s.name + ".stl") if has_half else None,
                                 bbox=[[bb.xmin, bb.ymin, bb.zmin], [bb.xmax, bb.ymax, bb.zmax]], tris=nf))
        viewer_parts.append(dict(name=s.name, stl=os.path.join(d_view, s.name + ".stl"), material=s.viewer_mat,
                                 group=s.group, explode=list(s.explode), label=s.label))
        profs = []
        for p in s.profiles:
            pl = p.polyline(3.0) if isinstance(p, Profile) else p
            profs.append([[round(r, 4), round(z, 4)] for r, z in pl])
        sec_parts.append(dict(name=s.name, label=s.label, material=s.render_mat, viewer_material=s.viewer_mat,
                              group=s.group, subassy=s.subassy, revolved=bool(profs), profiles_rz=profs,
                              cut_xz=[[list(q) for q in lp] for lp in section_loops(half)] if has_half else [],
                              notes=s.notes))
    print("  STL export: %d parts, %d fine tris, %d viewer tris, %.1f s" % (len(parts), n_fine, n_view, time.time() - t0))

    scene_info = dict(handle=P["handle"], units="mm", z_floor=D["pan_bottom_z"], z_pan_floor=D["pan_floor_z"],
                      z_rim_low=D["rim_z_low"], z_top=D["handle"]["z_top"], parts=render_parts)
    json.dump(scene_info, open(os.path.join(out, "render_parts.json"), "w"), indent=1)

    json.dump(dict(
        units="mm", handle=P["handle"],
        coordinates="z up, axis of revolution = z, z = 0 at the glass top surface at the hole edge; profiles_rz are [r, z]",
        section_plane="y = 0; cut_xz are [x, z] loops of the true cut of every part (both sides of the axis)",
        levels=dict(z_clamp_top=D["z_clamp_top"], z_clamp_bot=D["z_clamp_bot"], z_deflector_top=D["z_defl_top"],
                    z_deflector_bot=D["z_defl_bot"], z_flange_top=D["z_flange_top"], z_deck_bottom=P["deck_z0"],
                    z_exhaust=[P["exhaust_z0"], P["exhaust_z1"]], z_cap_top=D["z_cap_top"], z_pan_rim=D["pan_rim_z"],
                    z_pan_floor=D["pan_floor_z"], band_z=[P["band_z0"], P["band_z1"]], seat_shift=D["seat_shift"],
                    glass_sphere_R=D["glass"].R, glass_sphere_centre_z=D["glass"].zc),
        parts=sec_parts), open(os.path.join(out, "section_profiles.json"), "w"))

    # viewer manifest: the web viewer expects z = 0 at the pan floor -> translate, recorded in the manifest
    parts_json = os.path.join(out, "parts.json")
    json.dump(dict(parts=viewer_parts, translate=[0.0, 0.0, round(-D["pan_floor_z"], 4)],
                   notes="PanHalo V2 (%s handle). CAD origin is the glass top at the hole edge; meshes are translated by "
                         "'translate' so that the pan floor is z = 0 as viewer.js expects." % P["handle"],
                   explode_scale=0.45), open(parts_json, "w"), indent=1)
    if do_viewer:
        r = subprocess.run([sys.executable, os.path.join(HERE, "export_viewer_meshes.py"), parts_json, os.path.join(out, "viewer")],
                           capture_output=True, text=True)
        print("  viewer:", (r.stdout.strip().splitlines() or ["?"])[-1], r.stderr.strip()[-300:])
        sz = os.path.getsize(os.path.join(out, "viewer", "model.bin")) / 1e6
        assert sz < 3.0, "viewer model.bin is %.2f MB (> 3 MB): raise viewer_tol" % sz

    if do_step:
        t0 = time.time()
        assy = cq.Assembly(name="panhalo_v2")
        subs = {k: cq.Assembly(name=n) for k, n in (("dome", "dome_assembly"), ("filter", "basket_and_cartridge"),
                                                     ("puck", "puck_module"), ("context", "context"))}
        for s in parts:
            subs[s.subassy].add(s.shape, name=s.name, color=cq.Color(*MATERIAL_RGB.get(s.render_mat, (0.5, 0.5, 0.5, 1))))
        for k in ("dome", "filter", "puck", "context"):
            assy.add(subs[k], name=subs[k].name)
        path = os.path.join(out, "panhalo_v2_assembly.step")
        assy.save(path, exportType="STEP")
        print("  STEP assembly: %.1f MB, %.1f s" % (os.path.getsize(path) / 1e6, time.time() - t0))


def params_markdown():
    """PARAMS reference table generated from this file's source."""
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
    ap = argparse.ArgumentParser(description="PanHalo V2 parametric CAD model")
    ap.add_argument("--out", default=os.path.join(HERE, "out_v2"))
    ap.add_argument("--handle", choices=sorted(HANDLE_BUILDERS), default=None)
    ap.add_argument("--set", action="append", metavar="KEY=VALUE", help="override a PARAMS entry (repeatable)")
    ap.add_argument("--no-step", action="store_true")
    ap.add_argument("--no-viewer", action="store_true")
    ap.add_argument("--no-interference", action="store_true")
    ap.add_argument("--no-export", action="store_true", help="build + checks only")
    ap.add_argument("--params-md", action="store_true", help="print the PARAMS reference as markdown and exit")
    a = ap.parse_args()
    if a.params_md:
        print(params_markdown())
        return
    P = parse_overrides(dict(PARAMS), a.set)
    if a.handle:
        P["handle"] = a.handle
    t0 = time.time()
    print("PanHalo V2 - building (handle = %s)" % P["handle"])
    parts, D = build_all(P)
    rows, fails = run_checks(P, D, parts, interference=not a.no_interference)
    mt = mass_table(P, D, parts)
    t = mt["totals"]
    for nm, v, lim in (("MASS dome assembly incl. glass", t["b_dome_assembly_g"], 620.0), ("MASS complete lid", t["c_whole_lid_g"], 950.0)):
        r_ = (nm, v, "g", "<= %.0f" % lim, v <= lim)
        rows.append(r_)
        if not r_[4]:
            fails.append(r_)
    report = format_checks(rows, P) + "\n\n" + format_mass_table(mt)
    print()
    print(report)
    if not a.no_export:
        os.makedirs(a.out, exist_ok=True)
        open(os.path.join(a.out, "checks.txt"), "w").write(report + "\n")
        json.dump(dict(handle=P["handle"], checks=[dict(name=r[0], value=r[1], unit=r[2], requirement=r[3], ok=r[4]) for r in rows]),
                  open(os.path.join(a.out, "checks.json"), "w"), indent=1)
        json.dump(mt, open(os.path.join(a.out, "mass_table.json"), "w"), indent=1)
        json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in P.items()}, open(os.path.join(a.out, "params_used.json"), "w"), indent=1)
        print()
        export_all(P, D, parts, a.out, do_step=not a.no_step, do_viewer=not a.no_viewer)
    print("\ndone in %.1f s -> %s" % (time.time() - t0, a.out))
    if fails:
        print("\n%d CHECK(S) FAILED:" % len(fails))
        for r in fails:
            print("   ", r[0], "=", r[1], r[2], "| required:", r[3])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
