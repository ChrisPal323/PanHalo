# Hand-over, package "tools": M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (printed test version, PLA)

Module: `proto/cad/p1/fdm/pkg_tools.py`. Command: `bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_tools.py"` (all parts,
slicer on, check rows appended to `proto/cad/p1/fdm/out/tools_report.txt`). One part without the slicer:
`python3 fdm/pkg_tools.py --only M-X10 --fast` (M-X06a, M-X06b, M-X10, M-X20).

## M-X10 practice block

| | |
|---|---|
| Print position | As drawn: bottom face on the bed, holes open at the top. 40 x 20 x 10 mm. No support. |
| What differs and why | PLA instead of MJF nylon; 40 x 20 x 10 (r4 20 x 15 x 10) so that it holds every hole kind of the printed version (definition 2.6): two M3 insert holes dia 4.1 x 5.8 and two M2 insert holes dia 3.3 x 4.0 (0.5 x 45 lead-in, blind), one M3 self-cut hole dia 2.7, one M2 self-cut hole dia 1.75, one M4 plunger hole dia 3.6 (r4 3.5), the last three through 10 with 0.4 x 45 at the bed edge and 0.3 x 45 at the top. |
| Hole layout | Top view, long side towards you: back row left to right M3 insert, M3 insert, M2 insert, M2 insert; front row left to right M3 self-cut, M2 self-cut, plunger. |
| Designed support | None. |
| Fits | Rows BLK (diameter and depth measured on the solid, wall round each hole 3.45 or more). |
