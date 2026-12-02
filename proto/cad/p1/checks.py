"""PanHalo P1 (revision 2 design) - the CAD checks (brief 4.3; architecture 8.2; lid definition 4, 6, 10).

    python3 checks.py              every check; writes out/checks_p1.txt and out/checks_p1.json
    python3 checks.py --quick      no interference and no sweeps; the r4 packages' rows in their quick form
    python3 checks.py --no-packages  without the r4 packages' own rows (sections 11)

Release r4 (integration, 1 Dec 2026): rows that round r4 changes on purpose are updated or removed, each with a comment naming the
ruling; section 10 checks the fastener sources and lists every fastener set with its McMaster number; section 11 holds the rows of
every package's r4_checks_<package>.run() (cart, rim, joint, head, boards).

What is checked (each table below is where the two engineers ADD rows for their parts):
  1. interference between every pair of parts (common volume over 0.02 mm3 fails); ALLOWED lists the overlaps by design
  2. assembly and removal sweeps of every sub-assembly (SWEEPS), with a control that each bayonet holds
  3. tool access: a straight path for the key of every screw (KEYS)
  4. clearances that the fits and INTERFACES.md ask for (CLEARANCES)
  5. process rules of R1 section 6 per part: declared sizes (Part.rules), thinnest wall of each revolved profile, hole
     sizes, the machine's envelope
  6. flow areas against CAD V4 (cad/out_v4/checks.txt) and against the two definitions
  7. heights: seat plane to the head top against 133.0 and 128 (model when the head exists, params otherwise), worst case
  8. the joint of brief 10.8 item 2 and the board interfaces (INTERFACES.md part B)
  9. mass, part by part against the definitions (15 % rule of arch 8.2) and in all
A row is ok, FAIL, or OPEN (a known item assigned to someone, listed in INTERFACES.md; it does not fail the run).
A row whose parts are not modelled yet is PENDING.
"""
import json
import math
import os
import sys
import time
from math import cos, pi, radians, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from cadquery import Vector as V  # noqa: E402

import assembly  # noqa: E402
import params  # noqa: E402
from fits import FIT, PROCESS  # noqa: E402
from lib import bb_overlap, common_volume, compound, cylinder, min_distance, rot  # noqa: E402
from params import P, glass_top  # noqa: E402

VOL_TOL = P["vol_tol"]

# overlaps by design: frozenset of two keys "pn:name" -> reason
ALLOWED = {
    # ---- puck (puck engineer, 28 November)
    frozenset(("M-T01:drum-top", "M-T02:hat")): "three crush ribs 0.4 proud in the skin opening grip the hat flange (class R, 0.1 squeeze) [arch 3.4]",
    frozenset(("M-FW03:hub-cup", "M-FW02:wheel")): "three crush ribs of the wheel's bore on the cup's spigot (class R) [FIT-16]",
    frozenset(("M-FW05:clamp-ring", "M-FW02:wheel")): "the clamp ring squeezes the nylon hub ring 0.05 by design; its pins bear on the cup flange [FIT-26; P-7]",
    frozenset(("BP-50:motor", "BP-59:cup-screws")): "the bell-face screws thread into the motor's bell (engagement)",
    frozenset(("M-FW03:hub-cup", "BP-59:clamp-screws")): "the clamp screws thread into the cup flange (tapped holes modelled at tap-drill size)",
    frozenset(("M-T02:hat", "BP-16:fan-board-screws")): "the fan-board screws thread into the hat posts (tapped holes modelled at tap-drill size)",
    # r4 (integration): the r3 pairs column-screws / column-nuts, collar-screws / collar-nuts, cap-screws / post-nuts and head-cap /
    # light-arcs are gone with their parts (brief 10.18 item 3: inserts, no nuts; 10.19 item 1: no cap screws; 10.31 item 8: tray and
    # window segments replace the arcs). The r4 pairs are at the end of this table.
    frozenset(("M-E02:fan-board", "BP-54:fan-board-plugs")): "mated plugs against their headers (the released STEP's headers reach a little beyond the mouth line)",
    frozenset(("BP-50:motor-leads", "M-E02:fan-board")): "the motor leads pass the fan board's slot (envelopes touch at the slot edge)",
    frozenset(("BP-50:motor", "BP-59:motor-screws")): "the M2 screws thread into the motor's base (engagement)",
    frozenset(("BP-54:head-cable", "BP-54:fan-board-plugs")): "the same cable: its wires continue from the J4 plug's drawn tail [harness]",
    frozenset(("BP-54:head-cable", "M-E01:head-board")): "the cable's J5 plug mated in the head board's vertical socket (its contacts enter the socket) [harness]",
    frozenset(("BP-55:supply-wires", "M-E01:head-board")): "the stripped wire ends pushed into the push-in terminal J3 (by design) [harness]",
    frozenset(("BP-52:pack-wires", "M-E01:head-board")): "the stripped wire ends pushed into the push-in terminal J2 (by design) [harness]",
    frozenset(("BP-55:supply-wires", "M-E02:fan-board")): "the stripped wire ends pushed into the push-in terminal E2-J2 (by design) [harness]",
    # r4: the rim screws no longer touch the seat ring (RIM-11: 0.000 mm3); they thread into the top ring's bosses [brief 10.30; HANDOVER_rim 7]
    frozenset(("BP-17:rim-screws", "M-D05:top-ring")): "the 12 M3 screws thread into the top ring's blind bosses (tapped holes modelled at tap-drill size) [R4_rim 3.2; brief 10.30]",
    frozenset(("BP-50(lid):lock-screw", "M-H02:clamp-nut")): "the lock screw threads into its lump (tapped hole modelled at tap-drill size) [lid]",
    # ---- release r4 (integration, 1 Dec 2026): designed contacts of the round's packages, each with its reason and source
    frozenset(("BP-16:column-screws", "BP-70:column-inserts")): "column screw in its heat-set insert (thread not drawn) [brief 10.28; HANDOVER_joint 5]",
    frozenset(("BP-70:column-inserts", "M-T01:drum-top")): "heat-set insert melted into its hole (knurl OD 4.7 in a 4.0 hole) [brief 10.23 item 1]",
    frozenset(("BP-70:collar-inserts", "M-T01:drum-top")): "heat-set insert melted into its hole (knurl OD 4.7 in a 4.0 hole) [brief 10.23 item 1, 10.31 item 6]",
    frozenset(("BP-16:collar-screws", "BP-70:collar-inserts")): "the head's collar screw in its insert (thread not drawn) [HANDOVER_joint 5; HANDOVER_head 5]",
    frozenset(("BP-72:ball-plungers", "M-H01:hub")): "plunger ball on the hub's detent flank (touch, preload) [brief 10.28; HANDOVER_joint 5]",
    frozenset(("BP-72:ball-plungers", "M-FW01:lower-drum")): "plungers threaded straight into the nylon (thread not drawn) [brief 10.28 item 3]",
    frozenset(("M-S01:column-sleeve", "M-FW01:lower-drum")): "crush ribs (class R) grip the sleeve barrels, 0.175-0.20 per side nominal [brief 10.37 item 1; HANDOVER_joint 9.3]",
    frozenset(("M-F04:plunger-plugs", "M-FW01:lower-drum")): "plug pin's crush ribs pressed into the plunger hole's threaded top [brief 10.37 item 4; HANDOVER_joint 9.3]",
    frozenset(("M-F05:screw-caps", "M-FW01:lower-drum")): "black cap's three crush ribs in the dia 7.0 column pocket's mouth [brief 10.42 item 2; LEAD_NOTES_release late changes]",
    frozenset(("BP-71:post-inserts", "M-G01:head-base")): "M2 heat-set insert melted into the post (knurl in a 3.3 hole) [brief 10.23 item 1; HANDOVER_head 5]",
    frozenset(("BP-59:tray-screws", "BP-71:post-inserts")): "tray screw in its M2 insert (thread not drawn) [HANDOVER_head 5]",
    frozenset(("M-G01:head-base", "M-G09:latch-bolt")): "the spring tongue's 0.4 mm preload on the bolt (r4_checks_head HEAD-OV1: 10-18 mm3 by design) [brief 10.40 item 7]",
    frozenset(("M-G01:head-base", "M-G02:head-cap")): "the base's four crush lands 0.15 into the cap's pads: they centre the locked cap (r4_checks_head HEAD-F9, about 3.4 mm3) [brief 10.44 item 2, 10.46]",
    frozenset(("M-G02:head-cap", "M-G08:window-segments")): "segment crush ribs 0.07 into the slot ends (r4_checks_head HEAD-OV1: 0.05-0.40 mm3) [brief 10.38 item 4]",
    frozenset(("M-G02:head-cap", "M-G03:button")): "the TPU button's cone pressed in its seat (r4_checks_head HEAD-OV1: 0-0.01 mm3) [brief 10.40 item 2]",
    frozenset(("BP-54:head-cable", "M-E02:fan-board")): "the six-wire cable's J4 plug mated in the fan board's header [r4_checks_boards MATED; brief 10.26 item 5]",
}

# V4 flow areas (cad/out_v4/checks.txt), cm2
V4 = {"shadow gap": 18.93, "inlet path under the skirt": 17.90, "under-deck channel r 42": 17.15, "hub annulus": 13.17,
      "slot inlet r 42": 17.15, "slot at the posts r 58": 21.98, "slot upstream of the lip r 74": 19.08, "air-wash nozzle": 9.25,
      "cone open area": 12.67, "mesh face": 25.98, "dirty plenum over the dish": 30.01, "dirty plenum over the flange": 14.61,
      "clean plenum entry": 15.03, "clean plenum under the flared mouth": 15.52, "carbon face": 34.21, "wheel eye": 13.19,
      "seam entry": 13.04, "seam at r 58.5": 13.43, "seam exit": 14.36}


class Report:
    def __init__(self):
        self.rows = []

    def add(self, cat, name, value, unit="", req="", ok=True, tracked=False, pending=False):
        self.rows.append(dict(cat=cat, name=name, value=value, unit=unit, requirement=req, ok=bool(ok), tracked=bool(tracked), pending=bool(pending)))
        return ok

    def text(self):
        L = ["CHECKS  PanHalo P1 release r4  %s" % time.strftime("%Y-%m-%d %H:%M"),
             "%-100s %22s %-6s %-7s %s" % ("check", "value", "unit", "result", "requirement"), "-" * 170]
        cat = None
        for r in self.rows:
            if r["cat"] != cat:
                cat = r["cat"]
                L.append("[%s]" % cat)
            v = r["value"]
            vs = ("%.3f" % v) if isinstance(v, float) else str(v)
            flag = "PENDING" if r["pending"] else ("ok" if r["ok"] else ("OPEN" if r["tracked"] else "FAIL"))
            L.append("%-100s %22s %-6s %-7s %s" % (r["name"][:100], vs[:22], r["unit"], flag, r["requirement"]))
        n = lambda f: sum(1 for r in self.rows if f(r))  # noqa: E731
        L.append("-" * 170)
        L.append("%d checks: %d ok, %d FAILED, %d open (tracked), %d pending (parts not modelled yet)" % (
            len(self.rows), n(lambda r: r["ok"] and not r["pending"]), n(lambda r: not r["ok"] and not r["tracked"] and not r["pending"]),
            n(lambda r: not r["ok"] and r["tracked"] and not r["pending"]), n(lambda r: r["pending"])))
        return "\n".join(L)

    def failed(self):
        return [r for r in self.rows if not r["ok"] and not r["tracked"] and not r["pending"]]


def shapes_of(parts, refs, env=True):
    """Shapes of the refs; a ref "not:<ref>" leaves those parts out (a part of a sub-assembly that is not there at that step)."""
    drop = {assembly.key(p) for r in refs if r.startswith("not:") for p in assembly.find(parts, r[4:])}
    out = []
    for ref in refs:
        if ref.startswith("not:"):
            continue
        for p in assembly.find(parts, ref):
            if assembly.key(p) not in drop:
                out.append(p.test_shape() if env else p.shape)
    return out


# ============================================================================================ 1. interference
def interference(parts, rep):
    t0 = time.time()
    items = [(assembly.key(p), p.test_shape()) for p in parts if p.group != "context"]
    bbs = [s.BoundingBox() for _, s in items]
    bad, tested = [], 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if not bb_overlap(bbs[i], bbs[j]):
                continue
            tested += 1
            v = common_volume(items[i][1], items[j][1])
            if not (v <= VOL_TOL):
                why = ALLOWED.get(frozenset((items[i][0], items[j][0])))
                bad.append((items[i][0], items[j][0], v, why))
                rep.add("1 interference", "%s / %s" % (items[i][0], items[j][0]), v, "mm3",
                        ("allowed: " + why) if why else "<= %.2f" % VOL_TOL, ok=bool(why))
    real = [b for b in bad if not b[3]]
    rep.add("1 interference", "pairs over %.2f mm3 (%d parts, %d pairs with touching boxes tested, %.0f s)" % (VOL_TOL, len(items), tested, time.time() - t0),
            len(real), "pairs", "= 0", ok=not real)


# ============================================================================================ 2. sweeps
def sweep(moving, fixed, turn, direction, steps):
    worst = (0.0, None)
    mv = [rot(m, turn) if turn else m for m in moving]
    fb = [f.BoundingBox() for f in fixed]
    for st in steps:
        d = V(direction[0] * st, direction[1] * st, direction[2] * st)
        for m in mv:
            mm = m.translate(d)
            mb = mm.BoundingBox()
            for f, b in zip(fixed, fb):
                if bb_overlap(mb, b):
                    v = common_volume(mm, f)
                    if not (v <= worst[0]):
                        worst = (v, st)
    return worst


STEPS = lambda n, d=0.5, extra=(): [d * i for i in range(1, n + 1)] + list(extra)  # noqa: E731
SWEEPS = [
    # (name, step, moving refs, fixed refs, turn about z before moving (deg), direction, steps, needs (refs that must exist), control)
    ("glass dome lifts out of the seat ring (tube, top ring and hub off)", "L5", ["M-D01"], ["M-D02", "S2", "S1"], 0.0, (0, 0, 1), STEPS(20, 0.5, (15, 30, 80)), ["M-D01", "M-D02"], False),
    ("top ring lifts off the wall (screws out)", "L7", ["M-D05"], ["M-D01", "M-D02", "S2", "S3"], 0.0, (0, 0, 1), STEPS(20, 0.5, (15, 30)), ["M-D05"], False),
    ("hub lifts up out of the glass hole (nut and G2 off)", "L8", ["with:hub"], ["M-D01", "with:rim", "with:rim-tube"], 0.0, (0, 0, 1), STEPS(20, 0.5, (15, 30)), ["M-H01", "M-D01"], False),
    ("nut with G2 and G6 down off the hub (lock screw out; thread envelopes)", "L9", ["M-H02", "G2", "G6"], ["M-H01", "M-D01", "G1", "S7"], 0.0, (0, 0, -1),
     STEPS(30, 0.5, (20, 40)), ["M-H02"], False),
    # r4: the row "carbon plug with its wrap down out of the chimney" (L12) is deleted: no plug (brief 10.29, 10.34 item 5; HANDOVER_cart 7)
    ("replacement cartridge (frame, pack, lip, carbon) down out of the cap (basket off; the lip G11 slides on the bore)", "L14", ["with:frame"], ["M-C01", "S5"],
     0.0, (0, 0, -1), STEPS(30, 0.5, (20, 40)), ["M-C10", "M-C01"], False),
    ("basket pulled down off the cartridge (the cord S5, which the bead arcs squeeze 0.4 by design, is left out)", "L16", ["with:basket"],
     ["M-D01", "with:hub", "with:nut", "M-C01", "S4", "with:frame", "with:ring"],
     0.0, (0, 0, -1), STEPS(20, 0.5, (15, 30, 60)), ["M-K01"], False),
    ("cartridge: turn 20 deg to unlock, then down out of the nut (the full path with the lift is in L4)", "L17",
     ["with:cartridge", "with:carbon", "with:frame", "with:ring", "with:basket"], ["with:hub", "with:nut", "M-D01"],
     -P["cart_turn"], (0, 0, -1), STEPS(40, 0.5, (30, 60)), ["M-C01", "M-H02"], True),
    ("drum (whole upper lid) off the hub: press 0.5, turn 30 deg back, lift", "D6", ["with:drum", "with:drum-top", "with:fan", "with:head", "with:head-board"],
     ["with:hub", "with:nut", "M-D01", "with:cartridge", "with:carbon"], P["drum_turn"], (0, 0, 1), STEPS(30, 0.5, (20, 40)), ["M-FW01", "M-T01"], True),
    ("fan group (hat with motor, cup, clamp ring and wheel, before the fan board is fitted at B4) down out of the drum top, once past its 1.5 press fit", "A2",
     ["M-T02", "BP-50:motor", "BP-50:motor-leads", "BP-59:motor-screws", "M-FW03", "BP-59:cup-screws", "M-FW05", "BP-59:clamp-screws", "M-FW02"],
     ["with:drum-top"],                                                      # step A2 is done on the drum top alone, off the lid
     0.0, (0, 0, -1), [2.0 + 0.5 * i for i in range(27)] + [30.0], ["M-T02"], False),   # from 2.0: the first 1.5 is the flange's crush-rib press fit (section 1, allowed)
    # r4: the rows C5b (cap with its light arcs lifted off after its 4 screws) and C5 (head board with the button cap) are replaced by
    # r4_checks_head HEAD-M04 / HEAD-M05 (the cap's twist-off sweep with the bolt released through the pinhole, 0 overlap at every step):
    # the cap has no screws and turns 12 deg before it lifts (brief 10.31 item 2, 10.38 item 1).
    # r4 (full run 1 Dec, FULL_CHECKS_r4.md rows 1-2): the r4 collar screws BP-16:collar-screws are tagged with the head (fitted at C1
    # with the head base) and were moved with it while their inserts BP-70:collar-inserts stayed in the drum top: 28.033 mm3 at 0.5 mm
    # was the screws' thread in the inserts, nothing else. At this step the screws are out [brief 10.18 item 3, 10.31 item 6;
    # HANDOVER_head 5]. The control puts them back: the head must not come off with the screws in.
    ("head base (with the pack, plate and floor parts) off the neck collar (collar screws out)", "C1", ["with:head", "not:BP-16:collar-screws"],
     ["with:drum-top", "with:fan"], 0.0, (0, 0, 1), STEPS(20, 0.5, (15, 30)), ["M-G01", "M-T01"],
     (["BP-16:collar-screws"], "the same move with the 4 collar screws in their inserts must collide (the screws hold the head)")),
    # r4 (full run 1 Dec, row 2): 34.159 mm3 at 0.5 mm was the column screws (tagged with the drum) in their inserts BP-70:column-inserts
    # (drum top), nothing else. "Columns unscrewed": the caps M-F05 come out first and then the screws [brief 10.42 item 2]. The sleeves
    # M-S01 stay in the lower drum's crush ribs and come away with it (0 overlap) [brief 10.37 item 1]. Control: screws in, no removal.
    ("lower drum off the drum top (columns unscrewed: caps and column screws out; the sleeves M-S01 come away with the drum)", "D5",
     ["with:drum", "not:BP-16:column-screws", "not:M-F05"], ["with:drum-top", "with:fan"], 0.0, (0, 0, -1), STEPS(30, 0.5, (20, 40)), ["M-FW01", "M-T01"],
     (["BP-16:column-screws"], "the same move with the 4 column screws in their inserts must collide (the screws hold the lower drum)")),
]


def sweeps(parts, rep, only=None):
    """only: a set of step names (e.g. {"C1", "D5"}) to run just those rows (review/full_run_rows.py)."""
    t0 = time.time()
    have = {p.pn for p in parts}
    for name, step, mov, fix, turn, d, steps, needs, control in SWEEPS:
        if only and step not in only:
            continue
        missing = [n for n in needs if n not in have]
        if missing:
            rep.add("2 sweeps", "step %s: %s" % (step, name), "-", "", "parts not modelled: " + ", ".join(missing), pending=True)
            continue
        m, f = shapes_of(parts, mov), shapes_of(parts, fix)
        try:
            v, st = sweep(m, f, turn, d, steps)
        except Exception as e:                          # noqa: BLE001
            rep.add("2 sweeps", "step %s: %s: the sweep stopped (%s)" % (step, name, str(e)[:120]), "error", "", "runs", ok=False)
            continue
        rep.add("2 sweeps", "step %s: %s; worst common volume (at %s mm)" % (step, name, st), v, "mm3", "= 0 (clear path)", ok=v <= VOL_TOL)
        if control is True:
            v0, _ = sweep(m, f, 0.0, d, [1.0])
            rep.add("2 sweeps", "  control: the same move without the turn must collide (the bayonet holds)", v0, "mm3", "> 0", ok=v0 > VOL_TOL)
        elif control:                                    # (refs put back on the moving side, text): the same move must collide
            back, text = control
            v0, _ = sweep(m + shapes_of(parts, back), f, turn, d, [0.5, 1.0])
            rep.add("2 sweeps", "  control: " + text, v0, "mm3", "> 0", ok=v0 > VOL_TOL)
    rep.add("2 sweeps", "sweep time", time.time() - t0, "s", "info")


# ============================================================================================ 3. key access
KEYS = [
    # (screws ref, key across flats, direction the key comes from, reach mm, refs absent at that step (fitted later))
    # r4 (full run 1 Dec, FULL_CHECKS_r4.md row 3): the motor screws are driven at A2, long before the head; the r4 head's turning
    # parts carry their own tag "head-cap" (button M-G03, segments M-G08, cover M-G07), which this list did not know: the key path met
    # the button 23 mm above (z 53.65-54.25, 2.212 mm3 at each screw) [brief 10.31 item 3, 10.40 item 2]
    ("BP-59:motor-screws", 1.3, (0, 0, 1), 25.0, ["with:head", "with:head-board", "with:head-cap", "with:cables", "M-E02", "BP-30", "BP-54",
                                                  "BP-16:fan-board-screws"]),
    ("BP-17:rim-screws", 2.0, (0, 0, -1), 40.0, ["S1"]),     # r4: from below, before S1 is bonded (RIM-20) [brief 10.30; HANDOVER_rim 7]
    # r4 (full run 1 Dec, row 4): the black caps M-F05 are pressed in AFTER the column screws [brief 10.42 item 2] (8.605 mm3 at each
    # pocket, z 10.2-11.2, was the cap); KEY_CONTROLS puts them back: with the caps in, no key reaches a screw
    ("BP-16:column-screws", 2.0, (0, 0, -1), 40.0, ["M-D01", "with:rim", "with:rim-tube", "with:hub", "with:nut", "with:cartridge", "with:ring",
                                                     "with:carbon", "with:frame", "with:basket", "M-F05"]),      # step D5: the upper lid is built off the lid
    ("BP-50(lid):lock-screw", 1.5, (0, 0, -1), 40.0, ["with:cartridge", "with:basket", "with:ring", "with:carbon", "with:frame"]),
    ("BP-16:fan-board-screws", 2.0, (0, 0, 1), 40.0, ["with:head", "with:head-board"]),
    ("BP-16:collar-screws", 2.5, (0, 0, 1), 40.0, ["with:head-board"]),
    # r4: BP-59 cap-screws deleted (no cap screws, brief 10.19 item 1); the tray screws go in from above with the cap, segments and button off
    ("BP-59:tray-screws", 1.3, (0, 0, 1), 40.0, ["M-G02", "M-G08", "M-G03", "M-G07"]),
    # [REVIEW R-7] the wheel's own screws: clamp screws from above with the cup off the motor (A4, the hat and motor not yet on);
    # the bell-face screws from below through the wheel's eye (A3/A2, lower drum and guard not yet on)
    ("BP-59:clamp-screws", 1.3, (0, 0, 1), 25.0, ["M-T02", "BP-50:motor", "BP-50:motor-leads", "BP-59:motor-screws", "M-T01", "with:drum-top", "with:drum",
                                                  "with:head", "with:head-board", "with:cables", "M-E02", "BP-30", "BP-54", "BP-16:fan-board-screws"]),
    ("BP-59:cup-screws", 1.3, (0, 0, -1), 30.0, ["with:drum", "M-D01", "with:rim", "with:rim-tube", "with:hub", "with:nut", "with:cartridge", "with:ring",
                                                 "with:carbon", "with:frame", "with:basket"]),
]


KEY_CONTROLS = {   # screws ref -> (refs put back, text): with these parts in, the key path must be blocked
    "BP-16:column-screws": (["M-F05"], "with the black caps M-F05 in, no key reaches a column screw (the caps hide the heads; brief 10.37 item 10, 10.42 item 2)"),
}


def _key_path_worst(parts, ref, key_af, d, reach, absent):
    scr = assembly.find(parts, ref)
    excl = set()
    for a in absent + [ref]:
        excl |= {assembly.key(p) for p in assembly.find(parts, a)}
    others = [(assembly.key(p), p.test_shape()) for p in parts if assembly.key(p) not in excl]
    worst, hit = 0.0, ""
    for s in scr:
        for sol in (s.shape.Solids() if hasattr(s.shape, "Solids") else [s.shape]):
            bb = sol.BoundingBox()
            x, y = bb.center.x, bb.center.y
            z0 = bb.zmax if d[2] > 0 else bb.zmin - reach
            path = cylinder(key_af * 1.155 / 2 + 0.5, z0 + (0.05 if d[2] > 0 else 0.0), z0 + reach - (0.0 if d[2] > 0 else 0.05), x, y)
            for k, o in others:
                v = common_volume(path, o)
                if v > worst:
                    worst, hit = v, k
    return worst, hit


def key_access(parts, rep, only=None):
    for ref, key_af, d, reach, absent in KEYS:
        if only and ref not in only:
            continue
        if not assembly.find(parts, ref):
            rep.add("3 tool access", "%s: straight path for a %.1f mm key" % (ref, key_af), "-", "", "screws not modelled", pending=True)
            continue
        worst, hit = _key_path_worst(parts, ref, key_af, d, reach, absent)
        rep.add("3 tool access", "%s: straight path for a %.1f mm key, %s, %.0f mm%s" % (ref, key_af, "from above" if d[2] > 0 else "from below", reach,
                (" (blocked by %s)" % hit) if hit else ""), worst, "mm3", "= 0", ok=worst <= VOL_TOL)
        if ref in KEY_CONTROLS:
            back, text = KEY_CONTROLS[ref]
            v0, hit0 = _key_path_worst(parts, ref, key_af, d, reach, [a for a in absent if a not in back])
            rep.add("3 tool access", "  control: %s (blocked by %s)" % (text, hit0 or "nothing"), v0, "mm3", "> 0", ok=v0 > VOL_TOL)


# ============================================================================================ 4. clearances
CLEARANCES = [
    # (a, b, minimum mm, why)  [source]
    ("M-H01", "M-D01", 1.30, "hub flange to the glass, normal to it: room for G1 (1.6 squeezed to 1.5 vertically; cone on sphere 1.38-1.43 normal) [lid 4.3]"),
    ("BP-59:motor-screws", "M-E02", 0.10, "motor-screw heads to the fan board (thermal pad 0.35 between boss and board) [arch 3.4]"),
    ("M-K01", "M-D01", 2.0, "basket to the glass"),
    ("M-E02", "M-G01", 0.25, "fan board's tallest parts to the head floor's foil [arch 3.5: 0.8 nominal, 0.25 worst]"),
    ("M-E01", "BP-52:pack", 0.30, "head board underside (RT2, TH1 0.4 tall) to the Jauch pack at its listed 10.5 [arch 5.2: 0.55 with the 10.0 USE pack]"),
    ("BP-52:pack", "M-G01", 0.25, "Jauch pack to the head base's ribs, stops and lip (class K pocket, 0.5 per side; 0.25 at the end stops and, r4, at the black skirt "
                                  "of brief 10.40 item 11: r4_checks_head HEAD-F13 0.26) [brief 10.12, 10.40 item 11]"),
    ("BP-52:pack", "M-G02", 0.50, "Jauch pack to the head cap's wall and bosses (the head's side is the cap since brief 10.14) [brief 10.12: pack's room unchanged]"),
    # r4: the row "light arcs to the head board" is deleted (the r4 light tray's floor sheet lies ON the board by design, brief 10.38 item 2);
    # r4_checks_head (tray windows 0.4 round every part) and r4_checks_boards BRD-60 measure it.
    ("BP-55:supply-wires", "BP-52:pack-wires", 0.20, "supply wires and pack wires where both enter the head board's terminals J3 and J2 (they do not cross)"),
    ("M-FW02", "M-FW01", 0.50, "wheel shroud lip to the bellmouth, true least distance [arch 3.4: 1.05 nominal, 0.05 worst]"),
    ("M-FW02", "M-T01", 0.50, "wheel back plate to the skin at r 40 [arch 3.4: 1.16 nominal; 0.5 feeler at assembly]"),
    ("M-FW02", "M-T02", 0.60, "wheel back plate to the hat flange [arch 3.4: 1.40 nominal, 0.60 worst]"),
    ("M-FW03", "M-F01", 3.10, "hub cup floor to the guard [arch 3.4: 3.60 nominal]"),
    ("M-D05", "M-D01", 0.60, "top ring to the glass, least distance [lid 4.1: 1.77 nominal, 0.61 at the tightest]"),
    ("M-D02", "M-D01", 1.50, "seat ring to the glass: S2 (1.55) under the edge, the wall 3.8 from the corner [lid 4.1]"),
    ("S3", "M-D05", 0.50, "edge tube under the top ring: room so that the ring closes on metal [lid 4.1: 0.9]"),
    ("M-H02", "M-H01", 0.10, "nut to hub, pitch-diameter envelopes (flanks 0.12; spokes 1.0 under the sleeve end) [lid 4.4]"),
    ("M-C02", "M-H02", 2.0, "nozzle ring to the nut's lip [lid 4.6]"),
    ("M-C01", "M-F01", 0.50, "chimney top to the guard with 3.0 glass (1.25; 0.55 with 2.8 glass while turning) [lid 10]"),
]


def clearances(parts, rep):
    have = {p.pn for p in parts} | {assembly.key(p) for p in parts}
    for a, b, need, why in CLEARANCES:
        if a not in have or b not in have:
            rep.add("4 clearances", "%s / %s: %s" % (a, b, why), "-", "mm", ">= %.2f" % need, pending=True)
            continue
        sa, sb = shapes_of(parts, [a]), shapes_of(parts, [b])
        d = min_distance(compound(sa) if len(sa) > 1 else sa[0], compound(sb) if len(sb) > 1 else sb[0])
        rep.add("4 clearances", "%s / %s: %s" % (a, b, why), d, "mm", ">= %.2f" % need, ok=d >= need - 1e-6)
    # stack values the model shows directly
    m = assembly.find(parts, "BP-50:motor")
    if m:
        bb = m[0].shape.BoundingBox()
        rep.add("4 clearances", "motor bell (worst OD 26.6) to the hat pocket wall r 13.8, radial [arch 3.4: 0.8 nominal, 0.6 worst]",
                P["hat_pocket_r"] - max(bb.ymax, -bb.ymin), "mm", ">= 0.40", ok=P["hat_pocket_r"] - max(bb.ymax, -bb.ymin) >= 0.4)
        tip = m[0].shape.BoundingBox().zmin
        rep.add("4 clearances", "motor shaft tip with the longest stub (4.2) above the guard top z %.1f [arch 3.4: 10.6]" % P["guard_z"][1], tip - P["guard_z"][1], "mm",
                ">= 0.5", ok=tip - P["guard_z"][1] >= 0.5)


# ============================================================================================ 5. process rules
def profile_min_wall(pr, skip=1.0, step=0.25):
    pts = pr.polyline(2.0)
    n = len(pts)
    A = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) / 2.0
    sgn = 1.0 if A > 0 else -1.0
    edges = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
    best = (1e9, None)
    for i, (a, b) in enumerate(edges):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 1e-6:
            continue
        tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -ty * sgn, tx * sgn
        for q in range(1, int(L / step)):
            s = q * step
            if s < skip or L - s < skip:
                continue
            px, py = a[0] + tx * s, a[1] + ty * s
            for j, (c, d) in enumerate(edges):
                if j == i:
                    continue
                ex, ey = d[0] - c[0], d[1] - c[1]
                den = nx * ey - ny * ex
                if abs(den) < 1e-12:
                    continue
                t = ((c[0] - px) * ey - (c[1] - py) * ex) / den
                u = ((c[0] - px) * ny - (c[1] - py) * nx) / den
                if t > 1e-6 and -1e-9 <= u <= 1 + 1e-9 and t < best[0]:
                    best = (t, (round(px, 2), round(py, 2)))
    return best


# r4: declared walls under the process rule that a ruling accepts (part number, rule key or profile name) -> ruling
PROCESS_RULED = {
    ("M-G01", "wall"): "brief 10.31 item 9: the USB shroud's upper band 0.75 accepted",
    ("M-G02", "head cap"): "brief 10.31 item 1: the cap's skin down to 0.8 accepted (the printing supplier to confirm); 0.997 lies in the chamfer's corner",
    ("M-G02", "wall"): "brief 10.45 item 4: the band lips 0.55 above and below the lit band accepted (on the printing supplier's question list)",
    ("M-G03", "wall"): "brief 10.56 items 1 and 4: the button's membrane 0.6 and its centre 0.55 accepted (question to the supplier)",
    ("M-G06", "wall"): "brief 10.58 item 1: the tray's 18 baffles 0.70 (the supplier's guidance for a nylon 12 wall; the room between LED and cap pad is 1.20)",
    ("M-G08", "wall"): "brief 10.31 item 8: window wall 0.45 in the gaps, graded to 1.2 before the LEDs",
    ("M-G07", "wall"): "brief 10.40 items 4 and 6: the check's fix F8 (anchor flange arc 0.45, strap 0.6) made as proposed",
}


def process_rules(parts, rep):
    for p in parts:
        pr = PROCESS.get(p.process)
        if pr is None or p.process in ("BOUGHT", "CUT", "PCB") or p.bought:
            continue
        for k, v in p.rules.items():
            need = {"wall": pr.min_wall, "web": max(pr.min_wall, 0.8), "hole": pr.min_hole if v > 0 else 0.0, "gap": pr.min_gap}.get(k)
            if need is None:
                continue
            why = PROCESS_RULED.get((p.pn, k)) if v < need - 1e-6 else None
            rep.add("5 process rules", "%s %s (%s): declared %s" % (p.pn, p.name, p.process, k), float(v), "mm",
                    (">= %.2f; explained: %s" % (need, why)) if why else ">= %.2f" % need, ok=v >= need - 1e-6 or bool(why))
        for prof in p.profiles:
            t, at = profile_min_wall(prof)
            if t < 1e8:
                ok = t >= pr.min_wall - 1e-3
                why = PROCESS_RULED.get((p.pn, prof.name)) if not ok else None
                rep.add("5 process rules", "%s %s: thinnest wall of profile '%s' (at r,z %s; 1 mm from corners not measured)" % (p.pn, p.name, prof.name, at),
                        t, "mm", ">= %.2f (%s)%s" % (pr.min_wall, p.process, ("; explained: " + why) if why else ""), ok=ok or bool(why),
                        tracked=not ok and not why and p.level != "real")
        bb = p.shape.BoundingBox()
        size = sorted([bb.xlen, bb.ylen, bb.zlen], reverse=True)
        env = sorted(pr.envelope, reverse=True)
        if env[0] > 0:
            ok = all(s <= e + 1e-6 for s, e in zip(size, env))
            rep.add("5 process rules", "%s %s: size %.0f x %.0f x %.0f in the %s envelope %.0f x %.0f x %.0f" % (p.pn, p.name, *size, p.process, *env),
                    "fits" if ok else "too big", "", "fits", ok=ok)


# ============================================================================================ 6. flow areas
def flow_areas(parts, derived, rep):
    """P1 value (CAD where the part exists, else the definition's number) against the definition (within 1 %) and V4."""
    lidN = params.load_lid_numbers()["NUM"]
    rows = []
    R = P["drum_r"]
    zg = glass_top(R)
    slope = math.atan(R / sqrt(P["gl_R"] ** 2 - R ** 2))
    shadow = 2 * pi * R * (P["drum_z0"] - zg) * cos(slope) / 100
    k = math.tan(radians(P["seam_deg"]))
    w_seam = (P["seam_face_z"][1] - P["seam_face_z"][0]) * cos(radians(P["seam_deg"]))
    defs = [   # (section, P1 value, how it is found, definition value, source of the definition value)
        ("shadow gap", shadow, "params (drum foot z 0.3 over the glass at r 61.5, normal)", lidN["flow.shadow"] / 100 if lidN["flow.shadow"] > 100 else lidN["flow.shadow"], "lid 6"),
        ("under-deck channel r 42", 2 * pi * 42.0 * (P["deck_z0_outer"] - P["hub_top_z"]) / 100, "params", 17.15, "arch 3.2; lid 6"),
        ("hub annulus", (pi * (P["sleeve_r_in"] ** 2 - P["well_r"][1] ** 2) - P["hub_rib"][0] * P["hub_rib"][1] * (P["sleeve_r_in"] - P["well_r"][1])
                         - 4 * P["hub_rib"][0] * (1 - pi / 4) * P["hub_window_R"] ** 2) / 100,
         "params = the hub CAD, with the windows' corner radius R%.1f a cutter leaves (audit G-18): -0.9 %%" % P["hub_window_R"], 13.01, "lid 6"),
        ("air-wash nozzle", (2 * pi * (P["nozzle_r"] - 0.5) - P["ring_ribs"][0] * P["ring_ribs"][1]) * P["nozzle_gap"] / 100, "params", 9.13, "lid 6"),
        ("seam entry", 2 * pi * P["seam_floor_r"] * w_seam / 100, "params (normal width %.2f)" % w_seam, 13.77, "arch 3.2"),
        ("seam exit", 2 * pi * R * w_seam / 100, "params", 15.16, "arch 3.2"),
        # r4: the carbon face is the bore of the cartridge's cup (the r3 plug and its stops are gone) [HANDOVER_cart 7]
        ("carbon face", pi * P["r4_lid"]["c10_cup_r"][0] ** 2 / 100, "params r4_lid c10_cup_r (the cup's bore)", 33.65, "lid 6"),
    ]
    # r4 (brief 10.15): every flow row against its r3 value (the definition's value that the r3 rows held within 1 %): within 2 %, or a
    # written ruling that accepts the change
    RULED = {"carbon face": (32.67, "brief 10.29 item 5: carbon face 2.9 % smaller accepted (not the smallest section of its branch)")}
    bk = derived.get("lid_basket", {})
    if "open_cad_mm2" in bk:
        defs.append(("cone open area", bk["open_cad_mm2"] / 100, "CAD (basket: removed volume / wall)", 12.89, "lid 4.8, 6"))
    for name, val, how, ref, src in defs:
        v4 = V4.get(name)
        d3 = 100 * (val / ref - 1)
        ruled = RULED.get(name)
        if ruled:
            ok = abs(val / ruled[0] - 1) <= 0.01
            req = "r3 %.2f (%+.1f %%): explained by %s; within 1 %% of the ruled %.2f" % (ref, d3, ruled[1], ruled[0])
        else:
            ok = abs(d3) <= 2.0
            req = "within 2 %% of r3 %.2f (%+.2f %%) [brief 10.15]" % (ref, d3)
        rows.append(dict(section=name, p1=round(val, 2), definition=ref, r3=ref, diff_r3_pct=round(d3, 2), v4=v4, how=how))
        rep.add("6 flow areas", "%s: %s (r3 / definition %.2f [%s]; V4 %s)" % (name, how, ref, src, "%.2f" % v4 if v4 else "-"), val, "cm2", req, ok=ok)
    rep.add("6 flow areas", "seam entry (the smallest clean-air section)", rows[4]["p1"], "cm2", ">= 13.0 [arch 3.2]", ok=rows[4]["p1"] >= 13.0)
    for row in lidN["flow.table"]:
        rep.add("6 flow areas", "lower lid (its numbers file): %s; V4 %.2f, diff %+.1f %%" % (row[0], row[1], row[3]), row[2], "cm2", "info (lid 6)")
    return rows


# ============================================================================================ 7. heights
# r4 worst-case stack by the method of architecture 3.1 (only tolerances that add height, each at its worst), as R4_head.md section 2
# writes it for round r4 (accepted in brief 10.31 item 6; the select-fit tray pads replace r3's printed cap bosses). params.height_budget()
# is still the r3 stack (head_check F15: finding for the params owner); this table is the r4 one.
HEIGHT_R4_WORST = [
    ("hub, machined", 0.10), ("lower drum, printed", 0.30), ("drum top with neck, printed", 0.30),
    ("head base, printed: floor underside to post tops", 0.30), ("head board", 0.10),
    ("tray pad height: tallest of the three select-fit trays +0.2, plus 0.1 of home printing", 0.30), ("cap plate thickness 1.0, printed", 0.30)]
LOWER_LID_DESIGN_GLASS, LOWER_LID_WORST_GLASS = 3.5, 4.226      # R4_head 2 / lid numbers file: 3.0-3.2 glass / the most unfavourable glass


def heights(parts, rep):
    """Brief 10.15: head top 127.6 nominal (or up to 0.3 lower), never above 133.0; the worst case with the design glass (3.0 to 3.2)
    and every printed tolerance at its worst must be 133.0 or less; the worst case with the most unfavourable glass is stated."""
    hb = params.height_budget()
    cap = assembly.find(parts, "M-G02")
    if cap:
        top = max(p.shape.BoundingBox().zmax for p in cap)
        src = "model (M-G02 head cap top)"
    else:
        top = params.head_top()
        src = "params (head not modelled)"
    h = top - P["seat_z"]
    rep.add("7 heights", "HEAD TOP above the seat plane, nominal, from the %s" % src, h, "mm", "<= 133.0 limit [brief 10.1, 10.15]", ok=h <= P["limit_height"] + 1e-6)
    rep.add("7 heights", "the same against r3's 127.6 (it may drop by up to 0.3, never rise)", h, "mm", "127.3 to 127.6 [brief 10.15]",
            ok=127.3 - 1e-6 <= h <= 127.6 + 1e-6)
    tall = max(p.shape.BoundingBox().zmax for p in parts if p.group != "context") - P["seat_z"]
    rep.add("7 heights", "highest point of any part above the seat plane (the head's top must be the highest)", tall, "mm", "= head top", ok=tall <= h + 1e-6)
    add = sum(v for _, v in HEIGHT_R4_WORST)
    wd, ww = h + LOWER_LID_DESIGN_GLASS + add, h + LOWER_LID_WORST_GLASS + add
    rep.add("7 heights", "worst case with the design glass 3.0-3.2 (lower lid +%.2f) and every tolerance that adds height at its worst (+%.2f: %s)" % (
        LOWER_LID_DESIGN_GLASS, add, ", ".join("%s +%.2f" % r for r in HEIGHT_R4_WORST)), wd, "mm", "<= 133.0 [brief 10.15; R4_head 2: 132.80]",
            ok=wd <= P["limit_height"] + 1e-6)
    rep.add("7 heights", "worst case with the most unfavourable glass the drawing allows (4.2 thick, +2.0 tall, +1 wide: lower lid +%.3f)" % LOWER_LID_WORST_GLASS,
            ww, "mm", "stated (brief 10.15; 10.31 item 6: the design glass counts) [R4_head 2: 133.53]")
    rep.add("7 heights", "params.height_budget() (still the r3 stack; head_check F15): nominal / worst / design glass",
            "%.2f / %.3f / %.2f" % (hb["nominal"], hb["worst_total"], hb["design_glass_worst"]), "mm", "info (the r4 rows above govern)")
    # r4: the r3 rows "button cap top 0.2 under the head cap's top" and "worst case against the model of 28 Nov (132.976)" are deleted: the
    # button is a TPU insert in a 0.5 dish (brief 10.31 item 3; r4_checks_head) and P-14 is ruled by brief 10.15.
    hat = assembly.find(parts, "M-T02")
    if hat:
        zmax = max(p.shape.BoundingBox().zmax for p in hat)
        rep.add("7 heights", "hat post tops (fan board underside) from the model", zmax, "mm", "= 30.60 [arch 3.4]", ok=abs(zmax - 30.6) < 1e-6)
    c_ = P["hat_boss"][1] - (P["z_bell"] + P["motor_H"])
    rep.add("7 heights", "the one hat file (seat for the published motor height %.1f): ceiling" % P["motor_H"], c_, "mm", ">= 1.5 [arch 3.4]", ok=c_ >= 1.5 - 1e-9)
    return dict(nominal=h, worst_design_glass=wd, worst_unfavourable_glass=ww, top_z=top)


# ============================================================================================ 8. joint and boards
def joint_and_boards(parts, rep):
    c = "8 joint (brief 10.8 item 2) and boards"
    hub = assembly.find(parts, "M-H01")
    if hub:
        from OCP.BRepClass3d import BRepClass3d_SolidClassifier
        from OCP.gp import gp_Pnt

        def inside(shape, x, y, z):
            cl = BRepClass3d_SolidClassifier(shape.wrapped, gp_Pnt(x, y, z), 1e-6)
            return cl.State() == 0                         # TopAbs_IN
        s = hub[0].shape
        zs = [z / 100.0 for z in range(-500, 1200) if inside(s, 45.0, 0.0, z / 100.0 - 0.005)]
        # r4: the hub's top at r 45 is no longer the r3 face at 3.70 (relieved flange and blocks, brief 10.28, 10.37); the joint's
        # rows (r4_checks_joint) measure the seat and the lugs. Kept as information.
        rep.add(c, "hub material top z at r 45, 0 deg, from the hub model (r3: 3.70; r4 changed on purpose, see the joint's rows)", max(zs) if zs else "none",
                "mm", "info [brief 10.28; r4_checks_joint]")
        # r4: the row "drum lug present at 90 deg, r 51, z 3.6" probed the r3 1.2 mm lugs; the r4 blocks and 3.0 lugs (z 5.3-8.3) are
        # measured by r4_checks_joint (brief 10.28; HANDOVER_joint 5)
    rep.add(c, "guard holes over r 29-35", P["guard_fine"][2], "mm", "<= 2.5 [brief 10.8]", ok=P["guard_fine"][2] <= 2.5)
    # r4: the row "fresh-air seal: sponge r 35.5-37.0 covers the well rim" is replaced by r4_checks_joint J18a (pilot sleeve fit 0.05-0.10
    # radial): the sponge ring BP-42 is deleted with the printed inlet sleeve (brief 10.32 item 5; HANDOVER_joint 5)
    rep.add(c, "chimney top z / guard underside z with 3.0 mm glass (brief 10.8: 8.25 / 9.5 or higher)", "%.2f / %.2f" % (P["chim_z"][1], P["guard_z"][0]), "mm",
            "8.25 / >= 9.5", ok=abs(P["chim_z"][1] - 8.25) < 1e-6 and P["guard_z"][0] >= 9.5)
    rep.add(c, "hub lugs z (r4) / drum foot z", "%.1f-%.1f / %.2f" % (P["r4_joint"]["lug_z"][0], P["r4_joint"]["lug_z"][1], P["drum_z0"]), "mm",
            "5.3-8.3 [brief 10.28; HANDOVER_joint 5] / 0.30 [brief 10.8]",
            ok=tuple(P["r4_joint"]["lug_z"]) == (5.3, 8.3) and abs(P["drum_z0"] - 0.30) < 1e-6)
    rep.add(c, "magnets and Hall element: removed by brief 10.12 (the cartridge shows 'locked' by its three sight marks; L-3 ring of pockets gone)",
            "removed", "", "no magnet, pocket or sensor seat in the model", ok=not assembly.find(parts, "BP-11") and not assembly.find(parts, "M-E03"))
    from bought import connectors as C
    pl = assembly.find(parts, "BP-54:fan-board-plugs")
    lk = assembly.find(parts, "BP-55:J3-wire-link")
    rep.add(c, "fan board: J4 carries the six-wire head cable, J5 the link plug (loop down through notch N3), J3 the 30 mm wire link; J6 empty "
               "[brief 10.13 item 1; REVIEW R-1]; plugs, loop and link modelled", "J4 + J5 + J3 link" if (pl and lk) else "missing", "",
            "interference clean (section 1)", ok=bool(pl) and bool(lk))
    reach = C.plug_reach(6)
    rep.add(c, "PicoBlade plug and its 28 AWG bend in front of the J4 mouth (est. plug 7.6 inserted 3.2, R 2.0), checked against every part in section 1",
            reach, "mm", "info (UNCONFIRMED: Molex drawing)")
    hb_ = assembly.find(parts, "M-E01")
    pk = assembly.find(parts, "BP-52:pack")
    if hb_ and pk:
        bb = pk[0].shape.BoundingBox()
        rep.add(c, "head board: the unused PH socket J1 (5.5 deep, y -29.75 to -22.15) lies outside the Jauch pack's footprint (y %.2f to %.2f)" % (bb.ymin, bb.ymax),
                -22.15 - bb.ymin if False else bb.ymin - (-22.15), "mm", ">= 0.5 (it does not reach over the pack)", ok=bb.ymin - (-22.15) >= 0.5)


# ============================================================================================ 9. mass
def mass(parts, rep):
    est = {pn: g for pn, _, g in params.MASS_UPPER}
    est.update({pn: g for pn, _, g in params.load_lid_numbers()["NUM"]["mass.table"]})
    est["M-D01"] = params.load_lid_numbers()["NUM"]["glass.mass_t3.0"]
    GROUP = {"M-F02": ["M-F02"],                                       # r4: no BP-42 seal ring (HANDOVER_joint 5)
             "M-G05": ["M-G05", "BP-56", "BP-57:head-silicone-ring"],   # the definition's row holds these together
             "M-G01": ["M-G01", "M-G02", "M-G06", "M-G07", "M-G08", "M-G09"]}   # head base + cap + tray + cover + segments + bolt replace shell + ring
    est["M-G01"] = est.get("M-G01", 0.0) + est.pop("M-G02", 0.0)                 # ... so they are weighed against shell + ring together
    WHY = {"M-D02": "brief 10.14 item 4: the outer wall that closes the rim's band adds 30 g to the definition's seat ring (limit +40 g, lid_checks L7); "
                    "the whole-lid row governs",
           "M-FW03": "the definition's estimate from sizes; the CAD adds the spigot of P-7 (0.8 g); the whole-lid row governs [arch 8.2]",
           "M-F02": "the definition's row holds the sleeve with its sponge ring; the CAD sleeve is thinner where it steps under the guard (P-3)",
           "M-G05": "the definition's row is an estimate from sizes; the CAD plate has its kidney windows and slots cut out (1.7 g); the whole-lid row governs",
           "M-T01": "brief 10.14: the collar's four bosses became two lobes and the neck's foot R5 an R2; the whole-lid row governs",
           # release r4: parts that round r4 changed on purpose
           "M-FW01": "round r4: three closed claws with 3.0 feet, ring beam, stop webs, plunger bosses, pockets (brief 10.28, 10.37; HANDOVER_joint 9.2: 32.0 g)",
           "M-G01": "round r4: base with a full-diameter foot, keys, bolt guide and shroud, a cap cup with chamfer and grip ribs, tray with floor sheet, "
                    "segments, bolt (brief 10.31, 10.35, 10.38, 10.40); the whole-lid row governs",
           "M-G03": "round r4: the sealed TPU button insert (0.3 g) replaces the printed button cap (brief 10.31 item 3)"}
    for p in parts:
        if p.bought or p.fixed_mass is not None or p.pn not in est:
            continue
        g = sum(q.mass() for r in GROUP.get(p.pn, [p.pn]) for q in assembly.find(parts, r))
        e = est[p.pn]
        ok = abs(g / e - 1) <= 0.15
        why = WHY.get(p.pn) if not ok else None
        rep.add("9 mass", "%s %s%s: CAD %.1f g against the definition's %.1f g%s" % (p.pn, p.name, " (with %s)" % ", ".join(GROUP[p.pn][1:]) if p.pn in GROUP else "", g, e,
                " (shell + top ring)" if p.pn == "M-G01" else ""),
                100 * (g / e - 1), "%", ("explained: " + why) if why else "within 15 % [arch 8.2]", ok=ok or bool(why))
    rows, total, t4 = assembly.mass_budget(parts)
    n_model = sum(1 for r in rows if r[5] == "model")
    rep.add("9 mass", "whole lid, 3.0 mm glass (%d rows from the model, %d estimates for what is not drawn)" % (n_model, len(rows) - n_model), total, "g",
            "about 1.42 kg accepted for P1 [brief 10.8 D-13]: within 5 %", ok=abs(total - 1420) <= 0.05 * 1420)
    rep.add("9 mass", "whole lid with 4.0 mm glass (the glass's extra mass from the lid numbers file)", t4, "g", "info (D-13: P1's mass is accepted)")
    return rows, total


# ============================================================================================ 10. round r4: fasteners and the packages' own rows
FASTENER_CALLS = []          # (module, function, line, kind) of every screw, nut or washer solid taken from fits.M3 / fits.M2 during the build


def _watch_fits_fasteners():
    """Record every call of fits.ScrewFamily.screw_solid / nut_solid / washer_solid made while the model is built (brief 10.18 item 4,
    10.23: the model takes all fastener geometry from bought/fasteners.py)."""
    import inspect
    import fits
    for meth in ("screw_solid", "nut_solid", "washer_solid"):
        orig = getattr(fits.ScrewFamily, meth)
        if getattr(orig, "_watched", False):
            continue

        def wrapped(self, *a, _orig=orig, _m=meth, **k):
            fr = inspect.stack()[1]
            FASTENER_CALLS.append((os.path.basename(fr.filename), fr.function, fr.lineno, "%s M%g" % (_m, self.d)))
            return _orig(self, *a, **k)
        wrapped._watched = True
        setattr(fits.ScrewFamily, meth, wrapped)


# fastener sets that brief 10.23 item 4 lets stay without a McMaster number until it is confirmed
FASTENER_EXCEPTIONS = {"BP-50(lid):lock-screw": "M3 x 6 dog-point set screw, ISO 4028 A2 [brief 10.23 item 4]",
                       "BP-59:motor-screws": "M2 countersunk into the motor's base, shorter than 6 mm [brief 10.23 item 4]",
                       "BP-59:cup-screws": "M2 countersunk into the motor's bell face, shorter than 6 mm [brief 10.23 item 4]",
                       "BP-59:clamp-screws": "M2 x 4 countersunk, the same screw as the motor-base screws, same purchase line [brief 10.45 item 2b]"}
FASTENER_WORDS = ("screws", "inserts", "plungers", "washers", "lock-screw", "nuts")


def fastener_rows(parts, rep):
    import part_style
    c = "10 r4 fasteners (brief 10.18 item 4, 10.23)"
    import re
    calls = [x for x in FASTENER_CALLS if "r3" not in x[1]]          # the r3 reference builders (not in the assembly) are left out

    def part_of(mod, line):
        """The Part a call feeds: the first 'Part("<pn>", "<name>"' at or after the call's line in its module."""
        src = open(os.path.join(HERE, mod)).read().splitlines()
        m = re.search(r'Part\(\s*"([^"]+)",\s*"([^"]+)"', "\n".join(src[line - 1:line + 40]))
        return "%s:%s" % m.groups() if m else "?"
    seen = sorted({(part_of(x[0], x[2]),) + x for x in calls})
    bad = [x for x in seen if x[0] not in FASTENER_EXCEPTIONS]
    exc = [x for x in seen if x[0] in FASTENER_EXCEPTIONS]
    rep.add(c, "screw, nut or washer solids still taken from fits.M3 / fits.M2 instead of bought/fasteners.py during the build: %s%s" % (
        "; ".join("%s (%s %s() line %d, %s)" % x for x in bad) or "none",
        ("; stated exceptions of brief 10.23 item 4: " + "; ".join("%s (line %d)" % (x[0], x[3]) for x in exc)) if exc else ""),
            len({x[0] for x in bad}), "parts", "= 0 [brief 10.23: bought/fasteners.py is the only source]", ok=not bad)
    sets = [p for p in parts if p.bought and p.process != "CUT" and any(w in p.name for w in FASTENER_WORDS)]     # not the silicone washers cut from sheet
    rows, missing = [], []
    for p in sets:
        k = assembly.key(p)
        nums = part_style.mcmaster_numbers(p)
        if nums:
            rows.append("%s = McMaster-Carr %s x %d" % (k, " + ".join(nums), p.qty))
        elif k in FASTENER_EXCEPTIONS:
            rows.append("%s = %s x %d" % (k, FASTENER_EXCEPTIONS[k], p.qty))
        else:
            missing.append(k)
            rows.append("%s = NO McMaster number" % k)
    rep.add(c, "fastener sets with their McMaster numbers: " + "; ".join(rows), len(sets) - len(missing), "sets",
            "every set named by its McMaster number, or a stated exception; without one: %s" % (", ".join(missing) or "none"), ok=not missing)
    from bought import fasteners as F
    ident = {}                                     # BP number -> {what each set is: its screw / insert number (washers ignored), or its name}
    for p in sets:
        nums = [n for n in part_style.mcmaster_numbers(p) if n not in F.WASHERS]
        ident.setdefault(p.pn, {})[nums[0] if nums else "(%s, no number)" % p.name] = p.name
    shared = {pn: v for pn, v in ident.items() if len(v) > 1}
    # brief 10.45 item 1: for r4 BP-16 (M3 machine screws) and BP-59 (M2 machine screws) stay family numbers; each set is told apart
    # by its name and its McMaster number. The row lists the families and does not fail (renumbering is recorded for the next round).
    rep.add(c, "BP numbers that name a family of different screws (audit HG-15; ruled family numbers for r4, brief 10.45 item 1): %s" % (
        "; ".join("%s: %s" % (pn, ", ".join("%s %s" % (nm, k) for k, nm in v.items())) for pn, v in sorted(shared.items())) or "none"),
            len(shared), "families", "info [brief 10.45 item 1]")


R4_PACKAGES = ["cart", "rim", "joint", "head", "boards"]
R4_TRACKED = {"RIM-35": "OPEN: waits for the purchase list (documents step; LEAD_NOTES_release item 4); must pass in the final run",
              "RIM-36": "OPEN: waits for the assembly guide (documents step; LEAD_NOTES_release item 4); must pass in the final run"}


def r4_package_rows(rep, quick=False):
    """Brief 10.15 and the release step: each package's own check rows (r4_checks_<package>.run()) in this report."""
    import importlib
    import inspect
    out = {}
    for pkg in R4_PACKAGES:
        c = "11 r4 package %s (r4_checks_%s.py%s)" % (pkg, pkg, ", quick" if quick else "")
        t0 = time.time()
        try:
            m = importlib.import_module("r4_checks_%s" % pkg)
            sig = inspect.signature(m.run)
            R = m.run(quick=quick) if "quick" in sig.parameters else m.run()
        except Exception as e:                                   # noqa: BLE001
            rep.add(c, "r4_checks_%s.run() did not finish: %s" % (pkg, str(e)[:150]), "error", "", "runs", ok=False)
            continue
        n_bad = 0
        for r in R.rows:
            why = R4_TRACKED.get(r["id"])
            rep.add(c, "%s %s%s" % (r["id"], r["what"], (" [" + r["note"] + "]") if r.get("note") else ""), r["value"], "",
                    str(r["limit"]) + ((" ; " + why) if why and not r["ok"] else ""), ok=r["ok"], tracked=bool(why) and not r["ok"])
            n_bad += 0 if r["ok"] else 1
        rep.add(c, "package rows: %d, failed %d (%.0f s)" % (len(R.rows), n_bad, time.time() - t0), len(R.rows) - n_bad, "rows ok", "info")
        out[pkg] = (len(R.rows), n_bad)
    return out


def run(quick=False, packages=True):
    t0 = time.time()
    _watch_fits_fasteners()
    parts, derived, pending = assembly.build()
    rep = Report()
    rep.add("0 sources", "params agree with the lid numbers file and the architecture's check script", params.check_sources(), "values", "all agree")
    rep.add("0 sources", "modules pending (not written yet)", ", ".join(pending) or "none", "", "info")
    if not quick:
        interference(parts, rep)
        sweeps(parts, rep)
        key_access(parts, rep)
    clearances(parts, rep)
    process_rules(parts, rep)
    fl = flow_areas(parts, derived, rep)
    heights(parts, rep)
    joint_and_boards(parts, rep)
    if not quick:
        import importlib
        for m in ("lid_checks", "puck_checks"):          # each half's own checks on real solids (variants, paths, tools)
            if os.path.exists(os.path.join(HERE, m + ".py")):
                try:
                    importlib.import_module(m).run(parts, derived, rep)
                except Exception as e:                  # noqa: BLE001  (a crash is a FAIL row, not a lost run)
                    import traceback
                    rep.add("run", "%s.run() stopped: %s" % (m, traceback.format_exc().strip().splitlines()[-1][:200]), "error", "", "runs", ok=False)
    mrows, total = mass(parts, rep)
    fastener_rows(parts, rep)
    if packages and "--no-packages" not in sys.argv:
        r4_package_rows(rep, quick=quick)
    rep.add("run", "time", time.time() - t0, "s", "info")
    return parts, rep, fl, mrows, total


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    parts, rep, fl, mrows, total = run(quick)
    txt = rep.text()
    print(txt)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    sfx = "_quick" if quick else ""
    open(os.path.join(HERE, "out", "checks_p1%s.txt" % sfx), "w").write(txt + "\n")
    json.dump(dict(checks=rep.rows, flow_areas=fl, mass_rows=mrows, mass_total_g=total), open(os.path.join(HERE, "out", "checks_p1%s.json" % sfx), "w"), indent=1)
    sys.exit(1 if rep.failed() else 0)
