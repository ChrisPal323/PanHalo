"""V-head: LP-15, the head board lowered 1.2 mm toward the cook onto the posts and slid back (0.1 mm steps), against the
base (posts, keys, rim wall, guide, shroud), the bolt, the pack, the wires; and lowered straight down at its final place
(what happens if the founder forgets the slide)."""
import cadquery as cq

import os  # noqa: E402
from vh_common import OUT  # noqa: E402
from vh_common import V, dist, index, load, log, vol

FN = "vh_slide.txt"
open(os.path.join(OUT, FN), "w").close()
idx = index()
K = {r["key"]: r for r in idx}
hb = K["M-E01:head-board"]
board = cq.Compound.makeCompound([load(k) for n, k in hb["sub_names"]])
base, bolt, pack = load("M-G01:head-base"), load("M-G09:latch-bolt"), load("BP-52:pack")
ins = load("BP-71:post-inserts")
obst = dict(base=base, bolt=bolt, pack=pack, inserts=ins)
log(FN, "board lowered from 6 mm above, 1.2 mm toward the cook (-y), then slid back in +y")
for dz in (6.0, 3.0, 2.0, 1.0, 0.5, 0.2, 0.0):
    b = board.translate(V(0, -1.2, dz))
    log(FN, "  dz %.1f, y -1.2: %s" % (dz, ", ".join("%s %.3f" % (k, vol(b, o)) for k, o in obst.items())))
for i in range(12, -1, -1):
    y = -0.1 * i
    b = board.translate(V(0, y, 0))
    log(FN, "  seated, y %.1f: %s" % (y, ", ".join("%s %.3f" % (k, vol(b, o)) for k, o in obst.items())))
log(FN, "  seated, y 0: smallest distance board to base %.3f, to bolt %.3f, to pack %.3f" % (dist(board, base), dist(board, bolt), dist(board, pack)))
log(FN, "board lowered straight down at its final place (no slide):")
for dz in (3.0, 2.0, 1.0, 0.5, 0.0):
    b = board.translate(V(0, 0, dz))
    log(FN, "  dz %.1f: base %.3f" % (dz, vol(b, base)))
log(FN, "board pushed further back than its place (stop on the band):")
for y in (0.05, 0.1, 0.15, 0.2):
    log(FN, "  y +%.2f: base %.3f" % (y, vol(board.translate(V(0, y, 0)), base)))
