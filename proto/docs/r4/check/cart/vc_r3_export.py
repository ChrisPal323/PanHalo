"""V-cart independent check: export the r3 lower-lid parts (cap, basket, frame, pack, carbon, ...) as BREP files, built from a
git worktree of the r3 hand-off commit, so that r4 can be compared with r3 by boolean differences and the same flow method.

    python3 vc_r3_export.py <worktree's proto/cad/p1> <out dir>
Run by vc_measure.py; reads nothing from the working tree's model.
"""
import os
import sys

src, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, src)
os.chdir(src)
os.makedirs(out, exist_ok=True)
import assembly  # noqa: E402

parts, derived, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"])
seen = {}
for p in parts:
    if p.shape is None:
        continue
    k = "%s__%s" % (p.pn, p.name)
    p.shape.exportBrep(os.path.join(out, k + ".brep"))
    seen[k] = p.shape.Volume()
open(os.path.join(out, "index.txt"), "w").write("\n".join("%s %.3f" % kv for kv in sorted(seen.items())) + "\n")
print("r3 parts exported:", len(seen))
