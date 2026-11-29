"""
PanHalo V2 FINAL configuration - 1-D system model.

BASELINE (since 23 Nov, 16:00): the airflow-fix geometry of docs/V2_lead_decisions.md sections 10 and 12
as built in CAD V4 (data/v2_fix.json, configuration 'fix_10_12'):
  make-up (warm air, exterior fix CFD):  shadow gap under the drum foot -> under the skirt and over the
                             hub step -> under-deck channel -> turn into the hub annulus -> turn under the
                             sleeve end -> air-wash slot r 42 -> 74 past 6 posts -> 2.0 mm nozzle at r 75.5
                             (12 ribs) -> wall jet on the glass            (= dome under-pressure)
  fume path (hot gas):       perforated cone r 50 -> 41 (717 holes, R1.5 T2.0) + 2 x 40-mesh sleeve ->
                             dirty plenum (11.6 mm over the dish, 4.65-5.65 mm ring over the flange) ->
                             flat mini-pleat pack (field dia 138, up-flow) -> wedge clean plenum ->
                             flared chimney mouth (15.0 cm2) -> carbon honeycomb -> guard -> eye net of
                             the hub cup -> 80 mm wheel -> collector -> 30-degree seam (13.48 cm2)
  calibrated against the interior fix CFD (analysis/cfd/fix, winner fix_int_step50w): factor C on the
  resolved make-up losses, K of the turn up into the chimney; heat pickup from the same CFD.

The D3 configuration documented below is kept for the record: load_v2(variant='d3_radial_band').

D3 RADIAL BAND configuration (record) - the geometry of docs/V2_lead_decisions.md section 8 (binding
then) and docs/V2_design_spec_draft.md sections 2.2, 2.3, 3, 5.1, 5.2, 6 (where section 8 differs,
section 8 wins), with the lead 9.2 flat cartridge behind a radial band.

Flow path (room air -> room air):
  make-up (room air, 25 C):  360-degree inlet gap at the puck foot -> under-deck channel ->
                             hub annulus -> R4 turn -> tapered air-wash slot r 42 -> 72
                             (6.5 -> 4.5 mm) past 6 posts and the check-skirt -> wall jet
                             under the glass                      (= dome under-pressure)
  rim seepage (parallel):    stepped silicone seal, laminar, 0.05-0.25 L/s at 10 Pa
  fume path (hot gas):       basket band (15 mm, 40 % open) + turn -> 2 x 40-mesh flame trap ->
                             radial pleat pack OD 140 / ID 62 x 18 mm, 77 pleats, F9/E10-low
                             glass -> pleat channels -> clean core + turn -> 200 cpsi carbon
                             honeycomb 66 x 22 -> inlet guard -> bellmouth eye 52 ->
                             80 mm backward-curved wheel -> vaneless collector -> 5 mm reveal

Conventions (see data/v2_final.json "_meta"):
* Q (L/s, "Q_ref" in the code) = room air drawn into the lid, referred to 25 C / 50 % RH room
  air.  Exhaust mass = rho_room Q + evaporated water (the spec's convention).
* Pressure losses are total-pressure losses, sum of K rho V^2 / 2 plus friction; every hot-side
  element uses the local gas density and viscosity (Sutherland).
* The make-up K-sum is multiplied by a factor C derived here from the reviewed CFD
  (makeup_calibration); the check-skirt opening pressure is added uncalibrated.
* Heat picked up by the air: power-law fit P = a Q^b of the three reviewed CFD runs (older
  geometry, 230 C pan); vapour from the food enters the gas at 100 C.

Every function returns plain dicts so that v2_final_report.py can export them.
"""
from __future__ import annotations

import copy
import json
import math
import os
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq

import panhalo_model as m

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SPEEDS = ("Low", "Medium", "High")
CP_WV = m.CP_WV


# ----------------------------------------------------------------------------
# parameters
# ----------------------------------------------------------------------------
BASELINE = "fix_10_12"
D3 = "d3_radial_band"
VARIANTS = (BASELINE, D3, "radial_8_3")


def load_v2(overrides=None, variant=None):
    """Parameter dictionary of a V2 configuration (deep copy of its data file).

    variant None / 'fix_10_12': the baseline, lead decisions sections 10 and 12 as built in CAD V4
            (data/v2_fix.json): stepped basket with the perforated cone, 2 mm air-wash nozzle, drum with
            the 30-degree seam, flat mini-pleat pack without a down-gap, warm make-up air.
    variant 'd3_radial_band' (alias 'flat_9_2'): the D3 configuration, kept for the record
            (data/v2_final.json top level: lead 9.2 flat mini-pleat cartridge behind a radial perforated
            band with the down-gap and U-turn, 4 mm slot exit at r 74, 5 mm reveal, room-temperature make-up).
    variant 'radial_8_3': the superseded lead 8.3 radial pleat pack (spec D1/D2, spec scripts, final CFD)."""
    if variant == "flat_9_2":
        variant = D3
    if variant in (None, BASELINE):
        with open(os.path.join(DATA, "v2_fix.json"), "r", encoding="utf-8") as fh:
            p = json.load(fh)
        p["variant"] = BASELINE
    else:
        with open(os.path.join(DATA, "v2_final.json"), "r", encoding="utf-8") as fh:
            p = json.load(fh)
        variants = p.pop("variants", {})
        if variant != D3:
            m._deep_update(p, copy.deepcopy(variants[variant]))
        p["variant"] = variant
        p.setdefault("configuration", D3 if variant == D3 else variant)
    if overrides:
        m._deep_update(p, copy.deepcopy(overrides))
    # interface expected by panhalo_model.operating_point / required_speed
    p.setdefault("fan", {"P_fixed_W": 0.15, "install_noise_dB": 0.0})
    return p


def is_fix(p):
    """True for the section 10/12 geometry (data/v2_fix.json)."""
    return p.get("configuration") == BASELINE


def _path(rel):
    return os.path.normpath(os.path.join(HERE, rel))


# ----------------------------------------------------------------------------
# geometry
# ----------------------------------------------------------------------------
def glass_z_top(r, p):
    """Glass top surface z [m] at radius r (sphere R on the top surface, z = 0 at the hole edge)."""
    R, rh = p["glass"]["R_sphere_m"], p["glass"]["r_hole_m"]
    return math.sqrt(R * R - r * r) - math.sqrt(R * R - rh * rh)


def glass_z_under(r, p):
    """Glass underside z [m] (concentric inner sphere R - t)."""
    R, rh, t = p["glass"]["R_sphere_m"], p["glass"]["r_hole_m"], p["glass"]["t_m"]
    return -math.sqrt(R * R - rh * rh) + math.sqrt((R - t) ** 2 - r * r)


def slot_roof_z(r, p):
    """Slot roof z [m] for the geometric profile: hub sleeve end, clamp-nut underside line, then glass."""
    rf = p["makeup"]["slot"]["roof"]
    r = float(r)
    if r <= rf["sleeve_r_m"]:
        return rf["sleeve_z_m"]
    if r <= rf["nut_lip_r_m"]:
        k = (rf["nut_z_m"] - rf["sleeve_z_m"]) / (rf["nut_r_m"] - rf["sleeve_r_m"])
        return rf["sleeve_z_m"] + k * (r - rf["sleeve_r_m"])
    return glass_z_under(r, p)


def slot_floor_z(r, p):
    fl = p["makeup"]["slot"]["floor"]
    return fl["z0_m"] + (fl["z1_m"] - fl["z0_m"]) * (float(r) - fl["r0_m"]) / (fl["r1_m"] - fl["r0_m"])


def slot_height(r, p):
    """Air-wash slot height [m] at radius r.  'linear' profile (LD 8.3 variant): taper h_in at r_in ->
    h_out at r_out.  'geometric' (LD 9.2 baseline): vertical gap between the roof (sleeve, nut, glass)
    and the cap cone; the radial-flow area at r is 2 pi r x this gap."""
    s = p["makeup"]["slot"]
    if s.get("profile", "linear") == "linear":
        x = (np.asarray(r, dtype=float) - s["r_in_m"]) / (s["r_out_m"] - s["r_in_m"])
        return s["h_in_m"] + (s["h_out_m"] - s["h_in_m"]) * np.clip(x, 0.0, 1.0)
    rr = np.atleast_1d(np.asarray(r, dtype=float))
    h = np.array([slot_roof_z(x, p) - slot_floor_z(x, p) for x in rr])
    return h if np.ndim(r) else float(h[0])


def pleat_pack(p):
    """Radial pleat pack (LD 8.3 variant): flank length, media area, channel mouths (flow outside -> in)."""
    pp = p["cartridge"]
    t = pp["t_media_m"]
    ro, ri, n, H = 0.5 * pp["od_m"], 0.5 * pp["id_m"], int(pp["n_pleats"]), pp["H_m"]
    s = math.sqrt(ro * ro + ri * ri - 2.0 * ro * ri * math.cos(math.pi / n))   # flank, law of cosines
    A_gross = 2.0 * n * s * H
    return dict(type="radial", n=n, depth_m=ro - ri, flank_m=s, A_gross_m2=A_gross, A_net_m2=A_gross * pp["usable_frac"],
                pitch_od_m=2 * math.pi * ro / n, pitch_id_m=2 * math.pi * ri / n,
                w_od_m=2 * math.pi * ro / n - 2 * t, w_id_m=2 * math.pi * ri / n - 2 * t,
                A_face_m2=2 * math.pi * ro * H)


def flat_pack(p):
    """Flat round mini-pleat pack (LD 9.2): straight parallel pleats across a round field; the
    panhalo_model disc formula A = A_face 2 s / pitch, s = sqrt(depth^2 + (pitch/2)^2)."""
    c = p["cartridge"]
    cart = {"type": "disc", "diameter_m": c["field_d_m"], "frame_margin_m": 0.0, "pleat_depth_m": c["pleat_depth_m"],
            "pleat_pitch_m": c["pleat_pitch_m"], "usable_frac": c["usable_frac"], "tip_width_m": c["tip_min_m"]}
    g = m.pleat_geometry(cart, c["t_media_m"])
    return dict(type="flat", cart=cart, n=g["n_pleats"], depth_m=c["pleat_depth_m"], flank_m=g["flank_m"],
                A_gross_m2=g["A_media_gross"], A_net_m2=g["A_media"], A_face_m2=g["A_face"], w_open_m=g["w_open_m"],
                open_frac=g["open_frac"], feasible=g["feasible"])


def flat_pack_fix(p):
    """Flat mini-pleat pack of the fix geometry (lead 10.2 item 3, 12.2; CAD V4), up-flow, no down-gap.

    Gross media = CAD as built (mid-surface of the folded media inside the 138 mm field, solid volume /
    thickness: 0.1082 m2, lead 12.2 item 10).  Net media = gross x (1 - potting band - comb teeth):
      potting: the potting compound wicks into the pleat ends; a band of width w inside the field edge
               is taken as blanked: f_pot = 1 - ((R - w) / R)^2;
      combs:   n ribs of width b across the pleats at |y| = y0 sit in the dirty grooves and blank a
               fraction k of the media they cover: f_comb = k n b 2 sqrt(R^2 - y0^2) / (pi R^2).
    The pleat-channel model uses the same channel geometry as the D3 pack (depth 10, pitch 2.5, laminate
    0.55 mm): the sharp-fold flank s = sqrt(depth^2 + (pitch/2)^2) and the mouth width pitch - 2 t."""
    c = p["cartridge"]
    R = 0.5 * c["field_d_m"]
    A_face = math.pi * R * R
    cart = {"type": "disc", "diameter_m": c["field_d_m"], "frame_margin_m": 0.0, "pleat_depth_m": c["pleat_depth_m"],
            "pleat_pitch_m": c["pleat_pitch_m"], "usable_frac": 1.0, "tip_width_m": c["tip_min_m"]}
    g = m.pleat_geometry(cart, c["t_media_m"])

    def net(w_pot, k_comb):
        f_pot = 1.0 - ((R - w_pot) / R) ** 2
        cb = c["comb"]
        f_comb = k_comb * cb["n"] * cb["w_m"] * 2.0 * math.sqrt(R * R - cb["y_m"] ** 2) / A_face
        return f_pot, f_comb, c["A_gross_m2"] * (1.0 - f_pot - f_comb)

    f_pot, f_comb, A_net = net(c["potting_wick_m"], c["comb"]["blocked_frac"])
    lo = net(c["potting_wick_range_m"][1], c["comb"]["blocked_frac_range"][1])[2]
    hi = net(c["potting_wick_range_m"][0], c["comb"]["blocked_frac_range"][0])[2]
    # thicker real laminate: the same fold construction at 0.55 mm instead of CAD's 0.40 mm gives less mid-surface
    k_t = folded_media_length(c["pleat_pitch_m"], c["pleat_depth_m"], c["t_media_m"]) / \
        folded_media_length(c["pleat_pitch_m"], c["pleat_depth_m"], 0.0004)
    return dict(type="flat", cart=cart, n=g["n_pleats"], depth_m=c["pleat_depth_m"], flank_m=g["flank_m"],
                A_gross_m2=c["A_gross_m2"], A_net_m2=A_net, A_face_m2=A_face, w_open_m=g["w_open_m"],
                open_frac=g["open_frac"], feasible=g["feasible"], A_sharp_fold_m2=g["A_media_gross"],
                f_potting=f_pot, f_comb=f_comb, A_net_range_m2=(lo * k_t, hi), k_laminate_055=k_t,
                usable_frac_equiv=A_net / c["A_gross_m2"])


def folded_media_length(pitch, depth, t, narc=60, K=8):
    """Mid-surface length of a folded media strip per pitch [m] for straight parallel pleats of the given
    overall depth and media thickness t: cross-section area of the strip (outer folds round with radius t/2,
    inner folds where the two flank faces meet, as cad/panhalo_v4.py build_cart_pleats) divided by t."""
    h = t / 2.0
    zb, zt = h, depth - h
    al = math.atan2(pitch / 2.0, zt - zb)
    mm = h / math.sin(al)
    arc = np.linspace(math.pi - al, al, narc)
    upper, lower = [], []
    for k in range(-K, K + 1):
        x = k * pitch / 2.0
        if k % 2 == 0:
            upper += [(x + h * math.cos(a), zt + h * math.sin(a)) for a in arc]
            lower.append((x, zt - mm))
        else:
            upper.append((x, zb + mm))
            lower += [(x + h * math.cos(a), zb - h * math.sin(a)) for a in arc]
    poly = upper + lower[::-1]
    xs = np.array([q[0] for q in poly])
    zs = np.array([q[1] for q in poly])
    area = 0.5 * abs(float(np.dot(xs, np.roll(zs, -1)) - np.dot(zs, np.roll(xs, -1))))
    return area / (K * pitch) * pitch / t


def cartridge_geometry(p):
    t = p["cartridge"]["type"]
    if t == "flat_minipleat_updraft":
        return flat_pack_fix(p)
    return flat_pack(p) if t == "flat_minipleat" else pleat_pack(p)


def cone_geometry(p):
    """Perforated cone of the stepped basket (lead 12.2 items 1-2, CAD V4): slant, gross area, holed band
    (rows of holes between the drain and bend margins), its gross area and open fraction."""
    b = p["basket"]
    (r0, z0), (r1, z1) = b["cone_top"], b["cone_bottom"]
    L = math.hypot(r0 - r1, z0 - z1)
    c = (r0 - r1) / L
    pf = b["perforation"]
    s0, s1 = pf["band_from_top_m"], pf["band_from_top_m"] + pf["band_length_m"]
    ra, rb = r0 - s0 * c, r0 - s1 * c
    A_band = math.pi * (ra + rb) * pf["band_length_m"]
    A_open = pf["holes"] * 0.25 * math.pi * pf["hole_d_m"] ** 2
    return dict(slant_m=L, angle_deg=math.degrees(math.atan2(z0 - z1, r0 - r1)), A_gross_m2=math.pi * (r0 + r1) * L,
                band_r_m=(ra, rb), A_band_m2=A_band, A_open_m2=A_open, f_band=A_open / A_band,
                f_field=math.pi / (2.0 * math.sqrt(3.0)) * (pf["hole_d_m"] / pf["pitch_m"]) ** 2)


def areas_fix(p):
    """Flow areas [m2] of the fix geometry (CAD V4 as built where CAD lists them)."""
    mk, A = p["makeup"], {}
    A["shadow gap"] = mk["shadow_gap"]["A_m2"]
    A["skirt path (narrowest)"] = mk["skirt_path"]["A_min_m2"]
    ch, an, sl, nz = mk["deck_channel"], mk["annulus"], mk["slot"], mk["nozzle"]
    A["under-deck channel at r_in"] = 2 * math.pi * ch["r_in_m"] * ch["h_m"]
    A["annulus net"] = (math.pi * (an["r_o_m"] ** 2 - an["r_i_m"] ** 2)
                        - an["ribs"] * an["rib_t_m"] * (an["r_o_m"] - an["r_i_m"]))
    A["slot inlet"] = 2 * math.pi * sl["r_in_m"] * float(slot_height(sl["r_in_m"], p))
    h_p = float(slot_height(sl["r_posts_m"], p))
    A["slot at posts net"] = 2 * math.pi * sl["r_posts_m"] * h_p - sl["posts"] * sl["post_d_m"] * h_p
    A["slot upstream of the lip"] = 2 * math.pi * sl["r_out_m"] * float(slot_height(sl["r_out_m"], p))
    A["nozzle net"] = nz["A_net_m2"]
    A["nozzle gross (no ribs)"] = 2 * math.pi * nz["r_m"] * nz["gap_m"]
    A["slot exit"] = A["nozzle net"]                       # the wall jet leaves through the nozzle (D3 key kept)
    cg = cone_geometry(p)
    A["cone gross"], A["cone holed band"], A["cone open"] = cg["A_gross_m2"], cg["A_band_m2"], cg["A_open_m2"]
    ft = p["flame_trap"]
    A["mesh face"] = ft["mesh_face_m2"]
    A["mesh flow"] = cg["A_band_m2"] if ft.get("flow_area", "holed_band") == "holed_band" else ft["mesh_face_m2"]
    b, c = p["basket"], p["cartridge"]
    r_top = b["cone_top"][0]
    h_ring = c["z_pack_bottom_m"] - (b["flange_underside_z_m"][0] + b["sheet_t_m"])
    A["flange ring plenum entry"] = 2 * math.pi * r_top * h_ring
    A["dish plenum at the cone foot"] = 2 * math.pi * b["cone_bottom"][0] * (c["z_pack_bottom_m"] - c["dish_top_z_m"])
    pk = cartridge_geometry(p)
    A["media gross"], A["media net"], A["pack face"] = pk["A_gross_m2"], pk["A_net_m2"], pk["A_face_m2"]
    A["chimney entry"] = c["chimney_entry_A_m2"]
    A["chimney narrowest"] = c["chimney_narrowest_A_m2"]
    hc = p["honeycomb"]
    pitch = 0.0254 / math.sqrt(hc["cpsi"])
    A["honeycomb face"] = math.pi * (0.5 * hc["d_m"]) ** 2
    A["honeycomb open"] = A["honeycomb face"] * ((pitch - hc["wall_m"]) / pitch) ** 2
    A["inlet guard face"] = math.pi * (0.5 * p["guard"]["d_m"]) ** 2
    A["fan eye"] = math.pi * 0.25 * (p["eye"]["d_m"] ** 2 - p["eye"].get("hub_d_m", 0.0) ** 2)
    A["exhaust seam net"] = p["seam"]["A_net_m2"]
    return A


def areas(p):
    """Flow areas [m2] of every section (net where stated)."""
    if is_fix(p):
        return areas_fix(p)
    mk, A = p["makeup"], {}
    g, ch, an, sl = mk["inlet_gap"], mk["deck_channel"], mk["annulus"], mk["slot"]
    A["inlet gap"] = 2 * math.pi * g["r_m"] * g["h_m"]
    A["under-deck channel at r_in"] = 2 * math.pi * ch["r_in_m"] * ch["h_m"]
    A["annulus net"] = (math.pi * (an["r_o_m"] ** 2 - an["r_i_m"] ** 2)
                        - an["ribs"] * an["rib_t_m"] * (an["r_o_m"] - an["r_i_m"]))
    A["slot inlet"] = 2 * math.pi * sl["r_in_m"] * float(slot_height(sl["r_in_m"], p))
    h_p = float(slot_height(sl["r_posts_m"], p))
    A["slot at posts net"] = 2 * math.pi * sl["r_posts_m"] * h_p - sl["posts"] * sl["post_d_m"] * h_p
    A["slot exit"] = 2 * math.pi * sl["r_out_m"] * float(slot_height(sl["r_out_m"], p))
    b = p["basket"]
    band_h = b["band_z_m"][1] - b["band_z_m"][0]
    A["basket band gross"] = 2 * math.pi * b["r_m"] * band_h
    A["basket band open"] = A["basket band gross"] * b["open_frac"]
    A["flame-trap mesh face"] = 2 * math.pi * p["flame_trap"]["r_m"] * band_h
    pk = cartridge_geometry(p)
    c = p["cartridge"]
    A["media gross"], A["media net"] = pk["A_gross_m2"], pk["A_net_m2"]
    if pk["type"] == "radial":
        A["cartridge outer face"] = pk["A_face_m2"]
        A["clean core"] = math.pi * (0.5 * c["core_d_m"]) ** 2
    else:
        r_f = 0.5 * c["frame_d_m"]
        g_clear = down_gap_clear(p)
        A["pack face"] = pk["A_face_m2"]
        # review fix: the down-gap runs between the filter frame and the flame-trap sleeve welded inside the band
        A["down-gap"] = math.pi * ((r_f + g_clear) ** 2 - r_f ** 2)
        A["dirty plenum entry"] = 2 * math.pi * r_f * c["plenum_h_m"]
        A["clean plenum at chimney"] = 2 * math.pi * c["r_chimney_m"] * c["clean_plenum_h_m"]
    hc = p["honeycomb"]
    pitch = 0.0254 / math.sqrt(hc["cpsi"])
    A["honeycomb face"] = math.pi * (0.5 * hc["d_m"]) ** 2
    A["honeycomb open"] = A["honeycomb face"] * ((pitch - hc["wall_m"]) / pitch) ** 2
    A["inlet guard face"] = math.pi * (0.5 * p["guard"]["d_m"]) ** 2
    A["fan eye"] = math.pi * (0.5 * p["eye"]["d_m"]) ** 2
    rv = p["reveal"]
    A["exhaust reveal net"] = 2 * math.pi * rv["r_m"] * rv["h_m"] * (1.0 - rv["strut_block"])
    return A


def down_gap_wall(p):
    """Basket wall (inner face) to filter frame [m]: LD 9.2 '3.6 mm' (3.65 from the radii)."""
    return p["basket"]["r_m"] - p["basket"]["sheet_t_m"] - 0.5 * p["cartridge"]["frame_d_m"]


def down_gap_clear(p):
    """Down-gap clear of the two-layer flame-trap sleeve inside the band [m] (2.93 mm)."""
    return down_gap_wall(p) - p["flame_trap"].get("sleeve_t_m", 0.0)


def cap_top_z(r, p):
    """Cartridge cap top surface [m]: flat z0 inside r0, cone to (r1, z1) (LD 9.2)."""
    fl = p["makeup"]["slot"]["floor"]
    if r <= fl["r0_m"]:
        return fl["z0_m"]
    return fl["z0_m"] + (fl["z1_m"] - fl["z0_m"]) * (r - fl["r0_m"]) / (fl["r1_m"] - fl["r0_m"])


def clean_wedge_h(r, p):
    """Clean plenum height [m] between the pack top and the cap underside at radius r."""
    c = p["cartridge"]
    return cap_top_z(r, p) - c.get("t_cap_m", 0.001) - c["z_pack_top_m"]


def _radial_grad(Qr, r, h, rho, mu):
    """Local pressure gradient [Pa/m] of radial flow Qr between plates of gap h at radius r:
    max(laminar 6 mu Q / (pi r h^3), Blasius on D_h = 2h)."""
    lam = 6.0 * mu * Qr / (math.pi * r * h ** 3)
    V = Qr / (2 * math.pi * r * h)
    Re = max(rho * V * 2 * h / mu, 1e-9)
    return max(lam, 0.316 * Re ** -0.25 / (2 * h) * 0.5 * rho * V * V)


def cartridge_friction(Q, p, rho, mu, n=400):
    """Distributed friction [Pa] of the flat up-flow cartridge (review fix; same method as
    analysis/spec_v2/v3_spec_sizing.py): flow-weighted mean drops of
    - the down-gap (flow enters uniformly along the band height above the pack bottom; laminar
      4 mu Q L / (W g^3), Blasius check),
    - the dirty plenum (entry at the frame radius, uniform withdrawal into the pack field),
    - the clean wedge (uniform outflow from the pack, converging to the chimney).
    Returns dict(gap, dirty, clean)."""
    b, c = p["basket"], p["cartridge"]
    zb0, zb1 = b["band_z_m"]
    f_gap = min(max((zb1 - c["z_pack_bottom_m"]) / (zb1 - zb0), 0.0), 1.0)
    Qg = f_gap * Q
    L = zb1 - c["z_pack_bottom_m"]
    g = down_gap_clear(p)
    r_f = 0.5 * c["frame_d_m"]
    W = 2 * math.pi * (r_f + 0.5 * g)
    lam = 4.0 * mu * Qg * L / (W * g ** 3)
    V = Qg / (W * g)
    Re = max(rho * V * 2 * g / mu, 1e-9)
    gap = max(lam, 0.316 * Re ** -0.25 / (2 * g) * 0.5 * rho * V * V * L / 2.0)
    # dirty plenum: r_f inward; Q(r) = Q r^2 / R^2 inside the field radius R
    R, h = 0.5 * c["field_d_m"], c["plenum_h_m"]
    r = np.linspace(1e-4, r_f, n + 1)
    Qr = np.where(r < R, Q * r ** 2 / R ** 2, Q)
    gr = np.array([_radial_grad(Qr[i], r[i], h, rho, mu) for i in range(len(r))])
    dp = np.array([np.trapezoid(gr[i:], r[i:]) for i in range(len(r))])
    dirty = float(np.trapezoid(dp * np.where(r < R, 2 * r / R ** 2, 0.0), r))
    # clean wedge: from where the flow leaves the pack (r) in to the chimney wall
    r0 = c.get("r_chimney_out_m", c["r_chimney_m"])
    r = np.linspace(r0, R, n + 1)
    Qr = Q * (R ** 2 - r ** 2) / R ** 2
    gr = np.array([_radial_grad(max(Qr[i], 1e-12), r[i], clean_wedge_h(r[i], p), rho, mu) for i in range(len(r))])
    dp = np.array([np.trapezoid(gr[:i + 1], r[:i + 1]) for i in range(len(r))])
    clean = float(np.trapezoid(dp * 2 * r / R ** 2, r))
    return dict(gap=gap, dirty=dirty, clean=clean)


def cap_top_z_fix(r, p, cm=None):
    """Cartridge cap top [m] of the fix geometry.  As built (CAD V4): z -12.7 inside r 40 (raised over the flared
    chimney mouth), a ramp to the cone start (42, -13.5), straight cone to (74, -17.9).  CFD as modelled (cm):
    flat -13.5 inside r 42, then slope -0.125 (the nozzle contraction beyond r 68 lies outside the pack)."""
    fl = p["makeup"]["slot"]["floor"]
    if cm is not None:
        r0 = cm["cap_flat_inside_r_m"]
        return fl["z0_m"] if r <= r0 else fl["z0_m"] - 0.125 * (r - r0)
    c = p["cartridge"]
    ri, zi = c["cap_inner_flat_r_m"], c["cap_inner_top_z_m"]
    if r <= ri:
        return zi
    if r <= fl["r0_m"]:
        return zi + (fl["z0_m"] - zi) * (r - ri) / (fl["r0_m"] - ri)
    return fl["z0_m"] + (fl["z1_m"] - fl["z0_m"]) * (r - fl["r0_m"]) / (fl["r1_m"] - fl["r0_m"])


def fume_parts_fix(Q, rho, mu, p, K_clean, cm=None, step=None, media_mult=1.0, pf=None, n=300):
    """Losses [Pa] from the dome to the fan eye of the fix geometry for a hot-gas volume flow Q [m3/s].

    cm None: as built (CAD V4).  cm = cfd_fix_as_modelled: the interior fix CFD's own geometry (cone as a
    40 % open plate with the mesh on its gross area, flat 4.0 mm ring plenum, media 0.108 m2 x pleat factor,
    no channel contraction, 13.48 cm2 chimney entry, 1.0 mm cap); step = (r_top, dr) of a CFD variant.
    Returns (dp dict keyed by FUME_ELEMENTS_FIX (guard, eye, seam included for as built), info dict)."""
    q = lambda V: 0.5 * rho * V * V
    b, c, ft = p["basket"], p["cartridge"], p["flame_trap"]
    R = 0.5 * c["field_d_m"]
    db = m.load_media()
    med, meta = db["media"][c["media"]], db["_meta"]
    dp, info = {}, {}
    f_mesh = m.screen_open_fraction(ft["wire_d_m"], ft["mesh_per_inch"])
    if cm is None:
        cg = cone_geometry(p)
        r_top, r_bot = b["cone_top"][0], b["cone_bottom"][0]
        V_band = Q / cg["A_band_m2"]
        K_c = m.K_perforated(cg["f_band"], b["sheet_t_m"] / b["perforation"]["hole_d_m"])
        dp["perforated cone (717 holes)"] = K_c * q(V_band)
        A_mesh = cg["A_band_m2"] if ft.get("flow_area", "holed_band") == "holed_band" else ft["mesh_face_m2"]
        h_ring0 = c["z_pack_bottom_m"] - (b["flange_underside_z_m"][0] + b["sheet_t_m"])
        slope = (b["flange_underside_z_m"][0] - b["flange_underside_z_m"][1]) / (b["r_m"] - r_top)
        h_dish = c["z_pack_bottom_m"] - c["dish_top_z_m"]
        info.update(cone_K=K_c, cone_f=cg["f_band"], V_band=V_band, V_holes=V_band / cg["f_band"])
    else:
        r_top, dr = step if step else (cm["cone"]["top"][0], cm["cone"]["top"][0] - cm["cone"]["bottom"][0])
        r_bot = r_top - dr
        dz = cm["cone"]["top"][1] - cm["cone"]["bottom"][1]
        A_g = math.pi * (r_top + r_bot) * math.hypot(dr, dz)
        V_band = Q / A_g
        K_c = m.K_perforated(cm["cone"]["open_frac"], cm["cone"]["sheet_t_m"] / cm["cone"]["hole_d_m"])
        dp["perforated cone (717 holes)"] = K_c * q(V_band)
        A_mesh = A_g
        h_ring0 = c["z_pack_bottom_m"] - (cm["flange_underside_z_m"][0] + 0.001)
        slope = 0.0
        h_dish = c["z_pack_bottom_m"] - cm["dish_top_z_m"]
        info.update(cone_K=K_c, cone_f=cm["cone"]["open_frac"], V_band=V_band, A_cone_gross=A_g)
    V_m = Q / A_mesh
    Re_w = rho * (V_m / f_mesh) * ft["wire_d_m"] / mu
    dp["flame-trap mesh sleeve"] = ft["layers"] * m.K_screen(f_mesh, Re_w) * q(V_m)
    info.update(V_mesh=V_m, Re_wire=Re_w, mesh_open_frac=f_mesh, A_mesh=A_mesh)
    # dirty plenum: uniform pack flux; the pack outside the cone top is fed outward through the ring over the flange,
    # the pack inside the cone foot inward over the dish; K on the ring entry velocity + flow-weighted friction
    Q_ring = Q * (1.0 - (r_top / R) ** 2)
    A_ring = 2 * math.pi * r_top * h_ring0
    rr = np.linspace(r_top, R, n + 1)
    hr = h_ring0 + slope * (rr - r_top)
    Qr = Q_ring * (R ** 2 - rr ** 2) / (R ** 2 - r_top ** 2)
    gr = np.array([_radial_grad(max(Qr[i], 1e-12), rr[i], hr[i], rho, mu) for i in range(len(rr))])
    dpr = np.array([np.trapezoid(gr[:i + 1], rr[:i + 1]) for i in range(len(rr))])
    fr_ring = float(np.trapezoid(dpr * 2 * rr / (R ** 2 - r_top ** 2), rr))
    rd = np.linspace(1e-4, r_bot, n + 1)
    Qd = Q * rd ** 2 / R ** 2
    gd = np.array([_radial_grad(max(Qd[i], 1e-12), rd[i], h_dish, rho, mu) for i in range(len(rd))])
    dpd = np.array([np.trapezoid(gd[i:], rd[i:]) for i in range(len(rd))])
    fr_dish = float(np.trapezoid(dpd * 2 * rd / r_bot ** 2, rd))
    w_ring, w_dish = Q_ring / Q, (r_bot / R) ** 2
    dp["dirty plenum (dish and flange ring)"] = c["K_plenum"] * q(Q_ring / A_ring) * w_ring + w_ring * fr_ring + w_dish * fr_dish
    info.update(Q_ring_frac=w_ring, V_ring_entry=Q_ring / A_ring, A_ring=A_ring, friction_ring=fr_ring, friction_dish=fr_dish)
    # media and pleat channels
    pk = cartridge_geometry(p)
    A_net = cm["media_area_m2"] if cm is not None else pk["A_net_m2"]
    v_med = Q / A_net
    lin = (v_med / meta["v_ref_mps"]) * (mu / m.mu_air(meta["T_ref_C"]))
    dp["pleat media"] = med["dp_ref_Pa"] * lin * media_mult
    pff = (cm["pleat_factor"] if cm is not None else pleat_channel_factor(p, media_mult)) if pf is None else pf
    sig = max(pk["open_frac"], 0.05)
    U_ch = Q / pk["A_face_m2"] / sig
    K_ce = 0.0 if (cm is not None and not cm.get("pack_channel_contraction", True)) else 0.5 * (1.0 - sig) ** 0.75 + (1.0 - sig) ** 2
    dp["pleat channels"] = (pff - 1.0) * dp["pleat media"] + K_ce * q(U_ch)
    info.update(media_velocity=v_med, pleat_factor=pff, U_channel=U_ch, A_media_net=A_net)
    # clean plenum (wedge under the cap, converging) + turn up into the chimney mouth
    rc = c["r_chimney_m"]
    A_ce = 2 * math.pi * cm["chimney_entry_r_m"] * cm["chimney_entry_h_m"] if cm is not None else c["chimney_entry_A_m2"]
    f_out = 1.0 - (rc / R) ** 2
    V_cl = f_out * Q / A_ce
    t_cap = cm["t_cap_m"] if cm is not None else c["t_cap_m"]
    r0 = c.get("r_chimney_out_m", rc)
    rw = np.linspace(r0, R, n + 1)
    Qw = Q * (R ** 2 - rw ** 2) / R ** 2
    hw = np.array([cap_top_z_fix(x, p, cm) - t_cap - c["z_pack_top_m"] for x in rw])
    gw = np.array([_radial_grad(max(Qw[i], 1e-12), rw[i], hw[i], rho, mu) for i in range(len(rw))])
    dpw = np.array([np.trapezoid(gw[:i + 1], rw[:i + 1]) for i in range(len(rw))])
    fr_clean = float(np.trapezoid(dpw * 2 * rw / R ** 2, rw))
    dp["clean plenum + chimney mouth"] = K_clean * q(V_cl) + fr_clean
    info.update(V_chimney_entry=V_cl, A_chimney_entry=A_ce, q_chimney_entry=q(V_cl), friction_clean=fr_clean,
                clean_h_min=float(hw.min()))
    # honeycomb
    hc = p["honeycomb"]
    hcc = honeycomb_channel(p)
    A_hf = math.pi * (0.5 * hc["d_m"]) ** 2
    u_ch = Q / (A_hf * hcc["OFA"])
    L_hc = cm["honeycomb_L_m"] if cm is not None else hc["L_m"]
    dp["carbon honeycomb"] = hc["fRe_coeff"] * mu * L_hc * u_ch / hcc["D_h_m"] ** 2 + hc["K_minor"] * q(u_ch)
    info.update(honeycomb_channel=u_ch, honeycomb_face=Q / A_hf)
    if cm is None:
        g = p["guard"]
        V_g = Q / (math.pi * (0.5 * g["d_m"]) ** 2)
        dp["inlet guard"] = m.K_perforated(g["open_frac"], g["t_m"] / g["hole_d_m"]) * q(V_g)
        A_eye = math.pi * 0.25 * (p["eye"]["d_m"] ** 2 - p["eye"].get("hub_d_m", 0.0) ** 2)
        V_eye = Q / A_eye
        dp["fan eye (net of the hub cup)"] = p["eye"]["K"] * q(V_eye)
        sm = p["seam"]
        V_s = Q / sm["A_net_m2"]
        fr_seam = 12.0 * mu * V_s * sm["L_m"] / sm["w_normal_m"] ** 2
        dp["collector + 30-degree seam"] = sm["K"] * q(V_s) + fr_seam
        info.update(guard=V_g, eye=V_eye, seam=V_s, friction_seam=fr_seam)
    return dp, info


def fix_cfd_replica(case, p, K_clean, Cmk=None):
    """This model's rules on the interior fix CFD case as modelled (geometry, 25 C dry make-up air, the CFD's own
    gas temperatures and mass flow), against the CFD's probe pressures.  Returns the element losses and the CFD
    values: dome (volume mean), dome -> outside the cone, across the cone, pack, clean plenum -> chimney foot,
    honeycomb, and the total from the dome to the top of the honeycomb (total pressure)."""
    cm_ = fix_cfd_metrics(case, p) if isinstance(case, str) else case
    cm = p["cfd_fix_as_modelled"]
    prm = cm_.get("params", {})
    step = (prm.get("step_r", 50.0) * 1e-3, prm.get("step_dr", 9.0) * 1e-3)
    T_c, T_e = cm_["T_cart_inlet_massavg_C"], cm_["T_exhaust_massavg_C"]
    T = 0.5 * (T_c + T_e)
    rho, mu = m.rho_air(T), m.mu_air(T)
    Q = cm_["mdot_out_gs"] * 1e-3 / rho
    dp, info = fume_parts_fix(Q, rho, mu, p, K_clean, cm=cm, step=step, pf=prm.get("media_pf", cm["pleat_factor"]))
    mk = makeup_parts_cfd_fix(cm_["Q_makeup_Ls"] * 1e-3, p, noz_gap=_case_noz_gap(cm_), T_mk=_cfd_T_makeup(cm_))
    C = makeup_calibration_fix(p)["C"] if Cmk is None else Cmk
    cfd = dict(dome=-cm_["p_dome_volavg_Pa"], cone=cm_["dp_band_Pa"], pack=cm_["dp_pack_Pa"],
               clean_to_foot_static=cm_["p_clean_plenum_Pa"] - cm_["p_chimney_foot_Pa"], honeycomb=cm_["dp_honeycomb_Pa"],
               dome_to_top_total=cm_["p_dome_volavg_Pa"] - cm_["p_outlet_total_Pa"], room_to_top_total=-cm_["p_outlet_total_Pa"],
               room_to_core=cm_["dp_room_to_core_Pa"], room_to_outlet_static=cm_["dp_room_to_outlet_static_Pa"])
    one = dict(dome=mk["entry"] + C * mk["resolved"],
               cone=dp["perforated cone (717 holes)"] + dp["flame-trap mesh sleeve"],
               pack=dp["pleat media"] + dp["pleat channels"],
               dirty=dp["dirty plenum (dish and flange ring)"], clean=dp["clean plenum + chimney mouth"],
               honeycomb=dp["carbon honeycomb"])
    one["dome_to_top_total"] = sum(dp.values())
    one["room_to_top_total"] = one["dome"] + one["dome_to_top_total"]
    return dict(case=cm_.get("name", case), Q_Lps=cm_["Q_out_Ls"], T_gas_C=T, rho=rho, Q_gas=Q, dp=dp, info=info,
                one_d=one, cfd=cfd, makeup=mk, variant=prm.get("variant"), T_makeup_C=_cfd_T_makeup(cm_))


@lru_cache(maxsize=8)
def _fume_cal_cached(key):
    p = json.loads(key)
    cal = p["makeup"]["calibration"]
    base = fix_cfd_replica(cal["case"], p, 0.0)
    q_ce = base["info"]["q_chimney_entry"]
    target = base["cfd"]["dome_to_top_total"]
    K = (target - base["one_d"]["dome_to_top_total"]) / q_ce
    rows = []
    for name in [cal["case"]] + list(cal["check_cases"]):
        cm_ = fix_cfd_metrics(name, p)
        if cm_ is None:
            continue
        r = fix_cfd_replica(cm_, p, K)
        rows.append(dict(case=name, variant=r["variant"], Q_Lps=r["Q_Lps"], T_gas_C=r["T_gas_C"], T_makeup_C=r["T_makeup_C"],
                         **{"oned_" + k: v_ for k, v_ in r["one_d"].items()}, **{"cfd_" + k: v_ for k, v_ in r["cfd"].items()}))
    # local alternative: K from the clean-plenum -> chimney-foot static drop less the dynamic pressure at the foot
    # (honeycomb face velocity) - a check on the fitted K, not used
    cm0 = fix_cfd_metrics(cal["case"], p)
    q_foot = cm0["p_outlet_total_Pa"] - cm0["p_outlet_static_Pa"]
    K_local = (base["cfd"]["clean_to_foot_static"] - q_foot - base["info"]["friction_clean"]) / q_ce
    return dict(K_clean=K, K_local=K_local, q_chimney_entry=q_ce, target_Pa=target, rows=rows, case=cal["case"],
                q_foot_Pa=q_foot)


def fume_calibration_fix(p=None):
    """K of the clean plenum and the turn up into the chimney mouth, fitted so that this model's losses from the
    dome to the top of the honeycomb equal the interior fix CFD's (winner, Medium; total pressure); every other
    fix case is a check."""
    p = p or load_v2()
    key = json.dumps({k: p[k] for k in ("makeup", "cfd_fix_as_modelled", "glass", "basket", "cartridge", "flame_trap",
                                         "honeycomb")}, sort_keys=True)
    return _fume_cal_cached(key)


def honeycomb_channel(p):
    hc = p["honeycomb"]
    pitch = 0.0254 / math.sqrt(hc["cpsi"])
    return dict(pitch_m=pitch, D_h_m=pitch - hc["wall_m"], OFA=((pitch - hc["wall_m"]) / pitch) ** 2,
                volume_m3=math.pi * (0.5 * hc["d_m"]) ** 2 * hc["L_m"],
                mass_g=math.pi * (0.5 * hc["d_m"]) ** 2 * hc["L_m"] * 1e6 * hc["bulk_density_gcm3"])


def basket_underside_z(r, p):
    """Underside of the basket [m] at radius r: D3 flat tray at z -36; fix geometry (CAD V4): dish z -43
    inside r 41, perforated cone to (r 50, z -36), flange falling to z -37 at r 74."""
    b = p["basket"]
    if b.get("type") != "stepped_cone":
        return -0.036
    (r0, z0), (r1, z1) = b["cone_top"], b["cone_bottom"]
    if r <= r1:
        return b["dish_underside_z_m"]
    if r <= r0:
        return z1 + (z0 - z1) * (r - r1) / (r0 - r1)
    fz = b["flange_underside_z_m"]
    return fz[0] + (fz[1] - fz[0]) * (r - r0) / (b["r_m"] - r0)


def dome_volume_L(p, seat=0, depth_m=None, floor_r_m=None, z_plane=None, n=600):
    """Gas volume [L] under the lid for one pan seat: dome above the pan-rim plane (glass underside,
    minus the basket footprint r < r_basket down to the tray underside at z -36) + the pan interior
    (frustum).  Above r 140 (rim region of the 12-12.5 in seats) the glass edge height is held."""
    dv = p["dome_volume"]
    r_seat = p["rim_seats"]["r_m"][seat]
    depth = dv["pan_depth_m"][seat] if depth_m is None else depth_m
    rf = dv["pan_floor_r_m"][seat] if floor_r_m is None else floor_r_m
    planes = p["rim_seats"].get("z_plane_m")
    zp = (planes[seat] if planes else p["rim_seats"]["z_plane_10in_m"]) if z_plane is None else z_plane
    rb = p["basket"]["r_m"]
    r_edge = 0.5 * p["glass"]["D_m"]
    r = np.linspace(0.0, r_seat, n + 1)
    top = np.array([basket_underside_z(ri, p) if ri <= rb else glass_z_under(min(ri, r_edge - 1e-9), p) for ri in r])
    h = np.maximum(top - zp, 0.0)
    v_dome = float(np.trapezoid(2 * math.pi * r * h, r))
    v_pan = math.pi * depth / 3.0 * (r_seat ** 2 + r_seat * rf + rf ** 2)
    return dict(V_L=1e3 * (v_dome + v_pan), V_above_rim_L=1e3 * v_dome, V_pan_L=1e3 * v_pan,
                seat=p["rim_seats"]["label"][seat], depth_mm=depth * 1e3)


# ----------------------------------------------------------------------------
# make-up path
# ----------------------------------------------------------------------------
def tapered_slot_friction(Q, p, rho, mu, n=600):
    """Friction [Pa] of radial outflow Q [m3/s] in the tapered air-wash slot: local gradient
    max(laminar 6 mu Q / (pi r h^3), Blasius f/(2h) rho V^2/2), integrated r_in -> r_out.
    Reduces to panhalo_model.radial_slot_friction for a constant height (test)."""
    s = p["makeup"]["slot"]
    r = np.linspace(s["r_in_m"], s["r_out_m"], n + 1)
    h = slot_height(r, p)
    V = Q / (2 * math.pi * r * h)
    lam = 6.0 * mu * Q / (math.pi * r * h ** 3)
    Re = np.maximum(rho * V * 2 * h / mu, 1e-9)
    turb = 0.316 * Re ** -0.25 / (2 * h) * 0.5 * rho * V ** 2
    return float(np.trapezoid(np.maximum(lam, turb), r))


def makeup_parts(Q_mk, p, T_C=None):
    """Uncalibrated loss parts [Pa] of the make-up path for a room-air volume flow Q_mk [m3/s]
    (velocities at the make-up air temperature), plus the check-skirt opening pressure."""
    amb, mk = p["ambient"], p["makeup"]
    T = (amb["T_C"] if amb.get("T_makeup_C") is None else amb["T_makeup_C"]) if T_C is None else T_C
    rho, mu = m.rho_at(amb, T), m.mu_air(T)
    A = areas(p)
    q = lambda V: 0.5 * rho * V * V
    Q = max(Q_mk, 0.0)
    an, sl, ch = mk["annulus"], mk["slot"], mk["deck_channel"]
    V_an = Q / A["annulus net"]
    Dh = 2 * (an["r_o_m"] - an["r_i_m"])
    f = m.duct_friction_factor(rho * V_an * Dh / mu, 96.0)
    parts = {
        "inlet gap": mk["inlet_gap"]["K"] * q(Q / A["inlet gap"]),
        "under-deck channel": m.radial_slot_friction(Q, ch["h_m"], ch["r_in_m"], ch["r_out_m"], rho, mu) if Q > 0 else 0.0,
        "annulus (entry turn + friction)": (an["K_entry"] * q(max(Q / A["under-deck channel at r_in"], V_an))
                                            + f * an["L_m"] / Dh * q(V_an)),
        "air-wash slot (R4 turn, taper, posts, exit)": (sl["K_turn"] * q(Q / A["slot inlet"])
                                                        + (tapered_slot_friction(Q, p, rho, mu) if Q > 0 else 0.0)
                                                        + sl["K_posts"] * q(Q / A["slot at posts net"])
                                                        + sl["K_exit"] * q(Q / A["slot exit"])),
    }
    sk = mk["check_skirt"]
    skirt = sk["dp_open_Pa"] * min(1.0, Q / (sk["Q_full_open_Lps"] * 1e-3)) if sk["fitted"] else 0.0
    vel = dict(inlet_gap=Q / A["inlet gap"], channel_r_in=Q / A["under-deck channel at r_in"], annulus=V_an,
               slot_inlet=Q / A["slot inlet"], slot_posts=Q / A["slot at posts net"], slot_exit=Q / A["slot exit"])
    return parts, skirt, vel


def cfd_airwash_ksum(Q_aw, p, K_turn):
    """The same element rules applied to the air-wash path of the CFD geometry (phgeom DEFAULTS):
    total-pressure inlet at the annulus top (no entry loss), annulus r 45-52 x 10 mm, 90-degree
    turn at the hole edge into a 4 mm slot r 52 -> 64, exit loss at r 64.  Dry air at 25 C as in the CFD."""
    c = p["cfd_geometry_for_calibration"]
    rho, mu = m.rho_air(25.0), m.mu_air(25.0)
    q = lambda V: 0.5 * rho * V * V
    A_an = math.pi * (c["r_hole_m"] ** 2 - c["r_basket_m"] ** 2)
    V_an = Q_aw / A_an
    Dh = 2 * (c["r_hole_m"] - c["r_basket_m"])
    f = m.duct_friction_factor(rho * V_an * Dh / mu, 96.0)
    V_si = Q_aw / (2 * math.pi * c["r_hole_m"] * c["slot_h_m"])
    V_so = Q_aw / (2 * math.pi * c["r_flange_m"] * c["slot_h_m"])
    return (f * c["L_ann_m"] / Dh * q(V_an) + K_turn * q(V_si)
            + m.radial_slot_friction(Q_aw, c["slot_h_m"], c["r_hole_m"], c["r_flange_m"], rho, mu) + 1.0 * q(V_so))


def load_cfd(p=None):
    """Reviewed CFD results (analysis/cfd/results.json) and, if present, the final-geometry results."""
    p = p or load_v2()
    with open(_path(p["heat_pickup"]["cfd_results"]), "r", encoding="utf-8") as fh:
        res = json.load(fh)
    out = dict(cases=res["cases"], source="analysis/cfd/results.json", final=None)
    fpath = _path(p["heat_pickup"]["cfd_final_results"])
    if os.path.exists(fpath):
        try:
            with open(fpath, "r", encoding="utf-8") as fh:
                out["final"] = json.load(fh)
            out["final_path"] = "analysis/cfd/final/final_results.json"
        except (OSError, ValueError) as exc:          # present but unreadable: say so, do not guess
            out["final_error"] = repr(exc)
    return out


@lru_cache(maxsize=8)
def _calibration_cached(key):
    p = json.loads(key)
    cfd = load_cfd(p)["cases"]
    cal = p["makeup"]["calibration"]
    rows = []
    for name in p["heat_pickup"]["cfd_cases"]:
        c = cfd[name]
        Q_aw, dp = c["Q_aw_Ls"] * 1e-3, -c["p_dome_volavg_Pa"]
        ks_sharp = cfd_airwash_ksum(Q_aw, p, cal["K_turn_sharp_cfd"])
        ks_low = cfd_airwash_ksum(Q_aw, p, cal["K_turn_cfd_low"])
        rows.append(dict(case=name, Q_out_Lps=c["Q_out_Ls"], Q_aw_Lps=c["Q_aw_Ls"], p_dome_cfd_Pa=dp,
                         p_glass_max_cfd_Pa=-c["p_glass_max_Pa"], ksum_sharp_Pa=ks_sharp, ksum_lowK_Pa=ks_low,
                         C_central=dp / ks_sharp, C_high=dp / ks_low))
    Cc = float(np.mean([r["C_central"] for r in rows]))
    Ch = float(np.mean([r["C_high"] for r in rows]))
    return dict(C=Cc, C_low=1.0, C_high=Ch, rows=rows,
                C_spread=float(np.ptp([r["C_central"] for r in rows])),
                glass_to_dome_ratio=float(np.mean([r["p_glass_max_cfd_Pa"] / r["p_dome_cfd_Pa"] for r in rows])))


def makeup_calibration(p=None):
    """Factor C on the make-up K-sum from the reviewed CFD (see data/v2_final.json)."""
    p = p or load_v2()
    key = json.dumps({k: p[k] for k in ("makeup", "cfd_geometry_for_calibration", "heat_pickup")}, sort_keys=True)
    return _calibration_cached(key)


def rim_conductance(p, rim="central"):
    """Laminar rim-seepage conductance [m3/s per Pa]: 'central', 'low', 'high', 'sealed' or a
    number = L/s at 10 Pa."""
    r = p["rim"]
    if rim == "sealed":
        return 0.0
    if rim == "central":
        q10 = r["seep_Lps_at_10Pa"]
    elif rim == "low":
        q10 = r["seep_range_Lps_at_10Pa"][0]
    elif rim == "high":
        q10 = r["seep_range_Lps_at_10Pa"][1]
    else:
        q10 = float(rim)
    return q10 * 1e-3 / 10.0


# ----------------------------------------------------------------------------
# FIX GEOMETRY (lead decisions 10 and 12, CAD V4): make-up path, CFD replica, calibration
# ----------------------------------------------------------------------------
MAKEUP_ELEMENTS_FIX = ["fresh-air shadow gap under the drum", "under the drum skirt and over the hub step",
                       "under-deck channel", "turn into the hub annulus + annulus",
                       "air-wash slot (turn under the sleeve, posts, friction)", "air-wash nozzle (contraction, ribs, exit)"]
FUME_ELEMENTS_FIX = ["perforated cone (717 holes)", "flame-trap mesh sleeve", "dirty plenum (dish and flange ring)",
                     "pleat media", "pleat channels", "clean plenum + chimney mouth", "carbon honeycomb", "inlet guard",
                     "fan eye (net of the hub cup)", "collector + 30-degree seam"]
ELEMENTS_FIX = MAKEUP_ELEMENTS_FIX + FUME_ELEMENTS_FIX


def profile_friction(Q, r, h, rho, mu):
    """Friction [Pa] of radial flow Q [m3/s] between surfaces a local gap h(r) apart (arrays), integrated
    over r: max(laminar 6 mu Q / (pi r h^3), Blasius on D_h = 2h) (the rule of tapered_slot_friction)."""
    r, h = np.asarray(r, dtype=float), np.asarray(h, dtype=float)
    if Q <= 0:
        return 0.0
    V = Q / (2 * math.pi * r * h)
    lam = 6.0 * mu * Q / (math.pi * r * h ** 3)
    Re = np.maximum(rho * V * 2 * h / mu, 1e-9)
    turb = 0.316 * Re ** -0.25 / (2 * h) * 0.5 * rho * V ** 2
    return float(np.trapezoid(np.maximum(lam, turb), r))


def makeup_parts_fix(Q_mk, p, T_C):
    """Make-up path of the fix geometry for a room-air flow Q_mk [m3/s] arriving at T_C [C].
    Returns (entry, resolved, velocities): per element the part the interior fix CFD lumps into its own
    assumed entry loss (shadow gap, skirt path, deck channel, turn into the annulus, posts; NOT calibrated)
    and the part it resolves (annulus friction, turn under the sleeve end, slot friction, nozzle
    contraction, ribs and exit; multiplied by C)."""
    amb, mk = p["ambient"], p["makeup"]
    rho, mu = m.rho_at(amb, T_C), m.mu_air(T_C)
    A = areas_fix(p)
    q = lambda V: 0.5 * rho * V * V
    Q = max(Q_mk, 0.0) * m.rho_ambient(amb) / rho          # volume flow at the make-up temperature
    sg, sk, ch, an, sl, nz = (mk[k] for k in ("shadow_gap", "skirt_path", "deck_channel", "annulus", "slot", "nozzle"))
    V_an = Q / A["annulus net"]
    Dh = 2 * (an["r_o_m"] - an["r_i_m"])
    f = m.duct_friction_factor(rho * V_an * Dh / mu, 96.0)
    V_n = Q / A["nozzle net"]
    # friction through the contraction from the slot (r_out) to the lip crest, gap linear in r
    rr = np.linspace(sl["r_out_m"], nz["r_m"], 101)
    hh = np.linspace(float(slot_height(sl["r_out_m"], p)), nz["gap_m"], 101)
    e, r_ = MAKEUP_ELEMENTS_FIX, {}
    ent = {e[0]: sg["K"] * q(Q / A["shadow gap"]),
           e[1]: sk["K"] * q(Q / A["skirt path (narrowest)"]),
           e[2]: m.radial_slot_friction(Q, ch["h_m"], ch["r_in_m"], ch["r_out_m"], rho, mu) if Q > 0 else 0.0,
           e[3]: an["K_entry"] * q(max(Q / A["under-deck channel at r_in"], V_an)),
           e[4]: sl["K_posts"] * q(Q / A["slot at posts net"]),
           e[5]: 0.0}
    r_[e[0]] = r_[e[1]] = r_[e[2]] = 0.0
    r_[e[3]] = f * an["L_m"] / Dh * q(V_an)
    r_[e[4]] = sl["K_turn"] * q(Q / A["slot inlet"]) + (tapered_slot_friction(Q, p, rho, mu) if Q > 0 else 0.0)
    r_[e[5]] = (nz["K_contraction"] + nz["K_ribs"] + nz["K_exit"]) * q(V_n) + profile_friction(Q, rr, hh, rho, mu)
    vel = dict(shadow_gap=Q / A["shadow gap"], skirt_path=Q / A["skirt path (narrowest)"],
               channel_r_in=Q / A["under-deck channel at r_in"], annulus=V_an, slot_inlet=Q / A["slot inlet"],
               slot_posts=Q / A["slot at posts net"], slot_upstream_lip=Q / A["slot upstream of the lip"],
               nozzle=V_n, slot_exit=V_n, inlet_gap=Q / A["shadow gap"], T_makeup_C=T_C, rho_makeup=rho)
    return ent, r_, vel


def makeup_dp_fix(Q_mk, p, C, T_C):
    """Calibrated make-up loss [Pa] = entry parts + C x resolved parts, and its breakdown."""
    ent, res, vel = makeup_parts_fix(Q_mk, p, T_C)
    dp = {k: ent[k] + C * res[k] for k in MAKEUP_ELEMENTS_FIX}
    return sum(dp.values()), dp, ent, res, vel


# --- interior fix CFD: metrics, replica of its geometry, calibration ---------------------------------
def fix_cfd_metrics(name, p=None):
    """metrics.json of an interior fix CFD case (analysis/cfd/fix/cases/<name>/), or None if absent."""
    p = p or load_v2()
    root = _path(p["makeup"]["calibration"]["results_dir"]) if is_fix(p) else _path("../cfd/fix/cases")
    f = os.path.join(root, name, "metrics.json")
    if not os.path.exists(f):
        return None
    try:
        with open(f, "r", encoding="utf-8") as fh:
            d = json.load(fh)
    except (OSError, ValueError):
        return None
    d["_file"] = os.path.relpath(f, os.path.dirname(os.path.dirname(HERE)))      # project-relative
    return d


@lru_cache(maxsize=4)
def _winner_slot_profile(path):
    with open(path, "r", encoding="utf-8") as fh:
        w = json.load(fh)
    return np.asarray(w["slot"]["cap_top_profile"], dtype=float)       # r mm, z mm, normal gap mm


def makeup_parts_cfd_fix(Q_mk, p, cm=None, noz_gap=None, T_mk=None):
    """The same element rules on the make-up path AS MODELLED in the interior fix CFD (dry air at its make-up
    temperature, 25 C in the interior study, T_mk in the coupled runs; Q_mk referred to 25 C as the CFD reports it):
    lumped entry K 0.94 on the annulus velocity (the CFD's own assumption: shadow gap, deck channel, turn into the
    annulus, posts), annulus without ribs (13.56 cm2), turn under the sleeve end, slot friction along the CFD's cap
    profile (winner_geometry.json, vertical gap to the glass) to the land at r 73.5, land friction at the nozzle gap to
    the lip r 76, contraction + exit on 2 pi 76 x gap (no ribs)."""
    c = p["cfd_fix_as_modelled"] if cm is None else cm
    T = c["T_makeup_C"] if T_mk is None else T_mk
    rho, mu = m.rho_air(T), m.mu_air(T)
    q = lambda V: 0.5 * rho * V * V
    Q = max(Q_mk, 0.0) * m.rho_air(c["T_makeup_C"]) / rho
    an, nz = c["annulus"], c["nozzle"]
    gap = nz["gap_m"] if noz_gap is None else noz_gap
    A_an = math.pi * (an["r_o_m"] ** 2 - an["r_i_m"] ** 2)
    V_an = Q / A_an
    Dh = 2 * (an["r_o_m"] - an["r_i_m"])
    f = m.duct_friction_factor(rho * V_an * Dh / mu, 96.0)
    sl = p["makeup"]["slot"]
    A_si = 2 * math.pi * sl["r_in_m"] * (c["sleeve_z_m"] - p["makeup"]["slot"]["floor"]["z0_m"])
    prof = _winner_slot_profile(_path(c["slot_profile_from"]))
    land0 = nz["r_m"] - nz["land_m"]
    sel = prof[:, 0] * 1e-3 <= land0 + 1e-9
    r = prof[sel, 0] * 1e-3
    h = np.array([glass_z_under(ri, p) for ri in r]) - prof[sel, 1] * 1e-3
    A_ex = 2 * math.pi * nz["r_m"] * gap
    V_ex = Q / A_ex
    land = 12.0 * mu * V_ex * nz["land_m"] / gap ** 2         # plane Poiseuille over the land
    nzp = p["makeup"]["nozzle"]
    entry = c["entry_K"] * q(V_an)
    res = dict(annulus=f * an["L_m"] / Dh * q(V_an), turn=sl["K_turn"] * q(Q / A_si),
               slot=profile_friction(Q, r, h, rho, mu), land=land,
               nozzle=(nzp["K_contraction"] + nzp["K_exit"]) * q(V_ex))
    return dict(entry=entry, resolved=sum(res.values()), parts=res, V_annulus=V_an, V_exit=V_ex, A_exit=A_ex,
                q_annulus=q(V_an), q_exit=q(V_ex), rho=rho)


def _case_noz_gap(cm_):
    return (cm_.get("params", {}).get("noz_gap") or 2.0) * 1e-3


@lru_cache(maxsize=8)
def _calibration_fix_cached(key):
    p = json.loads(key)
    cal = p["makeup"]["calibration"]
    rows = []
    for name in [cal["case"]] + list(cal["check_cases"]):
        cm_ = fix_cfd_metrics(name, p)
        if cm_ is None:
            continue
        Q_mk = cm_["Q_makeup_Ls"] * 1e-3
        g = _case_noz_gap(cm_)
        rep = makeup_parts_cfd_fix(Q_mk, p, noz_gap=g, T_mk=_cfd_T_makeup(cm_))
        dp = -cm_["p_dome_volavg_Pa"]
        C = (dp - rep["entry"]) / rep["resolved"]
        rows.append(dict(case=name, Q_out_Lps=cm_["Q_out_Ls"], Q_makeup_Lps=cm_["Q_makeup_Ls"], noz_gap_mm=1e3 * g,
                         T_makeup_C=_cfd_T_makeup(cm_),
                         variant=cm_.get("params", {}).get("variant"), p_dome_cfd_Pa=dp,
                         p_glass_least_cfd_Pa=-cm_["p_least_negative_glass_or_rim_Pa"],
                         entry_Pa=rep["entry"], resolved_1d_Pa=rep["resolved"], ksum_1d_Pa=rep["entry"] + rep["resolved"],
                         C=C, q_exit_Pa=rep["q_exit"], u_exit_cfd=cm_.get("u_slot_exit_bulk_ms"), u_exit_1d=rep["V_exit"],
                         parts={k: float(v_) for k, v_ in rep["parts"].items()}, source=cm_["_file"]))
    if not rows or rows[0]["case"] != cal["case"]:
        raise FileNotFoundError("interior fix CFD case %s not found (analysis/cfd/fix/cases)" % cal["case"])
    C0 = rows[0]["C"]
    same = [r_["C"] for r_ in rows if abs(r_["noz_gap_mm"] - 2.0) < 1e-6]
    allC = [r_["C"] for r_ in rows]
    # nozzle-gap variants: effective exit coefficient from the dome-pressure change between 1.5 / 2.0 / 3.0 mm
    nzv = sorted([r_ for r_ in rows if r_["variant"] in ("baseline", "nozzle_1.5_mm", "nozzle_3.0_mm") and r_["T_makeup_C"] == 25.0],
                 key=lambda r_: r_["q_exit_Pa"])
    k_exit_eff = None
    if len(nzv) >= 2:
        x = np.array([r_["q_exit_Pa"] for r_ in nzv])
        y = np.array([r_["p_dome_cfd_Pa"] for r_ in nzv])
        k_exit_eff = float(np.polyfit(x, y, 1)[0])
    return dict(C=C0, C_low=1.0, C_high=max(allC), C_2mm_range=(min(same), max(same)), C_all_range=(min(allC), max(allC)),
                rows=rows, case=cal["case"], k_exit_eff=k_exit_eff,
                glass_to_dome_ratio=rows[0]["p_glass_least_cfd_Pa"] / rows[0]["p_dome_cfd_Pa"])


def makeup_calibration_fix(p=None):
    """Factor C on the resolved make-up losses from the interior fix CFD (winner at Medium), with every other
    fix case as a check (data/v2_fix.json makeup.calibration)."""
    p = p or load_v2()
    key = json.dumps({k: p[k] for k in ("makeup", "cfd_fix_as_modelled", "glass")}, sort_keys=True)
    return _calibration_fix_cached(key)


def inlet_split(Q, p, C, G_rim, T_mk=None):
    """Room air Q [m3/s] enters through the make-up path (dp = C K-sum + skirt) and the rim
    seepage (G_rim dp) in parallel.  Returns the dome under-pressure and both branches.
    Fix geometry: dp = entry parts + C x resolved parts at the make-up temperature T_mk."""
    if is_fix(p):
        T_mk = makeup_T_at(Q * 1e3, p) if T_mk is None else T_mk

        def dp_mk(Qmk):
            return makeup_dp_fix(Qmk, p, C, T_mk)[0]
    else:
        def dp_mk(Qmk):
            parts, skirt, _ = makeup_parts(Qmk, p)
            return C * sum(parts.values()) + skirt

    if Q <= 0:
        return dict(dp_dome=0.0, Q_makeup=0.0, Q_rim=0.0, residual=0.0)
    if G_rim <= 0:
        dp = dp_mk(Q)
        Q_mk, Q_rim = Q, 0.0
    else:
        f = lambda d: dp_mk(Q - G_rim * d) - d
        d_hi = Q / G_rim
        if f(d_hi) >= 0:
            dp, Q_mk = d_hi, 0.0
        else:
            dp = brentq(f, 0.0, d_hi, xtol=1e-12, rtol=1e-12)
            Q_mk = Q - G_rim * dp
        Q_rim = G_rim * dp
    resid = (Q_mk + Q_rim - Q) / Q
    return dict(dp_dome=dp, Q_makeup=Q_mk, Q_rim=Q_rim, residual=resid)


# ----------------------------------------------------------------------------
# heat pickup and gas state
# ----------------------------------------------------------------------------
def _val(d, *keys):
    """Nested lookup in the final-CFD schema, where every number is {"value": x, "unit": u}."""
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d.get("value") if isinstance(d, dict) and "value" in d else d


def _final_cfd_points(cfdinfo):
    """(Q, heat, exhaust T, dome p, ...) points from the final-geometry CFD file.  Accepts the schema of
    analysis/cfd/final_report.py (nested {"value", "unit"}) and the flat keys of results.json; returns []
    for anything else (no guessing)."""
    fin = cfdinfo.get("final")
    if not fin:
        return []
    cases = fin.get("cases", {}) if isinstance(fin, dict) else {}
    pts = []
    for name, c in (cases.items() if isinstance(cases, dict) else []):
        if not isinstance(c, dict):
            continue
        if "operating_point" in c:
            rec = dict(case=name, label=c.get("label"), Q_Lps=_val(c, "operating_point", "Q_exhaust"),
                       heat_W=_val(c, "heat", "picked_up_by_air"), T_face_C=_val(c, "temperature", "exhaust_massavg"),
                       T_cart_inlet_C=_val(c, "temperature", "cartridge_inlet_massavg"),
                       p_dome_Pa=_val(c, "pressure", "dome_mean_gauge"),
                       p_least_negative_Pa=_val(c, "pressure", "glass_or_rim_least_negative_gauge"),
                       T_floor_C=_val(c, "operating_point", "pan_floor"), rim=c.get("operating_point", {}).get("rim"),
                       T_glass_C=_val(c, "temperature", "glass_inner_mean"), Q_makeup_Lps=_val(c, "flow", "makeup_airwash"),
                       Q_seep_Lps=_val(c, "flow", "rim_seepage"), short_circuit_pct=_val(c, "flow", "short_circuit"),
                       dew_C=_val(c, "humidity_at_0p3_gs", "dome_dewpoint_mean"),
                       RH_dome_pct=_val(c, "humidity_at_0p3_gs", "dome_RH_mean"),
                       energy_imbalance_pct=_val(c, "numerics", "energy_imbalance"),
                       T_pk2pk_K=_val(c, "numerics", "exhaust_T_pk2pk_last600"),
                       T_dome_C=_val(c, "temperature", "dome_air_mean"), T_glass_max_C=_val(c, "temperature", "glass_inner_max"),
                       removal_effectiveness=_val(c, "flow", "removal_effectiveness"),
                       air_change_time_nominal_s=_val(c, "flow", "air_change_time_nominal"),
                       air_change_time_effective_s=_val(c, "flow", "air_change_time_effective"),
                       exhaust_RH_pct=_val(c, "humidity_at_0p3_gs", "exhaust_RH"),
                       walljet_attached_to_r_mm=_val(c, "flow", "walljet_attached_to_r"))
        elif {"Q_out_Ls", "H_net_out_W"} <= set(c):
            prm = c.get("params", {})
            rec = dict(case=name, label=name, Q_Lps=c["Q_out_Ls"], heat_W=c["H_net_out_W"], T_face_C=c.get("T_cart_massavg_C"),
                       p_dome_Pa=c.get("p_dome_volavg_Pa"), T_floor_C=prm.get("T_floor"), rim=prm.get("seep_mode"),
                       energy_imbalance_pct=c.get("energy_imbalance_pct"))
        else:
            continue
        if rec["Q_Lps"] is None or rec["heat_W"] is None:
            continue
        rec["Q_Lps"], rec["heat_W"] = float(rec["Q_Lps"]), float(rec["heat_W"])
        pts.append(rec)
    return pts


def final_case_metrics(p=None):
    """Read-only: per-case metrics of the final-geometry CFD (analysis/cfd/cases/final_*/metrics.json) as
    written by its runs, BEFORE the CFD task compiles and reviews them into final/final_results.json.
    Used only as labelled comparison points, never for the heat fit."""
    import glob
    p = p or load_v2()
    root = os.path.dirname(_path(p["heat_pickup"]["cfd_results"]))
    out = []
    for f in sorted(glob.glob(os.path.join(root, "cases", "final_*", "metrics.json"))):
        try:
            with open(f, "r", encoding="utf-8") as fh:
                c = json.load(fh)
        except (OSError, ValueError):
            continue
        name = os.path.basename(os.path.dirname(f))
        g = lambda k: c.get(k)
        prm = c.get("params", {})
        out.append(dict(case=name, Q_Lps=g("Q_out_Ls"), heat_W=g("Q_air_heat_W"), T_face_C=g("T_exhaust_massavg_C"),
                        T_cart_inlet_C=g("T_cart_inlet_massavg_C"), p_dome_Pa=g("p_dome_volavg_Pa"),
                        short_circuit_pct=g("short_circuit_pct"), dew_C=g("dewpoint_dome_mean_C"),
                        RH_dome_pct=g("RH_dome_massavg_pct"), T_glass_C=g("T_glass_areaavg_C"),
                        T_dome_C=g("T_dome_volavg_C"), removal_effectiveness=g("removal_effectiveness"),
                        air_change_time_nominal_s=g("air_change_time_nominal_s"),
                        air_change_time_effective_s=g("air_change_time_effective_s"), V_dome_L=g("V_dome_L"),
                        energy_imbalance_pct=g("energy_imbalance_pct"), T_pk2pk_K=g("monitor_T_exhaust_last_pk2pk_K"),
                        T_floor_C=prm.get("T_floor"), rim=prm.get("seep_mode"), source=os.path.relpath(f, os.path.dirname(root))))
    return out


def _is_baseline_point(x):
    return ((x.get("T_floor_C") in (None, 230, 230.0)) and x.get("rim") in (None, "fixed")
            and x.get("energy_imbalance_pct") is not None and abs(x["energy_imbalance_pct"]) < 1.0
            and "lip" not in x["case"] and "band" not in x["case"])


def heat_fit(p=None, cfdinfo=None, source="auto"):
    """Power-law fit P = a Q^b of the heat picked up by the air at 230 C.

    Source, in order of preference:
    1. final-geometry CFD with >= 3 baseline flows (230 C, seated rim, energy balance < 1 %): refit a and b;
    2. final-geometry CFD with 1-2 baseline flows: keep b of the reviewed fit, rescale a to those points;
    3. the reviewed older-geometry runs T_Q3 / T_Q5 / T_Q7p5.
    source='reviewed' forces 3 (the design-intent basis: air-wash flushing the dome)."""
    p = p or load_v2()
    cfdinfo = cfdinfo or load_cfd(p)
    hp = p["heat_pickup"]
    cs = cfdinfo["cases"]
    names = hp["cfd_cases"]
    Q0 = np.array([cs[n]["Q_out_Ls"] for n in names])
    P0 = np.array([cs[n]["H_net_out_W"] for n in names])
    b0, lna0 = np.polyfit(np.log(Q0), np.log(P0), 1)
    fin = [] if source == "reviewed" else [x for x in _final_cfd_points(cfdinfo) if _is_baseline_point(x)]
    nQ = len({round(x["Q_Lps"], 3) for x in fin})
    if nQ >= 3:
        Q = np.array([x["Q_Lps"] for x in fin])
        P = np.array([x["heat_W"] for x in fin])
        b, lna = np.polyfit(np.log(Q), np.log(P), 1)
        src = "final-geometry CFD (%s), %d runs" % (cfdinfo.get("final_path"), len(fin))
        names = [x["case"] for x in fin]
    elif nQ >= 1:
        Q = np.array([x["Q_Lps"] for x in fin])
        P = np.array([x["heat_W"] for x in fin])
        b = b0
        lna = float(np.mean(np.log(P) - b0 * np.log(Q)))
        src = ("final-geometry CFD (%s: %s) for the level, exponent %.3f from the reviewed older-geometry runs"
               % (cfdinfo.get("final_path"), ", ".join(x["case"] for x in fin), b0))
        names = [x["case"] for x in fin]
        Q, P = np.concatenate([Q, Q0]), np.concatenate([P, P0 * math.exp(lna - lna0)])   # range = both sets
    else:
        Q, P, b, lna = Q0, P0, b0, lna0
        src = "reviewed CFD, older geometry (analysis/cfd/results.json)"
    a = math.exp(lna)
    resid = P - a * Q ** b
    base = cs[hp["cfd_baseline_5"]]["H_net_out_W"]
    k_sealed = cs[hp["cfd_sealed_case"]]["H_net_out_W"] / base
    k_pan = {230.0: 1.0}
    for T, n in hp["cfd_pan_cases"].items():
        k_pan[float(T)] = cs[n]["H_net_out_W"] / base
    return dict(a=a, b=float(b), Q_fit=Q.tolist(), P_fit=P.tolist(), cases=names, resid_W=resid.tolist(),
                max_rel_resid=float(np.max(np.abs(resid) / P)), source=src, k_sealed=k_sealed, k_pan=k_pan,
                # review fix: a refit on the final CFD is valid over its own flows only; a rescaled level keeps the
                # reviewed runs' exponent and therefore their range as well
                Q_range=((float(Q.min()), float(Q.max())) if nQ >= 3 else
                         (float(min(Q.min(), 3.0)), float(max(Q.max(), 7.5))) if nQ else (float(Q.min()), float(Q.max()))),
                a_reviewed=math.exp(lna0), b_reviewed=float(b0), final_points=_final_cfd_points(cfdinfo))


# --- fix geometry: make-up air temperature (exterior fix CFD) and heat pickup (interior fix CFD) ------
@lru_cache(maxsize=4)
def _makeup_T_cached(path, keys, qs, T_room):
    with open(path, "r", encoding="utf-8") as fh:
        ex = json.load(fh)
    rec = ex["recommended"]
    pts = []
    for k, Q in zip(keys, qs):
        T = rec[k]["makeup_air_temperature_mean"]["value"]
        pts.append((Q, T, rec[k]["exhaust_drawn_back_into_inlet"]["value"],
                    rec[k]["makeup_air_temperature_max"]["value"]))
    Q = np.array([x[0] for x in pts])
    rise = np.array([x[1] - T_room for x in pts])
    d, lnc = np.polyfit(np.log(Q), np.log(rise), 1)
    fit = np.exp(lnc) * Q ** d
    return dict(c=float(np.exp(lnc)), d=float(d), points=pts, Q_range=(float(Q.min()), float(Q.max())),
                max_resid_K=float(np.max(np.abs(fit - rise))), name=rec.get("name"),
                source=os.path.relpath(path, os.path.dirname(os.path.dirname(HERE))))


def makeup_T_fit(p):
    """Power law rise = c Q^d [K] of the make-up air temperature over the room, fitted to the exterior fix
    CFD (recommended 30-degree drum at Low / Medium / High, room 25 C, pan wall 180 C, no exhaust drawn back)."""
    ma = p["makeup_air"]
    keys = tuple(ma["cases"])
    return _makeup_T_cached(_path(ma["results"]), keys, tuple(float(ma["Q_out_Lps"][k]) for k in keys),
                            float(p["ambient"]["T_C"]))


def makeup_T_at(Q_Lps, p, T_floor_C=None):
    """Make-up air temperature [C] at the hub for a room-air flow Q [L/s].  Room air unless the configuration
    uses the exterior-CFD model.  Pans hotter or cooler than 230 C (wall 180 C) scale the rise with the pan
    wall's convective heat, ((T_wall - T_room) / (180 - T_room))^(4/3) (laminar/turbulent natural convection,
    ESTIMATE; the exterior CFD ran the 180 C wall only)."""
    amb = p["ambient"]
    if amb.get("T_makeup_C") is not None:
        return float(amb["T_makeup_C"])
    if amb.get("makeup_model") != "exterior_cfd":
        return float(amb["T_C"])
    f = makeup_T_fit(p)
    rise = f["c"] * max(Q_Lps, 0.3) ** f["d"]
    if T_floor_C is not None and abs(T_floor_C - p["pan"]["T_floor_C"]) > 1e-9:
        Tw = T_floor_C - (p["pan"]["T_floor_C"] - p["pan"]["T_wall_C"])
        rise *= max((Tw - amb["T_C"]) / (p["pan"]["T_wall_C"] - amb["T_C"]), 0.0) ** (4.0 / 3.0)
    return amb["T_C"] + rise


def _heat_in_lid(c):
    """Heat picked up by the air inside the lid [W] from a fix-CFD metrics dict: H_net_out_W (enthalpy out minus enthalpy in;
    in the coupled runs Q_air_heat_W also counts the make-up air's own warmth relative to 25 C)."""
    for k in ("H_net_out_W", "Q_air_heat_in_lid_W", "Q_air_heat_W"):
        if c.get(k) is not None:
            return float(c[k])
    return None


def _cfd_T_makeup(c):
    return float(c.get("T_makeup_C") or (c.get("params") or {}).get("T_makeup") or 25.0)


@lru_cache(maxsize=8)
def _heat_fit_fix_cached(key):
    p = json.loads(key)
    hp = p["heat_pickup"]
    T_room, T_fl0 = p["ambient"]["T_C"], p["pan"]["T_floor_C"]
    with open(_path(hp["cfd_results"]), "r", encoding="utf-8") as fh:
        old = json.load(fh)["cases"]
    # pan-temperature drive: reviewed older-geometry runs at 5 L/s with floor 180 / 230 / 260 C (wall 50 K lower), room 25 C
    Td = np.array([float(T) for T in hp["drive_cases"]])
    Pd = np.array([old[n]["H_net_out_W"] for n in hp["drive_cases"].values()])
    n_drive, lnk = np.polyfit(np.log(Td - T_room), np.log(Pd), 1)
    drive_resid = float(np.max(np.abs(np.exp(lnk) * (Td - T_room) ** n_drive / Pd - 1.0)))
    n_drive = float(n_drive)

    def to25(c):
        """In-lid heat of a run converted to 25 C make-up air with the drive exponent."""
        return _heat_in_lid(c) * ((T_fl0 - T_room) / (T_fl0 - _cfd_T_makeup(c))) ** n_drive

    # basis: the coupled runs with the exterior CFD's warm make-up air when both exist and are closed (lead 12.1 item 3);
    # otherwise the interior study's 25 C runs
    cpl = [fix_cfd_metrics(n, p) for n in hp.get("coupled_cases", [])]
    use_cpl = (len(cpl) >= 2 and all(c is not None for c in cpl)
               and all(abs(c.get("energy_imbalance_pct") or 99.0) < hp.get("coupled_max_imbalance_pct", 0.1) for c in cpl)
               and len({round(c["Q_out_Ls"], 3) for c in cpl}) >= 2)
    if use_cpl:
        e1, e2 = sorted(cpl, key=lambda c: c["Q_out_Ls"])
        lev = next((c for c in cpl if c["name"] == hp.get("coupled_level_case")), e2)
        basis = "coupled"
    else:
        lev = fix_cfd_metrics(hp["level_case"], p)
        if lev is None:
            raise FileNotFoundError("interior fix CFD case %s not found" % hp["level_case"])
        e1, e2 = (fix_cfd_metrics(n, p) for n in hp["exponent_cases"])
        basis = "interior_25C"
    b = math.log(to25(e2) / to25(e1)) / math.log(e2["Q_out_Ls"] / e1["Q_out_Ls"])
    Q0, P0 = lev["Q_out_Ls"], to25(lev)
    a = P0 / Q0 ** b
    Qo = np.array([old[n]["Q_out_Ls"] for n in hp["older_exponent_cases"]])
    Po = np.array([old[n]["H_net_out_W"] for n in hp["older_exponent_cases"]])
    b_older = float(np.polyfit(np.log(Qo), np.log(Po), 1)[0])
    pts = []
    seen = set()
    for n in list(hp.get("coupled_cases", [])) + [hp["level_case"]] + list(hp["exponent_cases"]) + list(hp["check_cases"]):
        c = fix_cfd_metrics(n, p)
        if c is None or n in seen:
            continue
        seen.add(n)
        P_pred = a * c["Q_out_Ls"] ** b * ((T_fl0 - _cfd_T_makeup(c)) / (T_fl0 - T_room)) ** n_drive
        pts.append(dict(case=n, Q_Lps=c["Q_out_Ls"], heat_W=_heat_in_lid(c), heat_pred_W=P_pred, T_exh_C=c["T_exhaust_massavg_C"],
                        T_cart_inlet_C=c["T_cart_inlet_massavg_C"], T_makeup_C=_cfd_T_makeup(c),
                        energy_imbalance_pct=c.get("energy_imbalance_pct"), variant=c.get("params", {}).get("variant"),
                        iterations=c.get("iterations"), p_dome_Pa=c.get("p_dome_volavg_Pa"),
                        T_glass_C=c.get("T_glass_areaavg_C"), T_glass_max_C=c.get("T_glass_max_C"),
                        T_dome_C=c.get("T_dome_volavg_C"), dew_C=c.get("dewpoint_dome_mean_C"),
                        Q_flush_Lps=c.get("Q_effective_dome_Ls"), short_circuit_pct=c.get("short_circuit_pct"),
                        s_glass=c.get("s_glass_areaavg"), walljet_r_mm=c.get("walljet_attached_to_r_mm"),
                        margin_glass_K=c.get("condensation_margin_glass_K"), p_least_Pa=c.get("p_least_negative_glass_or_rim_Pa"),
                        mdot_gs=c.get("mdot_out_gs"), source=c["_file"]))
    if basis == "coupled":
        src = ("coupled fix CFD with the warm make-up air (%s: %s; in-lid heat %s W at %s L/s, make-up %s C), flow exponent "
               "%.3f after converting both to 25 C make-up with the drive exponent %.2f of the reviewed older-geometry pan runs"
               % (", ".join(c["name"] for c in (e1, e2)), "analysis/cfd/fix/cases", " / ".join("%.1f" % _heat_in_lid(c) for c in (e1, e2)),
                  " / ".join("%.0f" % c["Q_out_Ls"] for c in (e1, e2)), " / ".join("%.1f" % _cfd_T_makeup(c) for c in (e1, e2)), b, n_drive))
    else:
        src = ("interior fix CFD at 25 C make-up air (analysis/cfd/fix): %.1f W at %.1f L/s (%s); exponent %.3f from %s; make-up "
               "drive exponent %.2f from the reviewed older-geometry pan runs" % (P0, Q0, lev["name"], b,
                                                                                 " / ".join(c["name"] for c in (e1, e2)), n_drive))
    return dict(kind="fix", basis=basis, a=a, b=float(b), b_older=b_older, Q_level=Q0, P_level=P0, n_drive=n_drive,
                drive_resid=drive_resid, T_ref_floor=float(T_fl0), T_ref_in=float(T_room),
                Q_range=(min(e1["Q_out_Ls"], e2["Q_out_Ls"], Q0), max(e1["Q_out_Ls"], e2["Q_out_Ls"], Q0)),
                cases=[lev["name"], e1["name"], e2["name"]], points=pts, k_sealed=1.0,
                k_pan={230.0: 1.0}, max_rel_resid=max(abs(x["heat_pred_W"] / x["heat_W"] - 1.0) for x in pts
                                                       if x["case"] in (e1["name"], e2["name"], lev["name"])),
                final_points=[], source=src)


def heat_fit_fix(p):
    p = p or load_v2()
    key = json.dumps({k: p[k] for k in ("heat_pickup", "makeup", "pan", "ambient")}, sort_keys=True)
    return _heat_fit_fix_cached(key)


def heat_W(Q_Lps, fit, T_floor_C=230.0, sealed=False, T_in_C=None, drive=True, b=None, scale=1.0):
    """Heat picked up by the air [W] at Q [L/s].

    D3 / older fits: pan temperatures other than 230 C scale by the CFD heat ratio at 5 L/s (180 / 260 C
    runs), linearly interpolated (extrapolated outside); the make-up temperature does not enter.
    Fix fit (kind 'fix'): P = P_level (Q / Q_level)^b x ((T_floor - T_in) / (230 - 25))^n_drive, the drive
    exponent from the reviewed 180 / 230 / 260 C runs; drive=False keeps the 25 C-make-up level (all of the
    make-up rise carried through); b overrides the flow exponent; scale multiplies the result (band edges)."""
    if fit.get("kind") == "fix":
        bb = fit["b"] if b is None else b
        P = scale * fit["P_level"] * (Q_Lps / fit["Q_level"]) ** bb
        if drive:
            T_in = fit["T_ref_in"] if T_in_C is None else T_in_C
            P *= max((T_floor_C - T_in) / (fit["T_ref_floor"] - fit["T_ref_in"]), 0.0) ** fit["n_drive"]
        elif T_floor_C != fit["T_ref_floor"]:
            P *= max((T_floor_C - fit["T_ref_in"]) / (fit["T_ref_floor"] - fit["T_ref_in"]), 0.0) ** fit["n_drive"]
        return P
    P = fit["a"] * Q_Lps ** fit["b"]
    Ts = sorted(fit["k_pan"])
    ks = [fit["k_pan"][t] for t in Ts]
    if T_floor_C != 230.0:
        k = float(np.interp(T_floor_C, Ts, ks)) if Ts[0] <= T_floor_C <= Ts[-1] else \
            ks[-1] + (ks[-1] - ks[-2]) / (Ts[-1] - Ts[-2]) * (T_floor_C - Ts[-1])
        P *= k
    if sealed:
        P *= fit["k_sealed"]
    return P


def gas_state(Q_ref, p, fit=None, mode="cooking", evap_gps=None, T_floor_C=None, sealed=False,
              gas_hob=False, T_fixed_C=None, heat_opts=None, T_in_C=None):
    """Mixed dome / exhaust gas state at room-air flow Q_ref [m3/s].

    mode 'cooking': heat from the CFD fit, evaporation evap_gps (default pan.evap_gps) entering
          as vapour at pan.T_vapour_C; energy balance closed exactly (closed form, linear in T).
    mode 'dry': same heat, no evaporation (the CFD basis).
    mode 'cold': bench test, everything at room temperature, no heat, no vapour.
    mode 'fixed': gas at T_fixed_C with the evaporation of the cooking state.
    Fix geometry: the air arrives at the make-up temperature of the exterior fix CFD (makeup_T_at; room air on
    the cold bench) and the heat pickup follows heat_W with that inlet temperature; heat_opts = dict(drive=...,
    b=...) passes the band options to heat_W.  T_in_C overrides the inlet temperature."""
    amb, pan = p["ambient"], p["pan"]
    fit = fit or (heat_fit_fix(p) if is_fix(p) else heat_fit(p, source="reviewed"))
    T_fl = pan["T_floor_C"] if T_floor_C is None else T_floor_C
    if mode == "cold":
        T_in = amb["T_C"]
    elif T_in_C is not None:
        T_in = T_in_C
    elif is_fix(p):
        T_in = makeup_T_at(Q_ref * 1e3, p, T_floor_C=T_fl)
    else:
        T_in = amb["T_C"] if amb.get("T_makeup_C") is None else amb["T_makeup_C"]
    heat_fac = 1.0
    ho = dict(heat_opts or {})
    if gas_hob:
        T_in, heat_fac = p["gas_hob"]["T_makeup_C"], p["gas_hob"]["heat_factor"]
        ho["drive"] = False                   # the spec's gas assumption sets the heat directly (x1.3)
    rho_room = m.rho_ambient(amb)
    w_amb = m.w_ambient(amb)
    m_air = rho_room * Q_ref
    m_da = m_air / (1.0 + w_amb)
    m_va = m_air - m_da
    ev = 0.0 if mode in ("cold", "dry") else (pan["evap_gps"] if evap_gps is None else evap_gps) * 1e-3
    if mode == "cold":
        P = 0.0
    elif fit.get("kind") == "fix":
        P = heat_W(Q_ref * 1e3, fit, T_fl, sealed, T_in_C=T_in, **ho) * heat_fac
    else:
        P = heat_W(Q_ref * 1e3, fit, T_fl, sealed) * heat_fac
    T_v = pan["T_vapour_C"]
    capped = False
    if mode == "cold":
        T = T_in
    elif mode == "fixed":
        T = T_fixed_C
    else:
        T = T_in + 30.0
        for _ in range(6):                              # cp of dry air at the mean temperature
            C_air = m_da * m.cp_air(0.5 * (T_in + T)) + m_va * CP_WV
            T = (P + C_air * T_in + ev * CP_WV * T_v) / (C_air + ev * CP_WV)
        # The power law P ~ Q^0.63 gives a temperature rise ~ Q^-0.37 that grows without bound as Q -> 0.
        # Far below the fitted range the gas cannot exceed the fan-off dome gas over the same pan
        # (older model: 148 C at 230 C): cap it there (extrapolated region only) and lower P to match.
        T_cap = pan["T_gas_cap_C"] * (1.0 if T_floor_C is None else (T_floor_C - T_in) / (pan["T_floor_C"] - T_in))
        if T > T_cap:
            T, capped = T_cap, True
            C_air = m_da * m.cp_air(0.5 * (T_in + T)) + m_va * CP_WV
            P = C_air * (T - T_in) + ev * CP_WV * (T - T_v)
    C_air = m_da * m.cp_air(0.5 * (T_in + T)) + m_va * CP_WV
    w = (m_va + ev) / m_da
    p_v = m.vapour_pressure(w, amb["p_Pa"])
    m_cond = 0.0
    T_dew_mix = m.dew_point(p_v)
    if mode in ("cooking", "dry") and p_v > float(m.p_sat(T)):
        # Review fix: a supersaturated mixture is not a steady state.  Condense until saturated, with the latent
        # heat released into the gas (h_fg = 2.501e6 - 2369 T J/kg); the condensate leaves as liquid at T.
        # Only the as-drawn (short-circuited, cool) cases reach this branch.
        p_atm = amb["p_Pa"]
        def _cond(Tx):
            return max(m_va + ev - m_da * m.humidity_ratio(float(m.p_sat(Tx)), p_atm), 0.0)
        def _bal(Tx):
            Cx = m_da * m.cp_air(0.5 * (T_in + Tx)) + m_va * CP_WV
            return Cx * (Tx - T_in) + ev * CP_WV * (Tx - T_v) - _cond(Tx) * (2.501e6 - 2369.0 * Tx) - P
        T = brentq(_bal, T, T_dew_mix, xtol=1e-9)
        m_cond = _cond(T)
        C_air = m_da * m.cp_air(0.5 * (T_in + T)) + m_va * CP_WV
        w = (m_va + ev - m_cond) / m_da
        p_v = m.vapour_pressure(w, amb["p_Pa"])
    e_resid = (C_air * (T - T_in) + ev * CP_WV * (T - T_v) - m_cond * (2.501e6 - 2369.0 * T) - P) \
        if mode in ("cooking", "dry") else 0.0
    rho_g = m.rho_air(T, amb["p_Pa"], w)
    m_tot = m_air + ev - m_cond                          # gas leaving (condensate drains as liquid)
    return dict(T_gas_C=T, T_in_C=T_in, heat_W=P, evap_kgs=ev, m_air=m_air, m_da=m_da, m_total=m_tot, w=w,
                p_v=p_v, T_dew_C=m.dew_point(p_v), RH=p_v / float(m.p_sat(T)), rho_gas=rho_g,
                mu_gas=m.mu_air(T), Q_gas=m_tot / rho_g, energy_resid_W=e_resid, T_capped=capped,
                condensate_kgs=m_cond, T_dew_mix_C=T_dew_mix,
                extrapolated=(mode not in ("cold", "fixed")
                              and not (fit["Q_range"][0] - 1e-9 <= Q_ref * 1e3 <= fit["Q_range"][1] + 1e-9)))


# ----------------------------------------------------------------------------
# pleat channels
# ----------------------------------------------------------------------------
@lru_cache(maxsize=64)
def _pf_cached(depth, flank, w_od, w_id, w_min, R_over_mu, n):
    x = np.linspace(0.0, 1.0, n + 1)
    w_up = np.maximum(w_od * (1.0 - x), w_min)          # dirty channels open at the OD
    w_dn = np.maximum(w_id * x, w_min)                  # clean channels open at the ID
    return m.pleat_channel_factor(depth, flank, w_up, w_dn, R_over_mu)


def pleat_channel_factor(p, media_mult=1.0, n=160):
    """Ratio of pack loss to ideal media loss (1-D lubrication model of V-shaped pleat channels).
    media_mult scales the media resistance (loading): a more resistive media spreads the flow
    more evenly along the pleat, so the factor falls.
    radial (LD 8.3): dirty channels open at the OD, clean at the ID (widths from the two pitches);
    flat mini-pleat (LD 9.2): symmetric V channels of the disc (panhalo_model.pleat_factor)."""
    db = m.load_media()
    c = p["cartridge"]
    med, meta = db["media"][c["media"]], db["_meta"]
    pk = cartridge_geometry(p)
    if pk["type"] == "flat":
        return m.pleat_factor(pk["cart"], m.pleat_geometry(pk["cart"], c["t_media_m"]), med, meta,
                              extra_dp_ref=(media_mult - 1.0) * med["dp_ref_Pa"], n=n)
    R_over_mu = media_mult * med["dp_ref_Pa"] / meta["v_ref_mps"] / m.mu_air(meta["T_ref_C"])
    return _pf_cached(round(pk["depth_m"], 9), round(pk["flank_m"], 9), round(pk["w_od_m"], 9),
                      round(pk["w_id_m"], 9), c["tip_min_m"], round(R_over_mu, 3), n)


# ----------------------------------------------------------------------------
# system
# ----------------------------------------------------------------------------
MAKEUP_ELEMENTS = ["inlet gap", "under-deck channel", "annulus (entry turn + friction)",
                   "air-wash slot (R4 turn, taper, posts, exit)", "check-skirt"]
FUME_ELEMENTS = ["basket band + turn", "flame-trap mesh", "down-gap + U-turn into the dirty plenum", "pleat media",
                 "pleat channels", "clean core / plenum + turn into the chimney", "carbon honeycomb", "inlet guard",
                 "fan eye (bellmouth)", "collector + reveal"]
ELEMENTS = MAKEUP_ELEMENTS + FUME_ELEMENTS


class SystemV2Final:
    """Series/parallel flow network of the V2 final lid with the interface of panhalo_model.System
    (breakdown, dp_total, state), so panhalo_model.operating_point / required_speed work on it.

    thermal    'cooking' (230 C pan, 0.3 g/s, CFD heat), 'dry' (CFD basis, no vapour), 'cold' (bench)
    media_mult media resistance multiplier (2.0 = end of life / filter due)
    rim        rim seepage: 'central' (0.10 L/s at 10 Pa), 'low', 'high', 'sealed' or L/s at 10 Pa
    calib      make-up calibration: 'central' (CFD-derived C), 'low' (1.0), 'high', or a number
    sealed_heat  apply the CFD near-sealed-rim heat factor (+6.2 %)
    heat_source  'reviewed' (default: design intent, air-wash flushing the dome, older-geometry CFD heat;
                 conservative for fan pressure and the hot-side rating) or 'auto' (final-geometry CFD when
                 its compiled results exist: the geometry as drawn)
    """

    def __init__(self, p=None, thermal="cooking", media_mult=1.0, rim="central", calib="central",
                 T_floor_C=None, evap_gps=None, sealed_heat=False, gas_hob=False, heat_source="reviewed",
                 heat_opts=None, K_clean=None, T_in_C=None):
        self.p = p if p is not None else load_v2()
        self.thermal, self.media_mult = thermal, media_mult
        self.T_floor_C, self.evap_gps, self.sealed_heat, self.gas_hob = T_floor_C, evap_gps, sealed_heat, gas_hob
        self.fix = is_fix(self.p)
        self.heat_opts, self.T_in_C = heat_opts, T_in_C
        if self.fix:
            # fix geometry: calibrated against the interior fix CFD (make-up factor C, clean-plenum K); heat from the same CFD
            self.cal = makeup_calibration_fix(self.p)
            self.fcal = fume_calibration_fix(self.p)
            self.K_clean = self.fcal["K_clean"] if K_clean is None else float(K_clean)
            self.elements, self.makeup_elements = list(ELEMENTS_FIX), list(MAKEUP_ELEMENTS_FIX)
            self.fume_elements = list(FUME_ELEMENTS_FIX)
            self.fit = heat_fit_fix(self.p)
        else:
            self.cal = makeup_calibration(self.p)
            self.elements, self.makeup_elements, self.fume_elements = list(ELEMENTS), list(MAKEUP_ELEMENTS), list(FUME_ELEMENTS)
            self.fit = heat_fit(self.p, source=heat_source)
        self.C = {"central": self.cal["C"], "low": self.cal["C_low"], "high": self.cal["C_high"]}.get(calib, calib)
        self.C = float(self.C)
        self.G_rim = rim_conductance(self.p, rim)
        self.heat_source = heat_source
        self.A = areas(self.p)
        self.pack = cartridge_geometry(self.p)
        db = m.load_media()
        self.media, self.meta = db["media"][self.p["cartridge"]["media"]], db["_meta"]
        self.pf = pleat_channel_factor(self.p, media_mult)
        self.hc = honeycomb_channel(self.p)
        self._cache = {}

    def state(self, Q_ref):
        st = gas_state(Q_ref, self.p, self.fit, self.thermal, self.evap_gps, self.T_floor_C, self.sealed_heat,
                       self.gas_hob, heat_opts=self.heat_opts, T_in_C=self.T_in_C)
        st["split"] = inlet_split(Q_ref, self.p, self.C, self.G_rim, T_mk=st["T_in_C"] if self.fix else None)
        return st

    def _breakdown_fix(self, Q_ref, st):
        p = self.p
        sp = st["split"]
        _, dp, ent, res, vel_mk = makeup_dp_fix(sp["Q_makeup"], p, self.C, st["T_in_C"])
        rho, mu, Q = st["rho_gas"], st["mu_gas"], st["Q_gas"]
        fdp, finfo = fume_parts_fix(Q, rho, mu, p, self.K_clean, media_mult=self.media_mult, pf=self.pf)
        dp.update(fdp)
        dp = {k: dp[k] for k in ELEMENTS_FIX}
        dome = sum(dp[k] for k in MAKEUP_ELEMENTS_FIX)
        hc = p["honeycomb"]
        u_ch = finfo["honeycomb_channel"]
        D = hc["D_25_m2s"] * ((st["T_gas_C"] + 273.15) / 298.15) ** 1.75
        NTU = 4.0 * hc["Sh"] * D * hc["L_m"] / (self.hc["D_h_m"] ** 2 * u_ch)
        # stack head from the shadow gap (mid height about z -2.5 mm) down to the seat plane
        H_stack = -0.0025 - p["rim_seats"]["z_plane_m"][0]
        stack = (m.rho_ambient(p["ambient"]) - rho) * m.G * H_stack
        v_med = finfo["media_velocity"]
        info = dict(
            velocities=dict(vel_mk, band_approach=finfo["V_band"], band_holes=finfo["V_holes"], mesh_face=finfo["V_mesh"],
                            media_cm_s=100 * v_med, honeycomb_face=finfo["honeycomb_face"], honeycomb_channel=u_ch,
                            guard=finfo["guard"], eye=finfo["eye"], reveal=finfo["seam"], seam=finfo["seam"],
                            ring_plenum_entry=finfo["V_ring_entry"], pleat_channel=finfo["U_channel"],
                            clean_plenum_at_chimney=finfo["V_chimney_entry"]),
            band=dict(K=finfo["cone_K"], f=finfo["cone_f"], Re_hole=rho * finfo["V_holes"] * p["basket"]["perforation"]["hole_d_m"] / mu),
            mesh=dict(open_frac=finfo["mesh_open_frac"], Re_wire=finfo["Re_wire"], A_flow_m2=finfo["A_mesh"]),
            pleat_factor=self.pf, media_velocity=v_med,
            eta_mpps=m.media_efficiency(self.media["eta_mpps"], v_med, self.meta["v_ref_mps"],
                                        self.meta["efficiency_velocity_exponent"]),
            carbon=dict(NTU=NTU, eta=1.0 - math.exp(-NTU), ebct_ms=1e3 * hc["L_m"] / finfo["honeycomb_face"],
                        residence_ms=1e3 * hc["L_m"] / u_ch, mass_g=self.hc["mass_g"]),
            dome_dp_Pa=dome, stack_head_Pa=stack, dome_dp_at_rim_Pa=dome - stack,
            makeup_parts_entry=ent, makeup_parts_resolved=res, C=self.C, K_clean=self.K_clean,
            T_makeup_C=st["T_in_C"], fume_info=finfo, cartridge_friction_Pa=dict(ring=finfo["friction_ring"],
                                                                                    dish=finfo["friction_dish"],
                                                                                    clean=finfo["friction_clean"]))
        return dict(Q_ref=Q_ref, dp=dp, total=sum(dp.values()), state=st, info=info, feasible=True)

    def breakdown(self, Q_ref, eye_d=None, loading_gm2=None):
        """Loss by element [Pa] at room-air flow Q_ref [m3/s] (eye_d, loading_gm2: interface only)."""
        key = round(float(Q_ref), 12)
        if key in self._cache:
            return self._cache[key]
        p, A = self.p, self.A
        st = self.state(Q_ref)
        if self.fix:
            out = self._breakdown_fix(Q_ref, st)
            self._cache[key] = out
            return out
        sp = st["split"]
        parts, skirt, vel_mk = makeup_parts(sp["Q_makeup"], p)
        dp = {k: self.C * v for k, v in parts.items()}
        dp["check-skirt"] = skirt
        rho, mu, Q = st["rho_gas"], st["mu_gas"], st["Q_gas"]
        q = lambda V: 0.5 * rho * V * V
        b = p["basket"]
        V_b = Q / A["basket band gross"]
        K_b = m.K_perforated(b["open_frac"], b["sheet_t_m"] / b["hole_d_m"])
        dp["basket band + turn"] = (K_b + b["K_turn"]) * q(V_b)
        ft = p["flame_trap"]
        f_mesh = m.screen_open_fraction(ft["wire_d_m"], ft["mesh_per_inch"])
        V_m = Q / A["flame-trap mesh face"]
        Re_w = rho * (V_m / f_mesh) * ft["wire_d_m"] / mu
        dp["flame-trap mesh"] = ft["layers"] * m.K_screen(f_mesh, Re_w) * q(V_m)
        c = p["cartridge"]
        v_med = Q / A["media net"]
        lin = (v_med / self.meta["v_ref_mps"]) * (mu / m.mu_air(self.meta["T_ref_C"]))
        dp["pleat media"] = self.media["dp_ref_Pa"] * lin * self.media_mult
        extra_vel, cart_fric = {}, None
        if self.pack["type"] == "radial":
            V_face = Q / A["cartridge outer face"]
            dp["down-gap + U-turn into the dirty plenum"] = 0.0
            dp["pleat channels"] = (self.pf - 1.0) * dp["pleat media"] + c["K_face"] * q(V_face)
            V_core = Q / A["clean core"]
            dp["clean core / plenum + turn into the chimney"] = c["K_core"] * q(V_core)
            extra_vel = dict(cartridge_face=V_face, core=V_core)
        else:
            # band height above the pack bottom feeds the down-gap; the rest faces the dirty plenum directly
            zb0, zb1 = b["band_z_m"]
            f_gap = min(max((zb1 - c["z_pack_bottom_m"]) / (zb1 - zb0), 0.0), 1.0)
            V_gap = f_gap * Q / A["down-gap"]
            V_pl = Q / A["dirty plenum entry"]
            fr = cartridge_friction(Q, p, rho, mu) if c.get("distributed_friction") else dict(gap=0.0, dirty=0.0, clean=0.0)
            dp["down-gap + U-turn into the dirty plenum"] = ((c["K_into_gap"] + c["K_turn_into_plenum"]) * q(V_gap)
                                                              + c["K_plenum"] * q(V_pl) + fr["gap"] + fr["dirty"])
            sig = max(self.pack["open_frac"], 0.05)
            U_ch = Q / A["pack face"] / sig
            K_ce = 0.5 * (1.0 - sig) ** 0.75 + (1.0 - sig) ** 2
            dp["pleat channels"] = (self.pf - 1.0) * dp["pleat media"] + K_ce * q(U_ch)
            f_out = 1.0 - (c["r_chimney_m"] / (0.5 * c["field_d_m"])) ** 2      # media outside the chimney footprint
            V_cl = f_out * Q / A["clean plenum at chimney"]
            dp["clean core / plenum + turn into the chimney"] = c["K_clean"] * q(V_cl) + fr["clean"]
            extra_vel = dict(down_gap=V_gap, dirty_plenum_entry=V_pl, pleat_channel=U_ch, clean_plenum_at_chimney=V_cl,
                             gap_flow_fraction=f_gap)
            cart_fric = fr
        hc = p["honeycomb"]
        u_ch = Q / A["honeycomb open"]
        dp["carbon honeycomb"] = hc["fRe_coeff"] * mu * hc["L_m"] * u_ch / self.hc["D_h_m"] ** 2 + hc["K_minor"] * q(u_ch)
        g = p["guard"]
        V_g = Q / A["inlet guard face"]
        dp["inlet guard"] = m.K_perforated(g["open_frac"], g["t_m"] / g["hole_d_m"]) * q(V_g)
        V_eye = Q / A["fan eye"]
        dp["fan eye (bellmouth)"] = p["eye"]["K"] * q(V_eye)
        V_rev = Q / A["exhaust reveal net"]
        dp["collector + reveal"] = p["reveal"]["K"] * q(V_rev)
        dp = {k: dp[k] for k in ELEMENTS}
        dome = sum(dp[k] for k in MAKEUP_ELEMENTS)
        # carbon: laminar-channel NTU (Sh 3.5), media MPPS efficiency
        D = hc["D_25_m2s"] * ((st["T_gas_C"] + 273.15) / 298.15) ** 1.75
        NTU = 4.0 * hc["Sh"] * D * hc["L_m"] / (self.hc["D_h_m"] ** 2 * u_ch)
        H_stack = 0.072    # inlet gap (z about +6) to the 10 in rim plane (z -66)
        stack = (m.rho_ambient(p["ambient"]) - rho) * m.G * H_stack
        info = dict(
            velocities=dict(vel_mk, band_approach=V_b, band_holes=V_b / b["open_frac"], mesh_face=V_m,
                            media_cm_s=100 * v_med, honeycomb_face=Q / A["honeycomb face"], honeycomb_channel=u_ch,
                            guard=V_g, eye=V_eye, reveal=V_rev, **extra_vel),
            band=dict(K=K_b, Re_hole=rho * V_b / b["open_frac"] * b["hole_d_m"] / mu),
            mesh=dict(open_frac=f_mesh, Re_wire=Re_w),
            pleat_factor=self.pf, media_velocity=v_med,
            eta_mpps=m.media_efficiency(self.media["eta_mpps"], v_med, self.meta["v_ref_mps"],
                                        self.meta["efficiency_velocity_exponent"]),
            carbon=dict(NTU=NTU, eta=1.0 - math.exp(-NTU), ebct_ms=1e3 * hc["L_m"] / (Q / A["honeycomb face"]),
                        residence_ms=1e3 * hc["L_m"] / u_ch, mass_g=self.hc["mass_g"]),
            dome_dp_Pa=dome, stack_head_Pa=stack, dome_dp_at_rim_Pa=dome - stack,
            makeup_parts_uncal=parts, C=self.C, cartridge_friction_Pa=cart_fric)
        out = dict(Q_ref=Q_ref, dp=dp, total=sum(dp.values()), state=st, info=info, feasible=True)
        self._cache[key] = out
        return out

    def dp_total(self, Q_ref, eye_d=None, loading_gm2=None):
        return 0.0 if Q_ref <= 0 else self.breakdown(Q_ref)["total"]


# ----------------------------------------------------------------------------
# fans: power, noise, operating points
# ----------------------------------------------------------------------------
NOISE_TOL = {"target": (4.0, 4.0), "advertised": (3.0, 5.0), "catalog": (3.0, 4.0)}


def fan_tolerance_class(fan):
    if fan.kind == "target":
        return "target"
    if fan.id == "v1_blower":
        return "advertised"
    return "catalog"


def fan_power(fan, Q_gas, s, rho, dp, p):
    """Electrical input at the fan terminals [W] (the custom wheel includes its driver)."""
    if fan.d.get("power_model") == "wire_to_air":
        cf = p["custom_fan"]
        return Q_gas * dp / cf["wire_to_air"] + cf["P_fixed_W"]
    return fan.power(Q_gas, s, rho, P_fixed=p["fan"]["P_fixed_W"])


def fan_power_band(fan, Q_gas, s, rho, dp, p):
    """(low, high) electrical input [W]: wire-to-air 28 % / 18 % for the target wheel; +/-15 %
    for catalog parts (power-vs-flow shape is an assumption of the model)."""
    if fan.d.get("power_model") == "wire_to_air":
        cf = p["custom_fan"]
        lo, hi = cf["wire_to_air_range"]
        return Q_gas * dp / hi + cf["P_fixed_W"], Q_gas * dp / lo + cf["P_fixed_W"]
    P = fan_power(fan, Q_gas, s, rho, dp, p)
    return 0.85 * P, 1.15 * P


def noise_estimate(fan, s, Q_gas, dp, stalled):
    """Bare-fan A-weighted level at 1 m, free field (catalog convention), NO installation credit.

    nominal = fan law L_rated + 50 lg(s) (+5 dB in stall)
    band    = [min(fan law with exponent 60/40, duty law) - tol_low, max(fan law 40/60, duty law) + tol_high]
              (+3 / +8 dB at the edges in stall); duty law = 1 + 10 lg Q[L/s] + 20 lg dp (K04 fit for
              forward-curved scroll blowers), -3 dB for a backward-curved wheel."""
    L = fan.noise_rated
    ls = math.log10(max(s, 1e-6))
    fl = L + 50.0 * ls
    e_lo, e_hi = (60.0, 40.0) if s < 1.0 else (40.0, 60.0)
    duty = 1.0 + 10.0 * math.log10(max(Q_gas * 1e3, 1e-6)) + 20.0 * math.log10(max(dp, 1e-6)) - (3.0 if fan.type == "bc" else 0.0)
    tl, th = NOISE_TOL[fan_tolerance_class(fan)]
    st = (3.0, 5.0, 8.0) if stalled else (0.0, 0.0, 0.0)
    return dict(nominal=fl + st[1], low=min(L + e_lo * ls, duty) - tl + st[0],
                high=max(L + e_hi * ls, duty) + th + st[2], fan_law=fl, duty_law=duty, stalled=stalled,
                tol=(tl, th))


def flow_noise_openings(op, sysv):
    """Regenerated flow noise of the openings (VDI 2081-type, +/-8 dB) at 1 m, free field [dBA]."""
    bd = op["breakdown"]
    v = bd["info"]["velocities"]
    A = sysv.A
    p = sysv.p
    if is_fix(p):
        src = {
            "exhaust seam": m.flow_noise_lw(v["seam"], p["seam"]["K"], A["exhaust seam net"]),
            "shadow gap": m.flow_noise_lw(v["shadow_gap"], p["makeup"]["shadow_gap"]["K"] + 1.0, A["shadow gap"]),
            "air-wash nozzle exit": m.flow_noise_lw(v["nozzle"], 1.0, A["nozzle net"]),
            "perforated cone holes": m.flow_noise_lw(v["band_holes"], bd["info"]["band"]["K"] * bd["info"]["band"]["f"] ** 2,
                                                     A["cone open"]),
        }
        lp = {k: x - 11.0 for k, x in src.items()}
        return dict(sources=lp, total=m.combine_levels(lp.values()))
    src = {
        "exhaust reveal": m.flow_noise_lw(v["reveal"], p["reveal"]["K"], A["exhaust reveal net"]),
        "inlet gap": m.flow_noise_lw(v["inlet_gap"], p["makeup"]["inlet_gap"]["K"] + 1.0, A["inlet gap"]),
        "air-wash slot exit": m.flow_noise_lw(v["slot_exit"], 1.0, A["slot exit"]),
        "basket band holes": m.flow_noise_lw(v["band_holes"], bd["info"]["band"]["K"] * p["basket"]["open_frac"] ** 2,
                                             A["basket band open"]),
    }
    lp = {k: x - 11.0 for k, x in src.items()}
    return dict(sources=lp, total=m.combine_levels(lp.values()))


def _phi(fan, Q_gas, s):
    return Q_gas / (s * fan.Q_free)


def op_record(fan, sysv, op, p, label=None):
    """Flatten an operating-point dict of panhalo_model into an exportable record."""
    bd = op["breakdown"]
    st = bd["state"]
    s = op["speed_ratio"]
    P_el = fan_power(fan, op["Q_gas"], s, st["rho_gas"], op["dp"], p)
    P_lo, P_hi = fan_power_band(fan, op["Q_gas"], s, st["rho_gas"], op["dp"], p)
    nz = noise_estimate(fan, s, op["Q_gas"], op["dp"], op["stalled"])
    bat = battery(P_el, fan, p)
    return dict(label=label, fan=fan.id, Q_Lps=op["Q_ref"] * 1e3, Q_hot_Lps=op["Q_gas"] * 1e3, dp_Pa=op["dp"],
                rpm=op["speed_rpm"], speed_pct_rated=100 * s, speed_pct_max=100 * s / fan.max_s,
                phi=_phi(fan, op["Q_gas"], s), stall_phi=fan.stall_frac, stalled=bool(op["stalled"]),
                within_max_speed=bool(s <= fan.max_s + 1e-9),
                P_fan_W=P_el, P_fan_low_W=P_lo, P_fan_high_W=P_hi, P_air_W=op["Q_gas"] * op["dp"],
                wire_to_air=op["Q_gas"] * op["dp"] / P_el, P_cell_W=bat["P_cell_W"], I_cell_A=bat["I_A"],
                noise_dBA=nz["nominal"], noise_low_dBA=nz["low"], noise_high_dBA=nz["high"],
                noise_duty_law_dBA=nz["duty_law"], T_gas_C=st["T_gas_C"], dome_dp_Pa=bd["info"]["dome_dp_Pa"],
                runtime_h=bat["runtime_h"], cooks=bat["cooks"], T_makeup_C=st.get("T_in_C"))


def duty_point(fan, sysv, Q_Lps, p, label=None):
    """Speed needed for a duty; if it exceeds the fan's maximum speed, the operating point at the
    maximum speed is returned instead (reached = False)."""
    req = m.required_speed(fan, sysv, Q_Lps * 1e-3)
    reached = req["speed_ratio"] <= fan.max_s + 1e-9
    op = req if reached else m.operating_point(fan, sysv, fan.max_s * fan.N_rated)
    rec = op_record(fan, sysv, op, p, label)
    rec.update(target_Lps=Q_Lps, reached=bool(reached), rpm_needed=req["speed_rpm"],
               speed_needed_pct_rated=100 * req["speed_ratio"])
    return rec


def max_point(fan, sysv, p, label=None):
    op = m.operating_point(fan, sysv, fan.max_s * fan.N_rated)
    rec = op_record(fan, sysv, op, p, label)
    rec.update(n_intersections=op["n_intersections"])
    return rec


def speed_point(fan, sysv, rpm, p, label=None):
    op = m.operating_point(fan, sysv, rpm)
    return op_record(fan, sysv, op, p, label)


def installed_fan_curve(fan, sysv, s, Qmax_Lps=10.0, Qmin_Lps=1.0, n=73):
    """Fan pressure along the Q_ref axis at the gas state of sysv (hot volume and density applied),
    so it can be drawn on the same axes as the system curve.  Starts at Qmin_Lps: toward zero flow
    the cooking-state gas temperature is an extrapolation (see gas_state)."""
    out = []
    for Q in np.linspace(Qmin_Lps, Qmax_Lps, n):
        st = sysv.state(Q * 1e-3)
        dpf = fan.dp(st["Q_gas"], s, st["rho_gas"])
        if dpf < 0:
            break
        out.append([round(float(Q), 4), round(float(dpf), 3)])
    return out


# ----------------------------------------------------------------------------
# battery
# ----------------------------------------------------------------------------
def battery(P_fan_W, fan, p, cook_min=None, eol=False):
    """Cell drain and runtime.  Custom wheel (5 V rail): P_cell = (P_fan + electronics) / boost_5V,
    where P_fan already contains the 90 % driver inside the 24 % wire-to-air.  Catalog 12 V blower:
    P_cell = P_fan / boost_12V + electronics / boost_5V.  I^2 R loss of the cell added.
    Usable energy = V_nom x Ah x usable_window (x eol_frac for an aged cell)."""
    el = p["electrical"]
    cell = m.load_batteries()["cells"][el["cell"]]
    if fan is not None and fan.d.get("power_model") == "wire_to_air":
        P_cell = (P_fan_W + el["electronics_W"]) / el["boost_eff_5V"]
    else:
        P_cell = P_fan_W / el["boost_eff_12V"] + el["electronics_W"] / el["boost_eff_5V"]
    I = P_cell / cell["V_nom"]
    P_drain = P_cell + I * I * cell["R_int_ohm"]
    E = cell["V_nom"] * cell["capacity_Ah"] * el["usable_window"] * (el["eol_frac"] if eol else 1.0)
    t_h = E / P_drain
    cm = el["cook_min"] if cook_min is None else cook_min
    return dict(P_cell_W=P_cell, I_A=I, P_drain_W=P_drain, E_usable_Wh=E, runtime_h=t_h,
                cooks=60.0 * t_h / cm, cook_min=cm)


def custom_fan_power_chain(Q_gas, dp, p):
    """Explicit chain for the custom wheel: air power -> wheel+motor -> driver -> 5 V rail -> cell."""
    cf, el = p["custom_fan"], p["electrical"]
    P_air = Q_gas * dp
    eta_wm = cf["wire_to_air"] / el["driver_eff"]
    P_motor_in = P_air / eta_wm
    P_driver_in = P_motor_in / el["driver_eff"] + cf["P_fixed_W"]
    P_5V = P_driver_in + el["electronics_W"]
    return dict(P_air_W=P_air, eta_wheel_motor=eta_wm, P_motor_in_W=P_motor_in, P_driver_in_W=P_driver_in,
                P_5V_W=P_5V, P_cell_W=P_5V / el["boost_eff_5V"])


# ----------------------------------------------------------------------------
# moisture comparison: plain closed lid
# ----------------------------------------------------------------------------
def plain_lid_moisture(evap_gps, Q_nat_Lps, p):
    """Plain closed lid (no fan): steam generation displaces the gas; room air enters only by a
    small natural exchange Q_nat (estimate 0.05-0.3 L/s: vent hole and rim gaps; the older model's
    fan-off chimney flow was 0.19 L/s, research/K03 0.03-0.4 L/s).  Well-mixed vapour content."""
    amb = p["ambient"]
    rho_room, w_amb = m.rho_ambient(amb), m.w_ambient(amb)
    m_da = rho_room * Q_nat_Lps * 1e-3 / (1 + w_amb)
    w = (m_da * w_amb + evap_gps * 1e-3) / max(m_da, 1e-12)
    pv = m.vapour_pressure(w, amb["p_Pa"])
    return dict(w=w, p_v=pv, T_dew_C=m.dew_point(pv), vapour_mole_frac=pv / amb["p_Pa"],
                steam_volume_Lps=evap_gps * 1e-3 / (amb["p_Pa"] / (m.R_WV * (p["pan"]["T_vapour_C"] + 273.15))) * 1e3)


def dome_moisture_short_circuit(Q_ref, f_sc, p, evap_gps=None, C=None):
    """Dome-air vapour content when a fraction f_sc of the air-wash make-up air short-circuits from the
    slot exit straight into the basket band (lead 8.8 asks the final CFD for this fraction).  Only the
    rest of the make-up air plus the rim seepage flushes the dome:
        Q_flush = (1 - f_sc) Q_makeup + Q_rim,   w_dome = w_room + evap / m_dryair(Q_flush).
    A vapour mass balance only: it does not need the heat pickup.  The exhaust (dome air mixed with the
    short-circuited room air) keeps the well-mixed value."""
    C = system_C(p) if C is None else C
    sp = inlet_split(Q_ref, p, C, rim_conductance(p))
    amb = p["ambient"]
    ev = (p["pan"]["evap_gps"] if evap_gps is None else evap_gps) * 1e-3
    Qf = (1.0 - f_sc) * sp["Q_makeup"] + sp["Q_rim"]
    m_da = m.rho_ambient(amb) * Qf / (1.0 + m.w_ambient(amb))
    w = m.w_ambient(amb) + ev / max(m_da, 1e-12)
    pv = m.vapour_pressure(w, amb["p_Pa"])
    return dict(f_sc=f_sc, Q_flush_Lps=Qf * 1e3, w=w, p_v=pv, T_dew_C=m.dew_point(pv))


def final_cfd_exterior(cfdinfo=None, p=None):
    """Room-air run above the lid in the final-geometry CFD (lead 8.8: recirculation from the exhaust
    reveal back into the inlet gap).  None when the compiled file has no 'exterior' block."""
    cfdinfo = cfdinfo or load_cfd(p)
    fin = cfdinfo.get("final") or {}
    ex = fin.get("exterior") if isinstance(fin, dict) else None
    if not isinstance(ex, dict):
        return None
    res = ex.get("residuals_final_initial") or {}
    rmax = max((x.get("value") or 0.0 for x in res.values() if isinstance(x, dict)), default=None)
    return dict(drawn_back_pct=_val(ex, "exhaust_drawn_back_into_inlet"),
                exhaust_frac_in_makeup_pct=_val(ex, "exhaust_fraction_in_makeup_air"),
                T_makeup_C=_val(ex, "makeup_air_temperature"), dT_makeup_K=_val(ex, "makeup_air_temperature_rise"),
                dT_from_recirculation_K=_val(ex, "rise_explained_by_recirculation"),
                T_exhaust_used_C=_val(ex, "exhaust_temperature_used"), mass_imbalance=_val(ex, "mass_imbalance"),
                T_makeup_pk2pk_K=_val(ex, "T_makeup_pk2pk_last600"), max_final_residual=rmax, cells=_val(ex, "cells"),
                description=ex.get("description"))


def recirculation_balance(Q_ref, f_mk, p, fit=None, evap_gps=None, C=None):
    """Effect of exhaust drawn back into the fresh-air gap (well-mixed dome, no short-circuit).
    f_mk = fraction of the gap's make-up air that is the lid's own exhaust (CFD exterior: 'exhaust
    fraction in make-up air').  Vapour: only the room-air part dilutes the steam, so
        w = w_room + evap / m_dryair(fresh),  fresh = (1 - f_mk) Q_makeup + Q_rim   (mass balance, robust).
    Temperature: with the same heat picked up, the loop multiplies the once-through rise by
    1 / (1 - f_tot), f_tot = f_mk Q_makeup / Q (upper bound: a hotter dome takes less heat from the pan,
    and a hotter exhaust jet is more buoyant and less likely to be re-ingested)."""
    C = system_C(p) if C is None else C
    sp = inlet_split(Q_ref, p, C, rim_conductance(p))
    amb = p["ambient"]
    ev = (p["pan"]["evap_gps"] if evap_gps is None else evap_gps) * 1e-3
    Qf = (1.0 - f_mk) * sp["Q_makeup"] + sp["Q_rim"]
    m_da = m.rho_ambient(amb) * Qf / (1.0 + m.w_ambient(amb))
    w = m.w_ambient(amb) + ev / max(m_da, 1e-12)
    pv = m.vapour_pressure(w, amb["p_Pa"])
    st = gas_state(Q_ref, p, fit or (heat_fit_fix(p) if is_fix(p) else heat_fit(p, source="reviewed")), "cooking",
                   evap_gps=evap_gps)
    f_tot = f_mk * sp["Q_makeup"] / Q_ref
    T0 = st["T_in_C"]                        # inflow temperature without recirculation (room, or warmed by the pan)
    T_loop = T0 + (st["T_gas_C"] - T0) / max(1.0 - f_tot, 1e-6)
    return dict(f_makeup=f_mk, f_total=f_tot, Q_fresh_Lps=Qf * 1e3, w=w, p_v=pv, T_dew_C=m.dew_point(pv),
                T_once_through_C=st["T_gas_C"], T_loop_upper_C=T_loop, T_inflow_C=T0,
                T_makeup_loop_C=T0 + f_tot / max(1.0 - f_tot, 1e-6) * (st["T_gas_C"] - T0) if f_tot < 1 else float("inf"))


# ----------------------------------------------------------------------------
# V1 path
# ----------------------------------------------------------------------------
def v1_overrides(p, case="central"):
    """SystemV1 overrides for the V1 diagnosis.  central: 16 x 6 mm holes (4.52 cm2), 57 cm2
    effective face (K04), model pad/foam/carbon assumptions, rim sealed; 'dense_pad': pad at
    186 Pa per m/s (K04 Davies); 'leaky_rim': plus a 6.6 cm2 rim gap."""
    v = p["v1"]
    o = {"hole_d_m": v["hole_d_m"], "filter_d_eff_m": math.sqrt(4 * v["filter_face_m2"] / math.pi)}
    if case == "dense_pad":
        o["pad_resistance_Pa_s_m"] = v["pad_dense_Pa_s_m"]
    return o, case != "leaky_rim"


def v1_system(p, case="central"):
    o, sealed = v1_overrides(p, case)
    return m.SystemV1(o, T_gas_C=25.0, sealed_rim=sealed)


def v1_diagnosis(p):
    """V1 blower on the V1 path (three cases) and on the V2 final path; pressure the V1 path needs."""
    fan = m.Fan("v1_blower")
    rows = []
    for case in ("central", "dense_pad", "leaky_rim"):
        sv = v1_system(p, case)
        op = m.operating_point(fan, sv)
        d = op["breakdown"]["dp"]
        rows.append(dict(case=case, Q_Lps=op["Q_ref"] * 1e3, dp_Pa=op["dp"],
                         pct_shutoff=100 * op["dp"] / fan.dP_shutoff, phi=op["Q_gas"] / fan.Q_free,
                         stall_phi=fan.stall_frac, stalled=bool(op["stalled"]),
                         hole_jet_mps=op["breakdown"]["info"]["V_hole"],
                         face_velocity_mps=op["breakdown"]["info"]["V_face"],
                         carbon_contact_ms=1e3 * op["breakdown"]["info"]["ebct_carbon_s"],
                         dp_parts=dict(d), need_3Lps_Pa=sv.dp_total(3e-3), need_4Lps_Pa=sv.dp_total(4e-3),
                         need_6Lps_Pa=sv.dp_total(6e-3),
                         noise=noise_estimate(fan, 1.0, op["Q_gas"], op["dp"], op["stalled"]),
                         P_fan_W=fan.power(op["Q_gas"], 1.0, op["breakdown"]["state"]["rho_gas"], 0.15),
                         curve=[[round(q * 1e3, 3), round(sv.dp_total(q), 3)] for q in np.linspace(0, 9e-3, 37)]))
    s_cold = SystemV2Final(p, thermal="cold")
    s_hot = SystemV2Final(p, thermal="cooking")
    on_v2 = {}
    for name, sv in (("cold bench", s_cold), ("cooking", s_hot)):
        op = m.operating_point(fan, sv)
        on_v2[name] = dict(Q_Lps=op["Q_ref"] * 1e3, Q_hot_Lps=op["Q_gas"] * 1e3, dp_Pa=op["dp"],
                           pct_shutoff=100 * op["dp"] / fan.dP_shutoff, phi=op["Q_gas"] / fan.Q_free,
                           stalled=bool(op["stalled"]),
                           noise=noise_estimate(fan, 1.0, op["Q_gas"], op["dp"], op["stalled"]))
    return dict(fan=fan.id, shutoff_Pa=fan.dP_shutoff, free_Lps=fan.Q_free * 1e3, cases=rows, on_v2=on_v2,
                hole_area_cm2=16 * 0.25 * math.pi * p["v1"]["hole_d_m"] ** 2 * 1e4,
                filter_face_cm2=p["v1"]["filter_face_m2"] * 1e4)


# ----------------------------------------------------------------------------
# convenience
# ----------------------------------------------------------------------------
def system_C(p):
    """Central make-up calibration factor of the configuration (fix: interior fix CFD; D3: reviewed older CFD)."""
    return makeup_calibration_fix(p)["C"] if is_fix(p) else makeup_calibration(p)["C"]


def systems(p=None):
    """The standard set of V2 final systems used by the report."""
    p = p or load_v2()
    return dict(clean=SystemV2Final(p), loaded=SystemV2Final(p, media_mult=2.0),
                cold=SystemV2Final(p, thermal="cold"), cold_loaded=SystemV2Final(p, thermal="cold", media_mult=2.0))


def fan(fan_id):
    return m.Fan(fan_id)


def speed_cap(F, p, Q_set_Lps, frac=None, **sys_kw):
    """Medium speed cap by the spec rule (SD 5.3.4): the speed at which the flow is still frac (0.9) of the set-point
    with the media resistance doubled (filter due)."""
    frac = p["custom_fan"].get("cap_rule_frac", 0.9) if frac is None else frac
    sl = SystemV2Final(p, media_mult=2.0, **sys_kw)
    return m.required_speed(F, sl, frac * Q_set_Lps * 1e-3)["speed_rpm"]


def media_mult_at_cap(F, p, Q_set_Lps, cap_rpm, lo=1.0, hi=2.0, tol=1e-4, **sys_kw):
    """Media-resistance multiplier at which holding Q_set needs exactly the cap speed (constant-flow control runs
    out of speed there)."""
    def need(mm):
        return m.required_speed(F, SystemV2Final(p, media_mult=mm, **sys_kw), Q_set_Lps * 1e-3)["speed_rpm"] - cap_rpm
    if need(hi) <= 0:
        return hi
    if need(lo) >= 0:
        return lo
    return brentq(need, lo, hi, xtol=tol)


def flow_at_noise(F, sysv, p, target_dBA, Q_lo=2.0, Q_hi=6.0):
    """Room-air flow [L/s] at which the nominal (fan-law) noise of the custom wheel on sysv equals target_dBA, and the
    flows at which the band edges do."""
    def f(Q, key="noise_dBA"):
        return duty_point(F, sysv, Q, p)[key] - target_dBA
    out = {}
    for key in ("noise_dBA", "noise_high_dBA", "noise_low_dBA"):
        a, b = f(Q_lo, key), f(Q_hi, key)
        out[key] = brentq(lambda q: f(q, key), Q_lo, Q_hi, xtol=1e-5) if a < 0 < b else None
    return out


if __name__ == "__main__":
    P = load_v2()
    S = systems(P)
    F = fan("custom_bc80_v2")
    cal = makeup_calibration_fix(P)
    fc = fume_calibration_fix(P)
    print("make-up calibration C = %.3f on the resolved part (fix CFD %s; 2 mm cases %.3f-%.3f); K clean plenum = %.2f"
          % (cal["C"], cal["case"], cal["C_2mm_range"][0], cal["C_2mm_range"][1], fc["K_clean"]))
    for name, Qs in zip(SPEEDS, (3.0, 4.0, 6.0)):
        r = duty_point(F, S["clean"], Qs, P, name)
        st = S["clean"].state(Qs * 1e-3)
        print("%-6s %.1f L/s: %.1f Pa, dome %.1f Pa, %.0f rpm, %.2f W, %.1f dBA (%.1f-%.1f), make-up %.1f C, exhaust %.1f C, %.2f h" % (
            name, r["Q_Lps"], r["dp_Pa"], r["dome_dp_Pa"], r["rpm"], r["P_fan_W"], r["noise_dBA"],
            r["noise_low_dBA"], r["noise_high_dBA"], st["T_in_C"], r["T_gas_C"], r["runtime_h"]))
