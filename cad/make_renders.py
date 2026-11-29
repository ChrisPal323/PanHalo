#!/usr/bin/env python3
"""Studio renders of the PanHalo V2 CAD model.

    python3 make_renders.py [--cad out_v2] [--renders renders] [--prefix v2b_] [--tag _grip]
                            [--shots hero,side,low,top,section,exploded,section_detail,under] [--draft]
                            [--width 1000 --spp 48] [--mat rim=steel_brushed]

Reads <cad>/render_parts.json (written by panhalo_v2.py), writes one scene JSON per shot group into
<cad>/scenes/ and runs render_scene.py (Blender as a Python module, Cycles CPU, 3 threads) on each.
Scene coordinates are metres with the studio floor at z = 0; camera "orbit" = azimuth / elevation /
distance around "target" (az 0 = camera on the -y side looking along +y, +x to the right).

--draft renders 800 px wide at 40 samples (about 20-40 s per shot) for look-development.
"""
import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

# Materials used only in particular scenes (name -> material override)
SECTION_MATERIALS = {"glass": "glass_cut"}
# exterior beauty shots: everything seen only through the vent slots is dark, so the slots read as shadow gaps
EXTERIOR_MATERIALS = {n: "interior_dark" for n in ("impeller", "fan_deck", "top_plate", "struts", "motor", "vent_lip_lower", "vent_lip_upper")}


def load(cad):
    info = json.load(open(os.path.join(cad, "render_parts.json")))
    return info, info["parts"]


USER_MATERIALS = {}      # --mat name=material overrides from the command line (applied last, to every scene)


def part_entry(p, section=False, explode=0.0, overrides=None):
    stl = p["stl_section"] if section else p["stl"]
    if stl is None:
        return None
    mat = (overrides or {}).get(p["name"], p["material"])
    mat = USER_MATERIALS.get(p["name"], mat)
    e = dict(name=p["name"], stl=stl, material=mat)
    if section:
        e["cut_face"] = True
    if explode:
        e["offset"] = [c * explode for c in p["explode"]]
    return e


def build_scenes(info, parts, renders, prefix, draft, width=None, spp=None, tag="", explode_k=0.62):
    zf = info["z_floor"]                    # model z of the underside of the pan (mm) -> studio floor
    lid = [p for p in parts if p["group"] != "context"]
    out = lambda n: os.path.join(renders, prefix + n + tag + ".png")    # noqa: E731
    m = lambda z_mm: (z_mm - zf) / 1000.0                               # noqa: E731  model z (mm) -> scene z (m)
    w = width or (800 if draft else 1600)
    res = [w, w * 3 // 4]
    spp = spp or (40 if draft else 112)
    common = dict(scale=0.001, samples=spp, resolution=res, view_transform="Standard", look="None",
                  exposure=0.0, bevel_mm=0.25, threads=3)
    z_top = info["z_top"]
    scenes = {}

    # ---- A: assembled lid on the 12 in pan (hero 3/4 from ~30 deg, true side elevation, cook's-eye close-up)
    scenes["main"] = dict(common, scene_offset_mm=[0, 0, -zf],
                          parts=[part_entry(p, overrides=EXTERIOR_MATERIALS) for p in parts],
                          shots=[
        dict(name="hero", out=out("hero"), lens=80, target=[0.045, 0.0, m(-28)], orbit=dict(az=-31, el=30, dist=1.16)),
        dict(name="side", out=out("side"), lens=135, target=[0.0, 0.0, m(-12)], orbit=dict(az=0, el=4.0, dist=2.05),
             hide=["pan_handle"]),
        dict(name="top", out=out("top"), lens=85, target=[0.0, 0.0, m(30)], orbit=dict(az=-28, el=50, dist=0.56)),
    ])

    # ---- B: exploded view (no pan), landscape, framed on the exploded stack
    k = explode_k
    zs = [p["bbox"][0][2] + p["explode"][2] * k for p in lid] + [p["bbox"][1][2] + p["explode"][2] * k for p in lid]
    lo, hi = min(zs), max(zs)
    lift = 30.0
    off = -lo + lift
    mid = (0.5 * (lo + hi) + off) / 1000.0
    span = (hi - lo) / 1000.0
    width = 2 * max(max(abs(c) for c in p["bbox"][0][:2] + p["bbox"][1][:2]) for p in lid) / 1000.0
    fov_h, fov_v = 2 * 18.0 / 85.0, 2 * 13.5 / 85.0                     # lens 85, 36 x 27 mm frame (4:3)
    el = 0.244                                                            # 14 deg: the stack is foreshortened, the discs open up
    dist_x = 1.13 * max((span * 0.97 + width * el) / fov_v, width / fov_h)
    scenes["exploded"] = dict(common, scene_offset_mm=[0, 0, off],
                              parts=[part_entry(p, explode=k) for p in lid],
                              shots=[dict(name="exploded", out=out("exploded"), lens=85, target=[0.0, 0.0, mid - 0.012],
                                          orbit=dict(az=-27, el=14, dist=dist_x), rig_az=-27)])

    # ---- C: half section (cut plane y = 0, camera looking at the cut faces)
    sec_parts = [e for e in (part_entry(p, section=True, overrides=SECTION_MATERIALS) for p in parts) if e]
    sec_lights = [
        dict(name="top", loc=(0.10, 0.20, 1.90), target=(0, 0, 0.05), size=(3.0, 2.6), strength=2.6, feather=0.50),
        dict(name="key", loc=(1.10, -1.35, 1.10), target=(0, 0, 0.10), size=(2.0, 1.6), strength=5.5, feather=0.50),
        dict(name="front", loc=(-0.25, -1.70, 0.38), target=(0, 0, 0.10), size=(2.4, 1.2), strength=3.5, feather=0.50),
        dict(name="rim", loc=(-1.35, 1.45, 0.80), target=(0, 0, 0.08), size=(1.0, 2.0), strength=5.0, feather=0.45),
    ]
    scenes["section"] = dict(common, scene_offset_mm=[0, 0, -zf], parts=sec_parts, studio=dict(lights=sec_lights), shots=[
        dict(name="section", out=out("section"), lens=110, target=[0.0, 0.0, m(-14)], orbit=dict(az=0, el=8, dist=1.30), rig_az=0,
             hide=["pan_handle"]),
        dict(name="section_detail", out=out("section_detail"), lens=110, target=[0.0, 0.0, m(20)], orbit=dict(az=0, el=6, dist=0.66), rig_az=0,
             hide=["pan", "pan_handle", "steak"]),
    ])

    # ---- D: low angle (no pan), lid floating: basket through the glass
    lift_u = 300.0
    off_u = -info["z_rim_low"] + lift_u
    zu = lambda z_mm: (z_mm + off_u) / 1000.0                            # noqa: E731
    under_lights = [
        dict(name="top", loc=(0.10, 0.35, 2.10), target=(0, 0, 0.35), size=(3.0, 2.6), strength=2.6, feather=0.50),
        dict(name="key", loc=(1.25, -1.05, 1.35), target=(0, 0, 0.35), size=(2.0, 1.6), strength=6.0, feather=0.50),
        dict(name="rim", loc=(-1.35, 1.45, 0.90), target=(0, 0, 0.35), size=(1.0, 2.0), strength=6.0, feather=0.45),
        dict(name="low", loc=(0.35, -1.10, 0.06), target=(0, 0, 0.32), size=(2.2, 1.0), strength=3.5, feather=0.50),
        dict(name="low_side", loc=(-1.20, -0.30, 0.10), target=(0, 0, 0.32), size=(1.6, 0.9), strength=2.0, feather=0.50),
    ]
    scenes["under"] = dict(common, scene_offset_mm=[0, 0, off_u],
                           parts=[part_entry(p, overrides=EXTERIOR_MATERIALS) for p in lid],
                           studio=dict(lights=under_lights), shots=[
        dict(name="under", out=out("under"), lens=45, target=[0.0, 0.0, zu(-20)], orbit=dict(az=-24, el=-31, dist=0.46)),
        dict(name="low", out=out("low"), lens=70, target=[0.0, 0.0, zu(5)], orbit=dict(az=-24, el=4, dist=0.78)),
    ])
    return scenes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cad", default=os.path.join(HERE, "out_v2"))
    ap.add_argument("--renders", default=os.path.join(HERE, "renders"))
    ap.add_argument("--prefix", default="v2b_")
    ap.add_argument("--shots", default="hero,side,low,top,section,exploded")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--width", type=int, default=None, help="image width in px (4:3; the exploded view is 3:4)")
    ap.add_argument("--spp", type=int, default=None, help="samples per pixel")
    ap.add_argument("--mat", action="append", metavar="PART=MATERIAL", help="override a part's render material (repeatable)")
    ap.add_argument("--tag", default="", help="suffix added to the output file names (e.g. _grip, _pill, _grip_steelrim)")
    ap.add_argument("--explode", type=float, default=0.62, help="scale applied to the explode vectors")
    a = ap.parse_args()
    for it in a.mat or []:
        k, v = it.split("=", 1)
        USER_MATERIALS[k] = v
    info, parts = load(a.cad)
    os.makedirs(a.renders, exist_ok=True)
    scene_dir = os.path.join(a.cad, "scenes")
    os.makedirs(scene_dir, exist_ok=True)
    want = set(a.shots.split(","))
    prefix = a.prefix + ("draft_" if a.draft else "")
    scenes = build_scenes(info, parts, a.renders, prefix, a.draft, a.width, a.spp, a.tag, a.explode)
    t0 = time.time()
    for name, sc in scenes.items():
        sc["shots"] = [s for s in sc["shots"] if s["name"] in want]
        if not sc["shots"]:
            continue
        path = os.path.join(scene_dir, "%s%s%s.json" % (prefix, name, a.tag))
        json.dump(sc, open(path, "w"), indent=1)
        r = subprocess.run([sys.executable, os.path.join(HERE, "render_scene.py"), path], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            if line.startswith(("rendered", "all shots", "colour", "denoiser")):
                print(line)
        if r.returncode != 0:
            print(r.stdout[-1500:])
            print(r.stderr[-3000:])
            raise SystemExit("render failed for scene %s" % name)
    print("renders finished in %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
