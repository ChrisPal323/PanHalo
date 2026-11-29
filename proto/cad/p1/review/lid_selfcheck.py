"""Lower lid: the geometry audit's own measurements (review/geom_tools.py) run again on the lower lid's made parts after
the brief 10.14 corrections.

    python3 review/lid_selfcheck.py                 every made part of the lower lid (and the assembly aids)
    python3 review/lid_selfcheck.py M-D02 M-C04     only these

Per part: valid, bodies, smallest wall and gap by rays, knife edges, sliver edges and faces, sharp inside corners (all, and the
vertical ones a cutter cannot make), exactly as audit_geometry.py counts them. Writes review/after_out/lid_selfcheck.json.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)
sys.path.insert(0, HERE)

import geom_tools as G  # noqa: E402

RULE = {"MJF": (1.0, 1.0), "CNC_AL": (0.8, 1.0), "CNC_PLASTIC": (1.5, 1.0), "CNC_STEEL": (0.8, 1.0), "SHEET": (0.5, 1.0), "GLASS": (2.8, 0.0)}


def parts():
    import assembly
    ps, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_tools"])
    frames = {}
    extra = []
    for m, d in D.items():
        frames.update((d or {}).get("part_frame", {}))
        extra += list((d or {}).get("variants", {}).values())
    out = []
    for p in ps + extra:
        if p.bought or p.process in ("BOUGHT", "CUT"):
            continue
        out.append((p, frames.get("%s:%s" % (p.pn, p.name), p.shape)))
    return out


def check(p, s):
    t = time.time()
    rw, rg = RULE.get(p.process, (1.0, 1.0))
    R = G.analyse_solid(s, n=5)
    walls = sorted((w for w in R["walls"] if w["opp"] < -0.8), key=lambda w: w["t"])
    gaps = sorted(R["gaps"], key=lambda g: g["g"])
    sharp = R["inside_sharp"]
    vert = [x for x in sharp if x["tz"] > 0.9 and x["angle"] > 200.0]
    o = dict(pn=p.pn, name=p.name, process=p.process, valid=bool(s.isValid()), solids=len(s.Solids()), volume=s.Volume(),
             wall_min=walls[0]["t"] if walls else None, wall_min_at=walls[0]["at"] if walls else None,
             walls_under=[(round(w["t"], 3), tuple(round(c, 2) for c in w["at"])) for w in walls if w["t"] < rw - 1e-6][:30],
             gap_min=gaps[0]["g"] if gaps else None, gap_min_at=gaps[0]["at"] if gaps else None,
             gaps_under=[(round(g["g"], 3), tuple(round(c, 2) for c in g["at"])) for g in gaps if g["g"] < rg - 1e-6][:30],
             knife=[(round(k["angle"], 1), round(k["length"], 3), tuple(round(c, 2) for c in k["at"])) for k in R["knife"]][:30],
             small_edges=[(round(e["length"], 4), tuple(round(c, 2) for c in e["at"])) for e in R["small_edges"]][:30],
             sliver_faces=[(round(f["width"], 4), f["type"], tuple(round(c, 2) for c in f["at"])) for f in R["sliver_faces"]][:30],
             inside_sharp=len(sharp), inside_sharp_vertical=len(vert),
             inside_sharp_vertical_at=[(round(x["angle"]), round(x["length"], 2), tuple(round(c, 2) for c in x["at"]), x["faces"]) for x in vert][:60],
             rule_wall=rw, rule_gap=rg, seconds=round(time.time() - t, 1))
    print("  %-7s %-20s valid %s solids %d  wall %s (rule %.1f, %d under)  gap %s (%d under)  knife %d  slivers %d/%d  sharp-in %d (vertical %d)  %.0f s" % (
        p.pn, p.name, o["valid"], o["solids"], "%.3f" % o["wall_min"] if o["wall_min"] is not None else "-", rw, len(o["walls_under"]),
        "%.3f" % o["gap_min"] if o["gap_min"] is not None else "-", len(o["gaps_under"]), len(o["knife"]), len(o["small_edges"]), len(o["sliver_faces"]),
        o["inside_sharp"], o["inside_sharp_vertical"], o["seconds"]), flush=True)
    return o


if __name__ == "__main__":
    want = sys.argv[1:]
    res = {}
    path = os.path.join(HERE, "after_out", "lid_selfcheck.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        try:
            res = json.load(open(path))
        except Exception:  # noqa
            res = {}
    for p, s in parts():
        if want and p.pn not in want:
            continue
        res["%s:%s" % (p.pn, p.name)] = check(p, s)
        json.dump(res, open(path, "w"), indent=1)
