#!/usr/bin/env python3
"""Make the PCBWay order option for the two boards (brief 10.50 item 4), and compare it with the released JLC files.

What it reads (never writes): for each board, the released files in <board>/fab/
    *_bom_full.csv      full parts list with makers' part numbers (MPN, Manufacturer)
    *_bom_jlc.csv       JLCPCB's parts list (and, head board, *_bom_jlc_r4.csv: all 18 LEDs white, brief 10.35 item 2)
    *_cpl_jlc.csv       JLCPCB's placement file
    gerbers/*_pos_kicad.csv   KiCad's own placement export (what the JLC file was made from)
and the board file <board>/*.kicad_pcb (footprint positions, rotations, sides, the drill/place origin).

What it writes (new files only, names contain "_pcbway"):
    <board>/fab/<name>_bom_pcbway[_r4].csv   parts list for PCBWay (maker + maker's part number per line)
    <board>/fab/<name>_pos_pcbway.csv        placement file for PCBWay (the design's own rotations)
    tools/pcbway/pcbway_convert_report.md    the row-by-row comparison and the placement proof

Rules it follows:
- The line structure, the references and the values are taken from the JLC list that is uploaded today
  (head board: the r4 list). The maker and maker's part number of a line are taken from bom_full by that line's
  JLC stock number. If bom_full gives no single (maker, part number) for the stock number, the line says
  "maker's number UNCONFIRMED" and carries the JLC stock number and description; nothing is guessed.
- Parts left out of the JLC assembly (JLC_Assemble = no) are listed at the end with DNP = Yes and quantity 0,
  and are not in the placement file.
- Placement: x, y in mm from the board's drill/place origin (the outline's bottom-left corner), y up; rotation =
  the footprint's rotation in the board file, in degrees counter-clockwise, as PCBWay's own KiCad toolkit writes
  it (process.py of pcbway/PCBWay-Fabrication-Toolkit-for-KiCad: GetOrientation(), side "top"/"bottom").
Run:  python3 make_pcbway_files.py      (light: reads CSV and text, a few seconds)
"""
import csv
import io
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.abspath(os.path.join(HERE, "..", ".."))

BOARDS = [
    {"dir": "head_board", "name": "P1_M-E01_head-board", "jlc": "_bom_jlc_r4.csv", "out_bom": "_bom_pcbway_r4.csv",
     "label": "Head board M-E01 (r4 list: all 18 LEDs white)"},
    {"dir": "fan_board", "name": "P1_M-E02_fan-board", "jlc": "_bom_jlc.csv", "out_bom": "_bom_pcbway.csv",
     "label": "Fan board M-E02"},
]

BOM_HEADER = ["Item", "Designator", "Quantity", "Manufacturer", "MPN", "Value / Description", "Package", "Footprint",
              "Mount Type", "DNP", "LCSC / JLCPCB stock no. (cross-reference only)", "Note"]
POS_HEADER = ["pos_x", "pos_y", "rotation", "side", "designator", "mpn", "pack", "footprint", "value", "mount_type"]


def natural(ref):
    m = re.match(r"([A-Za-z]+)(\d+)", ref)
    return (m.group(1), int(m.group(2))) if m else (ref, 0)


def refs_of(s):
    return [r.strip() for r in s.split(",") if r.strip()]


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def package_of(fp):
    m = re.search(r"_(\d{4})_\d{4}Metric", fp)
    if m:
        return m.group(1)
    m = re.search(r"(SOT-23(?:-\d)?|SOD-323|LGA-12_2x2mm)", fp)
    if m and not fp.startswith("SOT-323"):
        return m.group(1).replace("_", " ")
    for pat, name in ((r"SOT-323", "SOT-323"), (r"D_SMA", "SMA"),
                      (r"RGF0040E", "VQFN-40 (TI RGF)"), (r"RHL-20", "VQFN-20 (TI RHL)"), (r"DDA-8", "SO-8 PowerPAD (TI DDA)"),
                      (r"MWSA0603S", "Sunlord MWSA0603S body"), (r"Buzzer_5020", "buzzer 5.0x5.0 SMD"),
                      (r"JST_PH_S2B-PH-SM4", "JST PH 2-pin SMD"),
                      (r"VSON-8_3\.3x3\.3", "VSON-8 3.3x3.3"), (r"QFN-24", "QFN-24 4x4"), (r"VQFN-16", "VQFN-16 3x3"),
                      (r"DRC0010J", "VSON-10 3x3 (DRC)"), (r"ESP32-C3-MINI-1", "module ESP32-C3-MINI-1"),
                      (r"USB_C_Receptacle", "USB-C receptacle"), (r"PicoBlade", "Molex PicoBlade"),
                      (r"WAGO_2060", "WAGO 2060 SMD terminal"), (r"TS-1187A", "tact switch 5.1x5.1"),
                      (r"MSOP|VSSOP", "MSOP/VSSOP")):
        if re.search(pat, fp):
            return name
    return fp


def board_footprints(pcb_path):
    text = open(pcb_path, encoding="utf-8").read()
    ax, ay = [float(v) for v in re.search(r"\(aux_axis_origin ([-\d.]+) ([-\d.]+)\)", text).groups()]
    fps = {}
    starts = [m.start() for m in re.finditer(r"^\t\(footprint ", text, re.M)]
    for s in starts:
        depth, j = 0, s + 1
        while True:
            c = text[j]
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        b = text[s + 1:j + 1]
        lib = re.match(r'\(footprint "([^"]+)"', b).group(1)
        layer = re.search(r'\n\t\t\(layer "([^"]+)"\)', b).group(1)
        at = re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', b)
        ref = re.search(r'\(property "Reference" "([^"]+)"', b).group(1)
        attr = re.search(r'\n\t\t\(attr ([^)]*)\)', b)
        attr = attr.group(1) if attr else ""
        x, y, rot = float(at.group(1)), float(at.group(2)), float(at.group(3) or 0.0)
        fps[ref] = {"lib": lib, "fp": lib.split(":")[-1], "side": "top" if layer == "F.Cu" else "bottom",
                    "x": x - ax, "y": -(y - ay), "rot": rot % 360,
                    "mount": "smt" if "smd" in attr.split() else "tht", "attr": attr}
    return fps, (ax, ay)


def main():
    report = ["# PCBWay order option for the two boards: conversion and comparison report", "",
              "Made by `proto/pcb/tools/pcbway/make_pcbway_files.py` from the released files (read only). "
              "Each row below is a check the script ran; FAIL rows stop nothing by themselves but must be read.", ""]
    n_fail = 0

    def row(rows, cid, ok, what, ev):
        nonlocal n_fail
        if ok is False:
            n_fail += 1
        rows.append(f"| {cid} | {what} | {'PASS' if ok is True else ('FAIL' if ok is False else ok)} | {ev} |")

    for B in BOARDS:
        fab = os.path.join(PCB, B["dir"], "fab")
        nm = B["name"]
        full = read_csv(os.path.join(fab, nm + "_bom_full.csv"))
        jlc = read_csv(os.path.join(fab, nm + B["jlc"]))
        cpl = read_csv(os.path.join(fab, nm + "_cpl_jlc.csv"))
        kpos = {r["Ref"]: r for r in read_csv(os.path.join(fab, "gerbers", nm + "_pos_kicad.csv"))}
        fps, origin = board_footprints(os.path.join(PCB, B["dir"], nm + ".kicad_pcb"))
        rows = ["| # | Check | Result | Evidence |", "|---|---|---|---|"]

        # maker / part number per JLC stock number, and per reference, from bom_full
        by_lcsc, by_ref = {}, {}
        for r in full:
            by_lcsc.setdefault(r["LCSC"], set()).add((r["Manufacturer"].strip(), r["MPN"].strip()))
            for ref in refs_of(r["Reference"]):
                by_ref[ref] = r

        # ---- parts list ----------------------------------------------------------------------------------
        out, placed_refs, unconfirmed, changed = [], [], [], []
        for i, j in enumerate(jlc, 1):
            refs = sorted(refs_of(j["Designator"]), key=natural)
            lc = j["LCSC Part #"].strip()
            makers = by_lcsc.get(lc, set())
            note = []
            if len(makers) == 1:
                maker, mpn = next(iter(makers))
            else:
                maker, mpn = "", "maker's number UNCONFIRMED"
                unconfirmed.append(f"{lc} ({j['Comment']}, {', '.join(refs)}): bom_full gives {sorted(makers) or 'nothing'}")
                note.append(f"maker's number UNCONFIRMED: order by JLC/LCSC stock no. {lc}, description '{j['Comment']} "
                            f"{package_of(j['Footprint'])}'")
            moved = [r for r in refs if by_ref.get(r, {}).get("LCSC") != lc]
            if moved:
                was = sorted({(by_ref[r]["Value"], by_ref[r]["MPN"]) for r in moved if r in by_ref})
                changed.append(f"{', '.join(moved)}: released {was} -> {j['Comment']} {mpn}")
                note.append("r4 change (brief 10.35 item 2): " + ", ".join(moved) + " take this part")
            mounts = {fps[r]["mount"] for r in refs if r in fps}
            sides = sorted({fps[r]["side"] for r in refs if r in fps})
            note.append("side: " + " + ".join(sides))
            out.append([i, ",".join(refs), len(refs), maker, mpn, j["Comment"], package_of(j["Footprint"]),
                        j["Footprint"], "/".join(sorted(m.upper() for m in mounts)), "", lc, "; ".join(note)])
            placed_refs += refs
        # not fitted parts
        dnp = sorted([r for r in full if r["JLC_Assemble"].strip().lower() == "no"],
                     key=lambda r: natural(refs_of(r["Reference"])[0]))
        dnp_refs = []
        for r in dnp:
            refs = sorted(refs_of(r["Reference"]), key=natural)
            dnp_refs += refs
            out.append([len(out) + 1, ",".join(refs), 0, r["Manufacturer"], r["MPN"], r["Value"],
                        package_of(r["Footprint"].split(":")[-1]), r["Footprint"].split(":")[-1],
                        "/".join(sorted({fps[x]["mount"].upper() for x in refs if x in fps})), "Yes", r["LCSC"],
                        "DO NOT PLACE: leave these pads bare (brief 10.12; SIMPLIFIED_BUILD.md section 2b)"])
        bom_path = os.path.join(fab, nm + B["out_bom"])
        with open(bom_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(BOM_HEADER)
            w.writerows(out)

        # ---- comparison with the released JLC list ---------------------------------------------------------
        cnt = Counter(placed_refs)
        dup = sorted([r for r, c in cnt.items() if c > 1], key=natural)
        row(rows, "B1", not dup, "every placed designator in exactly one row",
            f"{len(placed_refs)} designators in {len(jlc)} placed rows; twice: {dup or 'none'}")
        both = sorted(set(placed_refs) & set(dnp_refs), key=natural)
        row(rows, "B2", not both, "no designator both placed and DNP",
            f"{len(dnp_refs)} DNP designators in {len(dnp)} rows; in both: {both or 'none'}")
        jlc_refs = [x for j in jlc for x in refs_of(j["Designator"])]
        row(rows, "B3", sorted(jlc_refs) == sorted(placed_refs), "same designators as the released JLC list",
            f"JLC list `{nm + B['jlc']}`: {len(jlc_refs)}; PCBWay list: {len(placed_refs)}")
        bad = []
        for o, j in zip(out, jlc):
            jr = sorted(refs_of(j["Designator"]), key=natural)
            if (o[1] != ",".join(jr) or o[2] != len(jr) or o[5] != j["Comment"] or o[7] != j["Footprint"]
                    or o[10] != j["LCSC Part #"].strip()):
                bad.append(o[0])
        row(rows, "B4", not bad, "row by row: same designators, quantity, value, footprint and stock number as the JLC line",
            f"{len(jlc)} rows compared; differing: {bad or 'none'}")
        miss = []
        for o in out[:len(jlc)]:
            for r in o[1].split(","):
                f = by_ref.get(r)
                if f and f["LCSC"] == o[10] and (f["MPN"].strip() != o[4] or f["Manufacturer"].strip() != o[3]):
                    miss.append(r)
        row(rows, "B5", not miss, "maker and part number equal the reference's own bom_full row (where its stock number is unchanged)",
            f"differing: {miss or 'none'}")
        row(rows, "B6", not unconfirmed if not unconfirmed else "WARN",
            "every placed line has one maker's part number from bom_full", "; ".join(unconfirmed) or "all lines have one")
        row(rows, "B7", "INFO", "lines whose part differs from bom_full's own row for those references (the r4 change)",
            "; ".join(changed) or "none")
        row(rows, "B8", sorted(set(dnp_refs) | set(placed_refs), key=natural) ==
            sorted({x for r in full for x in refs_of(r["Reference"])}, key=natural),
            "placed + DNP = every reference of bom_full", f"bom_full: {sum(int(r['Qty']) for r in full)} parts")

        # ---- placement file ---------------------------------------------------------------------------------
        pos_rows, diffs = [], []
        info = {o: line for line in out[:len(jlc)] for o in line[1].split(",")}
        for ref in sorted(placed_refs, key=natural):
            f = fps[ref]
            line = info[ref]
            pos_rows.append([f"{f['x']:.4f}", f"{f['y']:.4f}", f"{f['rot']:g}", f["side"], ref, line[4], line[6],
                             f["fp"], line[5], f["mount"]])
        pos_path = os.path.join(fab, nm + "_pos_pcbway.csv")
        with open(pos_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(POS_HEADER)
            w.writerows(pos_rows)

        cplm = {c["Designator"]: c for c in cpl}
        row(rows, "P1", set(cplm) == set(placed_refs), "placement file holds the same designators as the JLC placement file",
            f"PCBWay {len(pos_rows)} rows, JLC {len(cplm)} rows")
        # full-file comparison: board file vs JLC placement vs KiCad export
        dpos, drot_top, drot_bot, dside, rot_corr = [], [], [], [], []
        for ref in placed_refs:
            f, c, k = fps[ref], cplm[ref], kpos[ref]
            if abs(f["x"] - float(c["Mid X"])) > 1e-3 or abs(f["y"] - float(c["Mid Y"])) > 1e-3:
                dpos.append(ref)
            if f["side"] != c["Layer"].lower():
                dside.append(ref)
            d = (float(c["Rotation"]) - f["rot"]) % 360
            if min(d, 360 - d) > 1e-6:
                (drot_top if f["side"] == "top" else drot_bot).append(f"{ref} board {f['rot']:g} JLC {c['Rotation']}")
            dk = (float(k["Rot"]) - f["rot"]) % 360
            if min(dk, 360 - dk) > 1e-6:
                rot_corr.append(f"{ref} board {f['rot']:g} KiCad export {k['Rot']}")
        jcorr = [r["Reference"] for r in full if r["JLC_Rotation"].strip() not in ("", "0")]
        row(rows, "P2", not jcorr, "no JLC rotation correction in the released files (bom_full column JLC_Rotation)",
            f"lines with a correction: {jcorr or 'none'}")
        row(rows, "P3", not dpos, "all parts: JLC placement x, y = board file (origin at the outline's bottom-left, y up), within 0.001 mm",
            f"{len(placed_refs)} parts; differing: {dpos or 'none'}; origin used ({origin[0]}, {origin[1]}) in the board's frame")
        row(rows, "P4", not dside, "all parts: JLC side = board file side", f"differing: {dside or 'none'}")
        nb = sum(1 for r in placed_refs if fps[r]["side"] == "bottom")
        row(rows, "P5", not drot_top, "top parts: JLC rotation = board file rotation",
            f"{len(placed_refs) - nb} top parts; differing: {drot_top or 'none'}")
        row(rows, "P6", not drot_bot, "bottom parts: JLC rotation = board file rotation",
            f"{nb} bottom parts; differing: {drot_bot or 'none'}")
        row(rows, "P7", not rot_corr, "KiCad's own export (what JLC's file was made from) = board file rotation",
            f"differing: {rot_corr or 'none'}")
        # ten-part proof table
        polar = [r for r in placed_refs if not re.match(r"^(R|C|L|F)\d", r)]
        pick = []
        for r in sorted(polar, key=lambda r: (fps[r]["side"] != "bottom", natural(r))):
            if len(pick) < 10 and (fps[r]["side"] == "bottom" or len([p for p in pick if fps[p]["side"] == "top"]) < 6):
                pick.append(r)
        for r in sorted(polar, key=natural):
            if len(pick) < 10 and r not in pick:
                pick.append(r)
        ten = ["| Part | Side | Board file (at x y rot), board frame | Board file in placement frame: x, y (mm), rot (deg) "
               "| PCBWay file: x, y, rot | JLC file: x, y, rot | Agree |", "|---|---|---|---|---|---|---|"]
        pmap = {p[4]: p for p in pos_rows}
        for r in pick:
            f, p, c = fps[r], pmap[r], cplm[r]
            rx, ry = f["x"] + origin[0], -f["y"] + origin[1]
            ok = (abs(float(p[0]) - f["x"]) < 1e-3 and abs(float(p[1]) - f["y"]) < 1e-3 and float(p[2]) == f["rot"]
                  and abs(float(c["Mid X"]) - f["x"]) < 1e-3 and abs(float(c["Mid Y"]) - f["y"]) < 1e-3
                  and abs((float(c["Rotation"]) - f["rot"]) % 360) < 1e-6)
            ten.append(f"| {r} | {f['side']} | ({rx:.4f} {ry:.4f} {f['rot']:g}) | {f['x']:.4f}, {f['y']:.4f}, {f['rot']:g} "
                       f"| {p[0]}, {p[1]}, {p[2]} | {c['Mid X']}, {c['Mid Y']}, {c['Rotation']} | {'yes' if ok else 'NO'} |")
            if not ok:
                n_fail += 1

        report += [f"## {B['label']}", "",
                   f"Written: `{os.path.relpath(bom_path, PCB)}` ({len(jlc)} placed lines, {len(placed_refs)} parts; "
                   f"{len(dnp)} DNP lines, {len(dnp_refs)} parts) and `{os.path.relpath(pos_path, PCB)}` "
                   f"({len(pos_rows)} rows, {nb} on the bottom).", ""] + rows + ["",
                   "Ten polarised or pin-1 parts, position and rotation read from the board file and from both placement files:",
                   ""] + ten + [""]
    report += [f"**Result: {n_fail} failed rows.**", ""]
    with open(os.path.join(HERE, "pcbway_convert_report.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(report))
    print("\n".join(report))
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
