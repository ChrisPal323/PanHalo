#!/usr/bin/env python3
"""Envelope 3D models for lib/3d (host Python with CadQuery). KiCad places a model with model X = footprint X,
model Y = -footprint Y, Z up from the board face. Envelopes are for height and fit checks only."""
import os
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "lib", "3d")


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def rgf():
    """MCF8316A RGF0040E: 5.0 x 7.0 x 1.0 mm max [DS]; pin-1 dimple at footprint (-1.8, -2.8) -> model (-1.8, +2.8)."""
    b = box(-2.5, 2.5, -3.5, 3.5, 0, 0.9)
    return b.cut(cq.Workplane("XY").circle(0.3).extrude(0.2).translate((-1.8, 2.8, 0.8)))


def wago453():
    """WAGO 2060-453: 13.1 (x, wire entry at +x) x 11.9 x 4.5 mm [R8]; wire openings 1.6 x 1.6 at the +x face."""
    b = box(-6.55, 6.55, -5.95, 5.95, 0, 4.5)
    for y in (-4.0, 0.0, 4.0):
        b = b.cut(box(4.5, 6.6, y - 0.8, y + 0.8, 1.2, 2.8))
    return b


for name, fn in (("MCF8316A_RGF0040E_envelope", rgf), ("WAGO_2060-453_envelope", wago453)):
    cq.exporters.export(fn(), os.path.join(D, name + ".step"))
    print("wrote", name)
