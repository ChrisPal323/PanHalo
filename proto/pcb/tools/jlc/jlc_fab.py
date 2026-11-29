#!/usr/bin/env python3
"""Make the JLCPCB release package of a KiCad 9 project, and check it. Run on the HOST
(it calls the kicad-cli and kpython wrappers, and CadQuery for the STEP check):

    python3 jlc_fab.py <project_dir>/<name>.kicad_pro [--layers 2|4] [--allow-bottom] [--no-step]

Writes <project_dir>/fab/:
    <name>_gerbers.zip      Gerbers (Protel names) + Excellon drill files: upload to JLCPCB
    <name>_bom_jlc.csv      Comment, Designator, Footprint, LCSC Part #     (JLC assembly BOM)
    <name>_cpl_jlc.csv      Designator, Mid X, Mid Y, Layer, Rotation      (JLC placement file)
    <name>_bom_full.csv     every field (MPN, maker, JLC tier, LCSC status): for people
    <name>.step             the board with its parts, for the CAD
    gerbers/                the loose files the zip is made from, drill maps and job file
    plots/                  2D plots: board top and bottom (SVG), schematic and board (PDF)
and <project_dir>/reports/: erc.json, drc.json, board_info.json, rules_canary_drc.json,
    gerber_check.json, step_check.json, fab_report.json, fab_report.md

Every check is PASS, WARN (a person must look) or FAIL. Exit code 1 if anything FAILs.
Fields read from each symbol: LCSC (C-number), MPN, Manufacturer, JLC_Tier (basic/extended),
LCSC_Status (anything but "verified ..." gives a WARN), JLC_Rotation (degrees added to KiCad's
rotation in the placement file), JLC_Assemble ("no" = left out of the JLC BOM and placement
file, fitted by hand; gives a WARN).
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rules_guard  # noqa: E402

KPY = ["kpython"] if shutil.which("kpython") else [sys.executable]
CLI = "kicad-cli"
ZIP_EXT = (".gtl", ".gbl", ".g1", ".g2", ".gto", ".gbo", ".gts", ".gbs", ".gtp", ".gbp", ".gm1", ".drl")


class Run:
    def __init__(self, prj_dir, name):
        self.prj_dir, self.name = prj_dir, name
        self.checks = []
        self.cmds = []

    def sh(self, cmd, ok_codes=(0,), timeout=900):
        self.cmds.append(" ".join(cmd))
        r = subprocess.run(cmd, cwd=self.prj_dir, capture_output=True, text=True, timeout=timeout)
        out = r.stdout + r.stderr
        if r.returncode not in ok_codes:
            raise RuntimeError(f"command failed ({r.returncode}): {' '.join(cmd)}\n{out[-3000:]}")
        return r.returncode, out

    def add(self, group, check, status, detail):
        self.checks.append({"group": group, "check": check, "status": status, "detail": detail})
        print(f"  {status:4s}  [{group}] {check}: {detail}")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--layers", type=int, choices=(2, 4))
    ap.add_argument("--allow-bottom", action="store_true", help="parts on the bottom side are allowed")
    ap.add_argument("--no-step", action="store_true")
    a = ap.parse_args()

    pro = os.path.abspath(a.project)
    prj_dir, name = os.path.dirname(pro), os.path.splitext(os.path.basename(pro))[0]
    sch, pcb = name + ".kicad_sch", name + ".kicad_pcb"
    fab, rep = os.path.join(prj_dir, "fab"), os.path.join(prj_dir, "reports")
    if os.path.isdir(fab):
        shutil.rmtree(fab)
    for d in (fab, os.path.join(fab, "gerbers"), os.path.join(fab, "plots"), rep):
        os.makedirs(d, exist_ok=True)
    R = Run(prj_dir, name)
    print(f"jlc_fab: {pro}")

    # ---- 1. rules file guard (kicad-cli ignores a broken rules file without a word)
    layers = a.layers
    for x in rules_guard.check(pro, layers):
        R.add("rules", x["check"], x["status"], x["detail"])

    # ---- 2. ERC
    code, _ = R.sh([CLI, "sch", "erc", "--format", "json", "--severity-all", "--exit-code-violations",
                    "-o", "reports/erc.json", sch], ok_codes=(0, 5))
    erc = json.load(open(os.path.join(rep, "erc.json")))
    v = [x for s in erc["sheets"] for x in s["violations"]]
    R.add("schematic", "ERC (errors and warnings)", "PASS" if not v and code == 0 else "FAIL",
          f"{len(v)} findings" + (": " + "; ".join(sorted({x['type'] for x in v})) if v else ""))

    # ---- 3. DRC with schematic parity
    code, _ = R.sh([CLI, "pcb", "drc", "--format", "json", "--severity-all", "--schematic-parity",
                    "--exit-code-violations", "-o", "reports/drc.json", pcb], ok_codes=(0, 5))
    drc = json.load(open(os.path.join(rep, "drc.json")))
    nv, nu, npar = len(drc["violations"]), len(drc["unconnected_items"]), len(drc["schematic_parity"])
    R.add("board", "DRC (errors and warnings)", "PASS" if nv == 0 and code == 0 else "FAIL",
          f"{nv} findings" + (": " + "; ".join(sorted({x['type'] for x in drc['violations']})) if nv else ""))
    R.add("board", "DRC: every connection routed", "PASS" if nu == 0 else "FAIL", f"{nu} unconnected")
    R.add("board", "DRC: board matches schematic", "PASS" if npar == 0 else "FAIL", f"{npar} differences")

    # ---- 4. rules canary: a seeded fault that only the custom rules can catch
    can = os.path.join(os.path.dirname(prj_dir), "_canary_" + name)
    if os.path.isdir(can):
        shutil.rmtree(can)
    os.makedirs(can)
    for f in (name + ".kicad_pro", name + ".kicad_dru", pcb, "fp-lib-table", "sym-lib-table"):
        if os.path.exists(os.path.join(prj_dir, f)):
            shutil.copy(os.path.join(prj_dir, f), can)
    _, seeded = R.sh(KPY + [os.path.join(HERE, "seed_fault.py"), os.path.join(can, pcb), "power_track_0p25"])
    R.sh([CLI, "pcb", "drc", "--format", "json", "--severity-error", "-o",
          os.path.join(rep, "rules_canary_drc.json"), os.path.join(can, pcb)], ok_codes=(0, 5))
    cd = json.load(open(os.path.join(rep, "rules_canary_drc.json")))
    caught = any(x["type"] == "track_width" for x in cd["violations"])
    shutil.rmtree(can)
    R.add("rules", "rules canary: DRC applies the custom JLC rules", "PASS" if caught else "FAIL",
          ("seeded fault (" + seeded.strip().splitlines()[-1].replace("seeded: ", "") + ") was caught")
          if caught else "a 0.25 mm Power-class track was NOT flagged: the .kicad_dru is not in force")

    # ---- 5. board facts
    R.sh(KPY + [os.path.join(HERE, "board_info.py"), pcb, os.path.join(rep, "board_info.json")])
    info = json.load(open(os.path.join(rep, "board_info.json")))
    if layers is None:
        layers = info["copper_layers"]
    R.add("board", "copper layers", "PASS" if info["copper_layers"] == layers else "FAIL",
          f"{info['copper_layers']} in the board, {layers} expected")
    o = info["outline_mm"]
    ox, oy = info["aux_origin_mm"]
    R.add("board", "drill/place origin at the outline's bottom-left corner",
          "PASS" if abs(ox - o["left"]) < 1e-3 and abs(oy - o["bottom"]) < 1e-3 else "FAIL",
          f"origin ({ox}, {oy}); outline left {o['left']}, bottom {o['bottom']}; board {o['width']} x {o['height']} mm")
    unfilled = [z for z in info["zones"] if not z["filled"]]
    R.add("board", "copper pours filled", "PASS" if not unfilled else "FAIL", f"{len(info['zones'])} pours, "
          f"{len(unfilled)} unfilled")

    # ---- 6. Gerbers and drill files (one origin for everything: the drill/place origin)
    cu = "F.Cu,B.Cu" + (",In1.Cu,In2.Cu" if layers == 4 else "")
    R.sh([CLI, "pcb", "export", "gerbers", "-o", "fab/gerbers/", "--layers",
          cu + ",F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts",
          "--subtract-soldermask", "--no-x2", "--no-netlist", "--use-drill-file-origin", "--precision", "6", pcb])
    R.sh([CLI, "pcb", "export", "drill", "-o", "fab/gerbers/", "--format", "excellon", "--drill-origin", "plot",
          "--excellon-units", "mm", "--excellon-zeros-format", "decimal", "--excellon-oval-format", "alternate",
          "--excellon-separate-th", "--generate-map", "--map-format", "gerberx2", pcb])
    code, out = R.sh(KPY + ["-I", "-W", "ignore", os.path.join(HERE, "check_gerbers.py"), "fab/gerbers",
                            "reports/board_info.json", os.path.join(HERE, "jlc_rules.json"), str(layers),
                            "reports/gerber_check.json"], ok_codes=(0, 1))
    for x in json.load(open(os.path.join(rep, "gerber_check.json"))):
        R.add("gerbers", x["check"], x["status"], x["detail"])
    zpath = os.path.join(fab, f"{name}_gerbers.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(os.path.join(fab, "gerbers"))):
            if f.lower().endswith(ZIP_EXT):
                z.write(os.path.join(fab, "gerbers", f), f)
        zl = z.namelist()
    R.add("gerbers", "zip for upload", "PASS" if len(zl) >= 9 + (2 if layers == 4 else 0) + 1 else "FAIL",
          f"{os.path.basename(zpath)}: {', '.join(zl)}")

    # ---- 7. BOM
    fields = ["Value", "Reference", "Footprint", "LCSC", "${QUANTITY}", "MPN", "Manufacturer", "JLC_Tier",
              "LCSC_Status", "JLC_Assemble", "JLC_Rotation"]
    labels = ["Value", "Reference", "Footprint", "LCSC", "Qty", "MPN", "Manufacturer", "JLC_Tier",
              "LCSC_Status", "JLC_Assemble", "JLC_Rotation"]
    R.sh([CLI, "sch", "export", "bom", "-o", f"fab/{name}_bom_full.csv", "--fields", ",".join(fields),
          "--labels", ",".join(labels), "--group-by", "Value,Footprint,LCSC,JLC_Assemble",
          "--ref-range-delimiter", "", "--exclude-dnp", sch])
    rows = list(csv.DictReader(open(os.path.join(fab, f"{name}_bom_full.csv"))))
    jlc_rows, hand, no_lcsc, unverified = [], [], [], []
    for r in rows:
        refs = [x.strip() for x in r["Reference"].split(",") if x.strip()]
        if r.get("JLC_Assemble", "").strip().lower() == "no":
            hand += refs
            continue
        if not re.fullmatch(r"C\d+", r["LCSC"].strip()):
            no_lcsc += refs
        if not r.get("LCSC_Status", "").lower().startswith("verified"):
            unverified += refs
        jlc_rows.append(r)
    with open(os.path.join(fab, f"{name}_bom_jlc.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
        for r in jlc_rows:
            w.writerow([r["Value"], r["Reference"], r["Footprint"].split(":")[-1], r["LCSC"]])
    bom_refs = {x.strip() for r in jlc_rows for x in r["Reference"].split(",") if x.strip()}
    R.add("bom", "every assembled part has an LCSC number", "PASS" if not no_lcsc else "FAIL",
          f"{len(bom_refs)} parts in {len(jlc_rows)} lines; missing or malformed: {no_lcsc or 'none'}")
    R.add("bom", "LCSC numbers checked against jlcpcb.com/parts", "PASS" if not unverified else "WARN",
          f"{len(unverified)} not marked verified: {', '.join(sorted(unverified)) or 'none'} "
          "(stock, price and the part behind each number must be confirmed on the website)")
    if hand:
        R.add("bom", "parts left out of JLC assembly", "WARN", f"{', '.join(sorted(hand))} (JLC_Assemble = no)")
    basic = sum(1 for r in jlc_rows if r.get("JLC_Tier", "").strip().lower() == "basic")
    R.add("bom", "basic vs extended parts", "INFO", f"{basic} basic lines, {len(jlc_rows) - basic} extended or "
          "unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each)")
    fps = {f["ref"]: f for f in info["footprints"]}
    board_parts = {r for r, f in fps.items() if not f["exclude_bom"] and not f["dnp"]}
    sch_parts = {x.strip() for r in rows for x in r["Reference"].split(",") if x.strip()}
    R.add("bom", "BOM and board hold the same parts", "PASS" if board_parts == sch_parts else "FAIL",
          f"only in BOM: {sorted(sch_parts - board_parts) or 'none'}; only on board: "
          f"{sorted(board_parts - sch_parts) or 'none'}")
    # DRC's schematic parity does not compare custom fields (found by a negative test), so the LCSC
    # number in the schematic (which makes the BOM) and on the board (the placement file) are compared here
    lc_sch = {x.strip(): r["LCSC"].strip() for r in rows for x in r["Reference"].split(",") if x.strip()}
    diff = [f"{ref}: schematic {lc_sch[ref] or '-'}, board {fps[ref]['fields'].get('LCSC', '') or '-'}"
            for ref in sorted(lc_sch) if ref in fps and lc_sch[ref] != fps[ref]["fields"].get("LCSC", "").strip()]
    R.add("bom", "LCSC numbers the same in schematic and board", "PASS" if not diff else "FAIL",
          "; ".join(diff) or "all equal (update the board from the schematic if not)")

    # ---- 8. placement file (CPL)
    R.sh([CLI, "pcb", "export", "pos", "-o", f"fab/gerbers/{name}_pos_kicad.csv", "--format", "csv", "--units", "mm",
          "--side", "both", "--use-drill-file-origin", "--exclude-dnp", pcb])
    pos = list(csv.DictReader(open(os.path.join(fab, "gerbers", f"{name}_pos_kicad.csv"))))
    cpl, moved, bottom, outside, polar = [], [], [], [], []
    for p in pos:
        ref = p["Ref"]
        if ref not in bom_refs:
            continue
        f = fps[ref]
        x, y = float(p["PosX"]), float(p["PosY"])
        # Centroid. KiCad's library convention puts an SMD footprint's origin at the part's centre and
        # a through-hole footprint's origin at pin 1. JLC places on the part's centre. So: SMD -> the
        # origin; through-hole -> the centre of the pad box. Where the two differ by more than 0.5 mm
        # the part is listed for a check in JLC's placement preview. A JLC_Offset field "dx dy" (mm, in
        # the footprint's own frame as in the footprint editor, Y down) overrides both.
        c = f.get("pad_center_xy_mm")
        how = "origin"
        if f["tht"] and c:
            x, y, how = c[0], c[1], "pad centre"
        off = f["fields"].get("JLC_Offset", "").replace(",", " ").split()
        if len(off) == 2:
            import math
            dx, dy = float(off[0]), float(off[1])
            th = math.radians(float(p["Rot"]))
            x = float(p["PosX"]) + dx * math.cos(th) + dy * math.sin(th)
            y = float(p["PosY"]) + dx * math.sin(th) - dy * math.cos(th)
            how = f"origin + JLC_Offset ({dx:g}, {dy:g})"
        if c and ((c[0] - float(p["PosX"])) ** 2 + (c[1] - float(p["PosY"])) ** 2) ** 0.5 > 0.5:
            moved.append(f"{ref}: origin ({float(p['PosX']):.2f}, {float(p['PosY']):.2f}), pad centre "
                         f"({c[0]:.2f}, {c[1]:.2f}), used {how}")
        try:
            extra = float(f["fields"].get("JLC_Rotation", "") or 0)
        except ValueError:
            extra = 0.0
        rot = (float(p["Rot"]) + extra) % 360
        side = "Top" if p["Side"].lower() == "top" else "Bottom"
        if side == "Bottom":
            bottom.append(ref)
        if not (0 <= x <= o["width"] and 0 <= y <= o["height"]):
            outside.append(ref)
        if not re.match(r"^(R|C|FB|L)\d", ref):
            polar.append(f"{ref} {rot:g}")
        cpl.append([ref, f"{x:.4f}", f"{y:.4f}", side, f"{rot:g}"])
    with open(os.path.join(fab, f"{name}_cpl_jlc.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        w.writerows(sorted(cpl, key=lambda r: (re.sub(r"\d", "", r[0]), int(re.sub(r"\D", "", r[0]) or 0))))
    cpl_refs = {r[0] for r in cpl}
    R.add("cpl", "placement file and JLC BOM hold the same parts", "PASS" if cpl_refs == bom_refs else "FAIL",
          f"{len(cpl_refs)} placed; only in BOM: {sorted(bom_refs - cpl_refs) or 'none'}; only placed: "
          f"{sorted(cpl_refs - bom_refs) or 'none'}")
    R.add("cpl", "every placement inside the board outline", "PASS" if not outside else "FAIL",
          f"outside: {outside or 'none'} (origin at the bottom-left corner, mm, Y up)")
    R.add("cpl", "all parts on one side", "PASS" if not bottom or a.allow_bottom else "FAIL",
          f"bottom-side parts: {bottom or 'none'} (JLC's economic assembly places one side; recalled)")
    tht = sorted(r for r in bom_refs if fps[r]["tht"])
    R.add("cpl", "through-hole parts in the JLC order", "WARN" if tht else "PASS",
          f"{', '.join(tht) or 'none'}: JLC fits these only on its standard assembly service, at extra cost "
          "per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand")
    R.add("cpl", "parts whose footprint origin is not the pad centre", "WARN" if moved else "PASS",
          f"{'; '.join(moved) or 'none'}. Check each in JLC's placement preview; correct with JLC_Offset")
    R.add("cpl", "orientation to confirm in JLC's placement preview", "WARN",
          f"{len(polar)} parts with a polarity or pin 1: {', '.join(polar)}. JLC's own footprints often differ "
          "from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV")

    # ---- 9. 3D models and STEP
    no_model = [f"{f['ref']} ({f['fpid']})" for f in info["footprints"]
                if f["ref"] in bom_refs and not any(m["exists"] for m in f["models"])]
    R.add("step", "every assembled part has a 3D model file", "PASS" if not no_model else "FAIL",
          f"missing: {no_model or 'none'}")
    if not a.no_step:
        step = os.path.join(fab, f"{name}.step")
        _, out = R.sh([CLI, "pcb", "export", "step", "--force", "--subst-models", "--no-dnp", "--drill-origin", "-o", step, pcb],
                      timeout=1200)
        open(os.path.join(rep, "step_export.log"), "w").write(out)
        bad = [l for l in out.splitlines() if re.search(r"could not|not found|cannot|failed|error", l, re.I)]
        R.add("step", "STEP export without missing-model messages", "PASS" if not bad else "FAIL",
              "; ".join(bad[:5]) or f"{os.path.getsize(step) / 1e6:.2f} MB")
        code, out = R.sh(["python3", os.path.join(HERE, "check_step.py"), step, "reports/board_info.json",
                          "reports/step_check.json"], ok_codes=(0, 1), timeout=1200)
        for x in json.load(open(os.path.join(rep, "step_check.json"))):
            R.add("step", x["check"], x["status"], x["detail"])
    else:
        R.add("step", "STEP export", "WARN", "skipped (--no-step)")

    # ---- 10. 2D plots for people (no 3D rendering)
    R.sh([CLI, "pcb", "export", "svg", "-o", f"fab/plots/{name}_top.svg", "--layers",
          "F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts", "--mode-single", "--page-size-mode", "2",
          "--exclude-drawing-sheet", pcb])
    R.sh([CLI, "pcb", "export", "svg", "-o", f"fab/plots/{name}_bottom.svg", "--layers",
          "B.Cu,B.Silkscreen,B.Mask,Edge.Cuts", "--mode-single", "--page-size-mode", "2", "--mirror",
          "--exclude-drawing-sheet", pcb])
    R.sh([CLI, "pcb", "export", "pdf", "-o", f"fab/plots/{name}_board_fab.pdf", "--layers",
          "F.Fab,F.Silkscreen,Edge.Cuts", pcb])
    R.sh([CLI, "sch", "export", "pdf", "-o", f"fab/plots/{name}_schematic.pdf", sch])
    # pictures of the Gerbers themselves (what the board house sees), drawn by gerbv, not KiCad
    gerbv = ["k9root", "gerbv"] if shutil.which("k9root") else ["gerbv"]
    g = f"fab/gerbers/{name}-"
    for side, cu, silk in (("top", "F_Cu.gtl", "F_Silkscreen.gto"), ("bottom_seen_from_top", "B_Cu.gbl", "B_Silkscreen.gbo")):
        R.sh(gerbv + ["--export=png", "--dpi=400", "--border=2", "--background=#202020",
                      f"--output=fab/plots/{name}_gerber_{side}.png",
                      "--foreground=#c0c0c0", g + "Edge_Cuts.gm1", "--foreground=#ffffff", g + silk,
                      "--foreground=#d4a017", g + cu, "--foreground=#000000", g + "PTH.drl"]
             + ([g + "NPTH.drl"] if os.path.exists(os.path.join(prj_dir, g + "NPTH.drl")) else []), timeout=300)

    # ---- report
    files = []
    for root, _, fs in os.walk(fab):
        for f in sorted(fs):
            p = os.path.join(root, f)
            files.append({"file": os.path.relpath(p, prj_dir), "bytes": os.path.getsize(p), "sha256": sha256(p)})
    n = {s: sum(1 for c in R.checks if c["status"] == s) for s in ("PASS", "WARN", "FAIL", "INFO")}
    verdict = "FAIL" if n["FAIL"] else ("PASS with items for a person to check" if n["WARN"] else "PASS")
    rep_json = {"project": pro, "date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "kicad": subprocess.run([CLI, "version"], capture_output=True, text=True).stdout.strip(),
                "verdict": verdict, "counts": n, "checks": R.checks, "files": files, "commands": R.cmds}
    json.dump(rep_json, open(os.path.join(rep, "fab_report.json"), "w"), indent=1)
    with open(os.path.join(rep, "fab_report.md"), "w") as f:
        f.write(f"# Fabrication report: {name}\n\n")
        f.write(f"Made by tools/jlc/jlc_fab.py on {rep_json['date']} with KiCad {rep_json['kicad']}.\n\n")
        f.write(f"**Verdict: {verdict}.** {n['PASS']} passed, {n['WARN']} for a person to check, "
                f"{n['FAIL']} failed, {n['INFO']} for information.\n\n")
        f.write("| Group | Check | Result | Detail |\n|---|---|---|---|\n")
        for c in R.checks:
            f.write(f"| {c['group']} | {c['check']} | {c['status']} | {c['detail'].replace('|', '/')} |\n")
        f.write("\n## Files\n\n| File | Bytes | SHA-256 (first 16) |\n|---|---|---|\n")
        for x in files:
            f.write(f"| {x['file']} | {x['bytes']} | {x['sha256'][:16]} |\n")
        f.write("\n## Commands run\n\n")
        for c in R.cmds:
            f.write(f"    {c}\n")
    print(f"jlc_fab: {verdict} ({n}) -> {os.path.join(rep, 'fab_report.md')}")
    sys.exit(1 if n["FAIL"] else 0)


if __name__ == "__main__":
    main()
