#!/usr/bin/env python3
"""JLCPCB files for a sensor-board delivery panel, and their checks. Run on the HOST after the single board has been
released with tools/jlc/jlc_fab.py (which checks the board itself) and the panel built with make_panel.py:

    python3 panel_fab.py hall_board|probe_board

Writes <board>/panel/fab/: <NAME>_panel_gerbers.zip, <NAME>_panel_bom_jlc.csv, <NAME>_panel_cpl_jlc.csv, gerbers/,
and <board>/panel/reports/panel_report.md (+ json). Every check is PASS / WARN / FAIL; exit 1 on a FAIL.

Checks: the panel's rule file equals the master; DRC of the panel (no schematic: its nets are renamed per board) with
the JLC rules; the Gerbers and drill files read back (tools/jlc/check_gerbers.py); every mouse-bite hole centred
0.25 mm inside a board's edge and clear of its copper; the placement file equals the single board's, board by board
(same parts, same rotations, positions shifted by each board's place in the panel); the BOM's part numbers equal
the single board's.
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.abspath(os.path.join(HERE, ".."))
JLC = os.path.join(PCB, "tools", "jlc")
sys.path.insert(0, HERE)
CFG = {"hall_board": "P1_M-E03_hall-board", "probe_board": "P1_M-E04_probe-board"}
ZIP_EXT = (".gtl", ".gbl", ".gto", ".gbo", ".gts", ".gbs", ".gtp", ".gbp", ".gm1", ".drl")

CHECKS = []


def add(group, check, status, detail):
    CHECKS.append(dict(group=group, check=check, status=status, detail=detail))
    print(f"  {status:4s}  [{group}] {check}: {detail}")


def sh(cmd, cwd, ok=(0,)):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900)
    if r.returncode not in ok:
        raise SystemExit(f"failed: {' '.join(cmd)}\n{r.stdout[-2000:]}{r.stderr[-2000:]}")
    return r.returncode, r.stdout + r.stderr


def main():
    key = sys.argv[1]
    name = CFG[key]
    bdir = os.path.join(PCB, key)
    pdir = os.path.join(bdir, "panel")
    pname = name + "_panel"
    pcb = pname + ".kicad_pcb"
    fab, rep = os.path.join(pdir, "fab"), os.path.join(pdir, "reports")
    if os.path.isdir(fab):
        shutil.rmtree(fab)
    for d in (fab, os.path.join(fab, "gerbers"), rep):
        os.makedirs(d, exist_ok=True)
    # board geometry from the panel builder
    src = open(os.path.join(HERE, "make_panel.py")).read()
    m = re.search(r"RAIL, GAP, BAR = ([\d.]+), ([\d.]+), ([\d.]+)", src)
    RAIL, GAP, BAR = map(float, m.groups())
    m = re.search(r"MB_D, MB_PITCH, MB_IN = ([\d.]+), ([\d.]+), ([\d.]+)", src)
    MB_D, MB_PITCH, MB_IN = map(float, m.groups())
    cfg = eval(re.search(r'"%s": (dict\([^)]*\))' % key, src).group(1))
    L, W, n = cfg["L"], cfg["W"], cfg["n"]
    bu0 = RAIL + GAP
    offs = [(bu0, BAR + GAP + i * (W + GAP)) for i in range(n)]

    # 1. rules file
    a = open(os.path.join(pdir, pname + ".kicad_dru")).read().strip()
    b = open(os.path.join(JLC, "jlcpcb_2layer.kicad_dru")).read().strip()
    add("rules", "panel rule file equals tools/jlc/jlcpcb_2layer.kicad_dru", "PASS" if a == b else "FAIL",
        "identical" if a == b else "DIFFERENT")
    # 2. DRC (no parity: the panel has no schematic)
    code, _ = sh(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-all", "--exit-code-violations",
                  "-o", os.path.join(rep, "drc.json"), pcb], pdir, ok=(0, 5))
    drc = json.load(open(os.path.join(rep, "drc.json")))
    v = drc["violations"]
    add("panel", "DRC with the JLC rules (errors and warnings)", "PASS" if not v else "FAIL",
        f"{len(v)} findings" + (": " + "; ".join(sorted({x['type'] for x in v})) if v else ""))
    add("panel", "DRC: every connection routed", "PASS" if not drc["unconnected_items"] else "FAIL",
        f"{len(drc['unconnected_items'])} unconnected")
    # 3. facts, Gerbers, drill
    sh(["kpython", os.path.join(JLC, "board_info.py"), pcb, os.path.join(rep, "board_info.json")], pdir)
    info = json.load(open(os.path.join(rep, "board_info.json")))
    o = info["outline_mm"]
    ox, oy = info["aux_origin_mm"]
    add("panel", "drill/place origin at the panel's bottom-left corner",
        "PASS" if abs(ox - o["left"]) < 1e-3 and abs(oy - o["bottom"]) < 1e-3 else "FAIL",
        f"panel {o['width']} x {o['height']} mm")
    sh(["kicad-cli", "pcb", "export", "gerbers", "-o", "fab/gerbers/", "--layers",
        "F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts",
        "--subtract-soldermask", "--no-x2", "--no-netlist", "--use-drill-file-origin", "--precision", "6", pcb], pdir)
    sh(["kicad-cli", "pcb", "export", "drill", "-o", "fab/gerbers/", "--format", "excellon", "--drill-origin", "plot",
        "--excellon-units", "mm", "--excellon-zeros-format", "decimal", "--excellon-oval-format", "alternate",
        "--excellon-separate-th", "--generate-map", "--map-format", "gerberx2", pcb], pdir)
    sh(["kpython", "-I", "-W", "ignore", os.path.join(JLC, "check_gerbers.py"), "fab/gerbers", "reports/board_info.json",
        os.path.join(JLC, "jlc_rules.json"), "2", "reports/gerber_check.json"], pdir, ok=(0, 1))
    for x in json.load(open(os.path.join(rep, "gerber_check.json"))):
        add("gerbers", x["check"], x["status"], x["detail"])
    zpath = os.path.join(fab, pname + "_gerbers.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(os.path.join(fab, "gerbers"))):
            if f.lower().endswith(ZIP_EXT):
                z.write(os.path.join(fab, "gerbers", f), f)
        zl = z.namelist()
    add("gerbers", "zip for upload", "PASS" if len(zl) >= 10 else "FAIL", f"{os.path.basename(zpath)}: {len(zl)} files")
    # 4. mouse bites: every KiKit_MB hole 0.25 inside a board's edge (board frame box), clear of copper (DRC above)
    holes = [f for f in info["footprints"] if f["ref"].startswith("KiKit_MB")]
    bad = []
    y0 = cfg["y0"]
    for f in holes:
        x, y = f["xy_mm"]
        depth = []
        for (u0, v0) in offs:
            # distance inside the board's nearest edge (box of the board; tabs only sit on straight edges)
            if u0 - 0.01 <= x <= u0 + L + 0.01 and v0 - 0.01 <= y <= v0 + W + 0.01:
                depth.append(min(x - u0, u0 + L - x, y - v0, v0 + W - y))
        if not depth or abs(min(depth) - MB_IN) > 0.02:
            bad.append(f"{f['ref']} at ({x:.2f}, {y:.2f})")
    add("panel", f"mouse-bite holes {MB_D} mm, centred {MB_IN} mm inside a board's edge", "PASS" if holes and not bad
        else "FAIL", f"{len(holes)} holes; wrong: {bad or 'none'}")
    # 5. placement and BOM
    sh(["kicad-cli", "pcb", "export", "pos", "-o", f"fab/gerbers/{pname}_pos_kicad.csv", "--format", "csv", "--units",
        "mm", "--side", "both", "--use-drill-file-origin", pcb], pdir)
    pos = list(csv.DictReader(open(os.path.join(fab, "gerbers", f"{pname}_pos_kicad.csv"))))
    fps = {f["ref"]: f for f in info["footprints"]}
    cpl, bom = [], {}
    for p in pos:
        ref = p["Ref"]
        f = fps.get(ref)
        if not f or not re.fullmatch(r"C\d+", f["fields"].get("LCSC", "").strip()):
            continue
        if f["fields"].get("JLC_Assemble", "").strip().lower() == "no":
            continue
        rot = (float(p["Rot"]) + float(f["fields"].get("JLC_Rotation", "") or 0)) % 360
        side = "Top" if p["Side"].lower() == "top" else "Bottom"
        cpl.append([ref, f"{float(p['PosX']):.4f}", f"{float(p['PosY']):.4f}", side, f"{rot:g}"])
        k = (p["Val"], f["fpid"].split(":")[-1], f["fields"]["LCSC"].strip())
        bom.setdefault(k, []).append(ref)
    cpl.sort(key=lambda r: (re.sub(r"[\d_]", "", r[0]), r[0]))
    with open(os.path.join(fab, pname + "_cpl_jlc.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        w.writerows(cpl)
    with open(os.path.join(fab, pname + "_bom_jlc.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
        for (val, fp, lc), refs in sorted(bom.items()):
            w.writerow([val, ",".join(sorted(refs)), fp, lc])
    # compare with the single board's released files
    single = list(csv.DictReader(open(os.path.join(bdir, "fab", name + "_cpl_jlc.csv"))))
    sbom = list(csv.DictReader(open(os.path.join(bdir, "fab", name + "_bom_jlc.csv"))))
    s_lcsc = {d.strip(): r["LCSC Part #"] for r in sbom for d in r["Designator"].split(",")}
    diffs = []
    per_board = {}
    for r in cpl:
        base, k = r[0].rsplit("_", 1)
        per_board.setdefault(k, []).append((base, float(r[1]), float(r[2]), r[3], float(r[4])))
    if len(per_board) != n:
        diffs.append(f"{len(per_board)} boards in the placement file, {n} expected")
    for k, rows in per_board.items():
        got = {b_: (x, y, s, rt) for b_, x, y, s, rt in rows}
        if set(got) != {r["Designator"] for r in single}:
            diffs.append(f"board {k}: parts {sorted(got)} differ from the single board's")
            continue
        r0 = single[0]
        dx = got[r0["Designator"]][0] - float(r0["Mid X"])
        dy = got[r0["Designator"]][1] - float(r0["Mid Y"])
        if not any(abs(dx - u) < 0.01 and abs(dy - v_) < 0.01 for u, v_ in offs):
            diffs.append(f"board {k}: offset ({dx:.3f}, {dy:.3f}) is not a board place of the panel")
        for r in single:
            x, y, s, rt = got[r["Designator"]]
            if abs(x - float(r["Mid X"]) - dx) > 0.005 or abs(y - float(r["Mid Y"]) - dy) > 0.005 or \
                    s != r["Layer"] or abs((rt - float(r["Rotation"])) % 360) > 0.01:
                diffs.append(f"board {k} {r['Designator']}: {x, y, s, rt} against {r}")
        for b_ in got:
            if fps[f"{b_}_{k}"]["fields"].get("LCSC", "").strip() != s_lcsc.get(b_):
                diffs.append(f"{b_}_{k}: LCSC differs from the single board's BOM")
    add("cpl", f"panel placement = the single board's, {n} times, shifted by each board's place",
        "PASS" if not diffs else "FAIL", "; ".join(diffs) or f"{len(cpl)} placements, {n} boards, rotations equal")
    add("bom", "panel BOM: the single board's part numbers", "PASS" if {k[2] for k in bom} == set(s_lcsc.values())
        else "FAIL", f"{len(bom)} lines, {sum(len(v_) for v_ in bom.values())} parts: "
        + "; ".join(f"{lc} x{len(refs)}" for (_, _, lc), refs in sorted(bom.items())))
    add("bom", "LCSC numbers checked against jlcpcb.com/parts", "WARN", "none verified yet (as the single board's)")
    # report
    cnt = {s: sum(1 for c in CHECKS if c["status"] == s) for s in ("PASS", "WARN", "FAIL")}
    files = []
    for f in sorted(os.listdir(fab)):
        p = os.path.join(fab, f)
        if os.path.isfile(p):
            import hashlib
            files.append((f, hashlib.sha256(open(p, "rb").read()).hexdigest()))
    L_ = [f"# {pname}: panel release report", "", f"{cnt}", "", "| Group | Check | Status | Detail |",
          "|---|---|---|---|"] + [f"| {c['group']} | {c['check']} | {c['status']} | {c['detail']} |" for c in CHECKS] + \
        ["", "## Files to upload (SHA-256)", ""] + [f"- `{f}` {h}" for f, h in files]
    open(os.path.join(rep, "panel_report.md"), "w").write("\n".join(L_) + "\n")
    json.dump(CHECKS, open(os.path.join(rep, "panel_report.json"), "w"), indent=1)
    print(f"panel_fab: {cnt} -> {os.path.join(rep, 'panel_report.md')}")
    sys.exit(1 if cnt["FAIL"] else 0)


if __name__ == "__main__":
    main()
