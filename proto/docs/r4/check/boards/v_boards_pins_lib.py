"""Independent check of turn and polarity: KiCad pad positions (read from the board files) against the drawn leads.
    cd proto/cad/p1 && python3 ../../docs/r4/check/boards/v_boards_pins.py
For each gull-wing / diode / switch part: where pad 1 (and the single pad of a 3-lead part) is, in the CAD frame, and on
which side the drawn leads (or the diode's band) are."""
import os, re, sys
from math import cos, sin, radians, hypot
P1 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1); os.chdir(P1)
import boards, board_models as BM
PCB = {"E1": ("head_board", "P1_M-E01_head-board.kicad_pcb"), "E2": ("fan_board", "P1_M-E02_fan-board.kicad_pcb")}

def footprints(path):
    t = open(path).read()
    out = {}
    for m in re.finditer(r'\n\t\(footprint "([^"]+)"', t):
        j = m.start()
        k = t.find('\n\t(footprint "', j + 5)
        blk = t[j:k if k > 0 else len(t)]
        ref = re.search(r'\(property "Reference" "([^"]+)"', blk) or re.search(r'fp_text reference "([^"]+)"', blk)
        at = re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', blk)
        layer = re.search(r'\(layer "([^"]+)"\)', blk).group(1)
        pads = re.findall(r'\(pad "([^"]*)" (?:smd|thru_hole|np_thru_hole) \w+\s*\(at ([-\d.]+) ([-\d.]+)', blk)
        if ref:
            out[ref.group(1)] = dict(fp=m.group(1), x=float(at.group(1)), y=float(at.group(2)), rot=float(at.group(3) or 0), layer=layer,
                                     pads=[(n, float(px), float(py)) for n, px, py in pads])
    return out

def world(f, px, py):
    th = radians(f["rot"])
    wx = f["x"] + px * cos(th) + py * sin(th)
    wy = f["y"] - px * sin(th) + py * cos(th)
    return wx, wy

