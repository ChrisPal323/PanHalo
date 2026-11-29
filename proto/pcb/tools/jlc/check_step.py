#!/usr/bin/env python3
"""Check that the board's STEP file imports into CadQuery and looks like the board.

    python3 check_step.py <board.step> <board_info.json> <out.json>      (host Python with CadQuery)

Checks: the file imports; it holds at least one solid per part model plus the board; its box in
X and Y covers the board outline (parts may overhang the edge, like a USB-C socket set flush);
the board body is as thick as the board file says; the tallest part is reported for the CAD.
"""
import json
import sys

import cadquery as cq


def main():
    step, info_path, out = sys.argv[1:4]
    info = json.load(open(info_path))
    res = []

    def add(name, ok, detail):
        res.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})

    try:
        wp = cq.importers.importStep(step)
    except Exception as e:
        add("STEP imports into CadQuery", False, repr(e))
        json.dump(res, open(out, "w"), indent=1)
        sys.exit(1)
    solids = wp.solids().vals()
    add("STEP imports into CadQuery", len(solids) > 0, f"{len(solids)} solids, CadQuery {cq.__version__}")
    # parts marked "do not populate" are left out of the STEP (jlc_fab.py exports with --no-dnp), so they are
    # left out of both checks below as well
    fitted = [f for f in info["footprints"] if not f.get("dnp")]
    n_models = sum(1 for f in fitted for m in f["models"] if m["exists"] and m["show"])
    add("one solid or more per part model, plus the board", len(solids) >= n_models + 1,
        f"{len(solids)} solids for {n_models} part models + 1 board")
    bb = cq.Compound.makeCompound(solids).BoundingBox()
    W, H, T = info["outline_mm"]["width"], info["outline_mm"]["height"], info["thickness_mm"]
    covers = bb.xlen >= W - 0.05 and bb.ylen >= H - 0.05
    add("box covers the board outline", covers and bb.xlen < W + 20 and bb.ylen < H + 20,
        f"STEP box {bb.xlen:.2f} x {bb.ylen:.2f} x {bb.zlen:.2f} mm (x {bb.xmin:.2f}..{bb.xmax:.2f}, "
        f"y {bb.ymin:.2f}..{bb.ymax:.2f}, z {bb.zmin:.2f}..{bb.zmax:.2f}); board {W:.2f} x {H:.2f} mm")
    # the board body: the solid whose plan size best matches the outline (on a small board a part's envelope
    # can be larger by volume than the thin board, e.g. the Hall tab's connector); its thickness must match
    body = min(solids, key=lambda s: abs(s.BoundingBox().xlen - W) + abs(s.BoundingBox().ylen - H)
               - 1e-6 * s.Volume())
    bbb = body.BoundingBox()
    D = info.get("dielectric_mm", T)
    add("board body size and thickness", abs(bbb.zlen - D) < 0.02 and abs(bbb.xlen - W) < 0.05 and abs(bbb.ylen - H) < 0.05,
        f"largest solid {bbb.xlen:.2f} x {bbb.ylen:.2f} x {bbb.zlen:.3f} mm, z {bbb.zmin:.3f}..{bbb.zmax:.3f}; "
        f"expected the dielectric, {D:.3f} mm ({info.get('stackup_source', '?')}). KiCad's STEP body leaves out "
        f"copper and mask: the real board is {T} mm nominal, so CAD fits must use the full thickness and its tolerance")
    add("board corner at the origin (same frame as the placement file)",
        abs(bbb.xmin) < 0.05 and abs(bbb.ymin) < 0.05,
        f"board body from ({bbb.xmin:.2f}, {bbb.ymin:.2f}); expected (0, 0): exported with --drill-origin")
    # each part's model must sit where the part is: some solid above the board's top face (or below
    # its bottom face, for bottom-side parts) must contain the footprint's position in X and Y
    others = [s.BoundingBox() for s in solids if s is not body]
    lost = []
    for f in fitted:
        if not any(m["exists"] and m["show"] for m in f["models"]):
            continue
        x, y = f["xy_mm"]
        hit = any(b.xmin - 0.05 <= x <= b.xmax + 0.05 and b.ymin - 0.05 <= y <= b.ymax + 0.05 and
                  ((b.zmax > bbb.zmax + 0.05) if f["side"] == "Top" else (b.zmin < bbb.zmin - 0.05))
                  for b in others)
        if not hit:
            lost.append(f"{f['ref']} at ({x:.2f}, {y:.2f})")
    add("every part's model sits at its placement position", not lost,
        f"parts with no model solid over their position: {lost or 'none'}")
    res.append({"check": "tallest part above the board top", "status": "INFO",
                "detail": f"{bb.zmax - bbb.zmax:.2f} mm above the top face; {bbb.zmin - bb.zmin:.2f} mm below the "
                          f"bottom face (leads, pegs)"})
    json.dump(res, open(out, "w"), indent=1)
    for r in res:
        print(f"  {r['status']}  {r['check']}: {r['detail']}")
    sys.exit(1 if any(r["status"] == "FAIL" for r in res) else 0)


if __name__ == "__main__":
    main()
