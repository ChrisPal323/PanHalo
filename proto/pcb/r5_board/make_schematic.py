"""Board 20 (R5): write the schematic by script.   kpython make_schematic.py
Then: kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_R5_board20.kicad_sch
Every block, part and value is explained in DESIGN.md. JLC/LCSC numbers, stock and price were read live on
2 Jan 2027 from lcsc.com and jlcpcb.com (reports/parts_lookup.txt).
Revision 4 (2 Jan 2027), after the independent review of revision 3 (STATUS.md section 2): R7/R8 5.1 k / 10 k, U2 pin 5 open,
L3 FNR4020S220MT, R28 2.2 k, new R30 1 k between the button node and GPIO4, R17/R18 5.1 k, D2 marked "preferred extended"."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

NAME = "P1_R5_board20"
ST = "looked up live on lcsc.com and jlcpcb.com 2 Jan 2027 (exists, in JLC stock); re-check on the order day"

libs = SymbolLibs({"p20": os.path.join(HERE, "lib", "p20.kicad_sym")})
sch = Schematic(NAME, "PanHalo R5 board 20", rev="4", date="2027-01-02", company="PanHalo", paper="A2", libs=libs,
                comments=["The only board: battery protection, USB-C charging, 3.3 V, controller, motor driver, light ring, button",
                          "Design note: DESIGN.md. For the layout: STATUS.md", "4 layers, 1.0 mm, all parts on top, JLC assembly"])
sch.POWER_NETS = {k: v for k, v in Schematic.POWER_NETS.items() if k != "VBAT"}
nc = sch.no_connect


def c(sym, pin, net, **kw):
    """Connect a pin; pins drawn at the same point as one already connected are skipped (they share its wire)."""
    if pin not in sym.used:
        sch.connect(sym, pin, net, **kw)


def F(lcsc, mpn, maker, tier, **extra):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": ST}
    f.update({k: str(v) for k, v in extra.items()})
    return f


RES = {"330": ("C25104", "0402WGF3300TCE"), "1k": ("C11702", "0402WGF1001TCE"), "2k": ("C4109", "0402WGF2001TCE"),
       "2.2k": ("C25879", "0402WGF2201TCE"), "5.1k": ("C25905", "0402WGF5101TCE"),
       "10k": ("C25744", "0402WGF1002TCE"), "30k": ("C22984", "0603WAF3002T5E"), "100k": ("C25741", "0402WGF1003TCE")}
CAP = {"47nF": ("C307339", "CL05B473KB5VPNC", "0402", "50V X7R", "extended"), "100nF": ("C307331", "CL05B104KB54PNC", "0402", "50V X7R", "basic"),
       "1uF": ("C15849", "CL10A105KB8NNNC", "0603", "50V X5R", "basic"), "4.7uF": ("C19666", "CL10A475KO8NNNC", "0603", "16V X5R", "basic"),
       "10uF": ("C15850", "CL21A106KAYNNNE", "0805", "25V X5R", "basic"), "22uF": ("C59461", "CL10A226MQ8NRNC", "0603", "6.3V X5R", "basic"),
       "22uF/25V": ("C12891", "CL31A226KAHNNNE", "1206", "25V X5R", "basic")}
MM = {"0402": "1005", "0603": "1608", "0805": "2012", "1206": "3216"}


def R(ref, v, at, a, b, note=None, **kw):
    lc, mpn = RES[v]
    f = F(lc, mpn, "UNI-ROYAL", "basic")
    if note:
        f["Note"] = note
    s = sch.add("Device:R", ref, v, at, footprint="Resistor_SMD:" + ("R_0603_1608Metric" if v == "30k" else "R_0402_1005Metric"), fields=f)
    c(s, "1", a, **kw)
    c(s, "2", b)


def C(ref, v, at, a, b, note=None):
    lc, mpn, size, volt, tier = CAP[v]
    f = F(lc, mpn, "Samsung Electro-Mechanics", tier, Rating=volt)
    if note:
        f["Note"] = note
    s = sch.add("Device:C", ref, v, at, footprint=f"Capacitor_SMD:C_{size}_{MM[size]}Metric", fields=f)
    c(s, "1", a)
    c(s, "2", b)


def NFET(ref, at, d, g, s, note):
    q = sch.add("Transistor_FET:AO3400A", ref, "AO3400A", at, footprint="Package_TO_SOT_SMD:SOT-23",
                fields=F("C20917", "AO3400A", "AOS", "basic", Note=note, JLC_Rotation=180))
    c(q, "1", g); c(q, "2", s); c(q, "3", d)


def row(x, y, n, dx=12.7):
    return [(x + dx * i, y) for i in range(n)]


T = 1.8
# ================================================================ A. cells, protection
sch.text("A. CELLS: three solder holes (minus and plus right of the socket, middle left of it), 2-cell protector, 3 A fuse, reverse-polarity FET", (25.4, 25.4), size=T)
BT1 = sch.add("p20:PACK_PADS", "BT1", "CELLS 2S", (38.1, 50.8), footprint="p20:PackHoles_3", in_bom=False,
              fields={"JLC_Assemble": "no", "Note": "plated solder holes. 1 = minus of cell 1, 2 = middle (plus of cell 1 and minus of cell 2), 3 = plus of cell 2"})
c(BT1, "1", "PACK_NEG", flag=True); c(BT1, "2", "PACK_MID"); c(BT1, "3", "PACK_POS")
F1 = sch.add("Device:Fuse", "F1", "3A", (63.5, 45.72), footprint="Fuse:Fuse_1206_3216Metric",
             fields=F("C14165", "0466003.NRHF", "Littelfuse", "extended", Note="1206 fast fuse 3 A 32 V, breaks 50 A"))
c(F1, "1", "PACK_POS"); c(F1, "2", "PACK_FUSED")
Q1 = sch.add("Transistor_FET:AO3401A", "Q1", "AO3401A", (81.28, 50.8), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=F("C15127", "AO3401A", "AOS", "basic", JLC_Rotation=180, Note="reverse-polarity switch: drain to the cells, source to the board"))
c(Q1, "3", "PACK_FUSED"); c(Q1, "2", "VBAT"); c(Q1, "1", "RPP_GATE")
R("R1", "10k", (96.52, 50.8), "RPP_GATE", "GND")
U1 = sch.add("p20:HY2120", "U1", "HY2120-CB", (124.46, 50.8), footprint="Package_TO_SOT_SMD:SOT-23-6",
             fields=F("C116509", "HY2120-CB", "Hycon", "extended", JLC_Rotation=180, Note="per cell: 4.28 V over-charge, 2.90 V over-discharge; 200 mV over-current"))
c(U1, "5", "PROT_VDD", flag=True); c(U1, "4", "PROT_VC"); c(U1, "6", "PACK_NEG"); c(U1, "1", "PROT_OD"); c(U1, "2", "PROT_OC"); c(U1, "3", "PROT_CS")
p = row(152.4, 45.72, 5)
R("R2", "330", p[0], "PACK_POS", "PROT_VDD")
C("C1", "100nF", p[1], "PROT_VDD", "PACK_NEG")
R("R3", "330", p[2], "PACK_MID", "PROT_VC")
C("C2", "100nF", p[3], "PROT_VC", "PACK_NEG")
R("R4", "2k", p[4], "PROT_CS", "GND")
NFET("Q2", (165.1, 71.12), "PROT_DD", "PROT_OD", "PACK_NEG", "discharge switch of the protector")
NFET("Q3", (187.96, 71.12), "PROT_DD", "PROT_OC", "GND", "charge switch of the protector")
# the middle wire goes to the charger only while the protector is on: back to back, sources joined
NFET("Q7", (124.46, 73.66), "PACK_MID", "PROT_OC", "MID_COM", "middle wire switch, cells side: off with the charge switch")
NFET("Q8", (142.24, 73.66), "MID_SAFE", "PROT_OD", "MID_COM", "middle wire switch, charger side: off with the discharge switch")
C("C3", "22uF/25V", (96.52, 76.2), "VBAT", "GND", "battery rail")
sch.text("GND of the board is behind Q2/Q3. PACK_NEG and PACK_MID must not touch GND. The charger sees the middle wire only through Q7/Q8 (net MID_SAFE).", (25.4, 88.9))

# ================================================================ B. USB
sch.text("B. USB-C: 5 V in and firmware loading", (25.4, 104.14), size=T)
J1 = sch.add("Connector:USB_C_Receptacle_USB2.0_16P", "J1", "TYPE-C 16P CB0.8", (45.72, 142.24), footprint="p20:USB_C_SHOUHAN_16P_CB0.8",
             fields=F("C2906289", "TYPE-C 16P CB0.8 073", "SHOU HAN", "extended", JLC_Offset="0 -4.71", Note="sunk 0.8 mm, in the back notch; front pegs unused"))
for a in ("A4", "A9", "B4", "B9"):
    c(J1, a, "VBUS", **({"flag": True} if a == "A4" else {}))
for a in ("A1", "A12", "B1", "B12", "S1"):
    c(J1, a, "GND", **({"flag": True} if a == "A1" else {}))
for a, n in (("A5", "CC1"), ("B5", "CC2"), ("A6", "USB_DP"), ("B6", "USB_DP"), ("A7", "USB_DN"), ("B7", "USB_DN")):
    c(J1, a, n)
nc(J1, "A8"); nc(J1, "B8")
R("R5", "5.1k", (81.28, 127.0), "CC1", "GND"); R("R6", "5.1k", (93.98, 127.0), "CC2", "GND")
D1 = sch.add("Device:D_TVS", "D1", "SMF6.0A", (109.22, 127.0), footprint="Diode_SMD:D_SMF", rot=90,
             fields=F("C123790", "SMF6.0A", "MDD", "extended", Note="clamps surges on the 5 V input; pin 1 = cathode = VBUS"))
c(D1, "1", "VBUS"); c(D1, "2", "GND")
U2 = sch.add("Power_Protection:USBLC6-2SC6", "U2", "USBLC6-2SC6", (91.44, 154.94), footprint="Package_TO_SOT_SMD:SOT-23-6",
             fields=F("C7519", "USBLC6-2SC6", "STMicroelectronics", "extended", JLC_Rotation=270,
                      Note="pin 5 left open on purpose (revision 4): the clamp sits inside the part between pins 5 and 2, so D+ and D- stay clamped to GND; "
                           "on VBUS the controller's own D+ pull-up fed the USB rail through this part. D1 guards VBUS"))
c(U2, "1", "USB_DN"); c(U2, "6", "USB_DN"); c(U2, "3", "USB_DP"); c(U2, "4", "USB_DP"); c(U2, "2", "GND"); nc(U2, "5")
R("R7", "5.1k", (124.46, 127.0), "VBUS", "VBUS_SNS", "USB-present divider, 15.1 k in all: meant to keep D2's leakage from lifting it when hot")
R("R8", "10k", (137.16, 127.0), "VBUS_SNS", "GND")

# ================================================================ C. charger
sch.text("C. CHARGER BQ25887: 5 V to two cells in series, balancing, voltage set over I2C. Off until the controller pulls CHG_CD low", (228.6, 25.4), size=T)
U3 = sch.add("Battery_Management:BQ25887RGE", "U3", "BQ25887RGER", (266.7, 71.12), footprint="Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm",
             fields=F("C2761614", "BQ25887RGER", "Texas Instruments", "extended", JLC_Rotation=270))
for a, n in (("23", "VBUS"), ("21", "CHG_PMID"), ("22", "CHG_PMID"), ("17", "CHG_SW"), ("18", "CHG_SW"), ("12", "CHG_BTST"), ("11", "CHG_REGN"),
             ("15", "CHG_SNS"), ("16", "CHG_SNS"), ("13", "VBAT"), ("14", "VBAT"), ("9", "CHG_MID"), ("10", "CHG_CB"), ("7", "CHG_TS"), ("8", "CHG_ILIM"),
             ("4", "SDA"), ("5", "SCL"), ("3", "CHG_CD"), ("24", "+3V3"), ("19", "GND"), ("20", "GND"), ("25", "GND")):
    c(U3, a, n)
for a in ("1", "2", "6"):
    nc(U3, a)
L1 = sch.add("Device:L", "L1", "1uH", (307.34, 45.72), footprint="Inductor_SMD:L_1008_2520Metric",
             fields=F("C435392", "DFE252012F-1R0M=P2", "Murata", "extended", Note="4.7 A saturation; TI's own choice for this chip"))
c(L1, "1", "CHG_PMID"); c(L1, "2", "CHG_SW")
p = row(320.04, 45.72, 7)
C("C4", "1uF", p[0], "VBUS", "GND"); C("C5", "10uF", p[1], "CHG_PMID", "GND"); C("C6", "47nF", p[2], "CHG_BTST", "CHG_SW")
C("C7", "4.7uF", p[3], "CHG_REGN", "GND"); C("C8", "22uF/25V", p[4], "CHG_SNS", "GND"); C("C9", "22uF/25V", p[5], "CHG_SNS", "GND")
C("C10", "10uF", p[6], "VBAT", "GND")
p = row(320.04, 76.2, 6)
R("R9", "330", p[0], "MID_SAFE", "CHG_MID", "TI asks 300 ohm: protects against a reversed cell 1")
R10 = sch.add("Device:R", "R10", "100", p[1], footprint="Resistor_SMD:R_1206_3216Metric",
              fields=F("C17901", "1206W4F1000T5E", "UNI-ROYAL", "basic", Note="balancing current about 42 mA, 0.18 W"))
c(R10, "1", "MID_SAFE"); c(R10, "2", "CHG_CB")
R("R11", "1k", p[2], "CHG_ILIM", "GND", "hardware input limit about 1.1 A")
R("R12", "5.1k", p[3], "CHG_REGN", "CHG_TS"); R("R13", "30k", p[4], "CHG_TS", "GND")
R("R14", "100k", p[5], "+3V3", "CHG_CD", "charger off by default")
RT1 = sch.add("Device:Thermistor_NTC", "RT1", "10k NTC", (403.86, 76.2), footprint="Resistor_SMD:R_0402_1005Metric",
              fields=F("C77131", "NCP15XH103F03RC", "Murata", "extended", Note="charger's own cell sensor, on the copper pad over the battery"))
c(RT1, "1", "CHG_TS"); c(RT1, "2", "GND")

# ================================================================ D. 3.3 V
sch.text("D. 3.3 V: always on, from the cells or from USB, whichever is higher", (25.4, 187.96), size=T)
D2 = sch.add("Diode:BAT54C", "D2", "BAT54C", (45.72, 210.82), footprint="Package_TO_SOT_SMD:SOT-23", fields=F("C37704", "BAT54C,215", "Nexperia", "preferred extended", JLC_Rotation=180))
c(D2, "1", "VBAT"); c(D2, "2", "VBUS"); c(D2, "3", "VIN_3V3", flag=True)
U4 = sch.add("Regulator_Switching:TPS62162DSG", "U4", "TPS62162DSGR", (81.28, 213.36), footprint="Package_SON:WSON-8-1EP_2x2mm_P0.5mm_EP0.9x1.6mm",
             fields=F("C40256", "TPS62162DSGR", "Texas Instruments", "extended", Note="fixed 3.3 V, 1 A, 17 uA idle"))
for a, n in (("2", "VIN_3V3"), ("3", "VIN_3V3"), ("1", "GND"), ("4", "GND"), ("5", "GND"), ("9", "GND"), ("7", "BUCK_SW"), ("6", "+3V3")):
    c(U4, a, n)
nc(U4, "8")
L2 = sch.add("Device:L", "L2", "2.2uH", (106.68, 208.28), footprint="Inductor_SMD:L_Changjiang_FTC252012S",
             fields=F("C5832372", "FTC252012S2R2MBCA", "cjiang", "extended", Note="3.8 A saturation"))
c(L2, "1", "BUCK_SW"); c(L2, "2", "+3V3", flag=True)
C("C11", "10uF", (121.92, 208.28), "VIN_3V3", "GND"); C("C12", "22uF", (134.62, 208.28), "+3V3", "GND")

# ================================================================ E. controller
sch.text("E. CONTROLLER ESP32-C3-MINI-1-H4X, button, cell temperature, loading pads", (25.4, 246.38), size=T)
U5 = sch.add("p20:ESP32-C3-MINI-1", "U5", "ESP32-C3-MINI-1-H4X", (76.2, 304.8), footprint="p20:ESP32-C3-MINI-1",
             fields=F("C41349510", "ESP32-C3-MINI-1-H4X", "Espressif Systems", "extended", JLC_Offset="0 2.7", Note="105 C, 4 MB"))
PINS = [("3", "+3V3"), ("8", "ESP_EN"), ("12", "LED_G1"), ("13", "NTC_CELL"), ("5", "SCL"), ("6", "LED_G2"), ("18", "BTN_PIN"),
        ("19", "VBUS_SNS"), ("20", "CHG_CD"), ("21", "FG_NFAULT"), ("22", "SDA"), ("23", "BOOT_N"), ("16", "DRVOFF"), ("26", "USB_DN"),
        ("27", "USB_DP"), ("30", "LED_G3"), ("31", "SPEED")]
for a, n in PINS:
    c(U5, a, n)
for a in [1, 2, 11, 14] + list(range(36, 54)):
    c(U5, str(a), "GND")
for a in ("4", "7", "9", "10", "15", "17", "24", "25", "28", "29", "32", "33", "34", "35"):
    nc(U5, a)
p = row(127.0, 271.78, 7)
C("C13", "10uF", p[0], "+3V3", "GND"); C("C14", "100nF", p[1], "+3V3", "GND")
R("R15", "10k", p[2], "+3V3", "ESP_EN"); C("C15", "1uF", p[3], "ESP_EN", "GND"); R("R16", "10k", p[4], "+3V3", "BOOT_N")
R("R17", "5.1k", p[5], "+3V3", "SCL"); R("R18", "5.1k", p[6], "+3V3", "SDA")
p = row(127.0, 304.8, 5)
R("R19", "100k", p[0], "+3V3", "BTN"); C("C16", "100nF", p[1], "BTN", "GND")
R("R20", "100k", p[2], "+3V3", "NTC_CELL", "100k and not 10k: always on, 16 uA"); C("C17", "100nF", p[3], "NTC_CELL", "GND")
RT2 = sch.add("Device:Thermistor_NTC", "RT2", "100k NTC", p[4], footprint="Resistor_SMD:R_0402_1005Metric",
              fields=F("C77130", "NCP15WF104F03RC", "Murata", "extended", Note="100k, B 4250; controller's cell sensor, on the copper pad over the battery"))
c(RT2, "1", "NTC_CELL"); c(RT2, "2", "GND")
SW1 = sch.add("Switch:SW_Push", "SW1", "BUTTON", (203.2, 304.8), footprint="p20:SW_Push_1P1T_XKB_TS-1187A",
              fields=F("C318884", "TS-1187A-B-A-B", "XKB Connection", "basic", Note="1.5 tall, 160 gf; at x 0 y 0"))
c(SW1, "1", "BTN"); c(SW1, "2", "GND")
R("R30", "1k", (203.2, 325.12), "BTN", "BTN_PIN", "in series to GPIO4, near U5: limits the current into the pin if a spark reaches the button's metal")

# ================================================================ F. motor driver
sch.text("F. MOTOR DRIVER MCF8316A1, straight from the cells. DRVOFF high = all six switches off (the state at power-up)", (228.6, 104.14), size=T)
U6 = sch.add("p20:MCF8316A_RGF", "U6", "MCF8316A1VRGFR", (289.56, 154.94), footprint="p20:TI_RGF0040E_MCF8316A",
             fields=F("C3681167", "MCF8316A1VRGFR", "Texas Instruments", "extended", JLC_Rotation=270, Note="never MCF8316C or D (other registers)"))
for a, n in (("1", "DRV_DVDD"), ("2", "GND"), ("3", "DRV_BUCK"), ("4", "GND"), ("5", "DRV_BSW"), ("6", "DRV_CPL"), ("7", "DRV_CPH"), ("8", "DRV_CP"),
             ("9", "VBAT"), ("10", "VBAT"), ("11", "VBAT"), ("12", "GND"), ("15", "GND"), ("18", "GND"), ("13", "MOT_U"), ("14", "MOT_U"),
             ("16", "MOT_V"), ("17", "MOT_V"), ("19", "MOT_W"), ("20", "MOT_W"), ("21", "DRVOFF"), ("26", "GND"), ("27", "DRV_AVDD"),
             ("28", "DRV_SPEED"), ("29", "FG_NFAULT"), ("30", "SDA"), ("31", "SCL"), ("32", "GND"), ("33", "GND"), ("34", "DRV_DIR"),
             ("35", "DRV_BRAKE"), ("40", "FG_NFAULT"), ("41", "GND")):
    c(U6, a, n)
for a in ("22", "23", "24", "25", "36", "37", "38", "39"):
    nc(U6, a)
L3 = sch.add("Device:L", "L3", "22uH", (347.98, 127.0), footprint="Inductor_SMD:L_Changjiang_FNR4020S",
             fields=F("C167838", "FNR4020S220MT", "cjiang", "extended",
                      Note="driver's own buck in 22 uH mode; 1.05 A saturation (maker, at 20 C), above the top end (0.91 A) of the 0.6 A limit the chip is delivered with; 4.0 x 4.0 x 2.0"))
c(L3, "1", "DRV_BSW"); c(L3, "2", "DRV_BUCK")
p = row(360.68, 127.0, 5)
C("C18", "22uF/25V", p[0], "DRV_BUCK", "GND"); C("C19", "1uF", p[1], "DRV_DVDD", "GND"); C("C20", "1uF", p[2], "DRV_AVDD", "GND")
C("C21", "1uF", p[3], "DRV_CP", "VBAT"); C("C22", "47nF", p[4], "DRV_CPH", "DRV_CPL")
p = row(347.98, 154.94, 6)
C("C23", "100nF", p[0], "VBAT", "GND"); C("C24", "10uF", p[1], "VBAT", "GND"); C("C25", "22uF/25V", p[2], "VBAT", "GND"); C("C26", "22uF/25V", p[3], "VBAT", "GND")
R("R21", "10k", p[4], "DRV_AVDD", "DRV_DIR"); R("R22", "10k", p[5], "DRV_BRAKE", "GND")
p = row(347.98, 182.88, 3)
R("R23", "10k", p[0], "DRV_AVDD", "DRVOFF", "from the driver's own 3.3 V, which is off in sleep"); R("R24", "10k", p[1], "SPEED", "DRV_SPEED"); R("R25", "100k", p[2], "DRV_SPEED", "GND")
R("R29", "10k", (386.08, 182.88), "DRV_AVDD", "FG_NFAULT", "pull-up of the two open-drain outputs, off in sleep")
J2 = sch.add("p20:MOTOR_PADS", "J2", "MOTOR", (434.34, 154.94), footprint="p20:MotorPads_3", in_bom=False, fields={"JLC_Assemble": "no", "Note": "bare solder pads"})
c(J2, "1", "MOT_W"); c(J2, "2", "MOT_V"); c(J2, "3", "MOT_U")     # order of the lands on the board; any order runs, direction is set in firmware

# ================================================================ G. light ring
sch.text("G. LIGHT RING: 36 LEDs in three groups of 12, each LED with its own resistor from the cells", (228.6, 213.36), size=T)
for i in range(36):
    g, k = divmod(i, 12)
    x, y = 236.22 + 17.78 * k, 233.68 + 45.72 * g
    R(f"R{31 + i}", "2.2k", (x, y), "VBAT", f"LED_A{i + 1:02d}")
    d = sch.add("Device:LED", f"D{11 + i}", "WARM WHITE", (x, y + 17.78), footprint="LED_SMD:LED_0603_1608Metric",
                fields=F("C965810", "XL-1608WWC-06", "XINGLIGHT", "extended", Note="2,500 to 3,000 K, top shining; pin 1 = cathode"))
    c(d, "2", f"LED_A{i + 1:02d}"); c(d, "1", f"LED_K{g + 1}")
for g in range(3):
    y = 238.76 + 45.72 * g
    NFET(f"Q{4 + g}", (464.82, y), f"LED_K{g + 1}", f"LED_G{g + 1}", "GND", f"switch of light group {g + 1}")
    # group 3 hangs on GPIO20 (U0RXD), which has its pull-up on at reset: 2.2 k holds the gate at about 0.15 V
    R(f"R{26 + g}", "2.2k" if g == 2 else "10k", (482.6, y), f"LED_G{g + 1}", "GND")

# ================================================================ H. test pads
sch.text("H. TEST PADS (bare copper)", (25.4, 355.6), size=T)
for i, (net, lab) in enumerate((("+3V3", "3V3"), ("GND", "GND"), ("VBAT", "VBAT"), ("VBUS", "VBUS"), ("BOOT_N", "BOOT"), ("ESP_EN", "EN"),
                                ("SDA", "SDA"), ("SCL", "SCL"), ("DRVOFF", "OFF"), ("FG_NFAULT", "FG"), ("PACK_NEG", "WAKE"), ("GND", "GND"))):
    t = sch.add("Connector:TestPoint", f"TP{i + 1}", lab, (30.48 + 12.7 * i, 373.38), footprint="TestPoint:TestPoint_Pad_D1.0mm", in_bom=False,
                fields={"JLC_Assemble": "no", "Note": "bare test pad"})
    c(t, "1", net)

left = sch.unconnected_pins()
assert not left, left
sch.save(os.path.join(HERE, NAME + ".kicad_sch"))
with open(os.path.join(HERE, "reports", "schematic_nets.txt"), "w") as f:
    for n, nodes in sorted(sch.nets.items()):
        f.write(f"{n:12s} {' '.join(a + '.' + b for a, b in sorted(nodes))}\n")
print("parts", len(sch.symbols), "nets", len(sch.nets))
