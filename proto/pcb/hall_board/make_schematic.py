"""Hall board M-E03 (PanHalo P1), revision 2: write P1_M-E03_hall-board.kicad_sch.

Run inside the KiCad chroot:   kpython make_schematic.py
Design note: DESIGN.md. Every LCSC number is 'unverified' (the founder checks each on jlcpcb.com/parts).
The circuit of the first revision (../_r1_hall_board) is kept for the switch; outline, sockets, the deck sensor and
the intake-probe socket are new (design definition docs/P1_architecture_r2.md 5.4, 5.5).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

NAME = "P1_M-E03_hall-board"
# Drum-cable socket order [DEF 5.5], valid for a ready-made cable wired pin 1 to pin 1 (gate G4 beeps it). If G4 finds
# the cable wired pin 1 to pin 5, reverse this tuple and re-run every script and the release (DESIGN.md section 5).
J1_ORDER = ("+3V3_SW", "GND", "HALL", "T_INTAKE", "T_DECK")
J2_ORDER = ("T_INTAKE", "GND")

WEB = "unverified (seen in a web search 2026-11-28; check jlcpcb.com/parts before ordering)"
WEBFB = "unverified (seen in a web search by the fan-board job 2026-11-28; check jlcpcb.com/parts before ordering)"
REC = "unverified (recalled; check jlcpcb.com/parts before ordering)"


def F(lcsc, mpn, maker, tier, status, temp, **kw):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status,
         "Temp_Rating": temp, "JLC_Rotation": "0"}
    f.update({k: str(v) for k, v in kw.items()})
    return f


sch = Schematic(NAME, "PanHalo P1 Hall board M-E03", rev="2", date="2026-11-28", company="PanHalo",
                paper="A4",
                comments=["Cartridge sensor (Hall switch over the chimney's magnet), deck temperature, intake-probe socket",
                          "Design note: proto/pcb/hall_board/DESIGN.md. LCSC numbers UNVERIFIED (see the fields)",
                          "J1 drum cable to the fan board E2-J5: 1 +3V3_SW, 2 GND, 3 HALL, 4 T_INTAKE, 5 T_DECK",
                          "J2 intake probe M-E04: 1 T_INTAKE, 2 GND. NTC pull-ups (3.3 k) are on the fan board"],
                libs=SymbolLibs({"sensor": os.path.join(HERE, "..", "lib_sensor", "sensor.kicad_sym")}))
c = sch.connect

sch.text("CARTRIDGE SENSOR: omnipolar Hall switch, output low when a magnet is under it (cartridge in)", (25.4, 30.48),
         size=1.5)
U1 = sch.add("sensor:TMAG5231C1DQDMRR", "U1", "TMAG5231C1DQDMRR", (76.2, 63.5),
             fields=F("C5220594", "TMAG5231C1DQDMRR", "Texas Instruments", "extended", WEB,
                      "-40..125 C ambient, TJ 150 C [TI SLYS042D]; X2SON-4 0.4 mm tall",
                      Second_Choice="TMAG5231C1GQDMRR (C5220595 [web]): same pins and thresholds, 216 Hz, 16 uA"))
c(U1, "4", "+3V3_SW")
c(U1, "1", "GND")
c(U1, "5", "GND")
c(U1, "3", "HALL")
sch.no_connect(U1, "2")
C1 = sch.add("Device:C", "C1", "100nF", (50.8, 63.5), footprint="Capacitor_SMD:C_0402_1005Metric",
             fields=F("C1525", "CL05B104KO5NNNC", "Samsung Electro-Mechanics", "basic", REC,
                      "-55..125 C (X7R); 0.5 mm tall", Voltage="16V"))
c(C1, "1", "+3V3_SW", flag=True)     # power enters through J1: PWR_FLAGs here tell ERC so
c(C1, "2", "GND", flag=True)

sch.text("DECK SENSOR: NTC to ground; its 3.3 k pull-up and 100 nF are on the fan board", (25.4, 96.52), size=1.5)
RT1 = sch.add("Device:Thermistor_NTC", "RT1", "10k B3380 NTC", (76.2, 116.84), footprint="sensor:NTC_0402_NCU15",
              fields=F("C333993", "NCU15XH103F6SRC", "Murata", "extended", WEB, "-55..150 C [web]; 0.5 mm tall",
                       Second_Choice="NCP15XH103F03RC (125 C), C77131 (recalled)"))
c(RT1, "1", "T_DECK")
c(RT1, "2", "GND")

sch.text("SOCKETS (Molex PicoBlade, 105 C)", (139.7, 30.48), size=1.5)
J1 = sch.add("Connector_Generic:Conn_01x05", "J1", "DRUM CABLE (to fan board E2-J5)", (165.1, 63.5),
             footprint="sensor:PicoBlade_53261-0571_EdgeMouth",
             fields=F("C392176", "53261-0571", "Molex", "extended", WEBFB, "-40..105 C [R8]",
                      Note="pin order for a cable wired pin 1 to pin 1 (gate G4)"))
for pin, net in enumerate(J1_ORDER, 1):
    c(J1, str(pin), net)
J2 = sch.add("Connector_Generic:Conn_01x02", "J2", "INTAKE PROBE (M-E04)", (165.1, 101.6),
             footprint="sensor:PicoBlade_53261-0271_EdgeMouth",
             fields=F("C177225", "53261-0271", "Molex", "extended", WEBFB, "-40..105 C [R8]"))
for pin, net in enumerate(J2_ORDER, 1):
    c(J2, str(pin), net)

sch.text("TEST PADS (bare 1.0 mm pads on the top face)", (139.7, 127.0), size=1.5)
for i, (net, label) in enumerate((("+3V3_SW", "3V3"), ("GND", "GND"), ("HALL", "HALL"), ("T_DECK", "DECK"),
                                  ("T_INTAKE", "INTAKE"))):
    t = sch.add("Connector:TestPoint", f"TP{i + 1}", label, (144.78 + 12.7 * i, 142.24),
                footprint="TestPoint:TestPoint_Pad_D1.0mm", in_bom=False,
                fields={"JLC_Assemble": "no", "Note": "bare test pad, nothing to place"})
    c(t, "1", net)

sch.text("Pin 2 (NC) open; the thermal pad (5) to GND (TI allows float or GND).", (25.4, 152.4))
sch.text("Push-pull output, 0.63 mA into the fan board's pull-ups when low (0.38 V at most).", (25.4, 156.21))
sch.text("A 180-degree misplaced U1 reads 'cartridge in' for ever: check its pin 1 in JLCPCB's preview.", (25.4, 160.02))

left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
out = os.path.join(HERE, NAME + ".kicad_sch")
sch.save(out)
print("wrote", out)
for n, nodes in sorted(sch.nets.items()):
    print(f"  {n:10s} {' '.join(r + '.' + p for r, p in nodes)}")
