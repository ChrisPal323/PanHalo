"""Hall board M-E03 (PanHalo P1), revision C: write hall_board.kicad_sch.

Run inside the KiCad chroot:   kpython make_schematic.py
Design note: DESIGN.md. LCSC numbers are 'unverified' everywhere (the founder checks each on jlcpcb.com/parts).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

WEB = "unverified (seen in a web search 2026-11-27; check jlcpcb.com/parts before ordering)"
REC = "unverified (recalled; check jlcpcb.com/parts before ordering)"
LOW = "unverified (recalled, LOW confidence: search the MPN on jlcpcb.com/parts and correct this field)"


def F(lcsc, mpn, maker, tier, status, temp, **kw):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status,
         "Temp_Rating": temp}
    f.update({k: str(v) for k, v in kw.items()})
    return f


sch = Schematic("hall_board", "PanHalo P1 Hall board M-E03", rev="C", date="2026-11-28", company="PanHalo",
                paper="A4",
                comments=["Cartridge-presence sensor: omnipolar Hall switch over the chimney's magnet",
                          "TMAG5231C1D (3 mT, active-low push-pull, 20 Hz), 125 C; SMD only (the tab lies flat)",
                          "Design note: proto/pcb/hall_board/DESIGN.md. LCSC numbers UNVERIFIED (see the fields).",
                          "Cable: JST PH 3-way to the power board's J4 (1 VCC, 2 GND, 3 OUT), same order"],
                libs=SymbolLibs({"lib_power": os.path.join(HERE, "..", "lib_power", "pwr.kicad_sym")}))
c = sch.connect

sch.text("CARTRIDGE HALL SWITCH (senses through the board; magnet below)", (25.4, 25.4), size=1.8)
U1 = sch.add("lib_power:TMAG5231_X2SON", "U1", "TMAG5231C1DQDMRR", (101.6, 76.2),
             fields=F("C5220594", "TMAG5231C1DQDMRR", "Texas Instruments", "extended", WEB,
                      "-40..125 C [WEB]; 0.4 mm tall X2SON (INTERFACES B4: 0.6 mm or less over r < 39.5)",
                      Second_Choice="TMAG5231B1DQDMRR (1.9-3.8 mT, same pins) [rec]; DRV5033 SOT-23 does not fit (1.1 mm)"))
c(U1, "4", "HALL_VCC", flag=True)
c(U1, "1", "GND", flag=True)
c(U1, "3", "HALL_OUT")
sch.no_connect(U1, "2")
sch.no_connect(U1, "5")
C1 = sch.add("Device:C", "C1", "100nF", (76.2, 76.2), footprint="Capacitor_SMD:C_0402_1005Metric",
             fields=F("C1525", "CL05B104KO5NNNC", "Samsung Electro-Mechanics", "basic", REC,
                      "-55..125 C (X7R); 0.5 mm tall", Voltage="16V"))
c(C1, "1", "HALL_VCC")
c(C1, "2", "GND")
J1 = sch.add("Connector_Generic:Conn_01x03", "J1", "S3B-PH-SM4-TB (to power board J4)", (152.4, 76.2),
             footprint="lib_power:PWR_JST_PH_S3B-PH-SM4-TB_withHousing",
             fields=F("C157929", "S3B-PH-SM4-TB(LF)(SN)", "JST", "extended", LOW,
                      "-25..85 C incl. self-heating [rec]: EXCEEDED in the drum on gas (DESIGN.md 5)"))
c(J1, "1", "HALL_VCC")
c(J1, "2", "GND")
c(J1, "3", "HALL_OUT")
sch.text("Thermal pad (5) left open: TI allows it floating or on GND [WEB]. Pin 2 NC.", (25.4, 101.6))
sch.text("Push-pull output, active low near a magnet. 3.3 V supply through the power board's 100 Ohm (R13);",
         (25.4, 106.68))
sch.text("its output reaches CART through the power board's 1 k (R15); the 100 k pull-up is at the head.",
         (25.4, 109.22))
sch.add("Mechanical:MountingHole", "H1", "peg", (152.4, 101.6), footprint="lib_power:PWR_PegHole_3.2mm_NPTH",
        in_bom=False)

left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
out = os.path.join(HERE, "hall_board.kicad_sch")
sch.save(out)
print("wrote", out)
for n, nodes in sorted(sch.nets.items()):
    print(f"  {n:14s} {' '.join(r + '.' + p for r, p in nodes)}")
