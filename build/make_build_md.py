#!/usr/bin/env python3
"""Write BUILD.md (the one file for building one P1 unit) and build/P1_custom_parts.zip from the repository's own data.

    python3 build/make_build_md.py

Reads at run time (nothing is typed into the tables by hand but the short plain names below):
  proto/order/purchase_list.csv and the total stated in proto/order/PURCHASE_LIST.md  -> section 1
  proto/cad/p1/order.py (PARTS, TOOLS, USED; imported: it needs no CAD build)        -> section 2 (parts, quantities)
  proto/cad/p1/out/step/ (newest revision of each part's STEP file)                   -> section 2 (file links)
  proto/research/R15_xometry_parts.csv (Xometry service, process, material, finish)   -> section 2 (how made)
  build/threads/index.csv (the simple thread drawings; may not exist yet)             -> section 2 (drawing links)
  proto/order/JLCPCB/ (boards) and proto/order/glass_dome/ (glass dome)               -> section 2
  build/assembly_steps.md (hand-written step text; '+ ' lines are numbered through)   -> section 3

Fails loudly when: a linked file does not exist; a part of order.py is in neither table; a purchase-list line is not
placed; a part has no short name or no R15 row; the bought parts' sum does not equal the purchase list's total once the
lines set aside by brief 10.54 are added back. The output is the same on every run (the zip carries fixed dates).
Brief 10.54 (proto/PROTO_BRIEF.md) is the ruling this file follows.
"""
import csv
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P1 = os.path.join(ROOT, "proto", "cad", "p1")
STEP_DIR = os.path.join(P1, "out", "step")
DWG_DIR = os.path.join(P1, "drawings")
THREADS = os.path.join(ROOT, "build", "threads")
OUT_MD = os.path.join(ROOT, "BUILD.md")
OUT_ZIP = os.path.join(ROOT, "build", "P1_custom_parts.zip")
STEPS_MD = os.path.join(ROOT, "build", "assembly_steps.md")

sys.dont_write_bytecode = True          # importing order.py must leave nothing behind in proto/cad/p1
sys.path.insert(0, P1)
import order                            # noqa: E402  (PARTS, TOOLS, USED: plain data, no CAD build)


def die(msg):
    sys.exit("make_build_md.py: ERROR: " + msg)


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def must_exist(path):
    if not os.path.isfile(path):
        die("linked file does not exist: " + rel(path))
    return path


def link(text, path):
    return "[%s](%s)" % (text, rel(must_exist(path)))


# ---------------------------------------------------------------------------------------------------------------------
# Section 1: parts to buy
# ---------------------------------------------------------------------------------------------------------------------
SHORT_BUY = {   # purchase-list line -> a short plain name (the list's own text is a long specification)
    "1": "Fan motor, FlyFishRC Flash 2004 1800KV", "1b": "Motor four-pack 2004 Plus 1800KV (cheaper, but a different, shorter motor: not checked to fit)",
    "2": "Battery pack, Jauch 3.7 V 1.9 Ah", "3": "Six-wire board cable, Molex 15134-0601",
    "3b": "Five-way plug, Molex 15134-0501", "4": "Silicone wire 22 AWG, red and black",
    "5a": "Screw M3 x 8, flat head (rim)", "5b": "Screw M3 x 8, low head (drum)", "5c": "Screw M3 x 8, socket head (head)",
    "5d": "Screw M3 x 5, button head (fan board)", "5e": "Washer M3", "5f": "Screw M2 x 6, flat head (light tray)",
    "5g": "Brass insert M3, heat-set", "5h": "Brass insert M2, heat-set", "5i": "Ball plunger M4",
    "5j": "Soldering-iron tip for M3 inserts", "5k": "Soldering-iron tip for M2 inserts",
    "6a": "Set screw M3 x 6, dog point (nut lock)", "6b": "Screw M2 x 4, countersunk (motor, fan)",
    "6c": "Screw M2 x 3, countersunk (motor bell)", "8": "Washer M2 (only with the four-pack motor)",
    "9": "Silicone sheet 0.5 mm", "10": "Silicone sheet 0.8 mm, clear", "11": "Silicone sheet 1.6 mm, clear",
    "11b": "Silicone sheet 1.6 mm, black", "12": "Silicone sheet 2 mm, red (pan seal)", "13": "Silicone sponge sheet 3.2 mm",
    "14": "Silicone tube 4 x 6 mm", "15": "Silicone tube 2 x 3 mm", "16": "Silicone cord 2 mm, red",
    "17": "Stainless wire mesh, 40 mesh", "18": "Furnace filter Filtrete MPR 1900 (filter paper)",
    "18b": "Filter paper sample, Fibertex (free)", "19": "Carbon pad (stop-gap carbon)", "19b": "Honeycomb carbon discs, 64 mm",
    "20": "Silicone sealant RTV108, clear", "20b": "Silicone sealant RTV103, black", "21": "Silicone sealant DOWSIL 748",
    "22": "Food-safe grease, Super Lube", "23": "Aluminium foil tape 50 mm", "24": "Silicone sponge sheet 0.8 mm",
    "25": "Thermal pad 0.5 mm", "26": "Thermal paste", "27": "Thread glue, Loctite 243", "28": "White paint pen",
    "29": "Black TPU filament", "30": "White PETG filament (only to print jigs yourself)",
    "31": "Soldering iron 40 W (only if you have none)", "32": "Hex key set, 1.3 to 10 mm",
}
# Lines set aside by brief 10.54 item 2 (nothing on the product is printed at home any more). The check below adds them
# back so that the purchase list's own total is still proven.
SET_ASIDE = {"29": "not needed: the button and USB cover are now ordered (brief 10.54 item 2)",
             "8": "only needed with the four-pack motor, which BUILD.md does not build with (brief 10.57 item 2)"}
TO_OPTIONAL = {"30": "only to print the jigs yourself (brief 10.54 item 2)"}
SUPPLIER = {"pyrodrone.com": "Pyrodrone", "amazon.com": "Amazon", "digikey.com": "DigiKey", "mcmaster.com": "McMaster-Carr",
            "accu-components.com": "Accu", "aspenfasteners.com": "Aspen Fasteners", "zoro.com": "Zoro", "twpinc.com": "TWP",
            "staples.com": "Staples", "fibertex.com": "Fibertex", "klcintl.com": "KLC International",
            "testequity.com": "TestEquity", "ellsworth.com": "Ellsworth", "cshyde.com": "CS Hyde", "lowes.com": "Lowe's"}


def supplier(url):
    host = re.sub(r"^www\.", "", re.match(r"https?://([^/]+)/", url).group(1))
    if host not in SUPPLIER:
        die("no supplier name for " + host)
    return SUPPLIER[host]


def buy_text(s):
    return re.sub(r"\s*\([^)]*\)", "", s).strip()


def list_total():
    md = open(os.path.join(ROOT, "proto", "order", "PURCHASE_LIST.md"), encoding="utf-8").read()
    m = re.search(r"\*\*Total \(estimate\)\*\*\s*\|\s*\|\s*\*\*(\d+)\*\*", md)
    if not m:
        die("PURCHASE_LIST.md: its total line was not found")
    return int(m.group(1))


def section_buy():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "proto", "order", "purchase_list.csv"), encoding="utf-8")))
    csv_total = [r for r in rows if r["no"] == "total"]
    lines = [r for r in rows if r["no"] != "total"]
    req, opt, aside = [], [], []
    for r in lines:
        if r["no"] not in SHORT_BUY:
            die("purchase line %s has no short name in SHORT_BUY" % r["no"])
        if r["no"] in SET_ASIDE:
            aside.append(r)
        elif r["optional"] == "yes" or r["no"] in TO_OPTIONAL:
            opt.append(r)
        elif r["optional"] == "no":
            req.append(r)
        else:
            die("purchase line %s: optional is %r" % (r["no"], r["optional"]))
    price = lambda r: int(r["usd_line_est"])
    s_req = sum(price(r) for r in req)
    s_moved = sum(price(r) for r in aside + opt if r["optional"] == "no")
    total = list_total()
    if csv_total and int(csv_total[0]["usd_line_est"]) != total:
        die("purchase_list.csv total %s differs from PURCHASE_LIST.md %d" % (csv_total[0]["usd_line_est"], total))
    if s_req + s_moved != total:
        die("bought parts: %d + %d set aside = %d, but the purchase list's total is %d" % (s_req, s_moved, s_req + s_moved, total))

    def table(rs):
        out = ["| # | Part | Buy | Link | Price USD |", "|---|---|---|---|---|"]
        for r in rs:
            out.append("| %s | %s | %s | [%s](%s) | %d |" % (r["no"], SHORT_BUY[r["no"]], buy_text(r["buy"]), supplier(r["exact_url"]),
                                                          r["exact_url"], price(r)))
        return out
    L = ["## 1. Parts to buy", "", "For one unit, with the materials for three filter cartridges.", ""]
    L += table(req)
    L += ["", "**Total, parts to buy: USD %d (estimates)**" % s_req, "", "### Optional", ""]
    L += table(opt)
    info = dict(required=len(req), optional=len(opt), set_aside=[r["no"] for r in aside], sum=s_req, list_total=total,
                moved=s_moved)
    return L, s_req, info


# ---------------------------------------------------------------------------------------------------------------------
# Section 2: custom parts
# ---------------------------------------------------------------------------------------------------------------------
SHORT_PART = {   # part number -> a short plain name
    "M-D01": "Glass dome", "M-D02": "Seat ring, rim under the glass", "M-D05": "Top ring, rim over the glass",
    "M-H01": "Hub", "M-H02": "Clamp nut", "M-C01": "Cartridge cap", "M-C02": "Nozzle ring", "M-K01": "Basket",
    "M-C10": "Filter frame", "M-C11": "Filter top grid", "M-T02": "Motor hat", "M-FW03": "Fan hub cup",
    "M-FW05": "Fan clamp ring", "M-S01": "Column sleeve", "M-S02": "Floor spacer", "M-FW01": "Lower drum",
    "M-F02": "Pilot sleeve", "M-F04": "Plunger plug", "M-F05": "Screw cap", "M-T01": "Drum top", "M-FW02": "Fan wheel",
    "M-G01": "Head base", "M-G09": "Latch bolt", "M-G02": "Head cap", "M-G03": "Button", "M-G06": "Light tray",
    "M-G08": "Window segment", "M-G07": "USB cover", "M-F01": "Inlet guard", "M-G05": "Spreader plate",
    "M-E01": "Head circuit board", "M-E02": "Fan circuit board",
    "M-X01": "Disc guide", "M-X08": "Lip template", "M-X09": "Potting stand", "M-X10": "Practice block",
    "M-X03A": "Template A", "M-X03B": "Template B", "M-X03C": "Template C", "M-X03D": "Template D", "M-X03E": "Template E",
    "M-X06a": "Hub spanner", "M-X06b": "Nut key", "M-X02a": "Pleating press, bottom comb", "M-X02b": "Pleating press, top comb",
    "M-X02c": "Holding comb",
}
PART_NOTE = {    # a few words, only where needed
    "M-H01": "custom thread: price may come later", "M-H02": "custom thread: price may come later",
    "M-G08": "1 file = 1 segment",
}
SPARE_WORTH = {   # part: how many more are worth ordering (small, cheap, easily lost or spoiled); everything else: none named
    "M-S01": 2, "M-S02": 2, "M-F04": 3, "M-F05": 4, "M-G01": 1, "M-G09": 1, "M-G08": 1, "M-G03": 1, "M-G07": 1,
}
JIG_NOTE = {
    "M-X03A": "cuts the red pan seal", "M-X03B": "cuts the glass seat gasket", "M-X03C": "cuts the hub gasket",
    "M-X03D": "cuts the nut gasket", "M-X03E": "cuts the basket mesh", "M-X06a": "holds the hub",
    "M-X06b": "turns the clamp nut", "M-X02a": "folds the filter paper", "M-X02b": "folds the filter paper",
    "M-X02c": "holds the filter while sealing", "M-X01": "guide to cut the filter disc", "M-X08": "guide to cut the filter lip",
    "M-X09": "stand for sealing the filter", "M-X10": "practice inserts (both used up)",
}
MATERIAL = [   # (start of R15's xometry_material, short text); the first match wins
    ("Aluminum 6061-T651", "Aluminum 6061-T651"), ("Aluminum 6061-T6", "Aluminum 6061-T6"),
    ("Acetal copolymer (POM-C)", "Acetal (POM-C, else Delrin 150), black"),
    ("Stainless Steel 304, 0.018 in", "Stainless 304, 0.020 in (else 0.018)"),
    ("Stainless Steel 304, 0.075 in", "Stainless 304, 0.075 in"), ("Stainless Steel 304", "Stainless steel 304"),
    ("Aluminum 5052-H32, 0.020 in", "Aluminum 5052-H32, 0.020 in"), ("Aluminum 5052-H32, 0.063 in", "Aluminum 5052-H32, 0.063 in"),
    ("Nylon 12 (PA 2200)", "Nylon 12 (PA 2200)"), ("Nylon 12 (PA 12)", "Nylon 12 (PA 12)"),
    ("TPU 88A (MJF); not TPU 95A", "TPU 88A (not 95A)"),
]
FINISH = [
    ("Anodize Type II (MIL-A-8625 Type II, Class 1), Clear", "anodize Type II clear, no bead blast"),
    ("Anodize Type II (MIL-A-8625 Type II, Class 2), Black", "anodize Type II black, no bead blast"),
    ("As machined", "as machined"), ("Standard (matte grey, UNDYED", "grey, NOT dyed"),
    ("Standard (natural white", "natural white, no dye"), ("Dyed Black", "dyed black"), ("none (as cut)", "as cut, deburred"),
]
HOW = [  # (xometry_service, words in xometry_process, short text)
    ("CNC Machining", "", "CNC machining"),
    ("3D Printing", "Multi Jet Fusion", "3D printing: HP Multi Jet Fusion"),
    ("3D Printing", "Selective Laser Sintering", "3D printing: Selective Laser Sintering"),
    ("Sheet Cutting", "laser", "Sheet cutting (laser)"),
    ("Sheet Metal Fabrication", "bending", "Sheet metal: laser cut + 1 bend"),
]
GROUPS = [("CNC Machining", "Machined parts"), ("3D Printing", "3D-printed parts"), ("Sheet", "Sheet-metal parts")]


def pick(table, text, what, pn):
    for key, short in table:
        if text.startswith(key):
            return short
    die("%s %s: no short text for %r (add it to %s)" % (pn, what, text[:60], what.upper()))


def how_made(r):
    for svc, word, short in HOW:
        if r["xometry_service"] == svc and word in r["xometry_process"]:
            return short
    die("%s: no short process for %r / %r" % (r["pn"], r["xometry_service"], r["xometry_process"]))


def newest(folder, pn, name, ext):
    pat = re.compile(r"^P1_%s_%s_r(\d+)\.%s$" % (re.escape(pn), re.escape(name), ext))
    hits = sorted(((int(m.group(1)), f) for f in os.listdir(folder) for m in [pat.match(f)] if m))
    return os.path.join(folder, hits[-1][1]) if hits else None


def one_solid(step):
    """A supplier's upload takes one solid a file: the STEP text must hold exactly one solid and no closed hollow inside it."""
    text = open(step, encoding="utf-8", errors="replace").read()
    n, voids = text.count("MANIFOLD_SOLID_BREP("), text.count("BREP_WITH_VOIDS(")
    if n != 1 or voids:
        die("%s holds %d solids and %d solids with a closed hollow: a part file for upload must hold exactly one plain solid "
            "(run proto/cad/p1/export.py; several identical pieces: give the module a part_frame entry)" % (rel(step), n, voids))


def qty_one(pn, qty):
    """(pieces used in one unit, spares the order sheet adds) from order.py's quantity."""
    if isinstance(qty, int):
        used = order.USED.get(pn, 1)
        return used, qty - used
    m = re.search(r"\((\d+) used, (\d+) spare", qty)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.match(r"(\d+) \(\+(\d+) spare", qty)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.match(r"(\d+)", qty)
    if m:
        used = order.USED.get(pn, 1)
        return used, int(m.group(1)) - used
    if pn == "M-D01":
        return 1, 0
    die("%s: quantity %r not understood" % (pn, qty))


def threads_index():
    p = os.path.join(THREADS, "index.csv")
    if not os.path.isfile(p):
        return {}, "build/threads/index.csv is not there yet: drawing column shows '-'"
    idx = {}
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        idx[r["pn"]] = r
    return idx, None


def r15():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "proto", "research", "R15_xometry_parts.csv"), encoding="utf-8")))
    return {r["pn"]: r for r in rows}


def section_custom():
    x = r15()
    tidx, tmsg = threads_index()
    warnings = [tmsg] if tmsg else []
    linked = []
    zip_files = []           # (path in zip, file on disk)
    parts = {r[0]: r for r in order.PARTS}
    tools = {t[0]: t for t in order.TOOLS}
    for pn in tools:
        if not pn.startswith("M-X"):
            die("tool %s does not start with M-X" % pn)
    jig_pns = [pn for pn in parts if pn.startswith("M-X")] + list(tools)
    jig_pns = [pn for pn in ["M-X03A", "M-X03B", "M-X03C", "M-X03D", "M-X03E", "M-X06a", "M-X06b", "M-X02a", "M-X02b", "M-X02c",
                             "M-X01", "M-X08", "M-X09", "M-X10"] if pn in jig_pns] + [pn for pn in jig_pns if pn not in JIG_NOTE]
    placed = set()

    def name_of(pn):
        if pn not in SHORT_PART:
            die("%s has no short name in SHORT_PART" % pn)
        return "%s (%s)" % (SHORT_PART[pn], pn)

    def files_cell(pn, name, folder):
        step = newest(STEP_DIR, pn, name, "step")
        if not step:
            die("no STEP file for %s %s in %s" % (pn, name, rel(STEP_DIR)))
        one_solid(step)
        cell = [link(os.path.basename(step), step)]
        zip_files.append((folder + "/" + os.path.basename(step), step))
        dxf = newest(DWG_DIR, pn, name, "dxf")
        if dxf:
            cell.append(link("dxf", dxf))
            zip_files.append((folder + "/flat_parts_dxf/" + os.path.basename(dxf), dxf))
        return ", ".join(cell)

    def drawing_cell(pn, folder):
        if pn not in tidx:
            return "-"
        f = os.path.join(THREADS, tidx[pn]["file"])
        if not os.path.isfile(f):
            warnings.append("drawing %s is listed in build/threads/index.csv but not there yet" % tidx[pn]["file"])
            return "coming"
        zip_files.append((folder + "/thread_drawings/" + os.path.basename(f), f))
        linked.append(pn)
        return link(os.path.basename(f), f)

    head = ["| # | Part | Qty | How it is made | Material and finish | Part file | Thread drawing | Note |",
            "|---|---|---|---|---|---|---|---|"]
    L = head[:]
    n = 0
    counts = {}
    for key, title in GROUPS:
        L.append("| | **%s** | | | | | | |" % title)
        for pn, row in parts.items():
            if pn.startswith("M-X") or pn not in x or not x[pn]["xometry_service"].startswith(key):
                continue
            r = x[pn]
            used, spare = qty_one(pn, row[8])
            note = [PART_NOTE[pn]] if pn in PART_NOTE else []
            # the lead's ruling (brief 10.55): the table is for ONE unit; a spare is named only for small, cheap or easily spoiled
            # parts; the cartridge's frame and grid are counted for three cartridges and one for the heat test
            if pn in ("M-C10", "M-C11"):
                used, spare = used + spare, 0
                note.append("3 filters + 1 for the heat test")
            elif pn in SPARE_WORTH and spare > 0:
                note.append("worth ordering %d more" % min(spare, SPARE_WORTH[pn]))
            n += 1
            counts[title] = counts.get(title, 0) + 1
            L.append("| %d | %s | %d | %s | %s, %s | %s | %s | %s |" % (
                n, name_of(pn), used, how_made(r), pick(MATERIAL, r["xometry_material"], "material", pn),
                pick(FINISH, r["xometry_finish"], "finish", pn), files_cell(pn, row[1], "1_xometry"),
                drawing_cell(pn, "1_xometry"), "; ".join(note) or "-"))
            placed.add(pn)
    # the two circuit boards
    L.append("| | **Circuit boards (not Xometry: JLCPCB, whose part numbers the files use)** | | | | | | |")
    jl = os.path.join(ROOT, "proto", "order", "JLCPCB")
    for pn, name, sub, bom, mask in (("M-E01", "head-board", "head_board", "_bom_jlc_r4.csv", "white"),
                                     ("M-E02", "fan-board", "fan_board", "_bom_jlc.csv", "green")):
        d = os.path.join(jl, sub)
        g, b, c = (os.path.join(d, "P1_%s_%s%s" % (pn, name, s)) for s in ("_gerbers.zip", bom, "_cpl_jlc.csv"))
        for f in (g, b, c):
            zip_files.append(("3_circuit_boards/" + sub + "/" + os.path.basename(f), f))
        n += 1
        counts["boards"] = counts.get("boards", 0) + 1
        L.append("| %d | %s | 1 | JLCPCB: board made and assembled | 4 layers, %s colour | %s, %s, %s | - | smallest order: 2 assembled |" % (
            n, name_of(pn), mask, link("board files (zip)", g), link("parts list", b), link("placement", c)))
        placed.add(pn)
    # the glass dome
    L.append("| | **Glass dome (not Xometry: a pan-lid glass factory)** | | | | | | |")
    gd = os.path.join(ROOT, "proto", "order", "glass_dome")
    pdf, dxf = os.path.join(gd, "P1_M-D01_glass_dome.pdf"), os.path.join(gd, "P1_M-D01_glass_dome.dxf")
    for f in (pdf, dxf):
        zip_files.append(("4_glass_dome/" + os.path.basename(f), f))
    n += 1
    L.append("| %d | %s | 1 | Pan-lid glass factory | tempered glass 3 mm, clear | %s, %s | - | ask for a quote and samples |" % (
        n, name_of("M-D01"), link("drawing (pdf)", pdf), link("dxf", dxf)))
    placed.add("M-D01")
    custom_rows = n

    J = head[:]
    j = 0
    for pn in jig_pns:
        name = parts[pn][1] if pn in parts else tools[pn][1]
        qty = parts[pn][8] if pn in parts else tools[pn][5]
        qty = qty if isinstance(qty, int) else int(re.match(r"\d+", qty).group(0))
        r = x.get(pn)
        if r is None:
            die("%s has no row in R15_xometry_parts.csv" % pn)
        if r["xometry_service"] == "not at Xometry":
            how, mat = "3D printing, any process (or print it yourself)", "any rigid plastic, any colour"
        else:
            how = how_made(r)
            mat = "%s, %s" % (pick(MATERIAL, r["xometry_material"], "material", pn), pick(FINISH, r["xometry_finish"], "finish", pn))
            mat = mat.replace("dyed black", "grey (no dye needed)")
        j += 1
        J.append("| Jig %d | %s | %d | %s | %s | %s | - | **JIG**: %s |" % (j, name_of(pn), qty, how, mat, files_cell(pn, name, "2_jigs"),
                                                                       JIG_NOTE.get(pn, "assembly aid")))
        placed.add(pn)
    missing = [pn for pn in list(parts) + list(tools) if pn not in placed]
    if missing:
        die("order.py parts in neither table: " + ", ".join(missing))

    zp = link("Download all custom part files (zip)", OUT_ZIP) if os.path.isfile(OUT_ZIP) else "[Download all custom part files (zip)](build/P1_custom_parts.zip)"
    S = ["## 2. Custom parts", "", "**%s**" % zp, "",
         "How to get the price:", "",
         "1. Go to xometry.com, Instant Quote. Upload the STEP files from the zip's folder `1_xometry` (jigs: `2_jigs`).",
         "2. For each part, pick what its row says. Where the row has a drawing, attach that PDF (folder `thread_drawings`) and answer yes to threads (if it shows threads) and to tight tolerances.",
         "3. Set Manufacturing Origin to United States (no import tariffs). Read the price.", "",
         "Qty is for one unit. The circuit boards and the glass dome are not made by Xometry: send their files to "
         "JLCPCB (jlcpcb.com) and to a pan-lid glass factory.", ""]
    S += L
    S += ["", "### Jigs and tools (not on the product)", "", "Order them with the parts, or print the plastic ones on any 3D printer.", ""]
    S += J
    S += ["", "**Total, custom parts: from your quote: ____**"]
    info = dict(custom=custom_rows, jigs=j, groups=counts, warnings=warnings, drawings=len(linked))
    return S, zip_files, info


# ---------------------------------------------------------------------------------------------------------------------
# Section 3: assembly (hand-written text; '+ ' lines become steps numbered through)
# ---------------------------------------------------------------------------------------------------------------------
def section_assembly():
    src = open(must_exist(STEPS_MD), encoding="utf-8").read().splitlines()
    L, n = ["## 3. Assembly", ""], 0
    started = False
    for line in src:
        if line.startswith("<!--"):
            continue
        if line.startswith("# "):            # the file's own title is not pasted
            started = True
            continue
        if not started or (not line.strip() and L[-1] == ""):
            continue
        if line.startswith("+ "):
            n += 1
            L.append("%d. %s" % (n, line[2:]))
        else:
            L.append(line)
    while L and not L[-1].strip():
        L.pop()
    if n == 0:
        die("build/assembly_steps.md has no '+ ' step lines")
    return L, n


# ---------------------------------------------------------------------------------------------------------------------
def write_zip(files):
    seen = {}
    for arc, path in files:
        must_exist(path)
        if arc in seen and seen[arc] != path:
            die("two files would have the same name in the zip: " + arc)
        seen[arc] = path
    tmp = OUT_ZIP + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc in sorted(seen):
            zi = zipfile.ZipInfo(arc, date_time=(2026, 12, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            with open(seen[arc], "rb") as f:
                z.writestr(zi, f.read())
    os.replace(tmp, OUT_ZIP)
    return len(seen)


def main():
    buy, s_buy, ibuy = section_buy()
    custom, zip_files, icus = section_custom()
    nzip = write_zip(zip_files)
    custom, zip_files, icus = section_custom()      # again, now that the zip exists, so its link is checked
    asm, nsteps = section_assembly()
    top = ["# P1: build one unit", "",
           "This page is everything needed to build one P1 lid: what to buy, what to have made, how to put it together, and the cost.",
           "Nothing has been built yet: the first build is the real test.",
           "Links and prices of bought parts were read in search results: open each page before paying.",
           "Custom part prices come from the supplier's quote: upload the files and read the price.", ""]
    cost = ["## 4. Cost for one unit", "",
            "| What | USD |", "|---|---|",
            "| Parts to buy | %d (est.) |" % s_buy,
            "| Custom parts at Xometry | from your quote: ____ |",
            "| Two circuit boards, assembled | from the JLCPCB quote: ____ |",
            "| Glass dome | from the glass factory's quote: ____ |",
            "| **Total for one unit** | **____** |", "",
            "Prices of bought parts are estimates read in search results."]
    md = top + buy + [""] + custom + [""] + asm + [""] + cost
    md.append("")
    md.append("<!-- Written by build/make_build_md.py from the repository's data. Do not edit by hand: change the data or "
              "build/assembly_steps.md and run the script again. -->")
    text = "\n".join(md) + "\n"
    # every relative link in the page must exist
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if not re.match(r"https?://", target) and not os.path.isfile(os.path.join(ROOT, target)):
            die("BUILD.md links a file that does not exist: " + target)
    open(OUT_MD, "w", encoding="utf-8").write(text)
    print("BUILD.md written: %d bought rows (+%d optional; set aside: %s), sum USD %d (list total %d = sum + %d set aside or optional)"
          % (ibuy["required"], ibuy["optional"], ", ".join(ibuy["set_aside"]) or "none", ibuy["sum"], ibuy["list_total"], ibuy["moved"]))
    print("custom rows %d %s; jig rows %d; thread drawings linked %d; steps %d; zip %s (%d files)"
          % (icus["custom"], icus["groups"], icus["jigs"], icus["drawings"], nsteps, rel(OUT_ZIP), nzip))
    for w in icus["warnings"]:
        print("WARNING: " + w)


if __name__ == "__main__":
    main()
