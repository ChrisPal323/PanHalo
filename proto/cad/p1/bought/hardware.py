"""Screws, nuts, washers, the M2 shim washers for the motor and the lock set screw (magnets, thermostat and bought
spacers are removed by brief 10.12 and 10.11: the spacers and sleeves are now the turned parts M-S01 and M-S02).

LOCAL FRAMES: screws and nuts are built in place through fits.M3 / fits.M2 (axis vertical at x, y; see
ScrewFamily.screw_solid). Here: the list of every screw joint with its length, and the solids that fits.py
does not make (shim washers, dog-point screw).

Sources: architecture r2 2.4 (BP-12, BP-58, BP-59, BP-16..19) and 2.5 (the count); lid definition 2.3 (BP-11, BP-17,
BP-50(lid)), 4.4 (the lock screw); R9 1 (ISO 10642 heads); R8 F1 (thermostat).
"""
import cadquery as cq
from cadquery import Vector as V

from . import dim

# every screw joint of P1: (joint, family, kind, length, count, thread in, key) [arch 2.5; lid 2.3]
SCREW_JOINTS = [
    ("rim: top ring to the seat ring's bosses", "M3", "csk", 10.0, 12, "M3-6H through boss and web (aluminium)", 2.0, "lid"),
    ("clamp nut lock (one fitted)", "M3", "dog", 6.0, 1, "M3-6H in a nut lump (aluminium)", 1.5, "lid"),
    ("lower drum to drum top (columns)", "M3", "button", 12.0, 4, "captive nut in each column head", 2.0, "puck"),
    ("fan board and hat to the drum top", "M3", "button", 5.0, 3, "hat posts M3 4.5 blind (aluminium), with washers", 2.0, "puck"),
    ("head shell to the neck collar", "M3", "shcs", 8.0, 4, "captive nut in the collar; washer, silicone washer, spacer M-S02", 2.5, "puck"),
    ("top ring and head board to the posts", "M2", "csk", 8.0, 4, "captive M2 nut in each post", 1.3, "puck"),
    ("motor to hat", "M2", "csk", 4.0, 4, "motor base (M2 x 5 when 0.3 mm or more of shim washers are fitted)", 1.3, "puck"),
    ("hub cup to the bell face", "M2", "csk", 3.0, 2, "bell face", 1.3, "puck"),
    ("clamp ring and wheel to the hub cup", "M2", "csk", 4.0, 3, "cup flange M2 through (aluminium)", 1.3, "puck"),
]
for j in SCREW_JOINTS:
    dim("screws", j[0], "%s x %s %s x %d" % (j[1], j[3] if j[3] else "(G1)", j[2], j[4]), "-", "standard", "arch 2.5; lid 2.3")
dim("M2 shim washers DIN 988", "motor screws", "4.5 x 2.2 x 0.1 / 0.2 / 0.3 (est.)", "-", "standard size; OD est.", "brief 10.12 item 4")
dim("BP-59 M2 countersunk hex socket", "head", "4.0 x 1.2", "3.8-4.0", "UNCONFIRMED (sold to 'DIN 7991' which starts at M3)", "arch 2.4 [FIT-35]")
dim("BP-50(lid) M3 x 6 dog point ISO 4028", "dog", "dia 1.75-2.0 x 1.5-1.75", "-", "UNCONFIRMED listing", "lid 2.3")

def spacer(od=5.0, idd=3.2, L=2.5):
    """Round unthreaded stainless spacer, base at z 0. Source: architecture 2.4 BP-58."""
    s = cq.Solid.makeCylinder(od / 2, L, V(0, 0, 0), V(0, 0, 1))
    return s.cut(cq.Solid.makeCylinder(idd / 2, L + 1, V(0, 0, -0.5), V(0, 0, 1)))


def shim(d=3.0, t=0.1):
    """DIN 988 shim washer (M2: 4.5 x 2.2, est.; M3: 6 x 3.2), base at z 0. Used under the motor's four screws [brief 10.12 item 4]."""
    od, idd = (6.0, 3.2) if d == 3.0 else (4.5, 2.2)
    return spacer(od, idd, t)


def dog_point_m3x6(worst=True):
    """ISO 4028 M3 x 6 dog point set screw, dog DOWN, top (hex socket end) at z 0, dog tip at z -6. Dog dia 2.0 x 1.75 when worst.
    Source: lid 2.3 BP-50(lid), 4.4 (lump M3-6H through, one screw fitted)."""
    dd, dl = (2.0, 1.75) if worst else (1.75, 1.5)
    body = cq.Solid.makeCylinder(1.5, 6.0 - dl, V(0, 0, -(6.0 - dl)), V(0, 0, 1))
    dog = cq.Solid.makeCylinder(dd / 2, dl, V(0, 0, -6.0), V(0, 0, 1))
    return body.fuse(dog).clean()
