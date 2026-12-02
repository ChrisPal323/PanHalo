"""P-tools check: the fit test's ring screwed along the bolt over the WHOLE path (entry at the bolt's top to seated), own stepping,
nominal and with the bolt's thread profile moved 0.212 out in radius (= flanks 0.15 fat), on the solids of fdm/out/brep.
run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/out/check_tools/c2_thread.py STEP_DEG [fat]"
"""
import os
import sys
import time

P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa
from cadquery import Vector as V  # noqa
from lib import box, common_volume, min_distance, rot  # noqa

B = os.path.join(P1, "fdm", "out", "brep")
t0 = time.time()
step = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0
fat = "fat" in sys.argv
bolt = cq.Shape.importBrep(os.path.join(B, "M-X20a_fit-test-bolt.brep"))
rng = cq.Shape.importBrep(os.path.join(B, "M-X20b_fit-test-ring.brep"))
print("bolt bb", bolt.BoundingBox().zmin, bolt.BoundingBox().zmax, " ring bb", rng.BoundingBox().zmin, rng.BoundingBox().zmax, flush=True)
if fat:
    import fdm.pkg_hubnut as H
    from fdm.tools import RULES
    TH = RULES["thread"]
    g = 0.15 * 2 ** 0.5           # 0.212: a 45 deg flank 0.15 fat on its normal
    # bolt thread zone only, profile moved out by g (major 30 + 2g, same depth), as the bolt is built (no lead-in: worst)
    bolt = H.thread_ring(30.0 + 2 * g, TH["pitch"], TH["depth"], TH["flat"], 3.0, 11.4, wall=15.0 + g - 1.0 - 8.0, lead_in=False)
    if "both" in sys.argv:
        # ring profile also moved in by g: radial gap 0.50 - 2g relative to the fat bolt's ... keep the ring nominal piece but
        # move the bolt out by 2g instead (same relative geometry on the flanks)
        bolt = H.thread_ring(30.0 + 4 * g, TH["pitch"], TH["depth"], TH["flat"], 3.0, 11.4, wall=15.0 + 2 * g - 1.0 - 8.0, lead_in=False)
    print("fat bolt built %.0f s" % (time.time() - t0), flush=True)
# sanity: the wrong hand must collide
print("check of the hand: +30 deg with -0.25 (wrong way) overlap %.3f" % common_volume(bolt, rot(rng, 30.0).translate(V(0, 0, -0.25))), flush=True)
p = 3.0
n = int(round(3.3 * 360 / step))
worst_v, worst_at = 0.0, None
dmin = 99.0
for k in range(n + 1):
    a = step * k
    dz = p * a / 360.0
    r_k = rot(rng, a).translate(V(0, 0, dz))
    v = common_volume(bolt, r_k)
    if v > worst_v:
        worst_v, worst_at = v, (a, dz)
    if k % max(1, int(60 / step)) == 0 or v > 1e-3:
        d = min_distance(bolt, r_k)
        dmin = min(dmin, d)
        print("a %6.1f dz %5.2f ring z %5.2f..%5.2f overlap %.4f dist %.3f  (%.0f s)" % (a, dz, 3.2 + dz, 9.6 + dz, v, d, time.time() - t0), flush=True)
print("RESULT step %.1f deg fat=%s both=%s: %d steps, worst overlap %.4f at %s, min dist sampled %.3f, %.0f s" % (step, fat, "both" in sys.argv, n + 1, worst_v, worst_at, dmin, time.time() - t0))
