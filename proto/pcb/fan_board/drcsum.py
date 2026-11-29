"""python3 drcsum.py reports/drc.json [all]: DRC findings by type; copper ones listed (silk too with 'all')."""
import json, sys
from collections import Counter
d = json.load(open(sys.argv[1]))
print(Counter(v["type"] for v in d["violations"]), "unconnected", len(d.get("unconnected_items", [])))
for v in d["violations"]:
    if "silk" in v["type"] and "all" not in sys.argv:
        continue
    if v["type"] in ("lib_footprint_issues", "via_dangling") and "all" not in sys.argv:
        continue
    print(v["type"], "|", " || ".join(i["description"][:62] + " @(%.2f,%.2f)" % (i["pos"]["x"] - 50, 50 - i["pos"]["y"]) for i in v["items"]))
