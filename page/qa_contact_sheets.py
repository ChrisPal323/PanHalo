#!/usr/bin/env python3
"""Tile the QA section close-ups into contact sheets (one image per view), at most 1800 px wide.

Usage: python3 /home/user/panhalo/page/qa_contact_sheets.py
Reads qa/<view>-sec-NN.jpg written by qa_shoot.js and writes qa/contact_sheet_<view>.png for
desktop-light, desktop-dark and phone-light. Sections run in reading order down each column; the column
breaks are chosen so the columns come out about the same height.
"""
import glob
import os

from PIL import Image, ImageDraw, ImageFont

QA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qa")
MAX_W = 1800
GAP = 16
HEAD = 26
SHEETS = {"desktop-light": ("contact_sheet_desktop_light.png", "#f3efe6", "#1c1b18", 2.4),
          "desktop-dark": ("contact_sheet_desktop_dark.png", "#151412", "#ede7db", 2.4),
          "phone-light": ("contact_sheet_phone_light.png", "#f3efe6", "#1c1b18", 4.2)}   # phone: taller sheet, larger tiles
TITLES = ["PanHalo V2", "What you are looking at", "How the air moves", "Turn it around", "Will it fit, is it too tall",
          "What comes apart", "Fan, filter and noise", "Button, ring and battery", "Heat", "What it costs",
          "Build the first one", "What is proven", "Files"]


def font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def partition(heights, k):
    """Split the ordered heights into k runs, minimising the tallest run (linear partition)."""
    n = len(heights)
    pre = [0]
    for h in heights:
        pre.append(pre[-1] + h)
    INF = float("inf")
    best = [[INF] * (n + 1) for _ in range(k + 1)]
    cut = [[0] * (n + 1) for _ in range(k + 1)]
    best[0][0] = 0
    for j in range(1, k + 1):
        for i in range(1, n + 1):
            for m in range(j - 1, i):
                v = max(best[j - 1][m], pre[i] - pre[m])
                if v < best[j][i]:
                    best[j][i], cut[j][i] = v, m
    runs, i = [], n
    for j in range(k, 0, -1):
        m = cut[j][i]
        runs.append(list(range(m, i)))
        i = m
    return [r for r in reversed(runs) if r]


def sheet(view, out, bg, ink, ratio):
    files = sorted(glob.glob(os.path.join(QA, view + "-sec-*.jpg")))
    if not files:
        print("no section shots for", view)
        return
    ims = [Image.open(f).convert("RGB") for f in files]
    src_w = max(i.width for i in ims)
    best = None
    for cols in range(2, 11):                     # pick the column count that keeps the sheet near the target height:width
        tile_w = (MAX_W - GAP * (cols + 1)) // cols
        scale = min(1.0, tile_w / src_w)
        hs = [round(i.height * scale) + HEAD + GAP for i in ims]
        runs = partition(hs, cols)
        height = max(sum(hs[i] for i in r) for r in runs) + GAP
        score = abs(height / MAX_W - ratio) + (0.5 if scale < 0.45 else 0)
        if best is None or score < best[0]:
            best = (score, cols, tile_w, scale, runs, height)
    _, cols, tile_w, scale, runs, height = best
    W = GAP + cols * (tile_w + GAP)
    canvas = Image.new("RGB", (W, height), bg)
    d = ImageDraw.Draw(canvas)
    f = font(15)
    for c, run in enumerate(runs):
        x, y = GAP + c * (tile_w + GAP), GAP
        for i in run:
            n = int(os.path.basename(files[i]).split("-sec-")[1][:2])
            d.text((x, y + 4), "%02d  %s" % (n, TITLES[n - 1] if n <= len(TITLES) else ""), fill=ink, font=f)
            im = ims[i].resize((round(ims[i].width * scale), round(ims[i].height * scale)), Image.LANCZOS)
            canvas.paste(im, (x, y + HEAD))
            y += HEAD + im.height + GAP
    canvas.save(os.path.join(QA, out), optimize=True)
    print("%s: %d x %d, %d columns, scale %.2f" % (out, canvas.width, canvas.height, cols, scale))


if __name__ == "__main__":
    for view, (out, bg, ink, ratio) in SHEETS.items():
        sheet(view, out, bg, ink, ratio)
