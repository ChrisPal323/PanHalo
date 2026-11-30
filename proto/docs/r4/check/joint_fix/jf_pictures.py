"""r4 joint corrections (F-joint): pictures of every corrected feature, review/r4_png/joint_fix_*.png.
Working colours (grey hub, blue lower drum, tan drum top, orange sleeves, green plugs, magenta screws) so that the shapes can be read;
the founder's views (inlet, from below) in the parts' true colours.   cd proto/cad/p1; python3 ../../docs/r4/check/joint_fix/jf_pictures.py"""
import os
import sys
from math import atan2, cos, degrees, radians, sin

HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../cad/p1"))
sys.path.insert(0, HERE)
os.chdir(HERE)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, polar_xy  # noqa: E402
from params import P  # noqa: E402
from review.r4_tools import PNG, build, items, picture  # noqa: E402
import renders_simple as RS  # noqa: E402

J = P["r4_joint"]
O, Z = V(0, 0, 0), V(0, 0, 1)
WORK = {"M-H01": (0.62, 0.62, 0.64, 1), "M-FW01": (0.35, 0.50, 0.78, 1), "M-T01": (0.80, 0.68, 0.50, 1), "M-F02": (0.85, 0.55, 0.25, 1),
        "M-S01": (0.90, 0.45, 0.15, 1), "M-F04": (0.30, 0.70, 0.35, 1), "BP-16": (0.85, 0.20, 0.75, 1), "BP-70": (0.80, 0.65, 0.20, 1),
        "BP-72": (0.75, 0.75, 0.80, 1), "G1": (0.13, 0.13, 0.14, 1), "M-FW02": (0.45, 0.45, 0.48, 1)}
only = sys.argv[1:]


def wc(ps):
    return [(p.shape, WORK.get(p.pn, RS.colour(p))) for p in ps if p.shape is not None and not p.pn.startswith("KO-")]


def cut(its_, keep):
    out = []
    for s, c in its_:
        try:
            x = s.intersect(keep)
            if x.Solids():
                out.append((x, c))
        except Exception:  # noqa
            pass
    return out


def turn(its_, deg):
    return [(s.rotate(O, Z, deg), c) for s, c in its_]


def want(name):
    return not only or name in only


parts, D = build(["lid_hub_nut", "puck_drum", "puck_top", "lid_glass", "puck_fan"])
pn = {}
for p in parts:
    pn.setdefault(p.pn, p)
hub = [pn["M-H01"]]
mine = [p for p in parts if p.pn in ("M-H01", "G1", "M-FW01", "M-F02", "M-F04", "M-S01", "BP-16", "BP-72", "M-T01", "BP-70")]
t = "r4 corrections"

if want("hub"):
    # the block at 205 deg: stop flank (counter-clockwise, 213 deg) and the clockwise flank with its one R3.0 round
    picture(wc(hub), PNG + "/joint_fix_block_stopflank.png", 25, 213 + 70, "%s: hub block 205, stop flank (213 deg): R0.3 top and lower edges, R1.5 only on the outer top edge" % t,
            centre=(*polar_xy(54.5, 210), 5.0), half_w=9.0)
    picture(wc(hub), PNG + "/joint_fix_block_cwflank.png", 30, 197 - 80, "%s: hub block 205, clockwise flank (197 deg): one R3.0 round from the hub top to the base ring" % t,
            centre=(*polar_xy(50.0, 198), 3.0), half_w=9.0)
    picture(wc(hub), PNG + "/joint_fix_block_ramp.png", 35, 225, "%s: hub block 205 from the ramp side: ramp clipped at the relieved flange, post's round" % t,
            centre=(*polar_xy(49.0, 214), 3.0), half_w=8.0)
if want("stop"):
    # plan section at z 6.8 through lug, post, stop block and thick wall, locked (looked at from above)
    near = [p for p in parts if p.pn in ("M-H01", "M-FW01")]
    slab = box(-100, 100, -100, 100, -10.0, 6.8)
    for a in (213.0, 101.0):
        picture(cut(wc(near), slab), PNG + "/joint_fix_stop_plan_%d.png" % a, 89.9, -90, "%s: plan section z 6.8 at the stop face %d deg: lug (grey) on the stop block (blue), R1.0 at the wall" % (t, a),
                centre=(*polar_xy(56.5, a), 6.8), half_w=6.0)
if want("column"):
    near = [p for p in parts if p.pn in ("M-FW01", "M-T01", "M-S01", "BP-16", "BP-70")]
    a = 40.0
    x, y = polar_xy(J["col"]["r"], a)
    its_ = turn(wc(near), -a)                                        # column now on +x at (51.2, 0); cut through a rib (ribs at 220/340/100 deg about the hole)
    for nm, ct in (("radial", 0.0), ("rib", 51.2 * 0 + 0.0)):
        pass
    keep = box(-200, 200, 0.0, 200, -50, 80)
    picture(cut(its_, keep), PNG + "/joint_fix_column_section.png", 0, -90, "%s: section through the column at 40 deg: flange 0.8, pocket floor z 14.5, barrel in the ribbed hole" % t,
            centre=(51.2, 0, 15.5), half_w=7.0)
    its2 = [(s.rotate(V(51.2, 0, 0), V(51.2, 0, 1), 0.0), c) for s, c in its_]
    sl = box(-200, 200, -200, 200, -50, 16.0)
    picture(cut(its2, sl), PNG + "/joint_fix_column_ribs_plan.png", 89.9, -90, "%s: plan section z 16.0 through a column: barrel (orange) held by three crush ribs (blue)" % t,
            centre=(51.2, 0, 16.0), half_w=4.5)
if want("plug"):
    near = [p for p in parts if p.pn in ("M-FW01", "M-F04", "BP-72", "M-H01")]
    its_ = turn(wc(near), -90.0 + 0.0)
    keep = box(-200, 200, 0.0, 200, -50, 80)
    its3 = turn(wc(near), 0.0)
    its3 = [(s.rotate(O, Z, -90.0 + 90.0), c) for s, c in its3]
    its3 = [(s.rotate(O, Z, -90.0).rotate(O, Z, 90.0 - 90.0), c) for s, c in wc(near)]  # plunger at 0 deg on +x
    keep2 = box(-200, 200, 0.01, 200, -50, 80)
    picture(cut(its3, keep2), PNG + "/joint_fix_plug_section.png", 0, -90, "%s: section through a plunger and its plug: pin with crush ribs in the hole's top" % t,
            centre=(47.6, 0, 12.5), half_w=5.0)
if want("pilot"):
    picture(wc([pn["M-F02"]]), PNG + "/joint_fix_pilot_above.png", 50, -60, "%s: pilot sleeve M-F02: rim 0.8, skirt 0.8, three notches 6.6 wide with R1.0 corners" % t,
            centre=(0, 0, 6.0), half_w=45.0)
    picture(wc([pn["M-F02"]]), PNG + "/joint_fix_pilot_notch.png", 45, 15, "%s: a notch of the pilot sleeve close (0 deg): square ends of the 0.8 rim, R1.0 corners, no feather edge" % t,
            centre=(*polar_xy(38.6, 0.0), 9.3), half_w=6.0)
    near = [p for p in parts if p.pn in ("M-FW01", "M-F02", "M-H01")]
    its_ = turn(wc(near), -60.0)
    keep = box(-200, 200, 0.0, 200, -50, 80)
    picture(cut(its_, keep), PNG + "/joint_fix_catch_section.png", 0, -90, "%s: section at a catch (60 deg): catch 1.0 thick under the sleeve's flange, legs at r 39.8-40.9" % t,
            centre=(39.0, 0, 7.0), half_w=5.0)
if want("skin"):
    near = [p for p in parts if p.pn in ("M-T01", "M-FW02", "M-FW01")]
    its_ = turn(wc(near), -150.0)
    keep = box(-200, 200, 0.0, 200, -50, 80)
    picture(cut(its_, keep), PNG + "/joint_fix_skin_section.png", 0, -90, "%s: drum top at the neck's foot (150 deg): inside as r3 over the wheel, top raised 0.3 to r 36" % t,
            centre=(34.0, 0, 26.5), half_w=8.0)
if want("spanner"):
    import lid_tools
    sp = lid_tools.spanner()[0].shape.translate(V(0, 0, 2.10))
    picture([(pn["M-H01"].shape, WORK["M-H01"]), (sp, (0.85, 0.55, 0.25, 1))], PNG + "/joint_fix_spanner_on_hub.png", 35, -60,
            "%s: hub spanner M-X06a on the hub: on the relieved flange (z 2.10) at three seats, flanks on the posts" % t, centre=(0, 0, 3.0), half_w=70.0)
if want("x10"):
    xb = D["puck_drum"]["variants"]["M-X10"] if "puck_drum" in D else None
    import puck_drum
    xb = puck_drum.practice_block()
    picture([(xb.shape, WORK["M-FW01"])], PNG + "/joint_fix_practice_block.png", 40, -60, "%s: practice block M-X10 20 x 15 x 10: two M3 and two M2 insert holes, plunger hole" % t,
            centre=(0, 0, 5.0), half_w=14.0)
if want("founder"):
    lidp = [p for p in parts if p.pn not in ("M-FW02",) or True]
    allits = items(parts)
    allits = [(s, (0.13, 0.13, 0.14, 1.0)) if p.pn == "G1" else (s, c) for (s, c), p in zip(allits, [p for p in parts if p.shape is not None and not p.pn.startswith("KO-")])]
    for e in (0, 10, 20):
        picture(allits, PNG + "/joint_fix_inlet_%02d.png" % e, e, -60, "%s: the fresh-air inlet from the side, eye %d deg above the glass (true colours, G1 black)" % (t, e),
                centre=(*polar_xy(60.0, -60.0), 3.0), half_w=30.0)
    scr = [(s, (0.85, 0.20, 0.75, 1)) if p.pn in ("BP-16",) else (s, c) for (s, c), p in zip(items(parts), [p for p in parts if p.shape is not None and not p.pn.startswith("KO-")])]
    picture(scr, PNG + "/joint_fix_below_colscrew.png", -20, -60 + 40 + 90, "%s: from 20 deg below along the lid's edge at the column at 40 deg (column screws magenta): F12" % t,
            centre=(*polar_xy(51.2, 40.0), 8.0), half_w=25.0, below=True)
print("pictures done")
