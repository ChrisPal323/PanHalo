"""Numbers of release r4 for proto/docs/r4/RELEASE_r4.md, read from the files the release wrote (nothing is recomputed here).

    python3 review/integ_r4/release_numbers.py
"""
import json
import os
import re
import zipfile

P1 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(P1, "out")


def main():
    for f in ("checks_p1_quick.json", "checks_p1.json"):
        p = os.path.join(OUT, f)
        if not os.path.exists(p):
            print(f, "missing")
            continue
        d = json.load(open(p))
        rows = d["checks"]
        bad = [r for r in rows if not r["ok"] and not r["tracked"] and not r["pending"]]
        opn = [r for r in rows if not r["ok"] and r["tracked"] and not r["pending"]]
        print("%s (%s): %d rows, %d ok, %d FAILED, %d open, %d pending; mass %.0f g" % (
            f, os.path.getmtime(p), len(rows), sum(1 for r in rows if r["ok"] and not r["pending"]), len(bad), len(opn),
            sum(1 for r in rows if r["pending"]), d.get("mass_total_g", 0)))
        cats = {}
        for r in rows:
            c = cats.setdefault(r["cat"], [0, 0])
            c[0] += 1
            c[1] += 0 if (r["ok"] or r["tracked"] or r["pending"]) else 1
        for k, (n, b) in cats.items():
            print("   %-70s %4d rows %3d FAILED" % (k[:70], n, b))
        for r in bad:
            print("   FAILED [%s] %s = %s (%s)" % (r["cat"][:20], r["name"][:160], r["value"], r["requirement"][:80]))
        for r in opn:
            print("   OPEN [%s] %s" % (r["cat"][:20], r["name"][:120]))
    for f in ("P1_assembly_r4_readback.txt", "P1_parts_r4_readback.txt"):
        p = os.path.join(OUT, f)
        if os.path.exists(p):
            L = open(p).read().splitlines()
            print(f, ":", [x for x in L if re.search(r"parts read|files read", x)])
    for f in ("P1_assembly_r4.step", "P1_lower_lid_r4.step", "P1_upper_lid_r4.step", "P1_assembly_r4_step.zip"):
        p = os.path.join(OUT, f)
        if os.path.exists(p):
            print("%s %.1f MB" % (f, os.path.getsize(p) / 1e6))
    z = os.path.join(OUT, "P1_assembly_r4_step.zip")
    if os.path.exists(z):
        with zipfile.ZipFile(z) as zf:
            print("zip test:", zf.testzip() or "ok", [(i.filename, i.file_size) for i in zf.infolist()])
    m = os.path.join(OUT, "masses.json")
    if os.path.exists(m):
        d = json.load(open(m))
        print("mass 3.0 glass %.0f g, 4.0 glass %.0f g" % (d["total_g"], d["total_g_glass_4mm"]))
    pj = os.path.join(OUT, "parts.json")
    if os.path.exists(pj):
        rows = json.load(open(pj))
        ina = [r for r in rows if r["in_assembly"]]
        print("parts in the assembly %d (made %d, bought %d); variants and tools %d; step files %d" % (
            len(ina), sum(1 for r in ina if not r["bought"]), sum(1 for r in ina if r["bought"]), len(rows) - len(ina), len(os.listdir(os.path.join(OUT, "step")))))


if __name__ == "__main__":
    main()
