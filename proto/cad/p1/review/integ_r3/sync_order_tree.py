"""Release r3 (29 Nov 2026): copy every made part's current files and order sheet into the order tree proto/order/ (JLC3DP,
JLCCNC, sheet_metal), remove the files of replaced parts and the r2 files of parts that are r3 now, and regenerate the part rows
of proto/order/ORDER_GUIDE.md (section 1 table and section 6 arrival lines) from order.py, for BOTH halves.

    python3 review/integ_r3/sync_order_tree.py        (after export.py, the drawings, order.py and part_list.py)

The rows of the two boards and of the glass dome (their own folders) are kept as they are. A short gate text already in a row
of the guide ("**Gate: dome confirmed first.**") is kept. Prints what it copied, removed and any stray file left in the tree.
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(os.path.dirname(HERE))
PROTO = os.path.dirname(os.path.dirname(P1))
TREE = os.path.join(PROTO, "order")
sys.path.insert(0, P1)

import order  # noqa: E402
import revision  # noqa: E402

FOLDER = {order.JLC3DP: "JLC3DP", order.CNC: "JLCCNC", order.SHEET: "sheet_metal"}
SERVICE_TXT = {"JLC3DP": "JLC3DP", "JLCCNC": "JLCCNC", "sheet_metal": "JLCCNC sheet"}
KEEP_ROWS = ("M-E01", "M-E02", "M-D01")          # boards and glass: their own folders and rows


def entries():
    """(pn, name, title, service, process, material, colour, finish, qty, files, remarks, arrival, gate, is_aid) for every made part
    ordered from JLC (not the glass)."""
    out = []
    for r in order.PARTS:
        if r[0] == "M-D01":
            continue
        out.append(tuple(r) + (False,))
    for t in order.TOOLS:
        out.append(tuple(order.tool_fields(*t)) + (True,))
    return [(e[0], e[1], e[2], e[3], e[4], e[5], e[6], e[7], e[8], [revision.fix_names(f) for f in e[9]], e[10], e[11], e[12], e[13]) for e in out]


def sync_files(E):
    copied, removed = [], []
    want = {f: set() for f in ("JLC3DP", "JLCCNC", "sheet_metal")}
    for pn, name, title, service, process, material, colour, finish, qty, files, remarks, arrival, gate, aid in E:
        folder = FOLDER[service]
        d = os.path.join(TREE, folder)
        os.makedirs(d, exist_ok=True)
        srcs = list(files)
        if service == order.SHEET:                                 # the STEP of a sheet part goes with it when it exists
            stp = "out/step/" + revision.step_name(pn, name)
            if stp not in srcs and os.path.exists(os.path.join(P1, stp)):
                srcs.append(stp)
        for f in srcs:
            src = os.path.join(P1, f)
            assert os.path.exists(src), "missing source file %s" % f
            shutil.copy2(src, os.path.join(d, os.path.basename(f)))
            want[folder].add(os.path.basename(f))
            copied.append("%s/%s" % (folder, os.path.basename(f)))
        txt = open(os.path.join(P1, "order", "%s_%s.md" % (pn, name))).read()
        txt = txt.replace("`proto/cad/p1/out/step/", "`").replace("`proto/cad/p1/drawings/", "`")
        sh = "%s_%s_order-sheet.md" % (pn, name)
        open(os.path.join(d, sh), "w").write(txt)
        want[folder].add(sh)
    for folder, keep in want.items():                             # anything else in the three folders: an old revision or a replaced part
        d = os.path.join(TREE, folder)
        for fn in sorted(os.listdir(d)):
            if fn not in keep:
                os.remove(os.path.join(d, fn))
                removed.append("%s/%s" % (folder, fn))
    return copied, removed, want


def row(e, old_gate=None):
    pn, name, title, service, process, material, colour, finish, qty, files, remarks, arrival, gate, aid = e
    folder = FOLDER[service]
    q = str(qty)
    fl = ", ".join("`%s/%s`" % (folder, os.path.basename(f)) for f in files)
    g = old_gate or ((" **Gate: %s**" % gate) if gate else "")
    return "| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (pn, revision.rev(pn, name), title, SERVICE_TXT[folder], process, material, colour, finish, q, fl,
                                                                    remarks + g)


def guide(E):
    gp = os.path.join(TREE, "ORDER_GUIDE.md")
    lines = open(gp).read().split("\n")
    # --- section 1 table
    i0 = next(i for i, l in enumerate(lines) if l.startswith("| No. | Name | "))
    i1 = next(i for i in range(i0 + 2, len(lines)) if not lines[i].startswith("|"))
    old_rows = lines[i0 + 2:i1]
    gates, keep = {}, []
    for l in old_rows:
        cells = l.split(" | ")
        pn = cells[0].strip("| ")
        m = re.search(r" \*\*Gate: [^|]*\*\* \|$", l)
        if m:
            gates[pn] = m.group(0)[:-2]
        if pn in KEEP_ROWS:
            if len(cells) == 10:                                      # add the Rev cell (boards and glass: unchanged, r2)
                cells.insert(1, "r2")
            keep.append(" | ".join(cells))
    order_key = {"JLCCNC": 0, "JLC3DP": 1, "sheet_metal": 2}
    body = sorted(E, key=lambda e: (order_key[FOLDER[e[3]]], e[13], e[0]))
    new_rows = keep + [row(e, gates.get(e[0])) for e in body]
    head = ["| No. | Rev | Name | Service | Process | Material | Colour | Finish | Qty | Files (in `proto/order/`) | Remarks to paste |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    lines = lines[:i0] + head + new_rows + lines[i1:]
    # --- section 6 arrival lines
    a0 = next(i for i, l in enumerate(lines) if l.startswith("**Machined (JLCCNC)**"))
    a1 = next(i for i, l in enumerate(lines) if l.startswith("**Glass dome:**"))
    block = []
    for folder, hdr in (("JLCCNC", "**Machined (JLCCNC)**"), ("JLC3DP", "**Printed (JLC3DP)**"), ("sheet_metal", "**Sheet (JLCCNC)**")):
        block.append(hdr)
        for e in body:
            if FOLDER[e[3]] == folder:
                block.append("- **%s %s** (%s): %s" % (e[0], e[1], revision.rev(e[0], e[1]), " ".join(e[11])))
    lines = lines[:a0] + block + [""] + lines[a1:]
    s = "\n".join(lines)
    # --- counts and dates
    n = {f: [e for e in E if FOLDER[e[3]] == f] for f in ("JLCCNC", "JLC3DP", "sheet_metal")}
    nfiles = {f: len([x for x in os.listdir(os.path.join(TREE, f))]) for f in n}
    made = len([e for e in E if not e[13]]) + 1                       # + the glass dome
    aids = len([e for e in E if e[13]])
    r3 = sorted({e[0] for e in E if revision.rev(e[0], e[1]) == "r3"})
    s = re.sub(r"\| `JLCCNC/` \| [^|]* \| [^|]* \|", "| `JLCCNC/` | %d machined parts: STEP + drawing PDF + order sheet each | %d files |" % (len(n["JLCCNC"]), nfiles["JLCCNC"]), s)
    s = re.sub(r"\| `JLC3DP/` \| [^|]* \| [^|]* \|", "| `JLC3DP/` | %d printed parts: STEP + order sheet each (M-G06 and M-G07 can also be printed at home: see their sheets) | %d files |"
               % (len(n["JLC3DP"]), nfiles["JLC3DP"]), s)
    s = re.sub(r"\| `sheet_metal/` \| [^|]* \| [^|]* \|", "| `sheet_metal/` | %d laser-cut parts: DXF + drawing PDF (+ STEP where there is one) + order sheet each | %d files |"
               % (len(n["sheet_metal"]), nfiles["sheet_metal"]), s)
    s = re.sub(r"\| `PURCHASE_LIST.md` \| the bought parts \([^)]*\) \| - \|",
               "| `PURCHASE_LIST.md` | the bought parts (lines 1 to 30 with 3b and 7b; 29 and 30 optional, only for printing at home) | - |", s)
    s = re.sub(r"^Counted against `cad/p1/PART_LIST.md`:[^\n]*",
               "Counted against `cad/p1/PART_LIST.md`: %d made parts of the lid + %d assembly aids + 2 boards = %d (brief 10.14: the polycarbonate top ring "
               "became the printed head cap M-G02, the head shell became the head base M-G01; the light arcs M-G06 and the USB-C cover M-G07 are new). "
               "**Every one has its files in the tree; none is missing** (checked by `cad/p1/review/integ_r3/sync_order_tree.py`). Board archives are the "
               "released ones (SHA-256 equal to `SIMPLIFIED_BUILD.md` section 7). Not ordered and not copied: M-X04a/b coring jig (dropped by the review), "
               "the Hall and probe boards." % (made, aids, made + aids + 2), s, flags=re.M)
    pieces = {f: sum(int(e[8]) if isinstance(e[8], int) else int(str(e[8]).split()[0]) for e in n[f]) for f in n}
    s = re.sub(r"^Made parts by service:[^\n]*",
               "Made parts by service: JLCPCB 2 boards (2 assembled of each); JLCCNC machining %d parts, %d pieces; JLC3DP %d parts, %d pieces; "
               "JLCCNC sheet %d parts, %d pieces; glass factory 1 part, 5 samples." % (len(n["JLCCNC"]), pieces["JLCCNC"], len(n["JLC3DP"]), pieces["JLC3DP"],
                                                                                  len(n["sheet_metal"]), pieces["sheet_metal"]), s, flags=re.M)
    s = re.sub(r"upload the \d+ STEP files from `JLC3DP/`", "upload the %d STEP files from `JLC3DP/`" % len(n["JLC3DP"]), s)
    rel = ("**Release r3 (29 Nov 2026).** The appearance corrections of brief 10.14 are in. Column Rev: **r3** = the part changed or is new in "
           "r3, upload its `_r3` files; r2 = unchanged since release r2 (28 Nov), same files. Changed or new in r3 (%d part numbers): %s. "
           "Replaced and gone from the tree: the head shell (now the head base M-G01), the polycarbonate top ring (now the printed head cap M-G02) "
           "and its 4 bright screws (now 4 black M2 x 8, purchase line 7b). Nothing was ordered from r2 yet; if something was, re-order only the r3 "
           "parts." % (len(r3), ", ".join(r3)))
    if "**Release r3 (29 Nov 2026).**" in s:
        s = re.sub(r"^\*\*Release r3 \(29 Nov 2026\)\.\*\*[^\n]*", rel.replace("\\", "\\\\"), s, flags=re.M)
    else:
        s = s.replace("\n## What is in the tree", "\n" + rel + "\n\n## What is in the tree", 1)
    s = s.replace("# P1 order guide (simplified build, brief 10.12)", "# P1 order guide (simplified build, brief 10.12; release r3 with brief 10.14)")
    open(gp, "w").write(s)
    return dict(rows=len(new_rows), arrivals=len(body), r3=r3, counts={f: (len(n[f]), nfiles[f], pieces[f]) for f in n})


if __name__ == "__main__":
    E = entries()
    copied, removed, want = sync_files(E)
    print("  copied %d files; removed %d: %s" % (len(copied), len(removed), ", ".join(removed) or "none"))
    g = guide(E)
    print("  ORDER_GUIDE.md: %d table rows, %d arrival lines; r3 part numbers: %s; per folder (parts, files, pieces): %s" % (
        g["rows"], g["arrivals"], ", ".join(g["r3"]), g["counts"]))
    # every part in the order lists has a sheet and its files; nothing stray
    for folder, keep in want.items():
        have = set(os.listdir(os.path.join(TREE, folder)))
        assert have == keep, (folder, have ^ keep)
    print("  tree check: the three folders hold exactly the current files and sheets")
