"""PanHalo P1 (release r4, 1 Dec 2026; r3 29 Nov 2026) - exports: one STEP per part, the assembly STEP (and its zip and read-back listing),
masses, the part list, the bought-part report, the list of unconfirmed facts and the parameter table.

    python3 export.py              everything into out/ (and PARAMS_P1.md next to params.py)
    python3 export.py --no-step    tables only
    python3 export.py --only lid   only the lower lid's modules: their part STEP files, their rows of parts.json and masses.csv,
                                   and out/P1_lower_lid_r4.step (the lower lid alone); nothing of the upper lid is built or touched
    python3 export.py --only puck  the same for the upper lid and the boards (out/P1_upper_lid_r4.step)

Files (out/):
  step/P1_<pn>_<name>_<rev>.step      each part in the assembled position (CAD frame: z = 0 at the glass top at r 46), turned
                                      parts in their own frame; <rev> = r3 for a part changed or new in release r3, r2 for a part
                                      unchanged since release r2 (revision.py). The stale _r2 file of a changed part is removed.
  P1_assembly_r4.step                 the whole lid (brief 10.14): every part with a plain unique name ('M-T01 drum top') and its
                                      true colour from part_style.py; groups 'Lower lid', 'Upper lid', 'Boards and wiring', each
                                      with a named instance; only the glass dome is see-through. After writing, the file is read
                                      back twice: as text (names, instance names, one see-through style) and with the XCAF reader a
                                      CAD viewer uses (step_readback.py): every part's name, colour and volume as read must match
                                      the model. The listing is out/P1_assembly_r4_readback.txt (and .json).
  P1_assembly_r4_step.zip             the same file zipped (about 1/5 of the size), for e-mail and upload
  P1_lower_lid_r4.step, P1_upper_lid_r4.step   each half alone, the same names and colours
  masses.json / masses.csv            part, half, owner, level, process, material, volume, density, mass, basis
  parts.json                          the part list with level (real / skeleton / envelope), step, owner, notes
  bought_report.txt, unconfirmed.txt  the bought models' dimensions and every UNCONFIRMED fact the CAD uses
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
import bought  # noqa: E402
import params  # noqa: E402
import part_style  # noqa: E402
import revision  # noqa: E402

OUT = os.path.join(HERE, "out")
STEPDIR = os.path.join(OUT, "step")
ASSEMBLY_STEP = "P1_assembly_r4.step"      # r4 = round r4 (brief 10.15 to 10.40); r3 = the appearance corrections of brief 10.14
HALF_STEP = {"lid": "P1_lower_lid_r4.step", "puck": "P1_upper_lid_r4.step"}
ONLY = {"lid": ["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_tools"],
        "puck": ["puck_drum", "puck_top", "puck_fan", "puck_head", "harness", "boards"]}


def color_of(p):
    """True colour of a part as ordered or bought (part_style.py); only the glass dome is see-through [audit L-7, G-23]."""
    return part_style.colour_of(p)


def build_assembly(parts, groups=("lid", "puck", "board")):
    """The assembly tree: one group per half, every part under its plain unique name [audit L-8, G-22]."""
    shown = [p for p in parts if not p.pn.startswith("KO-") and p.group in groups]
    part_style.check(shown)
    assy = cq.Assembly(name=part_style.ASSEMBLY_NAME)
    for half in groups:
        mine = [p for p in shown if p.group == half]
        if not mine:
            continue
        sub = cq.Assembly(name=part_style.GROUPS[half])
        for p in mine:
            if getattr(p, "subs", None):          # r4: a part with coloured sub-shapes (the boards) becomes a small sub-assembly
                sub.add(part_node(p), name=part_style.label_of(p))
            else:
                sub.add(p.shape, name=part_style.label_of(p), color=cq.Color(*part_style.colour_of(p)))
        assy.add(sub, name=part_style.GROUPS[half])
    return assy, shown


def part_node(p, name=None):
    """A part with Part.subs as an assembly: one child per sub-shape (its name, its main colour); pieces of another colour are
    coloured sub-shapes of that child (r4, brief 10.20: the boards with every placed part in its true colours)."""
    node = cq.Assembly(name=name or part_style.label_of(p))
    for s in p.subs:
        child = cq.Assembly(s["shape"], name=s["name"], color=cq.Color(*s["colour"]))
        for piece, c in s.get("pieces", []):
            if tuple(c) != tuple(s["colour"]):
                child.addSubshape(piece, color=cq.Color(*c))
        node.add(child, name=s["name"])
    return node


def write_assembly_step(assy, path):
    """Write the assembly with a name on every INSTANCE as well as on every product. CadQuery's own export leaves the
    sub-assemblies' instances unnamed, and a viewer then shows their entity numbers (792, 828, 835) [audit G-22]."""
    from cadquery.occ_impl.assembly import toCAF
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.Interface import Interface_Static
    from OCP.STEPCAFControl import STEPCAFControl_Writer
    from OCP.STEPControl import STEPControl_StepModelType
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.TDataStd import TDataStd_Name
    from OCP.TDF import TDF_Label, TDF_LabelSequence
    from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool
    from OCP.XSControl import XSControl_WorkSession
    _, doc = toCAF(assy, True)
    tool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())

    def name_of(label):
        attr = TDataStd_Name()
        return attr.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), attr) else ""

    def walk(label, depth=0):
        comps = TDF_LabelSequence()
        XCAFDoc_ShapeTool.GetComponents_s(label, comps, False)
        for i in range(1, comps.Length() + 1):
            c = comps.Value(i)
            ref = TDF_Label()
            if XCAFDoc_ShapeTool.GetReferredShape_s(c, ref):
                nm = name_of(ref)
                if nm:
                    TDataStd_Name.Set_s(c, TCollection_ExtendedString(nm))
                if depth < 4:
                    walk(ref, depth + 1)
    free = TDF_LabelSequence()
    tool.GetFreeShapes(free)
    for i in range(1, free.Length() + 1):
        walk(free.Value(i))
    session = XSControl_WorkSession()
    writer = STEPCAFControl_Writer(session, False)
    writer.SetColorMode(True)
    writer.SetLayerMode(True)
    writer.SetNameMode(True)
    Interface_Static.SetIVal_s("write.surfacecurve.mode", 1)
    Interface_Static.SetIVal_s("write.precision.mode", 0)
    Interface_Static.SetCVal_s("xstep.cascade.unit", "MM")
    Interface_Static.SetCVal_s("write.step.unit", "MM")
    writer.Transfer(doc, STEPControl_StepModelType.STEPControl_AsIs)
    assert writer.Write(path) == IFSelect_RetDone, "the assembly STEP could not be written: %s" % path
    return path


def verify_assembly_step(path, shown):
    """Read the written file back as text and check what a viewer will show [audit G-22, G-23, section 5 item 4]: every part's
    name is there, no name ends in '_<number>', no instance is unnamed or numbered, and exactly the glass is see-through."""
    import re
    txt = open(path, errors="replace").read()
    txt = re.sub(r"\r?\n(?!#)", "", txt)          # STEP wraps long lines (also inside a name): a line that does not start an entity continues the last
    products = set(re.findall(r"PRODUCT\(\s*'([^']*)'", txt))
    inst = re.findall(r"NEXT_ASSEMBLY_USAGE_OCCURRENCE\(\s*'[^']*'\s*,\s*'([^']*)'", txt)
    transparent = len(re.findall(r"SURFACE_STYLE_TRANSPARENT\(", txt))
    colours = set(re.findall(r"COLOUR_RGB\(\s*'[^']*'\s*,\s*([0-9.E+-]+)\s*,\s*([0-9.E+-]+)\s*,\s*([0-9.E+-]+)", txt))
    want = {part_style.label_of(p) for p in shown}
    too_long = sorted(n for n in want if len(n) > 72)
    assert not too_long, "names longer than 72 characters (a STEP writer wraps them): %s" % too_long
    missing = sorted(want - products)
    bad_names = sorted(n for n in products | set(inst) if re.search(r"_\d+$", n) or "half_" in n)
    blank = [n for n in inst if not n.strip() or n.strip().isdigit()]
    n_glass = sum(len(p.shape.Solids()) or 1 for p in shown if p.pn == "M-D01")
    res = dict(products=len(products), instances=len(inst), colours=len(colours), transparent=transparent, missing=missing, bad_names=bad_names,
               blank_instances=len(blank), ok=not missing and not bad_names and not blank and transparent == n_glass)
    print("  read back %s: %d product names, %d instances, %d colours, %d see-through style(s) (the glass: %d); missing %d, indexed or internal "
          "names %d, unnamed instances %d -> %s" % (os.path.basename(path), res["products"], res["instances"], res["colours"], transparent, n_glass,
                                                    len(missing), len(bad_names), len(blank), "OK" if res["ok"] else "FAIL"))
    assert res["ok"], "assembly STEP check failed: %s" % {k: v for k, v in res.items() if k in ("missing", "bad_names", "blank_instances", "transparent")}
    return res


def fname(p):
    """P1_<pn>_<name>[_<variant>]_<rev>.step, rev from revision.py (r3 = changed or new in release r3)."""
    return revision.step_name(p.pn, p.name, p.variant)


def readback_assembly_step(path, shown):
    """Read the written assembly back with OCCT's XCAF reader (what FreeCAD, Fusion, Onshape and most viewers use) and compare
    each part as read with the model: name, colour (sRGB within 0.005, alpha), number of solids and volume (0.1 %). Writes
    <file>_readback.txt and .json next to the file. Returns the list of rows."""
    import step_readback
    res = step_readback.read(path)
    want = {part_style.label_of(p): p for p in shown if not getattr(p, "subs", None)}
    want_sub = {s["name"]: (p, s) for p in shown if getattr(p, "subs", None) for s in p.subs}     # r4: sub-shapes of a part (boards)
    rows, bad = [], []
    for r in res["parts"]:
        p = want.get(r["product"])
        col = r["colour"]
        row = dict(group=r["path"][-1] if r["path"] else "", name=r["product"], instance=r["instance"], colour=col, solids=r["solids"], volume=r["volume"])
        if p is None and r["product"] in want_sub:
            p, s = want_sub[r["product"]]
            c, v = s["colour"], s["shape"].Volume()
            ok_c = col is not None and max(abs(a - b) for a, b in zip(col[:3], c[:3])) < 0.005
            ok_v = abs(r["volume"] - v) <= 1e-3 * max(v, 1e-6) + 1e-4
            ok_g = row["group"] == part_style.label_of(p)
            row.update(pn=p.pn, material=p.material, ok=ok_c and ok_v and ok_g and r["instance"] == r["product"])
            if not row["ok"]:
                bad.append("%s: colour %s (model %s) volume %.3f (model %.3f) group '%s'" % (r["product"], col, c, r["volume"], v, row["group"]))
        elif p is None:
            bad.append("not in the model: %s" % r["product"])
        else:
            c = part_style.colour_of(p)
            v = p.shape.Volume()
            ok_c = col is not None and max(abs(a - b) for a, b in zip(col[:3], c[:3])) < 0.005 and abs(col[3] - c[3]) < 0.005
            ok_v = abs(r["volume"] - v) <= 1e-3 * max(v, 1e-6)
            ok_n = r["instance"] == r["product"]
            ok_g = row["group"] == part_style.group_of(p)
            row.update(pn=p.pn, material=p.material, ok=ok_c and ok_v and ok_n and ok_g)
            if not row["ok"]:
                bad.append("%s: colour %s (model %s) volume %.2f (model %.2f) instance '%s' group '%s'" % (r["product"], col, c, r["volume"], v, r["instance"], row["group"]))
        rows.append(row)
    missing = sorted((set(want) | set(want_sub)) - {r["product"] for r in res["parts"]})
    bad += ["missing in the file: %s" % m for m in missing]
    see = [r["name"] for r in rows if r["colour"] and r["colour"][3] < 1.0]
    if see != [part_style.label_of(p) for p in shown if p.pn == "M-D01"]:
        bad.append("see-through parts as read: %s (only the glass dome may be)" % see)
    groups = [t for t in res["tree"] if t["kind"] == "group"]
    if any(not g["instance"] or g["instance"].isdigit() for g in groups):
        bad.append("a group without a name: %s" % groups)
    base = os.path.splitext(path)[0]
    json.dump(dict(file=res["file"], size_mb=res["size_mb"], roots=res["roots"], groups=[g["instance"] for g in groups], parts=rows, problems=bad,
                   read_s=res["read_s"]), open(base + "_readback.json", "w"), indent=1)
    L = ["Read-back of %s (%.1f MB) with the OCCT XCAF STEP reader, %s" % (res["file"], res["size_mb"], time.strftime("%Y-%m-%d %H:%M")),
         "Root: %s. Groups: %s." % (", ".join(res["roots"]), ", ".join(g["instance"] for g in groups)),
         "Colours are sRGB 0..1 as written in the file; alpha 1.00 = opaque.", "",
         "%-18s %-52s %-24s %6s %10s  %s" % ("group", "part name (instance = product)", "colour r g b / alpha", "solids", "volume mm3", "check")]
    for r in rows:
        c = r["colour"]
        L.append("%-18s %-52s %-24s %6d %10.1f  %s" % (r["group"], r["name"], "%.2f %.2f %.2f / %.2f" % tuple(c) if c else "none", r["solids"], r["volume"],
                                                       "ok" if r.get("ok") else "FAIL"))
    L += ["", "%d parts read; %d with a matching name, colour, group and volume; see-through: %s; problems: %d" % (
        len(rows), sum(1 for r in rows if r.get("ok")), ", ".join(see) or "none", len(bad))] + ["  " + b for b in bad]
    open(base + "_readback.txt", "w").write("\n".join(L) + "\n")
    print("  XCAF read-back %s: %d parts, %d ok, see-through: %s, problems %d" % (os.path.basename(path), len(rows), sum(1 for r in rows if r.get("ok")),
                                                                              ", ".join(see) or "none", len(bad)))
    assert not bad, "assembly STEP read-back: %s" % bad[:5]
    return rows


def readback_part_steps(files, out_txt):
    """r4 (task step 4): read every single-part STEP back (OCCT STEP reader) and assert that every solid in it is valid; the volume
    as read is compared with the model's (0.2 %). Writes out_txt; returns the list of problems."""
    from OCP.BRepCheck import BRepCheck_Analyzer
    rows, bad = [], []
    for f, p, *own in files:
        ref = own[0] if own and own[0] is not None else p.shape     # a part written in its own frame holds one piece: compare with that piece
        try:
            w = cq.importers.importStep(f)
            sols = [so for v in w.vals() for so in (v.Solids() if hasattr(v, "Solids") else [])]
            valid = sum(1 for so in sols if BRepCheck_Analyzer(so.wrapped).IsValid())
            vol = sum(so.Volume() for so in sols)
            vm = ref.Volume()
            ok_v = abs(vol - vm) <= 2e-3 * max(vm, 1e-6) + 1e-3
            ok = bool(sols) and valid == len(sols) and ok_v
        except Exception as e:                      # noqa: BLE001
            sols, valid, vol, vm, ok = [], 0, 0.0, ref.Volume(), False
            bad.append("%s: %s" % (os.path.basename(f), e))
        rows.append((os.path.basename(f), len(sols), valid, vm, vol, ok))
        if not ok:
            bad.append("%s: %d solids, %d valid, volume %.3f read / %.3f model" % (os.path.basename(f), len(sols), valid, vol, vm))
    L = ["Read-back of every single-part STEP in out/step/ (OCCT STEP reader, BRepCheck_Analyzer on every solid), %s" % time.strftime("%Y-%m-%d %H:%M"),
         "%-64s %7s %6s %14s %14s  %s" % ("file", "solids", "valid", "volume model", "volume read", "check")]
    L += ["%-64s %7d %6d %14.3f %14.3f  %s" % (r[0], r[1], r[2], r[3], r[4], "ok" if r[5] else "FAIL") for r in rows]
    L += ["", "%d files read; %d ok; problems: %d" % (len(rows), sum(1 for r in rows if r[5]), len(bad))] + ["  " + x for x in bad]
    open(out_txt, "w").write("\n".join(L) + "\n")
    print("  single-part STEP read-back: %d files, %d ok, %d problems -> %s" % (len(rows), sum(1 for r in rows if r[5]), len(bad), os.path.basename(out_txt)))
    return bad


def zip_step(path):
    import zipfile
    z = os.path.splitext(path)[0] + "_step.zip"
    with zipfile.ZipFile(z, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as f:
        f.write(path, arcname=os.path.basename(path))
    return z


def _merge_rows(path, new_rows, as_csv=False):
    """--only: replace the rows of the exported parts in a whole-package table and keep every other row."""
    cols = ["pn", "name", "variant", "half", "owner", "level", "process", "material", "volume_cm3", "density", "mass_g", "basis", "in_assembly"]
    key = lambda r: (r["pn"], r["name"], r.get("variant") or "")  # noqa: E731
    fresh = {key(r): r for r in new_rows}
    if as_csv:
        old_rows = list(csv.DictReader(open(path))) if os.path.exists(path) else []
        out, seen = [], set()
        for r in old_rows:
            k = key(r)
            out.append({c: fresh[k][c] for c in cols} if k in fresh else r)
            seen.add(k)
        out += [{c: r[c] for c in cols} for k, r in fresh.items() if k not in seen]
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(out)
        return
    old_rows = json.load(open(path)) if os.path.exists(path) else []
    out, seen = [], set()
    for r in old_rows:
        k = key(r)
        out.append(fresh.get(k, r))
        seen.add(k)
    out += [r for k, r in fresh.items() if k not in seen]
    json.dump(out, open(path, "w"), indent=1)


def export(parts, derived, do_step=True, only=None):
    os.makedirs(STEPDIR, exist_ok=True)
    t0 = time.time()
    extra = []
    for m, D in derived.items():
        for v in (D or {}).get("hat_variants", {}).values():
            extra.append(v)
        for v in (D or {}).get("variants", {}).values():      # spares, alternatives and tools of a module (not in the assembly)
            extra.append(v)
    pf = {}
    for m, D in derived.items():
        pf.update((D or {}).get("part_frame", {}))          # parts turned into their assembled place: the STEP file is in the part's own frame
    rows, written = [], []
    for p in parts + extra:
        rows.append(dict(pn=p.pn, name=p.name, variant=p.variant, title=p.title, half=p.group, owner=p.owner, level=p.level, process=p.process,
                         material=p.material, bought=p.bought, volume_cm3=round(p.shape.Volume() / 1000.0, 3), density=p.density,
                         mass_g=round(p.mass(), 2), basis="fixed (bought or estimate)" if p.fixed_mass is not None else "CAD volume x density",
                         asm_step=p.asm_step, asm_with=p.asm_with, step_file="step/" + fname(p), notes=p.notes, unconfirmed=p.unconfirmed,
                         in_assembly=p not in extra, qty=p.qty, order=p.order))
        if do_step and not p.pn.startswith("KO-"):
            if getattr(p, "subs", None) and assembly.key(p) not in pf:
                # r4 (boards_check finding 8): a part with coloured sub-shapes (the boards) is written in its colours, one named
                # child per placed part, as in the assembly STEP
                write_assembly_step(part_node(p, os.path.splitext(fname(p))[0]), os.path.join(STEPDIR, fname(p)))
            else:
                cq.exporters.export(cq.Workplane().add(pf.get(assembly.key(p), p.shape)), os.path.join(STEPDIR, fname(p)), exportType="STEP")
            written.append((os.path.join(STEPDIR, fname(p)), p, pf.get(assembly.key(p))))
            mine = fname(p)
            for old in ("_r2.step", "_r3.step", "_r4.step"):   # the older names of a part that changed since (r3, r4)
                stale = os.path.join(STEPDIR, mine[:-len("_r4.step")] + old)
                if not mine.endswith(old) and os.path.exists(stale):
                    os.remove(stale)
    if do_step:
        for k in revision.REPLACED_ALL:                    # files of parts that r3 or r4 no longer has (revision.R4_DELETED)
            pn, nm = k.split(":")
            for v in ("_r2", "_r3", "_r4"):
                for f in [os.path.join(STEPDIR, "P1_%s_%s%s.step" % (pn, nm, v))] + \
                         [os.path.join(STEPDIR, g) for g in os.listdir(STEPDIR) if g.startswith("P1_%s_%s_" % (pn, nm)) and g.endswith(v + ".step")]:
                    if os.path.exists(f):
                        os.remove(f)
                        print("  removed the file of a deleted part: %s" % os.path.basename(f))
        if "--no-part-readback" not in sys.argv:
            readback_part_steps(written, os.path.join(OUT, "P1_parts_r4_readback.txt"))
        jobs = [(("lid", "puck", "board"), ASSEMBLY_STEP), (("lid",), HALF_STEP["lid"]), (("puck", "board"), HALF_STEP["puck"])] if only is None else \
            [((("lid",) if only == "lid" else ("puck", "board")), HALF_STEP[only])]
        for groups, fn in jobs:
            assy, shown = build_assembly(parts, groups)
            path = os.path.join(OUT, fn)
            write_assembly_step(assy, path)
            verify_assembly_step(path, shown)
            if fn == ASSEMBLY_STEP:
                readback_assembly_step(path, shown)
                z = zip_step(path)
                print("  %s (%.1f MB)" % (os.path.basename(z), os.path.getsize(z) / 1e6))
            print("  STEP: %d files + %s (%.1f MB), %.0f s" % (len(rows), os.path.basename(path), os.path.getsize(path) / 1e6, time.time() - t0))
    if only is not None:                                   # one half only: its rows replace the old ones; the whole-lid tables stay
        _merge_rows(os.path.join(OUT, "parts.json"), rows)
        _merge_rows(os.path.join(OUT, "masses.csv"), rows, as_csv=True)
        return rows, sum(r["mass_g"] for r in rows if r["in_assembly"])
    json.dump(rows, open(os.path.join(OUT, "parts.json"), "w"), indent=1)
    with open(os.path.join(OUT, "masses.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pn", "name", "variant", "half", "owner", "level", "process", "material", "volume_cm3", "density", "mass_g", "basis", "in_assembly"])
        for r in rows:
            w.writerow([r[k] for k in ("pn", "name", "variant", "half", "owner", "level", "process", "material", "volume_cm3", "density", "mass_g", "basis", "in_assembly")])
    mrows, total, t4 = assembly.mass_budget(parts)
    json.dump(dict(rows=[dict(half=a, pn=b, name=c, g=d, definition_g=e, basis=f) for a, b, c, d, e, f in mrows], total_g=total, total_g_glass_4mm=t4,
                   accepted_g=1420.0, note="D-13: about 1.42 kg accepted for P1 with 3.0 mm glass; the 1,300 g target stays the product's"),
              open(os.path.join(OUT, "masses.json"), "w"), indent=1)
    bought.load_all()
    open(os.path.join(OUT, "bought_report.txt"), "w").write(bought.report() + "\n")
    unc = bought.unconfirmed()
    for p in parts:
        unc += ["%s %s: %s" % (p.pn, p.name, u) for u in p.unconfirmed]
    open(os.path.join(OUT, "unconfirmed.txt"), "w").write("UNCONFIRMED facts the CAD uses (the worst case is modelled)\n" + "\n".join("- " + u for u in unc) + "\n")
    open(os.path.join(HERE, "PARAMS_P1.md"), "w").write(params.params_markdown())
    return rows, total


if __name__ == "__main__":
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    assert only in (None, "lid", "puck"), "--only lid | puck"
    parts, derived, pending = assembly.build(only=ONLY[only] if only else None)
    rows, total = export(parts, derived, do_step="--no-step" not in sys.argv, only=only)
    print("  %d part files; mass %.0f g%s; pending modules: %s" % (len(rows), total, " (this half only)" if only else "", ", ".join(pending)))
