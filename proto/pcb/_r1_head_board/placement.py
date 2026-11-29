"""Placement of every part on the head board, revision B (27 Nov 2026).

CAD frame (DESIGN.md section 2 and proto/cad/p1/INTERFACES.md): board centre (0, 0), x right, y up toward
the USB-C (+y = back of the lid), seen from the TOP. Bottom-side parts are given at their top-view position.
KiCad's fabrication frame is this one shifted by (41, 41).

Each entry: ref -> (x, y, rotation_deg, side). For a bottom part KiCad applies the rotation and then the
left-right flip; make_board.py checks the result for every part whose direction matters.

Zones that drive the placement (INTERFACES section 3, DESIGN.md section 9):
  bottom  pack strip |y| < 11 (x -40 .. +41): no parts except the charger thermistor TH1;
          shell posts under the four holes: no part within r 4.5 of a hole centre;
          J1's plug (x 13.3 .. 22.5, y 11 .. 21.3) and the approach of the battery leads to its wire face
          (x 4 .. 13.3, y 11 .. 21.3): no parts;
          antenna keep-out of U1 (x +-9.5, y < -33.55, every layer).
  top     button cap r < 22.6: only the user button SW1 and flat test pads;
          screw heads: no part within r 4.0 of a hole centre; light ring r >= 38.5: only the LEDs;
          through-hole pin tails (1.8 mm tall) only under the fixed top cap (r 23.5 .. 37.5).
"""
import math

R_LED = 39.5      # LED centres (INTERFACES section 3)
R_BAL = 37.1      # ballast resistors, radial, inside the LEDs
HOLE_ANGLES = (60, 120, 240, 300)
HOLES = [(37 * math.cos(math.radians(t)), 37 * math.sin(math.radians(t))) for t in HOLE_ANGLES]
USB_Y = 37.40     # J4 origin: its mouth (footprint y +3.70) at y +41.10 (INTERFACES B7)
J2_PIN1 = (13.75, 25.0)   # J2 pin 1 (VBAT_SW); pins 2..12 every 2.5 mm toward -x
J1_PIN1 = (31.0, 14.30)   # J1 pin 1 (BAT+); pin 2 (BAT-) at y +18.11; the plug mates toward -x
MODULE = (0.0, -26.45)    # U1 origin: antenna end at y -39.60, pin end at y -19.50

P = {
    # ================================================================ TOP side
    "SW1": (0.0, 0.0, 0, "F"),                    # user button, under the button cap's post
    "SW2": (-8.6, 29.6, 0, "F"),                  # BOOT
    "SW3": (0.0, 29.6, 0, "F"),                   # RESET
    # LED driver and its parts (left)
    "U4": (-27.0, -4.0, 0, "F"),
    # rev B2: decoupling and reset pull-up above the driver, clear of the pins' escape on every side
    "C24": (-25.5, 0.7, 0, "F"), "C23": (-30.0, 0.6, 0, "F"), "R46": (-27.75, 1.3, 270, "F"),
    # charger U2 (rot 270: BAT and TS pins toward +y, IN toward +x, OUT toward -y) beside the pack, not over it
    "U2": (24.6, 13.2, 270, "F"),
    "C8": (24.6, 16.5, 0, "F"),                   # BAT 10 uF
    "C6": (27.6, 10.2, 270, "F"),                 # IN 1 uF 50 V, below the VBUS via (rev B2)
    "C7": (24.75, 9.35, 270, "F"),               # OUT (VSYS) 10 uF, right under the VSYS pins 10-11 (rev B2)
    "R17": (21.0, 16.0, 0, "F"),                  # CE pull-down (rev B2: clear of pin 5's escape)
    "R15": (26.5, 6.9, 270, "F"),                 # ILIM 1.2 k, at the end of pin 12's escape (rev B2)
    # rev B2: TMR and ISET resistors right of the charger's pins 14 and 16 (straight, short connections);
    # the switched ISET2 branch (R13, Q9, R14) is gone (DESIGN.md 3.2)
    "R16": (27.6, 13.75, 90, "F"),                # TMR 68 k: pad 1 in line with pin 14
    "R12": (27.8, 16.15, 0, "F"),                 # ISET 1.0 k: pad 1 above pin 16
    "R18": (24.4, 6.1, 90, "F"),                  # ILIM_HI (EN2) pull-down
    "Q10": (26.4, 2.8, 0, "F"), "R19": (23.4, 2.6, 90, "F"),    # EN1 inverter, EN1 pull-up
    "R20": (24.4, -1.0, 0, "F"), "R21": (27.6, -1.0, 0, "F"),   # PGOOD and CHG pull-ups
    # battery-rail switch Q1 (bottom) gate network, VBAT_SW parts, cell-voltage divider (top, over Q1);
    # BAT_P reaches the top through the via at (23.1, 25.6), Q1's gate through the via at (22.2, 22.0)
    "Q8": (19.4, 20.2, 0, "F"),
    "R5": (21.2, 25.7, 180, "F"), "R6": (19.0, 23.4, 90, "F"),
    "C4": (14.4, 21.9, 90, "F"),                  # pad 2 (VBAT_SW) in the top VBAT_SW area round J2 pins 1-2
    "C5": (16.4, 22.6, 270, "F"), "R7": (16.6, 26.8, 0, "F"),
    "R3": (23.45, 27.7, 90, "F"),
    # reverse-polarity FET Q2 beside J1's pin 2 (its top pad), drain pad toward it
    "Q2": (26.0, 19.6, 0, "F"),
    "R1": (31.0, 11.6, 0, "F"), "R2": (22.1, 19.0, 90, "F"),
    # ================================================================ BOTTOM side, +y half
    "J4": (0.0, USB_Y, 180, "B"),                 # USB-C, mouth toward +y
    "R8": (-3.6, 29.7, 90, "B"), "R9": (4.0, 29.7, 90, "B"),
    "U5": (-7.6, 29.9, 90, "B"),
    "D20": (9.0, 30.0, 0, "B"),
    "J2": (J2_PIN1[0], J2_PIN1[1], 0, "B"),       # pin 1 at +x, body's deep side toward -y
    "J1": (J1_PIN1[0], J1_PIN1[1], 90, "B"),      # right-angle, plug toward -x
    "F1": (26.0, 23.8, 0, "B"),
    "Q1": (20.5, 24.0, 0, "B"),
    "C1": (24.0, 27.0, 0, "B"),
    # FAN_EN vetoes between J2 and the pack strip
    "Q5": (1.0, 18.6, 0, "B"), "R11": (1.0, 15.6, 0, "B"), "R10": (1.0, 13.6, 0, "B"),
    "R34": (-2.4, 18.6, 90, "B"),
    "Q3": (-5.4, 18.6, 0, "B"), "R35": (-5.4, 15.6, 0, "B"), "C19": (-5.4, 13.6, 0, "B"),
    "Q6": (-9.4, 18.6, 0, "B"), "R37": (-9.4, 15.6, 0, "B"),
    "Q7": (-13.4, 18.6, 0, "B"),
    # bench jumper (pin tails under the fixed top cap)
    "JP1": (-20.6, 24.6, 0, "B"),
    # switched +3V3_SW and the I2C isolator, left of J2
    "Q4": (-25.0, 24.4, 0, "B"), "R40": (-28.4, 24.4, 90, "B"), "C21": (-30.2, 24.4, 90, "B"),
    "Q11": (-25.0, 20.6, 0, "B"), "R41": (-28.4, 20.6, 90, "B"), "R42": (-30.2, 20.6, 90, "B"),
    "C22": (-17.6, 14.2, 0, "B"), "R43": (-17.6, 12.4, 0, "B"),
    "Q12": (-22.6, 16.4, 0, "B"), "Q13": (-26.8, 16.4, 0, "B"),
    "R44": (-30.2, 16.6, 90, "B"), "R45": (-32.0, 16.6, 90, "B"),
    # ================================================================ BOTTOM side, -y half
    "U1": (MODULE[0], MODULE[1], 180, "B"),       # ESP32-C3-WROOM-02, antenna toward -y (board edge)
    "TH1": (-3.5, 0.0, 0, "B"),                   # charger thermistor, faces the pack through a gap pad
    # module, pins 1..9 side (x -8.75): +3V3, EN, BTN, PGOOD, CHG_CE, TACH, SDA, BOOT, GND
    "C13": (-11.9, -34.4, 90, "B"), "C14": (-11.8, -31.4, 0, "B"),
    "R25": (-11.8, -29.6, 0, "B"), "C15": (-14.9, -27.1, 90, "B"),
    "R28": (-11.8, -27.8, 0, "B"), "R27": (-11.8, -26.0, 0, "B"), "C16": (-14.9, -23.4, 90, "B"),
    "R39": (-11.8, -24.2, 0, "B"), "C20": (-11.8, -22.4, 0, "B"),
    "R31": (-14.9, -20.2, 90, "B"), "R26": (-11.8, -20.6, 0, "B"),
    # module, pins 10..18 side (x +8.75): FAN_EN, CART, PWM, D-, D+, BATSENSE, SCL, NTC_CELL, NTC_EXH
    "R33": (11.8, -20.6, 0, "B"), "R36": (11.8, -22.4, 0, "B"), "R38": (11.8, -24.2, 0, "B"),
    "R4": (11.8, -26.0, 0, "B"), "C3": (11.8, -27.8, 0, "B"), "R32": (14.9, -24.4, 90, "B"),
    "R30": (11.8, -29.6, 0, "B"), "C18": (14.6, -21.0, 90, "B"),
    "R29": (11.8, -31.4, 0, "B"), "C17": (11.9, -34.4, 90, "B"),
    # 3.3 V buck-boost (right, beside the pack): VOUT and the inductor pins face +x, output caps above
    "U3": (21.0, -17.0, 0, "B"),
    "L1": (26.0, -17.0, 90, "B"),
    "C9": (21.4, -20.4, 0, "B"),
    "C11": (21.6, -13.4, 0, "B"), "C12": (25.4, -13.4, 180, "B"),
    "R22": (17.2, -18.4, 90, "B"), "C10": (17.2, -15.4, 90, "B"),
    "R23": (18.4, -13.0, 0, "B"), "R24": (15.4, -13.0, 0, "B"),
    # cell probe header (left, beside the pack)
    "J3": (-28.0, -17.0, 0, "B"),
}
for i, (hx, hy) in enumerate(HOLES):
    P[f"H{i + 1}"] = (hx, hy, 0, "F")

# LEDs (top, tangential) and their ballast resistors (top, radial, at the cathode's angle)
LED_ANG, LED_BAL = {}, {}
LED_FLIP = {"D16"}        # cathode on the counter-clockwise side, so its ballast stays out of the antenna keep-out
for line in open(__file__.replace("placement.py", "reports/led_table.csv")).read().splitlines()[1:]:
    ref, seg, col, ang, bal = line.split(",")
    LED_ANG[ref] = float(ang)
    LED_BAL[ref] = bal
    a = math.radians(float(ang))
    flip = ref in LED_FLIP
    P[ref] = (R_LED * math.cos(a), R_LED * math.sin(a), float(ang) + (270.0 if flip else 90.0), "F")
    ac = a + (0.7875 if flip else -0.7875) / R_LED   # cathode (pad 1): clockwise side, unless flipped
    P[bal] = (R_BAL * math.cos(ac), R_BAL * math.sin(ac), math.degrees(ac) + 180.0, "F")

# test pads: flat copper under the button cap (top), round the user button, in two rings
# test pads (rev B2): flat copper under the button cap (top), each on the way of its own net's route
TP_POS = {"TP5": (9.5, 180), "TP6": (9.5, 90), "TP1": (9.5, 270), "TP20": (9.5, 315), "TP14": (9.5, 0),
          "TP4": (16.5, 0), "TP12": (16.5, 30), "TP11": (16.5, 60), "TP13": (16.5, 330), "TP2": (16.5, 210)}
for ref, (r, ang) in TP_POS.items():
    a = math.radians(ang)
    P[ref] = (r * math.cos(a), r * math.sin(a), 0, "F")
# TP3 (BAT_P) sits beside the battery path, not under the button cap: a BAT_P track must be 0.8 mm wide
# (HighCurrent class), so it is joined by a short scripted track to the BAT_P via at (23.1, 25.6)
P["TP3"] = (26.5, 23.5, 0, "F")
