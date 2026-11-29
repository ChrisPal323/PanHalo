"""PanHalo P1 - small geometry helpers of the upper lid's modules (puck_*.py)."""
import os
import sys
from math import degrees

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import box, cylinder, fuse_all, polar_xy, sector  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)


def ycyl(r, y0, y1, x, z):
    """Cylinder with its axis along y."""
    return cq.Solid.makeCylinder(r, y1 - y0, V(x, y0, z), V(0, 1, 0))


def stadium_y(w, h, y0, y1, zc, xc=0.0):
    """Stadium (two half rounds of dia h, w over all) in the x-z plane, extruded along y from y0 to y1."""
    a = (w - h) / 2.0
    return fuse_all(box(xc - a, xc + a, y0, y1, zc - h / 2, zc + h / 2), [ycyl(h / 2, y0, y1, xc - a, zc), ycyl(h / 2, y0, y1, xc + a, zc)])


def arc_slot(rc, w, deg_mid, length, z0, z1):
    """A slot along the circle of radius rc: w wide, 'length' long over its round ends."""
    half = degrees((length - w) / 2.0 / rc)
    s = sector(rc - w / 2, rc + w / 2, z0, z1, deg_mid, 2 * half)
    ends = [cylinder(w / 2, z0, z1, *polar_xy(rc, deg_mid + k * half)) for k in (-1, 1)]
    return fuse_all(s, ends)


def nut_slot(x, y, direction, af, z0, z1, length, bump=0.3):
    """Side-entry slot for a hex nut [fits class N]: pocket 'af' across flats (nut + 0.3); the nut slides in along the slot
    from 'direction' (deg, the way the slot opens) with two flats on the slot's walls, so one flat faces square to the slide.
    Returns (cutter, [two snap bumps to fuse back]): the bumps (0.3 proud, on both walls just behind the seated nut's
    shoulders) let the nut snap in and keep it from sliding back out before its screw is in."""
    hexa = cq.Workplane("XY").workplane(offset=z0).polygon(6, af / 0.8660254).extrude(z1 - z0).val()      # corners on the local x axis
    cut = fuse_all(hexa, [box(0.0, length, -af / 2, af / 2, z0, z1)])
    xb = 0.2887 * (af - 0.3) + 0.25 + bump                           # the nut's shoulder (flat end) + 0.25 play + the bump's radius
    bumps = [cylinder(bump, z0, z1, xb, s * af / 2) for s in (1, -1)]
    mv = lambda s: s.rotate(O, Z, direction).translate(V(x, y, 0))   # noqa: E731
    return mv(cut), [mv(b) for b in bumps]


def fuse_seq(base, others):
    """Fuse one by one and check each step (lib.fuse_all's one-shot fuse can return a 'valid' compound of the small tools
    alone when many touch one face: seen on the head cap's crush ribs). Raises if a step loses the body."""
    acc = base
    for o in others:
        r = acc.fuse(o)                                               # no clean() per step: it can spoil the shape it is called on
        if not r.isValid() or len(r.Solids()) > len(acc.Solids()) + len(o.Solids()) or r.Volume() < acc.Volume() - 1e-3:
            raise RuntimeError("fuse_seq: a step lost the body (valid %s, %d solids, %.2f mm3 from %.2f)" % (r.isValid(), len(r.Solids()), r.Volume(), acc.Volume()))
        acc = r
    try:
        c = acc.copy().clean()
        if c.isValid() and len(c.Solids()) == len(acc.Solids()) and abs(c.Volume() - acc.Volume()) < 1e-3:
            return c
    except Exception:  # noqa
        pass
    return acc
