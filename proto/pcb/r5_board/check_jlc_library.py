#!/usr/bin/env python3
"""JLC placement angles and centres: fits the library footprint of every LCSC number (EasyEDA, the library JLC's assembly uses) onto this
board's own pads and compares the result with the JLC_Rotation / JLC_Offset in the board file and with the released placement file.
Plain Python 3. First run needs the network (easyeda.com); answers are kept in R5_WORK/ee. Writes reports/jlc_library_check.txt.
Assumes that JLC turns and places a part by its library footprint's zero angle and origin; only JLC's own preview can confirm that.
Revision 4: for every part with two lands the distance between the land centres (pad pitch) is compared as well; it may differ by
0.5 at most. (The fit alone let a land with 0.7 less pitch pass.) This is the check for the new coil L3, C167838.
The lands, the footprint name, the LCSC number and JLC_Rotation of each part are now read from the board file itself, not from
the library file of that name and not from reports/board_info.json, so a land changed in the board file alone is seen too."""
import csv
import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
N = "P1_R5_board20"
WORK = os.path.join(os.environ.get("R5_WORK", "/tmp/claude-0/s/560774067880/scratchpad/pcb/route"), "ee")
os.makedirs(WORK, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, "..", "tools", "pcbway"))
from make_pcbway_files import board_footprints  # noqa: E402
fps, origin = board_footprints(f"{HERE}/{N}.kicad_pcb")


def board_lands(path):
    """{ref: {"fpid", "fields", "pads": {name: [(x, y)]}}} from the board file; pads in the footprint's own frame, y up"""
    text, out = open(path, encoding="utf-8").read(), {}
    for s in [m.start() for m in re.finditer(r"^\t\(footprint ", text, re.M)]:
        depth, j = 0, s + 1
        while True:
            depth += {"(": 1, ")": -1}.get(text[j], 0)
            if depth == 0:
                break
            j += 1
        b = text[s + 1:j + 1]
        pads = {}
        for m in re.finditer(r'\(pad "([^"]*)" \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+)', b):
            pads.setdefault(m[1], []).append((float(m[2]), -float(m[3])))
        out[re.search(r'\(property "Reference" "([^"]+)"', b)[1]] = {"fpid": re.match(r'\(footprint "([^"]+)"', b)[1], "pads": pads,
                                                                   "fields": dict(re.findall(r'\(property "([^"]+)" "([^"]*)"', b))}
    return out


lands = board_lands(f"{HERE}/{N}.kicad_pcb")
cpl_file = f"{HERE}/fab/{N}_cpl_jlc.csv"
cpl = {r["Designator"]: r for r in csv.DictReader(open(cpl_file))}


def lib(c):
    p = f"{WORK}/{c}.json"
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        subprocess.run(["curl", "-sS", "-m", "40", "-o", p, f"https://easyeda.com/api/products/{c}/components?version=6.4.19.5"], check=True)
    d = json.load(open(p))["result"]["packageDetail"]["dataStr"]
    ox, oy = float(d["head"]["x"]), float(d["head"]["y"])
    pads = {}
    for s in d["shape"]:
        q = s.split("~")
        if q[0] == "PAD":
            pads.setdefault(q[8], []).append(((float(q[2]) - ox) * 0.254, -(float(q[3]) - oy) * 0.254))
    return pads


def cen(v):
    return sum(a for a, _ in v) / len(v), sum(b for _, b in v) / len(v)


def fit(lp, bp, names):
    """library footprint turned by a (deg) and moved by t onto the board pads: [(rms, a, t)] sorted"""
    res = []
    A, B = [cen(lp[n]) for n in names], [cen(bp[n]) for n in names]
    for a in (0, 90, 180, 270):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        R = [(x * c - y * s, x * s + y * c) for x, y in A]
        t = cen([(q[0] - p[0], q[1] - p[1]) for p, q in zip(R, B)])
        res.append((math.sqrt(sum((p[0] + t[0] - q[0]) ** 2 + (p[1] + t[1] - q[1]) ** 2 for p, q in zip(R, B)) / len(R)), a, t))
    return sorted(res)


groups = {}
for ref in sorted(lands, key=lambda r: (re.sub(r"\d", "", r), int(re.sub(r"\D", "", r) or 0))):
    f = lands[ref]
    if f["fields"].get("LCSC") and ref in fps and ref in cpl:
        groups.setdefault((f["fields"]["LCSC"], f["fpid"]), []).append(dict(f, ref=ref))
out, bad = [], 0
for (c, fpid), fs in sorted(groups.items(), key=lambda q: q[1][0]["ref"]):
    lp, bp = lib(c), fs[0]["pads"]
    near = lambda u, v: sorted(u) == sorted(v) and all(len(u[n]) == len(v[n]) and all(math.dist(i, j) < 0.002 for i, j in zip(sorted(u[n]), sorted(v[n]))) for n in u)
    odd = [f["ref"] for f in fs if not near(f["pads"], bp)]
    if odd:
        out.append(f"FAIL  {c:10s} {odd[0]}: its lands differ from those of {fs[0]['ref']}, which has the same footprint name")
        bad += 1
    if c == "C318884":                             # switch: the library numbers the four legs 1 2 / 3 4, the board 1 1 / 2 2 (joined inside in pairs)
        lp = {"1": lp["1"] + lp["2"], "2": lp["3"] + lp["4"]}
    names = [n for n in bp if n in lp and n not in ("S1", "")]
    r = fit(lp, bp, names) if len(names) >= 2 else []
    if c == "C2906289":                            # socket: angle from the eight single leads, place from the two soldered legs (revision 4: the lands are 1.20 behind the legs, JLC's library has 1.22)
        legs = sorted(lp["0"], key=lambda q: -q[1])[:2]
        r = [(e, a, (cen(bp["S1"])[0] - cen(legs)[0], cen(bp["S1"])[1] - cen(legs)[1]) if a == 0 else t) for e, a, t in r]
    polar = not re.match(r"^(R|C|F|L|RT)\d", fs[0]["ref"])
    refs = [f["ref"] for f in fs]
    if not r:
        out.append(f"?     {c:10s} {refs[0]}: pad names do not match: library {sorted(lp)[:20]}, board {sorted(bp)[:20]}")
        bad += 1
        continue
    e, a, t = r[0]
    if not polar:                                  # two-pad parts without polarity may lie either way round
        e, a, t = min(r, key=lambda q: (q[0] > r[0][0] + 0.05, q[1]))
    pitch = ""
    if sorted(bp) == ["1", "2"] and sorted(lp) == ["1", "2"] and len(bp["1"]) == len(bp["2"]) == len(lp["1"]) == len(lp["2"]) == 1:
        pl, pb = math.dist(lp["1"][0], lp["2"][0]), math.dist(bp["1"][0], bp["2"][0])
        pitch = f"; pad pitch library {pl:.2f}, board {pb:.2f}"
        if abs(pl - pb) > 0.5:
            out.append(f"FAIL  {c:10s} {refs[0]}: pad pitch of the board's land is {pb:.2f}, JLC's library has {pl:.2f}: wrong land for this part?")
            bad += 1
    for f in fs:
        have = float(f["fields"].get("JLC_Rotation") or 0) % 360
        p, q = fps[f["ref"]], cpl[f["ref"]]
        th = math.radians(p["rot"])
        X, Y = p["x"] + t[0] * math.cos(th) - t[1] * math.sin(th), p["y"] + t[0] * math.sin(th) + t[1] * math.cos(th)
        d = math.hypot(X - float(q["Mid X"]), Y - float(q["Mid Y"]))
        ang = (float(q["Rotation"]) - p["rot"] - a) % (360 if polar else 180)
        ang = min(ang, (360 if polar else 180) - ang)
        good = ang < 0.01 and d < 0.25 and e < 0.45
        bad += not good
        if f is fs[0] or not good:
            out.append(f"{'PASS' if good else 'FAIL'}  {c:10s} {refs[0] + (' ... ' + refs[-1] if len(refs) > 1 else ''):14s} needs +{a:g} (fit {e:.2f}, next best {min(x[0] for x in r if x[1] != a):.2f}), field {have:g}; "
                       f"library origin at ({t[0]:.2f}, {t[1]:.2f}) in the footprint; file is {d:.2f} away, angle off by {ang:g}" + pitch + ("" if f is fs[0] else f"  [{f['ref']}]"))
out.append(f"{sum(len(v) for v in groups.values())} parts, {len(groups)} part numbers, {bad} faults")
open(f"{HERE}/reports/jlc_library_check.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if bad else 0)
