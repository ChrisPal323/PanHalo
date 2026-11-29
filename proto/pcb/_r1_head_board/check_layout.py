#!/usr/bin/env python3
"""Mechanical layout checks of the head board, revision B, on reports/board_dump.json
(run with kpython: shapely comes with KiKit in the chroot).

Rules (INTERFACES.md section 3, DESIGN.md section 9; CAD frame, seen from the top):
  - courtyards of parts on the same side do not overlap;
  - courtyards inside the outline (Ø82 disc with a flat at y +40.6), except the USB-C, which overhangs by design;
  - holes: top, no part within r 4.0 (M3 head and washer); bottom, none within r 4.5 (the shell's Ø8 post);
  - bottom: pack strip |y| < 11 (x -40 .. +41): no part except TH1;
  - bottom: J1's plug and the approach of the battery leads to its wire face (x 4 .. 22.5, y 11 .. 21.3): no part;
  - top: button cap (r < 22.6): only SW1 and flat test pads;
  - top: light ring (r > 38.4): only the LEDs (0.8 mm tall or less);
  - through-hole pads: their tails stand 1.8 mm above the top face, so on the top side they must lie at
    r 23.3 .. 37.7 (under the fixed top cap, 0.6 mm clearance), and no part of the other side may sit on them;
  - the module's antenna keep-out (x +-9.5, y < -33.55): no other part, either side.
  Under the light ring (r > 38.4) only LEDs and 0603 resistors (0.55 mm or less) are allowed.
    kpython check_layout.py          (exit 1 on a finding)"""
import json
import math
import os
import sys

from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
HOLES = [(37 * math.cos(math.radians(t)), 37 * math.sin(math.radians(t))) for t in (60, 120, 240, 300)]
outline = Point(0, 0).buffer(41.0, 512).intersection(box(-50, -50, 50, 40.6))
bad = []
polys = {}
for fp in d["footprints"]:
    if not fp["courtyard"]:
        continue
    pg = unary_union([Polygon(p) for p in fp["courtyard"] if len(p) >= 3]).buffer(0)
    polys[fp["ref"]] = (fp["side"], pg, fp)
refs = sorted(polys)
for i, a in enumerate(refs):
    for b in refs[i + 1:]:
        sa, pa, _ = polys[a]
        sb, pb, _ = polys[b]
        if a.startswith("H") or b.startswith("H"):
            continue
        if sa == sb and pa.intersection(pb).area > 0.005:
            bad.append(f"courtyard overlap {a} / {b} ({sa}), {pa.intersection(pb).area:.2f} mm2")
strip = box(-40, -11, 41, 11)
plug = box(4.0, 11.0, 22.5, 20.95)
cap = Point(0, 0).buffer(22.6, 256)
ring = Point(0, 0).buffer(60, 64).difference(Point(0, 0).buffer(38.4, 256))
ant = box(-9.5, -45, 9.5, -33.55)
for ref, (side, pg, fp) in polys.items():
    if ref.startswith("H"):
        continue
    if ref not in ("J4", "U1") and not pg.within(outline.buffer(0.05)):
        bad.append(f"{ref}: courtyard beyond the board edge ({pg.difference(outline).area:.2f} mm2)")
    for hx, hy in HOLES:
        r = 4.0 if side == "F" else 4.5
        if pg.intersects(Point(hx, hy).buffer(r, 64)):
            bad.append(f"{ref} ({side}): inside r {r} of the hole at ({hx:.1f}, {hy:.1f})")
    if side == "B" and ref not in ("TH1", "U1") and pg.intersects(strip):
        bad.append(f"{ref}: in the pack strip |y| < 11")
    if side == "B" and ref == "U1":
        body = box(-9.3, -39.6, 9.3, -19.25)
        if body.intersects(strip) or not body.within(outline):
            bad.append("U1 body in the pack strip or beyond the outline")
    if side == "B" and ref != "J1" and pg.intersects(plug):
        bad.append(f"{ref}: in J1's plug / battery-lead zone")
    if side == "F" and ref != "SW1" and not ref.startswith("TP") and pg.intersects(cap):
        bad.append(f"{ref}: under the button cap (r < 22.6)")
    if side == "F" and not ref.startswith(("D", "R")) and pg.intersects(ring):
        bad.append(f"{ref}: under the light ring (r > 38.4); only LEDs and 0603 resistors (0.55 mm) fit there")
    if ref != "U1" and pg.intersects(ant):
        bad.append(f"{ref} ({side}): in the module's antenna keep-out")
# through-hole pads: tails on the top side, and parts of the other side
for fp in d["footprints"]:
    for p in fp["pads"]:
        if not p["hole"] or p["drill"] < 0.5:      # skip the 0.3 mm thermal vias of U1, U2, U3
            continue
        pp = unary_union([Polygon(q) for q in p["poly"] if len(q) >= 3]).buffer(0)
        if fp["side"] == "B" and fp["ref"] != "J4":
            r_in = min(math.hypot(*c) for q in p["poly"] for c in q)
            r_out = max(math.hypot(*c) for q in p["poly"] for c in q)
            if r_in < 23.3 or r_out > 37.7:
                bad.append(f"{fp['ref']}.{p['num']}: pin tail on top at r {r_in:.1f} .. {r_out:.1f} "
                           f"(must be 23.3 .. 37.7)")
        for ref, (side, pg, f2) in polys.items():
            if ref == fp["ref"] or ref.startswith("H") or side == fp["side"]:
                continue
            if pg.intersects(pp.buffer(0.3)):
                bad.append(f"{ref} ({side}) sits on the through-hole pad {fp['ref']}.{p['num']} at "
                           f"({p['xy'][0]:.1f}, {p['xy'][1]:.1f})")
for b in bad:
    print("  " + b)
print(f"check_layout: {len(bad)} findings")
sys.exit(1 if bad else 0)
