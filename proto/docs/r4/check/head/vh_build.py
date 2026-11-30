"""V-head: build puck_head, boards, puck_top, harness, puck_fan once; store every part and every head-board component as BREP."""
import json
import os
import time

from vh_common import CACHE, build_retry

os.makedirs(CACHE, exist_ok=True)
t0 = time.time()
parts, D = build_retry(["puck_head", "boards", "puck_top", "harness", "puck_fan"])
print("built %d parts in %.0f s" % (len(parts), time.time() - t0), flush=True)
idx = []
for p in parts:
    k = "%s:%s" % (p.pn, p.name)
    fn = k.replace(":", "__").replace("/", "_")
    p.shape.exportBrep(os.path.join(CACHE, fn + ".brep"))
    idx.append(dict(key=k, pn=p.pn, name=p.name, owner=p.owner, process=p.process, material=p.material, qty=p.qty, mass=p.mass(),
                    asm_step=p.asm_step, asm_dir=list(p.asm_dir), asm_with=p.asm_with, rules=p.rules, n_solids=len(p.shape.Solids()),
                    valid=p.shape.isValid(), volume=p.shape.Volume(), bought=p.bought, title=p.title, subs=len(p.subs)))
    if p.subs:
        for i, s in enumerate(p.subs):
            sk = "%s__sub%03d" % (fn, i)
            s["shape"].exportBrep(os.path.join(CACHE, sk + ".brep"))
            idx[-1].setdefault("sub_names", []).append([s["name"], sk])
D_head = D["puck_head"]
D_head["bolt_in"].exportBrep(os.path.join(CACHE, "bolt_in.brep"))
D_head["show"]["usb-cover-open"].shape.exportBrep(os.path.join(CACHE, "cover_open.brep"))
json.dump(idx, open(os.path.join(CACHE, "index.json"), "w"), indent=1)
print("stored in %.0f s" % (time.time() - t0))
for r in idx:
    if r["owner"] == "puck" or r["pn"].startswith(("M-G", "M-T", "BP-7")):
        print("%-8s %-22s %-10s valid %s solids %2d  %7.2f g  vol %9.2f" % (r["pn"], r["name"], r["process"], r["valid"], r["n_solids"], r["mass"], r["volume"]))
