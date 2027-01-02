"""Shopping, printing and board list of the printed (ABS) R5 lid: R5_ABS_BOM.xlsx.   python3 make_bom.py
Printed parts are read from cad/r5_abs/out/*.json; shop data was read on the shop pages on 31 December 2026 (see BUY)."""
import json, os
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as L
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "cad", "r5_abs", "out")
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)                       # noqa: E731
HEAD, GREY, YEL = (PatternFill("solid", fgColor=c) for c in ("DDEBF7", "F2F2F2", "FFF2CC"))
WRAP = Alignment(wrap_text=True, vertical="top")
MID = Alignment(horizontal="center", vertical="top", wrap_text=True)
LINE = Border(bottom=Side(style="thin", color="D9D9D9"))
DK, HF, PY, P3 = "Digi-Key", "Harfington", "Pyrodrone", "Paramount 3D"
R, E = "read on the shop page", "estimate"
# item, size to check when it arrives, needed, shop, link, pack, packs, USD per pack, price basis, where it goes, note or second choice
BUY = [
 ("Fan motor FlyFishRC Flash 2004, 1800KV", "body 26 across, shaft 1.5, 4 x M2 on a 12 circle; own wires 150 long", "1", PY, "https://pyrodrone.com/products/flyfishrc-flash-2004-brushless-fpv-drone-motor-1800kv", "1", 1, 21.99, R, "in A11, turns A13", "Check that the cart says 1800KV, not 2900KV. Second choice: https://www.racedayquads.com/products/flyfishrc-flash-2004-1800kv-micro-motor ($20.49)"),
 ("Silicone wire 22 AWG, red and black", "about 1.7 across", "about 0.3 m", PY, "https://pyrodrone.com/products/1ft-silicone-wire-choose-color-and-gauge", "1 m red + 1 m black", 1, 3.99, R, "makes the front battery's leads longer", "Choose 22 AWG. The shop gives no outside diameter: measure it"),
 ("Battery cell, 3.7 V 1,000 mAh, Jauch LP523450JU with protection board and 2 wires", "at most 53 x 34.8 x 5.8", "2", DK, "https://www.digikey.com/en/products/detail/jauch-quartz/LP523450JU-PCM-2-WIRES-70MM/9560988", "1", 2, 11.45, R, "side by side in A12", "Rated for 1 A. The lid needs 0.3 to 0.45 A on Low and Medium and about 1.0 to 1.1 A on High (calculated), so the board's software must hold High at 0.95 A. The maker does not say whether two may be used in series: ask first. Ships by ground only"),
 ("Heat pad 30 x 30 x 1.5, t-Global TG-A2200", "1.5 thick, very soft", "one piece 10 x 8", DK, "https://www.digikey.com/en/products/detail/t-global-technology/TG-A2200-30-30-1-5/11617025", "1 sheet", 1, 0.88, R, "between battery and board, opposite the two small sensors in front of the words CELL SENSORS", "Second choice: TG-A1250-30-30-1.5 ($3.83)"),
 ("Foam sheet 127 x 178 x 1.0, 3M Confor CF42SC (the softer grade, no glue on it)", "1.0 thick, soft", "one piece 56 x 69", DK, "https://www.digikey.com/en/products/detail/aearo-technologies-llc-a-3m-company/CF42SC-1MM/6226666", "1 sheet", 1, 3.22, R, "under the battery in A12", "Read on 1 January 2027: none on the shelf, 10 expected on 4 January. It must be soft; any soft 1 mm foam does. Second choice, on the shelf but the firm grade: https://www.digikey.com/en/products/detail/aearo-technologies-llc-a-3m-company/CF47SC-PSA-1MM/8276387 (6.74): with it check that the board lies on its seats and the button still moves 0.5 mm freely. Cut a slot 6 wide over the motor wires (build guide, step 9)"),
 ("Polyimide tape 10 wide, Chip Quik CQT2-10MM", "10 wide", "about 0.5 m", DK, "https://www.digikey.com/en/products/detail/chip-quik-inc/CQT2-10MM/27526855", "1 roll", 1, 4.90, R, "insulates the solder joints", ""),
 ("Silicone sealant, neutral cure, white, Chip Quik NCS10W-20G", "must say neutral cure", "a few grams", DK, "https://www.digikey.com/en/products/detail/chip-quik-inc/NCS10W-20G/10059561", "20 g", 1, 3.95, R, "holds both silicone tubes and the filter cloth", "Try it on a scrap of ABS first: not every neutral silicone sticks to ABS"),
 ("Screw M3 x 20, countersunk, stainless", "head 5.0 to 6.0", "3", HF, "https://www.harfington.com/products/p-2151444", "20", 1, 6.19, R, "from below through A9 and A10 into A11", "The shop gives a 5.0 head. If it is really under 5.4, file 0.5 off the tip. Second choice: McMaster-Carr 92010A128 (5.6 head)"),
 ("Screw M3 x 10, countersunk, stainless", "head 5.0 to 6.0", "3", HF, "https://www.harfington.com/products/p-2151451", "20", 1, 6.18, R, "from inside A12 into A11", "Second choice: McMaster-Carr 92010A120"),
 ("Screw M2 x 5, pan head, stainless", "head 3.8; not longer than 5", "4", HF, "https://www.harfington.com/products/p-1642041", "10", 1, 5.99, R, "hold the motor in A11", "Leave the washers off. Check that the screw does not touch the motor's windings"),
 ("Screw M2 x 4, pan head, stainless", "head at most 4.0", "2", HF, "https://www.harfington.com/products/p-1395029", "50", 1, 6.71, R, "hold A13 on the motor", "Second choice: McMaster-Carr 92000A011"),
 ("Silicone tube 3 outside x 2 inside", "3.0 across", "254 mm", HF, "https://www.harfington.com/products/p-1125287", "3 m", 1, 6.64, R, "seal in the groove of A9", ""),
 ("Silicone tube 4 outside x 3 inside", "4.0 across", "448 mm", HF, "https://www.harfington.com/products/p-1227563", "1.5 m", 1, 6.03, R, "seal on A6", "Second choice, same size, 1 m: https://www.harfington.com/products/p-1180297"),
 ("Air filter to cut up: Filtrete MPR 1900, 14 x 24 x 1 in", "cloth about 0.3 thick", "two strips about 134 x 250", "Target", "https://www.target.com/p/filtrete-14x24x1-premium-allergen-bacteria-and-virus-air-filter-1900-mpr/-/A-51885523", "1", 1, 14.89, R, "smoke layer of the filter in A6", "Peel the cloth off, press it flat and fold it again together with the carbon sheet, 9.7 high: about 8 folds per half, 8 apart. Without carbon 11 folds, 6 apart"),
 ("Carbon sheet, Filter-Monster 83153", "about 1.5 thick, 235 x 229", "two strips about 134 x 215", "Filter-Monster", "https://filter-monster.com/products/83153g", "2 sheets", 1, 10.99, R, "smell layer, folded together with the filter cloth", "The shop gives 0.06 without a unit; read as inches. Leave it out if the pair will not fold: the lid then takes less smell away"),
 ("ABS cement, thin, Plastruct Bondene", "must say ABS to ABS", "a few ml", "JR Junction", "https://jrjunction.com/products/03-bondene", "2 fl oz", 1, 6.25, R, "the two seams of the dome (A1, A17), A16 on A13", "Spread it thinly on the whole cut face, push together, tape across the seam. Flammable: open a window. For the keys of the pan rim (A2, A18) and for A5 in A4 use thick glue: ABS scraps dissolved in acetone from a hardware store, like honey"),
 ("ABS filament 1.75, clear", "real ABS", "GRAMS_CLEAR", P3, "https://www.paramount-3d.com/product-page/abs-clear-1-75mm-1kg-filament", "1 kg", 1, 22.99, R, "the four quarters of the dome (A1, A17)", "Prints cloudy, not like glass"),
 ("ABS filament 1.75, graphite grey", "real ABS", "GRAMS_GREY", P3, "https://www.paramount-3d.com/product-page/abs-3", "1 kg", 1, 22.99, R, "all other parts", "Any ABS you already have does as well. Better for the three parts round the battery (A12, A14, A15, 36 g together): a flame-retardant ABS rated UL 94 V-0"),
 ("Circuit board, fitted with its parts (order files: folder 3_Circuit_board)", "1.0 thick, about 88 across", "1", "JLCPCB", "https://cart.jlcpcb.com/quote", "5 boards, 2 of them fitted", 1, 175.00, E, "on top of the battery in A12", "No full quote yet; from JLCPCB's fee tables and part prices of 2 January 2027: about $39 of parts for two boards, about $110 of assembly fees (35 part types at $1.53 each, set-up, stencil, X-ray, perhaps a jig for the USB socket), about $25 for five bare boards. Shipping and any import tariff come on top: to the USA about $26 and a tariff line of 37.5 %, about $265 in all. With all 5 fitted the goods are about $233. See the Board sheet and 3_Circuit_board/COST.pdf"),
]


def parts():
    P = []
    for f in ("lid", "cap", "unit"):
        P += json.load(open(os.path.join(OUT, f + ".json")))
    T = json.load(open(os.path.join(OUT, "print_times.json")))  # measured on the delivered files with the brim, as in the build guide
    P.sort(key=lambda r: int(r["no"][1:]))
    assert len(P) == 18 and sum(r["qty"] for r in P) == 22, (len(P), sum(r["qty"] for r in P))
    for r in P:
        r["minutes"], r["grams"] = T[r["no"]]
    try:  # the size on the bed is the size of the file, breakaway pieces included
        import trimesh
        for r in P:
            r["size"] = [float(v) for v in trimesh.load(os.path.join(OUT, "stl", r["stl"])).extents]
    except ImportError:
        pass
    return sorted(P, key=lambda r: int(r["no"][1:]))


def sheet(wb, title, head, widths, note):
    ws = wb.create_sheet(title)
    ws["A1"], ws["A2"] = note
    ws["A1"].font, ws["A2"].font = F(size=14, bold=True), F(color="595959")
    for i, (h, w) in enumerate(zip(head, widths), 1):
        c = ws.cell(4, i, h); c.font, c.fill, c.alignment = F(bold=True), HEAD, WRAP
        ws.column_dimensions[L(i)].width = w
    ws.freeze_panes = "C5"
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


def put(ws, r, row, money=(), link=None):
    for i, v in enumerate(row, 1):
        num = isinstance(v, (int, float)) or str(v).startswith("=")
        c = ws.cell(r, i, v); c.font, c.alignment, c.border = F(), MID if num else WRAP, LINE
        if i in money: c.number_format = '$#,##0.00'
        if link == i and v:
            c.alignment = MID; c.hyperlink = v; c.value = "open"; c.font = F(color="0563C1", underline="single")


def heights(wb):
    """Row heights set by hand: some spreadsheet programs do not fit wrapped rows by themselves."""
    for ws in wb:
        for row in ws.iter_rows(min_row=4):
            n = 1
            for c in row:
                if isinstance(c.value, str) and not c.value.startswith("=") and c.alignment.wrap_text:
                    n = max(n, sum(1 + int(len(q) * 1.12 // ws.column_dimensions[L(c.column)].width) for q in c.value.split("\n")))
            ws.row_dimensions[row[0].row].height = 13.5 * n + 2


def main():
    P = parts()
    DOME = ("A1", "A17")
    clear = sum(p["grams"] * p["qty"] for p in P if p["no"] in DOME); grey = sum(p["grams"] * p["qty"] for p in P if p["no"] not in DOME)
    wb = Workbook(); wb.remove(wb.active)
    ws = sheet(wb, "Buy", ["No", "What to buy", "Check when it arrives (mm)", "Needed for one lid", "Shop", "Link", "In one pack", "Packs", "USD per pack", "USD", "Price from", "Where it goes", "Notes and second choice"],
               [5, 38, 24, 16, 14, 7, 14, 7, 10, 10, 13, 26, 60], ("Printed R5 lid: what to buy", "For one lid. Prices were read on 31 December 2026, without shipping and tax. Change the yellow cells if you already have something."))
    r = 5
    for n, b in enumerate(BUY, 1):
        need = b[2].replace("GRAMS_CLEAR", "about %d g" % (round(clear * 1.1, -1))).replace("GRAMS_GREY", "about %d g" % (round(grey * 1.1, -1)))
        put(ws, r, [n, b[0], b[1], need, b[3], b[4], b[5], b[6], b[7], "=H%d*I%d" % (r, r), b[8], b[9], b[10]], (9, 10), 6)
        ws.cell(r, 8).fill = YEL; ws.cell(r, 9).font = ws.cell(r, 8).font = F(color="0000FF")
        r += 1
    last = r - 1
    put(ws, r, ["", "Total, without shipping and tax"] + [""] * 7 + ["=SUM(J5:J%d)" % last], (10,))
    for c in ws[r]: c.font, c.fill = F(bold=True), GREY
    tot = r; r += 2
    ws.cell(r, 2, "Per shop").font = F(bold=True); r += 1
    for s in dict.fromkeys(b[3] for b in BUY):
        put(ws, r, ["", s] + [""] * 7 + ['=SUMIFS(J$5:J$%d,E$5:E$%d,B%d)' % (last, last, r)], (10,)); r += 1
    ws.cell(r + 1, 2, "You also need at home: voltmeter, soldering iron and solder, side cutter, tweezers, safety glasses, small Phillips and slotted screwdrivers, a 2 to 2.5 mm hex key or rod, small file, fine sandpaper, scissors, sharp knife, hot-glue gun with clear glue, a little acetone, paper tape (masking tape), USB-C cable whose plug body is at most 12.5 wide and 7 high.").font = F()
    ws.cell(r + 1, 2).alignment = Alignment(wrap_text=False)

    ws = sheet(wb, "Print", ["Part", "File", "Print", "Size on the bed (mm)", "Walls", "Infill %", "Brim (mm)", "Hours each", "Grams each", "Hours", "Grams", "Breakaway piece", "How to take it out", "What it is"],
               [7, 42, 7, 22, 7, 8, 20, 9, 9, 8, 8, 11, 40, 60], ("Printed R5 lid: what to print", "Cut to fit a Creality K1 (bed 220 x 220). ABS, 0.4 nozzle, 0.2 layers, 5 top and bottom layers, gyroid infill, Arachne walls, slicer supports OFF. Print every file the way it lies: do not turn it. Hours and grams come from a slicer."))
    r = 5
    for p in P:
        s = p["settings"]
        brim = ("%s, %s" % (s["brim"], s["brim_type"])) if s.get("brim_type") else ("none in the slicer: it is in the file" if p["no"] in ("A2", "A18") else s.get("brim", "none"))
        put(ws, r, [p["no"], (p["stl"][:-4] + "_PRINT-TWICE.stl") if p["qty"] == 2 else p["stl"], p["qty"], "%.0f x %.0f x %.1f high" % tuple(p["size"]), s.get("walls", 4), s.get("infill", 30), brim,
                    round(p["minutes"] / 60, 1), round(p["grams"], 1), "=C%d*H%d" % (r, r), "=C%d*I%d" % (r, r), "yes, in the file" if p["supports"] else "none", p["remove"], p["note"]])
        for i in (8, 9, 10, 11): ws.cell(r, i).number_format = "0.0"
        r += 1
    put(ws, r, ["", "Total", "=SUM(C5:C%d)" % (r - 1)] + [""] * 6 + ["=SUM(J5:J%d)" % (r - 1), "=SUM(K5:K%d)" % (r - 1)])
    for c in ws[r]: c.font, c.fill = F(bold=True), GREY
    ws.cell(r, 10).number_format = ws.cell(r, 11).number_format = "0.0"

    # the remark for the order has one source: the board's README, section 2 (the three quoted lines)
    REMARK = " ".join(l[2:].strip() for l in open(os.path.join(HERE, "..", "..", "pcb", "r5_board", "README.md")).read().split("\n") if l.startswith("> "))
    assert REMARK.startswith("1. USB notch") and "3. J1 rests" in REMARK, REMARK
    ws = sheet(wb, "Board", ["Step", "At JLCPCB (cart.jlcpcb.com/quote)", "Choose or upload"], [6, 40, 95], ("Printed R5 lid: how to order the circuit board", "One round board with 152 parts, revision 4 of 2 January 2027 (do not use the files of revision 3). It has never been built, and its software is not written yet: without software it does nothing."))
    rows = [("Upload the board", "3_Circuit_board/fab/P1_R5_board20_gerbers.zip"), ("Layers, material", "4 layers, FR-4"), ("Thickness", "1.0 mm (not the usual 1.6: the USB socket and the lid need 1.0)"), ("Surface", "ENIG (gold). Keep it: the cheaper tin finish does not suit the small chips"),
            ("Number of boards", "5 (smallest order); have only 2 of them fitted: about $60 less than with all 5 fitted"), ("Confirm production file, confirm parts placement", "yes to both"), ("Assembly", "top side only; type Standard (the USB socket and the controller module allow no other)"), ("Leave unticked", "black colour, plugged or filled vias, thicker gold: about $17 each"),
            ("Upload the parts list", "3_Circuit_board/fab/P1_R5_board20_bom_jlc.csv"), ("Upload the places", "3_Circuit_board/fab/P1_R5_board20_cpl_jlc.csv"), ("All other options", "as in the board's README (3_Circuit_board), section 2: this list is the short form"),
            ("Remark to write", REMARK),
            ("Before you pay", "Every part must lie on its pads, and pin 1 must lie where the table in README.md, section 3, says. 13 parts carry a turn correction that this preview proves for the first time. If one is wrong, do not order"),
            ("Read on the quote", "Loading fee about 35 x $1.53 = $54; a jig or fixture line of $0 or about $16; X-ray about $1.64 for each fitted board. If a line is far off, ask before paying (README.md, section 3c)"),
            ("Stock", "MCF8316A1 (C3681167) and BQ25887 (C2761614) have no second source. Do not accept a substitute")]
    for i, (a, b) in enumerate(rows, 1): put(ws, 4 + i, [i, a, b])
    out = os.path.join(HERE, "R5_ABS_BOM.xlsx"); heights(wb); wb.save(out); print(out, "clear %.0f g, grey %.0f g" % (clear, grey), "total row", tot)


if __name__ == "__main__":
    main()
