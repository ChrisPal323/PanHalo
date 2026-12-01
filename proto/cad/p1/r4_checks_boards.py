"""PanHalo P1, round r4 - checks of the work package "circuit boards in the model" (brief 10.20), measured on the solids.

    python3 r4_checks_boards.py            all rows (builds the boards and their neighbours puck_head, puck_fan, puck_top, harness)
    python3 r4_checks_boards.py --quick    without the neighbour overlaps

Rows: BRD-01.. placed parts drawn and unplaced parts not shown; BRD-1x board bodies (outline, thickness, position, mask colour);
BRD-H-* the height of every part against the limits of the outline notes (head board top face: 1.10 at most by the parts'
maximum heights except SW1 and L1, the stated exceptions; fan board top face 4.5 mm, fan board underside 3.4 mm on r 15.5 to
24.3 only, head board underside over the pack 0.45 mm); BRD-2x drawn bodies against the bodies of the released STEP (all six
box faces) and against the footprints' pads (turn); BRD-3x colours and the bare-gold artwork; BRD-4x validity and mass;
BRD-5x overlaps and smallest clearances with the neighbour modules, mated pairs per sub-part; BRD-60 clearance of every tall
top-face part of the head board to the head parts above it, with the part's maximum height.

Rows added after the independent check (proto/docs/r4/boards_check.md): BRD-12 (board face against the released one),
BRD-20 (six faces), BRD-22 (turn by the pads), BRD-31 / BRD-34 (gold artwork), BRD-51 (mated pairs per sub-part), BRD-60
(free height under the head; replaces the fixed 2.7 mm limit, which was the cap's top, not its underside).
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

LIMIT_TOP = {"E1": 1.10, "E2": 4.5}      # outline notes: head board "nothing over 1.1 except SW1" (L1 1.20 is a second, stated
#                                           exception: released part); neck 4.5 above the fan board. The head's real limit is
#                                           the clearance to the parts above (BRD-60), not a number.
TOP_EXCEPT = {"E1": {"SW1": 1.50, "L1": 1.20}}
HEAD_ABOVE = ("M-G02", "M-G03", "M-G06")  # r3 head cap, button cap, light arcs (the r4 head replaces them: same rows)
# r4 (full run 1 Dec, docs/r4/FULL_CHECKS_r4.md row 10): this package was finished before the r4 head was modelled. The r4 head board
# rests on the four post tops of the base M-G01 and on the M2 inserts BP-71 set flush with them, and carries the light tray M-G06,
# whose 0.4 floor sheet lies on it [HANDOVER_head 3 and 5: "BP-71 ... flush with the post tops"; brief 10.38 item 2]. The r3 button cap
# that rested on SW1 is gone: the r4 TPU button M-G03 stands 0.15 over SW1 [HANDOVER_head 4, HEAD-M05; brief 10.31 item 3].
RESTS_ON = {"E1": {"M-G01", "BP-71", "M-G06"},        # head board on the posts and their flush inserts; the tray lies on it
            "E2": {"M-T02", "BP-30", "BP-16", "BP-55"}}  # fan board on the hat and its thermal pad, its screws, the J3 wire link
CLEAR_MIN = 0.2                          # smallest clearance of a board part to the head above it, at its maximum height
LIMIT_UNDER = {"E2": 3.4}
EXPECTED = {"E1": 121, "E2": 59}         # pcb/SIMPLIFIED_BUILD.md section 2 (a)
# Pairs that touch by design (checks.py ALLOWED): plugs mated in their sockets, wire ends pushed into the push-in terminals
MATED = {("M-E02", "BP-54:fan-board-plugs"), ("M-E01", "BP-54:head-cable"), ("M-E01", "BP-55:supply-wires"), ("M-E01", "BP-52:pack-wires"),
         ("M-E02", "BP-55:supply-wires"), ("M-E02", "BP-50:motor-leads"), ("M-E02", "BP-54:head-cable")}


def _near(a, c, m=1.0):
    ba, bc = a.BoundingBox(), c.BoundingBox()
    return not (bc.xmax < ba.xmin - m or bc.xmin > ba.xmax + m or bc.ymax < ba.ymin - m or bc.ymin > ba.ymax + m or bc.zmax < ba.zmin - m or bc.zmin > ba.zmax + m)


def _dist(a, c):
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    d = BRepExtrema_DistShapeShape(a.wrapped, c.wrapped)
    d.Perform()
    return d.Value()


def _solids_overlap(pieces, shape):
    """Common volume of a list of shapes with a neighbour, solid by solid. r4 (full run 1 Dec, docs/r4/FULL_CHECKS_r4.md row 9): a
    board's shape is a nested compound (E1: 122 compounds, 530 solids), and the boolean of that whole compound against one solid of
    a neighbour returned the solid whole: E1 x M-G08 98.392 mm3 = one window segment's volume, while solid by solid (and in the other
    order, as checks.py section 1 takes it) it is 0.000; the bare board is 0.50 from the segments. So the overlaps are summed solid
    by solid."""
    v = 0.0
    qs = shape.Solids()
    for pc in pieces:
        for s in pc.Solids():
            for t in qs:
                if _near(s, t, 0.0):
                    v += s.intersect(t).Volume()
    return v


def neighbour_rows(R, parts, nb):
    """BRD-50 (overlaps), BRD-52 (contacts), BRD-51 (mated pairs per sub-part) of each board against the neighbour parts nb."""
    for b, p in parts.items():
        hits, clear, mated_rows, faults = [], [], [], []
        for q in nb:
            if q.shape is None or q.pn.startswith("KO-") or q.pn in ("M-E01", "M-E02") or not _near(p.shape, q.shape):
                continue
            key = "%s:%s" % (q.pn, q.name)
            if (p.pn, key) in MATED or (p.pn, q.pn) in MATED:
                # mated pair: overlap per sub-part (a plug may sit in its socket's cavity, a wire end in its entry hole:
                # those are empty in the drawn connectors, so any overlap left is a misplaced plug or wire)
                for sub in p.subs[1:]:
                    if not _near(sub["shape"], q.shape, 0.0):
                        continue
                    v = _solids_overlap([pc for pc, _ in sub["pieces"]], q.shape)
                    if v > 0.001:
                        mated_rows.append("%s x %s %.3f mm3" % (sub["info"]["ref"], key, v))
                continue
            # the compound boolean in both orders first (fast); any volume is then measured solid by solid (_solids_overlap)
            v1, v2 = p.shape.intersect(q.shape).Volume(), q.shape.intersect(p.shape).Volume()
            v = 0.0 if max(abs(v1), abs(v2)) <= 0.001 else _solids_overlap([pc for sub in p.subs for pc, _ in sub["pieces"]], q.shape)
            if max(abs(v1), abs(v2)) > 0.001 and abs(v) <= 0.001:
                faults.append("%s: compound boolean %.3f / %.3f mm3, solid by solid %.3f (not an overlap)" % (key, v1, v2, v))
            if abs(v) > 0.001:
                hits.append("%s %.3f mm3" % (key, v))
            else:
                clear.append((_dist(p.shape, q.shape), key))
        clear.sort()
        R.add("BRD-50-%s" % b, "%s overlaps with the neighbours (puck_head, puck_fan, puck_top, harness; mated pairs in BRD-51), solid by solid" % b,
              len(hits), "0", not hits, "; ".join(hits + faults))
        touch = sorted({k.split(":")[0] for d, k in clear if d <= 1e-4})
        wrong = [k for k in touch if k not in RESTS_ON[b]]
        R.add("BRD-52-%s" % b, "%s contacts (clearance 0.000) only with the parts it rests on or that rest on it (%s)" % (b, ", ".join(sorted(RESTS_ON[b]))),
              ", ".join(touch) or "none", "no other contact", not wrong,
              ("OPEN: %s (see BRD-60); " % ", ".join(wrong) if wrong else "") + "smallest: " + "; ".join("%s %.3f" % (k, d) for d, k in clear[:5]))
        R.add("BRD-51-%s" % b, "%s mated plugs and wire ends: overlap with the connector bodies outside their cavities / entries" % b,
              len(mated_rows), "0 (owner of the plug / wire: puck package, harness.py)", not mated_rows, "; ".join(mated_rows))


NEIGHBOUR_MODULES = ["puck_head", "puck_fan", "puck_top", "harness"]


def run(quick=False, neighbours=None):
    """neighbours: the neighbour parts already built (review/full_run_rows.py passes the assembly's parts of NEIGHBOUR_MODULES)."""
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
        _, pcb = BM.step_parts(b)
        rel = max((f for f in pcb.Faces() if f.geomType() == "PLANE" and abs(f.normalAt().z + 1.0) < 1e-6), key=lambda f: f.Area())
        mine_a = sum(f.Area() for f in body["pieces"][0][0].Faces() if f.geomType() == "PLANE" and abs(f.normalAt().z + 1.0) < 1e-6
                     and abs(f.Center().z - z0) < 1e-6)
        # the drawn underside face has the gold pockets as extra inner wires; compare its outer outline and the holes by area
        # of the face with its gold pads filled back in (the gold pieces' underside faces)
        gold_under = sum(f.Area() for x, c in body["pieces"][1:] for f in x.Faces() if f.geomType() == "PLANE" and abs(f.normalAt().z + 1.0) < 1e-6
                         and abs(f.Center().z - z0) < 1e-6)
        a_rel, a_mine = rel.Area(), mine_a + gold_under
        n_rel = len(rel.innerWires())
        R.add("BRD-12-%s" % b, "%s board underside area (gold pads filled) = the released board's (outline, holes, slots, notches kept)" % b,
              round(a_mine, 2), "%.2f mm2 +-0.05 %%; released face has %d holes" % (a_rel, n_rel), abs(a_mine - a_rel) <= 5e-4 * a_rel)
        # ---- heights: every part against its face's limit
        for i in infos[1:]:
            lim = LIMIT_TOP.get(b) if i["face"] == "top" else LIMIT_UNDER.get(b)
            lim = TOP_EXCEPT.get(b, {}).get(i["ref"], lim) if i["face"] == "top" else lim
            hm = BM.h_max(i["fp"], i["top"])
            if lim is not None:
                R.add("BRD-H-%s-%s" % (b, i["ref"]), "%s %s %s (%s face) largest height above its face (drawn %.2f)" % (b, i["ref"], i["fp"][:28], i["face"], i["top"]),
                      round(hm, 3), "<= %.2f" % lim, hm <= lim + 1e-6)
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
        worst_f, worst_h, bad, bad_h = (0.0, ""), 0.0, [], []
        cx, cy = BM.BOARDS[b]["centre"]
        for s in p.subs[1:]:
            i = s["info"]
            st = stp.get(i["ref"])
            if st is None or "envelope" in st[0] or i["step_state"] != "STEP body at its place" or i["fp"].startswith(("ESP32", "USB_C")):
                continue      # the module and the USB-C socket are placed by the outline note's box (row BRD-24)
            sx0, sy0, sz0, sx1, sy1, sz1 = st[1]
            bbs = s["shape"].BoundingBox()
            # the four side faces of the drawn part's box against the released body's box (a 90 degree turn of a nearly
            # square part moves two of them); connectors and the module are drawn to the released box or the outline note
            d4 = max(abs(bbs.xmin - (sx0 - cx)), abs(bbs.xmax - (sx1 - cx)), abs(bbs.ymin - (sy0 - cy)), abs(bbs.ymax - (sy1 - cy)))
            if d4 > worst_f[0]:
                worst_f = (d4, i["ref"])
            h_step = (sz1 - 0.99) if i["face"] == "top" else (-0.09 - sz0)
            dh = i["top"] - h_step
            if abs(dh) > abs(worst_h):
                worst_h = dh
            if d4 > 0.35:
                bad.append("%s %.2f" % (i["ref"], d4))
            if abs(dh) > 0.35:
                bad_h.append("%s dh %+.2f" % (i["ref"], dh))
        R.add("BRD-20-%s" % b, "%s drawn bodies vs released STEP bodies: largest offset of a side face of the box (4 faces)" % b, round(worst_f[0], 3),
              "<= 0.35", not bad, ("worst %s; " % worst_f[1]) + "; ".join(bad))
        R.add("BRD-21-%s" % b, "%s drawn bodies vs released STEP bodies: largest height difference (drawn - STEP; top and bottom faces)" % b, round(worst_h, 3),
              "within +-0.35", not bad_h, "; ".join(bad_h))
        # ---- turn: drawn leads on the footprints' pads (KiCad board file), and the lone lead of 3-lead parts
        import board_artwork as BA
        from math import atan2, degrees
        kfp = BA.kicad_footprints(b)
        worst_c, bad_c, bad_t = (0.0, ""), [], []
        for s in p.subs[1:]:
            i = s["info"]
            if i.get("pad_cost") is None:
                continue
            pads_ = [(x, y) for _, x, y, _ in kfp[i["ref"]]["pads"]]
            leads_ = [(c.x, c.y) for c in (x.Center() for x, col in s["pieces"] if col == BM.TIN)]
            if pads_ and leads_:
                miss_ = sum(min(hypot(lx - px, ly - py) for px, py in pads_) for lx, ly in leads_) / len(leads_)
                if miss_ > worst_c[0]:
                    worst_c = (miss_, i["ref"])
            if i["fp"] in ("SOT-23", "SOT-323_SC-70"):
                pads = {n: (x, y) for n, x, y, _ in kfp[i["ref"]]["pads"]}
                m12 = ((pads["1"][0] + pads["2"][0]) / 2, (pads["1"][1] + pads["2"][1]) / 2)
                true_dir = degrees(atan2(pads["3"][1] - m12[1], pads["3"][0] - m12[0]))
                leads = [x.Center() for x, c in s["pieces"] if c == BM.TIN]
                lone = max(leads, key=lambda L: min((L.x - M.x) ** 2 + (L.y - M.y) ** 2 for M in leads if M is not L))
                pair = [L for L in leads if L is not lone]
                drawn = degrees(atan2(lone.y - (pair[0].y + pair[1].y) / 2, lone.x - (pair[0].x + pair[1].x) / 2))
                err = abs((drawn - true_dir + 180) % 360 - 180)
                if err > 1.0:
                    bad_t.append("%s %.0f" % (i["ref"], err))
        n3 = sum(1 for s in p.subs[1:] if s["info"]["fp"] in ("SOT-23", "SOT-323_SC-70"))
        R.add("BRD-22-%s" % b, "%s turn: drawn leads / terminations land on the footprint's pads (KiCad board file): worst part's mean miss" % b,
              round(worst_c[0], 3), "<= 0.50 mm", worst_c[0] <= 0.50, "worst %s" % worst_c[1])
        if b == "E1":
            j4 = [s for s in p.subs if s["info"]["ref"] == "J4"][0]["shape"].BoundingBox()
            dj = max(abs(j4.xmin + 4.47), abs(j4.xmax - 4.47), abs(j4.ymin - 30.60), abs(j4.ymax - 37.95))
            R.add("BRD-24-E1", "E1 J4 USB-C: drawn box against the outline note's shell box (x -4.47..4.47, y 30.60..37.95)", round(dj, 3), "<= 0.01",
                  dj <= 0.01, "x %.2f..%.2f y %.2f..%.2f" % (j4.xmin, j4.xmax, j4.ymin, j4.ymax))
        R.add("BRD-23-%s" % b, "%s turn: the lone lead of each 3-lead part (%d) points at pad 3 (error in degrees)" % (b, n3), len(bad_t), "0 wrong", not bad_t, "; ".join(bad_t))
        # ---- colours
        mask = body["colour"]
        want_mask = BM.MASK_WHITE if b == "E1" else BM.MASK_GREEN
        R.add("BRD-30-%s" % b, "%s solder mask colour (brief 10.31 item 7: head white; 10.20: fan green)" % b, "%.2f %.2f %.2f" % mask[:3], "%.2f %.2f %.2f" % want_mask[:3], mask == want_mask)
        golds = [x for x, c in body["pieces"] if c == BM.GOLD]
        art = BA.load_artwork(b)
        from cadquery import Vector as Vv
        board_solid = body["pieces"][0][0]
        n_poly, n_gold, n_hole, lost = 0, 0, 0, []
        for key, zc in (("gold_top", z1 - BM.GOLD_DEPTH / 2), ("gold_bot", z0 + BM.GOLD_DEPTH / 2)):
            for pg in art["layers"][key]:
                n_poly += 1
                pts = pg["outer"]
                c = Vv(sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts), zc)
                cands = [g for g in golds if g.BoundingBox().xmin - 0.01 <= c.x <= g.BoundingBox().xmax + 0.01 and g.BoundingBox().ymin - 0.01 <= c.y <= g.BoundingBox().ymax + 0.01
                         and g.BoundingBox().zmin <= zc <= g.BoundingBox().zmax]
                if any(g.isInside(c, 1e-4) for g in cands):
                    n_gold += 1
                elif not board_solid.isInside(c, 1e-4):
                    n_hole += 1          # a ring-shaped opening round a hole: its centre is the hole
                else:
                    lost.append("%s (%.2f, %.2f)" % (key, c.x, c.y))
        R.add("BRD-31-%s" % b, "%s bare gold (gerber mask openings not under a placed part, %d): centre on gold, or a ring round a hole" % (b, n_poly),
              "%d gold, %d hole rings" % (n_gold, n_hole), "0 lost", not lost and n_poly > 20, "; ".join(lost[:6]))
        st_ = art["stats"]
        miss = sum(st_[f]["kicad_pads"] - st_[f]["pads_on_an_opening"] for f in ("top", "bot"))
        R.add("BRD-34-%s" % b, "%s artwork frame: KiCad pads (CAD frame) that fall on no mask opening of the gerbers" % b, miss,
              "0 of %d" % sum(st_[f]["kicad_pads"] for f in ("top", "bot")), miss == 0, "white print not drawn: see HANDOVER_boards.md (file size)")
        if b == "E1":
            bad, n_white = [], 0
            for s in p.subs[1:]:
                i = s["info"]
                if i["fp"].startswith("LED"):
                    lens = s["pieces"][-1][1]
                    n_white += lens == BM.LENS["WHITE"]
                    if lens != BM.LENS[i["value"]]:
                        bad.append(i["ref"])
            R.add("BRD-32-E1", "E1 LED lens colours follow the r4 parts list (all 18 white, brief 10.35 item 2): wrong / white", "%d / %d" % (len(bad), n_white),
                  "0 / 18", not bad and n_white == 18)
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
    # ---- overlaps and clearances with the neighbours (as built now: r3 head, drum and harness until their r4 packages land)
    if not quick:
        if neighbours is None:
            from review.r4_tools import build
            nb, _ = build(NEIGHBOUR_MODULES)
        else:
            nb = neighbours
        dist, near = _dist, _near
        neighbour_rows(R, parts, nb)
        # ---- free height under the head: every top-face part of the head board 0.9 tall or more, and the LEDs, at its maximum
        # height, to the head parts above it (boards_check finding 2: L1 touches the r3 cap)
        p = parts["E1"]
        above = [q for q in nb if q.pn in HEAD_ABOVE and q.shape is not None]
        for sub in p.subs[1:]:
            i = sub["info"]
            if i["face"] != "top" or not (i["top"] >= 0.89 or i["fp"].startswith("LED")):
                continue
            extra = BM.h_max(i["fp"], i["top"]) - i["top"]
            ds = sorted((dist(sub["shape"], q.shape), q.pn) for q in above if near(sub["shape"], q.shape, 3.0)
                        and not (i["ref"] == "SW1" and q.pn == "M-G03"))      # the button cap rests on SW1 by design
            if not ds:
                continue
            d, who = ds[0]
            worst = d - extra
            R.add("BRD-60-%s" % i["ref"], "E1 %s %s (drawn %.2f, max %.2f) clearance to the head part above (%s), at its max height" % (
                i["ref"], i["fp"][:22], i["top"], i["top"] + extra, who), round(worst, 3), ">= %.2f" % CLEAR_MIN, worst >= CLEAR_MIN - 1e-6,
                "OPEN: head package (r3 cap) must clear it" if worst < CLEAR_MIN - 1e-6 else "")
    return R


if __name__ == "__main__":
    sys.exit(run(quick="--quick" in sys.argv).report())
