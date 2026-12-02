# Check of package "rim" (M-D01 dome, M-D02 seat ring, M-D05 top ring): printed test version

Job "P-rim check", 2 December 2026. I did not design this package. I changed no model file. Scratch scripts and their outputs:
`proto/cad/p1/fdm/out/check_rim/` (`sect.py`, `fits.py`, `supports.py`, `*.log`, `*.json`, `*.png`).

## 1. Re-run from a clean start

`bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_rim.py"` (with the slicer), log `fdm/out/check_rim/rerun.log`:
- `package rim: 4 parts, 0 FAILED`: reproduced. Same sizes, volumes, bed areas, bridge 6.5, ledge 0.50, print times
  (dome 1656 min, 400 g; seat ring 573 min; trimmed seat ring 514 min; top ring 152 min) as the designer's report.
- The check rows also reproduce: 28 rows, 1 FAILED (RIM-P15, boss wall 1.20, declared by the designer). Because of that row the
  process ends with exit code 1, although the report line says 0 FAILED parts.
- Parts against the definition's list (section 3: M-D01, M-D02, M-D05): all three are there, plus the second file
  `M-D02_seat-ring_for-320-bed` (definition 5 asks for it). The dome absorbs S2, S3, G1, S7, G2, G6; the seat ring absorbs S1
  (and lists S2, which the dome also lists). Nothing is absent.

## 2. Printability (my runs on the STL files)

`python3 fdm/printcheck.py <4 STL> --json fdm/out/check_rim/printcheck.json`: 4 files, 0 FAILED. My own layer scripts:
`supports.py` (section of the dome STL at y 0), `webgap.py` (layer by layer, printcheck's own slicing), logs beside them.

| File | bodies | on the bed mm2 | rows | where |
|---|---|---|---|---|
| M-D01 dome | 2 (dome 254.9 cm3, web 87.7 cm3: the web is ONE piece) | 5444 | 78 bridges (worst 6.5), 63 ledges (worst 0.50), 26 on-gap (2898 mm2) | bridges: the web's shelves at z 51.8 to 61.4 (print z), r 49.7 to 79.1, not the dome. Ledges: r 45 to 70 at 0.34 (the nut land's cone between web rings: a 0.59 overhang per layer, two layers per 1.25 ring pitch) and r 75 to 104 at 0.33 to 0.50 (the stair: 0.63 to 0.75 of overhang in one layer, then a layer with none). On-gap: the nut land and the shell r 45.6 to 78.5 on the web. |
| M-D02 seat ring | 1 | 36382 | none | thin 55.6 mm2: all in the top layer z 11.5 (the wall tops, see C-rim-8) |
| M-D02 trimmed 318 | 1 | 30805 | none | as above |
| M-D05 top ring | 1 | 11370 | none | - |

Dome "thin" 136.8 mm2 is the top layer at z 69.9 (the last sliver of the curved top: normal). Dome "fused" 181 mm2: 160 mm2 at
z 4.7 to 4.9 is the V-groove between the shell's outside and the foot block's inner face (r 139.34 against 139.5, same part,
harmless); 21 mm2 at z 53.3 is the web's outermost ring against the dome's stair (C-rim-2).

