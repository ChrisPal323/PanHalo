#!/usr/bin/env python3
"""3D envelope of the USB socket (host Python with CadQuery). All other parts have a model already.
Model X = footprint X, model Y = -footprint Y, Z up from the board's top face. From the maker's drawing (C2906289):
shell 8.94 x 6.50 x 3.16, bottom 0.80 below the board's top; opening 8.34 x 2.56; tongue 6.69 x 0.70, 4.45 deep;
pegs 11.24 apart reaching 0.80 (tips 1.0 per drawing) down; 16 leads 0.20 wide reaching 0.70 behind the shell."""
import os
import cadquery as cq

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib", "3d", "USB_C_SHOUHAN_16P_CB0.8.step")
Z0, H, W, L = -0.80, 3.16, 8.94, 6.50
zc = Z0 + H / 2


def slot(w, h, y0, d):                       # stadium section w x h in XZ, from y0 going +d in y
    r = h / 2 - 0.001
    b = cq.Workplane("XY").box(w, d, h, centered=(True, False, True)).edges("|Y").fillet(r)
    return b.translate((0, y0, zc))


b = slot(W, H, 0, L).cut(slot(8.34, 2.56, -0.01, 4.61))
b = b.union(cq.Workplane("XY").box(6.69, 4.55, 0.70, centered=(True, False, True)).translate((0, 0.15, zc)))
for sx in (-1, 1):
    for y, w in ((2.10, 1.20), (6.10, 0.80)):
        arm = cq.Workplane("XY").box(1.35, w, 0.2, centered=(True, True, False)).translate((sx * 5.045, y, 0.15))
        leg = cq.Workplane("XY").box(0.2, w, 1.35, centered=(True, True, False)).translate((sx * 5.62, y, -1.0))
        b = b.union(arm).union(leg)
for x in (-3.325, -3.075, -2.525, -2.275, -1.75, -1.25, -0.75, -0.25, 0.25, 0.75, 1.25, 1.75, 2.275, 2.525, 3.075, 3.325):
    b = b.union(cq.Workplane("XY").box(0.2, 0.75, 0.15, centered=(True, False, False)).translate((x, L - 0.05, 0.0)))
cq.exporters.export(b, OUT)
bb = b.val().BoundingBox()
print("USB socket x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f, solids %d" % (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax, b.solids().size()))
