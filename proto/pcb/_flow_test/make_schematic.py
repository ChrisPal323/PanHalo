"""Flow-test board, step 1: write the schematic (flow_test.kicad_sch).

A tiny board that uses the same kinds of parts as the P1 head board:
USB-C 16-pin socket (HRO TYPE-C-31-M-12), CC pull-downs, a 3.3 V regulator,
a green LED that lights while a tactile switch is pressed, a 4-pin JST XH
through-hole connector carrying USB power and data, a 2-pin JST PH SMD
connector carrying 3.3 V, and two M2 mounting holes.

It is a test of the tool chain, not a product. LCSC numbers are from memory and
marked "unverified" until checked on jlcpcb.com/parts.

Run inside the KiCad chroot:   kpython make_schematic.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic  # noqa: E402

UNV = "unverified (recalled; check jlcpcb.com/parts before ordering)"


def part(lcsc, mpn, maker, tier, status=UNV, rot=None):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status}
    if rot is not None:
        f["JLC_Rotation"] = rot
    return f


FAULT = os.environ.get("FLOW_FAULT", "")   # for the negative tests only (see negative_tests.py)
OUT = os.environ.get("FLOW_OUT", os.path.join(HERE, "flow_test.kicad_sch"))

sch = Schematic("flow_test", "PanHalo P1 PCB flow test (not a product)", rev="A", date="2026-11-24",
                company="PanHalo",
                comments=["Proves: schematic -> ERC -> layout -> autoroute -> DRC -> JLC files -> STEP",
                          "LCSC numbers recalled, not verified: check before any order"])

# USB-C receptacle, 16 pins (USB 2.0); footprint from the project library (adds a 3D model)
J1 = sch.add("Connector:USB_C_Receptacle_USB2.0_16P", "J1", "TYPE-C-31-M-12", (50.8, 88.9),
             footprint="panhalo_p1:USB_C_Receptacle_HRO_TYPE-C-31-M-12",
             fields=part("C165948", "TYPE-C-31-M-12", "HRO (Korean Hroparts)", "extended"))
R1 = sch.add("Device:R", "R1", "5.1k", (88.9, 99.06), footprint="Resistor_SMD:R_0603_1608Metric",
             fields=part("C23186", "0603WAF5101T5E", "UNI-ROYAL", "basic"))
R2 = sch.add("Device:R", "R2", "5.1k", (101.6, 99.06), footprint="Resistor_SMD:R_0603_1608Metric",
             fields=part("C23186", "0603WAF5101T5E", "UNI-ROYAL", "basic"))
U1 = sch.add("Regulator_Linear:AMS1117-3.3", "U1", "AMS1117-3.3", (139.7, 76.2),
             fields=part("C6186", "AMS1117-3.3", "Advanced Monolithic Systems", "basic"))
C1 = sch.add("Device:C", "C1", "10uF", (124.46, 83.82), footprint="Capacitor_SMD:C_0805_2012Metric",
             fields=part("C15850", "CL21A106KAYNNNE", "Samsung Electro-Mechanics", "basic"))
C2 = sch.add("Device:C", "C2", "22uF", (157.48, 83.82), footprint="Capacitor_SMD:C_0805_2012Metric",
             fields=part("C45783", "CL21A226MAQNNNE", "Samsung Electro-Mechanics", "basic"))
R3 = sch.add("Device:R", "R3", "1k", (180.34, 83.82), footprint="Resistor_SMD:R_0603_1608Metric",
             fields=part("C21190", "0603WAF1001T5E", "UNI-ROYAL", "basic"))
D1 = sch.add("Device:LED", "D1", "Green", (193.04, 99.06), footprint="LED_SMD:LED_0603_1608Metric",
             fields=part("C72043", "19-217/GHC-YR1S2/3T", "Everlight", "basic"))
SW1 = sch.add("Switch:SW_Push", "SW1", "TS-1187A-B-A-B", (215.9, 99.06),
              footprint="panhalo_p1:SW_Push_1P1T_XKB_TS-1187A",
              fields=part("C318884", "TS-1187A-B-A-B", "XKB Connection", "basic"))
J2 = sch.add("Connector_Generic:Conn_01x04", "J2", "B4B-XH-A", (101.6, 134.62),
             footprint="Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical",
             fields=part("C144395", "B4B-XH-A(LF)(SN)", "JST", "extended"))
J3 = sch.add("Connector_Generic:Conn_01x02", "J3", "S2B-PH-SM4-TB", (165.1, 134.62),
             footprint="panhalo_p1:JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal",
             fields=part("C295747", "S2B-PH-SM4-TB(LF)(SN)", "JST", "extended"))
H1 = sch.add("Mechanical:MountingHole", "H1", "M2", (226.06, 134.62), footprint="MountingHole:MountingHole_2.2mm_M2")
H2 = sch.add("Mechanical:MountingHole", "H2", "M2", (238.76, 134.62), footprint="MountingHole:MountingHole_2.2mm_M2")

# --- nets -------------------------------------------------------------------
c = sch.connect
c(J1, "A4", "VBUS", flag=(FAULT != "no_pwr_flag"))   # A4, A9, B4, B9 stacked
c(J1, "A1", "GND", flag=True)           # A1, A12, B1, B12 stacked
c(J1, "S1", "GND")                      # shell to ground (test board; the real board decides)
c(J1, "A5", "CC1")
c(J1, "B5", "CC2")
c(J1, "A6", "USB_DP")
c(J1, "B6", "USB_DP")
c(J1, "A7", "USB_DN")
c(J1, "B7", "USB_DN")
if FAULT != "open_pin":
    sch.no_connect(J1, "A8")
sch.no_connect(J1, "B8")
c(R1, "1", "CC1")
c(R1, "2", "GND")
c(R2, "1", "CC2")
c(R2, "2", "GND")
c(U1, "3", "VBUS")
c(U1, "1", "GND")
c(U1, "2", "+3V3")
c(C1, "1", "VBUS")
c(C1, "2", "GND")
c(C2, "1", "+3V3")
c(C2, "2", "GND")
c(R3, "1", "+3V3")
c(R3, "2", "LED_A")
c(D1, "2", "LED_A")
c(D1, "1", "LED_K")
c(SW1, "1", "LED_K")
c(SW1, "2", "GND")
c(J2, "1", "VBUS")
c(J2, "2", "USB_DN")
c(J2, "3", "USB_DP")
c(J2, "4", "GND")
c(J3, "1", "+3V3")
c(J3, "2", "GND")

sch.text("Flow test only. J2 carries USB power and data out (VBUS, D-, D+, GND);", (40.64, 160.02))
sch.text("J3 gives 3.3 V; press SW1 to light D1. LCSC numbers: recalled, unverified.", (40.64, 165.1))

left = sch.unconnected_pins()
if left and not FAULT:
    raise SystemExit(f"unconnected pins: {left}")
out = OUT
sch.save(out)
print("wrote", out)
for n, nodes in sorted(sch.nets.items()):
    print(f"  {n:8s} {' '.join(r + '.' + p for r, p in nodes)}")
