"""PanHalo P1, round r4 - small tools every model engineer of the round uses, so that all of them verify the same way.

1. STEP round trip (HANDOFF section 2, "Known STEP pitfall"): write each part to STEP, read the file back, and assert that
   every solid that comes back is valid and that the volume agrees with the model.

       python3 review/r4_tools.py roundtrip lid_rim lid_cartridge            all parts of these modules
       python3 review/r4_tools.py roundtrip puck_drum --pn M-FW01,M-F02      only these part numbers

   Files go to out/r4_wip/ (work in progress; the release export is export.py). Exit code 1 if any solid is invalid.
   In python:  from review.r4_tools import roundtrip;  rows = roundtrip(parts)

2. Pictures (renders_simple.draw: a numpy z-buffer, no OpenGL needed):

       from review.r4_tools import picture, section_items, items
       picture(items(parts), "review/r4_png/joint_side.png", elev=5, azim=-60, title="...", centre=(0, 0, 5), half_w=70)
       picture(section_items(parts), "review/r4_png/joint_section.png", elev=0, azim=-90, title="...", centre=(50, 0, 5), half_w=25)

   elev / azim in degrees (azim -90 = seen from the cook's side, 90 = from the USB side); half_w = half the picture's width
   in mm; section_items cuts every part with the half space y > cut_y (default 0) and is looked at from azim -90.
   Look at every picture you make (open the PNG) before you report it.

3. A fresh build of chosen modules:  from review.r4_tools import build;  parts, derived = build(["lid_rim", "lid_glass"])

4. The round's own check rows. Each work package keeps its r4 checks in ITS OWN module r4_checks_<package>.py (cart, rim,
   joint, head, boards) so that nobody edits a shared check file while others work:

       from review.r4_tools import Rows, build
       def run(parts=None):
           R = Rows("rim")
           R.add("RIM-01", "top ring boss lands on the seat ring pad (gap)", gap, "0.00 +-0.01", abs(gap) <= 0.01)
           ...
           return R
       if __name__ == "__main__":
           sys.exit(run().report())      # prints the rows, writes out/r4_checks_<package>.txt and .json, exit code 1 on a FAIL

   A row is (id, what is measured, value, limit as text, ok, note). Measure on the real solids, not on the parameters.
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

WIP = os.path.join(HERE, "out", "r4_wip")
PNG = os.path.join(HERE, "review", "r4_png")


class Rows:
    """The check rows of one r4 work package."""

    def __init__(self, package):
        self.package, self.rows = package, []

    def add(self, rid, what, value, limit, ok, note=""):
        self.rows.append(dict(id=rid, what=what, value=(round(value, 4) if isinstance(value, float) else value), limit=limit, ok=bool(ok), note=note))
        return bool(ok)

    def report(self, quiet=False):
        import json
        bad = [r for r in self.rows if not r["ok"]]
        lines = ["%-9s %-6s %-70s %-18s limit %s%s" % (r["id"], "ok" if r["ok"] else "FAILED", r["what"][:70], r["value"], r["limit"],
                                                      ("  [" + r["note"] + "]") if r["note"] else "") for r in self.rows]
        lines.append("r4 checks %s: %d rows, %d FAILED" % (self.package, len(self.rows), len(bad)))
        out = os.path.join(HERE, "out")
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "r4_checks_%s.txt" % self.package), "w").write("\n".join(lines) + "\n")
        json.dump(self.rows, open(os.path.join(out, "r4_checks_%s.json" % self.package), "w"), indent=1)
        if not quiet:
            print("\n".join(lines))
        return 1 if bad else 0


def build(modules=None):
    import assembly
    parts, derived, _ = assembly.build(verbose=False, only=modules)
    return parts, derived


def roundtrip(parts, outdir=WIP, tol_rel=2e-3, verbose=True):
    """Write, read back, check. Returns rows (pn, name, file, n_solids, valid, volume model, volume read, ok)."""
    import cadquery as cq
    os.makedirs(outdir, exist_ok=True)
    rows, bad = [], 0
    for p in parts:
        if p.shape is None or p.pn.startswith("KO-"):
            continue
        f = os.path.join(outdir, "P1_%s_%s_r4wip.step" % (p.pn.replace("(", "").replace(")", ""), p.name))
        cq.exporters.export(cq.Workplane("XY").add(p.shape), f)
        back = cq.importers.importStep(f).val()
        solids = back.Solids()
        valid = all(s.isValid() for s in solids) and back.isValid()
        v0, v1 = p.shape.Volume(), sum(s.Volume() for s in solids)
        ok = bool(valid and solids and abs(v1 - v0) <= tol_rel * max(v0, 1e-9) + 1e-3)
        bad += 0 if ok else 1
        rows.append((p.pn, p.name, os.path.relpath(f, HERE), len(solids), valid, v0, v1, ok))
        if verbose:
            print("  %-10s %-22s solids %3d  valid %-5s  volume %10.2f -> %10.2f mm3  %s" % (
                p.pn, p.name, len(solids), valid, v0, v1, "ok" if ok else "FAILED"))
    if verbose:
        print("STEP round trip: %d parts, %d FAILED" % (len(rows), bad))
    return rows


def items(parts):
    """(shape, rgba) of each part in its true colour (part_style.py)."""
    import renders_simple as R
    return [(p.shape, R.colour(p)) for p in parts if p.shape is not None and not p.pn.startswith("KO-")]


def section_items(parts, cut_y=0.0, keep="back"):
    """Every part cut by the plane y = cut_y; keep='back' keeps y > cut_y (look at it from azim -90)."""
    import renders_simple as R
    from lib import box
    half = box(-400, 400, cut_y, 400, -200, 200) if keep == "back" else box(-400, 400, -400, cut_y, -200, 200)
    out = []
    for p in parts:
        if p.shape is None or p.pn.startswith("KO-"):
            continue
        try:
            x = p.shape.intersect(half)
            if x.Volume() > 1e-6:
                out.append((x, R.colour(p)))
        except Exception as e:  # noqa
            print("  section: %s %s skipped (%s)" % (p.pn, p.name, e))
    return out


def picture(its, path, elev, azim, title, centre=None, half_w=None, aspect=0.75, tol=0.03, ang=0.08, size=(12, 9), below=False):
    """One shaded picture. centre + half_w frame a close-up; without them the picture fits everything.
    below=True lights the scene from below (for views with a negative elev)."""
    import renders_simple as R
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    kw = {}
    if centre is not None and half_w is not None:
        kw["xlim"], kw["ylim"] = R.frame(elev, azim, centre, half_w, aspect)
    if below:
        kw["light_from"] = [0.3, -0.4, -0.85]
    return R.draw(its, path, elev, azim, title, size=size, tol=tol, ang=ang, **kw)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] != "roundtrip":
        print(__doc__)
        sys.exit(0)
    only = None
    if "--pn" in a:
        i = a.index("--pn")
        only = set(a[i + 1].split(","))
        a = a[:i] + a[i + 2:]
    ps, _ = build(a[1:] or None)
    if only:
        ps = [p for p in ps if p.pn in only]
    rows = roundtrip(ps)
    sys.exit(1 if any(not r[-1] for r in rows) else 0)
