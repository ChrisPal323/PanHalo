"""rh_spokes.py: can the tray's plate pads (R4_head 4, head/mech_tray_pads.json) be joined to the tray's hoop by spokes
lying on the board (light-port C7 M-5: spokes 1.5 wide x 0.6 tall)? Raster search on the board's top face.
Run:  python3 proto/docs/r4/review/R4_head/rh_spokes.py   Writes rh_spokes.txt.
A spoke needs a free lane 1.5 wide with 0.3 to every component that stands taller than the spoke would let it pass:
every part on the top face is an obstacle (parts 0.35 to 1.5 tall; a 0.6 spoke cannot bridge over them with 0.3 to the plate)."""
import json, math, os
import numpy as np
from collections import deque
here = os.path.dirname(os.path.abspath(__file__))
parts = json.load(open(os.path.join(here, "../../head/mech_board_parts.json")))
pads = json.load(open(os.path.join(here, "../../head/mech_tray_pads.json")))
allpads = [tuple(p) for p in pads["pads"]] + [tuple(p) for p in pads.get("seat_pads", [])]
top = [p for p in parts if p["z"][1] > 51.95 and p["z"][0] > 51.85]
res = 0.1
xs = np.arange(-37.3, 37.3 + res, res); n = len(xs)
X, Y = np.meshgrid(xs, xs, indexing="ij"); R = np.hypot(X, Y)
out = []
def say(s): print(s); out.append(s)
for clear, half in ((0.3, 0.75), (0.3, 0.5)):
    free = R < 37.0
    m = clear + half                  # spoke centreline must stay this far from every part's box
    for p in top:
        x0, x1 = p["x"]; y0, y1 = p["y"]
        free &= ~((X > x0 - m) & (X < x1 + m) & (Y > y0 - m) & (Y < y1 + m))
    # start: the hoop, r 34.5 to 35.3 (light-port A2.2), wherever free
    start = free & (R > 34.5) & (R < 35.3)
    seen = np.zeros_like(free); q = deque()
    for i, j in zip(*np.nonzero(start)): seen[i, j] = True; q.append((i, j))
    while q:
        i, j = q.popleft()
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n and free[a, b] and not seen[a, b]:
                seen[a, b] = True; q.append((a, b))
    reach = 0; unreached = []
    for (px, py) in allpads:
        i = int(round((px + 37.3) / res)); j = int(round((py + 37.3) / res))
        # the spoke ends at the pad's edge (pad dia 2.0): look within 1.0 of the centre
        ok = False
        for di in range(-10, 11):
            for dj in range(-10, 11):
                a, b = i + di, j + dj
                if 0 <= a < n and 0 <= b < n and seen[a, b] and math.hypot(di, dj) * res <= 1.0: ok = True; break
            if ok: break
        reach += ok
        if not ok: unreached.append((px, py))
    say("spoke %.1f wide, %.1f clear of every part: %d of %d pads can be joined to the hoop; free area reached %.0f mm2"
        % (2 * half, clear, reach, len(allpads), seen.sum() * res * res))
    if unreached: say("   not reachable (first 12): %s" % unreached[:12])
say("top-face parts used as obstacles: %d" % len(top))
open(os.path.join(here, "rh_spokes.txt"), "w").write("\n".join(out) + "\n")
