# Check of package "drum" (M-FW01 lower drum, M-F02 pilot sleeve, M-F01 inlet guard, M-F04 plugs, M-F05 caps): printed test version

Job "P-drum check", 2 December 2026. I did not design this package. I changed no model file. Scratch scripts, logs and pictures:
`proto/cad/p1/fdm/out/check_drum/`. The designer's files as handed over are copied to `check_drum/orig/` (STL md5 in `orig/md5.txt`).

## 1. Re-run from a clean start

`bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_drum.py"` (slicer on), log `check_drum/rerun.log`, exit code 0:
- `package drum: 5 parts, 0 FAILED` and `own check rows: 46 rows, 0 FAILED`: reproduced. The five STL files are byte-identical to the
  handed-over ones (md5 checked). Sizes, volumes, bed areas, bridge 6.7, ledge 0.43, on-gap 4611 mm2, print 462 min / 71.1 g as the report.
- BUT this run still used the `run_package` of before 06:53 (the process had imported it). The lead's tools changed at 06:53-06:54
  (ruling 19: the slicer's bridge lines are measured; a bridge fault is no longer excused by designed supports). My direct run of the
  current `fdm/slicecheck.py` on the five STL files (`check_drum/slicecheck.log`, `.json`) gives **M-FW01 FAILED: 14 bridge lines with
  more than 15 mm of air under them, longest free stretch 25.7 mm at print z 10.20, x 2.0, y 54.1** (the deck underside over the key
  foot). With the current tools the package run therefore ends with 1 FAILED part (C-drum-1).
- Parts against the definition's list (section 3): M-FW01, M-F02, M-F01, M-F04, M-F05 are there; M-S01 is absorbed into M-FW01
  (stated in `replaces` and in the hand-over, reason: no creep reason for steel at this load in a cold test; the definition's
  baseline allows it). Nothing is missing.
- Rulings made after the hand-over (06:43) that this package does not yet meet: 11 (guard holes 3.0 across flats, open area within
  5 %), 19 (ring bridges), 20 (supports that let go: toothed tops, pieces of 1,000 mm2 or less with their own tab), 21 (support
  layer grid under slopes). See the findings.
