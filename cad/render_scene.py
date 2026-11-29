"""Blender (bpy) studio renderer for PanHalo CAD exports  (v2).

Usage:
    python3 render_scene.py scene.json

scene.json (all lengths in the STLs are mm; the scene is scaled to metres by "scale"):
{
  "parts": [{"stl": "path.stl", "material": "matte_black", "name": "shell",      # name is optional
             "offset": [x, y, z],            # mm, optional (explode vector etc.)
             "rotation_deg": [rx, ry, rz],   # optional
             "sharp_angle": 30,              # optional crease angle for smooth shading
             "cut_face": true}, ...],        # optional: faces in the plane y = 0 get a flat "cut" colour (section views)
  "shots": [{"name": "hero", "out": "hero.png", "lens": 70,
             "orbit": {"az": 35, "el": 28, "dist": 0.95},  # camera on a sphere around target (deg, m) ...
             "cam": [x, y, z],                              # ... or an explicit position (m)
             "target": [x, y, z],                           # m, scene coordinates (floor = z 0)
             "ortho_scale": 0.4,                            # optional: orthographic camera
             "hide": ["pan", "steak"],                      # optional: part names hidden in this shot
             "exposure": 0.0, "samples": 96, "resolution": [1600, 1200],   # optional per-shot overrides
             "fstop": 11, "rig_az": 20,                     # optional depth of field / light-rig azimuth
             "lights_scale": 1.0}],
  "resolution": [1600, 1200], "samples": 96, "scale": 0.001,
  "scene_offset_mm": [0, 0, 102.8],          # added to every part: puts the model's lowest point on the floor
  "studio": {"backdrop": [0.72, 0.73, 0.75], # what the camera sees behind the product (linear RGB)
             "floor": true, "floor_albedo": 0.78, "world": 0.22,
             "lights_scale": 1.0, "lights_follow_camera": true,
             "lights": [ {"name": "key", "loc": [x, y, z], "target": [x, y, z], "size": [w, h],
                          "strength": 8, "feather": 0.35, "color": [1, 1, 1]} ]},   # optional custom rig
  "view_transform": "Standard", "look": "None", "exposure": 0.0,
  "bevel_mm": 0.25, "threads": 3, "denoise": true
}
Camera azimuth convention: az = 0 looks along +y (camera on the -y side, +x to the right); positive az
moves the camera towards +x.  The default light rig is defined for az = 0 and rotates with the camera.

Materials: shell_graphite, steel_black_pvd, satin_graphite, silicone_warm, light_warm, light_off, matte_black, satin_black, graphite, fan_grey, glass, glass_smoke, glass_cut, steel, steel_brushed,
           steel_dark, steel_mesh, silicone_black, silicone_dark, silicone_grey, silicone_anthracite, halo, halo_white, copper,
           white, filter_white, carbon, pan_iron, pan_steel, food, wood, pcb, cell, red, orange, accent, grey, ghost,
           interior_dark
           V3: graphite_warm, frit, pps_black, silicone_clear, silicone_warmgrey, honeycomb, cap_orange, felt, steel_bead,
           halo_lit, halo_unlit, v1_grey, sec_fresh, sec_fume, sec_filter, sec_carbon, sec_fan, sec_elec, sec_body, sec_rim,
           sec_steel, sec_pan, sec_food, sec_light.  Per-part "scale_xy" scales a part about the axis (exploded rim).

Old scene files (keys "floor", "floor_color", "world_strength", "lights_scale" at top level) still render.
"""
import json
import math
import os
import sys
import time

import bpy
from mathutils import Vector


# ----------------------------------------------------------------------------------------- materials
def _new_material(name):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:  # noqa
        pass
    return m


def _set(b, key, val):
    if key in b.inputs:
        b.inputs[key].default_value = val


BASE_COLOR = {}          # material name -> base colour (used to derive the cut-face colour)
CUT_COLOR = {            # explicit colours of section-cut faces (others: lifted base colour)
    "matte_black": (0.20, 0.20, 0.21), "satin_black": (0.20, 0.20, 0.21), "graphite": (0.30, 0.31, 0.33),
    "fan_grey": (0.44, 0.46, 0.50), "silicone_black": (0.105, 0.105, 0.11), "silicone_dark": (0.105, 0.105, 0.11),
    "silicone_grey": (0.42, 0.43, 0.44), "silicone_anthracite": (0.16, 0.16, 0.17), "pan_iron": (0.34, 0.34, 0.35), "steel": (0.74, 0.75, 0.77),
    "steel_brushed": (0.74, 0.75, 0.77), "steel_dark": (0.45, 0.46, 0.48), "steel_mesh": (0.45, 0.46, 0.48),
    "glass": (0.56, 0.82, 0.88), "glass_cut": (0.56, 0.82, 0.88), "glass_smoke": (0.45, 0.60, 0.66),
    "food": (0.66, 0.27, 0.22), "carbon": (0.15, 0.15, 0.15), "halo": (1.0, 0.72, 0.42),
    "shell_graphite": (0.24, 0.245, 0.26), "satin_graphite": (0.30, 0.30, 0.32), "silicone_warm": (0.46, 0.43, 0.40),
    "interior_dark": (0.16, 0.16, 0.17), "steel_black_pvd": (0.30, 0.30, 0.31), "light_warm": (1.0, 0.85, 0.62), "light_off": (0.80, 0.79, 0.76),
}

CUT_COLOR.update({"graphite_warm": (0.26, 0.25, 0.24), "pps_black": (0.20, 0.20, 0.21), "frit": (0.2, 0.2, 0.2), "honeycomb": (0.16, 0.16, 0.16), "cap_orange": (0.95, 0.45, 0.18), "felt": (0.22, 0.22, 0.23), "steel_bead": (0.74, 0.75, 0.77), "silicone_warmgrey": (0.46, 0.44, 0.41), "silicone_clear": (0.85, 0.85, 0.82)})

CUT_COLOR.update({"steel_basket": (0.62, 0.66, 0.72)})


def cut_material(M, base_name):
    """Flat matte material for faces lying in the section plane (reads as a drafting-style cut)."""
    key = "cut_" + base_name
    if key not in M:
        c = CUT_COLOR.get(base_name)
        if c is None:
            b = BASE_COLOR.get(base_name, (0.5, 0.5, 0.5))
            c = tuple(min(0.92, 0.72 * x + 0.20) for x in b)
        M[key] = principled(key, c, rough=0.85, spec=0.15)
    return M[key]


def principled(name, base=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, trans=0.0, ior=1.45, emission=None,
               emission_strength=0.0, coat=0.0, coat_rough=0.1, alpha=1.0, sheen=0.0, spec=0.5, aniso=0.0,
               bevel=0.0, bump=0.0, bump_scale=400.0):
    """Principled BSDF material.  bevel = edge-rounding radius in scene units (0 = off);
    aniso > 0 gives a circular (lathe-turned) brushed look around the z axis."""
    m = _new_material(name)
    BASE_COLOR[name] = tuple(base)
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    _set(b, "Base Color", (*base, 1.0))
    _set(b, "Roughness", rough)
    _set(b, "Metallic", metal)
    _set(b, "IOR", ior)
    for key, val in (("Transmission Weight", trans), ("Coat Weight", coat), ("Coat Roughness", coat_rough),
                     ("Sheen Weight", sheen), ("Alpha", alpha), ("Specular IOR Level", spec), ("Anisotropic", aniso)):
        _set(b, key, val)
    if emission is not None:
        _set(b, "Emission Color", (*emission, 1.0))
        _set(b, "Emission Strength", emission_strength)
    if aniso > 0 and "Tangent" in b.inputs:
        tan = nt.nodes.new("ShaderNodeTangent")
        tan.direction_type = "RADIAL"
        tan.axis = "Z"
        nt.links.new(tan.outputs[0], b.inputs["Tangent"])
    normal_out = None
    if bump > 0:
        tex = nt.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = bump_scale
        bn = nt.nodes.new("ShaderNodeBump")
        bn.inputs["Strength"].default_value = bump
        nt.links.new(tex.outputs[0], bn.inputs["Height"])
        normal_out = bn.outputs[0]
    if bevel > 0:
        bv = nt.nodes.new("ShaderNodeBevel")
        bv.samples = 4
        bv.inputs["Radius"].default_value = bevel
        if normal_out is not None:
            nt.links.new(normal_out, bv.inputs["Normal"])
        normal_out = bv.outputs[0]
    if normal_out is not None:
        nt.links.new(normal_out, b.inputs["Normal"])
    return m


def glass_material(name, tint=(1.0, 1.0, 1.0), rough=0.0, ior=1.5, shadow_tint=0.92):
    """Clear glass that lets shadow rays through (so lamps light what is under the dome without
    relying on caustics): mix(glass, transparent, is_shadow_ray)."""
    m = _new_material(name)
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    _set(b, "Base Color", (*tint, 1.0))
    _set(b, "Roughness", rough)
    _set(b, "IOR", ior)
    _set(b, "Transmission Weight", 1.0)
    lp = nt.nodes.new("ShaderNodeLightPath")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (shadow_tint * tint[0], shadow_tint * tint[1], shadow_tint * tint[2], 1.0)
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Shadow Ray"], mix.inputs[0])
    nt.links.new(b.outputs[0], mix.inputs[1])
    nt.links.new(tr.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


def zbands(m, stops):
    """Multiply a material's base colour by a ramp over the part's height (generated z, 0..1): soft horizontal
    bands that read like a brushed drum reflecting a studio horizon, independent of the (uniform) world."""
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    base = tuple(b.inputs["Base Color"].default_value)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    el = ramp.color_ramp.elements
    while len(el) > 1:
        el.remove(el[-1])
    el[0].position, el[0].color = stops[0][0], (stops[0][1],) * 3 + (1.0,)
    for pos, v in stops[1:]:
        e = el.new(pos)
        e.color = (v, v, v, 1.0)
    ramp.color_ramp.interpolation = "EASE"
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1.0
    mix.inputs[6].default_value = base
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs[2], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    return m


def make_materials(bevel=0.00025):
    M = {}
    bv = bevel
    # blacks: truthful values - diffuse albedo 2-3 %, moderate roughness, normal dielectric specular
    M["matte_black"] = principled("matte_black", (0.020, 0.020, 0.021), rough=0.52, spec=0.42, bevel=bv)
    M["satin_black"] = principled("satin_black", (0.016, 0.016, 0.017), rough=0.30, spec=0.5, bevel=bv)
    M["graphite"] = principled("graphite", (0.085, 0.088, 0.095), rough=0.55, spec=0.4, bevel=bv)
    M["fan_grey"] = principled("fan_grey", (0.210, 0.220, 0.240), rough=0.42, spec=0.45, bevel=bv)
    M["glass"] = glass_material("glass")
    M["glass_smoke"] = glass_material("glass_smoke", tint=(0.55, 0.58, 0.60))
    M["glass_soft"] = glass_material("glass_soft", rough=0.05)          # V4 beauty shots: slightly softened reflections
    M["glass_cut"] = glass_material("glass_cut", tint=(0.86, 0.95, 0.97), rough=0.03)
    M["steel"] = principled("steel", (0.70, 0.70, 0.71), rough=0.20, metal=1.0, bevel=bv)
    M["steel_brushed"] = principled("steel_brushed", (0.66, 0.665, 0.675), rough=0.30, metal=1.0, aniso=0.65, bevel=bv)
    M["steel_dark"] = principled("steel_dark", (0.20, 0.20, 0.21), rough=0.38, metal=1.0, bevel=bv)
    M["steel_mesh"] = principled("steel_mesh", (0.27, 0.275, 0.285), rough=0.50, metal=1.0, bump=0.35, bump_scale=2500.0)
    M["interior_dark"] = principled("interior_dark", (0.008, 0.008, 0.009), rough=1.0, spec=0.0)    # parts seen only through the vents (no grazing glints)
    M["steel_black_pvd"] = principled("steel_black_pvd", (0.035, 0.035, 0.037), rough=0.42, metal=1.0, bevel=bv)  # black PVD stainless (collar)
    M["silicone_black"] = principled("silicone_black", (0.017, 0.017, 0.018), rough=0.62, spec=0.30, sheen=0.15, bevel=bv)
    M["silicone_dark"] = principled("silicone_dark", (0.030, 0.030, 0.032), rough=0.65, spec=0.30, bevel=bv)
    M["silicone_grey"] = principled("silicone_grey", (0.28, 0.29, 0.30), rough=0.70, spec=0.3, bevel=bv)
    M["silicone_anthracite"] = principled("silicone_anthracite", (0.060, 0.062, 0.066), rough=0.66, spec=0.3, sheen=0.1, bevel=bv)
    # V2b look: graphite product (readable form, not crushed black), warm mid-dark silicone rim, warm-white LED segments
    M["shell_graphite"] = principled("shell_graphite", (0.046, 0.047, 0.050), rough=0.46, spec=0.45, coat=0.12, coat_rough=0.35, bevel=bv)
    M["satin_graphite"] = principled("satin_graphite", (0.060, 0.061, 0.064), rough=0.30, spec=0.5, bevel=bv)
    M["silicone_warm"] = principled("silicone_warm", (0.100, 0.092, 0.083), rough=0.58, spec=0.32, sheen=0.25, bevel=bv)
    M["light_warm"] = principled("light_warm", (1.0, 0.92, 0.80), rough=0.3, emission=(1.0, 0.80, 0.58), emission_strength=6.0)
    M["light_off"] = principled("light_off", (0.55, 0.54, 0.52), rough=0.35, trans=0.3, spec=0.4)
    M["halo"] = principled("halo", (1.0, 0.80, 0.55), rough=0.35, emission=(1.0, 0.50, 0.17), emission_strength=4.5)
    M["halo_white"] = principled("halo_white", (1.0, 1.0, 1.0), rough=0.35, emission=(0.85, 0.93, 1.0), emission_strength=7.0)
    M["copper"] = principled("copper", (0.93, 0.50, 0.32), rough=0.32, metal=1.0, bevel=bv)
    M["white"] = principled("white", (0.80, 0.80, 0.78), rough=0.45, bevel=bv)
    M["filter_white"] = principled("filter_white", (0.86, 0.85, 0.80), rough=0.95, spec=0.1)
    M["carbon"] = principled("carbon", (0.022, 0.022, 0.022), rough=0.95, spec=0.1)
    M["pan_iron"] = principled("pan_iron", (0.028, 0.028, 0.029), rough=0.36, spec=0.55, coat=0.25, coat_rough=0.3, bump=0.06, bump_scale=900.0, bevel=bv)
    M["pan_steel"] = principled("pan_steel", (0.70, 0.70, 0.71), rough=0.18, metal=1.0)
    M["food"] = principled("food", (0.30, 0.115, 0.055), rough=0.50, coat=0.45, coat_rough=0.22, bump=0.5, bump_scale=160.0)
    M["wood"] = principled("wood", (0.42, 0.26, 0.13), rough=0.6)
    M["pcb"] = principled("pcb", (0.02, 0.20, 0.07), rough=0.35, coat=0.5)
    M["cell"] = principled("cell", (0.06, 0.22, 0.60), rough=0.32, coat=0.3)
    M["red"] = principled("red", (0.7, 0.08, 0.05), rough=0.45)
    M["orange"] = principled("orange", (0.9, 0.35, 0.12), rough=0.5)
    M["accent"] = principled("accent", (0.90, 0.25, 0.04), rough=0.55, spec=0.35)
    M["grey"] = principled("grey", (0.4, 0.4, 0.41), rough=0.5)
    M["ghost"] = principled("ghost", (0.75, 0.8, 0.85), rough=0.1, trans=0.92, ior=1.2)
    # ---- V3 materials
    M["graphite_warm"] = principled("graphite_warm", (0.060, 0.056, 0.052), rough=0.52, spec=0.42, coat=0.06, coat_rough=0.4,
                                    bump=0.05, bump_scale=5200.0, bevel=bv)          # warm graphite PBT, fine matte texture
    M["frit"] = principled("frit", (0.016, 0.016, 0.017), rough=0.42, spec=0.35)   # graphite ceramic frit (satin, merges with the shadow)
    M["matte_shadow"] = principled("matte_shadow", (0.010, 0.010, 0.011), rough=0.85, spec=0.15)   # matte black parts in the foot gap
    M["pps_black"] = principled("pps_black", (0.016, 0.016, 0.017), rough=0.48, spec=0.4, bevel=bv)
    M["silicone_clear"] = principled("silicone_clear", (0.78, 0.77, 0.74), rough=0.35, trans=0.55, spec=0.4)
    M["silicone_warmgrey"] = principled("silicone_warmgrey", (0.150, 0.140, 0.128), rough=0.6, spec=0.32, sheen=0.25, bevel=bv)
    M["honeycomb"] = principled("honeycomb", (0.020, 0.020, 0.021), rough=0.92, spec=0.15, bump=0.15, bump_scale=3000.0)
    M["cap_orange"] = principled("cap_orange", (0.78, 0.19, 0.030), rough=0.42, spec=0.45, bevel=bv)       # ember orange PP
    M["felt"] = principled("felt", (0.028, 0.028, 0.030), rough=1.0, spec=0.05, sheen=0.6)
    M["steel_bead"] = principled("steel_bead", (0.60, 0.60, 0.61), rough=0.40, metal=1.0, bump=0.04, bump_scale=9000.0, bevel=bv)
    M["halo_lit"] = principled("halo_lit", (1.0, 0.95, 0.88), rough=0.35, emission=(1.0, 0.80, 0.57), emission_strength=1.8)
    M["halo_unlit"] = principled("halo_unlit", (0.55, 0.54, 0.52), rough=0.38, spec=0.35)
    # V4: softly lit white opal halo (diffuse, low specular: no chrome read)
    # V4: brushed stainless basket that keeps its perforations readable (no blow-out)
    # basket seen through the glass (hero / side / top / pan sizes): darker and glossier, no anisotropy, so the drum
    # mirrors the studio horizon as soft horizontal bands instead of reading as a flat white band
    M["steel_basket_glass"] = principled("steel_basket_glass", (0.20, 0.203, 0.21), rough=0.22, metal=1.0, bump=0.01, bump_scale=9000.0, bevel=bv)
    zbands(M["steel_basket_glass"], [(0.0, 0.25), (0.27, 0.75), (0.34, 0.25), (0.55, 0.30), (0.70, 1.0), (0.80, 0.35),
                                     (0.92, 0.30), (0.97, 1.4), (1.0, 0.8)])
    M["steel_basket"] = principled("steel_basket", (0.36, 0.365, 0.375), rough=0.30, metal=1.0, aniso=0.50, bump=0.02, bump_scale=9000.0, bevel=bv)   # V4: darker, glossier -> reads as brushed steel through the glass, not a white band
    M["pan_iron_soft"] = principled("pan_iron_soft", (0.070, 0.068, 0.066), rough=0.48, spec=0.45, coat=0.15, coat_rough=0.35, bump=0.06, bump_scale=900.0, bevel=bv)
    M["halo_opal_lit"] = principled("halo_opal_lit", (0.96, 0.95, 0.93), rough=0.72, spec=0.10, sheen=0.3,
                                    emission=(1.0, 0.89, 0.74), emission_strength=1.6)
    M["halo_opal_off"] = principled("halo_opal_off", (0.80, 0.79, 0.77), rough=0.72, spec=0.12, sheen=0.3)
    M["v1_grey"] = principled("v1_grey", (0.42, 0.42, 0.42), rough=0.45, spec=0.45, bevel=bv)
    # section role colours (flat, matte; read as a diagram)
    for nm, c in (("sec_fresh", (0.13, 0.33, 0.72)), ("sec_fume", (0.72, 0.20, 0.09)), ("sec_filter", (0.80, 0.70, 0.42)),
                  ("sec_carbon", (0.07, 0.07, 0.07)), ("sec_fan", (0.36, 0.22, 0.58)), ("sec_elec", (0.10, 0.45, 0.20)),
                  ("sec_body", (0.30, 0.29, 0.28)), ("sec_rim", (0.42, 0.40, 0.37)), ("sec_steel", (0.62, 0.63, 0.65)),
                  ("sec_pan", (0.22, 0.22, 0.23)), ("sec_food", (0.55, 0.25, 0.14)), ("sec_light", (1.0, 0.92, 0.75))):
        M[nm] = principled(nm, c, rough=0.75, spec=0.2)
        CUT_COLOR[nm] = tuple(min(1.0, 1.08 * x + 0.03) for x in c)
    return M


# ----------------------------------------------------------------------------------------- scene building
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def import_stl(path, scale):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=path, global_scale=scale)
    return [o for o in bpy.data.objects if o not in before]


def smooth_object(o, sharp_deg):
    me = o.data
    for poly in me.polygons:
        poly.use_smooth = True
    try:                                             # Blender >= 4.1
        me.set_sharp_from_angle(angle=math.radians(sharp_deg))
    except Exception:  # noqa
        es = o.modifiers.new("es", "EDGE_SPLIT")
        es.split_angle = math.radians(sharp_deg)
    try:
        mod = o.modifiers.new("wn", "WEIGHTED_NORMAL")
        mod.keep_sharp = True
        mod.weight = 60
    except Exception as e:  # noqa
        print("weighted normal unavailable:", e)


def look_at(obj, target, roll_deg=0.0):
    d = Vector(target) - obj.location
    q = d.to_track_quat("-Z", "Y")
    obj.rotation_euler = q.to_euler()
    if roll_deg:
        obj.rotation_euler.rotate_axis("Z", math.radians(roll_deg))


def add_softbox(name, loc, target, size, strength, feather=0.35, color=(1, 1, 1), parent=None, transparent=False):
    """Mesh emitter with a feathered edge (soft falloff), invisible to the camera.  Its reflection in
    glass / gloss is a soft blob instead of a hard rectangle."""
    w, h = size
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)])
    me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("Z", "Y").to_euler()   # +Z (front face) towards the target
    m = _new_material("mat_" + name)
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*color, 1.0)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    facs = []
    for axis in ("X", "Y"):
        sub = nt.nodes.new("ShaderNodeMath")
        sub.operation = "SUBTRACT"
        nt.links.new(sep.outputs[axis], sub.inputs[0])
        sub.inputs[1].default_value = 0.5
        ab = nt.nodes.new("ShaderNodeMath")
        ab.operation = "ABSOLUTE"
        nt.links.new(sub.outputs[0], ab.inputs[0])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value = 0.5
        mr.inputs["From Max"].default_value = 0.5 - max(feather, 1e-3)
        mr.inputs["To Min"].default_value = 0.0
        mr.inputs["To Max"].default_value = 1.0
        nt.links.new(ab.outputs[0], mr.inputs["Value"])
        facs.append(mr)
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(facs[0].outputs[0], mul.inputs[0])
    nt.links.new(facs[1].outputs[0], mul.inputs[1])
    geo = nt.nodes.new("ShaderNodeNewGeometry")           # emit only from the front (towards the target)
    inv = nt.nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    nt.links.new(geo.outputs["Backfacing"], inv.inputs[1])
    mul2 = nt.nodes.new("ShaderNodeMath")
    mul2.operation = "MULTIPLY"
    nt.links.new(mul.outputs[0], mul2.inputs[0])
    nt.links.new(inv.outputs[0], mul2.inputs[1])
    st = nt.nodes.new("ShaderNodeMath")
    st.operation = "MULTIPLY"
    st.inputs[1].default_value = strength
    st.name = "strength"
    nt.links.new(mul2.outputs[0], st.inputs[0])
    if transparent:
        # V4: the panel fades to TRANSPARENT (not black) at its feathered edge and on its back face, so glossy
        # surfaces (the glass dome) reflect a soft bright patch over the studio instead of a dark rectangle
        em.inputs["Strength"].default_value = strength
        st.name = "strength_unused"
        em.name = "emission"
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mixs = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(mul2.outputs[0], mixs.inputs[0])
        nt.links.new(tr.outputs[0], mixs.inputs[1])
        nt.links.new(em.outputs[0], mixs.inputs[2])
        nt.links.new(mixs.outputs[0], out.inputs["Surface"])
    else:
        nt.links.new(st.outputs[0], em.inputs["Strength"])
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    me.materials.append(m)
    o.visible_camera = False
    try:
        o.visible_shadow = False
    except Exception:  # noqa
        pass
    if parent is not None:
        o.parent = parent
    return o


DEFAULT_LIGHTS = [  # defined for a camera at azimuth 0 (on the -y side); metres; the rig rotates with the camera
    # V2b: large, heavily feathered sources -> soft gradients on the glass instead of rectangular hot spots
    dict(name="top", loc=(0.15, 0.45, 2.10), target=(0, 0, 0.05), size=(3.4, 3.0), strength=2.6, feather=0.50),
    dict(name="key", loc=(1.55, -1.25, 1.35), target=(0, 0, 0.08), size=(2.4, 1.9), strength=5.2, feather=0.50),
    dict(name="rim", loc=(-1.50, 1.60, 0.95), target=(0, 0, 0.08), size=(1.2, 2.2), strength=5.5, feather=0.45),
    dict(name="fill", loc=(-1.80, -1.10, 0.70), target=(0, 0, 0.08), size=(2.4, 1.6), strength=2.0, feather=0.50),
    dict(name="kick", loc=(0.30, -1.90, 0.20), target=(0, 0, 0.08), size=(2.6, 0.8), strength=1.2, feather=0.50),
]


def build_studio(cfg):
    """Seamless light-grey studio: emissive backdrop for camera rays, dim world for everything else,
    matte floor that blends into the backdrop, feathered softboxes on a rig that follows the camera."""
    st = dict(cfg.get("studio", {}))
    scene = bpy.context.scene
    backdrop = tuple(st.get("backdrop", cfg.get("floor_color", (0.80, 0.775, 0.74))))[:3]     # V2b: soft warm-neutral seamless
    world_strength = st.get("world", cfg.get("world_strength", 0.34))
    world = bpy.data.worlds.new("studio")
    scene.world = world
    try:
        world.use_nodes = True
    except Exception:  # noqa
        pass
    nt = world.node_tree
    bg = nt.nodes["Background"]
    out = [n for n in nt.nodes if n.type == "OUTPUT_WORLD"][0]
    bg.inputs[0].default_value = tuple(st.get("world_color", (1.0, 0.98, 0.95))) + (1.0,)
    bg.inputs[1].default_value = world_strength
    bg_cam = nt.nodes.new("ShaderNodeBackground")
    bg_cam.inputs[0].default_value = (*backdrop, 1.0)
    bg_cam.inputs[1].default_value = 1.0
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    mx = nt.nodes.new("ShaderNodeMath")                   # camera rays and rays that only passed through glass
    mx.operation = "MAXIMUM"
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nt.links.new(lp.outputs["Is Transmission Ray"], mx.inputs[1])
    nt.links.new(mx.outputs[0], mix.inputs[0])
    nt.links.new(bg.outputs[0], mix.inputs[1])
    nt.links.new(bg_cam.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])

    if st.get("floor", cfg.get("floor", True)):
        bpy.ops.mesh.primitive_circle_add(vertices=96, radius=40.0, fill_type="NGON", location=(0, 0, 0))
        fl = bpy.context.active_object
        fl.name = "studio_floor"
        m = _new_material("floor")
        fnt = m.node_tree
        b = fnt.nodes.get("Principled BSDF")
        fout = [n for n in fnt.nodes if n.type == "OUTPUT_MATERIAL"][0]
        alb = st.get("floor_albedo", 0.80)
        _set(b, "Base Color", (alb, alb * 0.97, alb * 0.925, 1.0))
        _set(b, "Roughness", 0.9)
        _set(b, "Specular IOR Level", 0.08)
        em = fnt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*backdrop, 1.0)
        em.inputs["Strength"].default_value = 1.0
        geo = fnt.nodes.new("ShaderNodeNewGeometry")
        ln = fnt.nodes.new("ShaderNodeVectorMath")
        ln.operation = "LENGTH"
        fnt.links.new(geo.outputs["Position"], ln.inputs[0])
        mr = fnt.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHERSTEP"
        mr.inputs["From Min"].default_value = st.get("floor_fade_start", 0.30)
        mr.inputs["From Max"].default_value = st.get("floor_fade_end", 1.1)
        fnt.links.new(ln.outputs["Value"], mr.inputs["Value"])
        fmix = fnt.nodes.new("ShaderNodeMixShader")
        fnt.links.new(mr.outputs[0], fmix.inputs[0])
        fnt.links.new(b.outputs[0], fmix.inputs[1])
        fnt.links.new(em.outputs[0], fmix.inputs[2])
        fnt.links.new(fmix.outputs[0], fout.inputs["Surface"])
        fl.data.materials.append(m)

    rig = bpy.data.objects.new("light_rig", None)
    scene.collection.objects.link(rig)
    k = st.get("lights_scale", cfg.get("lights_scale", 1.0))
    lights = []
    for L in st.get("lights", DEFAULT_LIGHTS):
        o = add_softbox(L["name"], L["loc"], L.get("target", (0, 0, 0.08)), L["size"], L["strength"] * k,
                        L.get("feather", 0.35), tuple(L.get("color", (1, 1, 1))), parent=rig,
                        transparent=bool(st.get("transparent_softboxes", False)))
        lights.append((o, L["strength"] * k))
    return rig, lights, st


def setup_render(cfg):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    c = scene.cycles
    c.device = "CPU"
    c.samples = cfg.get("samples", 96)
    c.use_adaptive_sampling = True
    c.adaptive_threshold = cfg.get("adaptive_threshold", 0.015)
    try:
        c.use_denoising = bool(cfg.get("denoise", True))
        c.denoiser = "OPENIMAGEDENOISE"
        c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    except Exception as e:  # noqa
        print("denoiser unavailable:", e)
    c.max_bounces = 12
    c.diffuse_bounces = 4
    c.glossy_bounces = 8
    c.transmission_bounces = 14
    c.transparent_max_bounces = 16
    c.caustics_reflective = False
    c.caustics_refractive = False
    c.sample_clamp_indirect = 8.0
    try:
        c.blur_glossy = 0.5
    except Exception:  # noqa
        pass
    scene.render.resolution_x, scene.render.resolution_y = cfg.get("resolution", [1600, 1200])
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False
    scene.render.threads_mode = "FIXED"
    scene.render.threads = int(cfg.get("threads", 3))
    vs = scene.view_settings
    for attr, val in (("view_transform", cfg.get("view_transform", "Standard")), ("look", cfg.get("look", "None"))):
        try:
            setattr(vs, attr, val)
        except Exception as e:  # noqa
            print("colour management fallback for", attr, ":", str(e)[:120])
    vs.exposure = cfg.get("exposure", 0.0)
    vs.gamma = cfg.get("gamma", 1.0)


def orbit_position(target, az, el, dist):
    a, e = math.radians(az), math.radians(el)
    return (target[0] + dist * math.sin(a) * math.cos(e), target[1] - dist * math.cos(a) * math.cos(e),
            target[2] + dist * math.sin(e))


def main():
    cfg = json.load(open(sys.argv[1]))
    t_all = time.time()
    clear()
    scale = cfg.get("scale", 0.001)
    M = make_materials(bevel=cfg.get("bevel_mm", 0.25) * scale)
    base = cfg.get("scene_offset_mm", [0, 0, 0])
    named = {}
    for i, p in enumerate(cfg["parts"]):
        objs = import_stl(p["stl"], scale)
        mat = M[p.get("material", "matte_black")]
        for o in objs:
            o.name = p.get("name", os.path.splitext(os.path.basename(p["stl"]))[0])
            o.data.materials.clear()
            o.data.materials.append(mat)
            if p.get("smooth", True):
                smooth_object(o, p.get("sharp_angle", 30))
            if p.get("cut_face"):                      # faces in the section plane y = 0 get a flat "cut" material
                o.data.materials.append(cut_material(M, p.get("material", "matte_black")))
                eps = 2e-3 * scale
                for poly in o.data.polygons:
                    if abs(poly.center.y) < eps and abs(poly.normal.y) > 0.99:
                        poly.material_index = 1
                        poly.use_smooth = False
            off = p.get("offset", [0, 0, 0])
            o.location = Vector([(base[k] + off[k]) * scale for k in range(3)])
            rot = p.get("rotation_deg")
            if rot:
                o.rotation_euler = [math.radians(a) for a in rot]
            if p.get("no_shadow"):                     # beauty-shot fill: part casts no shadow (dome ring parts over the pan)
                try:
                    o.visible_shadow = False
                except Exception:  # noqa
                    pass
            sc = p.get("scale_xy")                     # radial scale about the axis (exploded rim "outward")
            if sc:
                o.scale = (sc, sc, 1.0)
            named.setdefault(o.name, []).append(o)
    rig, lights, st = build_studio(cfg)
    setup_render(cfg)
    scene = bpy.context.scene
    follow = st.get("lights_follow_camera", True)
    for s in cfg["shots"]:
        t0 = time.time()
        cam_data = bpy.data.cameras.new(s["name"])
        cam_data.lens = s.get("lens", 70)
        cam_data.clip_start = 0.01
        cam_data.clip_end = 200.0
        cam = bpy.data.objects.new(s["name"], cam_data)
        scene.collection.objects.link(cam)
        target = s.get("target", (0, 0, 0.03))
        if "orbit" in s:
            ob = s["orbit"]
            cam.location = orbit_position(target, ob["az"], ob["el"], ob["dist"])
            az = ob["az"]
        else:
            cam.location = s["cam"]
            az = math.degrees(math.atan2(cam.location[0] - target[0], -(cam.location[1] - target[1])))
        look_at(cam, target, s.get("roll", 0.0))
        if s.get("ortho_scale"):
            cam_data.type = "ORTHO"
            cam_data.ortho_scale = s["ortho_scale"]
        if s.get("fstop"):
            cam_data.dof.use_dof = True
            cam_data.dof.aperture_fstop = s["fstop"]
            cam_data.dof.focus_distance = (Vector(s.get("focus", target)) - cam.location).length
        cam_data.shift_x = s.get("shift_x", 0.0)
        cam_data.shift_y = s.get("shift_y", 0.0)
        scene.camera = cam
        rig.rotation_euler = (0, 0, math.radians(s.get("rig_az", az if follow else 0.0)))
        ls = s.get("lights_scale", 1.0)
        for o, strength in lights:
            nodes = o.data.materials[0].node_tree.nodes
            if "emission" in nodes:
                nodes["emission"].inputs["Strength"].default_value = strength * ls
            else:
                nodes["strength"].inputs[1].default_value = strength * ls
        hidden = set(s.get("hide", []))
        for name, objs in named.items():
            for o in objs:
                o.hide_render = name in hidden
        res = s.get("resolution", cfg.get("resolution", [1600, 1200]))
        scene.render.resolution_x, scene.render.resolution_y = res
        scene.cycles.samples = s.get("samples", cfg.get("samples", 96))
        scene.view_settings.exposure = s.get("exposure", cfg.get("exposure", 0.0))
        scene.render.filepath = s["out"]
        bpy.ops.render.render(write_still=True)
        print("rendered %s  (%dx%d, %d spp, %.0f s)" % (s["out"], res[0], res[1], scene.cycles.samples, time.time() - t0))
    print("all shots done in %.0f s" % (time.time() - t_all))


if __name__ == "__main__":
    main()
