"""V-head: bending sections of the head base M-G01 for a lift on the foot (slab method: area of 0.25 mm strips of a 0.05 mm
slab, then centroid, I, W). Lift case: 22.5 N per hand (45 N, two hands, brief 10.17 load) at r 39.4 on the pack side (0 deg),
where the rim wall is open; the base is held by its four M3 screws at (+-16, +-26.5)."""
import os  # noqa
from vh_common import OUT, box, load, log  # noqa
FN = "vh_base_bend.txt"
open(os.path.join(OUT, FN), "w").close()
base = load("M-G01:head-base")
for x0 in (18.0, 22.0, 26.0, 30.0, 34.0, -22.0):
    sl = base.intersect(box(x0, x0 + 0.05, -45, 45, 30, 60))
    strips = []
    for i in range(0, 64):
        z0 = 36.4 + 0.25 * i
        v = sl.intersect(box(x0 - 1, x0 + 1, -45, 45, z0, z0 + 0.25)).Volume() / 0.05
        if v > 1e-6:
            strips.append((z0 + 0.125, v))
    A = sum(a for z, a in strips)
    zc = sum(z * a for z, a in strips) / A
    I = sum(a * ((z - zc) ** 2 + 0.25 ** 2 / 12) for z, a in strips)
    ztop = max(z for z, a in strips) + 0.125
    zbot = min(z for z, a in strips) - 0.125
    arm = 39.4 - x0 if x0 > 0 else None
    M = 22.5 * arm if arm else None
    s = ("  M %.0f N mm -> stress top %.1f / bottom %.1f MPa" % (M, M * (ztop - zc) / I, M * (zc - zbot) / I)) if M else ""
    log(FN, "x %.1f: area %.1f mm2, centroid z %.2f, I %.0f mm4, fibres z %.2f..%.2f%s" % (x0, A, zc, I, zbot, ztop, s))
