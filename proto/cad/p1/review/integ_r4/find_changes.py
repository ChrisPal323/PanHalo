"""Which parts changed between release r3 (out/P1_assembly_r3.step as read back at its release: out/P1_assembly_r3_readback.json,
in git since 29 Nov) and the model as it stands (release r4).

    python3 review/integ_r4/find_changes.py      -> review/integ_r4/changes.json and a table on screen

Method (weaker than r3's, said plainly): the r3 read-back holds each part's name, number of solids and volume as read from the
released STEP; a model part is matched to its r3 row by the r3 naming rule (review/integ_r4/part_style_r3.py is part_style.py as
released in r3) and is UNCHANGED when its number of solids is the same and its volume agrees within 0.01 %. A part whose shape
changed but kept its volume to 0.01 % would be missed: the packages' hand-over notes are the first source; this script checks
them. A part that r3 does not hold is NEW; an r3 part that the model no longer holds is DELETED.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, P1)
sys.path.insert(0, HERE)

import assembly  # noqa: E402
import part_style_r3  # noqa: E402
import revision  # noqa: E402


def main(parts=None):
    old = {r["name"]: r for r in json.load(open(os.path.join(P1, "out", "P1_assembly_r3_readback.json")))["parts"]}
    if parts is None:
        parts, _, _ = assembly.build(verbose=False)
    res, seen = [], set()
    for p in parts:
        if p.pn.startswith("KO-"):
            continue
        k = assembly.key(p)
        lab = part_style_r3.label_of(p)
        o = old.get(lab)
        ns = len(p.shape.Solids()) if hasattr(p.shape, "Solids") else 1
        v = p.shape.Volume()
        if o is None:
            st = "new"
            row = dict(key=k, r3_label=None, status=st, volume=round(v, 3), solids=ns)
        else:
            seen.add(lab)
            dv = abs(v - o["volume"]) / max(o["volume"], 1e-9)
            st = "unchanged" if dv < 1e-4 and ns == o["solids"] else "changed"
            row = dict(key=k, r3_label=lab, status=st, volume=round(v, 3), volume_r3=o["volume"], dvol_pct=round(100 * dv, 4), solids=ns, solids_r3=o["solids"])
        listed = "changed" if k in revision.R4_CHANGED else "new" if k in revision.R4_NEW else "-"
        row["revision_py"] = listed
        row["agrees"] = (st == "unchanged" and listed == "-") or (st == "changed" and listed in ("changed", "new")) or (st == "new" and listed == "new")
        res.append(row)
    for lab in sorted(set(old) - seen):
        res.append(dict(key=None, r3_label=lab, status="deleted", volume_r3=old[lab]["volume"]))
    json.dump(res, open(os.path.join(HERE, "changes.json"), "w"), indent=1)
    for r in res:
        print("%-34s %-44s %-9s dvol %8s %%  solids %s/%s  revision.py %-8s %s" % (r.get("key"), r.get("r3_label"), r["status"], r.get("dvol_pct", "-"),
              r.get("solids", "-"), r.get("solids_r3", "-"), r.get("revision_py", ""), "" if r.get("agrees", True) else "<-- DISAGREES"))
    n = {}
    for r in res:
        n[r["status"]] = n.get(r["status"], 0) + 1
    print(n, "disagreements:", sum(1 for r in res if r.get("agrees") is False))
    return res


if __name__ == "__main__":
    main()
