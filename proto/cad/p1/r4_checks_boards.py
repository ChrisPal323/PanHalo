"""PanHalo P1, round r4 - checks of the work package "circuit boards in the model" (brief 10.20), measured on the solids.

    python3 r4_checks_boards.py            all rows (builds the boards and their neighbours puck_head, puck_fan, puck_top, harness)
    python3 r4_checks_boards.py --quick    without the neighbour overlaps

Rows: BRD-01.. placed parts drawn and unplaced parts not shown; BRD-1x board bodies (outline, thickness, position, mask colour);
BRD-H-* the height of every part against the limits of the outline notes (head board top face 2.7 mm, fan board top face
4.5 mm, fan board underside 3.4 mm on r 15.5 to 24.3 only, head board underside over the pack 0.45 mm); BRD-2x drawn bodies
against the bodies of the released STEP (position and height); BRD-3x colours; BRD-4x validity and mass; BRD-5x overlaps with
the neighbour modules.
"""
import os
import sys
from math import hypot

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import board_models as BM  # noqa: E402
import boards  # noqa: E402
from params import P  # noqa: E402
from review.r4_tools import Rows  # noqa: E402

LIMIT_TOP = {"E1": 2.7, "E2": 4.5}       # outline notes / brief: head 2.7 above the board, neck 4.5 above the fan board
LIMIT_UNDER = {"E2": 3.4}
EXPECTED = {"E1": 121, "E2": 59}         # pcb/SIMPLIFIED_BUILD.md section 2 (a)
# Pairs that touch by design (checks.py ALLOWED): plugs mated in their sockets, wire ends pushed into the push-in terminals
MATED = {("M-E02", "BP-54:fan-board-plugs"), ("M-E01", "BP-54:head-cable"), ("M-E01", "BP-55:supply-wires"), ("M-E01", "BP-52:pack-wires"),
         ("M-E02", "BP-55:supply-wires"), ("M-E02", "BP-50:motor-leads"), ("M-E02", "BP-54:head-cable")}


def run(quick=False):
    R = Rows("boards")
    parts = {"E1": boards.head_board(), "E2": boards.fan_board()}
    for b, p in parts.items():
        cpl, bom = BM.read_csv(b)
        stp, _ = BM.step_parts(b)
        infos = [s["info"] for s in p.subs]
        refs = [i["ref"] for i in infos if i["ref"] != "board"]
        z0, z1 = P["hb" if b == "E1" else "fb"]["z"]
        R.add("BRD-01-%s" % b, "%s placed parts drawn (one named sub-shape each) = parts in the placement file" % b, len(refs),
              "%d (SIMPLIFIED_BUILD 2a)" % EXPECTED[b], len(refs) == len(cpl) == EXPECTED[b] and len(set(refs)) == len(refs))
        shown_unplaced = sorted(set(refs) - set(cpl))
        step_only = sorted(set(stp) - set(cpl))
        R.add("BRD-02-%s" % b, "%s parts NOT placed in the simplified build shown (released STEP has %d of them)" % (b, len(step_only)),
              len(shown_unplaced), "0", not shown_unplaced, "not shown: " + " ".join(step_only))
        missing_body = [r for r in cpl if r not in refs]
        R.add("BRD-03-%s" % b, "%s placed parts without a body" % b, len(missing_body), "0", not missing_body)
        # ---- board body
        body = p.subs[0]
        bb = body["shape"].BoundingBox()
        d = P["hb" if b == "E1" else "fb"]["d"]
        R.add("BRD-10-%s" % b, "%s board body: z range (underside, top)" % b, "%.3f..%.3f" % (bb.zmin, bb.zmax), "%.1f..%.1f +-0.01" % (z0, z1),
              abs(bb.zmin - z0) < 0.011 and abs(bb.zmax - z1) < 0.011)
        R.add("BRD-11-%s" % b, "%s board body: outline box x and y (outline note dia %.1f)" % (b, d), "%.2f x %.2f" % (bb.xlen, bb.ylen), "<= %.2f, >= %.2f" % (d + 0.02, d - 0.4),
              d - 0.4 <= bb.xlen <= d + 0.02 and d - 0.02 <= bb.ylen <= d + 0.02 and abs(bb.center.y) < 0.02)
        hole_ok = len(body["pieces"][0][0].Faces()) > 3
        R.add("BRD-12-%s" % b, "%s board body: holes, slots and notches kept (faces of the released outline)" % b, len(body["pieces"][0][0].Faces()), "> 3", hole_ok)
        # ---- heights: every part against its face's limit
        for i in infos[1:]:
            lim = LIMIT_TOP.get(b) if i["face"] == "top" else LIMIT_UNDER.get(b)
            if lim is not None:
                R.add("BRD-H-%s-%s" % (b, i["ref"]), "%s %s %s (%s face) height above its face" % (b, i["ref"], i["fp"][:28], i["face"]), round(i["top"], 3), "<= %.2f" % lim, i["top"] <= lim + 1e-6)
        if b == "E2":
            r0, r1 = P["fb"]["under_r"]
            bad = []
            for s in p.subs[1:]:
                if s["info"]["face"] != "bottom":
                    continue
                bbs = s["shape"].BoundingBox()
                corners = [(x, y) for x in (bbs.xmin, bbs.xmax) for y in (bbs.ymin, bbs.ymax)]
                rmin = min(hypot(x, y) for x, y in corners)
                rmax = max(hypot(x, y) for x, y in corners)
                if rmin < r0 - 0.3 or rmax > r1 + 0.3:
                    bad.append("%s r %.1f..%.1f" % (s["info"]["ref"], rmin, rmax))
            R.add("BRD-H-E2-ring", "E2 underside parts lie on the ring r %.1f to %.1f (outline note; corner radii of each body box)" % (r0, r1), len(bad), "0 outside (+-0.3)", not bad, "; ".join(bad))
        if b == "E1":
            yfree = P["hb"]["pack_free_y"]
            over = [(i["ref"], i["top"]) for i in infos[1:] if i["face"] == "bottom" and abs(i["xy"][1]) < yfree]
            worst = max((t for _, t in over), default=0.0)
            R.add("BRD-H-E1-pack", "E1 underside parts over the pack (|y| < %.1f): tallest" % yfree, round(worst, 3), "<= 0.45 (outline note: RT2, TH1 0.4)",
                  worst <= 0.45, " ".join("%s %.2f" % o for o in over))
        # ---- drawn bodies against the released STEP's bodies (position and height)
        worst_xy, worst_h, bad = 0.0, 0.0, []
        for s in p.subs[1:]:
            i = s["info"]
            st = stp.get(i["ref"])
            if st is None:
                continue
            sx0, sy0, sz0, sx1, sy1, sz1 = st[1]
            cx, cy = BM.BOARDS[b]["centre"]
            bbs = s["shape"].BoundingBox()
            dxy = hypot((bbs.xmin + bbs.xmax) / 2 - ((sx0 + sx1) / 2 - cx), (bbs.ymin + bbs.ymax) / 2 - ((sy0 + sy1) / 2 - cy))
            h_step = (sz1 - 0.99) if i["face"] == "top" else (-0.09 - sz0)
            dh = i["top"] - h_step
            if i["fp"].startswith("LED"):
                h_step = sz1 - 0.99
            worst_xy = max(worst_xy, dxy)
            if abs(dh) > abs(worst_h):
                worst_h = dh
            if dxy > 0.5 or abs(dh) > 0.35:
                bad.append("%s dxy %.2f dh %+.2f" % (i["ref"], dxy, dh))
        R.add("BRD-20-%s" % b, "%s drawn bodies vs released STEP bodies: largest centre offset in plan" % b, round(worst_xy, 3), "<= 0.5", worst_xy <= 0.5)
        R.add("BRD-21-%s" % b, "%s drawn bodies vs released STEP bodies: largest height difference (drawn - STEP)" % b, round(worst_h, 3), "within +-0.35",
              not bad, "; ".join(bad))
        # ---- colours
        mask = body["colour"]
        want_mask = BM.MASK_BLACK if b == "E1" else BM.MASK_GREEN
        R.add("BRD-30-%s" % b, "%s solder mask colour (brief 10.20: head black, fan green)" % b, "%.2f %.2f %.2f" % mask[:3], "%.2f %.2f %.2f" % want_mask[:3], mask == want_mask)
        golds = [c for _, c in body["pieces"] if c == BM.GOLD]
        R.add("BRD-31-%s" % b, "%s gold (ENIG) pads drawn where visible (fan: bare ring + 6 hole pads; head: none visible)" % b, len(golds),
              "7" if b == "E2" else "0", len(golds) == (7 if b == "E2" else 0))
        if b == "E1":
            bad = []
            for s in p.subs[1:]:
                i = s["info"]
                if i["fp"].startswith("LED"):
                    lens = s["pieces"][-1][1]
                    if lens != BM.LENS[i["value"]]:
                        bad.append(i["ref"])
            R.add("BRD-32-E1", "E1 LED lens colours follow the parts list (12 white, 3 amber, 3 red)", len(bad), "0 wrong", not bad)
        grey = [s["name"] for s in p.subs if s["colour"][:3] == (0.5, 0.5, 0.5)]
        R.add("BRD-33-%s" % b, "%s parts left in a default grey" % b, len(grey), "0", not grey)
        # ---- validity, mass, shape
        sols = [x for s in p.subs for x, _ in s["pieces"]]
        nbad = sum(1 for x in sols if not x.isValid())
        R.add("BRD-40-%s" % b, "%s every solid valid (%d solids)" % (b, len(sols)), nbad, "0 invalid", nbad == 0)
        R.add("BRD-41-%s" % b, "%s mass kept (fixed, board with parts)" % b, p.mass(), "%.1f g" % (14.0 if b == "E1" else 11.1), abs(p.mass() - (14.0 if b == "E1" else 11.1)) < 1e-9)
        bbp = p.shape.BoundingBox()
        R.add("BRD-42-%s" % b, "%s whole board z range (r3: head 45.31..53.40 with the unplaced J1; fan 29.00..36.10)" % b, "%.2f..%.2f" % (bbp.zmin, bbp.zmax),
              "inside r3 +-0.1", (bbp.zmin >= (45.31 if b == "E1" else 28.99) - 0.1) and bbp.zmax <= (53.41 if b == "E1" else 36.11) + 0.1)
    # ---- overlaps with the neighbours
    if not quick:
        from review.r4_tools import build
        nb, _ = build(["puck_head", "puck_fan", "puck_top", "harness"])
        for b, p in parts.items():
            hits = []
            for q in nb:
                if q.shape is None or q.pn.startswith("KO-") or q.pn in ("M-E01", "M-E02"):
                    continue
                key = "%s:%s" % (q.pn, q.name)
                if (p.pn, key) in MATED or (p.pn, q.pn) in MATED:
                    continue
                bq = q.shape.BoundingBox()
                bp = p.shape.BoundingBox()
                if bq.xmax < bp.xmin or bq.xmin > bp.xmax or bq.ymax < bp.ymin or bq.ymin > bp.ymax or bq.zmax < bp.zmin or bq.zmin > bp.zmax:
                    continue
                try:
                    v = p.shape.intersect(q.shape).Volume()
                except Exception as e:  # noqa
                    v = -1.0
                if abs(v) > 0.001:
                    hits.append("%s %.3f mm3" % (key, v))
            R.add("BRD-50-%s" % b, "%s overlaps with the neighbours (puck_head, puck_fan, puck_top, harness; mated plugs and wire ends excluded)" % b,
                  len(hits), "0", not hits, "; ".join(hits))
    return R


if __name__ == "__main__":
    sys.exit(run(quick="--quick" in sys.argv).report())
