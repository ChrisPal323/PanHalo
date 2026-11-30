"""V-joint independent check: run the package's own rows (r4_checks_joint.run) WITHOUT writing its tracked output file.

    cd proto/cad/p1 && python3 ../../docs/r4/check/joint/run_package_rows.py [--quick]
Writes proto/docs/r4/check/joint/package_rows.txt (the modeller's out/r4_checks_joint.txt is not touched).
"""
import os, sys
HERE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../cad/p1"))
sys.path.insert(0, HERE)
os.chdir(HERE)
import r4_checks_joint as RJ
R = RJ.run(quick="--quick" in sys.argv)
bad = [r for r in R.rows if not r["ok"]]
lines = ["%-9s %-6s %-70s %-18s limit %s%s" % (r["id"], "ok" if r["ok"] else "FAILED", r["what"][:70], r["value"], r["limit"],
         ("  [" + r["note"] + "]") if r["note"] else "") for r in R.rows]
lines.append("package rows (re-run by V-joint): %d rows, %d FAILED" % (len(R.rows), len(bad)))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "package_rows.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
