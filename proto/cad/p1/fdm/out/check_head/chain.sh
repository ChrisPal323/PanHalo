cd /home/user/PanHalo/proto/cad/p1
until grep -q "rc=" fdm/out/check_head/rerun.log; do sleep 3; done
S=fdm/out/stl
bash -c "ulimit -v 4500000; timeout 600 python3 fdm/printcheck.py $S/M-G01_head-base.stl $S/M-G02_head-cap.stl $S/M-G03_button.stl $S/M-G05_spreader-plate.stl $S/M-G06_light-tray.stl $S/M-G07_usb-plug.stl $S/M-G08_window-segment.stl $S/M-G09_latch-bolt.stl --json fdm/out/check_head/printcheck.json --png fdm/out/check_head" > fdm/out/check_head/printcheck.log 2>&1; echo "printcheck rc=$?"
bash -c "ulimit -v 4500000; timeout 600 python3 fdm/out/check_head/supports.py M-G01_head-base M-G02_head-cap" > fdm/out/check_head/supports.log 2>&1; echo "supports rc=$?"
bash -c "ulimit -v 4500000; timeout 600 python3 fdm/out/check_head/misc.py" > fdm/out/check_head/misc.log 2>&1; echo "misc rc=$?"
bash -c "ulimit -v 4500000; timeout 1200 python3 fdm/out/check_head/fits.py" > fdm/out/check_head/fits.log 2>&1; echo "fits rc=$?"
bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/out/check_head/path.py" > fdm/out/check_head/path.log 2>&1; echo "path rc=$?"
