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

res = []
for b, (d, fn) in PCB.items():
    fps = footprints(os.path.join(BM.PCB, d, fn))
    p = boards.head_board() if b == "E1" else boards.fan_board()
    # KiCad -> CAD: find the offset from one part (CPL centre of the board)
    cpl, bom = BM.read_csv(b)
    cx, cy = BM.BOARDS[b]["centre"]
    # calibrate: CAD = (kx - ox, oy - ky); use the mean over all parts of CPL vs KiCad 'at'
    ox = sum(fps[r]["x"] - (float(cpl[r]["Mid X"]) - cx) for r in cpl if r in fps) / len(cpl)
    oy = sum(fps[r]["y"] + (float(cpl[r]["Mid Y"]) - cy) for r in cpl if r in fps) / len(cpl)
    print(b, "KiCad origin of the board centre: (%.3f, %.3f)" % (ox, oy))
    for s in p.subs[1:]:
        i = s["info"]; ref, fp = i["ref"], i["fp"]
        if not (fp.startswith(("SOT", "TPS2596", "D_SMA", "SW_", "VSON", "VQFN", "Texas", "QFN", "TI_", "TPS61088")) ):
            continue
        f = fps[ref]
        pads = [(n, *world(f, px, py)) for n, px, py in f["pads"]]
        pads = [(n, wx - ox, oy - wy) for n, wx, wy in pads]
        named = [q for q in pads if q[0]]
        xs = [q[1] for q in named]; ys = [q[2] for q in named]
        pad_span = (max(xs) - min(xs), max(ys) - min(ys))
        bb = s["shape"].BoundingBox()
        body = s["pieces"][0][0].BoundingBox()
        leads = [x for x, c in s["pieces"][1:] if c == BM.TIN]
        row = "%s %-5s %-28s %-3s rot %6.1f  pads span x %.2f y %.2f | drawn box x %.2f y %.2f, body x %.2f y %.2f" % (
            b, ref, fp[:28], i["face"][:3], f["rot"], pad_span[0], pad_span[1], bb.xlen, bb.ylen, body.xlen, body.ylen)
        flag = []
        # leads direction: pads spread mostly along one axis for gull wings
        if fp.startswith(("SOT", "TPS2596")):
            pads_along_x = pad_span[0] > pad_span[1]
            drawn_along_x = bb.xlen - body.xlen > bb.ylen - body.ylen
            if pads_along_x != drawn_along_x:
                flag.append("LEADS TURNED 90")
            # single lead side for 3-lead parts
            if fp in ("SOT-23", "SOT-323_SC-70"):
                p3 = [q for q in named if q[0] == "3"][0]
                cxp, cyp = (bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2
                lead_c = [l.Center() for l in leads]
                # the single drawn lead: the one alone on its side
                axis = 0 if drawn_along_x else 1
                side = [((lc.x - cxp) if axis == 0 else (lc.y - cyp)) for lc in lead_c]
                pos = [v for v in side if v > 0]; neg = [v for v in side if v < 0]
                single_sign = 1 if len(pos) == 1 else -1
                p3_sign = 1 if ((p3[1] - cxp) if axis == 0 else (p3[2] - cyp)) > 0 else -1
                if single_sign != p3_sign:
                    flag.append("SINGLE LEAD ON THE WRONG SIDE (pad 3 at %.2f, %.2f)" % (p3[1], p3[2]))
        if fp == "D_SMA":
            p1 = [q for q in named if q[0] == "1"][0]
            band = [x for x, c in s["pieces"] if x.BoundingBox().zlen < 0.05]
            bc = band[0].Center() if band else None
            cxp, cyp = (bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2
            if bc is not None:
                same = ((bc.x - cxp) * (p1[1] - cxp) + (bc.y - cyp) * (p1[2] - cyp)) > 0
                row += " | band at (%.2f, %.2f), pad 1 (cathode) at (%.2f, %.2f)" % (bc.x, bc.y, p1[1], p1[2])
                if not same:
                    flag.append("CATHODE BAND ON THE ANODE SIDE")
        if fp.startswith(("VSON", "VQFN", "Texas", "QFN", "TI_", "TPS61088")):
            # body aspect vs pad field aspect
            if abs(body.xlen - body.ylen) > 0.3 and abs(pad_span[0] - pad_span[1]) > 0.3 and (body.xlen - body.ylen) * (pad_span[0] - pad_span[1]) < 0:
                flag.append("BODY TURNED 90")
        print(row, " ".join(flag))
        res.append((b, ref, flag))
print("FLAGGED:", [r for r in res if r[2]])
