# Independent review of the airflow fix (2026-11-23): working files

The review section itself is `review_section.md`; `fix_final_report.py` appends it to `../fix_final.md` and puts
`review.json` into `../fix_final.json` (key `independent_review`) whenever the report is regenerated.

| File | What it does |
| --- | --- |
| `rev_geometry.py CASE` | measures the meshed geometry (nozzle gap normal to the glass, lip, drum, flange, cone zone, dish, seat, pan) from `mesh2d.npz` and `cellZones`; writes `geometry_CASE.json` |
| `rev_shortcircuit.py CASE [N]` | short-circuit by RK4 pathlines through `UMean` (node-interpolated on the mesh triangulation, no-slip wall nodes), N equal-mass seeds at the hub annulus; independent of the stream-function contours of `interior_post.makeup_paths`; writes `shortcircuit_CASE.json` |
| `rev_humidity.py CASE` | dome dew point on the dry-air-mass basis (as reported) and on the volume basis (the basis of the flushing flow Q / s_dome), humidity in layers above the pan floor, passive-scalar limits (vapour mole fraction, buoyancy, steam volume); writes `humidity_CASE.json` |
| `rev_jet.py CASE` | Reynolds numbers of the nozzle and wall jet, eddy viscosity (nut / nu) in them, jet profiles normal to the glass; writes `jet_CASE.json` |
| `rev_ext_head.py NAME` | lead decisions 12.6 item 12: coupled Medium exterior with the drum top / cap band / neck and the grip head at fixed temperatures (estimates), heat flux into the head; writes `ext_head_NAME.json` |
| `rev_compare.py` | collects the review runs (`cases/fix_rev_*`) against the reported cases; writes `review.json` |

Review runs (cases `../cases/fix_rev_*`, drivers `../review_chain_A.sh`, `../review_chain_B2.sh`, `../review_chain_C.sh`,
exterior definitions in `../cases_extra.json`; every solver under nice, at most two at a time).
