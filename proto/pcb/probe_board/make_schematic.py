"""Probe board M-E04 (PanHalo P1), revision 1: write P1_M-E04_probe-board.kicad_sch.

Run inside the KiCad chroot:   kpython make_schematic.py
Design note: DESIGN.md. Every LCSC number is 'unverified' (the founder checks each on jlcpcb.com/parts).
One NTC at the tip of a 2 x 10 mm neck and a 2-way PicoBlade socket (design definition docs/P1_architecture_r2.md 5.4).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

NAME = "P1_M-E04_probe-board"
WEB = "unverified (seen in a web search 2026-11-28; check jlcpcb.com/parts before ordering)"
WEBFB = "unverified (seen in a web search by the fan-board job 2026-11-28; check jlcpcb.com/parts before ordering)"


def F(lcsc, mpn, maker, tier, status, temp, **kw):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status,
         "Temp_Rating": temp, "JLC_Rotation": "0"}
    f.update({k: str(v) for k, v in kw.items()})
    return f


sch = Schematic(NAME, "PanHalo P1 probe board M-E04", rev="1", date="2026-11-28", company="PanHalo", paper="A4",
                comments=["Air-temperature probe: NTC at the tip of a 2 x 10 mm neck, PicoBlade 2-way socket",
                          "Design note: proto/pcb/probe_board/DESIGN.md. LCSC numbers UNVERIFIED (see the fields)",
                          "J1: 1 T_SENSE (pulled up 3.3 k on the fan board), 2 T_RETURN (ground at the far end)",
                          "Exhaust (E2-J6), intake (E3-J2), dummy pack, test probes"],
                libs=SymbolLibs({"sensor": os.path.join(HERE, "..", "lib_sensor", "sensor.kicad_sym")}))
c = sch.connect
sch.text("AIR PROBE: the NTC is the only part; its pull-up and filter are on the board it plugs into", (25.4, 30.48),
         size=1.5)
RT1 = sch.add("Device:Thermistor_NTC", "RT1", "10k B3380 NTC", (76.2, 63.5), footprint="sensor:NTC_0402_NCU15",
              fields=F("C333993", "NCU15XH103F6SRC", "Murata", "extended", WEB, "-55..150 C [web]; 0.5 mm tall",
                       Second_Choice="NCP15XH103F03RC (125 C), C77131 (recalled)"))
c(RT1, "1", "T_RETURN")
c(RT1, "2", "T_SENSE")
J1 = sch.add("Connector_Generic:Conn_01x02", "J1", "PROBE CABLE", (139.7, 63.5),
             footprint="sensor:PicoBlade_53261-0271_EdgeMouth_W8",
             fields=F("C177225", "53261-0271", "Molex", "extended", WEBFB, "-40..105 C [R8]",
                      Note="fixing-nail pads trimmed for the 8 mm body (lib_sensor)"))
c(J1, "1", "T_SENSE")
c(J1, "2", "T_RETURN")
for i, (net, label) in enumerate((("T_SENSE", "T"), ("T_RETURN", "R"))):
    t = sch.add("Connector:TestPoint", f"TP{i + 1}", label, (127.0 + 15.24 * i, 101.6),
                footprint="TestPoint:TestPoint_Pad_D1.0mm", in_bom=False,
                fields={"JLC_Assemble": "no", "Note": "bare test pad, nothing to place"})
    c(t, "1", net)
sch.text("The probe is symmetric: a cable wired pin 1 to pin 2 changes nothing (one bare resistor between two wires).",
         (25.4, 121.92))
left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
out = os.path.join(HERE, NAME + ".kicad_sch")
sch.save(out)
print("wrote", out)
for n, nodes in sorted(sch.nets.items()):
    print(f"  {n:10s} {' '.join(r + '.' + p for r, p in nodes)}")
