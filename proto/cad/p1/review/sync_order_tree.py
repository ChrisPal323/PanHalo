"""Release r4 (1 Dec 2026): copy every made part's current files and order sheet into the order tree proto/order/, remove stale
files, and check the tree against PART_LIST.md and the exported STEP files. It can simply be run again after every export.

    python3 review/sync_order_tree.py            sync (copy, remove stale) and check
    python3 review/sync_order_tree.py --check    check only, change nothing

Run it after export.py (out/step), lid_drawings.py and puck_drawings.py (drawings/), order.py (order/*.md) and part_list.py
(PART_LIST.md). Names come from revision.py (r2 / r3 / r4 tags), the rows from order.py.

Folders (proto/order/):
  JLCCNC/       machined parts: STEP + drawing PDF + order sheet
  JLC3DP/       printed parts (MJF; the USB-C cover in FDM TPU): STEP + order sheet
  sheet_metal/  laser-cut parts: DXF + drawing PDF (+ STEP) + order sheet
  home_print/   parts the founder prints at home (FDM): STEP + order sheet (not ordered from JLC)
  glass_dome/, JLCPCB/   released; only checked for presence, never changed here.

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

FOLDERS = ("JLCCNC", "JLC3DP", "sheet_metal", "home_print")
RELEASED = {"M-D01": ("glass_dome", ["P1_M-D01_glass_dome.pdf", "P1_M-D01_glass_dome.dxf", "P1_glass_dome_RFQ.md"]),
            "M-E01": ("JLCPCB/head_board", ["P1_M-E01_head-board_gerbers.zip", "P1_M-E01_head-board_bom_jlc_r4.csv", "P1_M-E01_head-board_cpl_jlc.csv"]),
            "M-E02": ("JLCPCB/fan_board", ["P1_M-E02_fan-board_gerbers.zip", "P1_M-E02_fan-board_bom_jlc.csv", "P1_M-E02_fan-board_cpl_jlc.csv"])}
VARIANTS = {"M-G07:usb-cover-open"}          # a picture variant of a part, not a part to order


def folder_of(service):
    if service == order.CNC:
        return "JLCCNC"
    if service == order.SHEET:
        return "sheet_metal"
    if str(service).startswith("home print"):
        return "home_print"
    if service == order.JLC3DP:
        return "JLC3DP"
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
    return [m.group(1) for m in re.finditer(r"^\| (M-[A-Z0-9]+) \|", sec, flags=re.M)]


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
        m = re.match(r"P1_(M-[A-Z0-9]+)_(.+?)_r[234]\.step$", fn)
        if m and ("%s:%s" % (m.group(1), m.group(2).split("_")[0])) not in VARIANTS:
            model_pns.add(m.group(1))
    for pn in sorted(model_pns - set(pl)):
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


def main():
    write = "--check" not in sys.argv
    E = entries()
    want, missing_src, copied, removed = sync(E, write=write)
    if write:
        print("copied or updated %d files; removed %d stale files%s" % (len(copied), len(removed), (": " + ", ".join(removed)) if removed else ""))
    for m in missing_src:
        print("  SOURCE MISSING: " + m)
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
