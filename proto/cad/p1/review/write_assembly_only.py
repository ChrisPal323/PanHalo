"""Write only the whole-lid assembly STEP (out/P1_assembly_r4.step) from the current modules, with export.py's own functions
(true colours, plain unique names, groups, read-back check), without rewriting any part file or table.

    python3 review/write_assembly_only.py
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)

import assembly  # noqa: E402
import export  # noqa: E402

if __name__ == "__main__":
    t0 = time.time()
    parts, derived, pending = assembly.build()
    assy, shown = export.build_assembly(parts)
    path = os.path.join(P1, "out", export.ASSEMBLY_STEP)
    export.write_assembly_step(assy, path)
    export.verify_assembly_step(path, shown)
    print("  %s: %d parts, %.1f MB, %.0f s; pending modules: %s" % (os.path.basename(path), len(shown), os.path.getsize(path) / 1e6, time.time() - t0,
                                                                  ", ".join(pending) or "none"))
