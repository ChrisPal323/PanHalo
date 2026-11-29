#!/usr/bin/env python3
"""Labelled picture of a released board for its README: the release script's Gerber picture
(fab/plots/<name>_gerber_top.png, drawn by gerbv from the Gerbers themselves) with arrows and names.

    python3 label_picture.py <gerber_png> <board_w_mm> <board_h_mm> <labels.json> <out.png> [title]

labels.json: [[text, x_mm, y_mm, text_x_mm, text_y_mm], ...] in the board's fabrication frame (origin at the
outline's bottom-left corner, mm, y up), the frame of the placement file and the Gerbers.
The board's extent in the picture is found from the pixels (everything that is not gerbv's background colour).
"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

png, W, H, lab, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
title = sys.argv[6] if len(sys.argv) > 6 else ""
img = mpimg.imread(png)
rgb = img[:, :, :3]
bg = np.array([0x20, 0x20, 0x20]) / 255.0
mask = np.abs(rgb - bg).sum(axis=2) > 0.05
ys, xs = np.nonzero(mask)
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
sx, sy = (x1 - x0) / W, (y1 - y0) / H
ext = [-x0 / sx, (img.shape[1] - x0) / sx, (y1 - img.shape[0]) / sy + 0, y1 / sy]
fig, ax = plt.subplots(figsize=(10, 10 * H / W + 1.2) if W > H else (10, 10))
ax.imshow(img, extent=[-x0 / sx, (img.shape[1] - x0) / sx, -(img.shape[0] - y1) / sy, y1 / sy])
for text, x, y, tx, ty in json.load(open(lab)):
    ax.annotate(text, xy=(x, y), xytext=(tx, ty), color="black", fontsize=9,
                bbox=dict(boxstyle="round,pad=0.25", fc="#fff6c8", ec="#a08000", lw=0.6),
                arrowprops=dict(arrowstyle="->", color="#ffd000", lw=1.2))
ax.set_xlim(-8, W + 8)
ax.set_ylim(-8, H + 8)
ax.set_aspect("equal")
ax.set_xlabel("mm (fabrication frame: origin at the board outline's bottom-left corner)")
ax.set_title(title)
fig.savefig(out, dpi=110, bbox_inches="tight")
print("wrote", out)
