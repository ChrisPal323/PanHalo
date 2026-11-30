"""R4 head, USB-C port: what can be seen through the open port (cover out, no plug)?

Mock-up solids of the r4 shapes this definition changes (the cap's wall with its opening, the base's closed shroud with
the socket's window) are put together with the r3 solids of everything else (head board with every part, pack, wires,
base without its r3 port surround, plate, spacers). From eye points all round the port, lines of sight are cast through
the opening; the first solid each line meets is recorded. Only the cap, the shroud and the socket J4 may be met.
A torch shines along the same lines (the light source is beside the eye), so one table serves both.

Run:  cd proto/docs/r4/head && python3 port_raycast.py        (about 2 minutes; writes port_raycast_results.txt)
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD)
os.chdir(CAD)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

# ---------------------------------------------------------------- the definition's numbers (section B, parameter block)
R_OUT, R_BORE = 40.0, 38.5           # cap wall
Z_CAP = (37.0, 54.6)
Z_PLATE = 53.6
OPEN_W, OPEN_H, ZC = 13.2, 7.3, 49.25   # opening for the plug's body (12.35 x 6.5 + 0.4 a side), centred on the socket
SHELL_W, SHELL_Z = 8.94, (47.59, 50.90)
WIN_CLEAR = 0.15                     # shroud window to the socket's shell, each side and below
R_SHROUD = 38.2                      # shroud's front face (0.3 inside the cap's bore)
R_BROW_IN = 37.45                    # shroud's upper band stands 0.15 in front of the board's edge (r 37.3)
X_SHROUD = 9.0                       # half width of the shroud
Z_SHROUD = (38.5, 53.3)            # the block stands on the base floor: a block that starts at z 44 lets the strap notch show the pack (first run)
Y_BACK = 28.0                        # back web y 28.0 to 29.0: the socket's rear (y 30.6) is at 29.4 while the board is lowered 1.2 forward
Y_BLOCK = 34.5                       # back of the front block: 0.55 in front of D20 and U5 under the board
NOTCH = (4.4, 2.5)                   # strap notch under the opening: width, depth below the opening's lower edge


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate(V(x0, y0, z0)).val()


def cyl(r, z0, z1):
    return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate(V(0, 0, z0)).val()


def stadium_y(w, h, y0, y1, zc):
    """Stadium (w wide, h tall, round ends) extruded along y."""
    s = cq.Workplane("XZ").workplane(offset=-y1).center(0, zc).slot2D(w, h).extrude(y1 - y0).val()
    return s


def cap_mock():
    prof = [(0, 53.6), (37.39, 53.6), (38.5, 52.49), (38.5, 37.0), (40.0, 37.0), (40.0, 52.4), (37.8, 54.6), (0, 54.6)]
    body = cq.Workplane("XZ").polyline(prof).close().revolve(360, (0, 0, 0), (0, 1, 0)).val()
    body = body.cut(stadium_y(OPEN_W, OPEN_H, 36.0, 42.0, ZC))
    zb = ZC - OPEN_H / 2
    body = body.cut(box(-NOTCH[0] / 2, NOTCH[0] / 2, 36.0, 42.0, zb - NOTCH[1], zb + 0.5))
    return body


def shroud_mock(with_brow=True):
    """The base's port shroud. A block in front of the board's underside parts (it starts at y 34.5: the diode D20 and the
    chip U5 end at y 33.95) with a front face on r 38.2; behind it two cheeks, a shelf and a back web round the socket's
    shell (as r3); a channel for the shell, open upward for the board that comes down; an upper band in front of the
    board's edge, with the brow that closes the window's top (the board is slid 1.2 mm back into it)."""
    keep = cyl(R_SHROUD, 30, 60)
    half = SHELL_W / 2 + WIN_CLEAR
    blk = box(-X_SHROUD, X_SHROUD, Y_BLOCK, 40.0, Z_SHROUD[0], 50.9).intersect(keep)
    for sgn in (1, -1):
        x0, x1 = sorted((sgn * half, sgn * (half + 1.0)))
        blk = blk.fuse(box(x0, x1, Y_BACK, Y_BLOCK + 0.1, Z_SHROUD[0], 50.5))                 # cheeks
    blk = blk.fuse(box(-half - 1.0, half + 1.0, Y_BACK, Y_BACK + 1.0, Z_SHROUD[0], 50.85))    # back web
    blk = blk.fuse(box(-half - 1.0, half + 1.0, Y_BACK, Y_BLOCK + 0.1, SHELL_Z[0] - WIN_CLEAR - 1.0, SHELL_Z[0] - WIN_CLEAR))   # shelf under the shell
    blk = blk.cut(box(-half, half, Y_BACK + 1.0, 40.0, SHELL_Z[0] - WIN_CLEAR, 51.0))          # channel and window
    band = box(-X_SHROUD, X_SHROUD, 30.0, 40.0, 50.9, Z_SHROUD[1]).intersect(keep).cut(cyl(R_BROW_IN, 30, 60))
    if not with_brow:
        band = band.cut(box(-half, half, 30.0, 40.0, 50.0, 60.0))
    return blk.fuse(band)


def tris_of(shape, tol=0.03):
    vs, ts = shape.tessellate(tol)
    v = np.array([[p.x, p.y, p.z] for p in vs])
    t = np.array(ts, dtype=int)
    return v[t]                                                                              # (n, 3, 3)


def first_hits_parallel(dvec, xs, zs, y_plane, tri, owner):
    """Parallel lines of sight along dvec through the grid (xs, zs) on the plane y = y_plane: a depth buffer.
    Every triangle is projected along dvec onto the plane; for each grid point inside it the distance along the line is
    compared with the smallest so far. Returns the owner index of the first triangle on each line (-1: none)."""
    t = (tri[:, :, 1] - y_plane) / dvec[1]                       # distance along the line from the plane to each corner
    px = tri[:, :, 0] - t * dvec[0]
    pz = tri[:, :, 2] - t * dvec[2]
    keep = (t.max(axis=1) > 0) & (px.max(axis=1) >= xs[0]) & (px.min(axis=1) <= xs[-1]) & (pz.max(axis=1) >= zs[0]) & (pz.min(axis=1) <= zs[-1])
    depth = np.full((len(zs), len(xs)), np.inf)
    own = np.full((len(zs), len(xs)), -1)
    dx, dz = xs[1] - xs[0], zs[1] - zs[0]
    for k in np.where(keep)[0]:
        x, z, tt = px[k], pz[k], t[k]
        i0, i1 = max(0, int(np.ceil((x.min() - xs[0]) / dx))), min(len(xs) - 1, int(np.floor((x.max() - xs[0]) / dx)))
        j0, j1 = max(0, int(np.ceil((z.min() - zs[0]) / dz))), min(len(zs) - 1, int(np.floor((z.max() - zs[0]) / dz)))
        if i1 < i0 or j1 < j0:
            continue
        gx, gz = np.meshgrid(xs[i0:i1 + 1], zs[j0:j1 + 1])
        den = (z[1] - z[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (z[0] - z[2])
        if abs(den) < 1e-12:
            continue
        l0 = ((z[1] - z[2]) * (gx - x[2]) + (x[2] - x[1]) * (gz - z[2])) / den
        l1 = ((z[2] - z[0]) * (gx - x[2]) + (x[0] - x[2]) * (gz - z[2])) / den
        l2 = 1 - l0 - l1
        d = l0 * tt[0] + l1 * tt[1] + l2 * tt[2]
        sub = depth[j0:j1 + 1, i0:i1 + 1]
        m = (l0 >= -1e-9) & (l1 >= -1e-9) & (l2 >= -1e-9) & (d > 1e-6) & (d < sub)
        if m.any():
            sub[m] = d[m]
            own[j0:j1 + 1, i0:i1 + 1][m] = owner[k]
    return own.ravel(), depth.ravel()


def main():
    import assembly
    parts, D, _ = assembly.build(verbose=False, only=["puck_top", "puck_head", "harness", "boards"])
    solids = []                                                   # (label, class, shape)
    skip = {"M-G02", "M-G07", "M-G06", "M-G03", "BP-59"}         # r3 cap, cover, light arcs, button cap, cap screws and nuts: replaced in r4
    port_zone = box(-9.6, 9.6, 28.0, 41.0, 38.6, 54.0)
    for p in parts:
        s = p.shape.val() if hasattr(p.shape, "val") else p.shape
        if p.pn in skip:
            continue
        if p.pn == "M-E01":
            for sub in p.subs:
                nm = sub["name"] if isinstance(sub, dict) else str(sub)
                sh = sub["shape"]
                sh = sh.val() if hasattr(sh, "val") else sh
                if "J4" in nm:
                    solids.append(("socket J4", "ok", sh))
                elif "board" in nm:
                    solids.append(("head board (bare board)", "bad", sh))
                else:
                    solids.append(("board part " + nm.split()[0].replace("E1-", ""), "bad", sh))
            continue
        if p.pn == "M-G01":
            s = s.cut(port_zone)                                 # the r3 port surround goes; the r4 shroud takes its place
            solids.append(("head base M-G01 (r3 shape, port surround removed)", "ok-base", s))
            continue
        solids.append(("%s %s" % (p.pn, p.name), "bad", s))
    results = {}
    for variant in ("r4 closed shroud with brow (decided)", "open-top shroud without brow (for comparison)"):
        sol = list(solids)
        sol.append(("cap M-G02 (r4 mock-up)", "ok", cap_mock()))
        sol.append(("shroud of M-G01 (r4 mock-up)", "ok", shroud_mock(with_brow=variant.startswith("r4"))))
        tri, owner = [], []
        lo, hi = np.array([-45.0, -45.0, 30.0]), np.array([45.0, 41.0, 56.0])      # only what lies near the port matters
        for i, (lab, cls, sh) in enumerate(sol):
            t = tris_of(sh)
            c = t.mean(axis=1)
            m = ((c > lo) & (c < hi)).all(axis=1)
            tri.append(t[m])
            owner.append(np.full(int(m.sum()), i))
        tri, owner = np.concatenate(tri), np.concatenate(owner)
        # targets: a grid over the opening and the strap notch, on the plane y = 40.2 just outside the head
        xs = np.arange(-OPEN_W / 2 - 0.3, OPEN_W / 2 + 0.31, 0.2)
        zs = np.arange(ZC - OPEN_H / 2 - NOTCH[1] - 0.3, ZC + OPEN_H / 2 + 0.31, 0.2)
        gx, gz = np.meshgrid(xs, zs)
        tg = np.stack([gx.ravel(), np.full(gx.size, 40.2), gz.ravel()], axis=1)
        rows = []
        for az in (0, 30, -30, 60, -60):
            for el in (0, 30, -30, 60, -60):
                a, e = math.radians(az), math.radians(el)
                dvec = -np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)])   # from the eye toward the port
                o, t = first_hits_parallel(dvec, xs, zs, 40.2, tri, owner)      # parallel lines (an eye 300 mm away sees within 1.5 degrees of them)
                counts = {}
                u = np.linspace(0.0, 90.0, 1801)
                for i, k in enumerate(o):
                    if k < 0:                                       # met nothing: does the line pass through the head's outline at all?
                        pts = tg[i][None, :] + u[:, None] * dvec[None, :]
                        rr = np.hypot(pts[:, 0], pts[:, 1])
                        inside = (rr <= 40.0) & (pts[:, 2] >= 37.0) & (pts[:, 2] <= 54.6) & (rr + pts[:, 2] <= 92.4)
                        deep = inside & (rr < R_BORE)                # inside the bore: then something must have been met
                        lab = ("NOTHING although the line enters the head (error)" if deep.any() else
                               "sky: the line only clips the opening's bite in the chamfer" if inside.any() else
                               "sky: the line passes over or beside the head")
                    else:
                        lab = sol[k][0]
                    counts[lab] = counts.get(lab, 0) + 1
                rows.append((az, el, counts))
        results[variant] = rows
        allowed = lambda lab: lab.startswith("cap ") or lab.startswith("shroud") or lab.startswith("socket") or lab.startswith("head base") or lab.startswith("sky")  # noqa  (the base is black nylon too)
        tot, bad = {}, {}
        for az, el, counts in rows:
            for lab, n in counts.items():
                tot[lab] = tot.get(lab, 0) + n
                if not allowed(lab):
                    bad.setdefault(lab, []).append((az, el, n))
        nall = sum(tot.values())
        lines = ["", "VARIANT: " + variant, "lines of sight: %d (25 eye directions x %d points, grid 0.2 mm over the opening and the strap notch)" % (nall, len(tg))]
        for lab, n in sorted(tot.items(), key=lambda kv: -kv[1]):
            lines.append("  %-58s %7d  %6.2f %%  %s" % (lab, n, 100.0 * n / nall, "allowed" if allowed(lab) else "NOT ALLOWED"))
        if bad:
            for lab, lst in bad.items():
                lines.append("  where '%s' is seen (side angle, up angle, lines): %s" % (lab, ", ".join("(%d, %d, %d)" % x for x in lst[:12])))
        else:
            lines.append("  RESULT: only the cap, the shroud, the black base and the socket are met. PASS")
        print("\n".join(lines))
        sys.stdout.flush()
        with open(os.path.join(HERE, "port_raycast_results.txt"), "a" if variant.startswith("open") else "w") as f:
            f.write("\n".join(lines) + "\n")
    return results


if __name__ == "__main__":
    main()
