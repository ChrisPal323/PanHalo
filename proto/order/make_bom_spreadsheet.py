"""P1 r4 bill of materials: one workbook (.xlsx, made to import cleanly into Google Sheets) and one CSV per tab.

    python3 make_bom_spreadsheet.py

Writes proto/order/P1_r4_BOM.xlsx and proto/order/bom/*.csv. Every cell comes from the repository's own files, read at run time:
  bought parts   proto/order/purchase_list.csv, PURCHASE_LIST.md (its total), make_purchase_list.py (its section comments give
                 the groups), proto/cad/p1/out/fasteners_r4.csv (pack sizes, where used)
  made parts     proto/cad/p1/order.py (PARTS, TOOLS, HOME_PRINT, USED), proto/order/ORDER_GUIDE.md (gate per part),
                 proto/cad/p1/out/parts.json (mass), the files in proto/order/<folder>/ (what to upload),
                 proto/cad/p1/out/step/*.step (size; read with CadQuery one file at a time, cached in bom_step_sizes.json),
                 proto/research/R15_xometry_parts.csv IF IT EXISTS (the Xometry choice per part)
  boards         proto/pcb/PCBWAY_ORDER.md section 2, proto/order/JLCPCB/SIMPLIFIED_BUILD.md section 6, the files in
                 proto/order/JLCPCB/ and proto/order/PCBWay_PCB/
Re-runnable: the same inputs give the same bytes (fixed timestamps inside the file).
"""
import csv
import datetime
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import zipfile
from urllib.parse import urlparse

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.dirname(HERE)
P1 = os.path.join(PROTO, "cad", "p1")
sys.path.insert(0, P1)
import order  # noqa: E402  (proto/cad/p1/order.py: only its tables are used; its main() is not run)
import revision  # noqa: E402

OUT_XLSX = os.path.join(HERE, "P1_r4_BOM.xlsx")
OUT_CSV = os.path.join(HERE, "bom")
CACHE = os.path.join(HERE, "bom_step_sizes.json")
R15 = os.path.join(PROTO, "research", "R15_xometry_parts.csv")
XOM_MISSING = "see proto/order/XOMETRY_ROUTE.md (being written)"
TITLE = "P1 r4 bill of materials"
DATE = "1 December 2026"
FIXED_TIME = datetime.datetime(2026, 12, 1, 12, 0, 0)

FONT = Font(name="Arial", size=10)
BOLD = Font(name="Arial", size=10, bold=True)
TITLE_FONT = Font(name="Arial", size=14, bold=True)
LINK_FONT = Font(name="Arial", size=10, color="0563C1", underline="single")
HEAD_FILL = PatternFill("solid", fgColor="DDEBF7")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")   # cells the founder fills in
TOTAL_FILL = PatternFill("solid", fgColor="F2F2F2")
WRAP = Alignment(wrap_text=True, vertical="top")
TOP = Alignment(vertical="top")


def rel(p):
    return os.path.relpath(p, os.path.dirname(PROTO))


# ============================================================================================================ bought parts
def purchase_groups():
    """Group of each purchase line: the section comments of make_purchase_list.py ('# ---- <name>'), with the generator's
    'filter and carbon' section split after line 19b (lines 20 to 28 are sealants, grease, tape and pads)."""
    label = {"order first": "1 Order first: motor, battery, cables, wire",
             "fasteners (McMaster-Carr)": "2 Screws, inserts, plungers, insert tips (McMaster-Carr)",
             "the two stated exceptions (10.23 item 4)": "3 Screws not sold by McMaster-Carr; shim washers",
             "silicone": "4 Silicone sheet, sponge, tube, cord; wire cloth",
             "filter and carbon": "5 Filter media and carbon",
             "home printing": "7 Filament for the home prints",
             "tools": "8 Tools"}
    after_19b = "6 Sealants, grease, tape, pads, paint pen"
    groups, cur = {}, None
    seen_19b = False
    for line in open(os.path.join(HERE, "make_purchase_list.py")):
        m = re.match(r"\s*# -{10,}\s*(.+?)\s*$", line)
        if m:
            cur = label.get(m.group(1), m.group(1))
            continue
        for no in re.findall(r'(?:no="|keep\("|fl\(")([0-9]+[a-z]?)"', line):
            if cur is None:
                continue
            g = cur
            if cur.startswith("5 ") and seen_19b and no not in ("18", "18b", "19", "19b"):
                g = after_19b
            if no == "19b":
                seen_19b = True
            groups.setdefault(no, g)
    return groups


HOSTS = {"amazon.com": "Amazon", "mcmaster.com": "McMaster-Carr", "digikey.com": "Digi-Key", "digikey.co.uk": "Digi-Key (UK)",
         "mouser.com": "Mouser", "pyrodrone.com": "Pyrodrone", "banggood.com": "Banggood", "accu-components.com": "Accu",
         "aspenfasteners.com": "Aspen Fasteners", "zoro.com": "Zoro", "twpinc.com": "TWP Inc.", "onlinemetals.com": "OnlineMetals",
         "staples.com": "Staples", "walmart.com": "Walmart", "fibertex.com": "Fibertex (sample request)",
         "filtech.de": "Filtech exhibitor page", "klcintl.com": "KLC International", "ellsworth.com": "Ellsworth Adhesives",
         "applied.com": "Applied Industrial", "boeing.com": "Boeing Distribution", "testequity.com": "TestEquity",
         "hisco.com": "HISCO", "cshyde.com": "CS Hyde", "lowes.com": "Lowe's"}


def supplier(url):
    if not url:
        return ""
    host = urlparse(url).netloc.lower()
    for k in sorted(HOSTS, key=len, reverse=True):
        if host == k or host.endswith("." + k):
            return HOSTS[k]
    return host


def md_part_cells():
    """The bold name of each line in PURCHASE_LIST.md's table, and the table's total (USD)."""
    bold, total = {}, None
    for l in open(os.path.join(HERE, "PURCHASE_LIST.md")):
        if not l.startswith("| "):
            continue
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        m = re.search(r"Total \(estimate\)\*\*[ |]*\*\*([0-9.]+)\*\*", l)
        if m:
            total = float(m.group(1))
        elif len(c) >= 2 and re.match(r"^[0-9]+[a-z]?$", c[0]):
            m = re.match(r"\*\*(.+?)\*\*", c[1])
            bold[c[0]] = m.group(1) if m else c[1]
    return bold, total


def short_item(no, bold, part):
    s = bold
    m = re.match(r"McMaster-Carr \S+$", s)
    if m:   # McMaster lines: the bold text is only the number; the name follows it
        s = part.split(": ", 1)[1] if ": " in part else part
        s = s.split(" (")[0]
    s = re.sub(r"\s*\((?:[^()]*brief[^()]*)\)", "", s)
    if re.match(r"^(OPTION|Exception|Filter media|Carbon|ONLY IF)", s) and ": " in s:
        s = s.split(": ", 1)[1]
    s = s.replace("**", "")
    if len(s) > 80:
        s = re.sub(r"\s*\([^()]*\)", "", s)
    if len(s) > 80:
        s = s[:77].rsplit(" ", 1)[0] + " ..."
    return s


def num(v):
    f = float(v)
    return int(f) if f == int(f) else f


def bought_rows():
    groups = purchase_groups()
    bold, md_total = md_part_cells()
    fast = {r["mcmaster_pn"]: r for r in csv.DictReader(open(os.path.join(P1, "out", "fasteners_r4.csv"))) if r["mcmaster_pn"] != "none"}
    rows, csv_total = [], None
    for r in csv.DictReader(open(os.path.join(HERE, "purchase_list.csv"))):
        if r["no"] == "total":
            csv_total = float(r["usd_line_est"])
            continue
        spec = r["part_number_or_spec"]
        m = re.search(r"McMaster-Carr (\w+)", r["part"])
        if m and m.group(1) in fast:
            f = fast[m.group(1)]
            spec = "McMaster-Carr %s: %s. Pack size: %s. Where used (model): %s" % (m.group(1), f["description"], f["pack_size"], f["where_used"])
        spec += ".\nWhat to match: " + r["part"]
        rows.append(dict(line=r["no"], group=groups.get(r["no"], "UNGROUPED"), item=short_item(r["no"], bold.get(r["no"], r["part"]), r["part"]),
                         spec=spec, supplier=supplier(r["exact_url"]), used=r["needed"], buy=r["buy"], usd=num(r["usd_line_est"]),
                         req="option" if r["optional"] == "yes" else "required", url=r["exact_url"],
                         conf=r["confirmed_how"] + ("" if r["price_is_estimate"] == "no" else " Price: estimate."),
                         alt=r["alternate"], alt_url=r["alt_url"], check=r["check_on_arrival"]))
    rows.sort(key=lambda d: (d["group"], [int(x) if x.isdigit() else x for x in re.findall(r"\d+|\D+", d["line"])]))
    return rows, md_total, csv_total


# ============================================================================================================== made parts
SERVICE_GROUP = {order.GLASS: "1 Glass (factory, quote request)", order.PRINT3D: "2 3D printed", order.CNC: "3 Machined (CNC)",
                 order.SHEET: "4 Sheet, laser cut"}
FOLDERS = ["PCBWay_CNC", "PCBWay_3D_printing", "PCBWay_sheet_metal", "glass_dome", "home_print"]
GATES = {"gate G (glass)": "Gate G: after a pan-lid glass factory has confirmed the dome's section in writing (order guide, step 8)",
         "gate M (motor)": "Gate M: after the motors have arrived and passed the ruler checks (order guide, step 7)",
         "gate P (plunger page)": "Gate P: after you have read the McMaster page of the ball plunger 85015A46 (order guide, step 4)",
         "gates L and P": "Gates L and P: after the light bench test and the button wobble test with home prints, and after reading the "
                          "plunger page 85015A46 (order guide, steps 3 and 4)",
         "- (day 1: the quote request)": "Day 1: send the quote request (order guide, step 1); the factory's samples come first",
         "-": "no gate: can be ordered now (order guide, step 6)"}


def guide_gates():
    g = {}
    for l in open(os.path.join(HERE, "ORDER_GUIDE.md")):
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        if len(c) == 7 and re.match(r"^M-[A-Z0-9]+[a-z]?$", c[0]):
            g[c[0]] = c[5]
    return g


def order_files(pn):
    """Real files for this part in the order tree: (folder, [files to upload], order sheet or '')."""
    for fol in FOLDERS:
        d = os.path.join(HERE, fol)
        names = sorted(os.listdir(d))
        mine = [n for n in names if n.startswith("P1_%s_" % pn)]
        if fol == "glass_dome" and pn == "M-D01":
            mine = [n for n in names if not n.endswith(".md") or "RFQ" in n]
        if mine:
            up = [n for n in mine if n.lower().endswith((".step", ".pdf", ".dxf"))]
            other = [n for n in mine if n not in up]
            sheet = [n for n in names if n.startswith(pn + "_") and n.endswith("_order-sheet.md")]
            return fol, up + other, (sheet[0] if sheet else "")
    return "", [], ""


def step_file(pn, name, files):
    for f in files:
        f = revision.fix_names(f)
        if f.startswith("out/step/") and os.path.exists(os.path.join(P1, f)):
            return os.path.join(P1, f)
    d = os.path.join(P1, "out", "step")
    c = sorted(n for n in os.listdir(d) if re.match(r"P1_%s_%s_r\d+\.step$" % (re.escape(pn), re.escape(name)), n))
    return os.path.join(d, c[-1]) if c else ""


BBOX_CODE = r"""
import json, sys
import cadquery as cq
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
wp = cq.importers.importStep(sys.argv[1])
solids = wp.solids().vals()
def box(s):
    b = Bnd_Box(); BRepBndLib.AddOptimal_s(s.wrapped, b, False, False)
    x0, y0, z0, x1, y1, z1 = b.Get(); return [x1 - x0, y1 - y0, z1 - z0]
whole = box(wp.val() if len(wp.vals()) == 1 else cq.Compound.makeCompound(solids))
big = max(solids, key=lambda s: s.Volume()) if solids else None
print(json.dumps({"solids": len(solids), "whole": whole, "largest": box(big) if big else whole}))
"""


def step_sizes(paths):
    """Bounding box of each STEP file (mm), read with CadQuery in a separate process, one file at a time; cached by file hash."""
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    changed = False
    out = {}
    for p in paths:
        if not p:
            continue
        h = hashlib.sha1(open(p, "rb").read()).hexdigest()
        key = os.path.basename(p)
        if key not in cache or cache[key].get("sha1") != h:
            print("reading", key, flush=True)
            r = subprocess.run([sys.executable, "-c", BBOX_CODE, p], capture_output=True, text=True, timeout=600)
            line = [l for l in r.stdout.splitlines() if l.startswith("{")]
            if r.returncode != 0 or not line:
                raise SystemExit("STEP read failed: %s\n%s" % (p, r.stderr[-2000:]))
            d = json.loads(line[-1])
            d = {"sha1": h, "solids": d["solids"], "whole": [round(v, 2) for v in d["whole"]], "largest": [round(v, 2) for v in d["largest"]]}
            cache[key] = d
            changed = True
        out[p] = cache[key]
    if changed:
        with open(CACHE, "w") as f:
            json.dump(dict(sorted(cache.items())), f, indent=1, sort_keys=True)
            f.write("\n")
    return out


def size_text(d):
    if not d:
        return ""
    s = " x ".join("%.1f" % v for v in d["largest"])
    if d["solids"] > 1:
        s += " (one piece; the file holds %d solids, %s together)" % (d["solids"], " x ".join("%.1f" % v for v in d["whole"]))
    return s


def masses():
    m = {}
    for x in json.load(open(os.path.join(P1, "out", "parts.json"))):
        if x["pn"].startswith("M-") and x["pn"] not in m and not x.get("variant", "").startswith("open"):
            m[x["pn"]] = x
    return m


def qty_split(pn, qty):
    """(used, spare, order quantity) from order.py's quantity and USED table; None where the source gives no number."""
    if isinstance(qty, int):
        u = order.USED.get(pn, 1)
        if pn in ("M-C10", "M-C11"):
            u = 3
        return u, qty - u, qty
    m = re.match(r"^(\d+)", str(qty))
    if not m:
        return 1, None, None
    n = int(m.group(1))
    m2 = re.search(r"(\d+) used, (\d+) spare", str(qty))
    if m2:
        return int(m2.group(1)), int(m2.group(2)), n
    return None, None, n


BOILER = [order.REMARK_AL % "black", order.REMARK_AL % "clear", order.REMARK_MJF, order.REMARK_SS]
CRIT = re.compile(r"\+-|\+0|0/-|/0\b|H7|6H|6g|\bM\d|thread|[Mm]ask|ON PURPOSE|intended|PAIR|confirm|not negotiable|THE STEP FILE|"
                  r"NO THREADS|TOP FACE|keep|do not|never|NOT|flat within|Ra \d|[Bb]end", re.S)


def critical(pn, service, material, remark, qty_txt):
    base = remark
    for b in BOILER:
        base = base.replace(b, "")
    base = re.sub(r"\s*\[REVIEW [^\]]*\]", "", base)
    base = base.replace(order.REMARK_SHEET % "", "").replace(order.REMARK_SHEET % ", except M-X06b: one bend of 50 deg at the disc's edge, inside radius 2.0 (please bend it: the assembly needs no vice)", "One bend of 50 deg, inside radius 2.0.")
    sent = [s.strip() for s in re.split(r"(?<=[.:])\s+(?=[A-Z0-9])", base) if s.strip()]
    keep = [s for s in sent if CRIT.search(s)]
    head = []
    if service == order.CNC and "Aluminum" in material:
        head.append("Anodise Type II, NO bead blasting; every thread, tight tolerance and masking is on the drawing PDF (tapped holes are at tap-drill size in the STEP).")
    elif service == order.CNC:
        head.append("As machined, no finish; untoleranced ISO 2768-m; tolerances on the drawing PDF.")
    elif service == order.PRINT3D and "TPU" not in material:
        if pn in ("M-C10", "M-C11"):
            head.append("MJF PA12, natural grey, NEVER dyed, painted or glass-filled.")
        else:
            head.append("MJF PA12 (not SLS, not glass-filled); black by dyeing or natural grey; NEVER spray paint; keep every hole, slot and slit open.")
    elif service == order.PRINT3D:
        head.append("FDM, TPU 95A (flexible), black, as printed; no supports.")
    elif service == order.SHEET:
        head.append("Laser cut, +-0.1 wanted (+-0.2 accepted), deburr all edges.")
    if qty_txt and not isinstance(qty_txt, int) and not re.match(r"^\d", str(qty_txt)):
        head.append("Quantity: %s." % qty_txt)
    return " ".join(head + keep)


def short_what(title):
    """'What it is (short)': the title up to its first colon; a long one without its brackets, cut at a comma or 'with'."""
    s = title.split(":")[0]
    if len(s) > 45:
        s = re.sub(r"\s*\([^)]*\)", "", s)
        seg = s.split(",")
        s = seg[0] if len(seg[0]) >= 20 or len(seg) == 1 else seg[0] + "," + seg[1]
        if len(s) > 45 and " with " in s:
            s = s.split(" with ")[0]
    return s


def neutral(remark):
    s = re.sub(r"\s*\[REVIEW [^\]]*\]", "", remark)
    s = s.replace("if PCBWay does not", "if you do not").replace("PCBWay", "the supplier")
    return s


def read_r15():
    if not os.path.exists(R15):
        return {}, "missing"
    rows = {}
    try:
        for r in csv.DictReader(open(R15, encoding="utf-8")):
            if r.get("pn"):
                rows[r["pn"].strip()] = r
    except Exception as e:   # a half-written file: the cells fall back to the pointer text
        return {}, "unreadable (%s)" % e
    return rows, "%d rows" % len(rows)


def made_rows():
    gates = guide_gates()
    mass = masses()
    xo, xo_state = read_r15()
    rows = []
    allrows = list(order.PARTS) + [order.tool_fields(*t) for t in order.TOOLS]
    tools = {t[0] for t in order.TOOLS}
    steps = {}
    for r in allrows:
        pn, name, title, service, process, material, colour, finish, qty, files, remark, arrival, gate = r
        if service not in SERVICE_GROUP:
            continue   # home prints: tab 4
        steps[pn] = step_file(pn, name, files)
    sizes = step_sizes([steps[k] for k in steps])
    for r in allrows:
        pn, name, title, service, process, material, colour, finish, qty, files, remark, arrival, gate = r
        if service not in SERVICE_GROUP:
            continue
        used, spare, oq = qty_split(pn, qty)
        fol, up, sheet = order_files(pn)
        what = short_what(title)
        if pn in tools and "assembly aid" not in what:
            what += " (assembly aid)"
        m = mass.get(pn)
        g = None
        if m:
            n = m["qty"] if m["qty"] == order.USED.get(pn, 1) else 1
            g = round(m["mass_g"] / n, 2)
        x = xo.get(pn)
        if x:
            xcells = [x.get("xometry_service", ""), x.get("xometry_process", ""), x.get("xometry_material", ""), x.get("xometry_finish", ""),
                      x.get("xometry_options", ""), ((x.get("xometry_notes") or "") + (" " if x.get("xometry_notes") else "") +
                                                     "How confirmed: " + (x.get("how_confirmed") or "UNCONFIRMED")).strip()]
        else:
            xcells = [XOM_MISSING] * 6
        gl = gates.get(pn, "")
        gate_txt = GATES.get(gl, gl)
        if gate and gl != "gates L and P":
            gate_txt = gl[0].upper() + gl[1:] + ": " + gate   # the guide's gate name with order.py's own sentence
        elif gate:
            gate_txt += ". " + gate
        pcbway = "%s: %s; %s; colour: %s; finish: %s" % (service, process, material, colour, finish) if service != order.GLASS else \
            "not a PCBWay part: a pan-lid glass factory, by the quote request (see Files)"
        rows.append(dict(pn=pn, name=name.replace("-", " "), what=what, group=SERVICE_GROUP[service], used=used, spare=spare, qty=oq,
                         process=process, material=material, colfin="%s; %s" % (colour, finish),
                         crit=critical(pn, service, material, remark, qty), size=size_text(sizes.get(steps[pn])), mass=g,
                         files=("%s (folder proto/order/%s/)%s" % (", ".join(up), fol, ("; order sheet " + sheet) if sheet else "")) if fol else "",
                         x=xcells, pcbway=pcbway, notes=neutral(remark), gate=gate_txt))
    rows.sort(key=lambda d: d["group"])   # stable: order.py's order inside each group
    return rows, xo_state, len(xo)


# ================================================================================================================ boards
def md_table_after(text, marker):
    i = text.index(marker)
    rows = []
    for l in text[i:].split("\n")[1:]:
        if l.startswith("|"):
            c = [x.strip() for x in l.strip().strip("|").split(" | ")]
            if set("".join(c)) <= set("-|: "):
                continue
            rows.append(c)
        elif rows:
            break
    return rows[0], rows[1:]


def strip_md(s):
    return s.replace("**", "").replace("`", "")


def board_rows():
    txt = open(os.path.join(PROTO, "pcb", "PCBWAY_ORDER.md")).read()
    _, bare = md_table_after(txt, "**(a) The bare board")
    _, asm = md_table_after(txt, "**(b) Assembly")
    get = lambda rows, k: [r for r in rows if r[0].startswith(k)][0]
    qb, qa = get(bare, "Quantity"), get(asm, "Quantity")
    num = lambda s: int(re.match(r"\d+", s).group(0))
    rows = []
    S = "1 What to order"
    rows.append([S, "Boards in total (bare PCB quantity on the form)", num(qb[1]), num(qb[2]), "proto/pcb/PCBWAY_ORDER.md 2(a); the same on JLCPCB's form"])
    rows.append([S, "Of these, assembled (PCB assembly quantity)", num(qa[1]), num(qa[2]), strip_md(qa[3])])
    rows.append([S, "Of these, left bare", "=C2-C3", "=D2-D3", "formula: total minus assembled"])
    rows.append([S, "Order one route only", "JLCPCB (checked package) OR PCBWay (option)", "the same", "never order the same board from both (order guide section 5)"])
    rows.append([S, "Xometry", "not for the boards", "not for the boards", "Xometry does not make assembled boards (lead's note; not checked on Xometry's pages here: UNCONFIRMED). Order the boards from JLCPCB or PCBWay."])
    for r in bare:
        rows.append(["2 Board settings (bare board)", strip_md(r[0]), strip_md(r[1]), strip_md(r[2]), strip_md(r[3])])
    for r in asm:
        rows.append(["3 Assembly settings", strip_md(r[0]), strip_md(r[1]), strip_md(r[2]), strip_md(r[3])])
    # JLCPCB route: SIMPLIFIED_BUILD.md section 6, bullets of '**1. Head board' and '**2. Fan board'
    sb = open(os.path.join(HERE, "JLCPCB", "SIMPLIFIED_BUILD.md")).read()
    sec = sb[sb.index("## 6. Order checklist"):sb.index("## 7.")]
    def bullets(start, end):
        part = sec[sec.index(start):sec.index(end)]
        return [strip_md(l[2:]) for l in part.split("\n") if l.startswith("- ")]
    hb, fb = bullets("**1. Head board", "**2. Fan board"), bullets("**2. Fan board", "**3. Placement")
    for i in range(max(len(hb), len(fb))):
        rows.append(["4 JLCPCB route (the checked package)", "Form step %d" % (i + 1), hb[i] if i < len(hb) else "", fb[i] if i < len(fb) else "",
                     "proto/order/JLCPCB/SIMPLIFIED_BUILD.md section 6 (paths there are under proto/pcb/; copies in proto/order/JLCPCB/)"])
    rows.append(["5 PCBWay route (the option)", "Remarks to paste", "see proto/pcb/PCBWAY_ORDER.md section 2 (board and assembly remarks)", "the same",
                 "equivalent parts only for resistors and capacitors of the same value, size, tolerance and voltage (brief 10.52 item 4)"])
    desc = {"gerbers.zip": "Gerber archive (upload)", "bom_jlc_r4.csv": "parts list, r4: all 18 LEDs white (upload this one for the head board)",
            "bom_jlc.csv": "parts list as released (head: the alternative with amber and red; fan: upload this one)",
            "cpl_jlc.csv": "placement file (upload)", "bom_full.csv": "full parts list with makers' part numbers (to check the LCSC numbers; not uploaded)",
            "bom_pcbway_r4.csv": "parts list for PCBWay, r4 (upload)", "bom_pcbway.csv": "parts list for PCBWay (upload)",
            "pos_pcbway.csv": "placement file for PCBWay (upload)"}
    for route, base in (("6 Files: JLCPCB route", "JLCPCB"), ("7 Files: PCBWay route", "PCBWay_PCB")):
        kinds = {}
        for side, sub, pre in (("head", "head_board", "P1_M-E01_head-board_"), ("fan", "fan_board", "P1_M-E02_fan-board_")):
            for n in sorted(os.listdir(os.path.join(HERE, base, sub))):
                k = n[len(pre):] if n.startswith(pre) else n
                kinds.setdefault(k, {})[side] = n
        order_k = ["gerbers.zip", "bom_jlc_r4.csv", "bom_jlc.csv", "cpl_jlc.csv", "bom_full.csv", "bom_pcbway_r4.csv", "bom_pcbway.csv", "pos_pcbway.csv"]
        for k in sorted(kinds, key=lambda k: (order_k.index(k) if k in order_k else 99, k)):
            v = kinds[k]
            rows.append([route, desc.get(k, k), v.get("head", "-"), v.get("fan", "-"), "folder proto/order/%s/head_board/ and proto/order/%s/fan_board/" % (base, base)])
    return rows


# ============================================================================================================ home prints
def home_rows():
    xo, _ = read_r15()
    rows = []
    for r in order.PARTS:
        pn, name, title, service, process, material, colour, finish, qty, files, remark, arrival, gate = r
        if not (service.startswith("home print") or pn in order.HOME_PRINT):
            continue
        fol, up, sheet = order_files(pn)
        notes = " ".join(revision.fix_names(a).replace("`", "") for a in order.HOME_PRINT.get(pn, [])) or remark
        x = xo.get(pn)
        xtxt = "" if not x else " Xometry research (R15): not at Xometry." if x.get("xometry_service", "").startswith("not at") else (" Xometry: %s." % "; ".join(v for v in (x.get("xometry_service"), x.get("xometry_process"), x.get("xometry_material"),
                                                          x.get("xometry_finish")) if v and v != "-"))
        if service == order.PRINT3D:
            sup = "Yes: ordered from a supplier by default (tab 2: Xometry, or PCBWay as the alternative); printing it at home is the alternative."
        elif "or PCBWay" in service:
            sup = "Yes, as an option: %s.%s" % (service.split(", or ", 1)[1], xtxt)
        elif pn in ("M-G06", "M-G08"):
            sup = "Not planned: the light bench test (gate L) tunes these prints on your own printer (order guide, step 3)."
        else:
            sup = "Not planned: any FDM print service could print it from the same STEP (not quoted)." + xtxt
        used, spare, oq = qty_split(pn, qty)
        what = short_what(title)
        rows.append(dict(pn=pn, name=name.replace("-", " "), what=what, material=material, colour=colour, qty=oq, qty_txt=order.qty_text(pn, qty),
                         notes=notes, file=("%s (folder proto/order/%s/)%s" % (", ".join(up), fol, ("; order sheet " + sheet) if sheet else "")) if fol else "",
                         sup=sup))
    return rows


# ================================================================================================================ writing
def style_header(ws, ncol):
    for c in range(1, ncol + 1):
        cell = ws.cell(row=1, column=c)
        cell.font = BOLD
        cell.fill = HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[1].height = 30


def put(ws, r, c, v, text=False, wrap=True, link=False, fmt=None):
    cell = ws.cell(row=r, column=c)
    if v is None or v == "":
        cell.value = None
    else:
        cell.value = v
    cell.font = LINK_FONT if (link and v) else FONT
    cell.alignment = WRAP if wrap else TOP
    if text:
        cell.number_format = "@"
        if cell.value is not None:
            cell.data_type = "s"
    if fmt:
        cell.number_format = fmt
    if link and v:
        cell.hyperlink = v
    return cell


def yes_no(ws, col, r0, r1):
    dv = DataValidation(type="list", formula1='"yes,no"', allow_blank=True, showDropDown=False)
    dv.error = "Choose yes or no"
    dv.errorTitle = "yes / no"
    ws.add_data_validation(dv)
    dv.add("%s%d:%s%d" % (col, r0, col, r1))


def table(ws, headers, widths, rows, text_cols=(), link_cols=(), num_cols=(), input_cols=(), fmts=None):
    fmts = fmts or {}
    for i, (h, w) in enumerate(zip(headers, widths), 1):
        ws.cell(row=1, column=i, value=h)
        ws.column_dimensions[get_column_letter(i)].width = w
    style_header(ws, len(headers))
    for ri, row in enumerate(rows, 2):
        for ci, v in enumerate(row, 1):
            h = headers[ci - 1]
            c = put(ws, ri, ci, v, text=h in text_cols, link=h in link_cols, fmt=fmts.get(h))
            if h in input_cols:
                c.fill = INPUT_FILL
    last = len(rows) + 1
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(headers)), last)
    ws.freeze_panes = "C2"
    return last


def build():
    bought, md_total, csv_total = bought_rows()
    made, xo_state, xo_n = made_rows()
    boards = board_rows()
    home = home_rows()

    wb = Workbook()
    wb.properties.creator = "proto/order/make_bom_spreadsheet.py"
    wb.properties.title = TITLE
    wb.properties.created = FIXED_TIME
    wb.properties.modified = FIXED_TIME
    wb.calculation.fullCalcOnLoad = True
    try:   # Arial 10 as the workbook's normal style, so that empty cells are Arial too
        wb._named_styles["Normal"].font = Font(name="Arial", size=10)
        wb._fonts[0] = Font(name="Arial", size=10)
    except Exception:
        pass
    csvs = {}

    # ------------------------------------------------------------------------------------------------ 1 Off-the-shelf
    ws = wb.active
    ws.title = "1 Off-the-shelf"
    H1 = ["Line", "Group", "Item", "Specification / part number", "Supplier", "Used in one lid", "Buy", "Est. cost USD", "Required or option",
          "Link", "How the link was confirmed", "Alternate", "Alternate link", "Check on arrival", "Bought?", "Founder's notes"]
    W1 = [7, 22, 30, 60, 16, 14, 18, 10, 11, 40, 40, 40, 30, 45, 9, 30]
    rows = [[d["line"], d["group"], d["item"], d["spec"], d["supplier"], d["used"], d["buy"], d["usd"], d["req"], d["url"], d["conf"], d["alt"],
             d["alt_url"], d["check"], None, None] for d in bought]
    last = table(ws, H1, W1, rows, text_cols=("Line", "Used in one lid", "Buy"), link_cols=("Link", "Alternate link"),
                 input_cols=("Bought?", "Founder's notes"), fmts={"Est. cost USD": "#,##0"})
    yes_no(ws, "O", 2, last)
    t = last + 2
    tot = [("Total of the required lines, USD (est.)", '=SUMIFS(H2:H%d,I2:I%d,"required")' % (last, last)),
           ("Total of the options, USD (est.)", '=SUMIFS(H2:H%d,I2:I%d,"option")' % (last, last)),
           ("Lines in the table", "=COUNTA(A2:A%d)" % last),
           ("Lines marked bought = yes", '=COUNTIF(O2:O%d,"yes")' % last),
           ("Purchase list's own total, USD (PURCHASE_LIST.md)", md_total),
           ("Check: required total equals the purchase list's", '=IF(ROUND(H%d,0)=ROUND(H%d,0),"same","DIFFERENT: compare with PURCHASE_LIST.md")' % (t, t + 4))]
    for i, (lab, f) in enumerate(tot):
        put(ws, t + i, 7, lab).font = BOLD
        c = put(ws, t + i, 8, f, wrap=False, fmt="#,##0" if i != 5 else None)
        c.fill = TOTAL_FILL
        c.font = BOLD
    put(ws, t + 7, 4, "Prices are estimates read in search results (shop pages not opened), 1 December 2026 or 30 November 2026. Open every link "
                      "and compare title, size, pack and price before you pay (proto/VERIFICATION.md). The required total counts every line "
                      "except the options (" + ", ".join(d["line"] for d in bought if d["req"] == "option") + "). Lines 18b and 19b are sample "
                      "requests. Source: proto/order/purchase_list.csv and PURCHASE_LIST.md.")
    csvs["1_off_the_shelf.csv"] = [H1] + rows + [[], *[[""] * 6 + [lab, f] for lab, f in tot]]
    tot_rows_1 = (t, t + 1)

    # ------------------------------------------------------------------------------------------------ 2 Made parts
    ws = wb.create_sheet("2 Made parts")
    H2 = ["Part no.", "Name", "What it is (short)", "How it is made (group)", "Used", "Spare", "Order quantity", "Process (as designed)",
          "Material (as designed)", "Colour and finish (as designed)", "Critical specifications", "Size mm (X x Y x Z)", "Mass g",
          "Files to upload", "Xometry: service", "Xometry: process", "Xometry: material", "Xometry: finish", "Xometry: options",
          "Xometry: notes", "PCBWay alternative", "Notes to paste into the quote", "Order after", "Ordered?", "Quote USD", "Founder's notes"]
    W2 = [9, 16, 26, 16, 6, 6, 9, 24, 26, 26, 60, 22, 8, 45, 18, 20, 22, 22, 26, 30, 40, 70, 34, 9, 10, 30]
    rows = [[d["pn"], d["name"], d["what"], d["group"], d["used"], d["spare"], d["qty"], d["process"], d["material"], d["colfin"], d["crit"],
             d["size"], d["mass"], d["files"]] + d["x"] + [d["pcbway"], d["notes"], d["gate"], None, None, None] for d in made]
    last = table(ws, H2, W2, rows, text_cols=("Part no.", "Size mm (X x Y x Z)"), input_cols=("Ordered?", "Quote USD", "Founder's notes"),
                 fmts={"Mass g": "0.00", "Quote USD": "#,##0.00"})
    yes_no(ws, "X", 2, last)
    ws.cell(row=1, column=13).comment = Comment("One piece, CAD volume x density (proto/cad/p1/out/parts.json); not weighed.", "BOM builder")
    ws.cell(row=1, column=12).comment = Comment("Bounding box of the part's STEP file in proto/cad/p1/out/step/, in the file's own axes, "
                                                "read with CadQuery (est. for quoting).", "BOM builder")
    t = last + 2
    tot2 = [("Made parts (rows)", "=COUNTA(A2:A%d)" % last), ("Pieces to order (sum of order quantities)", "=SUM(G2:G%d)" % last),
            ("Rows marked ordered = yes", '=COUNTIF(X2:X%d,"yes")' % last), ("Sum of the quotes entered, USD", "=SUM(Y2:Y%d)" % last)]
    for i, (lab, f) in enumerate(tot2):
        put(ws, t + i, 4, lab).font = BOLD
        c = put(ws, t + i, 7, f, wrap=False, fmt="#,##0.00" if i == 3 else "0")
        c.fill = TOTAL_FILL
        c.font = BOLD
    put(ws, t + 5, 3, "The glass dome's quantity is set by its quote request (samples first): no number in Order quantity. "
                      "Xometry and PCBWay columns are choices on a supplier's form: the design is the same. Supplier words were read in "
                      "search results (pages not opened) unless a cell says otherwise. Xometry source: proto/research/R15_xometry_parts.csv (%s)." %
        ("not yet written when this workbook was made" if xo_state == "missing" else xo_state))
    csvs["2_made_parts.csv"] = [H2] + rows + [[], *[[""] * 3 + [lab, "", "", f] for lab, f in tot2]]

    # ------------------------------------------------------------------------------------------------ 3 Boards
    ws = wb.create_sheet("3 Boards")
    H3 = ["Section", "Item", "Head board M-E01", "Fan board M-E02", "Notes and source"]
    W3 = [24, 34, 50, 50, 60]
    last = table(ws, H3, W3, boards)
    csvs["3_boards.csv"] = [H3] + boards

    # ------------------------------------------------------------------------------------------------ 4 Home prints
    ws = wb.create_sheet("4 Home prints")
    H4 = ["Part no.", "Name", "What it is (short)", "Material", "Colour", "Quantity", "Quantity (used and spare)", "Print notes",
          "File", "Could a supplier make it instead?", "Printed?", "Founder's notes"]
    W4 = [9, 16, 30, 26, 10, 9, 22, 70, 45, 45, 9, 30]
    rows = [[d["pn"], d["name"], d["what"], d["material"], d["colour"], d["qty"], d["qty_txt"], d["notes"], d["file"], d["sup"], None, None] for d in home]
    last = table(ws, H4, W4, rows, text_cols=("Part no.", "Quantity (used and spare)"), input_cols=("Printed?", "Founder's notes"))
    yes_no(ws, "K", 2, last)
    put(ws, last + 2, 3, "Filament: purchase lines 29 (black TPU 95A) and 30 (white PETG) on tab 1. The cartridge frame M-C10 and top grid "
                          "M-C11 are NOT home prints (heat): they are on tab 2. Source: proto/cad/p1/order.py (HOME_PRINT and the home-print rows).")
    csvs["4_home_prints.csv"] = [H4] + rows

    # ------------------------------------------------------------------------------------------------ Read me
    ws = wb.create_sheet("Read me")
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 110
    c = ws.cell(row=1, column=1, value=TITLE)
    c.font = TITLE_FONT
    put(ws, 2, 1, "Date", wrap=False).font = BOLD
    put(ws, 2, 2, DATE + " (design release r4)")
    xs = ("proto/research/R15_xometry_parts.csv was not there when this workbook was made: the Xometry cells point to "
          "proto/order/XOMETRY_ROUTE.md (being written). Re-run the builder when the file exists." if xo_state == "missing" else
          "from proto/research/R15_xometry_parts.csv (%s; %d parts matched)." % (xo_state, sum(1 for d in made if d["x"][0] != XOM_MISSING)))
    info = [
        ("Status", "Nothing is built. Links, prices and supplier form words were read in search results (pages not opened) unless a cell "
                   "says otherwise. Prices are estimates. The Xometry and PCBWay columns are choices on a supplier's form: the design is the "
                   "same (process and material as designed; no spray paint on nylon parts; the cartridge frame natural, undyed, never "
                   "glass-filled; no laser-sintered nylon for the head's cap and base; anodise Type II without bead blasting)."),
        ("Tab 1 Off-the-shelf", "Every purchase line (%d lines), grouped as the purchase list's sections. Totals under the table by formulas: "
                                "required lines and options. Prices: estimates." % len(bought)),
        ("Tab 2 Made parts", "Every made part that is ordered from a supplier (%d rows: printed, machined, sheet and the glass dome; the "
                             "assembly aids too), with what to choose at Xometry (main columns) and at PCBWay (the alternative), the files to "
                             "upload and the gate before ordering. Home prints are on tab 4." % len(made)),
        ("Tab 3 Boards", "The two circuit boards: how many, the board and assembly settings, the files, the JLCPCB route (checked) and the "
                         "PCBWay route (option). Xometry does not make assembled boards (lead's note; UNCONFIRMED here)."),
        ("Tab 4 Home prints", "The parts you print at home (%d rows), with material, quantity, print notes, file and whether a supplier "
                              "could make it instead." % len(home)),
        ("You fill in", "Bought? (tab 1), Ordered? and Quote USD (tab 2), Printed? (tab 4): yes/no drop-downs and numbers; Founder's "
                        "notes on every tab. These cells have a yellow fill. Everything else is written by the builder: re-running it "
                        "overwrites the workbook, so keep your filled-in copy as the Google Sheet."),
        ("Xometry columns", xs),
        ("Where each column comes from", "Tab 1: proto/order/purchase_list.csv (line, spec, need, buy, cost, option, links, how confirmed, "
                                         "alternate, check), PURCHASE_LIST.md (its total), make_purchase_list.py (groups), "
                                         "proto/cad/p1/out/fasteners_r4.csv (pack size, where used); supplier = the link's web host."),
        ("", "Tab 2: proto/cad/p1/order.py (name, process, material, colour, finish, quantity, remarks; critical specifications are the "
             "remark's sentences with tolerances, threads, masking and intended thin places), proto/order/ORDER_GUIDE.md section 1 "
             "(gate), proto/cad/p1/out/parts.json (mass), proto/cad/p1/out/step/ (size, read with CadQuery), the files in "
             "proto/order/<folder>/ (files to upload), proto/research/R15_xometry_parts.csv (Xometry), order.py rows = "
             "proto/research/R14_pcbway.md section 2 (PCBWay)."),
        ("", "Tab 3: proto/pcb/PCBWAY_ORDER.md section 2, proto/order/JLCPCB/SIMPLIFIED_BUILD.md section 6, the files in "
             "proto/order/JLCPCB/ and proto/order/PCBWay_PCB/. Tab 4: proto/cad/p1/order.py (HOME_PRINT)."),
        ("How it is made", "By proto/order/make_bom_spreadsheet.py (python3). It also writes one CSV per tab in proto/order/bom/. "
                           "Nothing in it is typed by hand: change the sources and run it again."),
        ("Open it in Google Sheets", "Upload P1_r4_BOM.xlsx to Google Drive and open it with Google Sheets (or in Sheets: File > Import > "
                                     "Upload). Then use File > Save as Google Sheets: from then on it is a Google Sheet."),
    ]
    for i, (k, v) in enumerate(info, 4):
        put(ws, i, 1, k).font = BOLD
        put(ws, i, 2, v)
    csvs["5_read_me.csv"] = [[TITLE, ""], ["Date", DATE]] + [list(x) for x in info]

    return wb, csvs, dict(bought=bought, made=made, boards=boards, home=home, md_total=md_total, csv_total=csv_total, xo_state=xo_state,
                          xo_n=xo_n, tot_rows_1=tot_rows_1)


def save_deterministic(wb, path):
    """Save, then rewrite the zip with fixed entry times so that a re-run gives the same bytes."""
    buf = io.BytesIO()
    wb.save(buf)
    zin = zipfile.ZipFile(io.BytesIO(buf.getvalue()))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == "docProps/core.xml":
                data = re.sub(rb"<dcterms:modified([^>]*)>[^<]*<", rb"<dcterms:modified\1>2026-12-01T12:00:00Z<", data)
                data = re.sub(rb"<dcterms:created([^>]*)>[^<]*<", rb"<dcterms:created\1>2026-12-01T12:00:00Z<", data)
            zi = zipfile.ZipInfo(info.filename, date_time=(2026, 12, 1, 12, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, data)
    with open(path, "wb") as f:
        f.write(out.getvalue())


def main():
    wb, csvs, info = build()
    save_deterministic(wb, OUT_XLSX)
    os.makedirs(OUT_CSV, exist_ok=True)
    for name, rows in csvs.items():
        with open(os.path.join(OUT_CSV, name), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            for r in rows:
                w.writerow(["" if v is None else v for v in r])
    print("workbook:", rel(OUT_XLSX))
    print("rows: off-the-shelf %d, made %d, boards %d, home prints %d; purchase list total %s (md) / %s (csv); Xometry file: %s" % (
        len(info["bought"]), len(info["made"]), len(info["boards"]), len(info["home"]), info["md_total"], info["csv_total"], info["xo_state"]))
    return info


if __name__ == "__main__":
    main()
