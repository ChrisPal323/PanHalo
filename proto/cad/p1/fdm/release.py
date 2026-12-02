"""Release of the printed test version (lead's tool): copy every package's STL into build_proto/stl/ under a numbered name in
the order the founder prints and uses them, check each file once more, zip the folder, and write the table that
build_proto/make_build_proto_md.py turns into BUILD_PROTO.md.

    python3 fdm/release.py            (after every package ran with 0 FAILED: fdm/out/<package>_parts.json)

Writes: build_proto/stl/NN_<part number>_<name>[_xQ].stl, build_proto/P1_proto_stl.zip, build_proto/print_table.json.
Fails loudly: a package row that is not ok, a missing STL, a part of the ORDER list that no package delivered, a file that
fails printcheck now, two parts with one number.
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

# print / assembly order: (number, part number, name as the package wrote it or None = any); a part a package absorbed is not here
ORDER = [
    (0, "M-X20", None),                                                                    # fit test: printed first
    (1, "M-D02", None), (2, "M-D05", None), (3, "M-D01", None),                           # rim rings, dome
    (4, "M-H01", None), (5, "M-H02", None),                                               # hub, nut
    (6, "M-C01", None), (7, "M-C02", None), (8, "M-K01", None), (9, "M-C10", None), (10, "M-C11", None),
    (11, "M-FW01", None), (12, "M-F02", None), (13, "M-F01", None), (14, "M-F04", None), (15, "M-F05", None), (16, "M-S01", None),
    (17, "M-T01", None), (18, "M-T02", None), (19, "M-FW02", None), (20, "M-FW03", None), (21, "M-FW05", None),
    (22, "M-G01", None), (23, "M-G09", None), (24, "M-S02", None), (25, "M-G05", None), (26, "M-G06", None),
    (27, "M-G02", None), (28, "M-G08", None), (29, "M-G03", None), (30, "M-G07", None),
    (31, "M-X06a", None), (32, "M-X06b", None), (33, "M-X10", None),
]


def die(msg):
    print("RELEASE STOPPED: " + msg)
    sys.exit(1)


def main():
    from fdm import printcheck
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
    for n, pn, nm in ORDER:
        hits = [r for r in rows if r["pn"] == pn and (nm is None or r["name"] == nm)]
        if not hits:
            if pn in absorbed:
                continue
            die("part %s of the order list: no package delivered it and none absorbed it" % pn)
        for i, r in enumerate(sorted(hits, key=lambda r: r["name"])):
            num[(r["pn"], r["name"])] = (n, i)
    extra = [r for r in rows if (r["pn"], r["name"]) not in num]
    nxt = max(n for n, _, _ in ORDER) + 1
    for r in sorted(extra, key=lambda r: (r["pn"], r["name"])):
        num[(r["pn"], r["name"])] = (nxt, 0)
        nxt += 1
    if os.path.isdir(os.path.join(DST, "stl")):
        shutil.rmtree(os.path.join(DST, "stl"))
    os.makedirs(os.path.join(DST, "stl"))
    table, seen = [], set()
    for r in sorted(rows, key=lambda r: num[(r["pn"], r["name"])]):
        n, i = num[(r["pn"], r["name"])]
        tag = "%02d%s" % (n, "abcdef"[i] if i or sum(1 for k in num.values() if k[0] == n) > 1 else "")
        name = "%s_%s_%s%s.stl" % (tag, r["pn"], r["name"], ("_x%d" % r["qty"]) if r["qty"] > 1 else "")
        if name in seen:
            die("two parts would be called " + name)
        seen.add(name)
        src = os.path.join(P1, r["stl"])
        if not os.path.isfile(src):
            die("missing STL " + r["stl"])
        dst = os.path.join(DST, "stl", name)
        shutil.copyfile(src, dst)
        pc = printcheck.check(dst, h=float((r.get("settings") or {}).get("layer", 0.2)), quiet=True)
        if not pc["ok"] and "--force" not in sys.argv:
            die("%s fails printcheck: %s" % (name, "; ".join(pc["faults"])))
        table.append(dict(r, number=tag, file="build_proto/stl/" + name, printcheck_ok=pc["ok"], bytes=os.path.getsize(dst)))
        print("  %-52s %6.1f MB  %s" % (name, os.path.getsize(dst) / 1e6, "ok" if pc["ok"] else "FAILS printcheck"))
    zpath = os.path.join(DST, "P1_proto_stl.zip")
    with zipfile.ZipFile(zpath + ".tmp", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for t in table:
            zi = zipfile.ZipInfo("P1_proto_stl/" + os.path.basename(t["file"]), date_time=(2026, 12, 2, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, open(os.path.join(ROOT, t["file"]), "rb").read())
    os.replace(zpath + ".tmp", zpath)
    json.dump(dict(parts=table, absorbed={pn: "%s %s" % (r["pn"], r["name"]) for pn, r in absorbed.items()}), open(os.path.join(DST, "print_table.json"), "w"), indent=1)
    mins = sum((t.get("minutes") or 0) * 1 for t in table)
    grams = sum((t.get("filament_g") or 0) * t["qty"] for t in table)
    print("release: %d STL files, zip %.1f MB, print time %.1f h for one of each file, filament %.0f g for one lid (with designed supports)"
          % (len(table), os.path.getsize(zpath) / 1e6, mins / 60.0, grams))
    return 0


if __name__ == "__main__":
    sys.exit(main())
