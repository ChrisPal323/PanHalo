"""V-joint independent check: fresh-air sections on the solids. Cylinder sections r 42 to 60 from the floor (hub or glass top)
to z 10.19 under the deck, net of every solid; under-deck gap at r 42.05 all round; annulus entry and hub annulus.
    python3 proto/docs/r4/check/joint/vj_flow.py -> vj_flow.txt"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import common_volume, ring  # noqa
from params import P  # noqa
import r4_checks_joint as RJ  # noqa
J = P["r4_joint"]
L = []
def out(s):
    print(s, flush=True); L.append(s); open(os.path.join(OUT, "vj_flow.txt"), "w").write("\n".join(L) + "\n")
parts, _ = build_retry(["lid_hub_nut", "puck_drum", "lid_glass", "lid_cartridge"])
pn = {}
for p in parts:
    pn.setdefault(p.pn, p)
hub, drum, glass, g1, nut, slv = (pn[k].shape for k in ("M-H01", "M-FW01", "M-D01", "G1", "M-H02", "M-F02"))
def floor(r, a=15.0):
    zs = [iv[1] for iv in RJ.probe_z(glass, r, a)] + [iv[1] for iv in RJ.probe_z(hub, r, a) if iv[1] < 5.0]
    return max(zs) if zs else -6.0
rows = []
for r in (42.05, 43.0, 44.0, 45.0, 46.0, 47.0, 48.0, 49.0, 50.0, 51.0, 52.0, 53.0, 53.9, 54.5, 55.0, 55.5, 56.0, 56.5, 57.0, 57.5, 58.0, 58.5, 59.0, 59.5, 59.9):
    zlo = floor(r) + 1e-3
    shell = ring(r - 0.01, r + 0.01, zlo, 10.19)
    solid = sum(common_volume(shell, s) for s in (hub, drum, g1, nut, slv, glass))
    free = (shell.Volume() - solid) / 0.02 / 100.0
    rows.append((r, free))
    out("cylinder r %.2f, from z %.2f to 10.19: gross %.2f cm2, free %.2f cm2" % (r, zlo, shell.Volume() / 0.02 / 100, free))
mn = min(rows, key=lambda x: x[1])
out("smallest cylinder section r 42-60: %.2f cm2 at r %.2f (named under-deck r 42: 17.15; under-skirt throat 18.47)" % (mn[1], mn[0]))
hs = []
for k in range(0, 360, 10):
    dk = [iv for iv in RJ.probe_z(drum, 42.05, float(k)) if iv[0] > 5]
    ht = [iv for iv in RJ.probe_z(hub, 42.05, float(k)) if iv[1] < 5]
    if dk and ht:
        hs.append(dk[0][0] - ht[-1][1])
out("under-deck gap at r 42.05, %d angles: min %.3f max %.3f -> 2 pi r h %.2f cm2" % (len(hs), min(hs), max(hs), 2 * math.pi * 42.05 * min(hs) / 100))
so = slv.intersect(ring(0, 60, -5, J["pilot"]["flange_z"][0] - 0.01)).BoundingBox()
out("pilot sleeve outer radius below its flange %.3f -> annulus entry pi(42^2 - r^2) = %.2f cm2" % (so.xmax, math.pi * (42 ** 2 - so.xmax ** 2) / 100))
for z in (-3.0, 0.5, 1.2, 2.5, 3.3):
    shell = ring(P["well_r"][0] - 0.6, 42.0, z - 0.01, z + 0.01)
    solid = sum(common_volume(shell, s) for s in (hub, slv, pn["M-C01"].shape))
    out("annulus r %.2f-42.0 at z %+.1f: free %.2f cm2 (hub, sleeve, cartridge cap removed)" % (P["well_r"][0] - 0.6, z, (shell.Volume() - solid) / 0.02 / 100))
out("done")
