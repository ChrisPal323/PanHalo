"""The whole printed lid in one place (lead's tool): every printed part from fdm/out/brep/ (assembled position) together with
the bought parts and the two boards of the r4 model.

    bash -c "ulimit -v 9000000; timeout 3000 python3 fdm/integrate.py"          -> fdm/out/integrate_report.txt, .json

A  list: every made part of r4 is printed or absorbed by a printed part (the packages' "replaces"); none twice
B  printed against printed: overlap volume of every pair whose boxes touch (must be 0 except the declared crush ribs)
C  printed against bought: overlap of every pair. Screws, inserts and plungers overlap the plain holes they cut or melt into
   (listed with the volume, judged against the screw's own volume); boards, motor, pack, cables and plugs must overlap nothing
D  near misses: pairs that do not overlap but come nearer than 0.15 without touching (touching = 0.00, a seat): each is either a
   fit of the definition's classes or a place that may bind

The r4 soft parts and the filter are not in this assembly (definition section 4). One heavy python job at a time.
"""
import glob
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)
os.chdir(P1)

import cadquery as cq  # noqa: E402

import assembly  # noqa: E402
from lib import common_volume, min_distance  # noqa: E402

OUT = os.path.join(HERE, "out")
FILTER_PN = ("BP-05", "BP-06", "BP-28")                 # pleat pack, carbon, mesh: no filter in the test
FASTENER = ("screw", "insert", "plunger")               # bought parts that cut or melt into plain printed holes
DECLARED = {}                                            # (printed key, printed key) -> why they overlap (crush ribs); filled by the lead from the hand-overs


def boxes_near(a, b, tol):
    A, B = a.BoundingBox(), b.BoundingBox()
    return not (A.xmin > B.xmax + tol or B.xmin > A.xmax + tol or A.ymin > B.ymax + tol or B.ymin > A.ymax + tol or A.zmin > B.zmax + tol or B.zmin > A.zmax + tol)


def load_printed():
    out, rows = [], []
    for f in sorted(glob.glob(os.path.join(OUT, "*_parts.json"))):
        pkg = os.path.basename(f)[:-len("_parts.json")]
        if pkg == "selftest":
            continue
        for r in json.load(open(f)):
            shape = cq.Shape.importBrep(os.path.join(P1, r["brep"]))
            out.append(("%s:%s" % (r["pn"], r["name"]), shape, dict(r, package=pkg)))
    return out


def main():
    t0 = time.time()
    L = ["Whole printed lid: %s" % time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())]
    printed = load_printed()
    parts, D, _ = assembly.build(verbose=False)
    made = sorted({p.pn for p in parts if p.pn.startswith("M-") and p.process not in ("PCB",) and not p.bought})
    bought = [("%s:%s" % (p.pn, p.name), p.shape, p) for p in parts
              if (p.process == "BOUGHT" and p.pn not in FILTER_PN) or p.process == "PCB"]
    faults = 0
    # ---- A
    stands = {}
    for k, s, r in printed:
        for pn in (r.get("replaces") or [r["pn"]]):
            stands.setdefault(pn, []).append(k)
    missing = [pn for pn in made if pn not in stands and not pn.startswith("M-X")]
    twice = {pn: ks for pn, ks in stands.items() if len(ks) > 1}
    L.append("A  printed parts: %d files from %d packages; r4 made parts in the lid: %d; missing: %s; stood for twice: %s"
             % (len(printed), len({r["package"] for _, _, r in printed}), len([m for m in made if not m.startswith("M-X")]), ", ".join(missing) or "none",
                "; ".join("%s by %s" % (pn, " and ".join(ks)) for pn, ks in twice.items()) or "none"))
    faults += len(missing) + len(twice)
    for k, s, r in printed:
        if not s.isValid() or len(s.Solids()) != r["qty"]:
            L.append("   FAULT: %s: %d valid solid(s) expected (its quantity), %d found" % (k, r["qty"], len(s.Solids())))
            faults += 1
    # ---- B
    L.append("B  printed against printed (overlap over 0.02 mm3):")
    nb, pairs_b, near = 0, 0, []
    for i in range(len(printed)):
        for j in range(i + 1, len(printed)):
            (ka, sa, ra), (kb, sb, rb) = printed[i], printed[j]
            if not boxes_near(sa, sb, 0.2):
                continue
            pairs_b += 1
            v = common_volume(sa, sb)
            if v > 0.02:
                why = DECLARED.get((ka, kb)) or DECLARED.get((kb, ka))
                L.append("   %-30s x %-30s %9.3f mm3  %s" % (ka, kb, v, ("declared: " + why) if why else "FAULT"))
                nb += 1
                faults += 0 if why else 1
            else:
                d = min_distance(sa, sb)
                if 0.005 < d < 0.15:
                    near.append((d, ka, kb))
    L.append("   %d pairs with touching boxes tested, %d overlap" % (pairs_b, nb))
    # ---- C
    L.append("C  printed against bought (every overlap; fasteners in their plain holes are expected):")
    pairs_c = 0
    for ka, sa, ra in printed:
        for kb, sb, pb in bought:
            if not boxes_near(sa, sb, 0.2):
                continue
            pairs_c += 1
            v = common_volume(sa, sb)
            if v > 0.02:
                fast = any(w in kb for w in FASTENER)
                share = v / max(sb.Volume(), 1e-9)
                L.append("   %-30s x %-30s %9.3f mm3 (%.0f %% of the bought part)  %s" % (ka, kb, v, 100 * share, "fastener in its hole" if fast else "FAULT"))
                faults += 0 if fast else 1
            else:
                d = min_distance(sa, sb)
                if 0.005 < d < 0.15 and not any(w in kb for w in FASTENER):
                    near.append((d, ka, kb))
    L.append("   %d pairs tested" % pairs_c)
    # ---- D
    L.append("D  near misses (0.005 to 0.15 mm apart, not touching): %d" % len(near))
    for d, ka, kb in sorted(near):
        L.append("   %-30s x %-30s %6.3f mm" % (ka, kb, d))
    L.append("RESULT: %d fault(s); %.0f s" % (faults, time.time() - t0))
    open(os.path.join(OUT, "integrate_report.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
