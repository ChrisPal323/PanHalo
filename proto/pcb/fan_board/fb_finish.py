"""M-E02 silkscreen (kpython build_board.py finish): references hidden (the plots and README name the parts), every
connector and its pin 1 or polarity, every test pad and fall-back pad, JP1, the board's name, revision and date.
Each label goes to the nearest spot (spiral search) where its real outline keeps clear of pads, holes, the edge and
other silk; footprint silk that DRC still finds over pads or other silk is moved to the fabrication layer."""
import json, math, os, subprocess
import pcbnew
import fb_silk
HERE = os.path.dirname(os.path.abspath(__file__))
TP_TEXT = {"TP1": "VBAT", "TP2": "9V", "TP3": "9VF", "TP4": "VM", "TP5": "GND", "TP6": "GND", "TP7": "3V3",
           "TP8": "AVDD", "TP9": "SDA", "TP10": "SCL", "TP11": "FG", "TP12": "SPD", "TP13": "DRVOFF", "TP14": "SOX",
           "TP15": "EFEN", "TP16": "HALL", "TP17": "BUCK", "TP18": "TEST"}
P_TEXT = {"P1": "U", "P2": "V", "P3": "W", "P4": "VM", "P5": "G", "P6": "SPD"}


def finish(pcb_path):
    import build_board
    fb_silk.BOARD = build_board.board_shape()
    b = pcbnew.LoadBoard(pcb_path)
    pos = {fp.GetReference(): (fb_silk.BF(fp.GetPosition()), "B" if fp.GetLayer() == pcbnew.B_Cu else "F") for fp in b.GetFootprints()}
    def pad(ref, num):
        fp = b.FindFootprintByReference(ref)
        return [fb_silk.BF(p.GetPosition()) for p in fp.Pads() if p.GetNumber() == num][0]
    GRID = [(gx, gy) for gx in range(-21, 22, 6) for gy in range(-21, 22, 6) if 15.5 < math.hypot(gx, gy) < 22.5]
    labels = [
        ("J1", [(10.4, 18.6), (10.3, 1.6), (18.0, 10.4), (3.0, 10.4)], None, "F", 0), ("1", pad("J1", "1")[0], 2.2, "F", 0),
        ("J2 SUPPLY", -0.1, 22.0, "F", 0), ("+", -2.1, 20.0, "F", 0), ("-", 1.9, 20.0, "F", 0),
        ("J3", [(-10.8, -18.0), (-16.0, -10.0), (-10.8, -1.8), (-5.6, -10.0)], None, "F", 0),
        ("J4 HEAD", [(4.0, -9.4), (4.0, -18.0)], None, "F", 0), ("1", pad("J4", "1")[0] - 0.9, pad("J4", "1")[1] + 1.4, "F", 0),
        ("J5 DRUM", [(15.3, -3.0), (21.5, -7.5), (15.3, -11.5)], None, "F", 0), ("1", pad("J5", "1")[0] - 0.9, pad("J5", "1")[1] + 1.4, "F", 0),
        ("J6", [(-16.3, 5.0), (-16.3, -5.0), (-20.5, 4.0), (-20.5, -4.0)], None, "F", 0), ("1", pad("J6", "1")[0] + 1.3, pad("J6", "1")[1] + 0.8, "F", 0),
        ("ESC", [(pos["JP1"][0][0] + dx, pos["JP1"][0][1] + dy) for dx, dy in ((0, -2.0), (0, 2.0), (-2.0, 0), (2.0, 0))], None, "F", 0),
        ("M-E02 rev 1", GRID, None, "B", 0), ("2026-11-28", GRID, None, "B", 0),
        ("ESC PADS", 14.0, 17.5, "B", 0),
    ]
    for ref, txt in list(TP_TEXT.items()) + list(P_TEXT.items()):
        if ref in pos:
            (x, y), side = pos[ref]
            r = math.hypot(x, y) or 1.0
            labels.append((txt, x * (r - 2.4) / r, y * (r - 2.4) / r, side, 0))
    log = fb_silk.run(b, labels)
    pcbnew.SaveBoard(pcb_path, b)
    for rnd in range(3):
        out = os.path.join(HERE, "reports", "drc_silk.json")
        subprocess.run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-all", "-o", out, pcb_path], capture_output=True)
        d = json.load(open(out))
        b = pcbnew.LoadBoard(pcb_path)
        moved = 0
        for v in d["violations"]:
            if v["type"] not in ("silk_overlap", "silk_over_copper", "silk_edge_clearance", "text_height", "text_thickness"):
                continue
            for it in v["items"]:
                item = b.GetItem(pcbnew.KIID(it["uuid"]))
                if item is None or item.GetLayer() not in (pcbnew.F_SilkS, pcbnew.B_SilkS):
                    continue
                if item.GetParentFootprint() is not None:
                    item.SetLayer(pcbnew.F_Fab if item.GetLayer() == pcbnew.F_SilkS else pcbnew.B_Fab)
                    moved += 1
                    log.append(f"round {rnd}: footprint silk of {item.GetParentFootprint().GetReference()} moved to Fab ({v['type']})")
        pcbnew.SaveBoard(pcb_path, b)
        if not moved:
            break
    open(os.path.join(HERE, "reports", "silk_log.txt"), "w").write("\n".join(log) + "\n")
    print("silk:", len(log), "log lines;", "; ".join(l for l in log if "NOT PLACED" in l))
