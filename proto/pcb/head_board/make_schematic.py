"""PanHalo P1 head board M-E01, revision 2: write the schematic by script (started from the first revision's
generator, _r1_head_board/make_schematic.py; blocks marked "as r1" are its circuit unchanged).

Run inside the KiCad chroot:   kpython make_schematic.py
ERC:  kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_M-E01_head-board.kicad_sch
Every part, value and number is explained in DESIGN.md (same block letters). LCSC numbers are all UNCONFIRMED:
[web] = seen in a search result on 28 Nov 2026 (R8 or this job), [R8] = from research R8, [r1] = from the first
revision (web or recalled there), [rec] = recalled. The founder opens each on jlcpcb.com/parts before ordering.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

NAME = "P1_M-E01_head-board"
OUT = os.environ.get("PANHALO_E1_SCH_OUT", os.path.join(HERE, NAME + ".kicad_sch"))

ST_WEB = "unverified: number seen in a web search result (28 Nov 2026); stock and price not checked"
ST_R8 = "unverified: number from research R8 (web snapshot); stock and price not checked"
ST_R1 = "unverified: number from the first revision's BOM (web or recalled there)"
ST_REC = "unverified: number recalled from memory; check the part behind it on jlcpcb.com/parts"


def part(lcsc, mpn, maker, tier, status, **extra):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status}
    f.update({k: str(v) for k, v in extra.items()})
    return f


# 0603 thick-film resistors (UNI-ROYAL, JLC basic) and Samsung MLCCs, numbers recalled (as r1)
RES = {"0": ("C21189", "0603WAF0000T5E"), "10": ("C22859", "0603WAF100JT5E"), "33": ("C23140", "0603WAF330JT5E"),
       "68": ("C27592", "0603WAF680JT5E"), "470": ("C23179", "0603WAF4700T5E"), "1k": ("C21190", "0603WAF1001T5E"),
       "1.2k": ("C22765", "0603WAF1201T5E"), "4.7k": ("C23162", "0603WAF4701T5E"), "5.1k": ("C23186", "0603WAF5101T5E"),
       "10k": ("C25804", "0603WAF1002T5E"), "22k": ("C31850", "0603WAF2202T5E"), "47k": ("C25819", "0603WAF4702T5E"), "56k": ("C23206", "0603WAF5602T5E"), "22": ("C23345", "0603WAF220JT5E"),
       "68k": ("C36871", "0603WAF6802T5E"), "100k": ("C25803", "0603WAF1003T5E"), "180k": ("C22827", "0603WAF1803T5E"),
       "1M": ("C22935", "0603WAF1004T5E")}
CAP = {  # value: (LCSC, MPN) - all 0603 (0.8-0.9 mm tall: they fit the 1.1 mm top face)
    "1nF": ("C1588", "CL10B102KB8NNNC"), "4.7nF": ("C53987", "CL10B472KB8NNNC"), "10nF": ("C57112", "CL10B103KB8NNNC"),
    "47nF": ("C1622", "CL10B473KB8NNNC"), "100nF": ("C14663", "CC0603KRX7R9BB104"),
    "1uF": ("C15849", "CL10A105KB8NNNC"),          # 1 uF 50 V X5R (also on VBUS)
    "10uF": ("C19702", "CL10A106KP8NNNC"),         # 10 uF 10 V X5R
    "22uF": ("C59461", "CL10A226MQ8NRNC")}         # 22 uF 6.3 V X5R
FP_R = "Resistor_SMD:R_0603_1608Metric"
FP_C = "Capacitor_SMD:C_0603_1608Metric"
FP_SOT323 = "Package_TO_SOT_SMD:SOT-323_SC-70"

libs = SymbolLibs({"e1r2": os.path.join(HERE, "lib", "e1r2.kicad_sym")})
sch = Schematic(NAME, "PanHalo P1 head board M-E01 revision 2", rev="2", date="2026-11-28", company="PanHalo", paper="A1",
                libs=libs,
                comments=["Grip-head board: ESP32-C3-MINI-1-H4X, USB-C charge and flash, BQ24075, TPS63001 3.3 V, AW9523B light ring, buzzer, accelerometer",
                          "Pack PH socket J1 or push-in terminal J2 (5 A fuse each), reverse FET, switched battery rail to the fan board (J3), head cable J5",
                          "Design note: DESIGN.md. Every LCSC number UNCONFIRMED until opened on jlcpcb.com/parts",
                          "4 layers 1.0 mm, two-sided JLC Standard assembly; see README.md for the order"])
sch.POWER_NETS = {k: v for k, v in Schematic.POWER_NETS.items() if k != "VBAT"}   # no power:VBAT symbol in KiCad 9: a label
c = sch.connect


def R(value, at, n1, n2, ref, rot=0, dnp=False, note=None, flag2=False, precise=False):
    if precise:
        f = part("C328421", "PTFR0603B10K0P9", "RESI", "extended", ST_WEB,
                 Note="10 kOhm 0.1 % 25 ppm/K thin film, 0603 (NTC divider)")
    else:
        lc, mpn = RES[value]
        f = part(lc, mpn, "UNI-ROYAL", "basic", ST_REC)
    if note:
        f["Note"] = note
    s = sch.add("Device:R", ref, value + (" 0.1%" if precise else ""), at, footprint=FP_R, rot=rot, fields=f, dnp=dnp,
                in_bom=not dnp)
    c(s, "1", n1)
    c(s, "2", n2, flag=flag2)
    return s


def C(value, at, n1, n2, ref, rot=0):
    lc, mpn = CAP[value]
    s = sch.add("Device:C", ref, value, at, footprint=FP_C, rot=rot,
                fields=part(lc, mpn, "Samsung Electro-Mechanics" if mpn.startswith("CL") else "YAGEO", "basic", ST_REC))
    c(s, "1", n1)
    c(s, "2", n2)
    return s


def NFET(at, d, g, s, ref):
    """2N7002W, SOT-323 (pin 1 G, 2 S, 3 D, as the 2N7002 symbol): 0.9-1.0 mm tall, fits the top face."""
    q = sch.add("Transistor_FET:2N7002", ref, "2N7002W", at, footprint=FP_SOT323,
                fields=part("C190607", "2N7002W", "JSCJ (Jiangsu Changjing)", "extended", ST_WEB,
                            Note="60 V 115 mA N-MOSFET, SOT-323; any 2N7002W with G-S-D on pins 1-2-3 fits"))
    c(q, "1", g)
    c(q, "2", s)
    c(q, "3", d)
    return q


def PFET(at, d, g, s, ref):
    """DMG1013UW-7, SOT-323 P-MOSFET (pin 1 G, 2 S, 3 D, as the AO3401A symbol)."""
    q = sch.add("Transistor_FET:AO3401A", ref, "DMG1013UW-7", at, footprint=FP_SOT323,
                fields=part("C211434", "DMG1013UW-7", "Diodes Incorporated", "extended", ST_WEB,
                            Note="-20 V -0.82 A P-MOSFET, SOT-323"))
    c(q, "1", g)
    c(q, "2", s)
    c(q, "3", d)
    return q


def TP(net, at, ref, fp="TestPoint:TestPoint_Pad_D1.5mm", label=None):
    t = sch.add("Connector:TestPoint", ref, label or net, at, footprint=fp, in_bom=False,
                fields={"JLC_Assemble": "no", "Note": "bare test pad, nothing to place"})
    c(t, "1", net)
    return t


NTC_F = dict(LCSC="C525371", MPN="TCTR0402F10K0F3950T", Manufacturer="RESI", JLC_Tier="extended", LCSC_Status=ST_WEB,
             Note="NTC 10 kOhm 1 %, B25/50 3950 K 1 %, 0402")
FP_NTC = "Resistor_SMD:R_0402_1005Metric"

# =========================================================== A. pack inputs, fuses, reverse-polarity FET
sch.text("A. Pack inputs: PH socket J1 (USE pack, pin 1 +) or push-in terminal J2 (Jauch pack, pole 1 +), 5 A fuse in each branch, reverse-polarity FET Q2 in the common negative lead. ONE PACK ONLY", (25.4, 22.86), size=2.0)
J1 = sch.add("Connector_Generic:Conn_01x02", "J1", "PACK PH2", (30.48, 50.8),
             footprint="e1r2:JST_PH_S2B-PH-SM4-TB_Horizontal_TightCrtYd",
             fields=part("C295747", "S2B-PH-SM4-TB(LF)(SN)", "JST", "extended", ST_R8,
                         Note="side-entry 2-pin PH socket, underside, plug enters from -y; mates PHR-2 on the USE-104060 pack"))
c(J1, "1", "VBAT1")
c(J1, "2", "VBATN")
J2 = sch.add("Connector_Generic:Conn_01x02", "J2", "PACK WIRES", (30.48, 76.2),
             footprint="e1r2:WAGO_2060-452_998-404",
             fields=part("C2765055", "2060-452/998-404", "WAGO", "extended", ST_R8,
                         Note="2-pole SMD push-in terminal 24-18 AWG, 105 C; the Jauch pack's two bare wires (or the bench supply)"))
c(J2, "1", "VBAT2")
c(J2, "2", "VBATN")
for ref, a in (("F1", "VBAT1"), ("F2", "VBAT2")):
    F = sch.add("Device:Fuse", ref, "5A", (55.88, 45.72 if ref == "F1" else 71.12), footprint="Fuse:Fuse_1206_3216Metric",
                rot=90, fields=part("C57525", "0466005.NRHF", "Littelfuse", "extended", ST_R1,
                                    Note="1206 very fast thin-film fuse 5 A 32 V, 50 A breaking"))
    c(F, "1", a)
    c(F, "2", "VBAT")
Q2 = sch.add("Transistor_FET:CSD17581Q3A", "Q2", "CSD17581Q3AT", (60.96, 101.6),
             footprint="Package_SON:VSON-8_3.3x3.3mm_P0.65mm_NexFET",
             fields=part("C2866708", "CSD17581Q3AT", "Texas Instruments", "extended", ST_R1,
                         Note="reverse-polarity switch in the common negative lead"))
c(Q2, "5", "VBATN")
c(Q2, "1", "GND", flag=True)
c(Q2, "4", "Q2_GATE")
R("10k", (78.74, 91.44), "VBAT", "Q2_GATE", "R1")
R("1M", (88.9, 91.44), "Q2_GATE", "GND", "R2")
C("10uF", (101.6, 45.72), "VBAT", "GND", "C1")
R("100k", (124.46, 45.72), "VBAT", "BATSENSE", "R3")
R("100k", (124.46, 66.04), "BATSENSE", "GND", "R4")
C("100nF", (134.62, 66.04), "BATSENSE", "GND", "C3")

# =========================================================== B. fan supply switch (as r1, output to J3)
sch.text("B. Fan supply switch Q1 (on only while FAN_EN is high; 0.8 ms soft start) to the push-in terminal J3", (25.4, 124.46), size=2.0)
Q1 = sch.add("e1r2:CSD25402Q3A_PadDrain", "Q1", "CSD25402Q3A", (55.88, 149.86),
             footprint="Package_SON:VSON-8_3.3x3.3mm_P0.65mm_NexFET",
             fields=part("C111356", "CSD25402Q3A", "Texas Instruments", "extended", ST_R1,
                         Note="P-MOSFET; pin-out S S S G / drain on pad (pins 5-8): check on TI's datasheet (DESIGN.md B)"))
c(Q1, "1", "VBAT")
c(Q1, "5", "VBAT_SW")
c(Q1, "4", "Q1_GATE")
R("100k", (73.66, 139.7), "VBAT", "Q1_GATE", "R5")
C("47nF", (83.82, 139.7), "Q1_GATE", "VBAT_SW", "C4")
R("10k", (93.98, 139.7), "Q1_GATE", "Q1_DRV", "R6")
NFET((106.68, 154.94), "Q1_DRV", "FAN_EN", "GND", "Q8")
R("10k", (121.92, 139.7), "VBAT_SW", "GND", "R7")
J3 = sch.add("Connector_Generic:Conn_01x02", "J3", "FAN SUPPLY", (147.32, 152.4),
             footprint="e1r2:WAGO_2060-452_998-404",
             fields=part("C2765055", "2060-452/998-404", "WAGO", "extended", ST_R8,
                         Note="2-pole push-in terminal: red wire pole 1 (+), black pole 2 (-), 140 mm 22 AWG to the fan board E2-J2"))
c(J3, "1", "VBAT_SW")
c(J3, "2", "GND")

# =========================================================== C. FAN_EN and its hardware vetoes
sch.text("C. FAN_EN: controller request through 1 k; vetoes: USB present (Q5), switched 3.3 V off (Q6/Q7), controller not running (R34)", (25.4, 175.26), size=2.0)
R("1k", (33.02, 195.58), "FAN_EN_MCU", "FAN_EN", "R33")
R("100k", (43.18, 195.58), "FAN_EN", "GND", "R34")
R("10k", (58.42, 195.58), "VBUS", "USB_GATE", "R10")
R("22k", (58.42, 215.9), "USB_GATE", "GND", "R11")
NFET((73.66, 205.74), "FAN_EN", "USB_GATE", "GND", "Q5")
R("100k", (93.98, 195.58), "+3V3", "SW3V3_DOWN", "R37")
NFET((109.22, 205.74), "SW3V3_DOWN", "+3V3_SW", "GND", "Q7")
NFET((124.46, 205.74), "FAN_EN", "SW3V3_DOWN", "GND", "Q6")

# =========================================================== D. USB-C, protection, charger (as r1 rev B2, TH1 own)
sch.text("D. USB-C J4 (charge and flash), TVS, ESD array, BQ24075 charger with power path; TS on its own NTC TH1 at the pack", (162.56, 22.86), size=2.0)
J4 = sch.add("Connector:USB_C_Receptacle_USB2.0_16P", "J4", "USB4105-GF-A", (180.34, 66.04),
             footprint="Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal",
             fields=part("C3020560", "USB4105-GF-A", "GCT", "extended", ST_R8,
                         Note="16-pin USB-C, top-mount type fitted on the underside at the +y edge; may need JLC parts sourcing"))
c(J4, "A4", "VBUS", flag=True)
c(J4, "A1", "GND")
c(J4, "S1", "GND")
c(J4, "A5", "CC1")
c(J4, "B5", "CC2")
c(J4, "A6", "USB_DP")
c(J4, "B6", "USB_DP")
c(J4, "A7", "USB_DN")
c(J4, "B7", "USB_DN")
sch.no_connect(J4, "A8")
sch.no_connect(J4, "B8")
R("5.1k", (208.28, 83.82), "CC1", "GND", "R8")
R("5.1k", (218.44, 83.82), "CC2", "GND", "R9")
D20 = sch.add("Device:D_Zener", "D20", "SMAJ22A", (231.14, 45.72), footprint="Diode_SMD:D_SMA", rot=90,
              fields=part("C353464", "SMAJ22A", "Shandong Jingdao Microelectronics", "extended", ST_R1,
                          Note="unidirectional TVS 22 V stand-off, 400 W, SMA; cathode band to VBUS"))
c(D20, "1", "VBUS")
c(D20, "2", "GND")
U5 = sch.add("Power_Protection:USBLC6-2SC6", "U5", "USBLC6-2SC6", (246.38, 86.36),
             fields=part("C7519", "USBLC6-2SC6", "STMicroelectronics", "extended", ST_R1,
                         Note="its VBUS reference pin on +3V3, not on VBUS (20 V fault)"))
c(U5, "1", "USB_DN")
c(U5, "6", "USB_DN")
c(U5, "3", "USB_DP")
c(U5, "4", "USB_DP")
c(U5, "2", "GND")
c(U5, "5", "+3V3")
U2 = sch.add("Battery_Management:BQ24075RGT", "U2", "BQ24075RGTR", (200.66, 147.32),
             footprint="e1r2:VQFN-16_3x3_BQ24075_Vias",
             fields=part("C15464", "BQ24075RGTR", "Texas Instruments", "extended", ST_R1))
c(U2, "13", "VBUS")
c(U2, "10", "VSYS")
c(U2, "2", "VBAT")
c(U2, "8", "GND")
c(U2, "1", "TS_NTC")
c(U2, "4", "CHG_CE")
c(U2, "5", "ILIM_HI")
c(U2, "6", "CHG_EN1")
c(U2, "7", "PGOOD_N")
c(U2, "9", "CHG_N")
c(U2, "12", "ILIM_R")
c(U2, "14", "TMR_R")
c(U2, "15", "GND")
c(U2, "16", "ISET_R")
C("1uF", (160.02, 129.54), "VBUS", "GND", "C6")
C("10uF", (170.18, 129.54), "VSYS", "GND", "C7")
C("10uF", (233.68, 124.46), "VBAT", "GND", "C8")
TH1 = sch.add("Device:Thermistor_NTC", "TH1", "10k B3950", (162.56, 172.72), footprint=FP_NTC,
              fields=dict(NTC_F, Note="charger TS only: 10 kOhm 1 %, B 3950 (window about 3.5-47 C); underside at (18, +2) over the pack"))
c(TH1, "1", "TS_NTC")
c(TH1, "2", "GND")
R("1k", (238.76, 160.02), "ISET_R", "GND", "R12", note="ISET: 890 A.ohm / 1.0 kohm = 0.89 A fast charge (est.)")
R("1.2k", (238.76, 180.34), "ILIM_R", "GND", "R15", note="ILIM: 1550 A.ohm / 1.2 kohm = 1.29 A input in ILIM mode (est.)")
R("68k", (248.92, 195.58), "TMR_R", "GND", "R16", note="safety timer: fast charge 9.1 h, precharge 54 min (est.)")
R("100k", (175.26, 190.5), "CHG_CE", "GND", "R17")
R("100k", (185.42, 190.5), "ILIM_HI", "GND", "R18")
R("100k", (195.58, 190.5), "+3V3", "CHG_EN1", "R19")
NFET((210.82, 200.66), "CHG_EN1", "ILIM_HI", "GND", "Q10")
R("100k", (226.06, 190.5), "+3V3", "PGOOD_N", "R20")
R("100k", (226.06, 210.82), "+3V3", "CHG_N", "R21")

# =========================================================== E. 3.3 V buck-boost (as r1)
sch.text("E. 3.3 V supply: TPS63001 buck-boost (1.8-5.5 V in), fixed 3.3 V; low inductor L1 beside it on the top face", (320.04, 22.86), size=2.0)
U3 = sch.add("Regulator_Switching:TPS63001", "U3", "TPS63001DRCR", (355.6, 63.5),
             footprint="e1r2:Texas_DRC0010J_NoVias",
             fields=part("C28060", "TPS63001DRCR", "Texas Instruments", "extended", ST_R1))
c(U3, "5", "VSYS")
c(U3, "6", "VSYS")
c(U3, "7", "VSYS")
c(U3, "8", "BB_VINA")
c(U3, "4", "BB_L1")
c(U3, "2", "BB_L2")
c(U3, "1", "+3V3")
c(U3, "10", "BB_FB")
c(U3, "3", "GND")
c(U3, "9", "GND")
L1 = sch.add("Device:L", "L1", "2.2uH", (355.6, 33.02), footprint="Inductor_SMD:L_1008_2520Metric", rot=90,
             fields=part("C488330", "DFE252010F-2R2M=P2", "Murata", "extended", ST_WEB,
                         Note="2.2 uH 2.5 x 2.0 x 1.0 mm max, 2.3 A rated, 97 mOhm; TOP face beside U3 (the definition's 3 mm part does not fit an underside zone)"))
c(L1, "1", "BB_L1")
c(L1, "2", "BB_L2")
C("10uF", (325.12, 88.9), "VSYS", "GND", "C9")
R("10", (335.28, 88.9), "VSYS", "BB_VINA", "R22", flag2=True)
C("100nF", (345.44, 88.9), "BB_VINA", "GND", "C10")
C("22uF", (391.16, 88.9), "+3V3", "GND", "C11")
C("22uF", (401.32, 88.9), "+3V3", "GND", "C12")
R("0", (378.46, 88.9), "BB_FB", "+3V3", "R23", note="TPS63001: 0 ohm. With a TPS63000 instead: 1 MOhm here and 180 k in R24 (3.28 V)")
R("180k", (368.3, 88.9), "BB_FB", "GND", "R24", dnp=True, note="not fitted with the TPS63001")

# =========================================================== F. controller, button, sensors
sch.text("F. ESP32-C3-MINI-1-H4X (underside, front D-zone, antenna at its -x end), button, board and cell sensors, recovery pads", (25.4, 233.68), size=2.0)
U1 = sch.add("e1r2:ESP32-C3-MINI-1", "U1", "ESP32-C3-MINI-1-H4X", (76.2, 294.64),
             footprint="e1r2:ESP32-C3-MINI-1",
             fields=part("C41349510", "ESP32-C3-MINI-1-H4X", "Espressif Systems", "extended", ST_R8,
                         Note="105 C, 4 MB; equal: ESP32-C3-MINI-1-H4 (C2934569). Symbol and land: Espressif's KiCad library"))
c(U1, "3", "+3V3")
c(U1, "1", "GND")
c(U1, "8", "ESP_EN")
c(U1, "12", "NTC_BOARD")     # GPIO0
c(U1, "13", "NTC_CELL")      # GPIO1
c(U1, "5", "SCL")            # GPIO2 (strapping: pulled up)
c(U1, "6", "BATSENSE")       # GPIO3
c(U1, "18", "BTN_IN")        # GPIO4
c(U1, "19", "PGOOD_N")       # GPIO5
c(U1, "20", "CHG_CE")        # GPIO6
c(U1, "21", "FG_IN")         # GPIO7
c(U1, "22", "SDA")           # GPIO8 (strapping: pulled up)
c(U1, "23", "BOOT_N")        # GPIO9 (strapping: BOOT pads)
c(U1, "16", "FAN_EN_MCU")    # GPIO10
c(U1, "26", "USB_DN")        # GPIO18
c(U1, "27", "USB_DP")        # GPIO19
c(U1, "30", "ACC_INT")       # GPIO20
c(U1, "31", "SPEED_PWM")     # GPIO21
for p in ("4", "7", "9", "10", "15", "17", "24", "25", "28", "29", "32", "33", "34", "35"):
    sch.no_connect(U1, p)
C("10uF", (25.4, 345.44), "+3V3", "GND", "C13")
C("100nF", (35.56, 345.44), "+3V3", "GND", "C14")
R("10k", (121.92, 251.46), "+3V3", "ESP_EN", "R25")
C("1uF", (132.08, 251.46), "ESP_EN", "GND", "C15")
R("10k", (121.92, 279.4), "+3V3", "BOOT_N", "R26")
R("10k", (121.92, 307.34), "+3V3", "BTN_SW", "R27")
C("100nF", (132.08, 307.34), "BTN_SW", "GND", "C16")
R("1k", (142.24, 307.34), "BTN_SW", "BTN_IN", "R28")
SW1 = sch.add("Switch:SW_Push", "SW1", "USER BUTTON", (160.02, 309.88), footprint="panhalo_p1:SW_Push_1P1T_XKB_TS-1187A",
              fields=part("C318884", "TS-1187A-B-A-B", "XKB Connection", "basic", ST_R8,
                          Note="1.5 mm tall, 160 gf; top face centre under the button cap"))
c(SW1, "1", "BTN_SW")
c(SW1, "2", "GND")
R("10k", (121.92, 335.28), "+3V3", "NTC_BOARD", "R29", precise=True)
C("100nF", (132.08, 335.28), "NTC_BOARD", "GND", "C17")
RT1 = sch.add("Device:Thermistor_NTC", "RT1", "10k B3950", (142.24, 340.36), footprint=FP_NTC,
              fields=dict(NTC_F, Note="board sensor, top face beside the charger"))
c(RT1, "1", "NTC_BOARD")
c(RT1, "2", "GND")
R("10k", (160.02, 335.28), "+3V3", "NTC_CELL", "R30", precise=True)
C("100nF", (170.18, 335.28), "NTC_CELL", "GND", "C18")
RT2 = sch.add("Device:Thermistor_NTC", "RT2", "10k B3950", (180.34, 340.36), footprint=FP_NTC,
              fields=dict(NTC_F, Note="cell sensor, underside at (18, -2) over the pack, under its own 6 x 6 pad"))
c(RT2, "1", "NTC_CELL")
c(RT2, "2", "GND")
R("4.7k", (25.4, 375.92), "+3V3", "SDA", "R31")
R("4.7k", (35.56, 375.92), "+3V3", "SCL", "R32")
# recovery pad pairs on the underside (back D-zone): GPIO9 and EN, each beside a ground pad
TP("BOOT_N", (60.96, 375.92), "TP16", fp="TestPoint:TestPoint_Pad_1.5x1.5mm", label="BOOT")
TP("GND", (73.66, 375.92), "TP17", fp="TestPoint:TestPoint_Pad_1.5x1.5mm")
TP("ESP_EN", (86.36, 375.92), "TP18", fp="TestPoint:TestPoint_Pad_1.5x1.5mm", label="EN")
TP("GND", (99.06, 375.92), "TP19", fp="TestPoint:TestPoint_Pad_1.5x1.5mm")

# =========================================================== G. switched 3.3 V, bus isolator, head cable J5
sch.text("G. Switched +3V3_SW (Q4, from LED-driver port P1_3, active low), I2C isolator Q12/Q13, speed and FG lines, head cable J5", (198.12, 233.68), size=2.0)
PFET((251.46, 302.26), "+3V3_SW", "Q4_GATE", "+3V3", "Q4")
R("100k", (238.76, 289.56), "+3V3", "Q4_GATE", "R40")
C("47nF", (269.24, 289.56), "Q4_GATE", "+3V3_SW", "C21")
R("10k", (279.4, 289.56), "Q4_GATE", "V3SW_EN_N", "R41")
C("1uF", (317.5, 289.56), "+3V3_SW", "GND", "C22")
R("100k", (327.66, 289.56), "+3V3_SW", "GND", "R43")
NFET((228.6, 337.82), "SDA", "+3V3_SW", "SDA_C", "Q12")
NFET((248.92, 337.82), "SCL", "+3V3_SW", "SCL_C", "Q13")
R("4.7k", (264.16, 325.12), "+3V3_SW", "SDA_C", "R44")
R("4.7k", (274.32, 325.12), "+3V3_SW", "SCL_C", "R45")
R("470", (205.74, 256.54), "SPEED_PWM", "SPEED", "R38")
R("1k", (215.9, 256.54), "FG", "FG_IN", "R39")
C("1nF", (226.06, 256.54), "FG_IN", "GND", "C20")
R("100k", (236.22, 256.54), "FG", "GND", "R35", note="FG reads low (fault / no fan board) when the cable is out")
J5 = sch.add("Connector_Generic:Conn_01x06", "J5", "HEAD CABLE", (304.8, 350.52),
             footprint="e1r2:Molex_PicoBlade_53398-0671_Vertical_TightCrtYd",
             fields=part("C277393", "53398-0671", "Molex", "extended", ST_WEB,
                         Note="PicoBlade 6 circuits, vertical SMD (plug from below), underside front D-zone; ready-made PicoBlade cable 100 mm to E2-J4"))
for pin, net in ((1, "+3V3_SW"), (2, "GND"), (3, "SDA_C"), (4, "SCL_C"), (5, "SPEED"), (6, "FG")):
    c(J5, str(pin), net)

# =========================================================== H. LED driver and light ring (as r1; P1_4 now the buzzer)
sch.text("H. AW9523B LED driver (0x58) and the light ring: 18 LEDs at r 36.1, groups F (front 270), R (right 0), L (left 180)", (360.68, 233.68), size=2.0)
U4 = sch.add("Interface_Expansion:AW9523B", "U4", "AW9523BTQR", (393.7, 289.56),
             footprint="Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm",
             fields=part("C148077", "AW9523BTQR", "AWINIC (Shanghai Awinic Tech)", "extended", ST_R1))
c(U4, "21", "+3V3")
c(U4, "9", "GND")
c(U4, "18", "GND")
c(U4, "24", "GND")
c(U4, "19", "SCL")
c(U4, "20", "SDA")
c(U4, "23", "AW_RST_N")
sch.no_connect(U4, "22")
# Layout revision (28 Nov, routing run 7): the right group's amber and red moved to the free ports on U4's right
# side (P0_7 pin 13, P1_6 pin 16), which face the right LEDs; P0_4 (pin 10) and P1_1 (pin 2) are now spare.
PORTS = {"5": "LED_W_F", "6": "LED_W_R", "7": "LED_W_L", "8": "LED_A_F", "13": "LED_A_R", "11": "LED_A_L",
         "12": "CHG_N", "1": "LED_R_F", "16": "LED_R_R", "3": "LED_R_L", "4": "V3SW_EN_N", "14": "BUZ_EN",
         "15": "ILIM_HI"}
for pin, net in PORTS.items():
    c(U4, pin, net)
for pin in ("2", "10", "17"):     # P1_1, P0_4, P1_7 spare
    sch.no_connect(U4, pin)
R("10k", (434.34, 254.0), "+3V3", "AW_RST_N", "R46")
C("1uF", (444.5, 254.0), "+3V3", "GND", "C23")
C("100nF", (454.66, 254.0), "+3V3", "GND", "C24")
SEGS = [("R", 0.0), ("L", 180.0), ("F", 270.0)]
OFFS = [(-30, "W"), (-18, "A"), (-6, "W"), (6, "W"), (18, "R"), (30, "W")]
LEDPART = {"W": ("C2290", "KT-0603W", "Hubei KENTO Elec", "WHITE", "33"),
           "A": ("C72038", "19-217/Y5C-AM1N2B/3T", "Everlight Elec", "AMBER", "68"),
           "R": ("C2286", "KT-0603R", "Hubei KENTO Elec", "RED", "68")}
LED_TABLE = []
n = 0
x0, y0 = 360.68, 345.44
for seg, centre in SEGS:
    for oi, (off, col) in enumerate(OFFS):
        n += 1
        if seg == "F" and col == "A":
            off = -21      # 3 degrees from the definition's -18: keeps its pads off the module's antenna (DESIGN.md)
        ang = (centre + off) % 360
        lc, mpn, maker, val, rb = LEDPART[col]
        x = x0 + (n - 1) % 9 * 22.86
        y = y0 + (n - 1) // 9 * 40.64
        d = sch.add("Device:LED", f"D{n}", val, (x, y + 12.7), footprint="LED_SMD:LED_0603_1608Metric", rot=90,
                    fields=part(lc, mpn, maker, "basic", ST_R8, Ring_angle_deg=f"{ang:g}", Segment=seg,
                                Note="0603, 0.8 mm tall required (height UNCONFIRMED, R8 3.6)"))
        c(d, "2", "+3V3")
        c(d, "1", f"LEDK_{seg}{oi + 1}")
        R(rb, (x, y + 27.94), f"LEDK_{seg}{oi + 1}", f"LED_{col}_{seg}", f"R{100 + n}")
        LED_TABLE.append((f"D{n}", seg, col, ang, f"R{100 + n}"))

# =========================================================== I. accelerometer
sch.text("I. LIS2DH12 accelerometer (I2C 0x19, controller side of the isolator), INT1 to GPIO20", (25.4, 398.78), size=2.0)
U6 = sch.add("Sensor_Motion:LIS2DE12", "U6", "LIS2DH12TR", (50.8, 431.8), footprint="Package_LGA:LGA-12_2x2mm_P0.5mm",
             fields=part("C110926", "LIS2DH12TR", "STMicroelectronics", "extended", ST_R8,
                         Note="KiCad's LIS2DE12 symbol: same 12 pins as the LIS2DH12 (R10 7: pin 11 INT2, pin 12 INT1 by 3 of 4 sources)"))
c(U6, "9", "+3V3")
c(U6, "10", "+3V3")
c(U6, "2", "+3V3")     # CS high: I2C
c(U6, "3", "ACC_SA0")  # SA0 high through R50: address 0x19
c(U6, "1", "SCL")
c(U6, "4", "SDA")
c(U6, "6", "GND")     # 7 and 8 are stacked on 6 in the symbol
c(U6, "5", "GND")      # reserved: to ground
c(U6, "12", "ACC_INT")
sch.no_connect(U6, "11")
C("100nF", (76.2, 431.8), "+3V3", "GND", "C25")
R("10k", (96.52, 421.64), "+3V3", "ACC_SA0", "R50", note="SA0/SDO high: I2C address 0x19")
C("10uF", (86.36, 431.8), "+3V3", "GND", "C26")

# =========================================================== J. buzzer with its own tone oscillator
sch.text("J. Buzzer BZ1 (passive 4 kHz transducer): P1_4 (BUZ_EN) gates a Schmitt-NAND RC oscillator U7 that drives the P-MOSFET Q9", (114.3, 398.78), size=2.0)
U7 = sch.add("74xGxx:74LVC1G00", "U7", "SN74LVC1G132DBVR", (139.7, 431.8), footprint="Package_TO_SOT_SMD:SOT-23-5",
             fields=part("C403723", "SN74LVC1G132DBVR", "Texas Instruments", "extended", ST_WEB,
                         Note="single 2-input NAND with Schmitt inputs (KiCad's 74LVC1G00 symbol: same pins 1 A, 2 B, 3 GND, 4 Y, 5 VCC)"))
c(U7, "1", "BUZ_EN")
c(U7, "2", "BUZ_RC")
c(U7, "4", "BUZ_OSC")
c(U7, "5", "+3V3")
c(U7, "3", "GND")
C("100nF", (165.1, 431.8), "+3V3", "GND", "C27")
R("56k", (175.26, 421.64), "BUZ_OSC", "BUZ_RC", "R47", note="with C28 4.7 nF: about 4.0 kHz (est.; 2.8-5.5 kHz over the gate's threshold spread)")
C("4.7nF", (185.42, 431.8), "BUZ_RC", "GND", "C28")
R("100k", (195.58, 431.8), "BUZ_EN", "GND", "R48")
PFET((210.82, 431.8), "BUZ_DRV", "BUZ_OSC", "+3V3", "Q9")
R("22", (226.06, 431.8), "BUZ_DRV", "BUZ_P", "R49", note="limits the coil current to about 85 mA peak (est.)")
D21 = sch.add("Device:D", "D21", "1N4148WS", (241.3, 441.96), footprint="Diode_SMD:D_SOD-323", rot=90,
              fields=part("C2128", "1N4148WS", "Changjiang Electronics", "basic", ST_REC, Note="flyback across the transducer coil"))
c(D21, "1", "BUZ_P")     # cathode
c(D21, "2", "GND")       # anode
BZ1 = sch.add("Device:Buzzer", "BZ1", "MLT-5020", (256.54, 441.96), footprint="e1r2:Buzzer_5020_3pad",
              fields=part("C94598", "MLT-5020", "Jiangsu Huaneng Elec", "extended", ST_WEB,
                          Note="5 x 5 x 2 magnetic transducer, 4 kHz, externally driven. RATED BELOW 85 C (70 C class, UNCONFIRMED): lead's waiver, or CUI CMT-5023S-SMT-TR on the same land by parts sourcing"))
c(BZ1, "1", "BUZ_P")
c(BZ1, "2", "GND")

# =========================================================== K. test pads, holes
sch.text("K. Test pads (top face, r 27-33, under the top ring; not placed parts) and the four M2 holes", (25.4, 474.98), size=2.0)
TPS = [("GND", "TP1"), ("GND", "TP2"), ("VBAT", "TP3", "VBAT"), ("VSYS", "TP4"), ("+3V3", "TP5", "3V3"), ("VBUS", "TP6"),
       ("+3V3_SW", "TP7", "3V3SW"), ("VBAT_SW", "TP8", "VBSW"), ("FAN_EN", "TP9", "FANEN"), ("SDA", "TP10"),
       ("SCL", "TP11"), ("SPEED", "TP12", "SPD"), ("FG", "TP13"), ("ESP_EN", "TP14", "EN"), ("BOOT_N", "TP15", "IO9")]
for i, t in enumerate(TPS):
    TP(t[0], (30.48 + (i % 8) * 22.86, 490.22 + (i // 8) * 15.24), t[1], label=t[2] if len(t) > 2 else None)
for i in range(4):
    sch.add("Mechanical:MountingHole", f"H{i + 1}", "M2", (220.98 + i * 15.24, 490.22),
            footprint="e1r2:MountingHole_2.4mm_NPTH", in_bom=False)

# =========================================================== SIMPLIFIED BUILD (brief 10.12, 28 Nov 2026)
# Copper unchanged. Parts that only served a removed function are left unplaced at assembly (JLC_Assemble = no):
# they stay in the schematic and on the board (bare pads); the release script drops them from the JLC BOM and CPL.
# The pack goes into the push-in terminal J2 only (one pack: the Jauch wires), so the PH socket J1 and its fuse F1 go.
SIMPLIFIED_NOT_PLACED = {
    "BZ1": "buzzer (removed)", "Q9": "buzzer driver", "R49": "buzzer series resistor", "D21": "buzzer clamp diode",
    "U7": "buzzer oscillator", "R47": "buzzer oscillator timing", "C28": "buzzer oscillator timing",
    "R48": "buzzer enable pull-down", "C27": "decoupling of U7",
    "U6": "accelerometer (removed)", "R50": "accelerometer address strap", "C25": "decoupling of U6",
    "C26": "decoupling of U6",
    "RT1": "board thermistor (temperature sensing removed; RT2 at the cell stays)", "R29": "pull-up of RT1",
    "C17": "filter of RT1",
    "J1": "second pack input (one pack, wires into J2)", "F1": "fuse of J1",
}
for s in sch.symbols:
    if s.ref in SIMPLIFIED_NOT_PLACED:
        s.fields["JLC_Assemble"] = "no"
        s.fields["Build_Note"] = "simplified build: not placed, " + SIMPLIFIED_NOT_PLACED[s.ref]
    elif s.ref == "R30":   # changed value: 1 % basic part instead of the 0.1 % extended one (one fewer extended line)
        s.value = "10k"
        lc, mpn = RES["10k"]
        s.fields.update(part(lc, mpn, "UNI-ROYAL", "basic", ST_REC))
        s.fields["Note"] = "10 kOhm 1 % (RT2 divider; was 0.1 %: under 0.5 C error at 60 C, est.)"
        s.fields["Build_Note"] = "simplified build: value changed from 10k 0.1% (extended) to 10k 1% (basic)"

left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
sch.save(OUT)
print("wrote", OUT)
os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
with open(os.path.join(HERE, "reports", "led_table.csv"), "w") as f:
    f.write("ref,segment,colour,ring_angle_deg,ballast\n")
    for row in LED_TABLE:
        f.write(",".join(str(x) for x in row) + "\n")
nets = sorted(sch.nets.items())
print(f"{len(sch.symbols)} symbols, {len(nets)} nets")
with open(os.path.join(HERE, "reports", "schematic_nets.txt"), "w") as f:
    for name, nodes in nets:
        f.write(f"{name:14s} {' '.join(r + '.' + p for r, p in nodes)}\n")
