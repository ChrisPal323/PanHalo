"""mech_sweep.py: the r4 cap is lowered onto the head and turned home, against the real board model (every component),
the pack, the base and the tray's envelope. Proxy solids built from mech_params.R4_HEAD (the model does not exist yet).
Run:  cd proto/cad/p1 && python3 ../../docs/r4/head/mech_sweep.py
Prints for every step the overlap volume and the smallest distance; writes mech_sweep.json.
Also tests the BASELINE lug (inner r 36.0) against the board, to show why it was dropped."""
import math, sys, json, os
sys.path.insert(0, "."); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from mech_params import R4_HEAD as H
import assembly

def sector(r0, r1, a0, a1, z0, z1):
    """Annular sector with true arcs (6 faces)."""
    def pt(r, a): return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
    am = (a0 + a1) / 2.0
    w = (cq.Workplane("XY").workplane(offset=z0).moveTo(*pt(r1, a0)).threePointArc(pt(r1, am), pt(r1, a1))
         .lineTo(*pt(r0, a1)).threePointArc(pt(r0, am), pt(r0, a0)).close())
    return w.extrude(z1 - z0)

def ring(r0, r1, z0, z1):
    w = cq.Workplane("XY").workplane(offset=z0).circle(r1)
    if r0 > 0: w = w.circle(r0)
    return w.extrude(z1 - z0)

def mm2deg(mm, r=38.45): return math.degrees(mm / r)

T = H["turn_deg"]; hw = mm2deg(H["entry_w"] / 2); sw = mm2deg(H["stop_wall"]); ew = mm2deg(H["end_wall"])
kw = mm2deg(H["key_w"] / 2, 38.3)
zu, zt = H["z_under"], H["z_top"]; ri, ro = H["cap_wall_r"]; rp, rk = H["pad_r_in"], H["pocket_r"]

# ---------------- cap (locked position), rigid nylon
cap = ring(ri, ro, zu, H["cap_plate_z"][0]).union(ring(12.0, ro, *H["cap_plate_z"]))
pads = []
for K in H["key_deg"]:
    a0, a1 = K - hw - sw, K + T + hw + ew
    pads.append((a0, a1))
    cap = cap.union(sector(rp, ri + 0.01, a0, a1, zu, H["pad_top_z"]))
for K in H["key_deg"]:
    cap = cap.cut(sector(rp - 0.01, rk, K - hw, K + T + hw, *H["pocket_z"]))                 # travel + top of the entry
    cap = cap.cut(sector(rp - 0.01, rk, K + T - hw, K + T + hw, zu - 0.01, H["pocket_z"][1]))   # entry channel
la0, la1 = H["latch_pad_deg"]
cap = cap.union(sector(rp, ri + 0.01, la0, la1, zu, H["latch_pad_top_z"]))
sl = mm2deg(H["latch_slot_w"] / 2)
cap = cap.cut(sector(rp - 0.01, rk, H["latch_deg"] - sl, H["latch_deg"] + sl, 39.2, 50.2))
# TPU button (rides with the cap)
btn = (ring(0, H["btn_pad"][0], H["btn_pad"][1], H["btn_face_z"]).union(ring(H["btn_pad"][0] - 0.01, H["btn_boss_r"], 53.6, H["btn_face_z"]))
       .union(ring(H["btn_boss_r"] - 0.01, 11.5, H["btn_ring"][3], H["btn_ring"][3] + H["btn_ring"][2])).union(ring(11.49, 12.0, 53.6, 54.6)))

# ---------------- base (fixed)
base = ring(0, H["base_rim_r"], zu, 38.5)
cut_ranges = [(K - T - hw - sw - 1.0, K + T + hw + ew + 1.0) for K in H["key_deg"]] + [(la0 - T - 1.0, la1 + 1.0)]
for a0, a1 in cut_ranges:
    base = base.cut(sector(H["base_rim_r_pad"], 39.0, a0, a1, zu - 0.1, 38.6))
pt = H["post_trim_r"]
for sx in (1, -1):
    for sy in (1, -1):
        post = cq.Workplane("XY").workplane(offset=38.5).center(sx * H["post_xy"], sy * H["post_xy"]).circle(H["post_d"] / 2).extrude(H["post_top_z"] - 38.5)
        post = post.intersect(ring(0, pt, 38.5, 51.0))
        base = base.union(post)
for K in H["key_deg"]:
    base = base.union(sector(H["key_root_r"], H["key_tip_r"], K - kw, K + kw, *H["key_z"]))
    base = base.union(sector(H["key_root_r"], H["key_foot_r"], K - kw, K + kw, 38.5, H["key_z"][0]))
b = H["latch_beam"]
base = base.union(sector(b[0], b[1], H["latch_deg"] - 3.0, H["latch_root_deg"] + 1.0, b[2], b[3]))    # beam, rooted in the post at 225 deg (the tooth flexes: left out)

# ---------------- obstacles from the model
parts, D, _ = assembly.build(verbose=False, only=["puck_head", "boards"])
P = {p.name: p for p in parts}
board = P["head-board"].shape
pack = P["pack"].shape
tray = None
for c in (0.0, 180.0, 270.0):
    s = sector(33.0, 37.3, c - 36.0, c + 36.0, 51.9, 53.3)
    tray = s if tray is None else tray.union(s)
for sx in (1, -1):
    for sy in (1, -1):
        tray = tray.union(cq.Workplane("XY").workplane(offset=51.9).center(sx * H["lug_xy"], sy * H["lug_xy"]).circle(H["lug_d"] / 2).extrude(H["lug_t"]).intersect(ring(0, H["lug_trim_r"], 51.8, 53.4)))

def wrap(s): return s.val().wrapped if hasattr(s, "val") else s.wrapped
def dist(a, b):
    d = BRepExtrema_DistShapeShape(wrap(a), wrap(b)); d.Perform(); return d.Value()
def vol_common(a, b):
    try:
        c = a.intersect(cq.Workplane(obj=b) if not hasattr(b, "val") else b)
        return sum(s.Volume() for s in c.solids().vals()) if c.solids().size() else 0.0
    except Exception:
        return float("nan")
def moved(s, dz, ang): return s.rotate((0, 0, 0), (0, 0, 1), ang).translate((0, 0, dz))

subs = P["head-board"].subs
def near(sh):
    bb = sh.BoundingBox()
    rmax = max(math.hypot(x, y) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax))
    return bb.zmax - bb.zmin < 9.0 and bb.xmax - bb.xmin < 30 and (rmax > 36.0 or bb.zmax > 52.5)
comps = [(s_["name"], s_["shape"]) for s_ in subs if near(s_["shape"])]
board_disc = ring(0, H["board_r"], *H["board_z"])          # proxy for the bare board: a full disc of the measured radius
print("components tested one by one:", len(comps), "of", len(subs), "(the rest lie inside r 36.0 and below z 52.5)", flush=True)
obst = dict(board_disc=[("board", board_disc)], components=comps, pack=[("pack", pack)], base=[("base", base)], tray_envelope=[("tray", tray)])
steps = [(dz, -T) for dz in (17, 15, 13, 11, 9, 7, 5, 4, 3, 2, 1.5, 1.0, 0.6, 0.3, 0.0)] + [(0.0, -T + i) for i in range(1, int(T) + 1)]
rows, worst = [], {k: (9e9, None, None) for k in obst}
print("  dz   turn | " + " | ".join("%-14s" % k for k in obst), flush=True)
for dz, ang in steps:
    c = moved(cap, dz, ang)
    row = dict(dz=dz, turn_from_locked=ang); line = []
    for k, lst in obst.items():
        d, nm = min((dist(c, o), n) for n, o in lst)
        ov = 0.0
        if d < 0.005:
            o = dict(lst)[nm]
            ov = vol_common(c, o)
        row[k] = dict(min_dist=round(d, 3), nearest=nm, overlap_mm3=round(ov, 3))
        if d < worst[k][0]: worst[k] = (d, (dz, ang), nm)
        line.append("d %.3f ov %.2f" % (d, ov))
    rows.append(row); print("%5.1f %6.1f | " % (dz, ang) + " | ".join("%-14s" % x for x in line), flush=True)
print("\nsmallest distance of the rigid cap over the whole movement (0 overlap everywhere if every d > 0):")
for k, (d, at, nm) in worst.items(): print("  %-14s %.3f mm at (dz, turn) = %s, nearest: %s" % (k, d, at, nm), flush=True)
# the TPU button at the last steps
bt = {}
for name, o in (("switch SW1", next(s["shape"] for s in P["head-board"].subs if "SW1" in s["name"])), ("board_and_parts", board)):
    bt[name] = min(dist(moved(btn, 0.0, a), o) for a in (-T, -T / 2, 0.0))
    print("TPU button to %-16s smallest distance %.3f mm (cap down, during the turn)" % (name, bt[name]), flush=True)
others = [s for s in P["head-board"].subs if "SW1" not in s["name"] and s["shape"].BoundingBox().zmax > 51.95]
d_o = min(dist(moved(btn, 0.0, a), s["shape"]) for a in (-T, 0.0) for s in others)
print("TPU button to every other top-face part: smallest distance %.3f mm" % d_o)
plate = ring(12.0, 33.0, *H["cap_plate_z"])
d_p = min((dist(plate, s["shape"]), s["name"]) for s in others)
print("cap plate (r 12 to 33) to the nearest top-face part: %.3f mm (%s)" % d_p)
# the baseline lug, for the record
lug = sector(36.0, 38.5, 45.0 - mm2deg(7.0), 45.0 + mm2deg(7.0), 35.5, 37.0)
vb = max(vol_common(moved(lug, dz, 0.0), board_disc) for dz in (15.0, 14.5, 14.0))
print("BASELINE lug (r 36.0 to 38.5, 14 long) passing the board's level: overlap %.1f mm3 (radial 37.3 - 36.0 = 1.3 mm)" % vb)
json.dump(dict(steps=rows, worst={k: dict(min_dist=round(v[0], 3), at=v[1], nearest=v[2]) for k, v in worst.items()}, button=bt, button_other=d_o,
               plate_nearest=dict(d=round(d_p[0], 3), part=d_p[1]), baseline_lug_overlap_mm3=round(vb, 1), pads_locked_deg=pads),
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mech_sweep.json"), "w"), indent=1)
