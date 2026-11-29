#!/usr/bin/env python3
"""Studio renders of the PanHalo V4 CAD model (Blender Cycles CPU via render_scene.py).

    python3 make_renders_v4.py [--cad out_v4] [--renders renders] [--shots hero,side,...] [--draft]
                               [--spp N] [--res-scale 1.0] [--prefix v4_] [--threads 3]

Shots (file = <prefix><shot>.png):
  hero            1600x1200  3/4 from about 30 deg, lid on a 12 in cast-iron pan, tall roast, steel-trimmed rim
  hero_siliconerim 1600x1200 same shot, all-silicone rim (trim rendered in the rim silicone)
  side            1400x1050  near-eye-level side elevation (4 deg)
  top             1400x1050  straight down: button + three-segment halo
  low             1400x1050  low angle through the glass: basket, slot exit, check-skirt
  section         1600x1200  orthographic half section, parts coloured by air path (+ arrows / legend overlay)
  exploded        1400x1750  vertical exploded view
  groups          1600x900   the three things the user handles
  vs_v1           1600x900   V2 module vs the founder's V1 module, same scale
  clearance       1600x900   half section on the 10 in seat with a tall roast + dimension lines
  pan_sizes       1600x900   side elevations on 10 / 11 / 12 / 12.5 in pans

Scene coordinates are metres, studio floor z = 0.  az 0 = camera on the -y side looking along +y.
Overlays (text, arrows, dimension lines) are drawn with PIL after rendering from the known camera.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
V1_DIR = os.path.join(HERE, "v1_stl")      # the founder's V1 module meshes (copied into the project)

# parts seen only through the reveal / inlet: dark, so the gaps read as clean shadow lines
EXTERIOR = {n: "interior_dark" for n in ("impeller", "motor", "struts", "felt_lower", "felt_upper", "guard", "g3_seal", "reveal_liners")}
EXTERIOR.update({n: "matte_shadow" for n in ("hub", "gasket_top", "puck_hooks")})     # foot gap, flange and frit read as one shadow
EXTERIOR.update({n: "interior_dark" for n in ("cell_pack", "pcb")})     # inside the head: never seen through the halo gaps
THRU_GLASS = dict(EXTERIOR, basket="steel_basket_glass")     # lid on the pan: the basket is only seen through the glass
ROLE_MAT = {"fresh_air": "sec_fresh", "fume": "sec_fume", "filter": "sec_filter", "fan": "sec_fan", "electronics": "sec_elec",
            "body": "sec_body", "context": "sec_pan"}
SECTION_SPECIAL = {"glass": "glass_cut", "frit_hole": "frit", "frit_edge": "frit", "rim": "sec_rim", "rim_trim": "sec_steel",
                   "cart_honeycomb": "sec_carbon", "food": "sec_food", "halo_on": "sec_light", "halo_off": "sec_light",
                   "cell_pack": "sec_elec", "plate": "sec_steel", "shield_film": "sec_steel", "lowe_film": "sec_steel", "magnets": "sec_steel",
                   "neck_shield": "sec_body", "mesh_band": "sec_steel"}
LEGEND = [("sec_fresh", (40, 92, 186), "Fresh-air path"),
          ("sec_fume", (189, 62, 33), "Fume path (basket, guard, outlet)"),
          ("sec_filter", (214, 192, 128), "Filter disc and cartridge"),
          ("sec_carbon", (40, 40, 40), "Carbon"),
          ("sec_fan", (110, 76, 160), "Fan"),
          ("sec_elec", (40, 130, 70), "Battery and electronics"),
          ("sec_body", (110, 106, 102), "Puck body")]


def load(cad):
    info = json.load(open(os.path.join(cad, "render_parts.json")))
    return info, info["parts"]


def entry(p, mat=None, section=False, offset=None, scale_xy=None):
    stl = p["stl_section"] if section else p["stl"]
    if stl is None:
        return None
    e = dict(name=p["name"], stl=stl, material=mat or p["material"])
    if section:
        e["cut_face"] = True
    if offset:
        e["offset"] = list(offset)
    if scale_xy:
        e["scale_xy"] = scale_xy
    return e


# ------------------------------------------------------------------------------------------ projection
def _norm(v):
    L = math.sqrt(sum(c * c for c in v))
    return [c / L for c in v]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def cam_from_orbit(target, az, el, dist):
    a, e = math.radians(az), math.radians(el)
    return [target[0] + dist * math.sin(a) * math.cos(e), target[1] - dist * math.cos(a) * math.cos(e), target[2] + dist * math.sin(e)]


def project(shot, res, p):
    """Scene point (m) -> pixel for a render_scene shot (perspective or ortho; sensor 36 mm, horizontal fit)."""
    W, H = res
    t = shot["target"]
    c = shot["cam"] if "cam" in shot else cam_from_orbit(t, shot["orbit"]["az"], shot["orbit"]["el"], shot["orbit"]["dist"])
    f = _norm([t[i] - c[i] for i in range(3)])
    r = _norm(_cross(f, [0, 0, 1]))
    u = _cross(r, f)
    d = [p[i] - c[i] for i in range(3)]
    x, y, z = sum(d[i] * r[i] for i in range(3)), sum(d[i] * u[i] for i in range(3)), sum(d[i] * f[i] for i in range(3))
    big = max(W, H)
    if shot.get("ortho_scale"):
        s = big / shot["ortho_scale"]
        return (W / 2 + x * s + shot.get("shift_x", 0) * big, H / 2 - y * s - shot.get("shift_y", 0) * big)
    k = shot.get("lens", 50) / 36.0 * big
    return (W / 2 + k * x / z + shot.get("shift_x", 0) * big, H / 2 - k * y / z - shot.get("shift_y", 0) * big)


# ------------------------------------------------------------------------------------------ scenes
def build(info, parts, renders, prefix, spp_hero, spp, rs, threads=3):
    zf = info["z_floor"]
    m = lambda z: (z - zf) / 1000.0                                          # noqa: E731
    lid = [p for p in parts if p["group"] != "context"]
    by = {p["name"]: p for p in parts}
    out = lambda n: os.path.join(renders, prefix + n + ".png")              # noqa: E731
    R = lambda w, h: [int(w * rs), int(h * rs)]                             # noqa: E731
    common = dict(scale=0.001, view_transform="Standard", look="None", exposure=0.0, bevel_mm=0.25, threads=threads)
    S = {}
    # ---- A: assembled lid on the 12 in pan
    base = [entry(p, THRU_GLASS.get(p["name"])) for p in parts if p["name"] != "food"]      # V4 hero: no food (10.6)
    soft = [  # V4 (10.6): very large, heavily feathered sources + a bright world -> soft gradients in the glass, no dark wedges
        dict(name="top", loc=(0.10, 0.40, 2.20), target=(0, 0, 0.05), size=(4.2, 3.8), strength=1.9, feather=0.62),
        dict(name="key", loc=(1.60, -1.30, 1.30), target=(0, 0, 0.08), size=(3.2, 2.6), strength=3.6, feather=0.62),
        dict(name="rim", loc=(-1.60, 1.60, 1.00), target=(0, 0, 0.08), size=(2.0, 2.8), strength=3.6, feather=0.60),
        dict(name="fill", loc=(-1.90, -1.20, 0.80), target=(0, 0, 0.08), size=(3.2, 2.4), strength=2.0, feather=0.62),
        dict(name="kick", loc=(0.30, -2.00, 0.30), target=(0, 0, 0.08), size=(3.4, 1.4), strength=1.2, feather=0.62)]
    soft_studio = dict(lights=soft, world=0.58, world_color=[1.0, 0.985, 0.96])
    S["main"] = dict(common, scene_offset_mm=[0, 0, -zf], parts=base, samples=spp, studio=soft_studio, shots=[
        dict(name="hero", out=out("hero"), lens=80, target=[0.040, 0.0, m(-36)], orbit=dict(az=-31, el=30, dist=1.18),
             resolution=R(1600, 1200), samples=spp_hero),
        dict(name="side", out=out("side"), lens=135, target=[0.0, 0.0, m(-30)], orbit=dict(az=0, el=7.0, dist=1.62),
             resolution=R(1400, 1050), hide=["pan_handle"]),
    ])
    top_lights = [  # no source straight above (its reflection would fill the dome); low, wide, feathered sources all round
        dict(name="k1", loc=(1.6, -1.2, 1.0), target=(0, 0, 0.1), size=(2.4, 1.6), strength=5.0, feather=0.5),
        dict(name="k2", loc=(-1.6, -1.0, 0.9), target=(0, 0, 0.1), size=(2.4, 1.6), strength=3.2, feather=0.5),
        dict(name="k3", loc=(0.2, 1.9, 0.9), target=(0, 0, 0.1), size=(3.0, 1.4), strength=3.0, feather=0.5)]
    S["top"] = dict(common, scene_offset_mm=[0, 0, -zf], parts=base, samples=spp, exposure=0.15,
                    studio=dict(lights=top_lights, world=0.75, world_color=[1.0, 0.99, 0.97]), shots=[
        dict(name="top", out=out("top"), lens=85, target=[0.0, 0.0, m(-20)], cam=[0.0, -0.0005, m(-20) + 1.03],
             resolution=R(1400, 1050), rig_az=0)])
    sil = [entry(p, "silicone_warmgrey" if p["name"] == "rim_trim" else THRU_GLASS.get(p["name"])) for p in parts if p["name"] != "food"]
    S["silicone"] = dict(common, scene_offset_mm=[0, 0, -zf], parts=sil, samples=spp_hero, studio=soft_studio, shots=[
        dict(name="hero_siliconerim", out=out("hero_siliconerim"), lens=80, target=[0.040, 0.0, m(-36)],
             orbit=dict(az=-31, el=30, dist=1.18), resolution=R(1600, 1200))])
    # ---- B: low angle, lid floating
    lift = 300.0
    off_u = -info["z_rim_low"] + lift
    zu = lambda z: (z + off_u) / 1000.0                                      # noqa: E731
    low_lights = [
        dict(name="top", loc=(0.10, 0.35, 2.10), target=(0, 0, 0.35), size=(3.0, 2.6), strength=2.4, feather=0.50),
        dict(name="key", loc=(1.25, -1.05, 1.35), target=(0, 0, 0.35), size=(2.0, 1.6), strength=5.5, feather=0.50),
        dict(name="rim", loc=(-1.35, 1.45, 0.90), target=(0, 0, 0.35), size=(1.0, 2.0), strength=6.0, feather=0.45),
        dict(name="low", loc=(0.35, -1.10, 0.06), target=(0, 0, 0.32), size=(2.2, 1.0), strength=2.6, feather=0.60),
        dict(name="low_side", loc=(-1.20, -0.30, 0.10), target=(0, 0, 0.32), size=(1.6, 0.9), strength=2.6, feather=0.50),
        # a wide strip under the lid: its reflection runs across the basket dish and cone as a soft brushed-steel highlight
        dict(name="under", loc=(0.25, 0.50, 0.10), target=(0, 0, 0.33), size=(1.6, 0.35), strength=2.2, feather=0.65)]
    S["low"] = dict(common, scene_offset_mm=[0, 0, off_u], parts=[entry(p, EXTERIOR.get(p["name"])) for p in lid],
                    studio=dict(lights=low_lights), samples=spp, shots=[
        dict(name="low", out=out("low"), lens=62, target=[0.0, 0.0, zu(-26)], orbit=dict(az=-24, el=-24, dist=0.76),
             resolution=R(1400, 1050))])
    # ---- C: section (orthographic), parts coloured by role
    sec = []
    for p in parts:
        if p["group"] == "context":
            continue
        mat = SECTION_SPECIAL.get(p["name"], ROLE_MAT.get(p["role"], p["material"]))
        e = entry(p, mat, section=True)
        if e:
            sec.append(e)
    sec_lights = [
        dict(name="front", loc=(0.0, -2.0, 0.3), target=(0, 0, 0.12), size=(3.0, 2.0), strength=3.6, feather=0.5),
        dict(name="top", loc=(0.1, 0.2, 1.9), target=(0, 0, 0.05), size=(3.0, 2.6), strength=2.2, feather=0.5),
        dict(name="key", loc=(1.1, -1.35, 1.1), target=(0, 0, 0.10), size=(2.0, 1.6), strength=3.0, feather=0.5)]
    sec_shot = dict(name="section", out=out("section"), target=[0.0, 0.0, m(-28)], cam=[0.0, -3.0, m(-28)],
                    ortho_scale=0.372, resolution=R(1600, 1200), rig_az=0)
    S["section"] = dict(common, scene_offset_mm=[0, 0, -zf], parts=sec, samples=spp, studio=dict(lights=sec_lights, backdrop=[0.86, 0.86, 0.85], floor=False, world=0.45),
                        shots=[sec_shot])
    # ---- D: exploded (portrait), no pan
    k = 1.0
    zs = []
    for p in lid:
        zs += [p["bbox"][0][2] + p["explode"][2] * k, p["bbox"][1][2] + p["explode"][2] * k]
    lo, hi = min(zs), max(zs)
    off = -lo + 40.0
    mid = (0.5 * (lo + hi) + off) / 1000.0
    ex = []
    for p in lid:
        e = p["explode"]
        sc = 1.0 + e[3] * k if len(e) > 3 else None
        ex.append(entry(p, offset=[c * k for c in e[:3]], scale_xy=sc))
    S["exploded"] = dict(common, scene_offset_mm=[0, 0, off], parts=ex, samples=spp, shots=[
        dict(name="exploded", out=out("exploded"), lens=85, target=[0.0, 0.0, mid], orbit=dict(az=-27, el=12, dist=1.42), rig_az=-27,
             resolution=R(1400, 1750))])
    # ---- E: the three things the user handles
    grp = []
    puck = [p for p in parts if p["group"] in ("puck", "head")]
    cart = [p for p in parts if p["group"] == "cartridge"]
    dome = [p for p in parts if p["group"] in ("dome", "basket")]
    zp = -min(p["bbox"][0][2] for p in puck)
    zc = -min(p["bbox"][0][2] for p in cart)
    zd = -min(p["bbox"][0][2] for p in dome)
    X = dict(puck=-250.0, cart=-70.0, dome=180.0)
    for p in puck:
        grp.append(entry(p, EXTERIOR.get(p["name"]), offset=[X["puck"], 0, zp]))
    for p in cart:
        grp.append(entry(p, offset=[X["cart"], 0, zc]))
    for p in dome:
        grp.append(entry(p, offset=[X["dome"], 40.0, zd]))
    S["groups"] = dict(common, scene_offset_mm=[0, 0, 0], parts=grp, samples=spp, shots=[
        dict(name="groups", out=out("groups"), lens=60, target=[-0.030, 0.02, 0.040], orbit=dict(az=-12, el=30, dist=1.17),
             resolution=R(1600, 900))])
    labels_groups = [((X["puck"] / 1000, -0.095, 0.0), "Power puck: twist off, wipe clean"),
                     ((X["cart"] / 1000, -0.105, 0.0), "Cartridge: replace"),
                     ((X["dome"] / 1000, 0.04 - 0.19, 0.0), "Lid + basket: dishwasher")]
    # ---- F: V2 module vs V1 module
    mod = [p for p in parts if p["group"] in ("puck", "head", "cartridge", "basket") or p["name"] in ("hub", "nut", "gasket_top", "gasket_bottom")]
    zm = -min(p["bbox"][0][2] for p in mod)
    vv = [entry(p, EXTERIOR.get(p["name"]), offset=[-95.0, 0, zm]) for p in mod]
    v1 = []
    for f in sorted(os.listdir(V1_DIR)):
        if f.endswith(".stl"):
            v1.append(dict(name="v1_" + f[3:-4], stl=os.path.join(V1_DIR, f), material="v1_grey", offset=[0, 0, 0],
                           rotation_deg=[0, 0, 90]))
    # V1 STL: z -16 .. 95.8, arm along -y; rotate 90 deg about z (arm -> +x) and place to the right
    for e in v1:
        e["offset"] = [110.0, 0.0, 16.0]
    S["vs_v1"] = dict(common, scene_offset_mm=[0, 0, 0], parts=vv + v1, samples=spp, shots=[
        dict(name="vs_v1", out=out("vs_v1"), lens=70, target=[0.048, 0.0, 0.050], orbit=dict(az=-8, el=12, dist=0.98),
             resolution=R(1600, 900))])
    # ---- G: clearance (half section, 10 in seat, tall roast)
    p10 = info["pans"][0]
    zf10 = p10["bottom_z"]
    clr = []
    for p in parts:
        if p["group"] == "context":
            continue
        mat = SECTION_SPECIAL.get(p["name"], ROLE_MAT.get(p["role"], p["material"]))
        e = entry(p, mat, section=True)
        if e:
            clr.append(e)
    clr.append(dict(name="pan10", stl=p10["stl_section"], material="sec_pan", cut_face=True))
    clr.append(dict(name="food_c", stl=info["food_clearance"]["stl_section"], material="sec_food", cut_face=True))
    mc = lambda z: (z - zf10) / 1000.0                                       # noqa: E731
    clr_shot = dict(name="clearance", out=out("clearance"), target=[0.0, 0.0, mc(-38)], cam=[0.0, -3.0, mc(-38)],
                    ortho_scale=0.74, resolution=R(1600, 900), rig_az=0)
    S["clearance"] = dict(common, scene_offset_mm=[0, 0, -zf10], parts=clr, samples=spp,
                          studio=dict(lights=sec_lights, backdrop=[0.86, 0.86, 0.85], floor=False, world=0.45), shots=[clr_shot])
    # ---- H: pan sizes (side elevations, 2 x 2 so the lids fill the frame)
    ps = []
    pos = [(-186.0, 238.0), (186.0, 238.0), (-186.0, 0.0), (186.0, 0.0)]
    for i, pn in enumerate(info["pans"]):
        dz = -pn["bottom_z"] + pos[i][1]
        for p in lid:
            e = entry(p, THRU_GLASS.get(p["name"]), offset=[pos[i][0], 0, dz])
            e["name"] = "%s_%d" % (p["name"], i)
            ps.append(e)
        ps.append(dict(name="pan_%d" % i, stl=pn["stl"], material="pan_iron_soft", offset=[pos[i][0], 0, dz]))
    xs = [q[0] for q in pos]
    ps_shot = dict(name="pan_sizes", out=out("pan_sizes"), target=[0.0, 0.0, 0.202], cam=[0.0, -4.0, 0.202 + 4.0 * math.tan(math.radians(3))],
                   ortho_scale=0.86, resolution=R(1600, 900))
    S["pan_sizes"] = dict(common, scene_offset_mm=[0, 0, 0], parts=ps, samples=spp, studio=dict(floor=False, world=0.6), shots=[ps_shot])
    meta_pos = pos
    meta = dict(m=m, mc=mc, zf=zf, zf10=zf10, p10=p10, labels_groups=labels_groups, xs=xs, sec_shot=sec_shot, clr_shot=clr_shot,
                ps_shot=ps_shot, zu=zu, ps_pos=meta_pos)
    return S, meta


# ------------------------------------------------------------------------------------------ overlays
def _font(size, bold=False):
    from PIL import ImageFont
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
              "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if bold else "Regular")):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def _arrow(d, pts, col, w, head=14):
    d.line(pts, fill=col, width=w, joint="curve")
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    h = [(x1, y1), (x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)),
         (x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45))]
    d.polygon(h, fill=col)


def _label(d, xy, text, font, col=(30, 30, 30), anchor="la", bg=None):
    if bg:
        bb = d.textbbox(xy, text, font=font, anchor=anchor)
        d.rectangle((bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4), fill=bg)
    d.text(xy, text, fill=col, font=font, anchor=anchor)


def overlay_section(path, shot, meta, sp, res):
    from PIL import Image, ImageDraw
    im = Image.open(path).convert("RGB")
    W, H = im.size
    k = W / res[0]
    d = ImageDraw.Draw(im, "RGBA")
    m = meta["m"]
    P = lambda x, z: tuple(c * k for c in project(shot, res, (x / 1000.0, 0.0, m(z))))   # noqa: E731
    fs, fb = _font(int(22 * k)), _font(int(24 * k), True)
    blue, red = (30, 90, 200, 235), (200, 55, 25, 235)
    fa = [P(x, z) for x, z in sp["flow_paths"]["fresh_air"]]
    fu = [P(x, z) for x, z in sp["flow_paths"]["fume"]]
    _arrow(d, fa, blue, int(5 * k), int(18 * k))
    _arrow(d, fu, red, int(5 * k), int(18 * k))
    lv = sp["levels"]
    # callouts: (anchor r, z) -> (label r, z) in mm, right half
    blue, red, ink = (25, 70, 170), (170, 45, 20), (45, 45, 45)
    cone = lv.get("step_cone") or [[50.0, -36.0], [41.0, -43.0]]
    cm = (-0.5 * (cone[0][0] + cone[1][0]), 0.5 * (cone[0][1] + cone[1][1]))      # left half, middle of the perforated cone
    callouts = [((61.8, -2.0), (82, 38), "fresh air in", blue),
                ((61.8, 21.0), (82, 58), "clean air out, aimed up", red),
                ((86.0, -21.6), (108, 12), "air curtain along the glass", blue),
                ((10.0, 48.0), (40, 84), "battery", ink),
                (cm, (-70, -58), "smoke enters here (perforated cone)", red),
                ((-22.0, -42.8), (-44, -92), "drip dish", ink),
                ((-56.0, -26.0), (-104, -8), "filter", (110, 95, 40)),
                ((-34.0, 19.0), (-80, 40), "fan", (90, 60, 140))]
    if any(q["name"] == "fanboard" for q in sp["parts"]):
        callouts.append(((-9.0, 27.6), (-98, 27), "fan electronics", (40, 120, 60)))
    for (ra, za), (rl, zl), txt, col in callouts:
        a, b = P(ra, za), P(rl, zl)
        d.line((a, b), fill=col + (255,), width=int(2 * k))
        d.ellipse((a[0] - 4 * k, a[1] - 4 * k, a[0] + 4 * k, a[1] + 4 * k), fill=col + (255,))
        _label(d, (b[0] + (8 if rl > 0 else -8) * k, b[1]), txt, fs, col, "lm" if rl > 0 else "rm", (255, 255, 255, 215))
    # three key dimensions (seat plane = pan rim, glass top at the hole z 0, head top)
    dk = (20, 20, 20, 255)
    zr, zg, zt = lv["seat_planes"]["12in"], 0.0, lv["head"][1]
    zd = lv["dish_underside"]

    def dim(x, za, zb):
        a_, b_ = P(x, za), P(x, zb)
        d.line((a_, b_), fill=dk, width=int(2 * k))
        for q in (a_, b_):
            d.line((q[0] - 9 * k, q[1], q[0] + 9 * k, q[1]), fill=dk, width=int(2 * k))
    d.line((P(-186, zr), P(186, zr)), fill=(40, 40, 40, 150), width=int(1.5 * k))
    q = P(184, zr)
    _label(d, (q[0], q[1] + 12 * k), "pan rim", fs, (40, 40, 40), "rt", (255, 255, 255, 215))
    d.line((P(-152, zg), P(-46, zg)), fill=(40, 40, 40, 110), width=int(1 * k))
    d.line((P(-178, zt), P(-36, zt)), fill=(40, 40, 40, 110), width=int(1 * k))
    dim(22.0, zd, zr)
    q = P(30.0, 0.5 * (zd + zr))
    _label(d, q, "%.0f mm food room under the dish" % (zd - zr), fs, (20, 20, 20), "lm", (255, 255, 255, 215))
    dim(-176.0, zr, zt)
    q = P(-184.0, zt + 20.0)
    _label(d, q, "%.0f mm above the pan rim" % (zt - zr), fs, (20, 20, 20), "lm", (255, 255, 255, 215))
    dim(-150.0, zg, zt)
    q = P(-146.0, zt + 7.5)
    _label(d, q, "%.0f mm above the glass" % (zt - zg), fs, (20, 20, 20), "lm", (255, 255, 255, 215))
    # legend
    x0, y0 = 28 * k, 26 * k
    sheet_strokes(d, sp, P, k, res, shot)
    y = H - (len(LEGEND) * 30 + 20) * k
    for _, col, txt in LEGEND:
        d.rectangle((x0, y, x0 + 26 * k, y + 20 * k), fill=col + (255,), outline=(60, 60, 60, 255))
        _label(d, (x0 + 38 * k, y + 10 * k), txt, fs, (30, 30, 30), "lm")
        y += 30 * k
    im.save(path)


SHEET_PARTS = ("basket", "mesh_sleeve", "mesh_band", "rim_trim", "guard", "shield_film", "lowe_film")
SHEET_COL = (70, 96, 128, 255)          # sheet steel: blue-grey, clearly different from the plastics


def sheet_strokes(d, sp, P, k, res, shot):
    """Draw thin sheet-metal parts (< 1 mm) with a stroke of at least 1 mm at drawing scale (both halves)."""
    W = res[0]
    px_mm = W / (shot["ortho_scale"] * 1000.0) * k
    wpx = max(2, int(round(1.0 * px_mm)))
    for prt in sp["parts"]:
        if prt["name"] not in SHEET_PARTS:
            continue
        for loop in prt["outlines_rz"]:
            for sg in (1, -1):
                pts = [P(sg * r, z) for r, z in loop]
                d.line(pts + [pts[0]], fill=SHEET_COL, width=wpx, joint="curve")


def overlay_clearance(path, shot, meta, info, res):
    from PIL import Image, ImageDraw
    im = Image.open(path).convert("RGB")
    W, H = im.size
    k = W / res[0]
    d = ImageDraw.Draw(im, "RGBA")
    mc = meta["mc"]
    P = lambda x, z: tuple(c * k for c in project(shot, res, (x / 1000.0, 0.0, mc(z))))   # noqa: E731
    fs, fb = _font(int(22 * k)), _font(int(24 * k), True)
    col = (20, 20, 20, 255)
    p10 = meta["p10"]
    zt, zr, zfl = info["tray_z"], p10["rim_z"], p10["floor_z"]
    ztop = p10["food_top_z"]

    def dim(x, za, zb, txt, side=1):
        a, b = P(x, za), P(x, zb)
        d.line((a, b), fill=col, width=int(2 * k))
        for q in (a, b):
            d.line((q[0] - 9 * k, q[1], q[0] + 9 * k, q[1]), fill=col, width=int(2 * k))
        _label(d, (a[0] + side * 14 * k, 0.5 * (a[1] + b[1])), txt, fs, (20, 20, 20), "lm" if side > 0 else "rm", (255, 255, 255, 215))

    # all text in the margins (the lid is r 166): drip dish on the left, flange on the right, lid height far left
    zfg = info["flange_z"]
    xl, xr = -190.0, 190.0
    ztop_lid = info["z_top"]
    for z, c in ((zr, (40, 40, 40, 170)), (zt, (189, 62, 33, 190)), (zfg, (189, 62, 33, 150))):
        d.line((P(xl - 6, z), P(xr + 6, z)), fill=c, width=int(1.5 * k))
    d.line((P(-346, zr), P(xl - 6, zr)), fill=(40, 40, 40, 170), width=int(1.5 * k))
    d.line((P(-346, ztop_lid), P(-40, ztop_lid)), fill=(40, 40, 40, 120), width=int(1 * k))
    q = P(xl - 14, zr)
    _label(d, (q[0], q[1] + 14 * k), "pan-rim plane", fs, (40, 40, 40), "rt", (255, 255, 255, 220))
    dim(xl, zt, zr, "%.0f mm under the drip dish" % (zt - zr), side=-1)
    dim(xr, zfg, zr, "%.0f mm under the basket flange" % (zfg - zr), side=1)
    a_, b_ = P(-340, zr), P(-340, ztop_lid)
    d.line((a_, b_), fill=col, width=int(2 * k))
    for q_ in (a_, b_):
        d.line((q_[0] - 9 * k, q_[1], q_[0] + 9 * k, q_[1]), fill=col, width=int(2 * k))
    ql = P(-340, 30.0)
    _label(d, (ql[0] + 14 * k, ql[1]), "%.0f mm lid height above the pan rim" % (ztop_lid - zr), fs, (20, 20, 20), "lm", (255, 255, 255, 215))
    sheet_strokes(d, meta["sp"], P, k, res, shot)
    im.save(path)


def overlay_text(path, items, shot, res, title=None, top=False):
    from PIL import Image, ImageDraw
    im = Image.open(path).convert("RGB")
    k = im.size[0] / res[0]
    d = ImageDraw.Draw(im, "RGBA")
    fs, fb = _font(int(24 * k)), _font(int(26 * k), True)
    for p3, t in items:
        x, y = project(shot, res, p3)
        _label(d, (x * k, y * k), t, fs, (35, 35, 35), "mt" if top else "mb", (255, 255, 255, 170))
    if title:
        _label(d, (28 * k, 24 * k), title, fb, (25, 25, 25))
    im.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cad", default=os.path.join(HERE, "out_v4"))
    ap.add_argument("--renders", default=os.path.join(HERE, "renders"))
    ap.add_argument("--prefix", default="v4_")
    ap.add_argument("--threads", type=int, default=3, help="Blender threads (drafts: 2, the machine is shared)")
    ap.add_argument("--shots", default="hero,hero_siliconerim,side,top,low,section,exploded,groups,vs_v1,clearance,pan_sizes")
    ap.add_argument("--spp", type=int, default=64)
    ap.add_argument("--spp-hero", type=int, default=128)
    ap.add_argument("--res-scale", type=float, default=1.0)
    ap.add_argument("--draft", action="store_true", help="half resolution, 24 spp, 2 threads, prefix v4_draft_")
    a = ap.parse_args()
    if a.draft:
        a.res_scale, a.spp, a.spp_hero, a.prefix, a.threads = 0.5, 24, 24, a.prefix + "draft_", min(a.threads, 2)
    info, parts = load(a.cad)
    sp = json.load(open(os.path.join(a.cad, "section_profiles.json")))
    os.makedirs(a.renders, exist_ok=True)
    scene_dir = os.path.join(a.cad, "scenes")
    os.makedirs(scene_dir, exist_ok=True)
    want = set(a.shots.split(","))
    S, meta = build(info, parts, a.renders, a.prefix, a.spp_hero, a.spp, a.res_scale, a.threads)
    t0 = time.time()
    for name, sc in S.items():
        sc["shots"] = [s for s in sc["shots"] if s["name"] in want]
        if not sc["shots"]:
            continue
        sc["parts"] = [p for p in sc["parts"] if p]
        sc.setdefault("studio", {})["transparent_softboxes"] = True     # V4: no dark softbox panels in glass reflections
        path = os.path.join(scene_dir, "%s%s.json" % (a.prefix, name))
        json.dump(sc, open(path, "w"), indent=1)
        r = subprocess.run([sys.executable, os.path.join(HERE, "render_scene.py"), path], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            if line.startswith(("rendered", "all shots")):
                print(line, flush=True)
        if r.returncode != 0:
            print(r.stdout[-1500:])
            print(r.stderr[-3000:])
            raise SystemExit("render failed for scene %s" % name)
        for s in sc["shots"]:
            res = s["resolution"]
            full = [int(round(res[0] / a.res_scale)), int(round(res[1] / a.res_scale))]
            shot_full = dict(s, resolution=full)
            if s["name"] == "section":
                overlay_section(s["out"], shot_full, meta, sp, full)
            elif s["name"] == "clearance":
                meta["sp"] = sp
                overlay_clearance(s["out"], shot_full, meta, info, full)
            elif s["name"] == "groups":
                overlay_text(s["out"], meta["labels_groups"], shot_full, full)
            elif s["name"] == "vs_v1":
                overlay_text(s["out"], [((-0.095, 0, 0.115), "V2"), ((0.110, 0, 0.115), "V1")], shot_full, full)
            elif s["name"] == "pan_sizes":
                its = [((meta["ps_pos"][i][0] / 1000.0, 0, (meta["ps_pos"][i][1] - 6.0) / 1000.0), t) for i, t in
                       enumerate(("10 in (25.4 cm)", "11 in (27.9 cm)", "12 in (30.5 cm)", "12.5 in (31.8 cm)"))]
                overlay_text(s["out"], its, shot_full, full, top=True)
    print("renders finished in %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
