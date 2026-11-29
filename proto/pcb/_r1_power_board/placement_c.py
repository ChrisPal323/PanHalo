# Revision C placement (CAD frame: board centre (0, 0), x right, y to the back of the lid; degrees; side F/B).
# Read by make_board.py. Bottom-side parts sit over pockets in the plate (board_interfaces.md PB-3); the plate
# touches the board only on the islands of islands.json and round the three holes.
PLACE = {
    # ---------------- connectors (top)
    "J1": (13.75, 12.5, 180),            # 12-way cable, pin 1 at +x (head board HB-1)
    "J3": (-10.05, -3.4, 0),             # thermostat plug-in, plug toward the notch
    "J7": (-0.43, -3.4, 0),              # motor U V W plug-in, plug toward the notch
    "J4": (15.9, -3.4, 0),               # Hall board cable (PH 3, vertical), right lobe
    "J5": (-20.85, 1.5, 90),              # exhaust probe (XH 2, vertical), left edge
    "J2": (-15.05, 6.0, 0),               # spare blower, bench (1x4 2.54)
    "J8": (-11.48, 18.3, 90),            # ESC fall-back (1x3 2.54), left crescent
    # ---------------- motor driver (top, island U6)
    "U6": (1.5, 4.6, 0),
    "C36": (-3.4, 2.7, 90), "C38": (-3.85, 7.4, 90), "L2": (-7.4, 6.9, 180),
    "C39": (-8.9, 2.9, 0), "C35": (-5.3, 0.1, 180), "C33": (-1.5, -0.1, 0), "C37": (6.7, 5.9, 90),
    # ---------------- boost (top, island U1+L1)
    "U1": (12.6, 4.6, 180), "L1": (19.8, 3.6, 270), "C13": (8.95, 5.8, 90), "C1": (18.2, 11.9, 90),
    "C4": (15.5, 7.5, 90), "C5": (15.5, 5.5, 270), "R2": (15.5, 3.5, 90), "C7": (14.0, 8.3, 90),
    "C3": (11.7, 8.75, 0), "C6": (13.7, 1.0, 0),
    "R5": (7.6, 1.0, 0), "R3": (11.0, 1.0, 0), "R6": (7.6, -0.3, 0), "R4": (11.0, -0.3, 0),
    "C9": (13.1, -0.3, 0), "C8": (11.4, -1.8, 0),
    # ---------------- Hall series parts (top, right edge)
    "R13": (23.2, -2.6, 90), "R15": (23.2, -5.3, 90),
    # ---------------- bottom: eFuse, shunt, monitors (over the pocket under J3/J7 and their plugs)
    "U2": (-10.4, -10.8, 90, "B"), "R14": (-5.0, -8.6, 90, "B"), "NT1": (-3.7, -7.14, 0, "B"),
    "NT2": (-3.7, -10.06, 0, "B"), "U3": (-0.5, -8.6, 0, "B"), "C17": (-0.5, -11.4, 0, "B"),
    "C15": (-6.8, -13.6, 90, "B"), "R7": (-11.6, -16.45, 90, "B"), "R8": (-13.0, -16.2, 90, "B"),
    "U5": (2.4, -14.7, 90, "B"),
    "C22": (6.8, -13.4, 0, "B"), "R17": (6.8, -14.6, 0, "B"), "C23": (6.8, -15.8, 0, "B"),
    "R18": (9.2, -13.4, 0, "B"), "C24": (9.2, -14.6, 0, "B"), "R19": (9.2, -15.8, 0, "B"),
    "R20": (11.6, -13.4, 0, "B"), "C25": (11.6, -14.6, 0, "B"), "R21": (11.6, -15.8, 0, "B"),
    "R22": (6.8, -17.2, 0, "B"), "C26": (9.2, -17.2, 0, "B"),
    "C11": (-8.2, -16.6, 0, "B"), "C12": (-3.2, -16.6, 0, "B"), "C10": (-9.6, -19.2, 0, "B"),
    "U4": (-19.0, 10.5, 90),
    # ---------------- bottom: VM bulk and buck output beside the U6 island
    "C30": (-6.0, 0.6, 0, "B"), "C31": (-6.0, 3.05, 0, "B"), "C32": (-6.0, 5.5, 0, "B"),
    "C34": (-1.0, 0.2, 0, "B"), "C40": (-10.5, 4.0, 90, "B"),
    # ---------------- bottom: between the islands (board temperature, DRVOFF)
    "Q3": (7.8, 6.0, 0, "B"), "C21": (-18.6, 14.4, 0),
    # ---------------- bottom: above the U6 island (logic pins), under J1's front edge
    # rev C routing: one row at y 9.0 (R35-R38 removed: those pins are tied to ground), so that a row of vias fits
    # at y 7.95 between the chip's top pins (top side) and the resistors (bottom side)
    "R39": (-3.7, 9.0, 0, "B"), "R34": (-1.7, 9.0, 0, "B"), "R32": (2.1, 9.0, 0, "B"), "R33": (4.1, 9.0, 0, "B"),
    "R31": (6.1, 9.0, 0, "B"), "R30": (8.2, 8.9, 0, "B"),
    "Q4": (-6.7, 8.65, 0, "B"), "Q5": (-10.7, 8.65, 0, "B"), "R40": (-13.3, 8.8, 90, "B"),
    # ---------------- bottom: under J1's back edge (PWM, tach, ESC, FAN_EN, +3V3_SW)
    "Q1": (7.0, 16.4, 0, "B"), "Q2": (11.6, 16.4, 0, "B"), "R9": (6.2, 19.2, 0, "B"), "R10": (8.8, 19.2, 0, "B"),
    "R11": (16.4, 15.4, 90, "B"), "R23": (17.8, 15.4, 90, "B"), "C18": (11.6, 19.2, 0, "B"),
    "R41": (14.2, 19.0, 0, "B"), "R1": (3.6, 15.6, 90, "B"), "C16": (-15.4, 15.6, 0, "B"),
    "C2": (19.5, 9.5, 0, "B"),
    # ---------------- test pads (top): running checks where a probe reaches them (single-digit numbers there, so the
    # labels fit between the pads; TP14 has room above); the others under the plugs
    "TP1": (6.5, 17.8, 0), "TP2": (9.0, 17.8, 0), "TP7": (11.5, 17.8, 0), "TP14": (14.0, 17.8, 0),
    "TP4": (5.25, 20.3, 0), "TP5": (7.75, 20.3, 0), "TP3": (10.25, 20.3, 0), "TP13": (4.2, -16.1, 0),
    "TP11": (-7.2, -15.8, 0), "TP6": (-7.2, -18.3, 0), "TP12": (-0.8, -16.1, 0), "TP8": (1.7, -16.1, 0),
    "TP15": (-0.8, -13.6, 0), "TP9": (1.7, -13.6, 0), "TP10": (4.2, -13.6, 0),
}
