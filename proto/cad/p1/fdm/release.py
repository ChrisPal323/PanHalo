"""Release of the printed test version (lead's tool): copy every package's STL into build_proto/stl/ under a numbered name in
the order the founder prints and uses them, check each file once more, zip the folder, and write the table that
build_proto/make_build_proto_md.py turns into BUILD_PROTO.md.

    python3 fdm/release.py            (after every package ran with 0 FAILED: fdm/out/<package>_parts.json)

Writes: build_proto/stl/NN_<part number>_<name>[_xQ].stl, build_proto/P1_proto_stl.zip, build_proto/print_table.json.
Fails loudly: a package row that is not ok, a missing STL, a part of the ORDER list that no package delivered, a file that
fails printcheck or supcheck (the designed supports body by body) now, two parts with one number.
"""
import json
import os
import shutil
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(P1)))
sys.path.insert(0, P1)
OUT = os.path.join(HERE, "out")
DST = os.path.join(ROOT, "build_proto")

# print / assembly order: (number, part number, name as the package wrote it or None = any). A part a package absorbed is not here.
ORDER = [
    ("00a", "M-X20a", None), ("00b", "M-X20b", None), ("00c", "M-X20c", None),           # fit test (three small pieces, one plate): printed first
    ("01", "M-D01", "dome-test-slice"),                                                  # proof piece of the dome: printed before the dome
    ("02", "M-D02", "seat-ring"), ("02b", "M-D02", "seat-ring_for-320-bed"), ("03", "M-D05", None), ("04", "M-D01", "dome"),
    ("05", "M-H01", None), ("06", "M-H02", None),
    ("07", "M-C01", None), ("08", "M-C02", None), ("09", "M-K01", None), ("10", "M-C10", None), ("11", "M-C11", None),
    ("12", "M-FW01", None), ("13", "M-F02", None), ("14", "M-F01", None), ("15", "M-F04", None), ("16", "M-F05", None), ("17", "M-S01", None),
    ("18", "M-T01", None), ("19", "M-T02", None), ("20", "M-FW02", None), ("20b", "M-FW02b", None), ("21", "M-FW03", None), ("22", "M-FW05", None),
    ("23", "M-G01", None), ("24", "M-G09", None), ("25", "M-S02", None), ("26", "M-G05", None), ("27", "M-G06", None),
    ("28", "M-G02", None), ("29", "M-G08", None), ("30", "M-G03", None), ("31", "M-G03b", None), ("32", "M-G07", None),
    ("33", "M-X06a", None), ("34", "M-X06b", None), ("35", "M-X10", None),
]
OPTIONAL = {"M-D02:seat-ring_for-320-bed", "M-D01:dome-test-slice", "M-X10"}    # may be absent from a package without stopping the release
ALTERNATIVE = {"M-D02:seat-ring_for-320-bed": "only if your bed is 320 mm deep: print this INSTEAD of file 02 (pans up to 318 mm across)"}
PROOF = {"M-D01:dome-test-slice": "a slice of the dome: print it before the dome (file 04)", "M-X20a": "fit test: print these three first, on one plate", "M-X20b": "fit test: print these three first, on one plate",
         "M-X20c": "fit test: print these three first, on one plate"}
PLAIN = {   # plain names (as BUILD.md's, plus the parts that only the printed version has)
    "M-D01": "Dome (printed stand-in for the glass)", "M-D01:dome-test-slice": "Dome test slice", "M-D02": "Seat ring, rim under the dome",
    "M-D02:seat-ring_for-320-bed": "Seat ring, trimmed for a 320 mm bed", "M-D05": "Top ring, rim over the dome", "M-H01": "Hub", "M-H02": "Clamp nut",
    "M-C01": "Cartridge cap", "M-C02": "Nozzle ring", "M-K01": "Basket", "M-C10": "Filter frame", "M-C11": "Filter top grid", "M-T02": "Motor hat",
    "M-FW03": "Fan hub cup", "M-FW05": "Fan clamp ring", "M-S01": "Column sleeve", "M-S02": "Floor spacer", "M-FW01": "Lower drum", "M-F02": "Pilot sleeve",
    "M-F04": "Plunger plug", "M-F05": "Screw cap", "M-T01": "Drum top", "M-FW02": "Fan wheel", "M-G01": "Head base", "M-G09": "Latch bolt",
    "M-G02": "Head cap", "M-G03": "Button", "M-G03b": "Button keeper", "M-G06": "Light tray", "M-G08": "Window segment", "M-G07": "USB plug",
    "M-F01": "Inlet guard", "M-G05": "Spreader plate", "M-X06a": "Hub spanner (tool)", "M-X06b": "Nut key (tool)", "M-X10": "Practice block (tool)",
    "M-X20a": "Fit test, bolt", "M-X20b": "Fit test, ring", "M-X20c": "Fit test, plate", "M-FW02b": "Fan wheel shroud",
}


HINT = {    # short print hints for the table of BUILD_PROTO.md (the package's long notes go into the assembly text); brim, infill and walls come from the part's settings
    "M-X20a": "print the three fit test pieces together, before anything else", "M-X20b": "with 00a", "M-X20c": "with 00a",
    "M-D01:dome-test-slice": "print it before the dome (file 04)", "M-D01:dome": "the longest print; clean bed",
    "M-D02": "clean bed; let it cool on the bed", "M-D02:seat-ring_for-320-bed": "clean bed; let it cool on the bed",
    "M-H01": "10 C hotter than your usual PLA setting",
    "M-F05": "print the 4 caps and the 3 plugs together on one plate", "M-F04": "with the caps (file 16)",
    "M-G08": "white or natural PLA; the three on one plate; brim 3 mm", "M-G06": "white or natural PLA",
    "M-G02": "the bed face is the seen top: use your best sheet", "M-T01": "clean bed, glue stick", "M-C10": "clean bed, glue stick",
}


def hint(r):
    s = r.get("settings") or {}
    bits = []
    if s.get("brim"):
        bits.append("brim %s mm" % s["brim"])
    if s.get("infill") and int(s["infill"]) != 25:
        bits.append("infill %s %%" % s["infill"])
    if s.get("walls") and int(s["walls"]) != 3:
        bits.append("%s walls" % s["walls"])
    if s.get("layer") and float(s["layer"]) != 0.2:
        bits.append("layer %s mm" % s["layer"])
    h = HINT.get("%s:%s" % (r["pn"], r["name"])) or HINT.get(r["pn"])
    if h:
        bits.append(h)
    return "; ".join(bits)


def die(msg):
    print("RELEASE STOPPED: " + msg)
    sys.exit(1)


def main():
    from fdm import printcheck, supcheck
    rows = []
    for f in sorted(os.listdir(OUT)):
        if f.endswith("_parts.json") and not f.startswith("selftest"):
            for r in json.load(open(os.path.join(OUT, f))):
                rows.append(dict(r, package=f[:-len("_parts.json")]))
    if not rows:
        die("no package tables in fdm/out/")
    bad = [r for r in rows if not r.get("ok")]
    if bad and "--force" not in sys.argv:
        die("package rows that are not ok: " + ", ".join("%s %s" % (r["pn"], r["name"]) for r in bad))
    absorbed = {pn: r for r in rows for pn in (r.get("replaces") or []) if pn != r["pn"]}
    num = {}
    for tag, pn, nm in ORDER:
        hits = [r for r in rows if r["pn"] == pn and (nm is None or r["name"] == nm) and (r["pn"], r["name"]) not in num]
        if not hits:
            if pn in absorbed or pn in OPTIONAL or ("%s:%s" % (pn, nm)) in OPTIONAL:
                continue
            die("part %s %s of the order list: no package delivered it and none absorbed it" % (pn, nm or ""))
        for i, r in enumerate(sorted(hits, key=lambda r: r["name"])):
            num[(r["pn"], r["name"])] = tag + ("" if len(hits) == 1 else "abcdef"[i])
    extra = [r for r in rows if (r["pn"], r["name"]) not in num]
    nxt = 40
    for r in sorted(extra, key=lambda r: (r["pn"], r["name"])):
        num[(r["pn"], r["name"])] = "%02d" % nxt
        nxt += 1
    if os.path.isdir(os.path.join(DST, "stl")):
        shutil.rmtree(os.path.join(DST, "stl"))
    os.makedirs(os.path.join(DST, "stl"))
    table, seen = [], set()
    for r in sorted(rows, key=lambda r: num[(r["pn"], r["name"])]):
        tag = num[(r["pn"], r["name"])]
        key = "%s:%s" % (r["pn"], r["name"])
        name = "%s_%s_%s%s.stl" % (tag, r["pn"], r["name"], ("_x%d" % r["qty"]) if r["qty"] > 1 else "")
        if name in seen or tag in {t["number"] for t in table}:
            die("two parts would be called %s (number %s)" % (name, tag))
        seen.add(name)
        src = os.path.join(P1, r["stl"])
        if not os.path.isfile(src):
            die("missing STL " + r["stl"])
        dst = os.path.join(DST, "stl", name)
        shutil.copyfile(src, dst)
        pc = printcheck.check(dst, h=float((r.get("settings") or {}).get("layer", 0.2)), quiet=True)
        if not pc["ok"] and "--force" not in sys.argv:
            die("%s fails printcheck: %s" % (name, "; ".join(pc["faults"])))
        sc = supcheck.check(dst, brim=float((r.get("settings") or {}).get("brim") or 0))     # the designed supports body by body (A-print-8)
        if not sc["ok"] and "--force" not in sys.argv:
            die("%s fails supcheck: %s" % (name, "; ".join(sc["faults"])))
        table.append(dict(r, number=tag, file="build_proto/stl/" + name, printcheck_ok=pc["ok"], supcheck_ok=sc["ok"], bed_hold_mm2=sc["bed_hold_mm2"], bytes=os.path.getsize(dst),
                          plain=PLAIN.get(key) or PLAIN.get(r["pn"]) or r["name"].replace("-", " ").capitalize(),
                          alternative=ALTERNATIVE.get(key), proof=PROOF.get(key) or PROOF.get(r["pn"]),
                          tool=r["pn"].startswith("M-X"), hint=hint(r), supports_n=(r.get("supports") if isinstance(r.get("supports"), int) else len(r.get("supports") or []))))
        print("  %-56s %6.1f MB  %s" % (name, os.path.getsize(dst) / 1e6, "ok" if pc["ok"] and sc["ok"] else "FAILS " + ("printcheck" if not pc["ok"] else "supcheck")))
    zpath = os.path.join(DST, "P1_proto_stl.zip")
    with zipfile.ZipFile(zpath + ".tmp", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for t in table:
            zi = zipfile.ZipInfo("P1_proto_stl/" + os.path.basename(t["file"]), date_time=(2026, 12, 2, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, open(os.path.join(ROOT, t["file"]), "rb").read())
    os.replace(zpath + ".tmp", zpath)
    json.dump(dict(parts=table, absorbed={pn: "%s %s" % (r["pn"], r["name"]) for pn, r in absorbed.items()}), open(os.path.join(DST, "print_table.json"), "w"), indent=1)
    mins = sum((t.get("minutes") or 0) * t["qty"] for t in table if not t.get("alternative"))
    grams = sum((t.get("filament_g") or 0) * t["qty"] for t in table if not t.get("alternative"))
    print("release: %d STL files, zip %.1f MB, print time %.1f h and filament %.0f g for one lid with its proof pieces and tools (designed supports included; the alternative file not counted)"
          % (len(table), os.path.getsize(zpath) / 1e6, mins / 60.0, grams))
    return 0


if __name__ == "__main__":
    sys.exit(main())
