"""V-cart independent check: run the package's own rows (r4_checks_cart.run) WITHOUT writing its tracked output file.

    cd proto/docs/r4/check/cart && python3 run_package_rows.py
Writes package_rows.txt in this folder (the modeller's out/r4_checks_cart.txt is not touched; the roundtrip inside K1 writes
to out/r4_wip as the package's own run does).
"""
import os
import sys
HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../cad/p1"))
sys.path.insert(0, HERE)
os.chdir(HERE)
import r4_checks_cart as RC  # noqa: E402
R = RC.run()
bad = [r for r in R.rows if not r["ok"]]
lines = ["%-9s %-6s %-70s %-18s limit %s%s" % (r["id"], "ok" if r["ok"] else "FAILED", r["what"][:70], r["value"], r["limit"],
         ("  [" + r["note"] + "]") if r["note"] else "") for r in R.rows]
lines.append("package rows (re-run by V-cart): %d rows, %d FAILED" % (len(R.rows), len(bad)))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "package_rows.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
