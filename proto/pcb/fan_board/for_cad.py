#!/usr/bin/env python3
"""Write for_cad/P1_M-E02_fan-board_outline.txt (outline, holes, notches, connector mouths, tallest parts) and copy the
released STEP to proto/pcb/for_cad/. Host Python; run after the release (needs fab/*.step and reports/layout_check.txt)."""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import placement as PL
OUT = os.path.join(HERE, "..", "for_cad")
os.makedirs(OUT, exist_ok=True)
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
L = []
L.append("PanHalo P1 fan board M-E02, revision 1, 28 November 2026 (written by proto/pcb/fan_board/for_cad.py)")
L.append("Frame: CAD frame of the design definition: mm from the lid's axis, +x at 0 deg, +y = back of the lid; board")
L.append("underside at z 30.6, top at z 31.6 (1.0 mm FR-4, +-10 %). The STEP (P1_M-E02_fan-board.step) has its origin at the")
L.append("outline box's bottom-left corner = CAD (-24.843, -25.000) (notch N4 cuts the circle's leftmost point away),")
L.append("z 0 = the board's underside; its board body is the dielectric only. CAD = STEP + (-24.843, -25.000, 30.6).")
L.append("")
L.append("B-0 RESOLVED (brief 10.10 item 1; full table at the top of proto/pcb/board_interfaces.md): NO socket and no plug under")
L.append("the board. J4, J5, J6 are PicoBlade side-entry sockets on the TOP face; their plugs mate horizontally on the top face;")
L.append("J5's wires go down through notch N3, J6's through notch N4, J4's rise into the head's front kidney slot. J7 deleted.")
L.append("")
L.append("OUTLINE: circle r 25.0 with notches N4 (x < -24.0, |y| < 2.8), N2 (chord at r 23.5 between 231 and 239 deg),")
L.append("N3 (x 11.4 to 19.2, below y -15.4); inner lead slot x 8.0 to 17.0, y -2.4 to 2.8. Exact pieces from build_board.outline_path():")
import importlib
try:
    import build_board  # noqa (needs pcbnew: not on the host) 
except Exception:
    build_board = None
L.append("  (see build_board.py outline_path; arcs r 25 between the notch corners)")
L.append("")
L.append("HOLES: 3 x dia 3.4 plated (ground), pad dia 6.2 both faces, at r 21.0: " +
         ", ".join(f"{a} deg ({PL.FIXED[h][0]:.2f}, {PL.FIXED[h][1]:.2f})" for h, a in PL.HOLES.items()))
L.append("")
L.append("CONNECTORS (top face; computed from the board file's pads):")
import math


def _unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    return dx / n, dy / n


def _dir(u):
    return {(0, 1): "+y", (0, -1): "-y", (1, 0): "+x", (-1, 0): "-x"}.get((round(u[0]), round(u[1])), f"({u[0]:.2f}, {u[1]:.2f})")


def wago_entry(ref):
    """Each pole has a long pad (centre 4.0 from the body centre, on the wire-entry side) and a short pad (5.25 on the
    other side): the entry direction runs from the short pad to the long pad; the entry face is 6.55 from the centre."""
    p = d["parts"][ref]
    c = p["xy"]
    pole1 = sorted((q["xy"] for q in p["pads"] if q["num"] == "1"), key=lambda q: math.dist(q, c))
    u = _unit(pole1[1], pole1[0])
    out = []
    for n in sorted({q["num"] for q in p["pads"]}):
        lp = min((q["xy"] for q in p["pads"] if q["num"] == n), key=lambda q: math.dist(q, c))
        out.append((lp[0] + 2.55 * u[0], lp[1] + 2.55 * u[1]))
    e = (c[0] + 6.55 * u[0], c[1] + 6.55 * u[1])
    return e, u, out


def pico_mouth(ref):
    p = d["parts"][ref]
    c = p["xy"]
    sig = [q["xy"] for q in p["pads"] if q["num"].isdigit() and q["num"] not in ("MP",)]
    sx = sum(q[0] for q in sig) / len(sig); sy = sum(q[1] for q in sig) / len(sig)
    u = _unit((sx, sy), c)
    return (c[0] + 2.6 * u[0], c[1] + 2.6 * u[1]), u


MOUTH = {}
for ref, txt in (("J1", "WAGO 2060-453 motor (poles 1-3 = MOT_U, MOT_V, MOT_W)"), ("J2", "WAGO 2060-452 supply (pole 1 +, pole 2 -)"),
                 ("J3", "WAGO 2060-452 thermostat (pole 1 TSTAT_OUT, pole 2 VM)")):
    e, u, xs = wago_entry(ref)
    p = d["parts"][ref]
    L.append(f"  {ref}: {txt}; body centre ({p['xy'][0]:.2f}, {p['xy'][1]:.2f}), KiCad rotation {p['rot']:.0f}; wire entries "
             f"face {_dir(u)}; entry face through ({e[0]:.2f}, {e[1]:.2f}); wire entry points (pole 1 first) "
             + ", ".join(f"({x:.2f}, {y:.2f})" for x, y in xs))
for ref, txt in (("J4", "PicoBlade 53261-0671 head cable (6)"), ("J5", "PicoBlade 53261-0571 drum cable (5)"),
                 ("J6", "PicoBlade 53261-0271 exhaust probe (2)")):
    m, u = pico_mouth(ref)
    MOUTH[ref] = m
    p = d["parts"][ref]
    pin1 = next(q["xy"] for q in p["pads"] if q["num"] == "1")
    L.append(f"  {ref}: {txt}; footprint centre ({p['xy'][0]:.2f}, {p['xy'][1]:.2f}), KiCad rotation {p['rot']:.0f}; mouth centre "
             f"({m[0]:.2f}, {m[1]:.2f}) facing {_dir(u)}; pin 1 pad at ({pin1[0]:.2f}, {pin1[1]:.2f})")
L.append("")
L.append("HEIGHTS (from each part's 3D model; reports/layout_check.txt):")
LC = os.path.join(HERE, "reports", "layout_check.txt")
if not os.path.exists(LC):
    sys.exit("reports/layout_check.txt missing: run check_layout.py first")
for line in open(LC):
    if line.startswith("tallest") or line.startswith("underside keep-outs") or line.startswith("RESULT"):
        L.append("  " + line.strip())
L.append("  Limits: top 4.5 (0.8 to the foil under the head's floor at z 36.9), underside 3.4 and only on r 15.5 to 24.3.")
L.append("  Underside parts lie outside the thermostat sector (44-106 deg), the posts and the pilasters, and leave free the")
L.append("  cable band r 15-18 from 176 to 292 deg and r 17-26 from 280 to 302 deg.")
L.append("")
L.append("BARE COPPER on the underside: r 4.0 to 14.5 (on the hat's 0.5 thermal pad); every via in it tented.")
open(os.path.join(OUT, "P1_M-E02_fan-board_outline.txt"), "w").write("\n".join(L) + "\n")
step = os.path.join(HERE, "fab", "P1_M-E02_fan-board.step")
if os.path.exists(step):
    shutil.copy(step, os.path.join(OUT, "P1_M-E02_fan-board.step"))
print("\n".join(L))
