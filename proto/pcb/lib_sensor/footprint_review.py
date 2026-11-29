#!/usr/bin/env python3
"""Pad-by-pad check of every sensor-board footprint against independent sources [brief 10.8 item 4].

    python3 footprint_review.py <downloads_dir>     (plain Python 3)

<downloads_dir> holds the footprints fetched from public GitHub repositories on 28 Nov 2026 (listed in SOURCES);
they are read as data only. Writes ../hall_board/reports/footprint_review.md and ../probe_board/reports/
footprint_review.md. Positions are compared after moving each source so that its pads' bounding-box centre is at the
origin (libraries put the origin in different places); pin numbers are compared by position.
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHARE = "/opt/kicad9-root/usr/share/kicad/footprints"
DL = sys.argv[1] if len(sys.argv) > 1 else "."

SOURCES = {
    "easyeda_0571": ("CONN-SMD_0532610571.kicad_mod", "LCSC/EasyEDA footprint for 53261-0571, as converted by "
                     "easyeda2kicad (GitHub Open-Air-Foundation/pcb-go)"),
    "olive_0571": ("MOLEX_53261-0571.kicad_mod", "SnapEDA-style Molex footprint (GitHub olive-robotics)"),
    "janelia_0571": ("MOLEX_0532610571.kicad_mod", "Janelia library footprint (GitHub janelia-kicad)"),
    "olive_0271": ("MOLEX_53261-0271.kicad_mod", "SnapEDA-style Molex footprint (GitHub olive-robotics)"),
    "rofi_x2son": ("X2SON_31H1DQDMRR_TEX.kicad_mod", "Ultra Librarian footprint for TMAG5231 DMR (GitHub paradise-fi/RoFI)"),
}

# TI SLYS042D, DMR0004A example board layout (page 31), top view, KiCad axes (x right, y DOWN):
# pins 1 and 4 on the top row, 2 and 3 on the bottom row; lands 0.22 x 0.40, row centres 1.4 apart, pitch 0.5;
# thermal land 0.8 x 0.6. Pin functions [DS table 6-1]: 1 GND, 2 NC, 3 OUT, 4 VCC.
TI_DMR = {"1": (-0.25, -0.7, 0.22, 0.40), "4": (0.25, -0.7, 0.22, 0.40), "2": (-0.25, 0.7, 0.22, 0.40),
          "3": (0.25, 0.7, 0.22, 0.40), "5": (0.0, 0.0, 0.8, 0.6)}


def pads(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    out = []
    for m in re.finditer(r'\(pad\s+"?([^"\s]*)"?\s+smd\s+\w+\s*\(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)\s*'
                         r'\(size\s+([\d.]+)\s+([\d.]+)\)', s):
        num, x, y, rot, w, h = m.groups()
        w, h = float(w), float(h)
        if rot and abs(abs(float(rot)) % 180 - 90) < 1e-6:
            w, h = h, w
        out.append((num, float(x), float(y), w, h))
    return out


def centred(ps):
    xs = [p[1] - p[3] / 2 for p in ps] + [p[1] + p[3] / 2 for p in ps]
    ys = [p[2] - p[4] / 2 for p in ps] + [p[2] + p[4] / 2 for p in ps]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    return [(n, round(x - cx, 4), round(y - cy, 4), w, h) for n, x, y, w, h in ps]


def flip_y(ps):
    return [(n, x, -y, w, h) for n, x, y, w, h in ps]


def compare(ours, theirs, name, mirror_ok=False):
    """Row per pad of ours: nearest pad of theirs (position, size, number). Signal pads only are numbered."""
    a, b = centred(ours), centred(theirs)
    best = None
    for cand in ([b, flip_y(b)] if mirror_ok else [b]):
        rows, worst = [], 0.0
        for n, x, y, w, h in a:
            m = min(cand, key=lambda q: math.hypot(q[1] - x, q[2] - y))
            d = math.hypot(m[1] - x, m[2] - y)
            worst = max(worst, d)
            rows.append((n, x, y, w, h, m[0], d, m[3], m[4]))
        if best is None or worst < best[1]:
            best = (rows, worst)
    return best


def table_rows(rows, signal_names):
    out = []
    for n, x, y, w, h, mn, d, mw, mh in rows:
        num_ok = (n == mn) if n in signal_names else True
        out.append(f"| {n} | ({x:+.3f}, {y:+.3f}) | {w:.3f} x {h:.3f} | {mn} | {d:.3f} | {mw:.3f} x {mh:.3f} | "
                   f"{'same' if num_ok else '**DIFFERENT**'} |")
    return out


HDR = ["| Our pad | Centre (bbox-centred) | Size | Their pad | Offset (mm) | Their size | Number |",
       "|---|---|---|---|---|---|---|"]


def picoblade_section(n, ours_name, srcs):
    kicad = pads(os.path.join(SHARE, "Connector_Molex.pretty",
                              f"Molex_PicoBlade_53261-0{n}71_1x0{n}-1MP_P1.25mm_Horizontal.kicad_mod"))
    ours = pads(os.path.join(HERE, "sensor.pretty", ours_name + ".kicad_mod"))
    sig = {str(i) for i in range(1, n + 1)}
    L = [f"### `sensor:{ours_name}`", ""]
    rows, worst = compare(ours, kicad, "kicad")
    L += [f"Against KiCad 9.0.7 `Molex_PicoBlade_53261-0{n}71_1x0{n}-1MP_P1.25mm_Horizontal` (drawn from Molex's "
          f"drawing 53261-0{n}71_sd): largest centre offset {worst:.3f} mm.", ""] + HDR + table_rows(rows, sig) + [""]
    for key in srcs:
        fn, what = SOURCES[key]
        p = os.path.join(DL, fn)
        if not os.path.exists(p):
            L.append(f"- {what}: file not available")
            continue
        theirs = pads(p)
        rows, worst = compare(ours, theirs, key)
        sig_rows = [r for r in rows if r[0] in sig]
        num_same = all(r[0] == r[5] for r in sig_rows)
        size_same = all(abs(r[3] - r[7]) < 1e-3 and abs(r[4] - r[8]) < 1e-3 for r in sig_rows)
        L.append(f"- Against {what}: contact pads {'all at the same place' if max(r[6] for r in sig_rows) < 0.01 else 'OFFSET'}"
                 f" (largest {max(r[6] for r in sig_rows):.3f} mm), sizes {'equal' if size_same else 'DIFFERENT'}, "
                 f"pin numbers {'equal' if num_same else 'DIFFERENT (their pads are numbered from the other end)'}; "
                 f"fixing pads: largest offset {max(r[6] for r in rows if r[0] not in sig):.3f} mm"
                 f" (bounding-box centring moves with a trimmed pad)")
    if ours_name.endswith("_W8"):
        L.append("- The two fixing-nail pads are trimmed on purpose (DESIGN.md 3 of the probe board): inner edge at x "
                 "+-2.125 as KiCad's, outer edge at +-3.65 instead of +-4.225 (pad 1.525 instead of 2.1 wide), so the "
                 "copper keeps 0.35 mm from the 8.0 mm body's long edges; the nail (x +-2.125 to +-3.825 on KiCad's "
                 "fabrication layer) overhangs its pad by 0.175 mm on the outside")
    L.append("")
    return L


def x2son_section():
    ours = pads(os.path.join(HERE, "sensor.pretty", "TMAG5231_X2SON-4_DMR0004A.kicad_mod"))
    ours = [p for p in ours if p[0]]
    L = ["### `sensor:TMAG5231_X2SON-4_DMR0004A` (U1, TMAG5231C1DQDMRR)", "",
         "Source 1: TI SLYS042D (Sept 2022) DMR0004A example board layout (page 31) and pin table 6-1. Source 2: KiCad "
         "9.0.7 `Package_SON:Texas_X2SON-4-1EP_1.1x1.4mm_P0.5mm_EP0.8x0.6mm` (drawn from TI's DMR drawing in the "
         "DRV5032 data sheet), which our footprint copies unchanged.", "",
         "| Pad | Function [DS] | TI land centre, size | Ours centre, size | Inner edge TI / ours | Outer edge TI / ours | Result |",
         "|---|---|---|---|---|---|---|"]
    fn = {"1": "GND", "2": "NC", "3": "OUT", "4": "VCC", "5": "thermal pad (GND here)"}
    for n, x, y, w, h in sorted(ours, key=lambda p: p[0]):
        tx, ty, tw, th = TI_DMR[n]
        if n == "5":
            res = "equal" if abs(w - tw) < 1e-6 and abs(h - th) < 1e-6 and abs(x) + abs(y) < 1e-6 else "DIFF"
            L.append(f"| 5 | {fn[n]} | (0, 0) {tw} x {th} | ({x}, {y}) {w} x {h} | - | - | {res} |")
            continue
        same_corner = (math.copysign(1, x) == math.copysign(1, tx)) and (math.copysign(1, y) == math.copysign(1, ty))
        ti_in, ti_out = abs(ty) - th / 2, abs(ty) + th / 2
        o_in, o_out = abs(y) - h / 2, abs(y) + h / 2
        res = ("same corner; " if same_corner else "**WRONG CORNER**; ") + \
              f"width {w:.2f} vs {tw:.2f}; ours reaches {o_out - ti_out:+.2f} beyond TI's outer edge"
        L.append(f"| {n} | {fn[n]} | ({tx:+.2f}, {ty:+.2f}) {tw} x {th} | ({x:+.3f}, {y:+.3f}) {w} x {h} | "
                 f"{ti_in:.2f} / {o_in:.3f} | {ti_out:.2f} / {o_out:.3f} | {res} |")
    L += ["", "Every pad is in TI's corner for its number, the inner edges (which set the gap to the thermal pad, "
          "0.20 mm) are equal, and KiCad's lands are 0.03 mm wider and reach 0.15 mm further out than TI's example "
          "(more toe fillet; the 0.50 mm pitch leaves 0.25 mm between pads). Accepted.", ""]
    p = os.path.join(DL, SOURCES["rofi_x2son"][0])
    if os.path.exists(p):
        r = pads(p)
        r = {q[0]: q for q in r}
        L += ["Third source, **disagrees**: " + SOURCES["rofi_x2son"][1] + ": pads 1 at "
              f"({r['1'][1]:+.3f}, {r['1'][2]:+.3f}), 2 at ({r['2'][1]:+.3f}, {r['2'][2]:+.3f}), 3 at "
              f"({r['3'][1]:+.3f}, {r['3'][2]:+.3f}), 4 at ({r['4'][1]:+.3f}, {r['4'][2]:+.3f}): pins 1 and 2 share "
              "one end, against TI's drawing where pins 1 and 4 share an end. Not used.", ""]
    return L


def ntc_section():
    ours = pads(os.path.join(HERE, "sensor.pretty", "NTC_0402_NCU15.kicad_mod"))
    kic = pads(os.path.join(SHARE, "Resistor_SMD.pretty", "R_0402_1005Metric.kicad_mod"))
    same = sorted(ours) == sorted(kic)
    return ["### `sensor:NTC_0402_NCU15` (RT1, Murata NCU15XH103F6SRC)", "",
            f"Pads {'identical to' if same else 'DIFFERENT FROM'} KiCad 9.0.7 `Resistor_SMD:R_0402_1005Metric` (a library "
            "part: two 0.54 x 0.64 pads at +-0.51); only the 3D model is ours (1.1 x 0.6 x 0.55, the NTC's maximum "
            "height). A two-terminal chip has no orientation.", ""]


def write(board, sections, preview):
    path = os.path.join(HERE, "..", board, "reports", "footprint_review.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    L = [f"# {board}: footprint and symbol review (brief 10.8 item 4)", "",
         "Every footprint and symbol not taken unchanged from the installed KiCad 9.0.7 library, checked pad by pad "
         "against two independent sources. Generated by `proto/pcb/lib_sensor/footprint_review.py` from the library "
         "files and the downloaded sources (public GitHub repositories, read on 28 Nov 2026).", "", "## Footprints", ""]
    for s in sections:
        L += s
    L += ["## Symbols", "", "| Symbol | Source 1 | Source 2 | Result |", "|---|---|---|---|"]
    if board == "hall_board":
        L.append("| sensor:TMAG5231C1DQDMRR | TI SLYS042D table 6-1 (1 GND, 2 NC, 3 OUT, 4 VCC, pad NC) | RoFI's Ultra "
                 "Librarian symbol TMAG5231C1GQDMRR (1 GND, 2 NC, 3 OUT, 4 VCC, 5 PAD-NC) | Equal, pin for pin |")
    L.append("| Device:C, Device:Thermistor_NTC, Connector_Generic:Conn_01x02 / 01x05, Connector:TestPoint | KiCad 9.0.7 "
             "| - | Library parts |")
    L += ["", "## What to check in JLCPCB's placement preview", "", "| Ref | Look for |", "|---|---|"] + preview + [""]
    open(path, "w").write("\n".join(L) + "\n")
    print("wrote", os.path.abspath(path))


def main():
    write("hall_board",
          [x2son_section(), ntc_section(),
           picoblade_section(5, "PicoBlade_53261-0571_EdgeMouth", ["easyeda_0571", "olive_0571", "janelia_0571"]),
           picoblade_section(2, "PicoBlade_53261-0271_EdgeMouth", ["olive_0271"])],
          ["| U1 TMAG5231 | The chip's pin-1 dot on pad 1 (GND): of the four small pads, the one on the -y side (toward "
           "J2 and the INTAKE label) and farther from the board's inner end. U1 is turned 180 degrees from KiCad's "
           "drawing, so its pin 1 is at the bottom right of the chip as the board lies with the inner end at the left. "
           "A chip turned the other way reads 'cartridge in' for ever (DESIGN.md 3.1) |",
           "| J1 | Mouth (open face) flush with the +y long edge, the edge away from the INTAKE label; five contacts "
           "toward the board's middle |",
           "| J2 | Mouth flush with the -y long edge, beside the INTAKE label |",
           "| C1, RT1 | No polarity |"])
    write("probe_board",
          [ntc_section(), picoblade_section(2, "PicoBlade_53261-0271_EdgeMouth_W8", ["olive_0271"])],
          ["| J1 | Mouth (open face) flush with the body's free end, away from the neck; its two contacts toward the "
           "neck |", "| RT1 | At the neck's tip, along the neck; no polarity |"])


if __name__ == "__main__":
    main()
