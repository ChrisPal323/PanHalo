"""Fan motors BP-50 (FlyFishRC Flash 2004 1800KV, first choice) and BP-51 (Flash 1804 2450KV, second source).

LOCAL FRAME (as the motor is fitted, hanging upside down from the hat): origin on the axis at the MOUNTING FACE
(the base face that lies on the hat's seat), z DOWN the shaft is negative: the base and stator occupy z 0 to -H,
the bell face is at z -H, the shaft stub runs from -H to -(H + stub). Base screw holes 4 x M2 on the bolt
circle, bell-face holes 2 x M2 (T-mount) on 5.0 centres, leads leave radially at +x (angle 0) just under the
mounting face. Place with .translate((0, 0, seat_z)).

Source: proto/research/R6_flat_motor.md 4.1, 4.2, 5, 10; architecture r2 3.4. Every height is UNCONFIRMED until
gate G1 (the founder measures three Flash 2004 and two Flash 1804, R6 section 10).
"""
import cadquery as cq
from cadquery import Vector as V

from . import dim

MOTORS = {
    "BP-50": dict(name="FlyFishRC Flash 2004 1800KV", od=26.0, od_worst=26.6, H=13.5, H_range=(12.8, 13.8), stub=3.0, stub_worst=4.2,
                  shaft_d=1.5, base_pcd=12.0, bell_holes=5.0, lead_awg=22, lead_len=150.0, lead_od=1.4, mass=16.6),
    "BP-51": dict(name="FlyFishRC Flash 1804 2450KV", od=23.8, od_worst=24.4, H=13.5, H_range=(12.8, 13.8), stub=3.0, stub_worst=4.2,
                  shaft_d=1.5, base_pcd=12.0, bell_holes=5.0, lead_awg=22, lead_len=150.0, lead_od=1.4, mass=14.0),
}
for pn, m in MOTORS.items():
    src = "R6 4.1" if pn == "BP-50" else "R6 4.2"
    dim(pn + " " + m["name"], "bell OD", m["od"], "up to %.1f modelled" % m["od_worst"], "datasheet (one figure)", src + "; R6 10 #1 (cup takes 26.6)")
    dim(pn + " " + m["name"], "H mounting face to bell face", m["H"], "%.1f-%.1f absorbed" % m["H_range"], "UNCONFIRMED: measure (G1)", src + "; R6 5")
    dim(pn + " " + m["name"], "shaft stub beyond the bell face", m["stub"], "up to %.1f modelled" % m["stub_worst"], "UNCONFIRMED: measure (G1)", src + "; R6 10 #4")
    dim(pn + " " + m["name"], "shaft stub dia", m["shaft_d"], "1.48-1.50", "datasheet", src + " T-mount")
    dim(pn + " " + m["name"], "base screws", "4 x M2 on dia %.1f" % m["base_pcd"], "+-0.15", "UNCONFIRMED: '12 x 12' read as a 12 mm circle", src)
    dim(pn + " " + m["name"], "bell-face screws", "2 x M2 on %.1f" % m["bell_holes"], "+-0.1", "UNCONFIRMED: measure (G1)", src)
    dim(pn + " " + m["name"], "leads", "3 x %d AWG, %.0f mm, OD %.1f (est.)" % (m["lead_awg"], m["lead_len"], m["lead_od"]), "-", "datasheet gauge/length; exit angle UNCONFIRMED", src + "; R6 10 #13")
    dim(pn + " " + m["name"], "base dia / gap mounting face to bell edge", "20.0 / 2.0", "base <= bell OD; gap 1.5-3", "est.: measure (G1 #12)", "R6 10 #12")
    dim(pn + " " + m["name"], "mass with leads", m["mass"], "-", "datasheet", src)


def motor(pn="BP-50", worst=True, leads=True, lead_stub=6.0, angle_leads=0.0):
    """Motor body (base + stator + bell as one cylinder of the bell OD), shaft stub and the three leads as they leave
    (a short radial stub of lead_stub mm, then up). worst=True: bell OD and stub at their largest (R6 10 #1, #4).
    Source: R6 4.1 / 4.2 (sizes), R6 10 (what is measured), architecture 3.4 (the leads go up through the hat's slot at 0 deg)."""
    m = MOTORS[pn]
    od = m["od_worst"] if worst else m["od"]
    stub = m["stub_worst"] if worst else m["stub"]
    H = m["H"]
    gap, base_d = m.get("base_gap", 2.0), m.get("base_d", 20.0)      # R6 10 #12: base <= bell OD, gap 1.5 to 3 (est.)
    base = cq.Solid.makeCylinder(base_d / 2, gap, V(0, 0, -gap), V(0, 0, 1))
    bell = cq.Solid.makeCylinder(od / 2, H - gap, V(0, 0, -H), V(0, 0, 1))
    shaft = cq.Solid.makeCylinder(m["shaft_d"] / 2, stub, V(0, 0, -H - stub), V(0, 0, 1))
    parts = [base.fuse(bell).clean(), shaft]
    if leads:
        d = m["lead_od"]
        # three leads side by side (tangential), radially out of the base under the mounting face to r 12.5,
        # then up through the hat's lead slot (leads_up)
        parts.append(cq.Solid.makeBox(12.5 - base_d / 2 + 0.2, 3 * d, d, V(base_d / 2 - 0.2, -1.5 * d, -gap + 0.2)))
    s = cq.Compound.makeCompound(parts)
    return s.rotate(V(0, 0, 0), V(0, 0, 1), angle_leads) if angle_leads else s


def leads_up(pn="BP-50", r=11.8, z_from=0.0, z_to=6.0, angle=0.0):
    """The three leads standing up through the hat's lead slot (a flat bundle 3 x OD wide, tangential), from the
    mounting face up to z_to (local frame). Source: architecture 3.4 lead slot 4.6 wide at 0 deg, r 8 to 15."""
    m = MOTORS[pn]
    d = m["lead_od"]
    b = cq.Solid.makeBox(d, 3 * d, z_to - z_from, V(r - d / 2, -1.5 * d, z_from))
    return b.rotate(V(0, 0, 0), V(0, 0, 1), angle) if angle else b
