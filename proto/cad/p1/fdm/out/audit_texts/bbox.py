"""T-texts scratch: z ranges of assembled printed parts (to word the assembly postures)."""
import cadquery as cq, glob, os
for f in sorted(glob.glob("fdm/out/brep/*.brep")):
    n = os.path.basename(f)
    if not any(k in n for k in ("M-T01", "M-FW02", "M-T02", "M-FW01", "M-H01", "M-D0", "M-H02", "M-C01", "M-K01", "M-G01")):
        continue
    s = cq.importers.importBrep(f)
    b = s.val().BoundingBox()
    print("%-40s x %7.1f %7.1f  z %7.2f %7.2f" % (n, b.xmin, b.xmax, b.zmin, b.zmax))
