"""Two checks of the netlist KiCad exports from the schematic (python3 check_netlist.py, plain Python 3):
1. every pin is on the net make_schematic.py intended (reports/schematic_nets.txt) - catches writer errors;
2. an INDEPENDENT table, typed from the design definition (5.2, 5.5, 5.6) and the pin lists of R10 section 7
   (pin number -> pin function -> the net that function must be on), for every IC, transistor and connector.
   This catches a wrong pin number in the generator (a symbol pin used for the wrong function)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.sexp import load, find, find_all  # noqa: E402

n = load(os.path.join(HERE, "P1_M-E01_head-board.net"))
got = {}
for net in find_all(find(n, "nets"), "net"):
    name = str(find(net, "name")[1]).lstrip("/")
    for x in find_all(net, "node"):
        got[(str(find(x, "ref")[1]), str(find(x, "pin")[1]))] = name

want = {}
for line in open(os.path.join(HERE, "reports", "schematic_nets.txt")):
    parts = line.split()
    for node in parts[1:]:
        ref, pin = node.rsplit(".", 1)
        want[(ref, pin)] = parts[0]
bad1 = [f"{r}.{p}: intended {v}, netlist {got.get((r, p))}" for (r, p), v in sorted(want.items()) if got.get((r, p)) != v]

GND_MINI = [1, 2, 11, 14] + list(range(36, 54))
IND = {  # ref: {pin: (function from the maker's pin list, required net)}
    "U1": {3: ("3V3", "+3V3"), 8: ("EN", "ESP_EN"), 12: ("GPIO0", "NTC_BOARD"), 13: ("GPIO1", "NTC_CELL"),
           5: ("GPIO2", "SCL"), 6: ("GPIO3", "BATSENSE"), 18: ("GPIO4", "BTN_IN"), 19: ("GPIO5", "PGOOD_N"),
           20: ("GPIO6", "CHG_CE"), 21: ("GPIO7", "FG_IN"), 22: ("GPIO8", "SDA"), 23: ("GPIO9", "BOOT_N"),
           16: ("GPIO10", "FAN_EN_MCU"), 26: ("GPIO18 USB D-", "USB_DN"), 27: ("GPIO19 USB D+", "USB_DP"),
           30: ("GPIO20", "ACC_INT"), 31: ("GPIO21", "SPEED_PWM"), **{g: ("GND", "GND") for g in GND_MINI}},
    "U2": {1: ("TS", "TS_NTC"), 2: ("BAT", "VBAT"), 3: ("BAT", "VBAT"), 4: ("CE#", "CHG_CE"), 5: ("EN2", "ILIM_HI"),
           6: ("EN1", "CHG_EN1"), 7: ("PGOOD#", "PGOOD_N"), 8: ("VSS", "GND"), 9: ("CHG#", "CHG_N"),
           10: ("OUT", "VSYS"), 11: ("OUT", "VSYS"), 12: ("ILIM", "ILIM_R"), 13: ("IN", "VBUS"), 14: ("TMR", "TMR_R"),
           15: ("SYSOFF", "GND"), 16: ("ISET", "ISET_R"), 17: ("pad VSS", "GND")},
    "U3": {1: ("VOUT", "+3V3"), 2: ("L2", "BB_L2"), 3: ("PGND", "GND"), 4: ("L1", "BB_L1"), 5: ("VIN", "VSYS"),
           6: ("EN", "VSYS"), 7: ("PS/SYNC", "VSYS"), 8: ("VINA", "BB_VINA"), 9: ("GND", "GND"), 10: ("FB", "BB_FB"),
           11: ("pad", "GND")},
    "U4": {1: ("P1_0", "LED_R_F"), 16: ("P1_6", "LED_R_R"), 13: ("P0_7", "LED_A_R"), 3: ("P1_2", "LED_R_L"), 4: ("P1_3", "V3SW_EN_N"),
           5: ("P0_0", "LED_W_F"), 6: ("P0_1", "LED_W_R"), 7: ("P0_2", "LED_W_L"), 8: ("P0_3", "LED_A_F"), 9: ("GND", "GND"),
           11: ("P0_5", "LED_A_L"), 12: ("P0_6", "CHG_N"), 14: ("P1_4", "BUZ_EN"),
           15: ("P1_5", "ILIM_HI"), 18: ("AD0", "GND"), 19: ("SCL", "SCL"), 20: ("SDA", "SDA"), 21: ("VCC", "+3V3"),
           23: ("RST#", "AW_RST_N"), 24: ("AD1", "GND"), 25: ("pad", "GND")},
    "U5": {1: ("I/O1", "USB_DN"), 6: ("I/O1", "USB_DN"), 3: ("I/O2", "USB_DP"), 4: ("I/O2", "USB_DP"), 2: ("GND", "GND"),
           5: ("VBUS ref", "+3V3")},
    "U6": {1: ("SCL", "SCL"), 2: ("CS", "+3V3"), 3: ("SA0", "ACC_SA0"), 4: ("SDA", "SDA"), 5: ("reserved", "GND"),
           6: ("GND", "GND"), 7: ("GND", "GND"), 8: ("GND", "GND"), 9: ("VDD", "+3V3"), 10: ("VDD_IO", "+3V3"),
           12: ("INT1", "ACC_INT")},
    "U7": {1: ("A", "BUZ_EN"), 2: ("B", "BUZ_RC"), 3: ("GND", "GND"), 4: ("Y", "BUZ_OSC"), 5: ("VCC", "+3V3")},
    "Q1": {1: ("S", "VBAT"), 2: ("S", "VBAT"), 3: ("S", "VBAT"), 4: ("G", "Q1_GATE"), 5: ("D", "VBAT_SW")},
    "Q2": {1: ("S", "GND"), 2: ("S", "GND"), 3: ("S", "GND"), 4: ("G", "Q2_GATE"), 5: ("D", "VBATN")},
    "Q4": {1: ("G", "Q4_GATE"), 2: ("S", "+3V3"), 3: ("D", "+3V3_SW")},
    "Q9": {1: ("G", "BUZ_OSC"), 2: ("S", "+3V3"), 3: ("D", "BUZ_DRV")},
    "Q5": {1: ("G", "USB_GATE"), 2: ("S", "GND"), 3: ("D", "FAN_EN")},
    "Q6": {1: ("G", "SW3V3_DOWN"), 2: ("S", "GND"), 3: ("D", "FAN_EN")},
    "Q7": {1: ("G", "+3V3_SW"), 2: ("S", "GND"), 3: ("D", "SW3V3_DOWN")},
    "Q8": {1: ("G", "FAN_EN"), 2: ("S", "GND"), 3: ("D", "Q1_DRV")},
    "Q10": {1: ("G", "ILIM_HI"), 2: ("S", "GND"), 3: ("D", "CHG_EN1")},
    "Q12": {1: ("G", "+3V3_SW"), 2: ("S cable side", "SDA_C"), 3: ("D controller side", "SDA")},
    "Q13": {1: ("G", "+3V3_SW"), 2: ("S cable side", "SCL_C"), 3: ("D controller side", "SCL")},
    "J1": {1: ("PH pin 1: pack +", "VBAT1"), 2: ("PH pin 2: pack -", "VBATN")},
    "J2": {1: ("pole 1: pack +", "VBAT2"), 2: ("pole 2: pack -", "VBATN")},
    "J3": {1: ("pole 1: red, + to E2-J2 pole 1", "VBAT_SW"), 2: ("pole 2: black, to E2-J2 pole 3", "GND")},
    "J4": {"A4": ("VBUS", "VBUS"), "A9": ("VBUS", "VBUS"), "B4": ("VBUS", "VBUS"), "B9": ("VBUS", "VBUS"),
           "A1": ("GND", "GND"), "A12": ("GND", "GND"), "B1": ("GND", "GND"), "B12": ("GND", "GND"),
           "A5": ("CC1", "CC1"), "B5": ("CC2", "CC2"), "A6": ("D+", "USB_DP"), "B6": ("D+", "USB_DP"),
           "A7": ("D-", "USB_DN"), "B7": ("D-", "USB_DN"), "S1": ("shield", "GND")},
    "J5": {1: ("cable 1 +3V3_SW", "+3V3_SW"), 2: ("cable 2 GND", "GND"), 3: ("cable 3 SDA", "SDA_C"),
           4: ("cable 4 SCL", "SCL_C"), 5: ("cable 5 SPEED", "SPEED"), 6: ("cable 6 FG/nFAULT", "FG")},
    "BZ1": {1: ("+", "BUZ_P"), 2: ("-", "GND")},
    "D20": {1: ("cathode", "VBUS"), 2: ("anode", "GND")},
    "D21": {1: ("cathode", "BUZ_P"), 2: ("anode", "GND")},
}
bad2, ok2 = [], 0
for ref, pins in IND.items():
    for pin, (fn, net) in pins.items():
        g = got.get((ref, str(pin)))
        if g != net:
            bad2.append(f"{ref}.{pin} ({fn}): must be {net}, netlist {g}")
        else:
            ok2 += 1
# the ESP32 pins that must stay open
for p in (4, 7, 9, 10, 15, 17, 24, 25, 28, 29, 32, 33, 34, 35):
    g = got.get(("U1", str(p)))
    if g is not None and not g.startswith("unconnected"):
        bad2.append(f"U1.{p} (NC) must be open, netlist {g}")
out = [f"1. {len(want)} intended pin connections against {len(got)} netlist pins: {len(bad1)} mismatches"] + \
      ["   " + b for b in bad1] + \
      [f"2. independent pin-function table: {ok2} pins as required, {len(bad2)} wrong"] + ["   " + b for b in bad2]
print("\n".join(out))
open(os.path.join(HERE, "reports", "netlist_check.txt"), "w").write("\n".join(out) + "\n")
sys.exit(1 if (bad1 or bad2) else 0)
