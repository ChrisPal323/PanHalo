"""Writes BUILD_PROTO.md (repository top): the ONE file for the printed test version of P1.

    python3 build_proto/make_build_proto_md.py        (after  python3 proto/cad/p1/fdm/release.py)

Reads: build_proto/print_table.json (release.py: one row per STL file), proto/order/purchase_list.csv and the short names
and supplier names of build/make_build_md.py (so that "#5a" means the same line in BUILD.md and here), and three hand-written
texts in build_proto/: assembly_steps.md (lines starting "+ " are numbered through), fit_test.md (how the fit test must feel),
differences.md (table rows "| part | what differs |").
Fails loudly on a missing file, a link that does not exist, a buy line that is not in the purchase list.
"""
import csv
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_MD = os.path.join(ROOT, "BUILD_PROTO.md")

# purchase-list lines needed for the printed test (BUILD.md's numbers), with a quantity text where it differs from BUILD.md
BUY = ["1", "2", "3", "3b", "4", "5a", "5b", "5c", "5d", "5e", "5f", "5g", "5h", "5i", "5j", "5k", "6a", "6b", "6c", "32"]
BUY_OPTIONAL = {"22": "a drop on the twist-lock makes it turn smoother", "31": "for the brass inserts"}
BELOW_OK = {"M-D01:dome", "M-D01:dome-test-slice", "M-FW01:lower-drum", "M-G01:head-base", "M-G02:head-cap"}   # parts whose picture from below was drawn in their last run
PLA_USD_PER_KG = 22.0
PLA_LINK = None          # any PLA; no link


def die(msg):
    print("BUILD_PROTO.md NOT WRITTEN: " + msg)
    sys.exit(1)


def load_build_md():
    spec = importlib.util.spec_from_file_location("make_build_md", os.path.join(ROOT, "build", "make_build_md.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def text(name):
    p = os.path.join(HERE, name)
    if not os.path.isfile(p):
        die("missing " + name)
    return open(p, encoding="utf-8").read().strip("\n")


def hours(mins):
    if mins is None:
        return "?"
    if mins < 5:
        return "under 5 min"
    if mins < 60:
        return "%d min" % (5 * round(mins / 5.0))
    h = mins / 60.0
    return ("%.1f h" % h) if h < 10 else ("%.0f h" % h)


def main():
    B = load_build_md()
    table = json.load(open(os.path.join(HERE, "print_table.json")))
    parts = table["parts"]
    rows = {r["no"]: r for r in csv.DictReader(open(os.path.join(ROOT, "proto", "order", "purchase_list.csv"), encoding="utf-8"))}
    overrides = {}
    op = os.path.join(HERE, "buy_overrides.json")           # {"5g": {"buy": "1 pack of 50", "note": "..."}} written by the lead when the printed version needs another quantity
    if os.path.isfile(op):
        overrides = json.load(open(op))
    md = ["# P1 printed test: build one unit from printed parts", "",
          "This page builds one P1 lid with **every custom part printed in PLA** on your own printer, to hold it, fit it and run it with fake smoke before you order the real parts ([BUILD.md](BUILD.md)).",
          "PLA softens at about 55 C: **cold tests only, never on a hot pan.** Nothing here has been printed yet: the first print is the real test.",
          "**The fan does not run until the firmware is written (it is not written yet).** Everything else can be printed, fitted and handled now.", ""]
    # ---------------------------------------------------------------- 1 buy
    md += ["## 1. Buy for this test", "",
           "The numbers are the same lines as in BUILD.md. Everything you buy here is used again in the real unit.", "",
           "| # | Part | Buy | Link | Price USD |", "|---|---|---|---|---|"]
    total = 0
    def buy_row(no, note=None):
        nonlocal total
        if no not in rows:
            die("buy line %s is not in purchase_list.csv" % no)
        r = rows[no]
        if no not in B.SHORT_BUY:
            die("buy line %s has no short name" % no)
        o = overrides.get(no, {})
        usd = int(round(float(o.get("usd", r["usd_line_est"]))))
        name = B.SHORT_BUY[no] + ((" (" + note + ")") if note else "") + ((" (" + o["note"] + ")") if o.get("note") else "")
        return "| %s | %s | %s | [%s](%s) | %d |" % (no, name, o.get("buy", B.buy_text(r["buy"])), B.supplier(r["exact_url"]), r["exact_url"], usd), usd
    for no in BUY:
        line, usd = buy_row(no)
        md.append(line)
        total += usd
    grams = sum((p.get("filament_g") or 0.0) * p["qty"] for p in parts if not p.get("alternative"))
    spools = max(1, int(-(-grams * 1.15 // 1000)))
    pla_usd = int(round(spools * PLA_USD_PER_KG))
    md.append("| - | PLA filament, any colour (black looks like the real unit) | %d spool%s of 1 kg (the parts need about %.1f kg) | any | %d |"
              % (spools, "" if spools == 1 else "s", grams / 1000.0, pla_usd))
    total += pla_usd
    md.append("| - | A little white or natural PLA for the two light parts (5 g; in black the light ring does not show) | a sample or a leftover | any | 0 |")
    J = "proto/order/JLCPCB/"
    md.append("| - | Head circuit board, assembled (M-E01) | 2 (the smallest order) | JLCPCB: [board files](%shead_board/P1_M-E01_head-board_gerbers.zip), [parts list](%shead_board/P1_M-E01_head-board_bom_jlc_r4.csv), [placement](%shead_board/P1_M-E01_head-board_cpl_jlc.csv) | their quote: ____ |" % (J, J, J))
    md.append("| - | Fan circuit board, assembled (M-E02) | 2 (the smallest order) | JLCPCB: [board files](%sfan_board/P1_M-E02_fan-board_gerbers.zip), [parts list](%sfan_board/P1_M-E02_fan-board_bom_jlc.csv), [placement](%sfan_board/P1_M-E02_fan-board_cpl_jlc.csv) | their quote: ____ |" % (J, J, J))
    md += ["", "**Total without the boards: about USD %d (estimates)**" % total, "", "### Optional", "",
           "| # | Part | Buy | Link | Price USD |", "|---|---|---|---|---|"]
    for no, note in BUY_OPTIONAL.items():
        line, usd = buy_row(no, note)
        md.append(line)
    # ---------------------------------------------------------------- 2 print
    mins = sum((p.get("minutes") or 0) * p["qty"] for p in parts if not p.get("alternative"))
    md += ["", "## 2. Print these parts", "",
           "**[Download all STL files (zip)](build_proto/P1_proto_stl.zip)**", "",
           "Every file lies in its print position and already carries the supports it needs (they are drawn into the file; the pictures in the last column show them in orange). Slicer settings for all files:", "",
           "- PLA, nozzle 0.4 mm, layer 0.2 mm, 3 walls, 5 top and 5 bottom layers, infill 25 %, wall generator Arachne (the default).",
           "- **Supports: OFF.** No raft. No brim unless the row says so. Do not turn, scale or mirror a file.",
           "- Print each file once. Where Qty says more (files 15, 16 and 29), the file holds ONE piece: add copies in the slicer up to the Qty.", "",
           text("fit_test.md"), "",
           "| # | Part | Qty | File | Print time each | PLA g each | Special setting | Supports to pull off |", "|---|---|---|---|---|---|---|---|"]
    for p in parts:
        f = p["file"]
        if not os.path.isfile(os.path.join(ROOT, f)):
            die("missing " + f)
        lead = [x for x in (p.get("alternative"),) if x]
        special = "; ".join(x for x in ("; ".join(lead), p.get("hint") or "") if x) or "-"
        if lead:
            special = "**" + special + "**"
        n_sup = int(p.get("supports_n") or 0)
        sup = ("%d piece%s" % (n_sup, "" if n_sup == 1 else "s")) if n_sup else "-"
        if n_sup:                                               # a picture of the part as it prints, supports in orange (written by the part's package)
            stem = "proto/cad/p1/fdm/out/png/%s_%s" % (p["pn"], p["name"])
            pics = [("picture", stem + ".png")] + ([("from below", stem + "_below.png")] if ("%s:%s" % (p["pn"], p["name"])) in BELOW_OK else [])
            pics = ["[%s](%s)" % (n, f) for n, f in pics if os.path.isfile(os.path.join(ROOT, f))]
            if pics:
                sup += " (" + ", ".join(pics) + ")"
        g = p.get("filament_g") or 0
        md.append("| %s | %s (%s) | %d | [%s](%s) | %s | %s | %s | %s |" % (p["number"], p.get("plain") or p["name"].replace("-", " ").capitalize(), p["pn"], p["qty"],
                                                                      os.path.basename(f), f, hours(p.get("minutes")), ("%.0f" % g) if g >= 1 else "under 1", special, sup))
    md += ["", "**All parts for one lid: about %.0f hours of printing and %.1f kg of PLA (est. by the slicer PrusaSlicer; your printer may differ).**" % (mins / 60.0, grams / 1000.0)]
    # ---------------------------------------------------------------- 3 assembly
    steps, n = [], 0
    for line in text("assembly_steps.md").split("\n"):
        if line.startswith("+ "):
            n += 1
            steps.append("%d. %s" % (n, line[2:]))
        else:
            steps.append(line)
    if n == 0:
        die("assembly_steps.md has no '+ ' lines")
    md += ["", "## 3. Assembly", ""] + steps
    # ---------------------------------------------------------------- 4 differences
    md += ["", "## 4. What is different from the real unit", "", text("differences.md")]
    # ---------------------------------------------------------------- 5 cost
    md += ["", "## 5. Cost of the test", "", "| What | USD |", "|---|---|",
           "| Parts to buy (they are used again in the real unit) | %d (est.) |" % (total - pla_usd),
           "| PLA filament | %d (est.) |" % pla_usd,
           "| Two circuit boards, assembled | from the JLCPCB quote: ____ |",
           "| **Total** | **____** |", "",
           "<!-- Written by build_proto/make_build_proto_md.py. Do not edit by hand: change the data or the three texts in build_proto/ and run it again. -->"]
    out = "\n".join(md) + "\n"
    for target in re.findall(r"\]\(([^)]+)\)", out):
        if not re.match(r"https?://", target) and not os.path.isfile(os.path.join(ROOT, target)):
            die("link to a file that does not exist: " + target)
    open(OUT_MD, "w", encoding="utf-8").write(out)
    print("BUILD_PROTO.md written: %d buy lines (USD %d with PLA), %d print files, %d steps, %.0f h, %.2f kg" % (len(BUY), total, len(parts), n, mins / 60.0, grams / 1000.0))


if __name__ == "__main__":
    main()
