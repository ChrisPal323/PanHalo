# Hand-over, package "hubnut": M-H01 hub and M-H02 clamp nut (printed test version, PLA)

Module: `proto/cad/p1/fdm/pkg_hubnut.py` (`python3 fdm/pkg_hubnut.py [--only M-H01|M-H02] [--fast] [--nochecks]`).
Report with the check rows: `proto/cad/p1/fdm/out/hubnut_report.txt`. Pictures: `fdm/out/png/M-H01_hub.png`, `M-H02_clamp-nut.png`
and the extra pictures from below `fdm/out/png/hubnut_*_below.png`.

## M-H01 hub

Plan written before modelling:
1. Print position: sleeve end down (z -7.0 of the lid frame on the bed), top up, as the definition's baseline.
2. What hangs: the flange underside (flat z 1.5, spring groove, clamp cone to r 54.0), the three lug undersides (z 5.3, 4.5 out
   from the post), the relief groove's roof above the thread.
3. What I change: the r4 thread becomes the printed thread (2.6); the relief groove is filled by a 45 deg cone; the sleeve bore in
   the thread zone goes from r 42.0 to r 41.85 (wall under the thread root 0.95 instead of 0.80); 0.4 chamfer on the well bore's bed edge.
4. Functional faces: ball track, ramps, detent flanks, tongue tops, lug tops (all top faces); lug undersides (twist-lock seat, on
   fine support); flange underside (clamp face, on fine support); register dia 72.50 (upright wall); thread (upright, 45 deg flanks).
5. Supports: one piece on the bed (base plate, rings under the flange, arcs under the lugs, a tab); the hub lifts straight up out of it.

(table follows when the part is proven)
