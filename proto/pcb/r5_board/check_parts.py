#!/usr/bin/env python3
"""Every part: footprint file exists, its pad numbers equal the symbol's pin numbers, its 3D model file exists, its height
above the board. Writes the parts list BOM_draft.csv. Host Python (CadQuery reads the STEP files; needs the KiCad chroot)."""
import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.sexp import load, find, find_all  # noqa: E402
import cadquery as cq  # noqa: E402

SHARE = "/opt/kicad9-root/usr/share/kicad"
LIMIT = 2.7
n = load(os.path.join(HERE, "P1_R5_board20.net"))
pins = {}
for net in find_all(find(n, "nets"), "net"):
    for x in find_all(net, "node"):
        pins.setdefault(str(find(x, "ref")[1]), set()).add(str(find(x, "pin")[1]))
bad, groups, zmax = [], {}, {}


def top(path, rot, off):
    k = (path, tuple(rot), tuple(off))
    if k not in zmax:
        s = cq.importers.importStep(path)
        for ax, r in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), rot):
            if r:
                s = s.rotate((0, 0, 0), ax, -r)
        zmax[k] = max(v.BoundingBox().zmax for v in s.vals()) + off[2]
    return zmax[k]


for comp in find_all(find(n, "components"), "comp"):
    ref, val, fp = (str(find(comp, k)[1]) for k in ("ref", "value", "footprint"))
    f = {}
    for p in find_all(find(comp, "fields") or [], "field"):
        f[str(find(p, "name")[1])] = str(p[2]) if len(p) > 2 else ""
    lib, name = fp.split(":")
    path = os.path.join(HERE, "lib/p20.pretty" if lib == "p20" else f"{SHARE}/footprints/{lib}.pretty", name + ".kicad_mod")
    if not os.path.exists(path):
        bad.append(f"{ref}: no footprint {fp}")
        continue
    t = open(path).read()
    pads = set(re.findall(r'\(pad "([^"]+)"', t))
    if pads != pins.get(ref, set()):
        bad.append(f"{ref} {name}: pads without pin {sorted(pads - pins[ref])}, pins without pad {sorted(pins[ref] - pads)}")
    h = None
    if f.get("JLC_Assemble") != "no":
        m = re.search(r'\(model "?([^"\s]+)"?', t)
        if not m:
            bad.append(f"{ref}: footprint has no 3D model")
        else:
            mp = m[1].replace("${KIPRJMOD}", HERE).replace("${KICAD9_3DMODEL_DIR}", SHARE + "/3dmodels")
            if not os.path.exists(mp):
                bad.append(f"{ref}: 3D model missing: {mp}")
            else:
                mp2 = re.sub(r"\.wrl$", ".step", mp)
                xyz = lambda k: [float(v) for v in re.search(r"\(%s\s*\(xyz ([-\d.]+) ([-\d.]+) ([-\d.]+)\)" % k, t).groups()]
                h = top(mp2, xyz("rotate"), xyz("offset"))
        for k in ("LCSC", "MPN", "Manufacturer"):
            if not f.get(k):
                bad.append(f"{ref}: field {k} empty")
    key = (val, fp, f.get("LCSC", ""), f.get("MPN", ""), f.get("Manufacturer", ""), f.get("JLC_Tier", ""), f.get("JLC_Assemble", "yes"))
    groups.setdefault(key, [[], h])[0].append(ref)
num = lambda r: (re.sub(r"\d", "", r), int(re.sub(r"\D", "", r)))
with open(os.path.join(HERE, "BOM_draft.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Qty", "References", "Value", "LCSC", "MPN", "Manufacturer", "JLC tier", "Placed by JLC", "Footprint", "Height above board mm (3D model)"])
    for k, (refs, h) in sorted(groups.items(), key=lambda kv: num(sorted(kv[1][0], key=num)[0])):
        w.writerow([len(refs), " ".join(sorted(refs, key=num)), k[0], k[2], k[3], k[4], k[5], k[6], k[1], "" if h is None else f"{h:.2f}"])
        if h is not None and h > LIMIT:
            bad.append(f"{refs[0]} {k[0]}: {h:.2f} tall, limit {LIMIT}")
real = [(k, v) for k, v in groups.items() if k[6] != "no"]
out = [f"placed parts: {sum(len(v[0]) for k, v in real)}, different part numbers: {len({k[2] for k, v in real})} "
       f"({len({k[2] for k, v in real if 'extended' in k[5]})} extended at JLC, {len({k[2] for k, v in real if k[5] == 'preferred extended'})} of them \"preferred\")",
       "tallest: " + ", ".join(f"{v[0][0]} {k[0]} {v[1]:.2f}" for k, v in sorted(real, key=lambda kv: -(kv[1][1] or 0))[:6]),
       f"problems: {len(bad) or 'none'}"] + bad
print("\n".join(out))
open(os.path.join(HERE, "reports", "parts_check.txt"), "w").write("\n".join(out) + "\n")
sys.exit(1 if bad else 0)
