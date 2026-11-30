"""Review 'joint, the founder's eye and the user's hands': mock-up pictures from the definition's own builders.

Run from proto/cad/p1:  python3 ../../docs/r4/review/joint_hands/jh_pictures.py   (about 5 to 10 min)
Imports joint/r4_joint_mock.py (not changed) and the r3 modules; writes jh_*.png beside this file.
Colours: hub and drum drawn mid-grey where the shape must be read (as a CAD viewer shows black parts with light),
gasket G1 RED and gasket G2 BLUE so that any glimpse of them is obvious.
"""
import os, sys
from math import cos, sin, radians
HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
JOINT = os.path.abspath(os.path.join(HERE, "..", "..", "joint"))
sys.path[:0] = [CAD, JOINT]
os.chdir(CAD)
import cadquery as cq
from cadquery import Vector as V
import r4_joint_mock as M
import lid_hub_nut as LH
import lid_glass
import renders_simple as RS
from lib import cylinder, compound, polar_xy
from r4_joint_params import R4

which = set(sys.argv[1:])
hub4, base4, blk, _ = M.build_hub_r4()
drum4, _, joint, bosses = M.build_drum_r4()
glass = lid_glass.build()[0][0].shape
g1 = LH.build_g1(); g2 = LH.build_g2(); nut = LH.build_nut()[0]
body, balls = M.plungers()
slip, sponge, sleeve = M.seal_parts()
# column screws (M3 socket head 5.5 x 3.0, z 10.3 to 13.3) and sleeve flanges (6.6 x 0.6, z 13.3 to 13.9), r 51.2
c = R4["col"]
heads = compound([cylinder(2.75, 10.3, 13.3, *polar_xy(c["r"], a)) for a in c["angles"]])
flanges = compound([cylinder(3.3, 13.3, 13.9, *polar_xy(c["r"], a)) for a in c["angles"]])
sh = RS._shade
GREY = (0.42, 0.43, 0.46, 1.0); DGREY = (0.30, 0.30, 0.33, 1.0); DRUM = (0.22, 0.22, 0.24, 1.0)
RED = (0.85, 0.10, 0.10, 1.0); BLUE = (0.15, 0.35, 0.90, 1.0); STL = (0.75, 0.75, 0.78, 1.0)
GLS = (0.75, 0.88, 0.95, 0.22)
top = None
if not which or "upper" in which or "inlet" in which:
    import puck_top
    top = puck_top.build_top()[0]

def draw(its, name, el, az, title, centre, hw, aspect=0.75, below=False, size=(11, 8)):
    xl, yl = RS.frame(el, az, centre, hw, aspect)
    kw = dict(light_from=[0.3, -0.4, -0.85]) if below else {}
    p = os.path.join(HERE, name)
    RS.draw(its, p, el, az, title, size=size, dpi=100, xlim=xl, ylim=yl, tol=0.03, ang=0.08, **kw)
    print("wrote", name, flush=True)

if not which or "lower" in which:
    lower = [(hub4, sh(GREY)), (g1, sh(RED)), (nut, sh(DGREY)), (glass, GLS)]
    draw(lower, "jh_lower_lid_30.png", 30, -60, "Lower lid as the founder orbits it (hub grey to read the shape; G1 red): 30 deg above, from the front right", (0, 0, 2), 72)
    draw(lower, "jh_lower_lid_12.png", 12, -60, "Lower lid, eye 12 deg above the glass", (0, 0, 2), 72, aspect=0.5)
    a = 330.0
    cx, cy = 56 * cos(radians(a)), 56 * sin(radians(a))
    draw(lower, "jh_block330_out.png", 18, a, "Block at 330 deg seen from outside, 18 deg above (close-up 34 mm wide)", (cx, cy, 4), 17)
    draw(lower, "jh_block330_tan.png", 5, a + 90, "Block at 330 deg seen along the ring (its profile: post, lug, relief), 5 deg above", (cx, cy, 4), 17)
    draw(lower, "jh_block90_key.png", 25, 90 - 40, "Key block at 90 deg (26 deg wide), 25 deg above", (56 * cos(radians(90)), 56 * sin(radians(90)), 4), 20)
if not which or "inlet" in which:
    up = [(drum4, sh(DRUM)), (top, sh(DRUM)), (hub4, sh(DGREY)), (g1, sh(RED)), (g2, sh(BLUE)), (nut, sh(DGREY)), (glass, GLS),
          (slip, sh(DRUM)), (sponge, sh(DRUM)), (sleeve, sh(DRUM)), (body, sh(STL))]
    for el in (0, 6, 12):
        az = 300.0
        draw(up, "jh_inlet_%02d.png" % el, el, az, "Inlet gap, eye %d deg above level (G1 red, G2 blue), 80 mm wide" % el,
             (61.5 * cos(radians(az)), 61.5 * sin(radians(az)), -1.0), 40, aspect=0.35, size=(11, 4.5))
    draw(up, "jh_inlet_m15.png", -15, 300.0, "Lid held above eye level: 15 deg from below, through the glass (G1 red, G2 blue)", (0, 0, 0), 75, below=True)
if not which or "upper" in which:
    upl = [(drum4, sh(GREY)), (top, sh(GREY)), (body, sh(STL)), (balls, sh(STL)), (slip, sh(DGREY)), (sponge, sh(DGREY)),
           (sleeve, sh(DGREY)), (heads, sh(STL)), (flanges, sh(STL))]
    draw(upl, "jh_upper_from_below.png", -65, -60, "Upper lid upside down in the hand (as after twisting off): claws, plungers, pockets with stainless heads", (0, 0, 8), 68, below=True)
    a = 205.0
    draw(upl, "jh_claw205_below.png", -40, a, "Claw at 205 deg from below and outside: foot, stop web, rail, plunger boss (close-up)", (57 * cos(radians(a)), 57 * sin(radians(a)), 5), 20, below=True)
