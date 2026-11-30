"""Pictures of the independent board check (V-boards): proto/docs/r4/check/boards/png/*.png
    cd proto/cad/p1 && python3 ../../docs/r4/check/boards/v_boards_pictures.py
Red pins in the close-ups = the pad centres read from the KiCad board files (the truth for position and turn)."""
import os
import sys
from math import radians

P1 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cad", "p1"))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, P1)
sys.path.insert(0, HERE)
os.chdir(P1)
import cadquery as cq  # noqa: E402
import boards  # noqa: E402
import renders_simple as R  # noqa: E402
from lib import box  # noqa: E402
from review.r4_tools import build, picture  # noqa: E402
from v_boards_pins_lib import PCB, footprints, world, BM  # noqa: E402

PNG = os.path.join(HERE, "png")
os.makedirs(PNG, exist_ok=True)
RED = (0.95, 0.05, 0.05, 1.0)
head, fan = boards.head_board(), boards.fan_board()
H, F = R.part_items(head), R.part_items(fan)
zh, zf = 51.9, 31.6


def pad_pins(b, refs, z0, z1):
    d, fn = PCB[b]
    fps = footprints(os.path.join(BM.PCB, d, fn))
    out = []
    for r in refs:
        f = fps[r]
        for n, px, py in f["pads"]:
            if not n:
                continue
            wx, wy = world(f, px, py)
            out.append((cq.Solid.makeCylinder(0.12, z1 - z0, cq.Vector(wx - 50, 50 - wy, z0)), RED))
    return out


def sect(items, keep):
    out = []
    for s, c in items:
        try:
            x = s.intersect(keep)
            if x.Volume() > 1e-6:
                out.append((x, c))
        except Exception:  # noqa
            pass
    return out


shots = []
shots.append(picture(H, os.path.join(PNG, "vb_head_top_iso.png"), 35, -60, "V-boards: head board alone, top, as seen in a STEP viewer with the cap hidden", centre=(0, 0, zh), half_w=42))
shots.append(picture(H, os.path.join(PNG, "vb_head_top_low.png"), 12, -100, "V-boards: head board top, low angle from the cook's side (LED ring, switch, L1)", centre=(0, 5, zh + 0.5), half_w=40))
shots.append(picture(H, os.path.join(PNG, "vb_head_under_iso.png"), -35, 120, "V-boards: head board from below and behind (USB-C, WAGO J2/J3, D20, module U1, J5)", centre=(0, 0, zh - 2.5), half_w=42, below=True))
shots.append(picture(F, os.path.join(PNG, "vb_fan_top_iso.png"), 35, -60, "V-boards: fan board alone, top", centre=(0, 0, zf + 1), half_w=29))
shots.append(picture(F, os.path.join(PNG, "vb_fan_under_iso.png"), -40, 30, "V-boards: fan board from below (ENIG ring, hole pads, underside parts)", centre=(0, 0, zf - 1), half_w=29, below=True))
# turn / polarity evidence: KiCad pad centres (red pins) over the drawn parts
pins = pad_pins("E1", ["Q5", "Q6", "Q7", "Q2", "R10", "R33"], zh, zh + 1.6)
shots.append(picture(H + pins, os.path.join(PNG, "vb_head_Q5_Q7_pads.png"), 60, -90, "V-boards: head board Q5, Q6, Q7 (SC-70) with the KiCad pad centres (red pins): lone lead drawn on the wrong side",
                     centre=(8.5, 5.5, zh), half_w=5.5))
pins = pad_pins("E2", ["U3"], zf, zf + 2.2)
shots.append(picture(F + pins, os.path.join(PNG, "vb_fan_U3_pads.png"), 60, -90, "V-boards: fan board U3 TPS2596 (HSOIC-8) with the KiCad pad centres (red pins): leads drawn turned 90 deg",
                     centre=(-18.7, -8.5, zf), half_w=6))
pins = pad_pins("E2", ["Q1", "Q2", "Q3"], zf - 1.6, zf - 1.0 + 1.0)
shots.append(picture(F + pins, os.path.join(PNG, "vb_fan_Q2_pads.png"), -60, -90, "V-boards: fan board Q2 (SOT-23, underside) with the KiCad pad centres (red pins)",
                     centre=(-11.0, 19.4, zf - 0.5), half_w=4, below=True))
# the head as built (r3 head parts are the neighbours today): sections and the USB port
nb, _ = build(["puck_head", "puck_top"])
keep = [p for p in nb if p.shape is not None and p.pn not in ("M-E01",) and p.shape.BoundingBox().zmax > 38 and p.name != "usb-cover-open"]
its = [it for p in keep for it in R.part_items(p)] + H
half = box(-60, 60, 0, 60, 30, 70)            # keep y > 0
shots.append(picture(sect(its, box(-60, 60, 22.7, 60, 30, 70)), os.path.join(PNG, "vb_head_section_y22p7.png"), 0, -90,
                     "V-boards: head section at y 22.7 (through L1 and J2/J3), r3 head parts: L1 top against the cap's underside", centre=(-5, 22.7, 51), half_w=14))
shots.append(picture(sect(its, box(-60, 60, 0, 60, 30, 70)), os.path.join(PNG, "vb_head_section_y0.png"), 0, -90,
                     "V-boards: head section at y 0 (switch, button, LEDs at r 36), r3 head parts", centre=(0, 0, 50), half_w=42))
no_cover = [it for p in keep if p.pn != "M-G07" for it in R.part_items(p)] + H
shots.append(picture(no_cover, os.path.join(PNG, "vb_head_usb_open_front.png"), 5, 90, "V-boards: USB port with the cover out (r3 head): what of the board shows",
                     centre=(0, 38, 49), half_w=9))
shots.append(picture(no_cover, os.path.join(PNG, "vb_head_usb_open_angle.png"), 25, 60, "V-boards: USB port with the cover out, from above at an angle (r3 head)",
                     centre=(0, 38, 49), half_w=9))
for s in shots:
    print(s)
