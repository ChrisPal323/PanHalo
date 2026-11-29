"""PanHalo P1 - lower lid: pictures for the guide (modest quality: Cycles CPU, few samples, 2 threads).

    python3 lid_renders.py [shot ...]      shots: hero, section, lock, cartridge, tools

Uses the project's Blender renderer cad/render_scene.py (bpy). Meshes are written to a temporary folder; the pictures go to
renders/P1_lid_<shot>.png. Section shots keep the half y > 0 and look along +y, so the cut faces lie in the picture plane.
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import box, rot  # noqa: E402

RENDERER = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "cad", "render_scene.py")
OUT = os.path.join(HERE, "renders")
MAT = {"M-D01": "glass", "M-D02": "steel_brushed", "M-D05": "steel_brushed", "BP-17": "steel", "S1": "silicone_clear", "S2": "silicone_clear",
       "S3": "silicone_clear", "M-H01": "satin_black", "M-H02": "satin_black", "G1": "silicone_clear", "S7": "silicone_clear", "G2": "silicone_clear",
       "G6": "orange", "BP-50(lid)": "steel", "M-C01": "satin_black", "M-C02": "matte_black", "S4": "silicone_clear",
       "BP-06": "honeycomb", "G8": "silicone_clear", "M-C04": "steel_brushed", "BP-05": "filter_white", "G7": "silicone_clear", "S5": "red",
       "M-K01": "steel_basket", "BP-28": "steel_mesh"}


def stl(shape, path, tol=0.05):
    cq.exporters.export(cq.Workplane().add(shape), path, exportType="STL", tolerance=tol, angularTolerance=0.15)
    return path


def half(shape, keep_y_pos=True):
    return shape.intersect(box(-400, 400, 0.0 if keep_y_pos else -400, 400 if keep_y_pos else 0.0, -200, 200))


def scene(parts, shots, tmp, res=(1400, 1050), samples=48):
    return dict(parts=parts, shots=shots, resolution=list(res), samples=samples, scale=0.001, scene_offset_mm=[0, 0, 80.0],
                studio=dict(backdrop=[0.80, 0.81, 0.83], floor=True, floor_albedo=0.8, world=0.3), view_transform="Standard",
                bevel_mm=0.15, threads=2, denoise=True)


def run(shots_wanted):
    import assembly
    import lid_tools
    parts, derived, _ = assembly.build(verbose=False, only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    tmp = tempfile.mkdtemp(prefix="lidrender_")
    os.makedirs(OUT, exist_ok=True)
    jobs = []
    if "hero" in shots_wanted:
        ps = [dict(stl=stl(p.shape, os.path.join(tmp, "h_%d.stl" % i)), material=MAT.get(p.pn, "grey"), name=p.pn) for i, p in enumerate(parts)]
        jobs.append(scene(ps, [dict(name="hero", out=os.path.join(OUT, "P1_lid_hero.png"), lens=60, orbit=dict(az=30, el=32, dist=0.95),
                                    target=[0, 0, 0.045])], tmp))
        jobs[-1]["shots"].append(dict(name="below", out=os.path.join(OUT, "P1_lid_from_below.png"), lens=60, orbit=dict(az=30, el=-35, dist=0.85),
                                      target=[0, 0, 0.03]))
    if "section" in shots_wanted:
        ps = []
        for i, p in enumerate(parts):
            h = half(p.shape)
            if h.Volume() > 1e-6:
                ps.append(dict(stl=stl(h, os.path.join(tmp, "s_%d.stl" % i)), material=MAT.get(p.pn, "grey"), name=p.pn, cut_face=True))
        jobs.append(scene(ps, [dict(name="section", out=os.path.join(OUT, "P1_lid_section.png"), cam=[0, -1.2, 0.045], target=[0, 0, 0.045],
                                    ortho_scale=0.34, resolution=[1600, 800])], tmp))
    if "lock" in shots_wanted:
        a_hub = derived["lid_hub_nut"]["screw_lump"][1]
        ps = []
        for i, p in enumerate(parts):
            if p.asm_with not in ("hub", "nut", "glass", "cartridge", "ring", "carbon", "frame", "basket"):
                continue
            h = half(rot(p.shape, -a_hub + 0.0).intersect(box(0, 90, -400, 400, -60, 20)))
            if h.Volume() > 1e-6:
                ps.append(dict(stl=stl(h, os.path.join(tmp, "k_%d.stl" % i), 0.02), material=MAT.get(p.pn, "grey"), name=p.pn, cut_face=True))
        jobs.append(scene(ps, [dict(name="lock", out=os.path.join(OUT, "P1_lid_section_lock_screw.png"), cam=[0.055, -1.0, 0.065], target=[0.055, 0, 0.065],
                                    ortho_scale=0.06, resolution=[1400, 1000])], tmp))
    if "cartridge" in shots_wanted:
        expl = {"cartridge": 0.0, "ring": 25.0, "carbon": -45.0, "frame": -80.0, "basket": -125.0}
        ps = []
        for i, p in enumerate(parts):
            if p.asm_with not in expl:
                continue
            ps.append(dict(stl=stl(p.shape, os.path.join(tmp, "c_%d.stl" % i)), material=MAT.get(p.pn, "grey"), name=p.pn, offset=[0, 0, expl[p.asm_with]]))
        sc = scene(ps, [dict(name="cartridge", out=os.path.join(OUT, "P1_lid_cartridge_exploded.png"), lens=55, orbit=dict(az=25, el=14, dist=0.62),
                             target=[0, 0, 0.135], resolution=[1200, 1500])], tmp)
        sc["scene_offset_mm"] = [0, 0, 200.0]               # the exploded stack reaches 170 below the frame zero
        jobs.append(sc)
    if "tools" in shots_wanted:
        _, TD = lid_tools.build()
        T = TD["variants"]
        lay = {"M-X06a": (-260, 150), "M-X06b": (-60, 170), "M-X07a": (180, 210), "M-X07b": (330, 40), "M-X03A": (-230, -170), "M-X03B": (-230, -170),
               "M-X03C": (-230, -170), "M-X03D": (-230, -170), "M-X03E": (60, -40), "M-X01": (200, -60), "M-X02a": (60, -260), "M-X02b": (260, -260),
               "M-X02c": (420, -100), "M-X04a": (440, 120), "M-X04b": (440, 290)}
        ps = []
        for i, (k, p) in enumerate(T.items()):
            s = p.shape
            if k == "M-X07a":
                s = s.rotate(V(0, 0, 0), V(0, 0, 1), 0)
            bb = s.BoundingBox()
            x, y = lay.get(k, (0, 0))
            s = s.translate(V(x - bb.center.x, y - bb.center.y, -bb.zmin - 78.0))
            ps.append(dict(stl=stl(s, os.path.join(tmp, "t_%d.stl" % i)), material="fan_grey" if p.process == "MJF" else "steel_brushed", name=k))
        jobs.append(scene(ps, [dict(name="tools", out=os.path.join(OUT, "P1_lid_tools.png"), cam=[0.08, -0.25, 1.6], target=[0.08, 0.0, 0.0],
                                    ortho_scale=1.05, resolution=[1500, 1100])], tmp))
    for j, sc in enumerate(jobs):
        path = os.path.join(tmp, "scene_%d.json" % j)
        json.dump(sc, open(path, "w"))
        subprocess.run([sys.executable, RENDERER, path], check=True)
        print("  rendered", ", ".join(s["out"] for s in sc["shots"]))


if __name__ == "__main__":
    run(sys.argv[1:] or ["hero", "section", "lock", "cartridge", "tools"])
