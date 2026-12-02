# Hand-over: package "top" (printed test version)

P-top model 2 December 2026, corrected after CHECK_top.md and rulings 53 to 60 (P-top correct). Module `proto/cad/p1/fdm/pkg_top.py`.
Commands (ruling 38, C-top-2), both from `proto/cad/p1`:

    bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_top.py --nochecks"     parts, files, printcheck, slicer (report: fdm/out/top_report.txt)
    bash -c "ulimit -v 4500000; timeout 900 python3 fdm/pkg_top.py --checksonly"    the check rows on the solids the first command wrote
                                                                                     (fdm/out/brep), no rebuild; appended to the report and
                                                                                     written alone to fdm/out/top_checks.txt
    python3 fdm/pkg_top.py --only M-FW02 --fast                                      one part, slicer off (iteration)
    python3 fdm/pkg_top.py --only M-T01 --below                                      extra picture from below (fdm/out/png/top/)

The r4 builders are called after a few r4 parameters are overridden in this process only (`override_r4`): hat post tops 30.5,
motor screw passes dia 2.5, fan board z 30.5 to 31.5, neck blocks down to the trench floor. The lower drum was designed to as its
hand-over says ("For the top package"); nothing of the joint face changes.

RESULTS_PLACEHOLDER
