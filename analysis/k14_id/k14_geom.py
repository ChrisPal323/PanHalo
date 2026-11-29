#!/usr/bin/env python3
"""
K14 industrial-design study for PanHalo V2: silhouette directions A-D.

Single source of truth for the dimensioned revolve profiles quoted in
/home/user/panhalo/research/K14_industrial_design.md

Coordinates: axis of revolution = z.  z = 0 at the TOP surface of the glass at the edge of the
central hole (same datum as cad/panhalo_v2.py).  r in mm from the axis.  Units mm.

Run:
    python3 k14_geom.py checks        # packaging / vent / ergonomic numbers (stdout) + profiles JSON
    python3 k14_geom.py figs          # dimensioned half sections + silhouette line-up (matplotlib)
    python3 k14_geom.py stl           # STL per part for the Blender renderer (needs cadquery)
"""
import json
import math
import os
import sys
from math import atan2, cos, pi, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, "figs")
STL = os.path.join(HERE, "stl")

# ------------------------------------------------------------------------------------------------
# 1. dome + shared hard points
# ------------------------------------------------------------------------------------------------
R_GLASS = 150.0      # glass edge radius (300 mm dome of the brief)
R_HOLE = 55.0        # glass hole radius (110 mm opening of the brief)
RISE = 55.0          # outer surface: hole edge is this far above the glass edge
T_GLASS = 4.0        # baseline glass thickness (3.2 lean)


def _sphere_radius():
    lo, hi = R_GLASS * 1.0001, 5000.0
    for _ in range(200):
        R = 0.5 * (lo + hi)
        d = sqrt(R * R - R_HOLE ** 2) - sqrt(R * R - R_GLASS ** 2)
        if d > RISE:
            lo = R
        else:
            hi = R
    return R


R_SPH = _sphere_radius()


def zg(r, off=0.0):
    """z of the glass outer (top) surface at radius r; off = normal offset inward (thickness)."""
    R = R_SPH - off
    return sqrt(max(R * R - r * r, 0.0)) - sqrt(R_SPH ** 2 - R_HOLE ** 2)


HP = dict(  # shared hard points of the 'engine' (mm) -- provisional CAD stack, see section 9 of the report
    collar_bore_r=52.2,       # collar sleeve inner radius (0.8 mm sleeve, 2 mm gasket/clearance to the glass)
    bezel_r=66.0,             # collar flange (visible stainless bezel) outer radius
    bezel_t=0.8, gasket_t=1.2,
    basket_r=45.0,            # basket outer radius (90 mm)
    basket_z_bot=-42.0,
    cart_r=44.0, cart_z0=-26.0, cart_z1=2.0,     # 88 x 28 cartridge, sunk 4 mm vs CAD v2 (inlet plenum 10 mm)
    deck_z0=8.0, deck_z1=10.5,
    wheel_r=40.0, wheel_z0=12.0, wheel_z1=27.2,
    hub_r=19.0,
    top_plate_z0=28.0, top_plate_z1=30.0, top_plate_r=55.0,
    ring_r=58.0,              # lower ring ('undercarriage') outer radius
    ring_z0=7.0, ring_z1=21.0,
    slot_z0=21.0, slot_z1=26.0,                    # exhaust slot under the eave
    cap_r=61.0,               # floating disc radius (eave overhang 3 mm)
)


def bezel_top(r):
    """top surface of the conical stainless bezel (follows the glass, 2.0 mm above it)."""
    return (zg(r) if r > R_HOLE else 0.0) + HP["gasket_t"] + HP["bezel_t"]


# ------------------------------------------------------------------------------------------------
# 2. profile helper: closed polygon with corner fillets -> polyline
# ------------------------------------------------------------------------------------------------
def fillet_poly(nodes, step_deg=6.0):
    """nodes: [(r, z) or (r, z, fillet_radius)].  Returns polyline [(r, z)] with arcs for the fillets."""
    n = len(nodes)
    P = [(float(a[0]), float(a[1])) for a in nodes]
    F = [float(a[2]) if len(a) > 2 else 0.0 for a in nodes]
    out = []
    for i in range(n):
        p, f = P[i], F[i]
        if f <= 0:
            out.append(p)
            continue
        a, b = P[i - 1], P[(i + 1) % n]
        v1 = (a[0] - p[0], a[1] - p[1])
        v2 = (b[0] - p[0], b[1] - p[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        v1 = (v1[0] / l1, v1[1] / l1)
        v2 = (v2[0] / l2, v2[1] / l2)
        ang = math.acos(max(-1, min(1, v1[0] * v2[0] + v1[1] * v2[1])))
        d = f / tan(ang / 2)
        if d > l1 + 1e-6 or d > l2 + 1e-6:
            raise ValueError(f"fillet {f} too large at node {i} {p}: needs {d:.2f}, edges {l1:.2f}/{l2:.2f}")
        t1 = (p[0] + v1[0] * d, p[1] + v1[1] * d)
        t2 = (p[0] + v2[0] * d, p[1] + v2[1] * d)
        bis = (v1[0] + v2[0], v1[1] + v2[1])
        lb = math.hypot(*bis)
        bis = (bis[0] / lb, bis[1] / lb)
        c = (p[0] + bis[0] * f / sin(ang / 2), p[1] + bis[1] * f / sin(ang / 2))
        a0 = atan2(t1[1] - c[1], t1[0] - c[0])
        a1 = atan2(t2[1] - c[1], t2[0] - c[0])
        da = (a1 - a0 + pi) % (2 * pi) - pi
        k = max(2, int(abs(math.degrees(da)) / step_deg) + 1)
        for q in range(k + 1):
            t = a0 + da * q / k
            out.append((c[0] + f * cos(t), c[1] + f * sin(t)))
    # drop consecutive duplicates
    res = []
    for q in out:
        if not res or math.hypot(q[0] - res[-1][0], q[1] - res[-1][1]) > 1e-6:
            res.append(q)
    return res


def poly_area_centroid(pl):
    A = cx = cy = 0.0
    for i in range(len(pl)):
        x0, y0 = pl[i]
        x1, y1 = pl[(i + 1) % len(pl)]
        w = x0 * y1 - x1 * y0
        A += w
        cx += (x0 + x1) * w
        cy += (y0 + y1) * w
    A *= 0.5
    return abs(A), cx / (6 * A), cy / (6 * A)


def revolve_volume(pl):
    A, rc, zc = poly_area_centroid(pl)
    return 2 * pi * rc * A, zc   # mm3, z of the area centroid (approximation of the solid centroid for thin shapes)


def revolve_surface(pl_open):
    """lateral surface area of a revolved open polyline (mm2)."""
    S = 0.0
    for i in range(len(pl_open) - 1):
        (r0, z0), (r1, z1) = pl_open[i], pl_open[i + 1]
        S += pi * (r0 + r1) * math.hypot(r1 - r0, z1 - z0)
    return S


# ------------------------------------------------------------------------------------------------
# 3. shared lower parts (identical in every direction)
# ------------------------------------------------------------------------------------------------
def shared_parts():
    h = HP
    parts = {}
    # gasket (black) + stainless bezel that follows the glass
    rr = [R_HOLE, 58.0, 60.0, 62.0, 64.0, h["bezel_r"]]
    gask = [(h["collar_bore_r"] + 0.8, -T_GLASS - 1.0), (R_HOLE - 0.4, -T_GLASS - 1.0), (R_HOLE - 0.4, 0.0)]
    gask += [(r, zg(r) + 0.02) for r in rr]
    gask += [(r, zg(r) + h["gasket_t"]) for r in reversed(rr)]
    gask += [(h["collar_bore_r"] + 0.8, h["gasket_t"])]
    parts["gasket"] = dict(poly=gask, mat="silicone_black")
    bez = [(h["collar_bore_r"], -10.0), (h["collar_bore_r"] + 0.8, -10.0), (h["collar_bore_r"] + 0.8, h["gasket_t"])]
    bez += [(r, zg(r) + h["gasket_t"]) for r in rr]
    bez += [(r, zg(r) + h["gasket_t"] + h["bezel_t"]) for r in reversed(rr)]
    bez += [(h["collar_bore_r"], h["gasket_t"] + h["bezel_t"])]
    parts["bezel"] = dict(poly=bez, mat="steel_brushed")
    # air-wash deflector ring under the glass (K03: lip r 64-68, slot 3.5-4 mm)
    rd = [47.0, 52.0, 56.0, 60.0, 63.0, 66.0]
    zdef = lambda r: (zg(max(r, R_HOLE), T_GLASS) - 4.0 - (1.2 if r < R_HOLE else 0.0))
    dfl = [(r, zdef(r) - 0.8) for r in rd] + [(r, zdef(r)) for r in reversed(rd)]
    parts["deflector"] = dict(poly=dfl, mat="steel")
    # basket (solid tray + wall); slots are cut in the 3-D model only
    b = h["basket_r"]
    zb = h["basket_z_bot"]
    bask = [(0, zb), (b, zb, 2.0), (b, 1.0), (b - 0.6, 1.0), (b - 0.6, zb + 0.6, 1.4), (0, zb + 0.6)]
    parts["basket"] = dict(poly=fillet_poly(bask), mat="steel")
    # lower ring (deck + skirt), matte black, and the dark core seen through the exhaust slot
    ring = [(0, h["deck_z0"]), (54.3, h["deck_z0"]), (h["ring_r"], h["ring_z0"], 1.0), (h["ring_r"], h["ring_z1"], 1.0), (0, h["ring_z1"])]
    parts["lower_ring"] = dict(poly=fillet_poly(ring), mat="matte_black")
    core = [(0, h["slot_z0"]), (50.0, h["slot_z0"]), (50.0, h["slot_z1"]), (0, h["slot_z1"])]
    parts["slot_core"] = dict(poly=core, mat="matte_black")
    return parts


# ------------------------------------------------------------------------------------------------
# 4. the four directions
#    'outer' = the ordered outer silhouette from the glass plane up (open polyline, for the report)
#    'parts' = closed profiles for sections / renders
# ------------------------------------------------------------------------------------------------
def direction_A():
    """FLOAT: floating disc + low round knob. Cap-centric ring PCB, prismatic 103450 cell in the knob."""
    h = HP
    d = dict(name="A FLOAT", cell="prismatic 103450 Al-can", grip="round knob 68 x 16 on 38 neck")
    halo = [(50.0, 26.0), (h["cap_r"], 26.0, 0.8), (h["cap_r"], 29.5), (50.0, 29.5)]
    cap = [(0, 29.5), (60.7, 29.5), (60.7, 36.0, 3.5), (19.0, 37.05, 3.0), (19.0, 51.0, 2.0),
           (34.0, 51.0, 3.0), (34.0, 67.0, 4.0), (0, 66.2)]
    d["parts"] = {
        "halo": dict(poly=fillet_poly(halo), mat="halo"),
        "upper": dict(poly=fillet_poly(cap), mat="graphite"),
    }
    d["nodes"] = dict(halo=halo, upper=cap)
    d["top_z"] = 67.0
    d["max_r"] = h["cap_r"]
    d["components"] = dict(
        pcb=dict(kind="ring", r_in=22.0, r_out=52.0, z0=30.6, z1=31.6, note="ring PCB 104/44, parts <= 1.8 mm on top"),
        cell=dict(kind="box", lx=53.0, ly=34.0, z0=53.8, z1=64.3, note="103450 + PCM: 10.5 x 34 x 53"),
        rect_pcb=dict(kind="box", lx=45.0, ly=30.0, z0=30.6, z1=32.2, x0=24.0, note="alt: brief's 30 x 45 PCB, offset beside the neck harness"),
    )
    d["grip"] = dict(type="knob", knob_d=68.0, knob_h=16.0, neck_d=38.0, clearance=14.0, overhang=15.0, span=68.0)
    d["halo_r"] = 61.0
    d["halo_z"] = 27.75
    d["occluder"] = dict(r=34.0, z0=51.0, z1=67.0)
    return d


def direction_B():
    """BELL: one blended flared form (cone shoulder + finger-groove waist + head). Knob-centric electronics (K08 layout)."""
    h = HP
    d = dict(name="B BELL", cell="prismatic 103450 Al-can (18650 needs a 78 mm head)", grip="mushroom head 68 x 18.5 on 40 waist")
    slope = math.radians(15.0)
    z_cone_at = lambda r: 30.0 + (61.5 - r) * tan(slope)
    zc20 = z_cone_at(20.0)
    up = [(0, 26.0), (61.5, 26.0, 0.8), (61.5, 30.0, 2.5), (20.0, zc20, 8.0), (20.0, 54.0, 6.0),
          (34.0, 54.0, 3.5), (34.0, 72.5, 4.5), (0, 71.7)]
    d["parts"] = {"upper": dict(poly=fillet_poly(up), mat="graphite")}
    # top-edge halo ring on the head (K08 option 1: tall light pipe, 1.8 mm line)
    hr = [(30.6, 71.6), (32.6, 70.5), (33.4, 71.3), (31.2, 72.5)]
    d["parts"]["halo"] = dict(poly=hr, mat="halo")
    d["nodes"] = dict(upper=up)
    d["top_z"] = 72.5
    d["max_r"] = 61.5
    d["components"] = dict(
        cell=dict(kind="box", lx=53.0, ly=34.0, z0=56.8, z1=67.3, note="103450 + PCM"),
        pcb=dict(kind="disc", r=30.0, z0=67.7, z1=68.7, note="K08 round PCB 60 mm above the cell"),
        liner=dict(kind="note", note="cone void above the top plate: 4-6 mm PET felt (K04 item 16)"),
    )
    d["grip"] = dict(type="knob", knob_d=68.0, knob_h=18.5, neck_d=40.0, clearance=54.0 - z_cone_at(34.0), overhang=14.0, span=68.0)
    d["halo_r"] = 32.0
    d["halo_z"] = 71.5
    d["occluder"] = None
    d["cone_z_at_20"] = zc20
    return d


def direction_C():
    """BATON: floating disc + low cross-bar (capsule) holding one 18650. Cap-centric ring PCB."""
    h = HP
    d = dict(name="C BATON", cell="18650 (1S pack with PCM + NTC)", grip="capsule bar 92 x 25 on a 58 x 14 web")
    halo = [(50.0, 26.0), (h["cap_r"], 26.0, 0.8), (h["cap_r"], 29.5), (50.0, 29.5)]
    cap = [(0, 29.5), (60.7, 29.5), (60.7, 36.0, 3.5), (0, 37.4)]
    d["parts"] = {
        "halo": dict(poly=fillet_poly(halo), mat="halo"),
        "upper": dict(poly=fillet_poly(cap), mat="graphite"),
    }
    d["nodes"] = dict(halo=halo, upper=cap)
    d["bar"] = dict(length=92.0, dia=25.0, z_axis=52.0, web_l=58.0, web_w=14.0, web_z0=36.6, web_z1=44.0)
    d["top_z"] = d["bar"]["z_axis"] + d["bar"]["dia"] / 2
    d["max_r"] = h["cap_r"]
    d["components"] = dict(
        pcb=dict(kind="ring", r_in=22.0, r_out=52.0, z0=30.6, z1=31.6, note="ring PCB 104/44"),
        cell=dict(kind="cyl_x", d=18.6, l=70.0, z_axis=52.0, note="18650 pack 18.6 x 70"),
        rect_pcb=dict(kind="box", lx=45.0, ly=30.0, z0=30.6, z1=32.2, x0=0.0, y0=24.0, note="alt: 30 x 45 PCB beside the web"),
    )
    d["grip"] = dict(type="bar", bar_l=92.0, bar_d=25.0, clearance=d["bar"]["z_axis"] - 12.5 - 37.2, span=25.0,
                     undercut=(25.0 - 14.0) / 2)
    d["halo_r"] = 61.0
    d["halo_z"] = 27.75
    d["occluder"] = dict(r=46.0, z0=39.5, z1=64.5, bar=True)
    return d


def direction_D():
    """DIAL: single flush puck with a recessed grip island (moat). Cap-centric ring PCB, prismatic cell in the island."""
    h = HP
    d = dict(name="D DIAL", cell="prismatic 103450 Al-can", grip="recessed island 63 in a 21 mm finger moat")
    halo = [(50.0, 26.0), (h["cap_r"], 26.0, 0.8), (h["cap_r"], 29.5), (50.0, 29.5)]
    cap = [(0, 29.5), (60.7, 29.5), (60.7, 52.0, 4.0), (52.5, 52.0, 2.5), (51.5, 34.5, 5.0), (27.0, 34.5, 4.0),
           (27.0, 44.0, 6.0), (31.5, 47.5, 1.5), (31.5, 52.0, 3.0), (0, 51.2)]
    d["parts"] = {
        "halo": dict(poly=fillet_poly(halo), mat="halo"),
        "upper": dict(poly=fillet_poly(cap), mat="graphite"),
    }
    d["nodes"] = dict(halo=halo, upper=cap)
    d["top_z"] = 52.0
    d["max_r"] = h["cap_r"]
    d["components"] = dict(
        pcb=dict(kind="ring", r_in=22.0, r_out=52.0, z0=30.6, z1=31.6, note="ring PCB 104/44; tall parts under the outer rim"),
        cell=dict(kind="box", lx=50.0, ly=34.0, z0=37.0, z1=47.5, note="103450 (PCM on the ring PCB)"),
    )
    d["grip"] = dict(type="island", knob_d=63.0, neck_d=54.0, moat_w=21.0, moat_depth=17.5, overhang=4.5, span=63.0)
    d["halo_r"] = 61.0
    d["halo_z"] = 27.75
    d["occluder"] = None
    return d


DIRS = dict(A=direction_A, B=direction_B, C=direction_C, D=direction_D)


# ------------------------------------------------------------------------------------------------
# 5. engineering checks
# ------------------------------------------------------------------------------------------------
RHO = 1.20


def vent_numbers():
    h = HP
    out = {}
    # intake: narrowest sections of the make-up path
    gap_ring = h["ring_z0"] - bezel_top(h["ring_r"])
    A_gap = 2 * pi * h["ring_r"] * gap_ring
    gap_bore = h["deck_z0"] - bezel_top(R_HOLE)
    A_bore = 2 * pi * R_HOLE * gap_bore
    A_ann = pi * (h["collar_bore_r"] ** 2 - h["basket_r"] ** 2)
    out["intake"] = dict(gap_at_ring_mm=gap_ring, A_gap_cm2=A_gap / 100, gap_at_hole_mm=gap_bore, A_hole_edge_cm2=A_bore / 100,
                         A_annulus_cm2=A_ann / 100)
    # exhaust slot
    hslot = h["slot_z1"] - h["slot_z0"]
    A_slot = 2 * pi * h["ring_r"] * hslot
    pyl = 5 * 4.0 * hslot       # five 4 mm streamlined pylons
    out["exhaust"] = dict(h_mm=hslot, A_gross_cm2=A_slot / 100, A_net_cm2=(A_slot - pyl) / 100)
    rows = []
    for mode, q_std, q_act in (("Low", 3.0, 3.9), ("Normal", 5.0, 6.0), ("Boost", 7.5, 8.7)):
        vi = q_std * 1e-3 / (A_gap * 1e-6)
        va = q_std * 1e-3 / (A_ann * 1e-6)
        ve = q_act * 1e-3 / ((A_slot - pyl) * 1e-6)
        cd = 0.70
        dpi = 0.5 * RHO * (vi / cd) ** 2
        dpa = 0.5 * RHO * (va / cd) ** 2
        dpe = 0.5 * 1.05 * (ve / cd) ** 2     # 60 C exhaust, rho ~1.05
        rows.append(dict(mode=mode, q_std=q_std, q_act=q_act, v_gap=vi, v_ann=va, v_slot=ve, dp_gap=dpi, dp_ann=dpa, dp_slot=dpe))
    out["flows"] = rows
    return out


def jet_on_wrist(u0=3.3, b=5.0, r0=58.0, dT0=35.0):
    """Radial free jet from the eave slot: centre-line velocity and temperature excess versus radius.
    u_m/u0 ~ 2.4 sqrt(b/x) sqrt(r0/r), dT_m/dT0 ~ 2.0 sqrt(b/x) sqrt(r0/r)  (plane-jet constants with the radial spreading factor)."""
    rows = []
    for r in (80.0, 100.0, 150.0, 200.0, 300.0):
        x = r - r0
        fu = min(1.0, 2.4 * sqrt(b / x) * sqrt(r0 / r))
        ft = min(1.0, 2.0 * sqrt(b / x) * sqrt(r0 / r))
        rows.append(dict(r=r, u=u0 * fu, dT=dT0 * ft, half_width=0.11 * x))
    return rows


def halo_visibility(halo_r, halo_z, occ, elevations=(10, 20, 30, 40, 50, 56, 60, 70, 80)):
    """Fraction of the halo circle seen by a distant viewer at elevation angle e (deg), given a coaxial
    cylindrical occluder (the grip): radius r, z0..z1.  A halo point is hidden if its sight line passes through the cylinder."""
    res = {}
    n = 720
    for e in elevations:
        te = tan(math.radians(e))
        vis = 0
        for k in range(n):
            a = 2 * pi * k / n
            x, y = halo_r * cos(a), halo_r * sin(a)       # viewer along +x
            hidden = False
            if occ:
                R = occ["r"]
                if occ.get("bar"):
                    # bar along y (worst case: bar across the line of sight): box |x| <= 12.5, |y| <= 46
                    hx, hy = 12.5, 46.0
                    if abs(y) <= hy and x < hx:
                        x_in = max(x, -hx)
                        x_out = hx
                        if x_in < x_out:
                            z_in = halo_z + (x_in - x) * te
                            z_out = halo_z + (x_out - x) * te
                            if z_out >= occ["z0"] and z_in <= occ["z1"]:
                                hidden = True
                elif abs(y) < R:
                    xc = sqrt(R * R - y * y)
                    x_in, x_out = -xc, xc
                    if x < x_out:
                        x_in = max(x_in, x)
                        z_in = halo_z + (x_in - x) * te
                        z_out = halo_z + (x_out - x) * te
                        if z_out >= occ["z0"] and z_in <= occ["z1"]:
                            hidden = True
            vis += 0 if hidden else 1
        res[e] = vis / n
    return res


def view_angles():
    """Elevation angle at which a standing cook sees the top of the module."""
    out = []
    z_lid_top = 915 + 4 + 50 + 55 + 65          # counter + grate/glass + pan + dome rise + module
    for who, eye in (("5th pct woman", 1405), ("50th pct woman", 1515), ("50th pct man", 1630), ("95th pct man", 1745)):
        for burner, dist in (("front burner", 300), ("rear burner", 550)):
            dh = eye - z_lid_top
            out.append((who, burner, eye, dist, math.degrees(math.atan2(dh, dist))))
    return out


def grip_loads():
    """Finger loads for lid masses, against 5th-percentile-female strength values."""
    rows = []
    chuck5f, key5f, grip5f = 45.0, 49.0, 180.0     # N  [MED] 5th pct adult women: 3-jaw chuck, key pinch, power grip
    for m in (0.90, 1.15, 1.27, 1.47):
        W = m * 9.81
        rows.append(dict(m=m, W=W, hook_pct_chuck=100 * W / chuck5f, pinch_mu03=W / (2 * 0.3), pinch_pct=100 * (W / 0.6) / key5f,
                         dyn3=3 * W, power_pct=100 * W / grip5f))
    return rows


def contact_temps():
    """Skin contact temperature for a brief touch: Tc = (b_s T_s + b_m T_m) / (b_s + b_m), b = sqrt(k rho c)."""
    b_skin = 1200.0
    mats = dict(stainless_304=sqrt(16 * 7900 * 500), glass=sqrt(1.0 * 2500 * 800), PBT_GF=sqrt(0.30 * 1500 * 1200),
                silicone=sqrt(0.2 * 1150 * 1200), phenolic=sqrt(0.35 * 1400 * 1400))
    rows = {}
    for name, b in mats.items():
        rows[name] = dict(effusivity=b, **{f"T{t}": (b_skin * 33 + b * t) / (b_skin + b) for t in (40, 45, 50, 60, 70, 85)})
        # surface temperature that gives a 44 C contact temperature
        rows[name]["T_surface_for_Tc44"] = (44 * (b_skin + b) - b_skin * 33) / b
    return rows


def shell_mass(d):
    """Mass of the cosmetic upper shell(s) at 2.2 mm wall, PBT-GF15 1.40 g/cm3, plus a 15 % allowance for ribs/bosses."""
    pl = d["parts"]["upper"]["poly"]
    # outer wetted surface = revolve the profile without the axis segments
    op = [p for p in pl if p[0] > 1e-6]
    S = revolve_surface(op)
    extra = 0.0
    if "bar" in d:
        b = d["bar"]
        S += pi * b["dia"] * (b["length"] - b["dia"]) + pi * b["dia"] ** 2 + 2 * (b["web_l"] + b["web_w"]) * (b["web_z1"] - b["web_z0"])
    m = S * 2.2 * 1.40e-3 * 1.15 + extra
    return S, m


def checks():
    print(f"dome: sphere R = {R_SPH:.1f} mm, slope at hole edge {math.degrees(math.asin(R_HOLE / R_SPH)):.1f} deg, "
          f"glass drop at r=58/61/66: {zg(58):.2f} / {zg(61):.2f} / {zg(66):.2f} mm")
    v = vent_numbers()
    print("\nINTAKE", json.dumps(v["intake"], indent=None, default=lambda x: round(x, 2)))
    print("EXHAUST", {k: round(x, 2) for k, x in v["exhaust"].items()})
    for r in v["flows"]:
        print("   {mode:6s} std {q_std} L/s act {q_act} L/s | v_gap {v_gap:.2f} v_ann {v_ann:.2f} v_slot {v_slot:.2f} m/s | "
              "dp gap {dp_gap:.1f} ann {dp_ann:.1f} slot {dp_slot:.1f} Pa".format(**r))
    for label, a_cm2 in (("brief minimum 12 cm2", 12.0), ("this design net", v["exhaust"]["A_net_cm2"]), ("K03 request 32 cm2", 32.0)):
        ve = 6.0e-3 / (a_cm2 * 1e-4)
        print(f"   exhaust {label:22s}: v = {ve:.2f} m/s at Normal, dp = {0.5 * 1.05 * (ve / 0.7) ** 2:.1f} Pa, "
              f"slot height at r=58: {a_cm2 * 100 / (2 * pi * 58):.1f} mm")
    print("\nEXHAUST JET (Normal, 35 K excess) r, u, dT, half-width:")
    for j in jet_on_wrist():
        print("   r={r:5.0f} mm  u={u:4.2f} m/s  dT={dT:4.1f} K  b1/2={half_width:4.1f} mm".format(**j))
    print("   gas-hob hard use (75 K excess):", [round(j["dT"], 1) for j in jet_on_wrist(dT0=75.0)])
    print("\nVIEW ANGLES (elevation of the cook's sight line to the module top):")
    for row in view_angles():
        print("   {:16s} {:13s} eye {} mm, {} mm away: {:.0f} deg".format(*row))
    print("\nGRIP LOADS (N; % of 5th-pct-female strength):")
    for g in grip_loads():
        print("   m={m:.2f} kg W={W:5.1f} N | hooked knob {hook_pct_chuck:4.0f}% of chuck pinch | friction pinch (mu 0.3) needs {pinch_mu03:5.1f} N = "
              "{pinch_pct:4.0f}% of key pinch | 3x dynamic {dyn3:5.1f} N | {power_pct:4.1f}% of power grip".format(**g))
    print("\nCONTACT TEMPERATURES (skin 33 C):")
    for k, row in contact_temps().items():
        print("   {:14s} b={:6.0f}  ".format(k, row["effusivity"]) + "  ".join(f"{t}C->{row['T' + str(t)]:.1f}" for t in (40, 45, 50, 60, 70, 85))
              + f"   surface for Tc=44C: {row['T_surface_for_Tc44']:.0f} C")
    js = dict(datum="z = 0 at glass top surface at the hole edge (r = 55); r from axis; mm", dome=dict(R_sphere=R_SPH, hole_r=R_HOLE, edge_r=R_GLASS, rise=RISE),
              hard_points=HP, directions={})
    print("\nDIRECTIONS")
    sp = shared_parts()
    for key, fn in DIRS.items():
        d = fn()
        S, m = shell_mass(d)
        vis = halo_visibility(d["halo_r"], d["halo_z"], d["occluder"])
        g = d["grip"]
        print(f"\n== {d['name']}: top {d['top_z']:.1f} mm above glass, max dia {2 * d['max_r']:.0f} mm, cell: {d['cell']}")
        print(f"   upper shell outer surface {S / 100:.0f} cm2 -> about {m:.0f} g at 2.2 mm PBT-GF")
        print("   grip:", {k: (round(x, 1) if isinstance(x, float) else x) for k, x in g.items()})
        print("   halo visible fraction by elevation:", {e: round(f, 2) for e, f in vis.items()})
        nest = "yes" if (d.get("bar", {}).get("length", 0) <= 2 * HP["collar_bore_r"] - 4 and g.get("knob_d", 0) <= 2 * HP["collar_bore_r"] - 4) else "no"
        print(f"   grip passes through the 104 mm collar bore for nested shipping: {nest}")
        js["directions"][key] = dict(name=d["name"], top_z=d["top_z"], max_r=d["max_r"], cell=d["cell"], grip=d["grip"],
                                     nodes={k: [list(n) for n in v] for k, v in d["nodes"].items()},
                                     outer_polyline={k: [[round(a, 3), round(b, 3)] for a, b in p["poly"]] for k, p in d["parts"].items()},
                                     bar=d.get("bar"), components=d["components"], halo=dict(r=d["halo_r"], z=d["halo_z"]),
                                     halo_visibility=vis, shell_mass_g=m)
    js["shared"] = {k: dict(mat=p["mat"], poly=[[round(a, 3), round(b, 3)] for a, b in p["poly"]]) for k, p in sp.items()}
    with open(os.path.join(HERE, "k14_profiles.json"), "w") as f:
        json.dump(js, f, indent=1)
    print("\nwrote", os.path.join(HERE, "k14_profiles.json"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "checks"
    if cmd == "checks":
        checks()
    elif cmd == "figs":
        import k14_figs
        k14_figs.main()
    elif cmd == "stl":
        import k14_stl
        k14_stl.main()
