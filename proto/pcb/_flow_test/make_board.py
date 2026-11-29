"""Flow-test board, step 2: build flow_test.kicad_pcb from the schematic's netlist,
place the parts, autoroute with Freerouting, pour ground on both layers.

Run inside the KiCad chroot after make_schematic.py and the netlist export:
    kicad-cli sch export netlist --format kicadsexpr -o flow_test.net flow_test.kicad_sch
    kpython make_board.py
Board: 46 x 30 mm, 2 layers, 1.6 mm FR-4, all parts on the top side
(JLC "Economic" assembly places one side only).
FLOW_LAYERS=4 and FLOW_DIR=<folder> build the 4-layer copy (run_flow_4layer.sh): same parts and
placement, ground also poured on both inner layers.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import pcbnew  # noqa: E402
from kicadgen.kipcb import BoardBuilder  # noqa: E402

X0, Y0, X1, Y1 = 100.0, 100.0, 146.0, 130.0      # board outline (mm, KiCad page coordinates)
LAYERS = int(os.environ.get("FLOW_LAYERS", "2"))
DIR = os.environ.get("FLOW_DIR", HERE)

bb = BoardBuilder(os.path.join(DIR, "flow_test.kicad_pcb"), "flow_test.kicad_sch",
                  title="PanHalo P1 PCB flow test (not a product)", rev="A", date="2026-11-24",
                  company="PanHalo", layers=LAYERS)
comps, nets = bb.load_netlist(os.path.join(DIR, "flow_test.net"))

# placement: (ref, x, y, rotation in degrees)
# J1's opening faces left with its front flush with the left edge (footprint +y -> board -x at 270 deg)
P = [
    ("J1", X0 + 3.65, 115.0, 270),
    ("R1", 112.0, 111.0, 90),
    ("R2", 112.0, 119.0, 90),
    ("C1", 117.0, 109.0, 90),
    ("U1", 124.0, 112.0, 0),
    ("C2", 131.0, 112.0, 90),
    ("R3", 135.5, 109.0, 0),
    ("D1", 140.0, 109.0, 180),
    ("SW1", 139.0, 116.0, 0),
    ("J2", 110.0, 125.5, 0),
    ("J3", 140.5, 124.8, 0),      # MP pads end 0.5 mm inside the bottom edge
    ("H1", 104.0, 104.0, 0),
    ("H2", 142.0, 104.0, 0),
]
for ref, x, y, r in P:
    bb.place(ref, x, y, r)
boxes, clash = bb.courtyard_report()
if clash:
    raise SystemExit(f"courtyards overlap: {clash}")
for ref, b in sorted(boxes.items()):
    if b[0] < X0 - 0.01 or b[2] > X1 + 0.01 or b[1] < Y0 - 0.01 or b[3] > Y1 + 0.01:
        print(f"note: {ref} courtyard reaches past the outline: {tuple(round(v, 2) for v in b)}")

bb.outline_rect(X0, Y0, X1, Y1, r=1.0)
bb.text("PanHalo P1 flow test rev A", 124.0, 103.0)
bb.text("J2: 1 VBUS 2 D- 3 D+ 4 GND", 116.0, 121.5, layer=pcbnew.B_SilkS)   # bottom silk, mirrored
bb.solid_zone_connection("J1", "S1")     # shell pads: no room for two thermal spokes
bb.move_ref("J3", -6.5, 4.0)             # keep J3's reference off SW1's outline

# route everything (ground too, so no pad depends on the pour), then pour ground on both sides
log = bb.autoroute(os.path.join(DIR, "route"), passes=40, log=os.path.join(DIR, "reports", "freerouting.log"))
left = bb.unrouted()
print("unrouted connections after Freerouting:", left)
bb.pour("GND", pcbnew.F_Cu, clearance=0.3)
bb.pour("GND", pcbnew.B_Cu, clearance=0.3)
if LAYERS == 4:
    bb.pour("GND", pcbnew.In1_Cu, clearance=0.3)
    bb.pour("GND", pcbnew.In2_Cu, clearance=0.3)
bb.fill_zones()
bb.save()
print("saved", bb.pcb_path)
