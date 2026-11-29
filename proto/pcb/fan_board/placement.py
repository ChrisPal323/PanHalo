"""Fan board placement (board frame: mm from the centre, +y = back of the lid, angles CCW).
FIXED: (x, y, KiCad orientation in degrees, side). FLOAT: (ref, side, anchor) placed by build_board.pack_floats
at the nearest free spot (spiral search) to the anchor (a pad or a point). Reasons: DESIGN.md sections 2 and 11."""
import math
CX, CY = 50.0, 50.0
R_BOARD = 25.0
HOLES = {"H1": 15, "H2": 135, "H3": 255}
FIXED = {h: (21.0 * math.cos(math.radians(a)), 21.0 * math.sin(math.radians(a)), 0, "F") for h, a in HOLES.items()}
FIXED.update({
    # terminals (WAGO footprint: wire entry at local +x; KiCad orientation = direction the entry faces)
    "J1": (10.35, 10.35, 270, "F"),      # motor, entries face -y at y 3.8
    "J2": (-0.10, 11.95, 90, "F"),       # supply, entries face +y at y 18.5
    "J3": (-10.75, -9.95, 90, "F"),      # thermostat, entries face +y at y -3.4
    # PicoBlade 53261 (KiCad: mouth at local +y = screen down = board -y at orientation 0; origin 2.6 behind the mouth)
    "J4": (3.8, -13.6, 0, "F"),          # head cable: mouth (3.8, -16.2) faces -y
    "J5": (15.3, -7.1, 0, "F"),          # drum cable: mouth (15.3, -9.7) faces -y
    "J6": (-16.1, 0.0, 270, "F"),       # exhaust: mouth (-18.65, 0) faces -x (wires down at 174-186 deg, between pilasters)
    # motor driver: rotated 180 so its outputs (pins 13-20) face +y towards J1. Run 3: 1.2 mm left of run 2 to make room
    # for its own capacitors on the right, laid out after TI's layout example (DS figure 10-1): the small capacitors
    # (0402) straight in front of their pins, the larger ones one step out (DESIGN.md 11).
    "U1": (-0.9, -2.4, 180, "F"),
    "C15": (2.55, 0.1, 90, "F"),          # VM 100 nF 0402: pad 1 (VM) faces pin 11, pad 2 (GND) faces pin 12
    "C22": (2.7, -2.4, 270, "F"),         # charge pump 47 nF 0402: CPH faces pin 7, CPL faces pin 6
    "C23": (4.9, -1.35, 0, "F"),          # CP 1 uF 0805: CP pad on the lane from pin 8, VM pad to the right
    "C16": (5.4, 1.0, 0, "F"),            # VM 10 uF 1206 above, VM pad on the VM lane
    "C19": (2.1, -7.3, 270, "F"),         # DVDD 1 uF 0402 below the corner, on the lane from pin 1
    "R13": (4.9, -6.0, 180, "F"),         # buck 22 Ohm 1206: BUCK pad left (lane from pin 3), BUCK_SW right (lane from pin 5)
    "C20": (4.9, -8.4, 0, "F"),           # buck 10 uF 1206 under R13, BUCK pad left
    "C24": (-4.45, -2.15, 90, "F"),       # AVDD 1 uF 0402: pad 1 (AVDD) faces pin 27; ground pad to its own via (patch, run 6)
    # step-up (run 2 positions; C12, C3, C6 moved in run 3)
    "L1": (-7.72, 9.4, 270, "F"),         # vertical beside J2: VBAT end at the top (y 12.4, near J2's long pad), SW end at y 6.4
    "U3": (-18.7, -8.5, 90, "F"),         # eFuse, left of the thermostat terminal (its output goes to J3 pole 1)
    "C12": (-16.55, 9.5, 90, "F"),        # +9V 100 nF above the +9V bar by U2's VOUT pins (pad 1 joins the bar; the
                                          # left pins FB/COMP/ILIM escape left under the bar: run 3)
    "C3": (-12.2, 10.8, 180, "F"),        # VIN 100 nF (0402) at pin 9, above U2 (L1's body leaves no room beside it)
    "C6": (-14.3, 10.8, 180, "F"),        # soft start 22 nF (0402) at pin 10, above U2
    # run 3b: the step-up's small parts on its right-hand side, below the chip (the strip beside its right-hand pins is
    # under L1's body); lanes for VCC, EN, FSW, SW and BOOT drawn by fb_local.stepup_local
    "C4": (-13.1, 4.05, 180, "F"),        # VCC 2.2 uF: VCC pad under pin 1, ground pad under the thermal pad's foot
    "R6": (-12.05, 2.85, 0, "F"),         # EN pull-up 100 k: EN pad right (lane from pin 2), VBAT pad left (via to In2)
    "R1": (-10.3, 3.9, 90, "F"),          # FSW 301 k: FSW pad below (lane from pin 3), SW pad above (to C5 and L1)
    "C5": (-9.0, 3.45, 90, "F"),          # BOOT 100 nF: SW pad up against L1's SW pad, BOOT pad below (via to In2)
    "C9": (-18.75, 9.25, 90, "F"),        # +9V 10 uF
    "C11": (-21.05, 9.05, 90, "F"),       # +9V 10 uF (run 3: 0.15 mm in from the edge)
    "C10": (-21.3, 5.6, 0, "F"),          # +9V 10 uF
    "C1": (-5.5, 16.3, 90, "F"),          # VBAT_SW 10 uF: pad 1 on the VBAT_SW band (y 13.7)
    "C2": (-7.8, 16.3, 90, "F"),          # VBAT_SW 10 uF
    # run 5: the step-up's feedback divider, compensation and current-limit resistor on the UNDERSIDE right below its
    # left-hand pins (the +9V bar and C12 leave no room on top); three vias beside the pins, one on the +9V bar
    "R4": (-16.2, 8.0, 270, "B"),         # FB to GND: FB pad down onto the FB via's lane
    "R3": (-17.65, 6.95, 0, "B"),         # +9V to FB: +9V pad left (via on the bar), FB pad right
    "C8": (-17.5, 5.95, 180, "B"),        # COMP to GND 100 pF: COMP pad right
    "R5": (-17.15, 5.0, 180, "B"),        # COMP to COMP_RC 10 k: COMP pad right
    "C7": (-17.2, 4.0, 0, "B"),           # COMP_RC to GND 22 nF: COMP_RC pad left
    "R2": (-15.8, 3.6, 90, "B"),          # ILIM to GND 90.9 k: ILIM pad up to the ILIM via
    "TP15": (-18.0, -14.0, 0, "F"),       # EFUSE_EN test pad on top below U3 (straight down from its EN pin)
    "TP3": (-20.8, -10.6, 0, "B"),        # 9V_FUSED test pad (underside, beside the shunt)
    # shunt and its Kelvin net ties (underside; run 2's float positions, fixed so the scripted 9 V lanes fit them)
    "R12": (-22.03, -6.08, 90, "B"),
    "NT1": (-23.60, -4.32, 90, "B"),
    "NT2": (-21.18, -8.78, 0, "B"),
    "U2": (-13.6, 7.5, 180, "F"),        # SW pins face +x (towards L1's SW end), VOUT pins face -x; clear of H2's washer
})
from placement_b import FIXED_B            # run 6: the underside as routed in run 5
FIXED.update(FIXED_B)
from shapely.geometry import box, Polygon, Point
FLOAT = [
    # driver U1 (top): VM, pump, buck and DVDD capacitors on its right side (towards the slot), the rest below / left
    ("C21", "B", (15.8, -3.2)),
    ("R16", "F", ("U1", "34"), box(-6.55, -9.9, -2.4, 0.8)), ("R17", "F", ("U1", "35"), box(-6.55, -9.9, -2.4, 0.8)),
    ("C17", "B", (-14.5, -12.0)),
    ("R14", "F", ("U1", "21"), box(-7.0, -7.2, -2.4, 2.5)), ("R15", "F", ("U1", "21"), box(-7.0, -7.2, -2.4, 2.5)),
    ("R18", "F", ("U1", "28"), box(-7.0, -9.9, -2.4, 0.8)), ("R19", "F", ("U1", "28"), box(-7.0, -9.9, -2.4, 0.8)),
    ("R20", "F", ("U1", "29"), box(-7.0, -9.9, -2.4, 0.8)), ("Q1", "B", (-11.0, -18.5)), ("Q2", "B", (-11.0, -18.5)), ("R21", "B", ("Q1", "2")), ("R22", "B", ("Q2", "2")),
    ("JP1", "F", ("U1", "28")),
    # step-up U2 (top)

    ("RT1", "F", (-4.0, 3.0), box(-7.2, 1.0, -3.05, 4.7)), ("C25", "F", ("J4", "1")),
    # eFuse neighbours (underside, right sector)
    ("R7", "B", ("U3", "7")), ("R8", "B", ("U3", "3")), ("R9", "B", ("U3", "3")), ("R10", "B", ("U3", "6")),
    ("C13", "B", ("U3", "5")), ("Q3", "B", ("U3", "3")), ("R11", "B", ("Q3", "1")),
    ("U4", "B", ("R12", "1")), ("C14", "B", ("U4", "4")),
    # underside, sector 188-246 deg (outer band r 18-24.3): probe ADC
    ("U5", "F", (8.0, 20.5)), ("C26", "F", ("U5", "8")),
    ("R23", "F", ("U5", "4")), ("C27", "F", ("U5", "4")), ("R24", "F", ("U5", "5")), ("C28", "F", ("U5", "5")),
    ("R25", "F", ("U5", "6")), ("C29", "F", ("U5", "6")), ("R26", "F", ("U5", "7")), ("C30", "F", ("U5", "7")),
    # underside, sector 326-352 deg: board-side ADC and its dividers
    ("U6", "B", (19.6, -5.0)), ("C31", "B", ("U6", "8")),
    ("R27", "B", ("U6", "4")), ("C32", "B", ("U6", "4")), ("R28", "B", ("U6", "6")), ("R29", "B", ("U6", "6")),
    ("C33", "B", ("U6", "6")), ("R30", "B", ("U6", "7")), ("R31", "B", ("U6", "7")), ("C34", "B", ("U6", "7")),
    # fall-back pads: phases under J1 (sector 24-44 deg), VM / GND / SPEED in sector 108-126 deg
    ("P1", "B", (16.5, 11.0)), ("P2", "B", (15.0, 13.5)), ("P3", "B", (13.0, 15.5)),
    ("P4", "B", (2.5, -21.5)), ("P5", "B", (-6.5, 20.5)), ("P6", "B", (-3.5, -21.0)),
]
TP_TOP = {"TP1": (-6.0, 22.0), "TP4": (-5.2, -15.3), "TP5": (9.5, 20.5), "TP7": (2.0, -11.0),
          "TP8": (-6.0, -10.5), "TP17": (8.3, -9.3),
          # run 5: test pads next to their nets (they were up to 25 mm away, which cost the router dearly)
          "TP2": (-19.5, 12.6), "TP11": (7.5, -9.8), "TP16": (19.0, -1.5), "TP13": (-7.5, 2.8), "TP14": (0.0, -8.6)}
for k, v in TP_TOP.items():
    FLOAT.append((k, "F", v))
TP_BOT = {}      # run 6: the underside test pads are fixed (placement_b.py and FIXED above)
FLOAT.append(("TP18", "F", (5.5, 22.6)))                      # T_TEST: next to U5, now on the top face
for k, v in TP_BOT.items():
    FLOAT.append((k, "B", v))
FLOAT = [f for f in FLOAT if f[0] not in FIXED]
EXTRA_NOTCHES = {"N3": [(11.4, -15.4), (19.2, -15.4), (19.2, -26.0), (11.4, -26.0)],
                 "N4": [(-26.0, -2.8), (-24.0, -2.8), (-24.0, 2.8), (-26.0, 2.8)]}
# keep-outs (board frame)
_VIAS = [box(-23.9, 2.8, -22.4, 4.7),      # +9V vias beside C10 (In2 to the eFuse)
         box(-16.6, -12.6, -15.8, -11.8),   # +9V via at U3 pin 4
         box(-16.3, -5.6, -15.5, -4.8),     # 9V_FUSED via at U3 pin 5
         box(-22.8, -9.3, -22.0, -8.5),     # TSTAT_OUT via at R12
         box(-14.7, -13.9, -13.9, -13.1)]   # TSTAT_OUT via at J3 pole 1
KEEPOUT_F = _VIAS + [
    box(-1.4, -23.2, 9.0, -16.1),        # J4 plug, its wires rising into the front kidney slot
    box(10.7, -16.8, 19.9, -9.6),        # J5 plug and its wires turning down (notch N3)
    box(-25.6, -2.7, -18.5, 2.7),        # J6 plug and its wires turning down (notch N4)
    box(-4.3, 18.4, 4.1, 25.5),          # supply wires dropping into J2
    box(4.2, 2.8, 16.5, 3.8),            # motor leads turning into J1
    # run 3: no floating part on the scripted copper (fb_route.power_copper / fb_local)
    box(-21.3, 7.25, -15.3, 8.25),       # +9V bar from U2's VOUT pins to C9 and C11
    box(-3.0, 2.6, 7.0, 3.75),           # MOT_W along y 3.2
    box(1.2, -9.6, 7.9, 2.1),            # U1's right-hand lanes and capacitors
    box(-7.7, -4.9, -6.6, -3.0),         # the VM feed vias beside J3 pole 2
    box(-5.25, -6.45, -3.55, 0.95),      # U1's left-hand pins (21-32) escape straight out (no small part in front)
    box(-16.75, 4.45, -15.5, 7.3),       # U2's left-hand pins FB, COMP, ILIM escape straight out
    box(-13.0, 1.3, -8.4, 2.3),          # the BOOT and VBAT vias below the step-up
]
def _sector(r0, r1, a0, a1, n=24):
    import math
    pts = [(r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    pts += [(r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return Polygon(pts)
KEEPOUT_B = [
    _sector(15.0, 18.0, 176, 292),       # exhaust (and test) cable band under the board
    _sector(15.0, 26.0, 280, 292),       # cables coming in from the neck's cable hole (285.8 deg)
    _sector(17.0, 26.0, 280, 302),       # drum cable to notch N3
    _sector(15.0, 26.0, 174, 188),       # exhaust cable up to notch N4
    box(10.5, -17.5, 20.2, -13.6),       # J5's wires coming up through N3
    box(-21.9, -3.95, -15.4, -3.25),     # 9V_FUSED lane on B.Cu (run 3)
    box(-18.6, 2.8, -15.3, 9.1),         # the step-up's analog parts and their lanes (run 5)
] + _VIAS
