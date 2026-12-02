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
DECLARED = {                                             # (printed key, printed key) -> why they overlap; from the hand-overs
    ("M-G01:head-base", "M-G09:latch-bolt"): "the spring tongue's preload on the bolt (HANDOVER_head)",
    ("M-G08:window-segment", "M-G02:head-cap"): "crush ribs of the three segments in their slots (HANDOVER_head)",
    ("M-G07:usb-plug", "M-G02:head-cap"): "the plug's three crush ribs in the opening (HANDOVER_head)",
    ("M-G03b:button-keeper", "M-G02:head-cap"): "the keeper's crush ribs in the cap (HANDOVER_head)",
    ("M-F05:screw-caps", "M-FW01:lower-drum"): "crush ribs of the four caps in their pockets (HANDOVER_drum)",
    ("M-F04:plunger-plugs", "M-FW01:lower-drum"): "crush ribs of the three plugs in the plunger holes (HANDOVER_drum)",
    ("M-F02:pilot-sleeve", "M-FW01:lower-drum"): "the sleeve's four crush ribs in the drum's bore (HANDOVER_drum)",
}
DECLARED.update({
    ("M-T02:hat", "M-T01:drum-top"): "the hat's three crush ribs in the drum top's seat (HANDOVER_top)",
    ("M-FW02b:fan-shroud", "M-FW02:fan-wheel"): "three crush ribs in each of the eleven tenon slots (ruling 53, HANDOVER_top)",
    ("M-C11:top-grid", "M-C10:filter-frame"): "one crush rib on each of the grid's three tabs (ruling 61, HANDOVER_cart)",
})
DECLARED_MAX = 3.0                                       # mm3: a declared crush overlap larger than this is a fault all the same
DECLARED_BOUGHT = {}                                     # (printed key, bought key) -> (why, largest overlap in mm3); none since ruling 69 (the wheel's cup is a plain bore)
LEFT_OUT = {                                             # bought parts of r4 that the printed lid does not use
    "BP-59:clamp-screws": "the printed wheel is one piece with its hub cup and clamp ring: no clamp screws (HANDOVER_top)",
}
MOVED = {"BP-50(lid):lock-screw": 42.1}                  # bought parts that sit elsewhere in the printed lid: key -> radius of its axis (the printed nut's lock hole is at r 42.1, r4's at r 42.9: HANDOVER_hubnut, A-fit-3)
PIECES = {"M-FW02": {"M-FW02:fan-wheel", "M-FW02b:fan-shroud"}}   # one r4 part printed as pieces that are joined (ruling 53)
FASTENER_SHARE_MAX = 0.40                                # a screw, insert or plunger with more of its volume than this inside plastic has no hole there
NOT_IN_THE_LID = ("test-slice", "for-320-bed", "fit-test", "practice-block", "hub-spanner", "nut-key")   # proof pieces, alternatives and tools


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
            if any(w in r["name"] for w in NOT_IN_THE_LID) or r["pn"].startswith("M-X"):
                continue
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
              if ((p.process == "BOUGHT" and p.pn not in FILTER_PN) or p.process == "PCB") and ("%s:%s" % (p.pn, p.name)) not in LEFT_OUT]
    for i, (k, sh, p) in enumerate(bought):
        if k in MOVED:
            c = sh.Center()
            r0 = (c.x ** 2 + c.y ** 2) ** 0.5
            f = (MOVED[k] - r0) / r0
            bought[i] = (k, sh.translate(cq.Vector(c.x * f, c.y * f, 0.0)), p)
            L.append("   moved for the printed lid: %s from r %.2f to r %.2f" % (k, r0, MOVED[k]))
    for k, why in sorted(LEFT_OUT.items()):
        L.append("   left out of the printed lid: %s (%s)" % (k, why))
    faults = 0
    only = None                                           # --only M-FW02,M-C11: only the pairs that one of these part numbers is in (after a follow-up on a few parts)
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
        L.append("   ONLY the pairs with: " + ", ".join(sorted(only)) + " (a partial run after a follow-up; the full run is integrate_report.txt)")
    def wanted(*keys):
        return only is None or any(k.split(":")[0] in only for k in keys)
    # ---- A
    stands = {}
    for k, s, r in printed:
        for pn in (r.get("replaces") or [r["pn"]]):
            stands.setdefault(pn, []).append(k)
    missing = [pn for pn in made if pn not in stands and not pn.startswith("M-X")]
    standin = []
    if "--standin" in sys.argv and missing:               # packages not delivered yet: their r4 parts stand in, so that neighbours can be checked early
        for p in parts:
            if p.pn in missing and not p.bought:
                standin.append(("%s:%s (r4 stand-in)" % (p.pn, p.name), p.shape, dict(pn=p.pn, name=p.name, qty=len(p.shape.Solids()), package="r4", replaces=[p.pn])))
        printed = printed + standin
        L.append("   r4 stand-ins for parts not printed yet: " + ", ".join(sorted({k.split(":")[0] for k, _, _ in standin})))
        missing = []
    twice = {pn: ks for pn, ks in stands.items() if len(ks) > 1 and pn.startswith("M-") and set(ks) != PIECES.get(pn)}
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
            if not wanted(ka, kb) or not boxes_near(sa, sb, 0.2):
                continue
            pairs_b += 1
            v = common_volume(sa, sb)
            if v > 0.02:
                if ra["package"] == "r4" and rb["package"] == "r4":
                    continue                          # two r4 stand-ins against each other: not this round's matter
                why = DECLARED.get((ka, kb)) or DECLARED.get((kb, ka))
                if why and v > DECLARED_MAX and "preload" not in why:
                    why = None
                L.append("   %-36s x %-36s %9.3f mm3  %s" % (ka, kb, v, ("declared: " + why) if why else "FAULT"))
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
            if ra["package"] == "r4" or not wanted(ka) or not boxes_near(sa, sb, 0.2):
                continue
            pairs_c += 1
            v = common_volume(sa, sb)
            if v > 0.02:
                fast = any(w in kb for w in FASTENER)
                share = v / max(sb.Volume(), 1e-9)
                dec = DECLARED_BOUGHT.get((ka, kb))
                if dec and v <= dec[1]:
                    verdict = "declared: " + dec[0]
                elif fast and share <= FASTENER_SHARE_MAX:
                    verdict = "fastener in its hole"
                elif fast:
                    verdict = "FAULT (a fastener with no hole: more than %.0f %% of it is inside plastic)" % (100 * FASTENER_SHARE_MAX)
                else:
                    verdict = "FAULT"
                L.append("   %-30s x %-30s %9.3f mm3 (%.0f %% of the bought part)  %s" % (ka, kb, v, 100 * share, verdict))
                faults += 1 if verdict.startswith("FAULT") else 0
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
    open(os.path.join(OUT, "integrate_report.txt" if only is None else "integrate_report_only.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
