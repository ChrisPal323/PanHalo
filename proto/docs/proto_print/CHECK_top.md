# Independent check of package "top" (P-top check, 2 December 2026)

Checked: `proto/cad/p1/fdm/pkg_top.py`, `HANDOVER_top.md`, `fdm/out/top_report.txt`, `fdm/out/top_parts.json`, the STL files
`M-T02_hat.stl`, `M-FW02_fan-wheel.stl`, `M-T01_drum-top.stl`, the solids in `fdm/out/brep/`, the pictures. My scripts and logs:
`proto/cad/p1/fdm/out/check_top/` (`fits.py`, `supports.py`, `pics.py`, `*.log`, pictures in `png/`). The designer's report before
my run is kept as `check_top/top_report_designer.txt`. No model file was changed.

(work in progress: sections are filled in as each step is run)

## Step 1: clean run of the package
- `bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_top.py"` started 14:36 UTC: **killed by its own timeout (exit 124) at
  15:01**, before `top_report.txt` and `top_parts.json` were written (log `check_top/rerun.log`). The three parts alone took 18 min to
  build (14:36 to 14:54); printcheck and slicer of the drum top were still running. No check rows were run.
- The files it did write are byte-identical to the designer's (md5 of the 3 STL and 3 BREP before and after: no difference): the model
  reproduces; the report does not.
- The designer's own last run (kept in `check_top/top_report_designer.txt`): **3 parts, 2 FAILED**; 28 own rows, 1 FAILED (T-F08).
  My `printcheck --json` on the same STL files (`check_top/printcheck.log`, `.json`): hat ok; wheel FAILED (3 ledges 0.67 at z 9.20);
  drum top FAILED (14 ledges 1.05 to 1.20 at z 8.0 to 8.2). Same numbers as the designer's report.
- Parts of the definition's list: M-T01, M-T02, M-FW02 present; M-FW03 hub cup and M-FW05 clamp ring absorbed into the printed wheel
  (stated in `replaces` and in the hand-over, reason: M2 threads in a 1.5 flange and a pressed dia 1.50 bore). BP-42 pads left out
  (definition 4 allows it). Complete.
