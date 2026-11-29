"""Copy the upper lid's order sheets and files (cad/p1/order/, out/step/, drawings/) into the order tree proto/order/ and
update the upper lid's rows of proto/order/ORDER_GUIDE.md (brief 10.14). The lower lid's rows are not touched.

    python3 review/sync_order_tree_upper.py      (after export.py --only puck, puck_drawings.py and order.py)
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

UPPER = ["M-FW01", "M-FW02", "M-FW03", "M-FW05", "M-T01", "M-T02", "M-G01", "M-G02", "M-G03", "M-G05", "M-G06", "M-G07"]
GONE = {"JLC3DP": ["M-G01_head-shell_order-sheet.md", "P1_M-G01_head-shell_r2.step"],
        "JLCCNC": ["M-G02_top-ring_order-sheet.md", "P1_M-G02_top-ring_r2.step", "P1_M-G02_top-ring_r2.pdf"]}
FOLDER = {order.JLC3DP: "JLC3DP", order.CNC: "JLCCNC", order.SHEET: "sheet_metal"}


def main():
    rows = {r[0]: r for r in order.PARTS if r[0] in UPPER}
    for folder, names in GONE.items():
        for n in names:
            p = os.path.join(TREE, folder, n)
            if os.path.exists(p):
                os.remove(p)
                print("  removed", os.path.relpath(p, PROTO))
    guide_rows, arrivals = {}, {}
    for pn in UPPER:
        r = rows[pn]
        pn, name, title, service, process, material, colour, finish, qty, files, remarks, arrival, gate = r
        folder = FOLDER[service]
        os.makedirs(os.path.join(TREE, folder), exist_ok=True)
        for f in files:
            shutil.copy2(os.path.join(P1, f), os.path.join(TREE, folder, os.path.basename(f)))
            if f.endswith(".dxf") or f.endswith(".pdf"):
                stp = os.path.join(P1, "out", "step", os.path.basename(f)[:-4] + ".step")
                if os.path.exists(stp):
                    shutil.copy2(stp, os.path.join(TREE, folder, os.path.basename(stp)))
        txt = open(os.path.join(P1, "order", "%s_%s.md" % (pn, name))).read()
        txt = txt.replace("`proto/cad/p1/out/step/", "`").replace("`proto/cad/p1/drawings/", "`")
        open(os.path.join(TREE, folder, "%s_%s_order-sheet.md" % (pn, name)), "w").write(txt)
        q = qty if not isinstance(qty, int) else str(qty)
        fl = ", ".join("`%s/%s`" % (folder, os.path.basename(f)) for f in files)
        guide_rows[pn] = "| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            pn, title, {"JLC3DP": "JLC3DP", "JLCCNC": "JLCCNC", "sheet_metal": "JLCCNC sheet"}[folder], process, material, colour, finish, q, fl,
            remarks + ((" **Gate: %s**" % gate) if gate else ""))
        arrivals[pn] = "- **%s %s**: %s" % (pn, name, " ".join(arrival))
    gp = os.path.join(TREE, "ORDER_GUIDE.md")
    g = open(gp).read().split("\n")
    out, done = [], set()
    for line in g:
        m = re.match(r"^\| (M-[A-Z0-9]+) \|", line)
        a = re.match(r"^- \*\*(M-[A-Z0-9]+) ", line)
        if m and m.group(1) == "M-G02":                                         # was a machined part: its new row follows M-G01's
            continue
        if a and a.group(1) == "M-G02":
            continue
        if m and m.group(1) in UPPER:
            pn = m.group(1)
            gate = re.search(r" \*\*Gate: [^|]*\*\* \|$", line)
            new = guide_rows[pn]
            if gate and "Gate" not in new:
                new = new[:-2] + gate.group(0)
            out.append(new)
            done.add(("row", pn))
            if pn == "M-G01":
                out.append(guide_rows["M-G02"])
                done.add(("row", "M-G02"))
            if pn == "M-G03":                                                  # the two new parts follow the button cap
                for k in ("M-G06", "M-G07"):
                    out.append(guide_rows[k])
                    done.add(("row", k))
            continue
        if a and a.group(1) in UPPER:
            pn = a.group(1)
            out.append(arrivals[pn])
            done.add(("arr", pn))
            if pn == "M-G01":
                out.append(arrivals["M-G02"])
                done.add(("arr", "M-G02"))
            if pn == "M-G03":
                for k in ("M-G06", "M-G07"):
                    out.append(arrivals[k])
                    done.add(("arr", k))
            continue
        out.append(line)
    s = "\n".join(out)
    # the polycarbonate ring is gone: the head cap is printed
    s = s.replace("M-FW05, M-G02, M-S01, M-S02).", "M-FW05, M-S01, M-S02).")
    s = s.replace(", PC (M-G02) [all on JLCCNC's list, R9 1]", " [all on JLCCNC's list, R9 1]")
    s = s.replace(" M-G02 is bead-blasted on purpose (frosted light ring) [unconfirmed that blasting is offered for PC].", "")
    open(gp, "w").write(s)
    missing = [pn for pn in UPPER if ("row", pn) not in done]
    print("  ORDER_GUIDE.md: %d rows and %d arrival lines replaced; rows not found (add by hand): %s" % (
        sum(1 for d in done if d[0] == "row"), sum(1 for d in done if d[0] == "arr"), ", ".join(missing) or "none"))


if __name__ == "__main__":
    main()
