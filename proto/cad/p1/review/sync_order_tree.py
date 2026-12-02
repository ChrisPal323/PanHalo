"""Release r4 (1 Dec 2026): copy every made part's current files and order sheet into the order tree proto/order/, remove stale
files, and check the tree against PART_LIST.md and the exported STEP files. It can simply be run again after every export.

    python3 review/sync_order_tree.py            sync (copy, remove stale) and check
    python3 review/sync_order_tree.py --check    check only, change nothing

Run it after export.py (out/step), lid_drawings.py and puck_drawings.py (drawings/), order.py (order/*.md) and part_list.py
(PART_LIST.md). Names come from revision.py (r2 / r3 / r4 tags), the rows from order.py.

Folders (proto/order/; supplier PCBWay since 1 Dec 2026 on the founder's instruction, brief 10.50; the folders were JLCCNC/, JLC3DP/
and sheet_metal/ before and were renamed with git mv):
  PCBWay_CNC/          machined parts: STEP + drawing PDF + order sheet
  PCBWay_3D_printing/  printed parts (MJF; the USB-C cover in FDM TPU): STEP + order sheet
  PCBWay_sheet_metal/  laser-cut parts: DXF + drawing PDF (+ STEP) + order sheet
  home_print/          parts the founder prints at home (FDM): STEP + order sheet (not ordered)
  glass_dome/, JLCPCB/   released; only checked for presence, never changed here.
  PCBWay_PCB/          the boards' PCBWay option (another job's folder): only counted in the tree table, never changed here.

The check prints, for every made part of PART_LIST.md (made parts and assembly aids), whether its sheet and every file it names are
in the tree, and lists every file in the four folders that no current part names (stale). It also lists made-part STEPs in out/step/
that PART_LIST.md does not name (a part the model has but the order lacks). It ends with "none missing, none stale" or the counts.
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
PROTO = os.path.dirname(os.path.dirname(P1))
TREE = os.path.join(PROTO, "order")
sys.path.insert(0, P1)

import order  # noqa: E402
import revision  # noqa: E402

FOLDERS = ("PCBWay_CNC", "PCBWay_3D_printing", "PCBWay_sheet_metal", "home_print")
RELEASED = {"M-D01": ("glass_dome", ["P1_M-D01_glass_dome.pdf", "P1_M-D01_glass_dome.dxf", "P1_glass_dome_RFQ.md"]),
            "M-E01": ("JLCPCB/head_board", ["P1_M-E01_head-board_gerbers.zip", "P1_M-E01_head-board_bom_jlc_r4.csv", "P1_M-E01_head-board_cpl_jlc.csv"]),
            "M-E02": ("JLCPCB/fan_board", ["P1_M-E02_fan-board_gerbers.zip", "P1_M-E02_fan-board_bom_jlc.csv", "P1_M-E02_fan-board_cpl_jlc.csv"])}
VARIANTS = {"M-G07:usb-cover-open"}          # a picture variant of a part, not a part to order


def folder_of(service):
    if service == order.CNC:
        return "PCBWay_CNC"
    if service == order.SHEET:
        return "PCBWay_sheet_metal"
    if str(service).startswith("home print"):
        return "home_print"
    if str(service).startswith(order.PRINT3D):       # also "PCBWay 3D printing (brief 10.54: outsourced)": the four small head parts
        return "PCBWay_3D_printing"
    raise ValueError("no folder for service %r" % service)


def entries():
    """(pn, name, service, files) for every made part ordered or printed (not the glass: its own released folder)."""
    out = []
    for r in order.PARTS:
        if r[0] == "M-D01":
            continue
        out.append((r[0], r[1], r[3], [revision.fix_names(f) for f in r[9]]))
    for t in order.TOOLS:
        f = order.tool_fields(*t)
        out.append((f[0], f[1], f[3], list(f[9])))
    return out


def sources(pn, name, service, files):
    """Files to copy (paths relative to proto/cad/p1): the row's files, plus the STEP of a sheet part when it exists."""
    srcs = list(files)
    stp = "out/step/" + revision.step_name(pn, name)
    if service == order.SHEET and stp not in srcs and os.path.exists(os.path.join(P1, stp)):
        srcs.append(stp)
    return srcs


def sheet_name(pn, name):
    return "%s_%s_order-sheet.md" % (pn, name)


def sync(E, write=True):
    """Copy (write=True) and return {folder: set of file names that belong there}, the list of missing sources, copied, removed."""
    want = {f: set() for f in FOLDERS}
    missing, copied = [], []
    for pn, name, service, files in E:
        folder = folder_of(service)
        d = os.path.join(TREE, folder)
        if write:
            os.makedirs(d, exist_ok=True)
        for f in sources(pn, name, service, files):
            src = os.path.join(P1, f)
            want[folder].add(os.path.basename(f))
            if not os.path.exists(src):
                missing.append("%s %s: source %s" % (pn, name, f))
                continue
            dst = os.path.join(d, os.path.basename(f))
            if write and (not os.path.exists(dst) or open(src, "rb").read() != open(dst, "rb").read()):
                shutil.copy2(src, dst)
                copied.append("%s/%s" % (folder, os.path.basename(f)))
        sh = os.path.join(P1, "order", "%s_%s.md" % (pn, name))
        want[folder].add(sheet_name(pn, name))
        if not os.path.exists(sh):
            missing.append("%s %s: order sheet order/%s_%s.md (run order.py)" % (pn, name, pn, name))
            continue
        txt = open(sh).read().replace("`proto/cad/p1/out/step/", "`").replace("`proto/cad/p1/drawings/", "`")
        dst = os.path.join(d, sheet_name(pn, name))
        if write and (not os.path.exists(dst) or open(dst).read() != txt):
            open(dst, "w").write(txt)
            copied.append("%s/%s" % (folder, sheet_name(pn, name)))
    removed = []
    if write:
        for folder, keep in want.items():
            d = os.path.join(TREE, folder)
            if not os.path.isdir(d):
                continue
            for fn in sorted(os.listdir(d)):
                if fn not in keep:
                    os.remove(os.path.join(d, fn))
                    removed.append("%s/%s" % (folder, fn))
    return want, missing, copied, removed


def part_list_made():
    """Part numbers of the made parts and assembly aids in PART_LIST.md (its two made-part tables)."""
    txt = open(os.path.join(P1, "PART_LIST.md")).read()
    sec = txt.split("## Made parts", 1)[1].split("\n## ", 1)[0]
    return [m.group(1) for m in re.finditer(r"^\| (M-[A-Za-z0-9]+) \|", sec, flags=re.M)]


def check(E, want):
    """Every made part of PART_LIST.md against the tree; stale files; STEPs of made parts that PART_LIST.md lacks."""
    problems_missing, problems_stale = [], []
    by_pn = {}
    for pn, name, service, files in E:
        by_pn.setdefault(pn, []).append((name, service, files))
    pl = part_list_made()
    lines = []
    for pn in pl + [b for b in ("M-E01", "M-E02") if b not in pl]:          # the boards are a text line in PART_LIST.md
        if pn in RELEASED:
            folder, files = RELEASED[pn]
            miss = [f for f in files if not os.path.exists(os.path.join(TREE, folder, f))]
            lines.append("  %-7s %-24s %-18s %s" % (pn, "(released)", folder, "ok" if not miss else "MISSING " + ", ".join(miss)))
            problems_missing += ["%s %s/%s" % (pn, folder, f) for f in miss]
            continue
        if pn not in by_pn:
            lines.append("  %-7s %-24s %-18s MISSING: no row in order.py" % (pn, "?", "-"))
            problems_missing.append("%s: no row in order.py" % pn)
            continue
        for name, service, files in by_pn[pn]:
            folder = folder_of(service)
            names = [os.path.basename(f) for f in sources(pn, name, service, files)] + [sheet_name(pn, name)]
            miss = [f for f in names if not os.path.exists(os.path.join(TREE, folder, f))]
            # a tree file must carry the part's current revision tag (revision.py)
            bad = [f for f in names if re.search(r"_r[234]\.(step|pdf|dxf)$", f) and not f.endswith("_%s.%s" % (revision.rev(pn, name), f.rsplit(".", 1)[1]))]
            st = "ok (%d files, rev %s)" % (len(names), revision.rev(pn, name))
            if miss:
                st = "MISSING " + ", ".join(miss)
                problems_missing += ["%s %s/%s" % (pn, folder, f) for f in miss]
            if bad:
                st += "; WRONG REVISION TAG " + ", ".join(bad)
                problems_stale += ["%s %s/%s (revision tag)" % (pn, folder, f) for f in bad]
            lines.append("  %-7s %-24s %-18s %s" % (pn, name, folder, st))
    for pn in by_pn:
        if pn not in pl:
            problems_stale.append("%s: in order.py but not in PART_LIST.md (run part_list.py, or the row is stale)" % pn)
    for folder in FOLDERS:
        d = os.path.join(TREE, folder)
        have = set(os.listdir(d)) if os.path.isdir(d) else set()
        for fn in sorted(have - want[folder]):
            problems_stale.append("%s/%s (no current part names it)" % (folder, fn))
    # made parts that the model exports but PART_LIST.md does not list (deleted parts' files are not in out/step after export)
    step_dir = os.path.join(P1, "out", "step")
    model_pns = set()
    for fn in os.listdir(step_dir):
        m = re.match(r"P1_(M-[A-Za-z0-9]+)_(.+?)_r[234]\.step$", fn)
        if m and ("%s:%s" % (m.group(1), m.group(2).split("_")[0])) not in VARIANTS:
            model_pns.add(m.group(1))
    for pn in sorted(model_pns - set(pl) - set(RELEASED)):
        problems_missing.append("%s: STEP in out/step but not in PART_LIST.md (no order row)" % pn)
    # deleted parts (revision.R4_DELETED) must have no file anywhere in the tree
    for k in revision.REPLACED_ALL:
        pn, name = k.split(":")
        for folder in FOLDERS:
            d = os.path.join(TREE, folder)
            if not os.path.isdir(d):
                continue
            for fn in os.listdir(d):
                if ("_%s_%s_" % (pn, name)) in fn or fn.startswith("%s_%s_order-sheet" % (pn, name)):
                    if not any(fn in want[f] for f in FOLDERS):
                        problems_stale.append("%s/%s (deleted part %s)" % (folder, fn, k))
    return lines, problems_missing, problems_stale, pl


FOLDER_TXT = {"PCBWay_CNC": "PCBWay CNC machining", "PCBWay_3D_printing": "PCBWay 3D printing", "PCBWay_sheet_metal": "PCBWay sheet metal", "home_print": "home print"}


def _block(text, name, body):
    a = "<!-- BEGIN %s" % name
    i = text.index(a)
    i = text.index("-->", i) + 3
    j = text.index("<!-- END %s -->" % name.split(" (")[0], i)
    return text[:i] + "\n" + body.rstrip("\n") + "\n" + text[j:]


def guide(E):
    """The generated blocks of proto/order/ORDER_GUIDE.md: the tree table, the index of every made part (section 1), one detailed
    table per PCBWay service (sections 2 to 4) and the arrival lines (section 6), from order.py. The prose around them is written by
    hand and kept."""
    gp = os.path.join(TREE, "ORDER_GUIDE.md")
    s = open(gp).read()
    rows = {r[0] + ":" + r[1]: r for r in order.PARTS}
    for t in order.TOOLS:
        f = order.tool_fields(*t)
        rows[f[0] + ":" + f[1]] = f
    okey = {"PCBWay_CNC": 0, "PCBWay_3D_printing": 1, "PCBWay_sheet_metal": 2, "home_print": 3}
    body = sorted(E, key=lambda e: (okey[folder_of(e[2])], e[0].startswith("M-X"), e[0]))
    # section 1: a short index of every made part; sections 2 to 4: one detailed table per PCBWay service (supplier PCBWay since
    # 1 Dec 2026 on the founder's instruction, brief 10.50)
    T = ["| No. | Rev | Name | Supplier, service | Qty | Gate | Details |", "|---|---|---|---|---|---|---|"]
    g = rows["M-D01:glass-dome"]
    T.append("| M-D01 | %s | %s | pan-lid glass factory (quote request) | %s | - (day 1: the quote request) | `glass_dome/P1_glass_dome_RFQ.md` "
             "(released, already sent) |" % (revision.rev("M-D01", "glass-dome"), g[2], g[8]))
    T.append("| M-E01 | r4 | Head board (assembled), **white mask, black print** | JLCPCB (checked) or PCBWay (option) | 5 bare, 2 assembled | "
             "gate C | section 5 |")
    T.append("| M-E02 | r4 | Fan board (assembled), green mask | JLCPCB (checked) or PCBWay (option) | 5 bare, 2 assembled | gate C | section 5 |")
    SEC = {"PCBWay_CNC": "section 3", "PCBWay_3D_printing": "section 2", "PCBWay_sheet_metal": "section 4", "home_print": "home printing"}
    S = {k: ["| Part | Files to upload (in `proto/order/`) | Process | Material | Colour / finish | Qty | Remarks to paste (and gate) |",
             "|---|---|---|---|---|---|---|"] for k in okey}
    arr = {k: [] for k in okey}
    for pn, name, service, files in body:
        r = rows[pn + ":" + name]
        folder = folder_of(service)
        fl = ", ".join("`%s/%s`" % (folder, n) for n in [os.path.basename(f) for f in sources(pn, name, service, files)])
        rem = r[10] + ((" **Gate: %s**" % r[12]) if r[12] else "")
        gate = {order.GATE_MOTOR: "gate M (motor)", order.GATE_LIGHT: "gates L and P", order.GATE_G3: "gate G (glass)"}.get(r[12], "")
        if folder == "PCBWay_3D_printing" and not gate:
            gate = "gate P (plunger page)"
        T.append("| %s | %s | %s | %s | %s | %s | %s |" % (pn, revision.rev(pn, name), r[2].replace("|", "/"), FOLDER_TXT[folder],
                                                          order.qty_text(pn, r[8]), gate or "-", SEC[folder]))
        S[folder].append("| **%s** %s (%s) | %s | %s | %s | %s; %s | %s | %s |" % (pn, name, revision.rev(pn, name), fl, r[4], r[5], r[6], r[7],
                                                                           order.qty_text(pn, r[8]), rem.replace("|", "/")))
        arr[folder].append("- **%s %s** (%s): %s" % (pn, name, revision.rev(pn, name), " ".join(r[11])))
    A = []
    for folder, hdr in (("PCBWay_CNC", "**Machined (PCBWay CNC machining)**"), ("PCBWay_3D_printing", "**Printed (PCBWay 3D printing)**"),
                        ("PCBWay_sheet_metal", "**Sheet (PCBWay sheet metal)**"),
                        ("home_print", "**Home prints**")):
        A += [hdr, ""] + arr[folder] + [""]
    n = {f: [e for e in E if folder_of(e[2]) == f] for f in okey}
    nfiles = {f: len(os.listdir(os.path.join(TREE, f))) if os.path.isdir(os.path.join(TREE, f)) else 0 for f in okey}
    r4 = sorted({e[0] for e in E if revision.rev(e[0], e[1]) == "r4"})
    tree = ["| Folder | What | Files |", "|---|---|---|",
            "| `JLCPCB/head_board/` | Gerber archive, parts lists (**r4 list `_bom_jlc_r4.csv` to upload**, all 18 LEDs white; the released `_bom_jlc.csv` with amber "
            "and red is the alternative), placement file (CPL), full parts list | %d |" % len(os.listdir(os.path.join(TREE, "JLCPCB", "head_board"))),
            "| `JLCPCB/fan_board/` | the same for the fan board | %d |" % len(os.listdir(os.path.join(TREE, "JLCPCB", "fan_board"))),
            "| `JLCPCB/SIMPLIFIED_BUILD.md` | what is placed, what plugs where, the board checklist | 1 |"] + (
            ["| `PCBWay_PCB/` | the boards' PCBWay option (written by the board job; how to order: `../pcb/PCBWAY_ORDER.md`); the JLCPCB files above stay "
             "the checked alternative: you choose | %d |" % len(os.listdir(os.path.join(TREE, "PCBWay_PCB")))] if os.path.isdir(os.path.join(TREE, "PCBWay_PCB")) else []) + [
            "| `PCBWay_CNC/` | %d machined parts: STEP + drawing PDF + order sheet each | %d |" % (len(n["PCBWay_CNC"]), nfiles["PCBWay_CNC"]),
            "| `PCBWay_3D_printing/` | %d printed parts: STEP + order sheet each | %d |" % (len(n["PCBWay_3D_printing"]), nfiles["PCBWay_3D_printing"]),
            "| `PCBWay_sheet_metal/` | %d laser-cut parts: DXF + drawing PDF + STEP + order sheet each | %d |" % (len(n["PCBWay_sheet_metal"]), nfiles["PCBWay_sheet_metal"]),
            "| `home_print/` | %d parts you print at home: STEP + order sheet (settings) each | %d |" % (len(n["home_print"]), nfiles["home_print"]),
            "| `glass_dome/` | the dome M-D01: drawing, DXF, quote request (released, unchanged) | %d |" % len(os.listdir(os.path.join(TREE, "glass_dome"))),
            "| `PURCHASE_LIST.md`, `purchase_list.csv` | the bought parts (written together by `make_purchase_list.py`) | - |",
            "",
            "Counted against `cad/p1/PART_LIST.md` by `cad/p1/review/sync_order_tree.py`: %d made parts and assembly aids in the four folders, "
            "plus the glass dome and the two boards. Changed or new in r4 (%d part numbers, upload their `_r4` files): %s. Deleted in r4 and "
            "gone from the tree: the filter frame M-C04, the printed inlet sleeve, the button cap, the light arcs, the coring jig M-X04a/b. "
            "`old/` and `resin_dome/` are kept for the record and are not ordered. The made parts' folders were `JLCCNC/`, `JLC3DP/` and "
            "`sheet_metal/` until 1 December 2026: the supplier changed to PCBWay on your instruction (brief 10.50); the files did not change." % (len(E), len(r4), ", ".join(r4))]
    s = _block(s, "tree (written by cad/p1/review/sync_order_tree.py)", "\n".join(tree))
    s = _block(s, "parts table (written by cad/p1/review/sync_order_tree.py)", "\n".join(T))
    s = _block(s, "arrival (written by cad/p1/review/sync_order_tree.py)", "\n".join(A))
    for folder in ("PCBWay_3D_printing", "PCBWay_CNC", "PCBWay_sheet_metal"):
        s = _block(s, "service %s (written by cad/p1/review/sync_order_tree.py)" % folder, "\n".join(S[folder]))
    open(gp, "w").write(s)
    return len(T) - 2


def main():
    write = "--check" not in sys.argv
    E = entries()
    want, missing_src, copied, removed = sync(E, write=write)
    if write:
        print("copied or updated %d files; removed %d stale files%s" % (len(copied), len(removed), (": " + ", ".join(removed)) if removed else ""))
    for m in missing_src:
        print("  SOURCE MISSING: " + m)
    if write:
        print("ORDER_GUIDE.md: %d rows in the parts table" % guide(E))
    lines, miss, stale, pl = check(E, want)
    print("made parts in PART_LIST.md: %d (incl. assembly aids and the released glass and boards where listed)" % len(pl))
    print("\n".join(lines))
    counts = {f: len(os.listdir(os.path.join(TREE, f))) if os.path.isdir(os.path.join(TREE, f)) else 0 for f in FOLDERS}
    print("files per folder: " + ", ".join("%s %d" % kv for kv in counts.items()))
    for m in miss:
        print("  MISSING: " + m)
    for s in stale:
        print("  STALE: " + s)
    if not miss and not stale and not missing_src:
        print("RESULT: none missing, none stale")
        return 0
    print("RESULT: %d missing, %d stale" % (len(miss) + len(missing_src), len(stale)))
    return 1


if __name__ == "__main__":
    sys.exit(main())
