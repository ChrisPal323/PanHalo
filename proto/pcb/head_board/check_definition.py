"""Repeat the design definition's head-board layout test (docs/P1_r2_checks.py, sec_head_board) with this board's
real part positions (acceptance check of definition 8.1). python3 check_definition.py -> reports/definition_check.txt
The underside parts' body boxes (fab outlines) and the LED angles come from reports/board_dump.json."""
import io
import json
import os
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in ("docs", "research", os.path.join("..", "firmware", "host_test")):
    sys.path.insert(0, os.path.join(PROTO, p))
import P1_r2_checks as C  # noqa: E402

D = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))["parts"]
NAMES = {"J4": "USB-C socket GCT USB4105", "J2": "WAGO 2060 two-pole: pack wires", "J3": "WAGO 2060 two-pole: supply",
         "U1": "ESP32-C3-MINI-1-H4X", "J1": "JST PH socket: pack plug", "J5": "PicoBlade 6-circuit socket, vertical",
         "BZ1": "buzzer 5020", "D20": "TVS SMA", "U5": "ESD array SOT-23-6", "U7": "oscillator SOT-23-5"}
H = {"J4": 3.31, "J2": 4.5, "J3": 4.5, "U1": 2.4, "J1": 5.5, "J5": 4.4, "BZ1": 2.3, "D20": 2.3, "U5": 1.45, "U7": 1.45}
rows = []
for ref, name in NAMES.items():
    f = D[ref]["fab"]
    xs, ys = [x for x, y in f], [y for x, y in f]
    s = 0.05                    # the fab outline's bounding box includes half its 0.1 mm line on each side
    rows.append(((name if ref != "J4" else "USB-C " + name), round(min(xs) + s, 2), round(min(ys) + s, 2),
                 round(max(xs) - s, 2), round(max(ys) - s, 2), H[ref]))
C.HB_UNDER[:] = rows
C.P["led_angles"] = sorted(float(r["ring_angle_deg"]) for r in
                           __import__("csv").DictReader(open(os.path.join(HERE, "reports", "led_table.csv"))))
buf = io.StringIO()
ok = True
try:
    with redirect_stdout(buf):
        C.sec_head_board()
except (AssertionError, IndexError) as e:
    ok = False
    buf.write(f"\nFAILED: {e}\n")
res = [c for c in C.CHECKS if c[0] == "S5"]
txt = buf.getvalue() + "\n" + "\n".join(f"[{'ok' if c[4] else 'FAIL'}] {c[1]}: {c[2]} ({c[3]})" for c in res)
open(os.path.join(HERE, "reports", "definition_check.txt"), "w").write(txt + "\n")
print(txt)
sys.exit(0 if ok else 1)
