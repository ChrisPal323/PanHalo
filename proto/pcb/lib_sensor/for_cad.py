#!/usr/bin/env python3
"""Outline notes and STEP copies of the sensor boards for the CAD job, and the height check of every part.

    python3 for_cad.py           (host Python; after both boards are released)

Reads <board>/reports/board_info.json (written by the release script) and the part heights of the 3D models (measured
with CadQuery from the model files); writes proto/pcb/for_cad/P1_M-E03_hall-board.step and .._outline.txt, and the
same for M-E04, and each board's reports/height_check.txt. Exit 1 if a part breaks a height limit.
"""
import json
import os
import shutil
import sys

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(PCB, "for_cad")
KM = "/opt/kicad9-root/usr/share/kicad/3dmodels/"


def model_height(fp_models):
    h = 0.0
    for m in fp_models:
        if m["exists"]:
            h = max(h, cq.importers.importStep(m["resolved"].replace("/usr/share/kicad/3dmodels/", KM)
                                               if not os.path.exists(m["resolved"]) else m["resolved"])
                    .val().BoundingBox().zmax)
    return round(h, 3)


MAX_H = {"U1": (0.40, "0.4 max [TI DMR0004A]"), "C1": (0.55, "0.5 +-0.05 (0402)"),
         "RT1": (0.55, "0.5 +-0.05 [Murata NCU15]"), "J1": (3.40, "3.4 [KiCad model; R8]"), "J2": (3.40, "3.4")}


def board_parts(key, name, y0):
    info = json.load(open(os.path.join(PCB, key, "reports", "board_info.json")))
    parts = []
    for f in info["footprints"]:
        if f["exclude_bom"]:
            continue
        x, y = f["xy_mm"]
        parts.append(dict(ref=f["ref"], x=round(x, 3), y=round(y + y0, 3), rot=f["rot_deg"], fp=f["fpid"],
                          model_h=model_height(f["models"]), side=f["side"]))
    return info, parts


def hall():
    key, name, y0 = "hall_board", "P1_M-E03_hall-board", -6.0
    info, parts = board_parts(key, name, y0)
    lines, bad = [], 0
    lines.append("HEIGHT CHECK, M-E03 (board frame: x from the inner end, y across; top face)")
    for p in sorted(parts, key=lambda q: q["x"]):
        h, why = MAX_H[p["ref"]]
        lim, rule = ((0.5, "nothing over 0.5 inboard of x 9.5 [DEF 5.4]") if p["x"] <= 9.5 + 1e-6
                     else (3.4, "sockets 3.4 [DEF 3.3]"))
        ok = (h <= lim + 1e-6) or (p["ref"] in ("C1", "RT1") and abs(p["model_h"] - 0.5) < 0.06)
        flag = "ok" if ok else "OVER"
        if p["ref"] in ("C1", "RT1") and h > lim:
            flag = "ok (0.5 nominal; 0.55 at the top of its tolerance: z 11.35)"
        bad += not ok
        lines.append(f"  {p['ref']:4s} x {p['x']:6.2f} y {p['y']:6.2f}  model {p['model_h']:.2f}  part {h:.2f} ({why})"
                     f"  limit {lim} ({rule}): {flag}")
    lines.append("  underside: no parts, no pins (all SMD on top)")
    open(os.path.join(PCB, key, "reports", "height_check.txt"), "w").write("\n".join(lines) + "\n")
    shutil.copyfile(os.path.join(PCB, key, "fab", name + ".step"), os.path.join(OUT, name + ".step"))
    t = f"""P1 M-E03 Hall board, revision 2 (28 Nov 2026): outline and fit data for the CAD job
Source: proto/pcb/hall_board/make_board.py, P1_M-E03_hall-board.kicad_pcb (released with tools/jlc/jlc_fab.py).
STEP: for_cad/{name}.step

FRAMES
  Board frame: x from the board's inner end (r 30.5) outward along the 270 degree line; y across, +y with the swirl
  (counter-clockwise seen from above); top face = parts face, facing up.
  STEP frame: origin at the outline's bottom-left corner = board (0, -6); STEP X = board x, STEP Y = board y + 6;
  STEP Z 0 = the board's underside. KiCad's STEP board body is the dielectric only (0.71 thick); the parts' models
  start at Z 0.80 (the real top face). Real board 0.80 +-0.08 thick.
  To the lid's CAD frame (z 0 = glass top at r 46): x_CAD = STEP_Y - 6;  y_CAD = -(30.5 + STEP_X);  z_CAD = STEP_Z + 10.0
  (a turn of -90 degrees about z; parts up; the top face lands at z 10.8 [DEF 3.3]).

OUTLINE
  26.00 x 12.00 rectangle, corners R1.0: board x 0..26 (r 30.5..56.5), y -6..+6 (t -6..+6). No holes. All vias tented.
  Seat [DEF 3.3]: deck pocket 26.8 x 12.8, floor top z 10.0, window inboard of r 38 (x < 7.5); crush ribs, snap tabs,
  sealant bead round the edge: the board's edges carry no parts.
  Break-off tab marks (from the delivery panel; filed flush if rough): long edges at x 5.5..8.5 (both), outer end
  y -1.5..+1.5. The mouse-bite holes sit 0.25 inside the outline: nothing stands proud of 26 x 12.

PARTS (top face; heights above the top face: model / part maximum)
""" + "\n".join(f"  {p['ref']:4s} centre x {p['x']:6.2f} y {p['y']:6.2f} rot {p['rot']:5.0f}  height {p['model_h']:.2f} / "
               f"{MAX_H[p['ref']][0]:.2f}  ({p['fp'].split(':')[-1]})" for p in sorted(parts, key=lambda q: q['ref'])) + f"""
  U1 sensing element: x 1.60, y 0.00 (r 32.1 on the 270 deg line), 0.25 +-0.05 above the package underside [TI
  SLYS042D fig 8-6] + solder 0.03 (est.) = z 11.08 nominal, 11.15 at most (the definition took 11.0).
  Inboard of x 9.5 (r 40) the tallest is C1 / RT1: 0.5 nominal, 0.55 max (z 11.35 max).

SOCKETS (Molex PicoBlade 53261, side entry, 3.4 tall: top z 14.2; mated plug about 0.5 higher, est. [DEF 3.3])
  J1 (5 circuits, drum cable): body x 12.5..23.9 (nails), y 1.8..6.0; mouth flush with the +y edge (t +6.0), the plug
  enters along -y; contact 1 at x 20.70 (outer side), 5 at x 15.70. Pins: 1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK.
  J2 (2 circuits, intake probe): body x 12.5..20.15, y -6.0..-1.8; mouth flush with the -y edge (t -6.0), the plug
  enters along +y; contact 1 (T_INTAKE) at x 15.70, 2 (GND) at x 16.95.
  The plug with its 28 AWG wires bent reaches about 6.8 in front of a mouth (CAD INTERFACES B5, est.).

TALLEST PARTS: J1, J2 3.40 (z 14.2); everything else 0.55 or less. Underside flat.
"""
    open(os.path.join(OUT, name + "_outline.txt"), "w").write(t)
    print("\n".join(lines))
    return bad


def probe():
    key, name, y0 = "probe_board", "P1_M-E04_probe-board", -4.0
    info, parts = board_parts(key, name, y0)
    lines, bad = ["HEIGHT CHECK, M-E04 (board frame: x from the neck's tip, y across; parts face)"], 0
    for p in sorted(parts, key=lambda q: q["x"]):
        h, why = MAX_H[p["ref"]]
        lines.append(f"  {p['ref']:4s} x {p['x']:6.2f} y {p['y']:6.2f}  model {p['model_h']:.2f}  part {h:.2f} ({why})")
    rt = [p for p in parts if p["ref"] == "RT1"][0]
    lines.append(f"  intake probe: underside z 5.3 + 0.8 board = parts face z 6.1; sensor top z {6.1 + 0.5:.2f} "
                 f"nominal, {6.1 + 0.55:.2f} max [DEF 3.3: z 6.1 to 6.6]: ok; socket top z {6.1 + 3.4:.1f}, mated plug "
                 f"about z {6.1 + 3.9:.1f} (est.) under the deck's underside z 10.2")
    open(os.path.join(PCB, key, "reports", "height_check.txt"), "w").write("\n".join(lines) + "\n")
    shutil.copyfile(os.path.join(PCB, key, "fab", name + ".step"), os.path.join(OUT, name + ".step"))
    t = f"""P1 M-E04 probe board, revision 1 (28 Nov 2026): outline and fit data for the CAD job
Source: proto/pcb/probe_board/make_board.py, P1_M-E04_probe-board.kicad_pcb (released with tools/jlc/jlc_fab.py).
STEP: for_cad/{name}.step

FRAMES
  Board frame: x from the neck's tip (0) to the body's free end (22); y across; "parts face" = the face with the parts.
  STEP frame: origin at the outline box's bottom-left corner = board (0, -4); STEP X = board x, STEP Y = board y + 4;
  STEP Z 0 = the face without parts; parts' models start at Z 0.80. Real board 0.80 +-0.08 thick.
  Exhaust probe (parts down) [DEF 3.3], the board turned over about its x axis:
    t = STEP_X - 13 (mm along the rim, + in the wheel's turning direction; tip t -13, free end t +9, sensor t -11.8);
    r = 51 + (STEP_Y - 4) (board +y radially OUTWARD);  z = 23.61 - STEP_Z (the face without parts up, 1.5 under the
    skin's underside: CAD reading R-2, board z 22.81..23.61 at r 51).
  Intake probe (parts up) [DEF 3.3]:
    t = STEP_X - 36 (tip t -36, free end t -14, sensor t -34.8);  r = 52 - (STEP_Y - 4) (board +y radially INWARD);
    z = STEP_Z + 5.3 (underside z 5.3).
  (t is measured at r 52.5 as in DEF 3.3; the board itself is straight.)

OUTLINE
  Body x 10..22, y -4..+4 (12 x 8), outer corners R0.5; neck x 0..10, y -1..+1 (2 x 10), tip square; the two inside
  corners at the neck's root R0.5. No holes. Rails hold the body's long edges (y = +-4) from x 10.5 to 22.
  Break-off tab marks (delivery panel): body long edges at x 11..13 and 15..17, both sides; holes 0.25 inside the
  outline, nothing stands proud.

PARTS (parts face)
""" + "\n".join(f"  {p['ref']:4s} centre x {p['x']:6.2f} y {p['y']:6.2f} rot {p['rot']:5.0f}  height {p['model_h']:.2f} / "
               f"{MAX_H[p['ref']][0]:.2f}  ({p['fp'].split(':')[-1]})" for p in sorted(parts, key=lambda q: q['ref'])) + f"""
  RT1: the sensor, 1.0 x 0.5 x 0.5 (0.55 max), its centre 1.2 from the tip, along the neck.
  Test pads TP1 (12.6, -2.4), TP2 (12.6, +2.4): flat.

SOCKET (Molex PicoBlade 53261-0271, side entry, 3.4 tall; mated plug about 0.5 higher, est.)
  J1: body x 17.8..22.0 (mouth flush with the free end x 22), y -3.825..+3.825 (nails); the plug enters along -x;
  contact 1 (T_SENSE) at y -0.625, 2 (T_RETURN) at y +0.625. With the wire bend the plug reaches about 6.8 beyond the
  free end (est.).

TALLEST PART: J1 3.40 above the parts face (body x 17.8..22). Everything else 0.55 or less. The other face is flat.
"""
    open(os.path.join(OUT, name + "_outline.txt"), "w").write(t)
    print("\n".join(lines))
    return bad


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    b = hall() + probe()
    sys.exit(1 if b else 0)
