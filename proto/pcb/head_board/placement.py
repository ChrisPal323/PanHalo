"""M-E01 r2 placement (board frame of the design definition: mm from the board's centre, +x right, +y = back of the
head, seen from above). FIXED: parts whose place is set by the definition or by a reason in DESIGN.md. FLOAT: small
parts that build_board.py packs next to the pin they serve (spiral search from an anchor, courtyards not touching,
outside the reserved areas). KiCad rotations; underside parts are flipped top-to-bottom after the rotation."""
import csv
import math
import os

CX, CY = 50.0, 50.0
R_BOARD = 74.6 / 2
POSTS = [(24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7)]
COLLAR = [(16.0, 26.5), (-16.0, 26.5), (-16.0, -26.5), (16.0, -26.5)]
SLOT_ANGLES = (90.0, 210.0, 330.0)
R_LED, R_BAL, R_TP = 36.1, 33.3, 29.6
HERE = os.path.dirname(os.path.abspath(__file__))


def polar(r, a):
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))


FIXED = {}


def put(ref, x, y, rot=0.0, side="F"):
    FIXED[ref] = (round(x, 3), round(y, 3), rot, side)


# ---------------- underside
put("U1", -2.6, -28.5, 90, "B")       # module x -10.9..5.7, y -35.1..-21.9, antenna at its -x end (checked)
put("J5", 9.19, -28.3, 270, "B")      # vertical PicoBlade: MP pads toward the module, signal pads toward J1 (checked)
put("J1", 15.69, -25.35, 180, "B")    # PH socket, mouth to -y
put("J2", -12.65, 26.15, 0, "B")      # WAGO, wire entry +x at x -6.1
put("J3", 12.65, 26.15, 180, "B")     # WAGO, wire entry -x at x +6.1
put("J4", 0.0, 34.27, 0, "B")         # USB-C, mouth +y at y 38.0
put("BZ1", -17.3, -25.25, 90, "B")    # front-left, beyond the antenna keep-out
put("D20", -9.3, 32.45, 0, "B")       # TVS beside the USB-C
put("U5", 7.55, 32.55, 90, "B")       # ESD array beside the USB-C data pins
put("U7", 12.0, 32.2, 0, "B")         # buzzer oscillator
put("RT2", 18.0, -2.0, 90, "B")       # cell sensor over the pack (definition)
put("TH1", 18.0, 2.0, 90, "B")        # charger TS sensor over the pack (definition)
for ref, x in (("TP16", -15.0), ("TP17", -12.4), ("TP18", -9.8), ("TP19", -7.2)):   # BOOT, GND, EN, GND pad pairs
    put(ref, x, 4.0, 0, "B")                                                    # flat pads over the pack (board lifted)

# ---------------- top face
put("SW1", 0.0, 0.0, 0)
for i, (hx, hy) in enumerate(POSTS):
    put(f"H{i + 1}", hx, hy, 0)
LEDS = []
BAL_SHIFT = {"R114": 236.0, "R115": 270.0, "R113": 241.5}     # front-group ballasts off the antenna keep-out
for row in csv.DictReader(open(os.path.join(HERE, "reports", "led_table.csv"))):
    a = float(row["ring_angle_deg"])
    flip = 180.0 if row["ref"] in ("D14", "D16") else 0.0      # anode toward its neighbour's anode (scripted link)
    put(row["ref"], *polar(R_LED, a), (a + 90.0 + flip) % 360)
    ab = BAL_SHIFT.get(row["ballast"], a)
    rb = 33.7 if row["ballast"] in ("R115", "R116", "R117") else R_BAL     # clear of the module's fan-out vias
    put(row["ballast"], *polar(rb, ab), (ab + 90.0) % 360)
    LEDS.append((row["ref"], a))
# 3.3 V converter, back-left
put("U3", -10.5, 26.15, 90)          # its two thermal vias fall in the gap between J2's pole pads (underside)
put("L1", -10.5, 22.7, 180)          # pad 1 (L1 node) under pin 4, pad 2 under pin 2
put("C9", -7.6, 24.6, 90)            # VIN, beside pin 5
put("C11", -13.4, 24.6, 90)          # VOUT, beside pin 1
put("C12", -13.4, 27.9, 90)
# charger, back-right
put("U2", 10.0, 25.5, 0)
put("C8", 6.4, 25.5, 90)
put("C7", 13.6, 25.5, 90)
put("C6", 11.6, 28.9, 0)
put("R12", 8.4, 28.9, 0)
put("R16", 5.2, 28.9, 0)
put("R8", -1.9, 28.9, 0)
put("R9", 1.9, 28.9, 0)
put("R15", 15.9, 25.5, 90)
put("RT1", 17.6, 25.5, 90)
put("R17", 6.4, 22.4, 0)
put("Q10", 10.0, 21.6, 0)
put("R18", 13.6, 22.3, 90)
put("R20", 15.4, 22.3, 90)
put("R21", 17.2, 22.3, 90)
# battery path
put("F2", -16.5, 22.4, 0)
put("F1", 19.2, -19.6, 90)
put("Q1", 17.6, 17.6, 90)          # source pins down onto the VBAT band, drain up toward J3
put("Q2", 3.5, 6.5, 270)            # source pins up, drain down; over the VBATN band (B.Cu), in the middle of both packs' paths
# chips
put("U4", 7.0, -7.0, 0)              # LED driver in the open right-centre area (its ports go to all three groups)
put("C24", 7.25, -2.8, 90)           # 100 nF straight above VCC (pin 21): scripted link
put("U6", -16.5, -3.0, 0)            # definition 5.2: r 15 to 30, x axis along the board x (r 16.77)
# test pads, top, r 29.6
put("C4", 20.35, 17.0, 90)          # Q1 gate-drain (soft start), scripted links
put("R7", 21.95, 16.6, 270)          # VBAT_SW bleed (pin 1 up, toward TP8)
TP_ANG = {"TP1": 172, "TP2": 352, "TP3": 160, "TP4": 22, "TP5": 148, "TP6": 32, "TP7": 340, "TP8": 42,
          "TP9": 322, "TP10": 302, "TP11": 290, "TP12": 186, "TP13": 197, "TP14": 274, "TP15": 212}
for ref, a in TP_ANG.items():
    put(ref, *polar(R_TP, a), 0)

# ---------------- reserved areas (no floating part there), board frame polygons, per face
RESERVED = {
    "F": [
        [(-19.6, 12.4), (18.8, 12.4), (18.8, 16.0), (-19.6, 16.0)],            # VBAT band across (F.Cu)
        [(15.2, -17.6), (18.8, -17.6), (18.8, 16.0), (15.2, 16.0)],            # VBAT band, right side down to F1
        [(15.2, -19.0), (20.4, -19.0), (20.4, -16.6), (15.2, -16.6)],           # tab to F1
        [(4.6, 7.1), (7.0, 7.1), (7.0, 8.8), (4.6, 8.8)],                      # Q2 source vias (east of the VBATN band)
        [(2.0, 3.3), (5.0, 3.3), (5.0, 4.7), (2.0, 4.7)],                      # Q2 drain vias (VBATN)
        [(2.4, 22.3), (4.2, 22.3), (4.2, 25.6), (2.4, 25.6)],                  # J3 ground vias in the wire gap
        [(3.35, -32.95), (4.25, -32.95), (4.25, -23.25), (3.35, -23.25)],        # module fan-out vias (x 3.8)
        [(-1.15, -32.85), (2.85, -32.85), (2.85, -31.95), (-1.15, -31.95)],      # module fan-out vias (y -32.4)
        [(-3.95, -32.45), (-3.05, -32.45), (-3.05, -24.55), (-3.95, -24.55)],    # module ground vias (x -3.5)
        [(-16.1, 16.0), (-14.1, 16.0), (-14.1, 21.4), (-16.1, 21.4)],           # tab up to F2
        [(15.5, 19.0), (23.2, 19.0), (23.2, 20.8), (15.5, 20.8)],              # VBAT_SW from Q1's drain to its vias and TP8
        [(-19.2, 19.8), (-16.6, 19.8), (-16.6, 21.4), (-19.2, 21.4)],           # VBAT2 vias beside F2
        [(15.8, -21.4), (18.4, -21.4), (18.4, -19.2), (15.8, -19.2)],           # VBAT1 vias beside F1
    ],
    "B": [],
}
# FLOAT parts: (ref, face, anchor) - anchor = (ref, pad) whose position the search starts from, or an (x, y)
FLOAT = [
    # battery
    ("R1", "F", ("Q2", "4")), ("R2", "F", ("Q2", "4")), ("C1", "F", (16.0, 11.0)),
    ("R3", "F", (12.0, 10.0)), ("R4", "F", (12.0, 10.0)), ("C3", "F", (12.0, 10.0)),
    ("R5", "F", ("Q1", "4")), ("R6", "F", ("Q1", "4")), ("Q8", "F", ("Q1", "4")),
    ("R22", "F", ("U3", "8")), ("C10", "F", ("U3", "8")), ("R23", "F", ("U3", "10")), ("R24", "F", ("U3", "10")),
    # FAN_EN
    ("R33", "F", (10.0, 10.0)), ("R34", "F", (10.0, 10.0)), ("Q5", "F", (8.0, 12.0)), ("R10", "F", (8.0, 12.0)),
    ("R11", "F", (8.0, 12.0)), ("Q6", "F", (6.0, 9.0)), ("Q7", "F", (6.0, 9.0)), ("R37", "F", (6.0, 9.0)),
    ("R19", "F", ("U2", "6")),
    # controller
    ("C13", "F", ("U1", "3")), ("C14", "F", ("U1", "3")), ("R25", "F", ("U1", "8")), ("C15", "F", ("U1", "8")),
    ("R26", "F", ("U1", "23")), ("R31", "F", (-4.0, -17.0)), ("R32", "F", (-4.0, -17.0)),
    ("R27", "F", ("SW1", "1")), ("C16", "F", ("SW1", "1")), ("R28", "F", ("SW1", "1")),
    ("R29", "F", ("U1", "12")), ("C17", "F", ("U1", "12")), ("R30", "F", ("U1", "13")), ("C18", "F", ("U1", "13")),
    ("R38", "F", ("U1", "31")), ("R39", "F", ("J5", "6")), ("C20", "F", ("J5", "6")), ("R35", "F", ("J5", "6")),
    # switched 3.3 V, isolator
    ("Q4", "F", (-6.0, -9.0)), ("R40", "F", (-6.0, -9.0)), ("C21", "F", (-6.0, -9.0)), ("R41", "F", (-6.0, -9.0)),
    ("C22", "F", ("J5", "1")), ("R43", "F", ("J5", "1")),
    ("Q12", "F", ("J5", "3")), ("Q13", "F", ("J5", "4")), ("R44", "F", ("J5", "3")), ("R45", "F", ("J5", "4")),
    # LED driver, accelerometer
    ("C23", "F", ("U4", "21")), ("R46", "F", ("U4", "23")),
    ("C25", "F", ("U6", "9")), ("C26", "F", ("U6", "9")), ("R50", "F", ("U6", "3")),
    # buzzer
    ("Q9", "F", ("BZ1", "1")), ("R49", "F", ("BZ1", "1")), ("D21", "F", ("BZ1", "1")),
    ("C27", "F", ("U7", "5")), ("R47", "F", ("U7", "2")), ("C28", "F", ("U7", "2")), ("R48", "F", ("U7", "1")),
]
TOP_R_MAX = 28.1        # floating top parts stay inside the test-pad ring
