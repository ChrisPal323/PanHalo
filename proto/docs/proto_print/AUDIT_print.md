# Audit "print": will every file print as it lies, and do the designed supports come off (job A-print audit, 2 December)

Lens: printing only. I designed nothing of this. Every number below is measured by my own runs on the released STL files in
`build_proto/stl/` unless a line says "(est.)" or "from the table". Scripts and raw results: `proto/cad/p1/fdm/out/audit_print/`:
`printcheck_all.json/.log` (printcheck on all 36 files), `sup_audit.py` -> `sup_audit.json/.log` (every support piece layer by
layer: foot, top, plan gap to the part, part over 0 / 1 / 2 empty layers), `fused_thin.py` -> `fused_thin.json` (where printcheck's
"fused" and "thin" areas are, and between which bodies) and the pictures `png/*_above.png`, `png/*_below.png`, `zoom.py` ->
`zoom.log`, `png/zoom_*.png` (layer plots of the doubtful places), `slicecheck3.log`, `gcode/` (three files sliced, kept).

Status: in progress (written as I go).

## Step log

1. printcheck.py on all 36 files of `build_proto/stl/`: **36 files, 0 FAILED** (`printcheck_all.log`, exit 0). Worst ledge 0.60
   (bracket), worst bridge 4.58 (lower drum), no slope, no island.
2. Support pieces measured (13 files with supports): `sup_audit.log`. Fused / thin located: `fused_thin.json`.
3. Pictures from above and below drawn from the STL files (part grey, supports orange) for 14 files and looked at.
4. Slicer: three files (cartridge cap, filter frame, lower drum): running.

## Findings

| id | severity | part (package) | what | evidence | proposed correction |
|---|---|---|---|---|---|

## Verified and found right

## Not checked
