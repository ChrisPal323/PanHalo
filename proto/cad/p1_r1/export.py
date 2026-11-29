"""PanHalo P1 - exports: one STEP per part, the assembly STEP, masses, the parameter table, the bought-part
report and the list of unconfirmed facts.

    python3 export.py              everything into out/ (and PARAMS_P1.md next to params.py)
    python3 export.py --no-step    masses and tables only

Files (out/):
  P1_<pn>_<name>_r1.step          each part in the assembled position (CAD frame)
  P1_assembly_moduleB_r1.step     the whole lid with Module B, parts named and coloured by group
  masses.json / masses.csv        part, group, process, material, volume, density, mass, basis
  parts.json                      the part list with level (real / skeleton / envelope), step, notes
  bought_report.txt               bought parts: dimensions, tolerances, status
  unconfirmed.txt                 every UNCONFIRMED fact the models use (worst case modelled)
"""
import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402

import assembly  # noqa: E402
import params  # noqa: E402
from bought import catalog  # noqa: E402

OUT = os.path.join(HERE, "out")
COLOR = {"lid": (0.75, 0.78, 0.82, 1.0), "puck": (0.18, 0.18, 0.2, 1.0), "board": (0.1, 0.45, 0.2, 1.0), "context": (0.5, 0.5, 0.5, 1.0)}
MAT_COLOR = {"clear polycarbonate": (0.85, 0.92, 1.0, 0.35), "silicone": (0.9, 0.88, 0.8, 1.0), "aluminium": (0.8, 0.8, 0.82, 1.0),
             "PA12": (0.15, 0.15, 0.16, 1.0), "POM": (0.1, 0.1, 0.1, 1.0), "PMMA": (0.95, 0.95, 0.95, 0.8), "304": (0.6, 0.6, 0.62, 1.0)}


def color_of(p):
    for k, c in MAT_COLOR.items():
        if k.lower() in p.material.lower():
            return c
    return COLOR.get(p.group, (0.5, 0.5, 0.5, 1.0))


def fname(p):
    nm = p.name.replace("/", "-")
    pn = p.pn.replace("/", "-")
    return "P1_%s_%s_r1.step" % (pn, nm)


def export(parts, do_step=True):
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    rows = []
    for p in parts:
        v = p.shape.Volume() / 1000.0
        rows.append(dict(pn=p.pn, name=p.name, title=p.title, group=p.group, process=p.process, material=p.material, level=p.level,
                         qty=p.qty, volume_cm3=round(v, 3), density=p.density, mass_g=round(p.mass(), 2),
                         basis="fixed" if p.fixed_mass is not None else "CAD volume x density", asm_step=p.asm_step,
                         step_file=fname(p), notes=p.notes, unconfirmed=p.unconfirmed))
        if do_step:
            cq.exporters.export(cq.Workplane().add(p.shape), os.path.join(OUT, fname(p)), exportType="STEP")
    if do_step:
        assy = cq.Assembly(name="P1_moduleB")
        for grp in ("lid", "puck", "board"):
            sub = cq.Assembly(name="grp_" + grp)
            for p in parts:
                if p.group == grp:
                    sub.add(p.shape, name="%s_%s" % (p.pn.replace("/", "-"), p.name), color=cq.Color(*color_of(p)))
            assy.add(sub, name="grp_" + grp)
        path = os.path.join(OUT, "P1_assembly_moduleB_r1.step")
        assy.save(path, exportType="STEP")
        print("  STEP: %d parts + assembly (%.1f MB), %.0f s" % (len(parts), os.path.getsize(path) / 1e6, time.time() - t0))
    json.dump(rows, open(os.path.join(OUT, "parts.json"), "w"), indent=1)
    with open(os.path.join(OUT, "masses.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pn", "name", "group", "process", "material", "level", "volume_cm3", "density_g_cm3", "mass_g", "basis"])
        for r in rows:
            w.writerow([r["pn"], r["name"], r["group"], r["process"], r["material"], r["level"], r["volume_cm3"], r["density"], r["mass_g"], r["basis"]])
    budget, total = assembly.mass_budget(parts, params.PARAMS)
    json.dump(dict(parts=rows, budget=budget, total_g=total, target_g=1300.0), open(os.path.join(OUT, "masses.json"), "w"), indent=1)
    open(os.path.join(OUT, "bought_report.txt"), "w").write(catalog.report() + "\n")
    unc = catalog.unconfirmed_list()
    for p in parts:
        for u in p.unconfirmed:
            unc.append("%s %s: %s" % (p.pn, p.name, u))
    open(os.path.join(OUT, "unconfirmed.txt"), "w").write("UNCONFIRMED facts used by the CAD (the worst case is modelled)\n" + "\n".join("- " + u for u in unc) + "\n")
    open(os.path.join(HERE, "PARAMS_P1.md"), "w").write(params.params_markdown())
    return rows, budget, total


if __name__ == "__main__":
    parts, D = assembly.build(params.PARAMS)
    rows, budget, total = export(parts, do_step="--no-step" not in sys.argv)
    for b in budget:
        print("  %-10s %7.1f g" % (b["group"], b["mass"]))
    print("  TOTAL %.1f g" % total)
