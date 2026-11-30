#!/usr/bin/env python3
"""Independent check of the head board's r4 parts list (round r4, brief 10.35 items 2 and 5).

Reads only the board's own files and the repository's git history. Writes nothing except its own
report text to stdout (and, with --out, to a file). Run from anywhere:

    python3 proto/pcb/head_board/tools/check_r4_parts_list.py [--out FILE]

Each row prints PASS or FAIL and the evidence. Exit code 1 if any row FAILS.
"""
import csv
import hashlib
import io
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HB = Path(__file__).resolve().parents[1]          # proto/pcb/head_board
REPO = HB.parents[2]                               # repository root
FAB = HB / "fab"
ORDER = REPO / "proto" / "order" / "JLCPCB" / "head_board"

REL = FAB / "P1_M-E01_head-board_bom_jlc.csv"
R4 = FAB / "P1_M-E01_head-board_bom_jlc_r4.csv"
FULL = FAB / "P1_M-E01_head-board_bom_full.csv"
CPL = FAB / "P1_M-E01_head-board_cpl_jlc.csv"
PCB = HB / "P1_M-E01_head-board.kicad_pcb"
NET = HB / "P1_M-E01_head-board.net"
LEDT = HB / "reports" / "led_table.csv"
NOTE = HB / "R4_PARTS_LIST_CHANGE.md"
SB = REPO / "proto" / "pcb" / "SIMPLIFIED_BUILD.md"

# The release commit of the boards (the last commit before round r4 that touched the released files).
RELEASE_COMMIT = "15ff3c4"
GERBER_SHA256 = "1d2fc4404a447e411e13f20c738eac41bf6ac69d2aa3ba2dfaf06abb3a23594e"  # SIMPLIFIED_BUILD.md 7

EXPECT_LED = {"D2", "D5", "D8", "D11", "D14", "D17"}
EXPECT_RES = {"R102", "R105", "R108", "R111", "R114", "R117"}

rows = []


def row(cid, ok, what, evidence):
    rows.append((cid, "PASS" if ok else "FAIL", what, evidence))


def refs_of(s):
    return [r.strip() for r in s.split(",") if r.strip()]


def read_jlc(path):
    raw = path.read_bytes()
    text = raw.decode("ascii")
    lines = text.split("\r\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    recs = list(csv.reader(io.StringIO("\n".join(lines))))
    return raw, lines, recs[0], recs[1:]


def sexpr_blocks(text):
    """Split the board file into top-level footprint blocks (one tab indent)."""
    out = []
    starts = [m.start() for m in re.finditer(r"^\t\(footprint ", text, re.M)]
    for i, s in enumerate(starts):
        depth = 0
        j = s + 1
        while True:
            c = text[j]
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        out.append(text[s + 1:j + 1])
    return out


def parse_fp(block):
    lib = re.match(r'\(footprint "([^"]+)"', block).group(1)
    layer = re.search(r'\n\t\t\(layer "([^"]+)"\)', block).group(1)
    at = re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', block)
    x, y = float(at.group(1)), float(at.group(2))
    rot = float(at.group(3) or 0.0)
    ref = re.search(r'\(property "Reference" "([^"]+)"', block).group(1)
    val = re.search(r'\(property "Value" "([^"]*)"', block).group(1)
    pads = []
    for m in re.finditer(r'\(pad "([^"]*)" (\w+) (\w+)\s*\(at ([-\d.]+) ([-\d.]+)(?: [-\d.]+)?\)\s*'
                         r'\(size ([-\d.]+) ([-\d.]+)\)(.*?)\n\t\t\)', block, re.S):
        net = re.search(r'\(net \d+ "([^"]*)"\)', m.group(8))
        pads.append({"num": m.group(1), "type": m.group(2), "shape": m.group(3),
                     "lx": float(m.group(4)), "ly": float(m.group(5)),
                     "w": float(m.group(6)), "h": float(m.group(7)),
                     "net": net.group(1) if net else ""})
    return {"lib": lib, "layer": layer, "x": x, "y": y, "rot": rot % 360, "ref": ref, "value": val, "pads": pads}


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)


def main():
    out_path = None
    if "--out" in sys.argv:
        out_path = Path(sys.argv[sys.argv.index("--out") + 1])

    rel_raw, rel_lines, rel_hdr, rel = read_jlc(REL)
    r4_raw, r4_lines, r4_hdr, r4 = read_jlc(R4)

    # ---- P1 format ------------------------------------------------------------------------------------
    row("P1", rel_hdr == r4_hdr and rel_raw.count(b"\r\n") == len(rel_lines) and r4_raw.count(b"\r\n") == len(r4_lines)
        and all(len(r) == 4 for r in rel + r4) and b"\n" not in r4_raw.replace(b"\r\n", b""),
        "Format: same header, 4 fields on every line, Windows line ends throughout",
        f"header {r4_hdr}; released {len(rel)} lines, r4 {len(r4)} lines (without header); CRLF only")

    # ---- P2 no reference twice -------------------------------------------------------------------------
    rel_refs = [x for r in rel for x in refs_of(r[1])]
    r4_refs = [x for r in r4 for x in refs_of(r[1])]
    d_rel = [k for k, v in Counter(rel_refs).items() if v > 1]
    d_r4 = [k for k, v in Counter(r4_refs).items() if v > 1]
    row("P2", not d_rel and not d_r4, "No reference appears twice",
        f"released {len(rel_refs)} references, duplicates {d_rel or 'none'}; r4 {len(r4_refs)}, duplicates {d_r4 or 'none'}")

    # ---- P3 every released reference once in r4, or declared dropped -----------------------------------
    note = NOTE.read_text()
    dropped = set()
    m = re.search(r"deliberately dropped[^:]*:\s*([^\n]+)", note, re.I)
    if m:
        dropped = set(re.findall(r"\b[A-Z]+\d+\b", m.group(1)))
    missing = sorted(set(rel_refs) - set(r4_refs) - dropped)
    extra = sorted(set(r4_refs) - set(rel_refs))
    row("P3", not missing and not extra,
        "Every released reference is in the r4 list exactly once (or declared dropped in the change note)",
        f"missing {missing or 'none'}; new {extra or 'none'}; declared dropped {sorted(dropped) or 'none (note drops nothing)'}")

    # ---- P4 same set as the placement file --------------------------------------------------------------
    cpl = list(csv.DictReader(io.StringIO(CPL.read_text())))
    cpl_refs = [c["Designator"] for c in cpl]
    row("P4", set(cpl_refs) == set(r4_refs) and len(cpl_refs) == len(set(cpl_refs)) == len(r4_refs) == 121,
        "r4 references = placement-file references (121)",
        f"placement file {len(cpl_refs)} rows, r4 {len(r4_refs)}; differences {sorted(set(cpl_refs) ^ set(r4_refs)) or 'none'}")

    # ---- P5 quantities ----------------------------------------------------------------------------------
    full = list(csv.DictReader(io.StringIO(FULL.read_text())))
    bad_q = [(f["Reference"], f["Qty"]) for f in full if int(f["Qty"]) != len(refs_of(f["Reference"]))]
    r4_qty = {r[3]: 0 for r in r4}
    for r in r4:
        r4_qty[r[3]] += len(refs_of(r[1]))
    row("P5", not bad_q and r4_qty.get("C2290") == 18 and r4_qty.get("C23140") == 18 and sum(r4_qty.values()) == 121,
        "Quantities: the JLC lists carry no quantity column (JLC counts the references); full list Qty = references on every line; r4 counts",
        f"full list lines with Qty != count: {bad_q or 'none'}; r4: C2290 x {r4_qty.get('C2290')}, C23140 x {r4_qty.get('C23140')}, "
        f"total {sum(r4_qty.values())}")

    # ---- P6 only the 12 references moved ---------------------------------------------------------------
    key_rel = {x: (r[0], r[2], r[3]) for r in rel for x in refs_of(r[1])}
    key_r4 = {x: (r[0], r[2], r[3]) for r in r4 for x in refs_of(r[1])}
    moved = {x for x in key_rel if key_rel[x] != key_r4.get(x)}
    row("P6", moved == EXPECT_LED | EXPECT_RES and "SW1" not in moved,
        "Only the six LEDs and their six ballasts moved (SW1 unchanged)",
        "moved: " + ", ".join(f"{x} {key_rel[x][0]}/{key_rel[x][2]} -> {key_r4[x][0]}/{key_r4[x][2]}"
                              for x in sorted(moved, key=lambda s: (s[0], int(re.sub(r'\D', '', s))))) +
        f"; SW1 {key_r4['SW1'][0]} {key_r4['SW1'][2]}")

    # ---- P7 every other line byte for byte ---------------------------------------------------------------
    rel_set = set(rel_lines[1:])
    touched = [ln for ln in r4_lines[1:] if any(x in moved for x in refs_of(next(csv.reader([ln]))[1]))]
    untouched_r4 = [ln for ln in r4_lines[1:] if ln not in touched]
    keys_moved = {key_rel[x] for x in moved} | {key_r4[x] for x in moved}   # old and new lines of the moved refs
    untouched_rel = [ln for ln in rel_lines[1:]
                     if (lambda r: (r[0], r[2], r[3]))(next(csv.reader([ln]))) not in keys_moved]
    row("P7", untouched_r4 == untouched_rel and all(ln in rel_set for ln in untouched_r4),
        "Every line without a moved reference is byte for byte the released line, same order",
        f"{len(untouched_r4)} untouched lines equal; touched r4 lines: {len(touched)} (WHITE and 33 ohm); "
        f"released lines removed: {sorted(set(r[3] for r in rel) - set(r[3] for r in r4))}")

    # ---- P8 no new part number; values and footprints of the target lines --------------------------------
    rel_by_lcsc = {(r[0], r[2], r[3]) for r in rel}
    new_keys = [r for r in r4 if (r[0], r[2], r[3]) not in rel_by_lcsc]
    full_by_lcsc = {}
    for f in full:
        full_by_lcsc.setdefault(f["LCSC"], set()).add((f["Value"], f["MPN"], f["Manufacturer"], f["JLC_Tier"], f["JLC_Rotation"]))
    row("P8", not new_keys,
        "No new part number: every r4 line's (comment, footprint, LCSC) is a released line's",
        f"new combinations: {new_keys or 'none'}; C2290 = {sorted(full_by_lcsc['C2290'])}; C23140 = {sorted(full_by_lcsc['C23140'])}")

    # ---- board file -----------------------------------------------------------------------------------
    pcb_text = PCB.read_text()
    fps = {f["ref"]: f for f in map(parse_fp, sexpr_blocks(pcb_text))}
    full_fp = {x: f["Footprint"] for f in full for x in refs_of(f["Reference"])}
    full_val = {x: (f["Value"], f["LCSC"]) for f in full for x in refs_of(f["Reference"])}

    def short(lib):
        return lib.split(":", 1)[1]

    # P9 footprint of every moved reference = footprint of the line it moved to, in all three files
    probs = []
    ev = []
    for x in sorted(moved):
        tgt_fp = key_r4[x][1]
        fb, ff, fr = short(fps[x]["lib"]), short(full_fp[x]), key_rel[x][1]
        if not (fb == ff == fr == tgt_fp):
            probs.append((x, fb, ff, fr, tgt_fp))
    for x in ["D2", "R102"]:
        ev.append(f"{x}: board {fps[x]['lib']}, full list {full_fp[x]}, released line {key_rel[x][1]}, r4 line {key_r4[x][1]}")
    row("P9", not probs,
        "Footprint of each moved reference (board file, full list, released line) = footprint of its r4 line (the placement file has no footprint column)",
        ("; ".join(ev) + "; the same for all 12") if not probs else f"mismatch {probs}")

    # P10 pad geometry of each moved part = an unchanged part of the same line (D1, R101)
    def geom(f):
        return sorted((p["num"], p["type"], p["shape"], round(p["lx"], 4), round(p["ly"], 4), p["w"], p["h"]) for p in f["pads"])
    probs = [x for x in moved if geom(fps[x]) != geom(fps["D1" if x.startswith("D") else "R101"])]
    row("P10", not probs and len(fps["D1"]["pads"]) == 2,
        "Pads of the 12 moved parts identical to D1's (LED) and R101's (resistor): number, shape, place, size",
        f"D1 pads {geom(fps['D1'])}; R101 pads {geom(fps['R101'])}; differing: {probs or 'none'}")

    # P11 wiring: LED pad 2 on +3V3, pad 1 to its own ballast; ballast's other end to one driver port
    ledt = list(csv.DictReader(LEDT.open()))
    port_pins = {}
    u4 = fps["U4"]
    for p in u4["pads"]:
        port_pins.setdefault(p["net"], []).append(p["num"])
    wiring = []
    probs = []
    for L in ledt:
        d, rb = L["ref"], L["ballast"]
        n1 = next(p["net"] for p in fps[d]["pads"] if p["num"] == "1")
        n2 = next(p["net"] for p in fps[d]["pads"] if p["num"] == "2")
        rn = {p["net"] for p in fps[rb]["pads"]}
        others = [k for k, f in fps.items() if k not in (d, rb) and any(p["net"] == n1 for p in f["pads"])]
        port = (rn - {n1}).pop() if n1 in rn and len(rn) == 2 else None
        if n2 != "+3V3" or port is None or others or port not in port_pins:
            probs.append((d, n1, n2, sorted(rn), others))
        if d in EXPECT_LED:
            wiring.append(f"{d}: anode +3V3, cathode {n1} -> {rb} -> {port} (U4 pin {','.join(port_pins.get(port, ['?']))})")
    row("P11", not probs,
        "Wiring in the board file: every LED's pad 2 on +3V3, pad 1 only to its own ballast, ballast to a U4 port",
        "; ".join(wiring) if not probs else f"problems {probs}")

    # P12 placement rows of the moved parts = their board positions (aux origin 12.7, 87.3; y flipped)
    ax, ay = [float(v) for v in re.search(r"\(aux_axis_origin ([-\d.]+) ([-\d.]+)\)", pcb_text).groups()]
    cplm = {c["Designator"]: c for c in cpl}
    probs = []
    for x in sorted(moved | {"D1", "R101", "SW1"}):
        c, f = cplm[x], fps[x]
        cx, cy = f["x"] - ax, ay - f["y"]
        if abs(float(c["Mid X"]) - cx) > 0.002 or abs(float(c["Mid Y"]) - cy) > 0.002 or \
                abs(((float(c["Rotation"]) - f["rot"]) + 180) % 360 - 180) > 0.01 or c["Layer"] != "Top" or f["layer"] != "F.Cu":
            probs.append((x, c, (round(cx, 4), round(cy, 4), f["rot"], f["layer"])))
    row("P12", not probs,
        "Placement-file rows of the moved parts = their positions and turns in the board file (top side)",
        "e.g. " + ", ".join(f"{x} ({cplm[x]['Mid X']}, {cplm[x]['Mid Y']}, {cplm[x]['Rotation']} deg)" for x in ["D2", "D14", "R114"])
        if not probs else f"problems {probs}")

    # P13 rotation correction: none on the white LED or the 33 ohm line
    rot_led = {f["LCSC"]: f["JLC_Rotation"] for f in full if f["LCSC"] in ("C2290", "C72038", "C2286", "C23140", "C27592")}
    row("P13", all(v == "" for v in rot_led.values()),
        "No JLC rotation correction on any LED or ballast line: the six new white positions follow the same rule as the twelve old ones",
        f"JLC_Rotation by LCSC: {rot_led}")

    # P14 the six positions are the amber and red ones of the LED table
    coloured = {L["ref"] for L in ledt if L["colour"] in ("A", "R")}
    ballasts = {L["ballast"] for L in ledt if L["colour"] in ("A", "R")}
    rel_col = {x for r in rel if r[0] in ("AMBER", "RED") for x in refs_of(r[1])}
    rel_68 = {x for r in rel if r[0] == "68" for x in refs_of(r[1])}
    val_board = {x: fps[x]["value"] for x in sorted(EXPECT_LED | EXPECT_RES)}
    row("P14", coloured == EXPECT_LED == rel_col and ballasts == EXPECT_RES == rel_68,
        "The six LEDs are the amber and red positions of reports/led_table.csv (and of the released list); their ballasts are the 68 ohm line",
        f"led_table A/R: {sorted(coloured, key=lambda s: int(s[1:]))}; ballasts {sorted(ballasts)}; board values {val_board}")

    # P15 parts not placed stay out
    no_place = sorted(x for f in full if f["JLC_Assemble"] == "no" for x in refs_of(f["Reference"]))
    sb = SB.read_text()
    sec = sb[sb.index("### (b) Not placed"):sb.index("### (c)")]
    sb_head = set()
    for ln in sec.splitlines():
        if ln.startswith("| Head |"):
            sb_head |= set(re.findall(r"\b[A-Z]+\d+\b", ln.split("|")[2]))
    row("P15", not (set(no_place) & set(r4_refs)) and not (set(no_place) & set(cpl_refs)) and set(no_place) == sb_head,
        "Parts not placed (full list JLC_Assemble = no) are in neither the r4 list nor the placement file, and equal SIMPLIFIED_BUILD.md 2b",
        f"{len(no_place)} not placed: {', '.join(no_place)}; SIMPLIFIED_BUILD 2b head: same set = {set(no_place) == sb_head}")

    # P16 counts claimed in the note and the order sheet
    tier = {f["LCSC"]: f["JLC_Tier"] for f in full}
    ext_rel = sorted({r[3] for r in rel if tier.get(r[3]) == "extended"})
    ext_r4 = sorted({r[3] for r in r4 if tier.get(r[3]) == "extended"})
    removed_tiers = {k: tier[k] for k in ("C72038", "C2286", "C27592")}
    row("P16", len(r4) == 38 and len(rel) == 41 and len({r[3] for r in r4}) == 37 and len({r[3] for r in rel}) == 40
        and len(ext_r4) == len(ext_rel) == 16 and all(v == "basic" for v in removed_tiers.values()),
        "Counts as claimed: lines 41 -> 38, part numbers 40 -> 37, extended 16 -> 16, the three removed numbers basic (as recorded)",
        f"lines {len(rel)} -> {len(r4)}; distinct LCSC {len({r[3] for r in rel})} -> {len({r[3] for r in r4})} "
        f"(C2765055 is on two lines, J2 and J3); extended {len(ext_rel)} -> {len(ext_r4)}; removed tiers {removed_tiers}")

    # ---- P17 released files untouched since the release ---------------------------------------------------
    released = ["proto/pcb/head_board/fab/P1_M-E01_head-board_bom_jlc.csv",
                "proto/pcb/head_board/fab/P1_M-E01_head-board_bom_full.csv",
                "proto/pcb/head_board/fab/P1_M-E01_head-board_cpl_jlc.csv",
                "proto/pcb/head_board/fab/P1_M-E01_head-board_gerbers.zip",
                "proto/pcb/head_board/fab/P1_M-E01_head-board.step",
                "proto/pcb/head_board/fab/gerbers",
                "proto/pcb/head_board/P1_M-E01_head-board.kicad_pcb",
                "proto/pcb/head_board/P1_M-E01_head-board.kicad_sch",
                "proto/pcb/head_board/P1_M-E01_head-board.kicad_pro",
                "proto/pcb/head_board/P1_M-E01_head-board.net",
                "proto/order/JLCPCB/head_board/P1_M-E01_head-board_bom_jlc.csv",
                "proto/order/JLCPCB/head_board/P1_M-E01_head-board_bom_full.csv",
                "proto/order/JLCPCB/head_board/P1_M-E01_head-board_cpl_jlc.csv",
                "proto/order/JLCPCB/head_board/P1_M-E01_head-board_gerbers.zip"]
    log = git("log", "--oneline", f"{RELEASE_COMMIT}..HEAD", "--", *released).stdout.strip()
    wt = git("status", "--porcelain", "--", *released).stdout.strip()
    sha = hashlib.sha256((FAB / "P1_M-E01_head-board_gerbers.zip").read_bytes()).hexdigest()
    sha_o = hashlib.sha256((ORDER / "P1_M-E01_head-board_gerbers.zip").read_bytes()).hexdigest()
    row("P17", not log and not wt and sha == GERBER_SHA256 == sha_o,
        "Released files unchanged: no commit since the release touches them, nothing uncommitted, gerber archive SHA-256 as recorded",
        f"commits since {RELEASE_COMMIT} on {len(released)} released paths: {log or 'none'}; uncommitted: {wt or 'none'}; "
        f"gerber zip sha256 {sha[:16]}... (fab) = {sha_o[:16]}... (order) = recorded {GERBER_SHA256[:16]}...")

    # P18 order-folder copies
    same = {p.name: (p.read_bytes() == (FAB / p.name).read_bytes()) for p in sorted(ORDER.iterdir()) if (FAB / p.name).exists()}
    row("P18", all(same.values()) and "P1_M-E01_head-board_bom_jlc_r4.csv" in same,
        "Files in order/JLCPCB/head_board/ are byte-identical to fab/ (r4 list included)",
        str(same))

    # ---- report ---------------------------------------------------------------------------------------
    buf = io.StringIO()
    for cid, res, what, evd in rows:
        buf.write(f"{cid} {res}: {what}\n    {evd}\n")
    nfail = sum(1 for r in rows if r[1] == "FAIL")
    buf.write(f"\n{len(rows)} rows, {nfail} FAILED\n")
    text = buf.getvalue()
    print(text, end="")
    if out_path:
        out_path.write_text(text)
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
