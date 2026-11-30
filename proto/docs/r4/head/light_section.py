"""R4 head, light: mock-up of the tray M-G06 and of the turning envelope of the cap's light zone (foil roof, window
segments M-G08), and the smallest distance of each to every part on the head board (coloured board model, r3 position).
Run:  cd proto/docs/r4/head && python3 light_section.py      (writes light_section_results.txt)
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD); os.chdir(CAD)
import cadquery as cq
from cadquery import Vector as V

GROUPS = (0.0, 180.0, 270.0)
WHITE = (-30.0, -6.0, 6.0, 30.0)
LEDS = {0.0: (-30, -18, -6, 6, 18, 30), 180.0: (-30, -18, -6, 6, 18, 30), 270.0: (-30, -21, -6, 6, 18, 30)}   # D14 sits at 249
R_LED = 36.1
Z_BOARD = 51.9
WALL = (34.5, 35.3, 53.2)          # tray inner wall r0, r1, top z
FLOOR = (35.3, 38.2, 52.3)         # tray floor r0, r1, top z
BAFFLE = (36.9, 37.5, 53.2, 3.0)   # r0, r1, top z, half length (mm at r 36.1)
END = (35.8, 37.0)                 # end walls: from, to (degrees from the group's centre)
OPENING = (2.3, 1.6)               # floor opening round an LED: along the ring, radial
Z_ROOF = 53.5                      # underside of the foil
WIN_R, WIN_Z = 37.8, 52.6          # turning window: nothing of it inside r 37.8 below the roof, nothing below z 52.6

def sector(r0, r1, z0, z1, a0, a1):
    s = cq.Workplane("XY").circle(r1).circle(r0).extrude(z1 - z0).translate(V(0, 0, z0)).val()
    w = cq.Workplane("XY").polyline([(0, 0)] + [(60 * math.cos(math.radians(a)), 60 * math.sin(math.radians(a))) for a in
                                                 [a0 + (a1 - a0) * i / 12.0 for i in range(13)]]).close().extrude(10).translate(V(0, 0, z0 - 1)).val()
    return s.intersect(w)

def tray():
    solids = []
    for g in GROUPS:
        solids.append(sector(WALL[0], WALL[1], Z_BOARD, WALL[2], g - END[1], g + END[1]))
        fl = sector(FLOOR[0], FLOOR[1], Z_BOARD, FLOOR[2], g - END[1], g + END[1])
        for a in LEDS[g]:
            da = math.degrees(OPENING[0] / 2 / R_LED)
            fl = fl.cut(sector(R_LED - OPENING[1] / 2, R_LED + OPENING[1] / 2, Z_BOARD - 1, 54, g + a - da, g + a + da))
        solids.append(fl)
        for a in WHITE:
            db = math.degrees(BAFFLE[3] / R_LED)
            solids.append(sector(BAFFLE[0], BAFFLE[1], Z_BOARD + 0.2, BAFFLE[2], g + a - db, g + a + db))
        for sgn in (1, -1):
            a0, a1 = sorted((g + sgn * END[0], g + sgn * END[1]))
            solids.append(sector(WALL[0], BAFFLE[1], Z_BOARD, WALL[2], a0, a1))        # full height only inside r 37.5: the window block turns outside it
    out = solids[0]
    for s in solids[1:]:
        out = out.fuse(s)
    return out

def turning():
    """Everything of the cap's light zone swept all round (the cap turns): the foil roof and the window's inner block."""
    roof = cq.Workplane("XY").circle(WIN_R).circle(30.0).extrude(0.1).translate(V(0, 0, Z_ROOF)).val()
    prof = [(WIN_R, 53.6), (WIN_R, WIN_Z), (38.5, WIN_Z), (38.5, 53.6)]
    win = cq.Workplane("XZ").polyline(prof).close().revolve(360, (0, 0, 0), (0, 1, 0)).val()
    return roof.fuse(win)

def main():
    import assembly
    parts, D, _ = assembly.build(verbose=False, only=["boards"])
    board = [p for p in parts if p.pn == "M-E01"][0]
    T, U = tray(), turning()
    rows = []
    for sub in board.subs:
        nm = sub["name"]; sh = sub["shape"]; sh = sh.val() if hasattr(sh, "val") else sh
        bb = sh.BoundingBox()
        if "board" in nm or bb.zmax < Z_BOARD + 0.05:
            continue
        r = math.hypot(bb.center.x, bb.center.y)
        if r < 28.0 and "SW1" not in nm and "L1" not in nm:
            continue
        rows.append((nm, round(T.distance(sh), 3), round(U.distance(sh), 3), round(bb.zmax - Z_BOARD, 2)))
    lines = ["tray volume %.1f mm3, turning envelope checked against %d board parts" % (T.Volume(), len(rows)),
             "tray to turning envelope (foil roof, window block): %.3f mm" % T.distance(U),
             "%-22s %10s %14s %8s" % ("board part", "to tray", "to turning", "height")]
    kinds = {}
    for nm, dt, du, h in rows:
        k = "white LED" if "WHITE" in nm else "amber/red LED" if ("AMBER" in nm or "RED" in nm) else "ballast resistor" if nm.split()[0][3:].startswith("R1") and len(nm.split()[0]) >= 7 else nm
        a = kinds.setdefault(k, [99, 99, 0, 0])
        a[0], a[1], a[2], a[3] = min(a[0], dt), min(a[1], du), max(a[2], h), a[3] + 1
    for k, a in kinds.items():
        lines.append("%-22s %10.3f %14.3f %8.2f   (%d parts, smallest distance of the group)" % (k, a[0], a[1], a[2], a[3]))
    print("\n".join(lines))
    open(os.path.join(HERE, "light_section_results.txt"), "w").write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
