"""PanHalo V2 design-spec sizing script, revision D4 (supports docs/V2_design_spec.md, revision D4, final pass).

Started from v3_spec_sizing.py (revision D3).  What changed in its job:
- D4 takes every dimension, area and mass from CAD V4 as built (lead decisions 12.2 item 10):
  cad/out_v4/params_used.json (parameters), checks.json (areas, clearances, removal checks) and
  mass_table.json (masses).  This script reads those three files, recomputes from the parameters every
  geometry-derived number that the spec quotes, compares each one with the CAD's own value, and uses the
  CAD value where the two are reported side by side.
- Final pass (lead 12.4 to 12.6): CAD V4 now carries the fan board on its aluminium plate, the gap pad, the
  neck heat shield (ring and film), the bright low-emissivity film under the head, the main flex, the
  five-trace tail, the Hall switch, the exhaust-NTC bead, three magnets, the 2.5 mm hollow service strut,
  the wider ledge (G10 land 2.0) and the solid lower band of the mesh sleeve.  Every CAD part is mapped to a
  spec part number (4.1); the seam's net area includes the service strut; Medium is one number, 4.0 L/s
  (lead 12.4 item 1), so the speed tables run at 3.0 / 4.0 / 6.0 L/s.
- It also reads the airflow results (analysis/cfd/fix: interior case metrics, exterior_results.json, and the
  coupled final report fix_final.json, falling back to the coupled-run case metrics fix_cpl_* only while that
  report is absent) so the spec quotes one set of simulated numbers.  It does not re-derive them.
- It does NOT compute fan pressure, fan speed, electrical power, noise, runtime, cooks per charge, cartridge
  life or any temperature inside the lid.  Those come from the 1-D system model re-run
  (analysis/model/results/v2_fix.md, landed) and the coupled final CFD (analysis/cfd/fix/fix_final.md).
  One exception, allowed by lead 12.5 item 9: the hard-cook energy is the D3 value scaled by the 1-D model's
  fan-power ratio (an estimate).  While a source was not yet released (its flag file in docs/_d4_pending/
  absent), a value from it carried "[pending review]" with a row in the register; no "[pending D4 model]" or
  "[pending D4 cost]" marker may remain.  Closing (23 Nov): all three flag files are present, so no pending
  marker of any kind may remain anywhere in the spec and the register may list no marker row.

Run:   python3 v4_spec_sizing.py            prints the tables and writes v4_spec_results.json next to it
       python3 v4_spec_sizing.py --check    also fails (exit 1) if a recomputed number disagrees with CAD V4,
                                            if the CFD geometry no longer matches the CAD where it should,
                                            if any section outside the history sections carries a D3 leftover,
                                            if a table is malformed or lacks its 'How to read' line, if an
                                            internal reference (section, issue, test, requirement, seal) does
                                            not resolve, if a retired marker ([pending D4 model], [pending D4
                                            cost]) is left, or if the [pending review] markers and the register
                                            docs/_d4_pending/specB_register.md disagree; once all three flag
                                            files are present, if any "[pending" string is left anywhere in the
                                            spec or the register still lists a marker row (--spec PATH to point
                                            at another copy of the spec)

Frame: r, z in mm, z = 0 at the glass top surface at the hole edge (r 46), z up.  Flows are referred to
room air at 25 C (the flow basis of the whole programme).  Air speeds are flow / area on that basis: the
real speed is higher by the gas expansion, (273 + T) / 298 for local temperature T, and on the fume side
also by the steam (0.3 g/s); the 1-D model gives the hot flow at the fan (4.03 / 5.10 / 7.21 L/s).
"""
import argparse
import json
import math
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CAD = os.path.join(ROOT, "cad", "out_v4")
CFD = os.path.join(ROOT, "analysis", "cfd", "fix")
SPEC = os.path.join(ROOT, "docs", "V2_design_spec.md")
PENDING_MODEL = os.path.join(ROOT, "analysis", "model", "results", "v2_fix.md")
PENDING_CFD = os.path.join(CFD, "fix_final.md")
INTERIOR_REPORT = os.path.join(CFD, "interior_results.md")
FINAL_CFD_JSON = os.path.join(CFD, "fix_final.json")
MODEL_JSON = os.path.join(ROOT, "analysis", "model", "results", "v2_fix.json")
D3_RESULTS = os.path.join(HERE, "v3_spec_results.json")
FLAGS = {name: os.path.join(ROOT, "docs", "_d4_pending", name) for name in ("DONE_cost.txt", "DONE_cad.txt", "DONE_cfd.txt")}

FLOWS = (3.0, 4.0, 6.0)                 # L/s, room-air basis: Low, Medium (one number, lead 12.4 item 1), High
SEEP_LPS = 0.1                          # rim seepage assumed in the CFD (fresh-air path carries Q - 0.1)


def load(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


P = load(os.path.join(CAD, "params_used.json"))
C = load(os.path.join(CAD, "checks.json"))
M = load(os.path.join(CAD, "mass_table.json"))


def _r(x, n=2):
    if x is None:
        return None
    if isinstance(x, float) and math.isnan(x):
        return None
    return round(float(x), n)


# ---------------------------------------------------------------- CAD check lookup
def cad_check(fragment, cat=None):
    """Return the CAD check whose name contains `fragment` (first match)."""
    for c in C["checks"]:
        if fragment in c["name"] and (cat is None or c["cat"] == cat):
            return c
    raise KeyError(fragment)


def cad_area(fragment):
    for a in C["flow_areas"]:
        if a["section"].startswith(fragment) or fragment in a["section"]:
            return a
    raise KeyError(fragment)


def nums(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", str(s))]


# ---------------------------------------------------------------- glass
R_G, T_G, R_H = P["glass_R"], P["glass_t"], P["glass_hole_r"]
Z0 = math.sqrt(R_G ** 2 - R_H ** 2)


def glass_top(r):
    return math.sqrt(R_G ** 2 - r ** 2) - Z0


def glass_under(r):
    return math.sqrt((R_G - T_G) ** 2 - r ** 2) - Z0


def glass_slope_deg(r):
    return math.degrees(math.asin(r / R_G))


# ---------------------------------------------------------------- slot (fresh-air side, under the glass)
def cap_top(r):
    (r0, z0), (r1, z1) = P["cap_cone"]
    if r <= r0:
        return z0
    return z0 + (z1 - z0) * (r - r0) / (r1 - r0)


def nut_under(r):
    """Clamp-nut underside: straight line from the sleeve end (r 44.75, z -7.0) through z -9.0 at r 56."""
    r0, z0 = P["sleeve_r_out"], P["sleeve_z_bot"]
    k = (P["nut_z_at_56"] - z0) / (56.0 - r0)
    return z0 + k * (r - r0)


NUT_LIP_R = nums(cad_check("nut lip meets the glass")["value"])[0]


def slot_roof(r):
    if r <= P["sleeve_r_out"]:
        return P["sleeve_z_bot"]
    if r <= NUT_LIP_R:
        return nut_under(r)
    return glass_under(r)


def slot_h(r):
    return slot_roof(r) - cap_top(r)


# ---------------------------------------------------------------- recomputed areas (mm2) and the CAD values
def recompute():
    pi = math.pi
    out = {}
    # fresh-air path
    # the drum's bottom face runs from r 61.0 (start of its inner chamfer) to r 61.5; the gap is narrowest at the
    # inner corner because the glass falls outward.  CAD quotes that gap and multiplies it by 2 pi x 61.5.
    r, r_in = P["puck_r"], P["skirt_chamfer"][0]
    gap_v = P["drum_z0"] - glass_top(r_in)
    gap_n = math.hypot(r_in, P["drum_z0"] + Z0) - R_G          # shortest distance from the inner corner to the glass
    out["inlet gap"] = dict(r=r, r_inner_corner=r_in, h_vertical=gap_v, h_normal=gap_n, A=2 * pi * r * gap_n,
                            cad=cad_area("inlet: shadow gap"))
    out["inlet path under the skirt"] = dict(A=None, cad=cad_area("inlet path under the drum skirt"))
    h = P["deck_z0_outer"] - P["hub_top_z"]
    out["under-deck channel r 42"] = dict(r=42.0, h=h, A=2 * pi * 42.0 * h, cad=cad_area("under-deck channel"))
    ri, ro = P["well_r_out"], P["sleeve_r_in"]
    out["hub annulus"] = dict(A=pi * (ro ** 2 - ri ** 2) - P["hub_rib_n"] * P["hub_rib_t"] * (ro - ri),
                              cad=cad_area("hub annulus"))
    out["slot inlet r 42"] = dict(r=42.0, h=slot_h(42.0), A=2 * pi * 42.0 * slot_h(42.0), cad=cad_area("slot inlet"))
    rp = P["post_r"]
    out["slot at the posts r 58"] = dict(r=rp, h=slot_h(rp), A=(2 * pi * rp - P["post_n"] * P["post_d"]) * slot_h(rp),
                                         cad=cad_area("slot at the posts"))
    out["slot upstream of the lip r 74"] = dict(r=74.0, h=slot_h(74.0), A=2 * pi * 74.0 * slot_h(74.0),
                                                cad=cad_area("slot upstream of the lip"))
    a_noz = cad_area("air-wash nozzle")
    r_noz = nums(re.search(r"lip r [\d.]+", a_noz["section"]).group(0))[0]
    out["air-wash nozzle"] = dict(r=r_noz, h=P["nozzle_gap"],
                                  A=(2 * pi * r_noz - P["nozzle_rib_n"] * P["nozzle_rib_w"]) * P["nozzle_gap"], cad=a_noz)
    # fume path
    (r1, z1) = (P["step_r"][0], P["flange_z_bot"])
    (r2, z2) = (P["step_r"][1], P["dish_z_bot"])
    slant = math.hypot(r1 - r2, z1 - z2)
    gross = pi * (r1 + r2) * slant
    a_step = cad_area("perforated step, open area")
    n_holes = int(nums(re.search(r"\(\d+ holes", a_step["section"]).group(0))[0])
    open_ = n_holes * pi * (P["step_hole_d"] / 2) ** 2
    row_pitch = P["step_pitch"] * math.sin(math.radians(60.0))
    rows = int(nums(cad_check("step perforation: rows")["value"])[0])
    band = nums(cad_check("step perforation: rows")["value"])[3]
    out["perforated cone"] = dict(gross=gross, slant=slant, angle_deg=math.degrees(math.atan2(z1 - z2, r1 - r2)),
                                  holes=n_holes, A=open_, open_frac_of_cone=open_ / gross,
                                  field_open_frac=(pi / 4 * P["step_hole_d"] ** 2) / (math.sqrt(3) / 2 * P["step_pitch"] ** 2),
                                  rows=rows, band_along_cone=band,
                                  used_by_rows=(rows - 1) * row_pitch + P["step_hole_d"],
                                  needed_for_next_row=rows * row_pitch + P["step_hole_d"], cad=a_step)
    out["flame-trap mesh face"] = dict(A=None, cad=cad_area("flame-trap mesh face"))
    dish_top = P["dish_z_bot"] + P["basket_wall"]
    h_dish = P["pack_z"][0] - dish_top
    out["dirty plenum over the dish r 41"] = dict(r=r2, h=h_dish, A=2 * pi * r2 * h_dish, cad=cad_area("dirty plenum over the dish"))
    fl_top_in = P["flange_z_bot"] + P["basket_wall"]
    fl_top_out = fl_top_in - P["flange_slope"]
    h_in, h_out = P["pack_z"][0] - fl_top_in, P["pack_z"][0] - fl_top_out
    out["dirty plenum over the flange r 50"] = dict(r=r1, h=h_in, h_at_r74=h_out, A=2 * pi * r1 * h_in,
                                                     cad=cad_area("dirty plenum over the flange"))
    out["pleat media"] = dict(A=None, cad=cad_area("pleat media"))
    h_cp = P["honey_z"][0] - P["pack_z"][1]
    out["clean plenum entry r 33"] = dict(r=P["honey_r"], h=h_cp, A=2 * pi * P["honey_r"] * h_cp, cad=cad_area("clean plenum entry"))
    out["clean plenum under the flared mouth"] = dict(A=None, cad=cad_area("clean plenum under the flared mouth"))
    out["clean-plenum wedge"] = dict(A=None, cad=cad_area("clean-plenum wedge"))
    out["honeycomb face"] = dict(A=pi * P["honey_r"] ** 2, cad=cad_area("honeycomb face"))
    pitch = 25.4 / math.sqrt(200.0)
    ofa = ((pitch - P["honey_wall"]) / pitch) ** 2
    out["honeycomb channels"] = dict(A=pi * P["honey_r"] ** 2 * ofa, ofa=ofa, cad=None)
    gopen = (pi / 4 * P["guard_hole_d"] ** 2) / (math.sqrt(3) / 2 * P["guard_pitch"] ** 2)
    out["inlet guard (open)"] = dict(A=pi * P["guard_r"] ** 2 * gopen, face=pi * P["guard_r"] ** 2, open_frac=gopen, cad=None)
    out["impeller eye, net of the hub cup"] = dict(A=pi * (P["bm_throat_r"] ** 2 - P["imp_hub_r"] ** 2),
                                                    cad=cad_area("impeller eye"))
    b2 = P["imp_back_z"][0] - P["imp_shroud_top_tip"]
    out["wheel exit (pi D2 b2)"] = dict(A=pi * 2 * P["imp_r"] * b2, b2=b2, cad=None)
    face_h = P["reveal_z"][1] - P["reveal_z"][0]
    w_n_simple = face_h * math.cos(math.radians(P["reveal_deg"])) - 2 * P["reveal_liner_t"]
    w_n = nums(re.search(r"\(([\d.]+) mm normal\)", cad_area("clean-air seam passage entry")["section"]).group(1))[0]
    r_e = P["reveal_floor_r"]
    r_m = nums(re.search(r"at r [\d.]+", cad_area("clean-air seam NET")["section"]).group(0))[0]
    n_s = len(P["strut_angles"])
    # one of the four struts is the hollow service strut (lead 12.6 item 7): 2.5 mm thick, the other three strut_w
    w_service = P.get("service_strut_w", P["strut_w"])
    strut_widths = [P["strut_w"]] * (n_s - 1) + [w_service]
    out["seam passage entry"] = dict(r=r_e, w_normal=w_n, w_normal_simple=w_n_simple, A=2 * pi * r_e * w_n,
                                     cad=cad_area("clean-air seam passage entry"))
    out["seam net of struts"] = dict(r=r_m, struts=n_s, strut_widths=strut_widths,
                                     A=2 * pi * r_m * w_n - sum(strut_widths) * w_n,
                                     A_without_service_strut=2 * pi * r_m * w_n - n_s * P["strut_w"] * w_n,
                                     cad=cad_area("clean-air seam NET"))
    out["seam at the NTC bead"] = dict(A=None, cad=cad_area("clean-air seam at the NTC bead"))
    out["seam exit on the drum face"] = dict(r=P["puck_r"], A=2 * pi * P["puck_r"] * w_n, cad=cad_area("clean-air seam exit"))
    return out


AREAS = recompute()

FRESH = ["inlet gap", "inlet path under the skirt", "under-deck channel r 42", "hub annulus", "slot inlet r 42",
         "slot at the posts r 58", "slot upstream of the lip r 74", "air-wash nozzle"]
FUME = ["perforated cone", "flame-trap mesh face", "dirty plenum over the dish r 41", "dirty plenum over the flange r 50",
        "pleat media", "clean plenum entry r 33", "clean plenum under the flared mouth", "clean-plenum wedge",
        "honeycomb face", "honeycomb channels", "inlet guard (open)", "impeller eye, net of the hub cup",
        "wheel exit (pi D2 b2)", "seam passage entry", "seam net of struts", "seam at the NTC bead",
        "seam exit on the drum face"]


def area_cm2(key):
    """CAD value where the CAD reports one (authority), else this script's own value."""
    a = AREAS[key]
    if a.get("cad") is not None:
        return a["cad"]["area_cm2"]
    return a["A"] / 100.0


def media():
    """Media area (lead 12.4 item 6): 0.108 m2 is the media inside the Ø138 field before potting (CAD's 1,082 cm2);
    about 0.10 m2 is active after the potting band and the comb teeth (the 1-D model's 0.102 m2, range 0.093 to 0.107).
    The sharp-fold formula (0.121 m2) is kept only as a cross-check of the pleat count."""
    out = dict(before_potting_m2=area_cm2("pleat media") / 1e4,
               basis="lead 12.4 item 6: 0.108 m2 before potting (CAD), about 0.10 m2 active (1-D model v2_fix.json pack)")
    try:
        pk = load(MODEL_JSON)["pack"]
        out.update(net_m2=pk["A_net_m2"], net_range_m2=pk["A_net_range_m2"], gross_model_m2=pk["A_gross_m2"],
                   sharp_fold_m2=pk["A_sharp_fold_m2"], pleats=pk["n"], face_m2=pk["A_face_m2"], mouth_mm=pk["w_open_m"] * 1e3,
                   potting_frac=pk["f_potting"], comb_frac=pk["f_comb"])
    except Exception as exc:
        out["error"] = str(exc)
    return out


# ---------------------------------------------------------------- heights, food room, pan fit
def heights():
    head_top = P["head_z0"] + P["head_h"]
    seat = P["seat1_z"]
    dish_u = P["dish_z_bot"]
    fl_in = P["flange_z_bot"]
    fl_out = fl_in - P["flange_slope"]
    od = 2 * P["rim_r_out"]
    pans = {}
    for name, rs in zip(("10 in", "11 in", "12 in", "12.5 in"), P["seat_r"]):
        nominal_mm = float(name.split()[0]) * 25.4
        pans[name] = dict(seat_r=rs, seat_dia=2 * rs, nominal_dia_mm=nominal_mm, seat_plane_z=seat,
                          food_room_under_dish=dish_u - seat if False else -(seat - dish_u),
                          food_room_under_flange_inner=fl_in - seat, food_room_under_flange_outer=fl_out - seat,
                          glass_under_at_r74=glass_under(74.0) - seat, glass_under_at_r100=glass_under(100.0) - seat,
                          glass_under_at_seat=glass_under(min(rs, P["glass_edge_r"])) - seat,
                          lid_top_above_rim=head_top - seat)
    return dict(head_top=head_top, head_underside=P["head_z0"], neck=P["head_z0"] - P["puck_top_z"],
                drum=(P["drum_z0"], P["puck_top_z"]), seam_face=tuple(P["reveal_z"]), seam_deg=P["reveal_deg"],
                cap_band_above_seam=P["puck_top_z"] - P["reveal_z"][1],
                seam_bottom_above_inlet=P["reveal_z"][0] - P["drum_z0"],
                above_rim=head_top - seat, lid_od=od, ratio=(head_top - seat) / od,
                depth_below_glass_top=-dish_u, glass_edge_top=glass_top(P["glass_edge_r"]),
                glass_edge_under=glass_under(P["glass_edge_r"]), seat_plane=seat, pans=pans,
                overall_cad=nums(cad_check("overall lid height")["value"])[0])


# ---------------------------------------------------------------- mass, by D4 part number
D4_PARTS = [  # (number, D4 name, [CAD part names]); numbers kept from D3 where the part survives (spec 4.1)
    ("1", "Dome glass with frit bands", ["glass", "frit_hole", "frit_edge"]),
    ("2", "Stepped silicone rim, one seat plane", ["rim"]),
    ("2a", "Rim trim band, 304, 0.3 x 5 mm", ["rim_trim"]),
    ("3", "Hub", ["hub"]),
    ("4", "Clamp nut + 6 posts", ["nut"]),
    ("5", "Glass gaskets G1, G2", ["gasket_top", "gasket_bottom"]),
    ("6", "Stepped basket (with the wider ledge ring)", ["basket"]),
    ("7", "Flame-trap sleeve on the cone + its solid lower band", ["mesh_sleeve", "mesh_band"]),
    ("8", "Cartridge (with three magnets)", ["cart_cap", "cart_chimney", "cart_honeycomb", "cart_frame", "cart_pleats",
                                            "cart_potting", "cart_seal_g4", "cart_seal_g5", "magnets"]),
    ("9", "Lower drum (deck, skirt, bellmouth, seam lower lip) + hooks", ["puck_deck", "puck_hooks"]),
    ("10", "Cap band (top skin, R4 edge, seam upper lip, motor boss, struts incl. the service strut) + seam liners "
           "+ aluminium plate insert", ["puck_shell", "struts", "reveal_liners", "plate"]),
    ("11", "Head shell, neck, service top cap + neck heat shield (ring, film) + bright film under the head",
     ["head_shell", "neck", "head_top", "neck_shield", "shield_film", "lowe_film"]),
    ("12", "Halo light guide + dividers + floating cap button", ["halo_on", "halo_off", "halo_dividers", "button"]),
    ("13", "Inlet guard + felt liners", ["guard", "felt_lower", "felt_upper"]),
    ("14", "Fan: wheel + outer-rotor motor + motor leads", ["impeller", "motor", "motor_leads"]),
    ("15", "Cell pack", ["cell_pack"]),
    ("16", "Head board PCBA", ["pcb"]),
    ("17", "Main flex, five-trace tail, Hall switch, exhaust-NTC bead, grommets, screws, inserts, potting, USB-C, G3",
     ["main_flex", "hall_tail", "hall", "ntc_bead", "misc_not_modelled", "usb_c", "g3_seal"]),
    ("19", "Fan board PCBA on its gap pad (at the neck foot) + strip fire thermostat on the plate",
     ["fanboard", "fanboard_parts", "gap_pad", "tstat"]),
]
# Not in the CAD total (lead 12.6 item 9, final wording 18:35): gaskets at 1.5 to 2 mm (computed below) and the inlaid
# trim detail.  The ruling estimates 1,100 to 1,108 g as built: the 1,100 g target is missed by a few grams, the limit holds.
AS_BUILT_EXPECTED_G = (1100.0, 1108.0)
MASS_TO_TAKE_OUT = [("core out the silicone rim (119 g)", "15 g or more (est.)"), ("the all-silicone rim variant", "10 g"),
                    ("a 1.0 mm aluminium plate instead of 1.5 mm", "under 2 g")]          # lead 12.6 item 9, in this order
# Lead 12.4 item 14 gave 1,126 to 1,133 g for 3.2 mm glass as built, on the CAD total of that time (about 1,090 g as built
# with 3.0 mm). On the final CAD the same as-built increment gives AS_BUILT_EXPECTED_G + the 3.2 mm glass addition (mass()).
GLASS_3P2_AS_BUILT_RULING_G = (1126.0, 1133.0)


def mass():
    parts = {p["name"]: p for p in M["parts"] if p["group"] != "context"}
    used = set()
    rows = []
    for num, name, names in D4_PARTS:
        g = sum(parts[n]["mass_g"] for n in names)
        used.update(names)
        rows.append(dict(no=num, part=name, cad_parts=names, mass_g=g))
    missing = sorted(set(parts) - used)
    total = sum(p["mass_g"] for p in parts.values())
    grp = {k: v["mass_g"] for k, v in M["groups"].items()}
    trim = parts["rim_trim"]
    all_sil = total - trim["mass_g"] + trim["volume_cm3"] * P["rho_silicone"]
    glass_only = parts["glass"]["mass_g"]
    g32 = glass_only * (3.2 / 3.0 - 1.0)
    gaskets = parts["gasket_top"]["mass_g"] + parts["gasket_bottom"]["mass_g"]
    gasket_add = [gaskets * (t / P["gasket_t"] - 1.0) for t in (1.5, 2.0)]
    dome = grp["glass"] + grp["rim"] + grp["hub"]
    # the fan-electronics set that CAD added for lead 12.6 (fan board, plate, pad, shield, film, flex, tail, Hall, bead)
    fan_set = ["fanboard", "fanboard_parts", "gap_pad", "tstat", "plate", "neck_shield", "shield_film", "lowe_film", "main_flex",
               "hall_tail", "hall", "ntc_bead", "motor_leads"]
    by_group = {}
    for g in ("glass", "rim", "hub", "basket", "cartridge", "puck", "head"):
        by_group[g] = sorted(((n, parts[n]["mass_g"]) for n in parts if parts[n]["group"] == g), key=lambda x: -x[1])
    return dict(rows=rows, unassigned=missing, total=total, cad_total=M["totals"]["complete_lid_g"],
                all_silicone=all_sil, cad_all_silicone=M["totals"]["complete_lid_all_silicone_rim_g"],
                groups=grp, by_group=by_group, dome_assembly=dome, dishwasher_load=dome + grp["basket"],
                power_puck=grp["puck"] + grp["head"],
                cartridge=grp["cartridge"], glass_3p2_add=g32, glass_3p2_trim=total + g32,
                glass_3p2_all_silicone=all_sil + g32, gasket_add=gasket_add,
                with_2mm_gaskets=total + gasket_add[1], as_built_expected=AS_BUILT_EXPECTED_G,
                glass_3p2_as_built=(AS_BUILT_EXPECTED_G[0] + g32, AS_BUILT_EXPECTED_G[1] + g32),
                glass_3p2_as_built_ruling=GLASS_3P2_AS_BUILT_RULING_G,
                fan_set_g=sum(parts[n]["mass_g"] for n in fan_set if n in parts),
                fan_set_parts={n: parts[n]["mass_g"] for n in fan_set if n in parts},
                trim_volume_cm3=trim["volume_cm3"],
                weight_N=total * 9.81e-3, target=M["totals"]["target_g"], limit=M["totals"]["hard_limit_g"],
                cartridge_parts={n: parts[n]["mass_g"] for n in next(x for x in D4_PARTS if x[0] == "8")[2]})


# ---------------------------------------------------------------- airflow results (read, not recomputed)
INT_CASES = {
    "fix_int_step50w": "chosen basket (cone r 50 to 41), Medium 4 L/s",
    "fix_int_step50_Q3": "inboard cone r 50 to 46 (narrow), Low 3 L/s",
    "fix_int_step50": "inboard cone r 50 to 46 (narrow), Medium",
    "fix_int_step50_hot": "narrow cone, started from a still hot dome",
    "fix_int_step50_sc": "narrow cone, started from the short-circuit flow",
    "fix_int_step50_fine": "narrow cone, mesh check (finer mesh)",
    "fix_int_base": "outboard cone r 64 to 60 (lead 10.2), Medium",
    "fix_int_step40": "cone at r 40, Medium",
    "fix_int_noz15": "outboard cone with a 1.5 mm nozzle, Medium",
}
INT_KEYS = ["short_circuit_pct", "makeup_frac_r120_or_below_dish_pct", "Q_effective_dome_Ls", "V_dome_L",
            "air_change_time_nominal_s", "air_change_time_effective_s", "dewpoint_dome_mean_C", "dewpoint_dome_max_C",
            "condensation_margin_glass_K", "condensation_margin_min_dome_walls_K", "s_glass_areaavg", "s_glass_max",
            "walljet_attached_to_r_mm", "T_glass_areaavg_C", "T_glass_max_C", "T_glass_outer_max_C",
            "T_exhaust_massavg_C", "T_cart_inlet_massavg_C", "T_tray_bottom_areaavg_C", "T_dish_max_C", "T_flange_max_C",
            "T_rim_silicone_max_C", "T_dome_volavg_C", "p_dome_volavg_Pa", "p_least_negative_glass_or_rim_Pa",
            "dp_band_Pa", "dp_pack_Pa", "dp_honeycomb_Pa", "dp_room_to_core_Pa", "dp_room_to_outlet_static_Pa",
            "u_slot_exit_bulk_ms", "capture_pct", "pack_inflow_outer_half_area_pct", "pack_face_flux_max_over_mean",
            "pack_face_flux_min_over_mean", "makeup_zmin_lowest_mm", "water_must_condense_gs", "T_makeup_C", "iterations", "ncells"]


def interior():
    out = {}
    for name, label in INT_CASES.items():
        p = os.path.join(CFD, "cases", name, "metrics.json")
        if not os.path.exists(p):
            out[name] = dict(label=label, status="no metrics.json yet (still running or not run)")
            continue
        mt = load(p)
        rec = {k: mt.get(k) for k in INT_KEYS}
        rec["label"] = label
        rec["Q_Lps"] = mt["params"]["Q_Ls"]
        rec["T_makeup_C"] = mt.get("T_makeup_C")
        rec["metrics_mtime_utc"] = time.strftime("%Y-%m-%d %H:%M", time.gmtime(os.path.getmtime(p)))
        geo = mt.get("geometry", {})
        rec["geometry_as_modelled"] = dict(step_r=mt["params"].get("step_r"), step_dr=mt["params"].get("step_dr"),
                                           step_dz=mt["params"].get("step_dz"), flange_z=mt["params"].get("flange_z"),
                                           noz_gap=mt["params"].get("noz_gap"), lip_r=mt["params"].get("lip_r"),
                                           slot_exit_area_cm2=geo.get("slot", {}).get("exit_area_cm2"),
                                           cone_gross_cm2=geo.get("basket", {}).get("perforated_cone", {}).get("gross_area_cm2"),
                                           cone_open_fraction=geo.get("basket", {}).get("perforated_cone", {}).get("open_fraction"),
                                           pan_rim_r=mt["params"].get("pan_rim_r"), pan_depth=mt["params"].get("pan_depth"),
                                           seat_z=mt["params"].get("seat_z"))
        out[name] = rec
    return out


def interior_report():
    """The interior study's own report (prefer it where it exists, D4 brief section 2 item 3)."""
    p = os.path.join(CFD, "interior_results.json")
    if not os.path.exists(p):
        return dict(status="interior_results.json not yet written")
    j = load(p)
    keep = ("status", "winner", "criteria_met", "criteria_met_as_written", "hysteresis_ok", "fine_mesh_washed_glass",
            "low_washed_glass", "flushing_uncertainty_Ls", "warm_makeup_estimate_medium", "make_up_air_note")
    out = {k: j.get(k) for k in keep}
    out["generated"] = j.get("generated")
    return out


def exterior():
    e = load(os.path.join(CFD, "exterior_results.json"))
    r = e["recommended"]
    out = {"criterion": e["criterion"], "worst_case_drawn_back_pct": r["worst_case_drawn_back_pct"]}
    for spd in ("low", "medium", "high"):
        s = r[spd]
        ex = r["exposure_" + spd]
        out[spd] = dict(drawn_back_pct=s["exhaust_drawn_back_into_inlet"]["value"],
                        makeup_mean_C=s["makeup_air_temperature_mean"]["value"],
                        makeup_max_C=s["makeup_air_temperature_max"]["value"],
                        air_round_head_mean_C=ex["air_around_head"]["air_T_mean"]["value"],
                        air_round_head_max_C=ex["air_around_head"]["air_T_max"]["value"],
                        hand_from_above_C=ex["hand_from_above"]["air_T_mean"]["value"],
                        recess_under_head_C=ex["under_head_rim"]["air_T_mean"]["value"])
        for k, v in ex.items():
            if "forearm" in k or "jet" in k:
                out[spd][k] = dict(T_max=v.get("air_T_max", {}).get("value"), speed_max=v.get("speed_max", {}).get("value"))
    out["angle_summary"] = e["angle_and_hysteresis"]["summary"]
    out["assumed_exhaust_C"] = e["assumptions"].get("exhaust_temperature")
    return out


CPL_KEYS = ["T_makeup_C", "dewpoint_dome_mean_C", "Q_effective_dome_Ls", "condensation_margin_glass_K", "s_glass_areaavg",
            "walljet_attached_to_r_mm", "T_glass_areaavg_C", "T_glass_max_C", "T_glass_outer_max_C", "T_exhaust_massavg_C",
            "T_cart_inlet_massavg_C", "T_dome_volavg_C", "T_tray_bottom_areaavg_C", "T_dish_max_C", "T_rim_silicone_max_C",
            "p_dome_volavg_Pa", "p_least_negative_glass_or_rim_Pa", "short_circuit_pct"]


# fix_final.json (released with DONE_cfd.txt): where each CPL_KEYS value sits in a case of the report
FINAL_KEYS = {"T_makeup_C": ("coupling", "makeup_air_temperature"),
              "dewpoint_dome_mean_C": ("humidity_at_0p3_gs", "dome_dewpoint_mean"),
              "Q_effective_dome_Ls": ("flow", "effective_dome_flushing_flow"),
              "air_change_time_effective_s": ("flow", "air_change_time_effective"),
              "condensation_margin_glass_K": ("humidity_at_0p3_gs", "condensation_margin_glass"),
              "s_glass_areaavg": ("fume", "glass_mean"), "walljet_attached_to_r_mm": ("flow", "walljet_attached_to_r"),
              "T_glass_areaavg_C": ("temperature", "glass_inner_mean"), "T_glass_max_C": ("temperature", "glass_inner_max"),
              "T_glass_outer_max_C": ("temperature", "glass_outer_max"),
              "T_exhaust_massavg_C": ("temperature", "exhaust_massavg"),
              "T_cart_inlet_massavg_C": ("temperature", "cartridge_inlet_massavg"),
              "T_cart_inlet_max_C": ("temperature", "cartridge_inlet_local_max"),
              "T_dome_volavg_C": ("temperature", "dome_air_mean"), "T_flange_bottom_areaavg_C": ("temperature", "flange_mean"),
              "T_tray_bottom_areaavg_C": ("temperature", "dish_mean"), "T_dish_max_C": ("temperature", "dish_max"),
              "T_drum_areaavg_C": ("temperature", "basket_drum_mean"),
              "T_rim_silicone_max_C": ("temperature", "rim_silicone_max"),
              "p_dome_volavg_Pa": ("pressure", "dome_mean_gauge"),
              "p_least_negative_glass_or_rim_Pa": ("pressure", "glass_or_rim_least_negative_gauge"),
              "short_circuit_pct": ("flow", "short_circuit"), "heat_picked_up_W": ("heat", "picked_up_in_lid")}


def coupled():
    """The coupled runs with the warm make-up air.  Once fix_final.json is released (flag DONE_cfd.txt) its values are
    what the spec quotes, with the air round the head from its exterior cases; before that, the case metrics
    (analysis/cfd/fix/cases/fix_cpl_*).  Read, never re-derived."""
    out = {"released": os.path.exists(FLAGS["DONE_cfd.txt"]) and os.path.exists(PENDING_CFD),
           "fix_final_json": os.path.exists(FINAL_CFD_JSON)}
    if out["released"] and out["fix_final_json"]:
        j = load(FINAL_CFD_JSON)
        stamp = time.strftime("%Y-%m-%d %H:%M", time.gmtime(os.path.getmtime(FINAL_CFD_JSON)))
        head = {v.get("for_interior_case"): v for v in j.get("exterior", {}).values()}
        out["source"] = "analysis/cfd/fix/fix_final.json"
        out["review_section"] = "a dated review section at the end of fix_final.md wins over these values, if present"
        for name, case in j.get("cases", {}).items():
            rec = {}
            for k, (grp, key) in FINAL_KEYS.items():
                v = case.get(grp, {}).get(key)
                rec[k] = v.get("value") if isinstance(v, dict) else v
            rec["Q_Lps"] = case.get("operating_point", {}).get("Q_exhaust", {}).get("value")
            ext = head.get(name, {})
            rec["air_round_head_mean_C"] = ext.get("air_around_head_mean", {}).get("value")
            rec["label"] = case.get("label")
            rec["metrics_mtime_utc"] = stamp
            out[name] = rec
        return out
    out["source"] = "analysis/cfd/fix/cases/fix_cpl_*/metrics.json (fix_final.json not released)"
    base = os.path.join(CFD, "cases")
    for name in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        p = os.path.join(base, name, "metrics.json")
        if not name.startswith("fix_cpl_") or "_ext" in name or not os.path.exists(p):
            continue
        mt = load(p)
        rec = {k: mt.get(k) for k in CPL_KEYS}
        rec["Q_Lps"] = mt.get("params", {}).get("Q_Ls")
        rec["metrics_mtime_utc"] = time.strftime("%Y-%m-%d %H:%M", time.gmtime(os.path.getmtime(p)))
        out[name] = rec
    return out


def energy():
    """Energy per cook.  The typical cook is the 1-D model's (v2_fix.json).  The hard cook (filter at media x1.6; 8 min
    Medium + 4 min High + 5 min Low) is not in the D4 model: lead 12.5 item 9 allows the D3 figure scaled by the model's
    fan-power ratio, labelled as an estimate.  The ratio is time-weighted over the hard cook's three segments."""
    out = {}
    try:
        f = load(MODEL_JSON)
        d3 = load(D3_RESULTS)
    except Exception as exc:                       # either file missing: say so, do not guess
        return dict(error=str(exc))
    sp = {s["speed"]: s for s in f["speeds"]}
    p4 = {"Low": sp["Low"]["P_fan_W"], "Medium": sp["Medium"]["P_fan_W"], "High": sp["High"]["P_fan_W"]}
    m3 = d3["modes"]
    p3 = {"Low": m3["Low"]["P_el"], "Medium": m3["Medium 4.0"]["P_el"], "High": m3["High"]["P_el"]}
    minutes = {"Medium": 8.0, "High": 4.0, "Low": 5.0}
    ratio = sum(minutes[k] * p4[k] for k in minutes) / sum(minutes[k] * p3[k] for k in minutes)
    e3 = d3["energy"]["Medium 4.0"]
    visible = d3["energy"]["common"]["visible_Wh"]
    hard_wh = e3["hard_Wh"] * ratio
    tc = f["typical_cook"]
    out.update(fan_W_d4=p4, fan_W_d3=p3, hard_cook_minutes=minutes, fan_power_ratio=ratio, d3_hard_Wh=e3["hard_Wh"],
               d3_hard_cooks=e3["cooks_hard"], hard_Wh=hard_wh, hard_cooks_spec_window=visible / hard_wh,
               visible_Wh=visible, typical_Wh=tc["Wh_per_cook"], typical_cooks_spec_window=tc["cooks_spec_window"],
               typical_cooks_eol_spec_window=tc["cooks_spec_window_eol"], typical_cooks_80pct=tc["cooks"],
               continuous_medium_h_spec_window=sp["Medium"]["runtime_spec_window_h"],
               basis="hard cook = D3 hard cook (v3_spec_results.json, Medium 4.0) x time-weighted D4/D3 clean fan-power ratio "
                     "(v2_fix.json); estimate (lead 12.5 item 9)")
    return out


# ---------------------------------------------------------------- consistency checks
def checks(H, MS, INT):
    res = []

    def ok(name, got, want, tol):
        good = got is not None and want is not None and abs(got - want) <= tol
        res.append(dict(check=name, recomputed=_r(got, 3), cad=_r(want, 3), tol=tol, ok=bool(good)))

    for k, a in AREAS.items():
        if a.get("A") is not None and a.get("cad") is not None:
            ok(f"area {k} (cm2)", a["A"] / 100.0, a["cad"]["area_cm2"], max(0.06, 0.006 * a["cad"]["area_cm2"]))
    ok("inlet gap vertical (mm)", AREAS["inlet gap"]["h_vertical"], nums(AREAS["inlet gap"]["cad"]["section"])[1], 0.06)
    ok("inlet gap normal (mm)", AREAS["inlet gap"]["h_normal"], nums(AREAS["inlet gap"]["cad"]["section"])[2], 0.02)
    sl = nums(cad_check("slot heights inlet / posts / upstream of the lip / nozzle")["value"])
    ok("slot height r 42 (mm)", slot_h(42.0), sl[0], 0.02)
    ok("slot height r 58 (mm)", slot_h(58.0), sl[1], 0.02)
    ok("slot height r 74 (mm)", slot_h(74.0), sl[2], 0.02)
    fl = nums(cad_check("slot floor (cap cone)")["value"])
    ok("slot floor r 58 (z)", cap_top(58.0), fl[1], 0.02)
    ok("slot floor r 74 (z)", cap_top(74.0), fl[2], 0.02)
    st = nums(cad_check("step cone: top r")["value"])
    cone = AREAS["perforated cone"]
    ok("cone slant (mm)", cone["slant"], st[4], 0.02)
    ok("cone angle from horizontal (deg)", cone["angle_deg"], st[5], 0.6)
    ok("seam passage normal width, simple formula against CAD (mm)", AREAS["seam passage entry"]["w_normal_simple"],
       AREAS["seam passage entry"]["w_normal"], 0.05)
    gl = nums(cad_check("glass sphere R")["value"])
    ok("glass edge z top", H["glass_edge_top"], gl[1], 0.02)
    ok("glass edge z underside", H["glass_edge_under"], gl[2], 0.02)
    ok("height above the pan rim (mm)", H["above_rim"], nums(cad_check("height above the pan-rim plane")["value"])[0], 0.05)
    ok("lid OD (mm)", H["lid_od"], nums(cad_check("lid outside diameter")["value"])[0], 0.05)
    ok("dish underside below the glass top (mm)", H["depth_below_glass_top"],
       nums(cad_check("depth below the glass top")["value"])[0], 0.05)
    ok("seam bottom above the inlet (mm)", H["seam_bottom_above_inlet"], nums(cad_check("vertical distance outlet seam")["value"])[0], 0.05)
    for pan, rec in H["pans"].items():
        c = cad_check(f"{pan} seat r") if pan != "12.5 in" else cad_check("12.5 in seat r")
        v = nums(c["value"])
        ok(f"{pan}: food room under the dish (mm)", rec["food_room_under_dish"], v[1], 0.05)
        ok(f"{pan}: food room under the flange, inner (mm)", rec["food_room_under_flange_inner"], v[2], 0.05)
        ok(f"{pan}: food room under the flange, outer (mm)", rec["food_room_under_flange_outer"], abs(v[3]), 0.05)
        g = nums(cad_check(f"{pan} seat: glass underside")["value"])
        ok(f"{pan}: glass underside above the seat at r 74 (mm)", rec["glass_under_at_r74"], g[-2], 0.06)
        ok(f"{pan}: glass underside above the seat at r 100 (mm)", rec["glass_under_at_r100"], g[-1], 0.06)
    # final-pass details (lead 12.4 items 7, 10, 11; 12.6 item 7)
    ok("G10 land: frame outer r minus ledge inner r (mm)", P["frame_r"][1] - P["ledge_r_in"],
       nums(cad_check("G10 frame-to-ledge joint")["value"])[0], 0.01)
    ok("open mesh lower edge above the dish floor (mm)", P["mesh_open_above_dish"],
       nums(cad_check("open mesh lower edge above the dish floor")["value"])[0], 0.01)
    ok("nut posts clear of the cartridge cap (mm)", P["post_clear"],
       nums(cad_check("nut posts to the cartridge cap")["value"])[0], 0.01)
    ok("seam net of 4 x 1.2 mm struts, before the service strut (cm2; lead 12.2 item 9: 13.48)",
       AREAS["seam net of struts"]["A_without_service_strut"] / 100.0, 13.48, 0.06)
    ok("seam struts: number and the service strut's thickness", float(len(P["strut_angles"]) * 10 + P["service_strut_w"]),
       float(nums(cad_check("SEAM struts")["value"])[0] * 10 + nums(cad_check("SEAM struts")["value"])[4]), 0.01)
    ok("complete lid, sum of parts (g)", MS["total"], MS["cad_total"], 0.1)
    ok("complete lid, all-silicone rim (g)", MS["all_silicone"], MS["cad_all_silicone"], 0.1)
    ok("dome assembly (g)", MS["dome_assembly"], M["totals"]["dome_assembly_g"], 0.15)
    ok("dishwasher load (g)", MS["dishwasher_load"], M["totals"]["dishwasher_load_dome_plus_basket_g"], 0.15)
    ok("power puck (g)", MS["power_puck"], M["totals"]["power_puck_twist_off_g"], 0.15)
    res.append(dict(check="every CAD part mapped to a D4 part number", unassigned=MS["unassigned"], ok=not MS["unassigned"]))
    # CFD chosen case against CAD (lead 12.2 item 1, 2, 4)
    w = INT.get("fix_int_step50w", {})
    g = w.get("geometry_as_modelled", {})
    if g:
        ok("CFD cone top r against CAD", g["step_r"], P["step_r"][0], 0.01)
        ok("CFD cone bottom r against CAD", g["step_r"] - g["step_dr"], P["step_r"][1], 0.01)
        ok("CFD cone drop against CAD", g["step_dz"], P["flange_z_bot"] - P["dish_z_bot"], 0.01)
        ok("CFD nozzle gap against CAD", g["noz_gap"], P["nozzle_gap"], 0.01)
        ok("CFD nozzle lip r against CAD", g["lip_r"], P["nozzle_r"], 0.01)
        ok("CFD seat plane against CAD", g["seat_z"], P["seat1_z"], 0.01)
    # CAD's own checks must all pass (OPEN is a tracked item, not a failure)
    bad = [c["name"] for c in C["checks"] if not c["ok"] and not c.get("tracked")]
    tracked = [c["name"] for c in C["checks"] if c.get("tracked")]
    res.append(dict(check="all CAD V4 checks ok (tracked OPEN items allowed)", failing=bad, tracked_open=tracked, ok=not bad))
    return res


# ---------------------------------------------------------------- spec lint (D3 leftovers, tables, references, markers)
# Extended in D4 stage 2 (specB): the lint now covers every section, not only specA's.  History sections (Appendix A,
# Appendix C, Appendix D, the revision notes and the rejected alternatives of section 10) are reported but never fail;
# elsewhere a stale term fails unless the line names it as history (HISTORY).  Added: tables well formed, internal
# references (sections, issues, tests, requirements, seals) exist, and the pending markers match the register.
STALE = [
    (r"\br\s?64\b", "the step at r 64 (D3 / lead 10.2)"), (r"\br\s?60 to 74|r 64 to 74", "flange r 64/60 to 74"),
    (r"Ø120\b", "Ø120 dish (now Ø82)"), (r"Ø132\b", "Ø132 pleat field (now Ø138)"), (r"Ø140\b", "Ø140 frame (now Ø146)"),
    (r"10 to 20°|10 to 20 degrees|10-20 degrees", "seam aim 10 to 20 degrees (now 30)"),
    (r"(?<![\d.])4 mm (?:outlet )?seam|(?<![\d.])5 mm (?:exhaust )?reveal|(?<![\d.])5 mm seam|one 4 mm", "4 or 5 mm seam (now 4.55 mm on the face)"),
    (r"\b126 mm\b", "126 mm height (now 133)"), (r"0\.30 mm (?:sheet|304|stainless|basket|gauge)|basket[^|]{0,30}0\.30 mm", "0.30 mm basket sheet (now 0.35)"),
    (r"\b73 %|\b91 %|90\.6 %", "73 / 91 % recirculation quoted"),
    (r"boost (?:converter )?in the head|\bload switch\b", "boost in the head / load switch wording (now the battery-rail switch)"),
    (r"\[CAD v3\]", "[CAD v3] tag"), (r"\[CFD\]", "[CFD] tag (now [CFD fix] or [CFD old])"), (r"Lead section 10 came after", "the D3 notice"),
    (r"down-gap", "down-gap (no longer exists)"), (r"perforated band", "perforated band (now a perforated cone)"),
    (r"0\.099 m", "0.099 m2 media (now about 0.108 m2)"), (r"1,098 g", "1,098 g (now 1,094.7 g by CAD V4 final)"),
    # 12.3 rulings and the D4 cost
    (r"[Rr]oom to (?:the )?fan inlet", "'room to fan inlet' wording (lead 12.3 item 5)"),
    (r"18 to 20 mm|18-20 mm", "trim band 18 to 20 mm (now 5 mm, lead 12.3 item 6)"), (r"1,134 g", "1,134 g (now about 1,115 g)"),
    (r"R6 lip", "bellmouth R6 lip (now R5)"), (r"\b8 (?:leaning )?struts|\beight struts", "8 struts (now 4)"),
    (r"\$49\.2|\$49\.3|\$37\.9|\$33\.5|\$94k|\$94,000|\$4,623|\$1,014|\$2,949|9,575|\$2\.83|\$30\.42", "D3 cost (now the D4 cost)"),
    (r"pending D4 cost", "cost marker (the cost is at D4)"), (r"specA_register", "old register name (now specB_register.md)"),
    (r"1\.28 s per litre|1\.15 s per litre", "old fog-test pass number (now 8 s, lead 12.3 item 2)"),
    (r"(?:flushing|Flushing)[^|.;]{0,40}(?:≥|or more than|at least) ?(?:2|1\.8) L/s", "flushing as a pass/fail number (lead 12.3 item 1)"),
    # final pass (lead 12.4 to 12.6, electronics revision 4).  A third element is an 'allowed context': a line that
    # matches it uses the term correctly (for example the Rev A prototype keeps a thermostat on its guard) and is
    # listed for a hand review instead of failing.
    (r"\bdeck[- ]boards?\b", "deck board (now the fan board at the foot of the neck, lead 12.6 item 1)"),
    (r"(?<![\d.])3\.65(?! ?mm)", "Medium at 3.65 L/s (Medium is 4.0 L/s, one number, lead 12.4 item 1)",
     r"Clean plenum and the turn into the chimney"),   # 3.65 Pa in the 6.1 budget is a pressure, not the flow
    (r"170 °C (?:NC )?(?:bimetal )?thermostat|thermostat (?:on|clipped to) the (?:inlet )?guard|clipped to the guard",
     "a thermostat on the inlet guard as the production position (now the strip thermostat on the fan-board plate, lead 12.6 item 8)",
     r"Rev A|prototype|taller|TG\b|KSD"),
    (r"3\.2 mm[^|]{0,80}accepted|accepted if it is the[^|]{0,30}stock", "3.2 mm glass accepted if it is stock (not pre-approved, lead 12.4 item 14)"),
    (r"tilt the (?:far edge|lid)\b|tilt (?:the far edge|it) up", "tilt the lid to stir (lift it level or tip it away from the food, lead 12.4 item 9)",
     r"watch the smoke holes"),   # the A13 test tilts the lid 2 degrees on purpose
    (r"(?<![\d.])2(?:\.0)? L/s", "2 L/s as a flushing criterion (withdrawn, lead 12.3 item 1)", r"withdrawn|not a pass|not pass/fail|is not met"),
    (r"two-shot|second shot", "a two-shot seam finish (one shot in the body colour, lead 12.3 item 11)", r"no second shot|no two-shot"),
    (r"rolled edge over a moulded bead", "trim band on a rolled edge (now inlaid with covered edges, lead 12.4 item 13)"),
    (r"burrs? (?:to the )?outside", "burrs to the outside (holes from the food side inward, lead 12.4 item 8)"),
    (r"\b1,079\b|\b1,069 g", "1,079 g (CAD V4 final now 1,094.7 g, lead 12.6 item 9)"),
    (r"48 to 49 °C|48-49 °C", "head 48 to 49 °C at Medium (now about 50 to 51 °C, lead 12.6 item 4)"),
    (r"≤ 99 Pa|99 Pa at", "R2 at 99 Pa (restated: 125 Pa clean, 174 Pa filter due, lead 12.4 item 3)"),
    (r"≥ 3 h\b|(?<![\d.])3 h continuous", "R16 at 3 h (restated: 2.3 h on the 70 % window, lead 12.5 item 1)"),
    (r"pending D4 model|pending D4 cost", "a retired pending marker"),
    (r"K03 bacon", "the 'K03 bacon + steak protocol' (does not exist: the build plan's F3 protocol)"),
    (r"build_and_test_plan\.md` 4\.20|plan 4\.20", "build plan 4.20 (now S3 in 4.5, and 4.9)"),
    (r"3\.0 V cell", "E1 'High at a 3.0 V cell' (each speed at its lowest allowed voltage, lead 12.5 item 7)"),
    (r"28\.7 cm²|28\.68", "mesh face 28.7 cm2 (the open mesh is 26.0 cm2 above the solid band, CAD)", r"before the|whole sleeve|1-D model|model's"),
    (r"13\.48 cm²", "seam 13.48 cm2 net (13.43 cm2 with the service strut, CAD)", r"1-D model|model|before it|before the service strut|without the service strut|with the service strut"),
    (r"r 72\.6", "ledge ring from r 72.6 (now r 71.0: G10 land 2.0, lead 12.4 item 11)"),
    (r"one speed (?:faster|higher)", "cell step-up 'one speed faster' (now Low to Medium only, lead 12.6 item 5)", r"exhaust"),
    (r"\$52\.79|\$40\.88|\$36\.34|\$74\.16|\$55\.94|12,500|8,475|\$5,168|\$660\b|\$1,269|\$2\.95 / \$2\.09|\$3\.82",
     "first-D4 cost figures (now the final reconcile, lead 12.7)", r"first D4"),
    (r"r 25 to 37", "bright ring under the head r 25 to 37 (now r 25 to 35, lead 12.7 item 5)"),
]
HISTORY = re.compile(r"lints this specification|for the record|failed|the D3 shape|D3 band|D3 issue|\| D3 |was 100|was about|was a |\(was |superseded|withdrawn|no longer|"
                     r"against .{0,40}in D3|D3: |in lead 8\.4|CAD v3\)|\(CAD v3|lead 10\.2\)|replaces|Closed|closed|not D4|outboard|"
                     r"D3's|D3 budget|D3 value|D3 basis|D3 estimate|on the D3|D3 sizing|D3 gave|D3 used")
SPEC_A_HEADINGS = [r"^# PanHalo", r"^## 0\.", r"^## 1\.", r"^## 2\.", r"^## 3\.", r"^### 4\.1", r"^### 4\.2",
                   r"^## 9\.", r"^## Issues found in the spec"]
SPEC_B_HEADINGS = [r"^### 4\.3", r"^### 4\.4", r"^## 5\.", r"^## 6\.", r"^## 7\.", r"^## 8\.", r"^## 11\.",
                   r"^## Appendix B"]
HISTORY_HEADINGS = [r"^## 10\.", r"^## Appendix A", r"^## Appendix C", r"^## Appendix D", r"^## Revision notes"]
REGISTER = os.path.join(ROOT, "docs", "_d4_pending", "specB_register.md")
MARK = "[pending review]"                                   # the only marker allowed after the final pass
RETIRED_MARKS = ("[pending D4 model]", "[pending D4 cost]")


def _owner_map(lines):
    """Owner of each line: specA, specB, history (reported only) or None."""
    owner, head, out = None, "", []
    for ln in lines:
        if ln.startswith("#"):
            if any(re.match(h, ln) for h in SPEC_A_HEADINGS):
                owner, head = "specA", ln
            elif any(re.match(h, ln) for h in SPEC_B_HEADINGS):
                owner, head = "specB", ln
            elif any(re.match(h, ln) for h in HISTORY_HEADINGS):
                owner, head = "history", ln
            elif ln.startswith("## "):
                owner, head = None, ln
            else:
                head = ln if owner else head
        out.append((owner, head))
    return out


def lint_spec(path):
    if not os.path.exists(path):
        return dict(error="spec not found", path=path)
    with open(path, "r", encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    hits = {"specA": [], "specA_history": [], "specB": [], "specB_history": [], "history": []}
    for i, (ln, (owner, head)) in enumerate(zip(lines, _owner_map(lines)), 1):
        if owner is None:
            continue
        for entry in STALE:
            pat, why = entry[0], entry[1]
            allow = entry[2] if len(entry) > 2 else None
            if re.search(pat, ln):
                rec = dict(line=i, heading=head.strip("# ")[:60], term=why, text=ln.strip()[:140])
                if owner == "history":
                    hits["history"].append(rec)
                elif HISTORY.search(ln) or (allow and re.search(allow, ln)):
                    hits[owner + "_history"].append(rec)   # named as history or in an allowed context; reviewed by hand
                else:
                    hits[owner].append(rec)
    return hits


def _cells(row):
    """Split a markdown table row into cells; '\\|' is a literal bar inside a cell."""
    body = row.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", body)]


def check_tables(path):
    """Every table: a header, a separator row with the same number of cells, every row the same width, and a
    'How to read' line (or an explicit caption) just above it (D4 brief section 6)."""
    with open(path, "r", encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    bad, n, fence = [], 0, False
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            fence = not fence
        if fence or not ln.startswith("|"):
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        block = lines[i:j]
        n += 1
        w = len(_cells(block[0]))
        if len(block) < 2 or not re.match(r"^\|(\s*:?-{3,}:?\s*\|)+\s*$", block[1]):
            bad.append(dict(line=i + 1, problem="no separator row under the header"))
        elif len(_cells(block[1])) != w:
            bad.append(dict(line=i + 2, problem=f"separator has {len(_cells(block[1]))} cells, header {w}"))
        for k, row in enumerate(block[2:], i + 3):
            if len(_cells(row)) != w:
                bad.append(dict(line=k, problem=f"row has {len(_cells(row))} cells, header {w}"))
        above = [x for x in lines[max(0, i - 4):i] if x.strip()]
        if not any(re.search(r"[Hh]ow to read|\*\(table|How to read this", x) for x in above):
            bad.append(dict(line=i + 1, problem="no 'How to read' line above the table"))
        i = j
    return dict(tables=n, problems=bad)


def check_refs(path):
    """Internal references that must resolve: spec sections (after 'section', 'sections', 'see', or as a bare
    parenthetical), Issues, test IDs, requirement IDs and seal IDs.  References into other documents
    (lead, the decision record, electronics.md, the build plan, the BOM) are skipped."""
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    lines = text.split("\n")
    owners = _owner_map(lines)
    heads = set()
    for ln in lines:
        m = re.match(r"^#{2,4} (\d+(?:\.\d+)*)[. ]", ln)
        if m:
            heads.add(m.group(1).rstrip("."))
    issues = set(int(x) for x in re.findall(r"^\| (\d{1,2}) \|", text[text.index("## Issues found in the spec"):], re.M))
    t93 = text[text.index("### 9.2"):text.index("### 9.4")]
    tests = set(re.findall(r"^\| \*{0,2}((?:A|F|S|E|U|G)\d{1,2}|CFD-\d)\b", t93, re.M))
    reqs = set(re.findall(r"^\| (R\d{1,2}) \|", text, re.M))
    t74 = text[text.index("### 7.4"):text.index("### 7.5")]
    seals = set(re.findall(r"\bG\d{1,2}\b", t74)) | {"G6"}
    other = re.compile(r"(?:lead|record|decision|electronics\.md`?|build_and_test_plan\.md`?|BOM_and_cost\.md`?|plan|§|K\d\d|P0\d|"
                       r"R0\d|item|items|D[123] |spec D1|Art\.|ISO|IEC|version|firmware|rev |revision)[^()|;]{0,12}$")
    bad, seen = [], 0
    for i, (ln, (owner, head)) in enumerate(zip(lines, owners), 1):
        if owner in (None, "history"):
            continue
        # sections: 'section(s) X', 'see X', or a parenthetical made of references only
        for m in re.finditer(r"(?:\bsections? |\bsee |\bin )(\d{1,2}(?:\.\d){0,2})\b(?!\.\d| ?(?:°|mm|Pa|L/s|%|cm|g\b|W\b|s\b|h\b|K\b|item|to \d))", ln):
            pre = ln[max(0, m.start() - 40):m.start()]
            if other.search(pre) or "`docs/" in pre[-30:]:
                continue
            seen += 1
            if m.group(1) not in heads:
                bad.append(dict(line=i, kind="section", ref=m.group(1), text=ln[max(0, m.start() - 50):m.end() + 20]))
        for m in re.finditer(r"\(([^()]*)\)", ln):
            inner = m.group(1)
            parts = [p.strip() for p in re.split(r"[;,]| and ", inner)]
            if not parts or not all(re.fullmatch(r"\d{1,2}(?:\.\d){1,2}|\d{1,2}(?:\.\d){1,2} \([a-z]\)|Issues? \d+(?: to \d+)?|"
                                                r"(?:A|F|S|E|U)\d{1,2}|CFD-\d|R\d{1,2}|G\d{1,2}|est\.", p) for p in parts):
                continue
            pre = ln[max(0, m.start() - 25):m.start()]
            if other.search(pre) or re.search(r"\d\**\s*$", pre):     # '4.0 (8.5)': a value in other units, not a reference
                continue
            for p in parts:
                if re.fullmatch(r"\d{1,2}(?:\.\d){1,2}", p):
                    seen += 1
                    if p not in heads:
                        bad.append(dict(line=i, kind="section", ref=p, text=ln[max(0, m.start() - 50):m.end() + 5]))
        for m in re.finditer(r"\bIssues? (\d{1,2}(?:(?:, | and | to )\d{1,2})*)", ln):
            pre = ln[max(0, m.start() - 30):m.start()]
            if re.search(r"electronics\.md`?\s*$|spec Issue|D2 issues|BOM", pre):
                continue
            nums = [int(x) for x in re.findall(r"\d{1,2}", m.group(1))]
            if " to " in m.group(1) and len(nums) == 2:
                nums = list(range(nums[0], nums[1] + 1))
            for x in nums:
                seen += 1
                if x not in issues:
                    bad.append(dict(line=i, kind="issue", ref=x, text=ln[max(0, m.start() - 40):m.end() + 10]))
        for m in re.finditer(r"(?<![\w/-])((?:A|F|S|U)\d{1,2}|E\d|CFD-\d)\b(?![./\d-])", ln):
            pre = ln[max(0, m.start() - 25):m.start()]
            if re.search(r"electronics\.md`?[^|;]{0,6}$|K08[^|;]{0,10}$|IPX|stage", pre) or m.group(1) in ("A4", "E2") and "paper" in ln:
                continue
            seen += 1
            if m.group(1) not in tests:
                bad.append(dict(line=i, kind="test", ref=m.group(1), text=ln[max(0, m.start() - 40):m.end() + 10]))
        for m in re.finditer(r"(?<![\w.])(R[1-9]\d?)\b(?![.\d])", ln):
            seen += 1
            if m.group(1) not in reqs:
                bad.append(dict(line=i, kind="requirement", ref=m.group(1), text=ln[max(0, m.start() - 40):m.end() + 10]))
        for m in re.finditer(r"(?<![\w-])(G\d{1,2})\b(?!-)", ln):
            if m.group(1) == "G1" and re.search(r"test G1|\(G1\)|G1 \|", ln):
                continue
            seen += 1
            if m.group(1) not in seals and m.group(1) not in tests:
                bad.append(dict(line=i, kind="seal", ref=m.group(1), text=ln[max(0, m.start() - 40):m.end() + 10]))
    return dict(references_checked=seen, problems=bad, sections=sorted(heads))


def check_register(path, reg=REGISTER):
    """While a source is unreleased: every value marker in the spec has one register row whose search key is found
    right before a marker, and the numbers agree.  Definitions (bold) and mentions in backticks are not value markers.
    Once all three flag files are present (every source released, the document closed): no "[pending" string may be
    left anywhere in the spec, history sections included, and the register may list no marker row."""
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    released = all(os.path.exists(p) for p in FLAGS.values())
    pending_anywhere = [text.count("\n", 0, m.start()) + 1 for m in re.finditer(r"\[pending", text)]
    def value_markers(mark):
        pos = [m.start() for m in re.finditer(re.escape(mark), text)]
        return pos, [p for p in pos if not (text[p - 1:p] == "`" or text[p - 2:p] == "**")]

    pos, values = value_markers(MARK)
    retired = {m: len(value_markers(m)[1]) for m in RETIRED_MARKS}
    res = dict(markers_in_spec=len(values), definitions_or_mentions=len(pos) - len(values),
               retired_value_markers=retired, cost_markers=retired["[pending D4 cost]"])
    if not os.path.exists(reg):
        res.update(error="register not found", ok=False)
        return res
    with open(reg, "r", encoding="utf-8") as fh:
        rows = [r for r in fh.read().split("\n") if re.match(r"^\| \d+ \|", r)]
    keys, missing = [], []
    for r in rows:
        c = _cells(r)
        key = c[4].strip("`").replace("\\|", "|") if len(c) > 4 else ""
        keys.append(key)
        if not key or (key + " " + MARK) not in text:
            missing.append(dict(row=c[0], key=key))
    # every value marker covered by some key
    uncovered = []
    for p in values:
        before = text[:p].rstrip(" ")
        if not any(before.endswith(k) for k in keys if k):
            uncovered.append(text[max(0, p - 80):p].replace("\n", " "))
    res.update(register_rows=len(rows), keys_not_found=missing, markers_not_in_register=uncovered,
               all_sources_released=released, pending_strings_anywhere=len(pending_anywhere),
               pending_string_lines=pending_anywhere[:50])
    if released:
        res["ok"] = (not pending_anywhere and not rows)
    else:
        res["ok"] = (len(rows) == len(values) and not missing and not uncovered and not any(retired.values()))
    return res


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail on a CAD mismatch, a D3 leftover outside the history sections, "
                    "a malformed table, an unresolved internal reference or a marker/register mismatch")
    ap.add_argument("--spec", default=SPEC)
    args = ap.parse_args()

    H = heights()
    MS = mass()
    MED = media()
    INT = interior()
    EXT = exterior()
    CPL = coupled()
    EN = energy()
    CH = checks(H, MS, INT)

    R = {"_note": "Generated by analysis/spec_v2/v4_spec_sizing.py for docs/V2_design_spec.md revision D4 (final pass). "
                  "Geometry, areas and masses: CAD V4 as built (lead 12.2 item 10), now with the fan board, plate, shield, "
                  "tail, magnets, service strut, wider ledge and mesh band. Air speeds: flow / area on the room-air basis "
                  "(25 C) at 3.0 / 4.0 / 6.0 L/s (Medium is one number, lead 12.4 item 1). Airflow results are copied from "
                  "the CFD fix study and the coupled final report fix_final.json (simulation, not measurement; its "
                  "independent review had not reported when the spec was closed, and a dated review section at the end "
                  "of fix_final.md wins if present). Fan pressure, speed, "
                  "power, noise, runtime and life come from the 1-D model (analysis/model/results/v2_fix.md) and are not "
                  "computed here; the hard-cook energy is the D3 value scaled by the model's fan-power ratio (lead 12.5 "
                  "item 9, estimate).",
         "sources": {}}
    for p in (os.path.join(CAD, "params_used.json"), os.path.join(CAD, "checks.json"), os.path.join(CAD, "mass_table.json"),
              os.path.join(CFD, "exterior_results.json"), MODEL_JSON):
        R["sources"][os.path.relpath(p, ROOT)] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(os.path.getmtime(p)))
    R["pending_inputs"] = {os.path.relpath(p, ROOT): os.path.exists(p) for p in (PENDING_MODEL, PENDING_CFD, FINAL_CFD_JSON,
                                                                                  INTERIOR_REPORT)}
    R["flags"] = {k: os.path.exists(v) for k, v in FLAGS.items()}

    print("=== glass (R 172 outer, 3.0 mm) ===")
    glass_r = (46, 50, 56, 61.5, 66, 74, 76, 80, 100, 118, 120, 128, 140)
    R["glass"] = {str(r): dict(top=_r(glass_top(r)), under=_r(glass_under(r)), slope_deg=_r(glass_slope_deg(r), 1)) for r in glass_r}
    for r in glass_r:
        print(f"  r {r:6.1f}: top {glass_top(r):7.2f}  underside {glass_under(r):7.2f}  slope {glass_slope_deg(r):5.1f} deg")

    print("\n=== slot (fresh air under the glass) ===")
    R["slot"] = {str(r): dict(roof=_r(slot_roof(r)), floor=_r(cap_top(r)), gap=_r(slot_h(r))) for r in (42, 44.75, 50, 56, 58, 65.7, 70, 74)}
    for r in (42, 44.75, 50, 56, 58, 65.7, 70, 74):
        print(f"  r {r:6.2f}: roof {slot_roof(r):7.2f}  floor {cap_top(r):7.2f}  gap {slot_h(r):5.2f}")
    print(f"  nozzle: lip r {P['nozzle_r']}, gap {P['nozzle_gap']} mm set by {P['nozzle_rib_n']} ribs x {P['nozzle_rib_w']} mm")

    print("\n=== areas and mean air speeds (room-air basis; m/s, media cm/s) ===")
    hdr = "  " + "section".ljust(42) + "  CAD cm2  own cm2" + "".join(f"{q:>8}" for q in FLOWS)
    R["paths"] = {}
    for path, keys in (("fresh_air", FRESH), ("fume", FUME)):
        print(f"  -- {path} --")
        print(hdr)
        R["paths"][path] = []
        for k in keys:
            a = AREAS[k]
            A = area_cm2(k)
            own = a["A"] / 100.0 if a.get("A") is not None else None
            if k == "pleat media":
                v = [q * 1e-3 / (A * 1e-4) * 100.0 for q in FLOWS]           # cm/s
            else:
                v = [q * 1e-3 / (A * 1e-4) for q in FLOWS]                    # m/s
            row = dict(section=k, cad_label=a["cad"]["section"] if a.get("cad") else None, area_cm2=_r(A),
                       own_cm2=_r(own), speeds={str(q): _r(x) for q, x in zip(FLOWS, v)},
                       unit="cm/s" if k == "pleat media" else "m/s")
            for extra in ("h", "h_vertical", "h_normal", "h_at_r74", "r", "w_normal", "holes", "rows", "gross", "slant",
                          "angle_deg", "open_frac_of_cone", "field_open_frac", "band_along_cone", "used_by_rows",
                          "needed_for_next_row", "ofa", "open_frac", "face", "b2", "struts"):
                if extra in a:
                    row[extra] = _r(a[extra] / 100.0 if extra in ("gross", "face") else a[extra], 3)
            R["paths"][path].append(row)
            print("  " + k.ljust(42) + f"  {A:7.2f}  " + (f"{own:7.2f}" if own is not None else "    -  ")
                  + "".join(f"{x:8.2f}" for x in v))
    nf = min(R["paths"]["fresh_air"], key=lambda x: x["area_cm2"])
    nu = min([x for x in R["paths"]["fume"] if x["section"] not in ("pleat media",)], key=lambda x: x["area_cm2"])
    R["narrowest"] = dict(fresh_air=nf["section"], fresh_air_cm2=nf["area_cm2"], fume=nu["section"], fume_cm2=nu["area_cm2"])
    print(f"  narrowest: fresh air {nf['section']} {nf['area_cm2']} cm2; fume {nu['section']} {nu['area_cm2']} cm2")
    print(f"  fresh-air path carries about {SEEP_LPS} L/s less than the fan (rim seepage, CFD assumption): "
          f"{SEEP_LPS / 4.0 * 100:.1f} % slower at Medium; not applied above")
    R["media"] = MED
    if "net_m2" in MED:
        R["media"]["face_velocity_cm_s_active"] = {str(q): _r(q * 1e-3 / MED["net_m2"] * 100, 2) for q in FLOWS}
        R["media"]["face_velocity_cm_s_before_potting"] = {str(q): _r(q * 1e-3 / MED["before_potting_m2"] * 100, 2) for q in FLOWS}
        print(f"  media: {MED['before_potting_m2']:.4f} m2 before potting (CAD), {MED['net_m2']:.4f} m2 active "
              f"(range {MED['net_range_m2'][0]:.3f} to {MED['net_range_m2'][1]:.3f}; 1-D model); {MED['pleats']:.1f} pleats; "
              f"sharp-fold formula {MED['sharp_fold_m2']:.4f} m2")

    print("\n=== heights, food room and pan fit (mm) ===")
    R["heights"] = {k: (_r(v) if isinstance(v, float) else v) for k, v in H.items() if k != "pans"}
    R["pans"] = {k: {kk: _r(vv) for kk, vv in v.items()} for k, v in H["pans"].items()}
    print(f"  head top +{H['head_top']}, head underside +{H['head_underside']}, neck {H['neck']}, drum z {H['drum']}, "
          f"seam on the face z {H['seam_face']} aimed {H['seam_deg']} deg, cap band above it {H['cap_band_above_seam']:.1f}")
    print(f"  lid top above every pan rim {H['above_rim']:.1f}; lid OD {H['lid_od']:.0f}; ratio {H['ratio']:.3f}; "
          f"overall (rim underside to head top, CAD) {H['overall_cad']}")
    for pan, rec in H["pans"].items():
        print(f"  {pan:7s}: seat r {rec['seat_r']} (dia {rec['seat_dia']:.0f}; nominal {rec['nominal_dia_mm']:.1f}), seat plane z "
              f"{rec['seat_plane_z']}; food room under the dish {rec['food_room_under_dish']:.1f}, under the flange "
              f"{rec['food_room_under_flange_inner']:.1f} to {rec['food_room_under_flange_outer']:.1f}; glass underside "
              f"{rec['glass_under_at_r74']:.1f} at r 74, {rec['glass_under_at_r100']:.1f} at r 100")
    head = {}
    for frag in ("finger clearance under the head", "radial undercut", "18650 pack (19.3 x 67)", "bare 18650",
                 "side drawer", "pack lifts out", "pack top to the button", "cell pack to PCB", "clearance impeller / guard",
                 "clearance guard / cart_honeycomb", "clearance impeller / puck_deck", "wheel tip to strut circle",
                 "no line of sight", "nozzle ribs", "lowest cartridge point", "DRAIN lowest", "DRAIN highest",
                 "DRAIN flange top", "no annular down-gap", "cartridge + basket withdraw", "puck lifts off",
                 "SEAM lower lip", "SEAM struts", "make-up path rounds", "step open area against",
                 "G10 frame-to-ledge joint", "nut posts to the cartridge cap", "open mesh lower edge", "Hall element",
                 "NTC bead centre", "service strut 289", "plate dia 40", "fan board r 1.5", "running gap plate underside",
                 "main flex conductor length", "chimney wall left beside each magnet", "thermostat 20 x",
                 "basket hem", "snap: cartridge pulled up", "snap: same"):
        c = cad_check(frag)
        head[frag] = dict(value=c["value"], unit=c["unit"], requirement=c["requirement"], ok=c["ok"])
    R["cad_checks_quoted"] = head

    print("\n=== mass by D4 part number (g, CAD V4) ===")
    R["mass"] = dict(parts=[dict(no=x["no"], part=x["part"], cad_parts=x["cad_parts"], mass_g=_r(x["mass_g"], 2)) for x in MS["rows"]],
                     groups={k: _r(v, 1) for k, v in MS["groups"].items()},
                     total=_r(MS["total"], 1), cad_total=MS["cad_total"], all_silicone=_r(MS["all_silicone"], 1),
                     dome_assembly=_r(MS["dome_assembly"], 1), dishwasher_load=_r(MS["dishwasher_load"], 1),
                     power_puck=_r(MS["power_puck"], 1), cartridge=_r(MS["cartridge"], 1),
                     cartridge_parts={k: _r(v, 2) for k, v in MS["cartridge_parts"].items()},
                     glass_3p2_add=_r(MS["glass_3p2_add"], 1), glass_3p2_trim=_r(MS["glass_3p2_trim"], 1),
                     glass_3p2_all_silicone=_r(MS["glass_3p2_all_silicone"], 1),
                     glass_3p2_as_built_est=[_r(x, 0) for x in MS["glass_3p2_as_built"]],
                     glass_3p2_as_built_lead_12_4_item_14_on_the_earlier_cad=list(MS["glass_3p2_as_built_ruling"]),
                     gasket_1p5_2p0_add=[_r(x, 1) for x in MS["gasket_add"]],
                     with_2mm_gaskets=_r(MS["with_2mm_gaskets"], 1),
                     as_built_expected_lead_12_6_item_9=list(MS["as_built_expected"]),
                     fan_electronics_set_g=_r(MS["fan_set_g"], 2),
                     fan_electronics_set_parts={k: _r(v, 2) for k, v in MS["fan_set_parts"].items()},
                     by_group={g: [[n, _r(m, 2)] for n, m in v] for g, v in MS["by_group"].items()},
                     weight_N=_r(MS["weight_N"], 2), target=MS["target"], limit=MS["limit"])
    for x in MS["rows"]:
        print(f"  {x['no']:>3}  {x['part'][:90]:90s} {x['mass_g']:7.1f}")
    print(f"  complete lid {MS['total']:.1f} (CAD {MS['cad_total']}); all-silicone {MS['all_silicone']:.1f}; dome assembly "
          f"{MS['dome_assembly']:.1f}; dishwasher load {MS['dishwasher_load']:.1f}; power puck {MS['power_puck']:.1f}; "
          f"3.2 mm glass +{MS['glass_3p2_add']:.1f} -> {MS['glass_3p2_trim']:.1f} (as built {MS['glass_3p2_as_built'][0]:.0f} to "
          f"{MS['glass_3p2_as_built'][1]:.0f} est., over the 1,120 g limit; lead 12.4 item 14); gaskets 1.5/2.0 mm +{MS['gasket_add'][0]:.1f}/"
          f"+{MS['gasket_add'][1]:.1f} -> {MS['with_2mm_gaskets']:.1f}; expected as built {MS['as_built_expected'][0]:.0f} to "
          f"{MS['as_built_expected'][1]:.0f} (lead 12.6 item 9); fan-electronics set {MS['fan_set_g']:.1f}; "
          f"weight {MS['weight_N']:.2f} N")
    print("  groups:", {k: round(v, 1) for k, v in MS["groups"].items()})

    print("\n=== energy per cook (1-D model; hard cook scaled from D3, lead 12.5 item 9, estimate) ===")
    R["energy"] = {k: (_r(v, 3) if isinstance(v, float) else v) for k, v in EN.items()}
    if "error" in EN:
        print("  ", EN["error"])
    else:
        print(f"  typical cook {EN['typical_Wh']:.3f} Wh -> {EN['typical_cooks_spec_window']:.2f} cooks on the 70 % window "
              f"({EN['typical_cooks_eol_spec_window']:.2f} end of life); continuous Medium {EN['continuous_medium_h_spec_window']:.2f} h")
        print(f"  hard cook: D3 {EN['d3_hard_Wh']:.3f} Wh x fan-power ratio {EN['fan_power_ratio']:.3f} = {EN['hard_Wh']:.3f} Wh -> "
              f"{EN['hard_cooks_spec_window']:.2f} cooks on {EN['visible_Wh']} Wh")

    print("\n=== coupled runs with the warm make-up air (fix_final.json once released with DONE_cfd.txt; else the case metrics) ===")
    R["coupled_cfd"] = {k: ({kk: (_r(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()} if isinstance(v, dict) else v)
                        for k, v in CPL.items()}
    print(f"  released: {CPL['released']}; fix_final.json present: {CPL['fix_final_json']}; source: {CPL.get('source')}")
    for k, v in CPL.items():
        if not isinstance(v, dict):
            continue
        print(f"  {k} ({v['metrics_mtime_utc']}): Q {v['Q_Lps']}, make-up {v['T_makeup_C']}, dew point {v['dewpoint_dome_mean_C']}, "
              f"flushing {v['Q_effective_dome_Ls']}, glass {v['T_glass_areaavg_C']}/{v['T_glass_max_C']} (outer {v['T_glass_outer_max_C']}), "
              f"cartridge inlet {v['T_cart_inlet_massavg_C']}, exhaust {v['T_exhaust_massavg_C']}, dome {v['p_dome_volavg_Pa']} Pa")

    print("\n=== airflow results read from the fix study (simulation; interior runs breathe 25 C make-up air) ===")
    R["interior_cfd"] = {k: ({kk: (_r(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()}) for k, v in INT.items()}
    for k, v in INT.items():
        if "status" in v:
            print(f"  {k}: {v['status']}")
            continue
        print(f"  {k} ({v['label']}): short-circuit {v['short_circuit_pct']:.1f} %, flushing {v['Q_effective_dome_Ls']:.2f} L/s, "
              f"air change {v['air_change_time_effective_s']:.1f} s, dew point {v['dewpoint_dome_mean_C']:.1f} C, fume at the glass "
              f"{v['s_glass_areaavg']:.3f}, jet to r {v['walljet_attached_to_r_mm']:.0f}, glass {v['T_glass_areaavg_C']:.0f}/"
              f"{v['T_glass_max_C']:.0f} C, exhaust {v['T_exhaust_massavg_C']:.1f} C, dome {v['p_dome_volavg_Pa']:.1f} Pa "
              f"(least {v['p_least_negative_glass_or_rim_Pa']:.1f}), cone {v['dp_band_Pa']:.1f} Pa, room to chimney foot "
              f"{v['dp_room_to_core_Pa']:.1f} Pa, to the top of the carbon {v['dp_room_to_outlet_static_Pa']:.1f} Pa")
    R["interior_report"] = interior_report()
    print("  interior report:", {k: v for k, v in R["interior_report"].items() if k in ("winner", "criteria_met",
          "criteria_met_as_written", "fine_mesh_washed_glass", "low_washed_glass", "flushing_uncertainty_Ls", "warm_makeup_estimate_medium")})
    R["exterior_cfd"] = EXT
    for spd in ("low", "medium", "high"):
        x = EXT[spd]
        print(f"  exterior {spd}: drawn back {x['drawn_back_pct']:.1f} %, make-up {x['makeup_mean_C']:.1f} C (max {x['makeup_max_C']:.1f}), "
              f"air round the head {x['air_round_head_mean_C']:.1f} C (max {x['air_round_head_max_C']:.1f})")
    w = INT.get("fix_int_step50w", {})
    if "geometry_as_modelled" in w:
        g = w["geometry_as_modelled"]
        R["as_modelled_vs_as_built"] = dict(
            nozzle_area_cm2=[_r(g["slot_exit_area_cm2"]), area_cm2("air-wash nozzle")],
            cone_open_cm2=[_r(g["cone_gross_cm2"] * g["cone_open_fraction"]), area_cm2("perforated cone")],
            flange_slope_mm=[0.0, P["flange_slope"]],
            note="CFD: nozzle without ribs, cone as a uniform 40 % porous layer, flange flat; CAD: 12 ribs, R1.5 T2.0 holes "
                 "in the middle of the cone, flange falls 1 mm outward (lead 12.2; no new runs for these differences)")
        print("  as modelled / as built:", R["as_modelled_vs_as_built"])

    R["not_computed_here"] = ["fan static pressure", "fan speed", "electrical power", "noise", "runtime", "cooks per charge",
                              "cartridge life", "exhaust, cartridge-inlet, glass, basket, drum and fan-board temperatures "
                              "at each speed (design values)", "hot volume flow at the fan", "cell and head temperatures "
                              "(docs/electronics.md revision 4, B7)"]
    R["checks"] = CH
    nbad = sum(1 for c in CH if not c["ok"])
    print(f"\n=== consistency with CAD V4: {len(CH) - nbad} ok, {nbad} not ok ===")
    for c in CH:
        if not c["ok"]:
            print("  NOT OK:", c)

    lint = lint_spec(args.spec)
    R["spec_lint"] = lint
    if "error" not in lint:
        print(f"\n=== D3 leftovers in the spec: specA sections {len(lint['specA'])}, specB sections {len(lint['specB'])} hits "
              f"({len(lint['specA_history']) + len(lint['specB_history'])} more named as history in the text; "
              f"{len(lint['history'])} in the history sections, not counted) ===")
        for k in ("specA", "specB"):
            for h in lint[k]:
                print(f"  {k} line {h['line']} [{h['heading']}] {h['term']}: {h['text']}")
        for k in ("specA_history", "specB_history"):
            for h in lint[k]:
                print(f"  (named as history) line {h['line']} [{h['heading']}] {h['term']}: {h['text'][:110]}")
        tab = check_tables(args.spec)
        R["spec_tables"] = tab
        print(f"\n=== tables: {tab['tables']} checked, {len(tab['problems'])} problems ===")
        for p in tab["problems"]:
            print("  line", p["line"], p["problem"])
        refs = check_refs(args.spec)
        R["spec_refs"] = {k: v for k, v in refs.items() if k != "sections"}
        print(f"\n=== internal references: {refs['references_checked']} checked, {len(refs['problems'])} unresolved ===")
        for p in refs["problems"]:
            print(f"  line {p['line']} {p['kind']} {p['ref']}: ...{p['text']}...")
        reg = check_register(args.spec)
        R["spec_register"] = reg
        print(f"\n=== pending markers: {reg['markers_in_spec']} [pending review] value markers in the spec "
              f"({reg['definitions_or_mentions']} definitions or mentions), {reg.get('register_rows', 0)} register rows, "
              f"retired markers left {reg['retired_value_markers']}; all sources released: "
              f"{reg.get('all_sources_released')}, '[pending' strings anywhere: {reg.get('pending_strings_anywhere')}: "
              f"{'ok' if reg['ok'] else 'MISMATCH'} ===")
        for k in ("keys_not_found", "markers_not_in_register"):
            for x in reg.get(k, []):
                print(f"  {k}: {x}")
        if reg.get("all_sources_released") and reg.get("pending_string_lines"):
            print(f"  '[pending' left on spec lines {reg['pending_string_lines']}")
    with open(os.path.join(HERE, "v4_spec_results.json"), "w", encoding="utf-8") as fh:
        json.dump(R, fh, indent=1)
    print("\nwrote", os.path.join(HERE, "v4_spec_results.json"))
    for p, there in R["pending_inputs"].items():
        print(f"  {p}: {'PRESENT: read it and use its values' if there else 'not yet'}")
    for p, there in R["flags"].items():
        print(f"  flag {p}: {'present (source released)' if there else 'absent (values from that source carry [pending review])'}")
    if args.check:
        fail = (nbad > 0 or "error" in lint or len(lint["specA"]) > 0 or len(lint["specB"]) > 0
                or len(R["spec_tables"]["problems"]) > 0 or len(R["spec_refs"]["problems"]) > 0 or not R["spec_register"]["ok"])
        print("CHECK:", "FAIL" if fail else "PASS")
        sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
