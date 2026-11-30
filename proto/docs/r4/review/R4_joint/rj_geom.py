"""Review of R4_joint.md: independent geometry checks on the definition's own hub solid (built from joint/r4_joint_params.py).

    cd proto/docs/r4/review/R4_joint && python3 rj_geom.py      # about 1 to 2 minutes; writes rj_geom.out

Checks:
  G1  the plunger ball against the hub on the whole 30 deg path (free turn, ramp, track, pocket), ball as a sphere, for the
      flush setting, the "rigid" setting (half a turn in, 0.35 mm) and the boss face printed 0.3 low
  G2  the plunger body's end (dia 4.0) against the hub on the free turn, rigid setting
  G3  the hub spanner M-X06a as the definition describes it (plate 2.0, opening dia 96, notches 17 / 23 deg to r 59.3) laid
      at z 3.1: common volume with the r4 hub; lowest z at which it is free
  G4  glass height under the gasket's edge and the lip: what the gasket's thickness tolerance does to the hidden edge
"""
import os
import sys
from math import asin, cos, degrees, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
JOINT = os.path.normpath(os.path.join(HERE, "..", "..", "joint"))
sys.path.insert(0, JOINT)

import cadquery as cq  # noqa: E402
import r4_joint_mock as M  # noqa: E402
from lib import common_volume, cylinder, min_distance, polar_xy, ring, sector  # noqa: E402
from params import P, glass_top  # noqa: E402
from r4_joint_params import R4  # noqa: E402

LOG = []


def out(s=""):
    print(s)
    LOG.append(s)


hub, base, blk, _ = M.build_hub_r4()
out("r4 hub built from the definition's parameter block: valid %s, volume %.0f mm3" % (hub.isValid(), hub.Volume()))

# ------------------------------------------------------------------ G1, G2
rb, db, zb0, zb1 = R4["boss"]
pl = R4["plunger"]
Rb = pl["ball_d"] / 2.0
cases = [("flush (definition)", 0.0, 0.0), ("flush, boss face printed 0.3 low", 0.0, -0.3),
         ("rigid: half a turn in (0.35)", 0.35, 0.0), ("rigid, boss face printed 0.15 low (likely)", 0.35, -0.15)]
out("\nG1  ball (dia %.1f, free stand-out %.1f below the boss face z %.2f) against the hub, drum at its locked height" % (pl["ball_d"], pl["travel"], zb0))
out("    phi = degrees still to turn (30 = entry, 0 = locked). Clearance > 0: ball free; < 0: ball pushed in by that much")
for a in (90.0, 205.0):
    out("  block at %.0f deg" % a)
    for name, s_in, dz in cases:
        zc = zb0 - s_in + dz - pl["travel"] + Rb
        rows = []
        for k in range(0, 61):
            phi = 30.0 - 0.5 * k
            x, y = polar_xy(rb, a + phi)
            v = cq.Vertex.makeVertex(x, y, zc)
            d = min_distance(v, hub)
            inside = hub.isInside(cq.Vector(x, y, zc)) if d < 1e-9 else False
            clr = (-d if inside else d) - Rb
            rows.append((phi, clr))
        free = [c for p, c in rows if p >= 10.6]
        out("    %-44s free turn (phi 10.6 to 30): least clearance %+.2f mm at phi %.1f; on the track (phi 0.5 to 3): %+.2f; locked (phi 0): %+.2f"
            % (name, min(free), [p for p, c in rows if p >= 10.6 and c == min(free)][0],
               min(c for p, c in rows if 0.5 <= p <= 3.0), rows[-1][1]))
out("    (the definition's J10 'free tip above the ramp's edge 0.4 or more' is measured on the ball's axis only)")

out("\nG2  plunger body end (dia 4.0) against the hub, rigid setting (body end 0.35 below the boss face), free turn phi 11 to 30")
for name, dz in (("nominal print", 0.0), ("boss face 0.15 low (likely)", -0.15), ("boss face 0.3 low (worst)", -0.3)):
    zc = zb0 - 0.35 + dz
    best = 9.0
    for k in range(0, 39):
        phi = 30.0 - 0.5 * k
        x, y = polar_xy(rb, 205.0 + phi)
        body = cylinder(2.0, zc, zc + 0.3, x, y)
        cv = common_volume(body, hub)
        d = -cv if cv > 1e-6 else min_distance(body, hub)
        best = min(best, d)
    out("    %-30s least distance %+.3f mm (negative = common volume in mm3)" % (name, best))

# ------------------------------------------------------------------ G3 hub spanner as described
out("\nG3  hub spanner M-X06a as described in R4_joint 8.3 (plate 2.0, opening dia 96, notches to r 59.3, 23 deg at 90, 17 at 205 and 330)")


def spanner(z0, widths=(23.0, 17.0, 17.0), inner_w=None):
    plate = ring(48.0, 75.0, z0, z0 + 2.0)
    for i, (a, w) in enumerate(zip(R4["lug_angles"], widths)):
        plate = plate.cut(sector(47.0, 59.3, z0 - 1, z0 + 3, a, w))
        if inner_w:
            plate = plate.cut(sector(47.0, 51.8, z0 - 1, z0 + 3, a, max(w, inner_w)))
    return plate


for z0 in (3.10, 3.40, 3.70, 3.75):
    out("    plate z %.2f to %.2f: common volume with the r4 hub %.2f mm3" % (z0, z0 + 2.0, common_volume(spanner(z0), hub)))
z0 = 3.10
out("    with the notches widened to 21 deg between r 47 and 51.8 (clear of the 20 deg tongues), plate at z 3.10: %.2f mm3"
    % common_volume(spanner(z0, inner_w=21.0), hub))
out("    lug underside z %.2f: a plate resting at z 3.70 has its top at 5.70, above the lug underside, but outside the lugs' arcs" % R4["lug_z"][0])

# ------------------------------------------------------------------ G4 gasket edge and lip
out("\nG4  glass top z (design sphere R172) and the lip")
for r in (53.0, 54.0, 54.3, 55.9):
    out("    glass top at r %.1f: z %.3f" % (r, glass_top(r)))
lip_edge = glass_top(55.9) + R4["lip_gap"]
out("    lip edge z %.3f (r 55.9); gasket foot at r 54.0 z %.3f: hidden by %.3f mm at eye level" % (lip_edge, glass_top(54.0), glass_top(54.0) - lip_edge))
for dt in (0.0, 0.10, 0.28, 0.39):
    out("    hub seated %.2f higher (gasket G1 thicker / less squeezed): gasket edge visible below the lip: %.2f mm; with G1 cut to r 53.0: %.2f mm"
        % (dt, max(0.0, lip_edge + dt - glass_top(54.0)), max(0.0, lip_edge + dt - glass_top(53.0))))

with open(os.path.join(HERE, "rj_geom.out"), "w") as f:
    f.write("\n".join(LOG) + "\n")
