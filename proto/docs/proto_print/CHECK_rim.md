# Check of package "rim" (M-D01 dome, M-D02 seat ring, M-D05 top ring): printed test version

Job "P-rim check", 2 December 2026. I did not design this package. I changed no model file. Scratch scripts and their outputs:
`proto/cad/p1/fdm/out/check_rim/` (`sect.py`, `fits.py`, `supports.py`, `*.log`, `*.json`, `*.png`).

## 1. Re-run from a clean start

`bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_rim.py"` (with the slicer), log `fdm/out/check_rim/rerun.log`:
- `package rim: 4 parts, 0 FAILED`: reproduced. Same sizes, volumes, bed areas, bridge 6.5, ledge 0.50, print times
  (dome 1656 min, 400 g; seat ring 573 min; trimmed seat ring 514 min; top ring 152 min) as the designer's report.
- (check rows: see below)
- Parts against the definition's list (section 3: M-D01, M-D02, M-D05): all three are there, plus the second file
  `M-D02_seat-ring_for-320-bed` (definition 5 asks for it). The dome absorbs S2, S3, G1, S7, G2, G6; the seat ring absorbs S1
  (and lists S2, which the dome also lists). Nothing is absent.

