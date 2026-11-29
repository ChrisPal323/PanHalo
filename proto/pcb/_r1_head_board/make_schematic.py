"""PanHalo P1 head board M-E01: write the schematic (P1_M-E01_head-board.kicad_sch) by script.

Run inside the KiCad chroot:   kpython make_schematic.py
Then ERC:  kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json \
               P1_M-E01_head-board.kicad_sch

Every part, value, footprint and LCSC number here is explained in DESIGN.md (same section numbers).
LCSC numbers: [web] = seen in a web search result during this job; [recalled] = from memory;
"C0" = placeholder, no number known: the part must be chosen on jlcpcb.com/parts on the day of the order.
All are UNCONFIRMED (stock, price and the part behind each number).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

NAME = "P1_M-E01_head-board"
OUT = os.environ.get("PANHALO_E1_SCH_OUT", os.path.join(HERE, NAME + ".kicad_sch"))

ST_WEB = "unverified: number seen on lcsc.com/jlcpcb.com in a web search result (24 Nov 2026); stock not checked"
ST_REC = "unverified: number recalled from memory; check the part behind it on jlcpcb.com/parts"
ST_LOW = "unverified: number recalled with LOW confidence; search the MPN on jlcpcb.com/parts and replace"
ST_NONE = "PLACEHOLDER C0: no number known; choose a part to the description on jlcpcb.com/parts before ordering"
ST_WEB2 = "unverified: number seen on lcsc.com/jlcpcb.com in a web search result (27 Nov 2026); stock and price not checked"


def part(lcsc, mpn, maker, tier, status, **extra):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status}
    f.update({k: str(v) for k, v in extra.items()})
    return f


# ---- common passives (UNI-ROYAL 0603 resistors and Samsung capacitors, JLC basic, numbers recalled)
RES = {  # value: (LCSC, MPN)
    "0": ("C21189", "0603WAF0000T5E"), "10": ("C22859", "0603WAF100JT5E"), "33": ("C23140", "0603WAF330JT5E"),
    "68": ("C27592", "0603WAF680JT5E"), "470": ("C23179", "0603WAF4700T5E"), "1k": ("C21190", "0603WAF1001T5E"),
    "1.2k": ("C22765", "0603WAF1201T5E"), "1.8k": ("C4177", "0603WAF1801T5E"), "4.7k": ("C23162", "0603WAF4701T5E"),
    "5.1k": ("C23186", "0603WAF5101T5E"), "10k": ("C25804", "0603WAF1002T5E"), "22k": ("C31850", "0603WAF2202T5E"),
    "47k": ("C25819", "0603WAF4702T5E"), "56k": ("C23206", "0603WAF5602T5E"), "100k": ("C25803", "0603WAF1003T5E"),
    "180k": ("C22827", "0603WAF1803T5E"), "1M": ("C22935", "0603WAF1004T5E"), "68k": ("C36871", "0603WAF6802T5E"),
}
CAP = {  # value: (LCSC, MPN, footprint size)
    "1nF": ("C1588", "CL10B102KB8NNNC", "0603"), "10nF": ("C57112", "CL10B103KB8NNNC", "0603"),
    "47nF": ("C1622", "CL10B473KB8NNNC", "0603"), "100nF": ("C14663", "CC0603KRX7R9BB104", "0603"),
    "1uF": ("C15849", "CL10A105KB8NNNC", "0603"), "1uF/50V": ("C28323", "CL21B105KBFNNNE", "0805"),
    "10uF": ("C15850", "CL21A106KAYNNNE", "0805"), "22uF": ("C45783", "CL21A226MAQNNNE", "0805"),
}
FP_R = "Resistor_SMD:R_0603_1608Metric"
FP_C = {"0603": "Capacitor_SMD:C_0603_1608Metric", "0805": "Capacitor_SMD:C_0805_2012Metric"}

libs = SymbolLibs({"e1_head": os.path.join(HERE, "lib", "e1_head.kicad_sym")})
sch = Schematic(NAME, "PanHalo P1 head board M-E01", rev="B2", date="2026-11-27", company="PanHalo", paper="A1",
                libs=libs,
                comments=["Grip-head board: ESP32-C3, USB-C charge and flash, BQ24075, TPS63001 3.3 V, AW9523B light ring",
                          "Battery screw plug with reverse-polarity FET, switched battery rail to the power board (12-way XH)",
                          "Design note: DESIGN.md. LCSC numbers UNCONFIRMED; C0 = placeholder, choose on the day",
                          "4 layers, two-sided JLC Standard assembly; see README.md for the order"])
c = sch.connect
_n = {"R": 0, "C": 0, "Q": 0, "TP": 0}


def R(value, at, n1, n2, ref=None, rot=0, dnp=False, note=None, flag2=False):
    _n["R"] += 1
    ref = ref or f"R{_n['R']}"
    lc, mpn = RES[value]
    f = part(lc, mpn, "UNI-ROYAL", "basic", ST_REC)
    if note:
        f["Note"] = note
    s = sch.add("Device:R", ref, value, at, footprint=FP_R, rot=rot, fields=f, dnp=dnp, in_bom=not dnp)
    c(s, "1", n1)
    c(s, "2", n2, flag=flag2)
    return s


def C(value, at, n1, n2, ref=None, rot=0):
    _n["C"] += 1
    ref = ref or f"C{_n['C']}"
    lc, mpn, size = CAP[value]
    s = sch.add("Device:C", ref, value.replace("/50V", " 50V"), at, footprint=FP_C[size], rot=rot,
                fields=part(lc, mpn, "Samsung Electro-Mechanics" if mpn.startswith("CL") else "YAGEO", "basic", ST_REC))
    c(s, "1", n1)
    c(s, "2", n2)
    return s


def NFET(at, d, g, s, ref, value="AO3400A", lib="Transistor_FET:AO3400A", lc="C20917", mpn="AO3400A",
         maker="Alpha & Omega Semiconductor", status=ST_REC, tier="basic", fp="Package_TO_SOT_SMD:SOT-23"):
    q = sch.add(lib, ref, value, at, footprint=fp, fields=part(lc, mpn, maker, tier, status))
    c(q, "1" if lib.endswith(("AO3400A", "AO3401A", "BSS138", "2N7002")) else "4", g)
    if lib.endswith(("AO3400A", "AO3401A", "BSS138", "2N7002")):
        c(q, "2", s)
        c(q, "3", d)
    return q


def TP(net, at, ref, fp="TestPoint:TestPoint_Pad_D1.5mm", label=None):
    t = sch.add("Connector:TestPoint", ref, label or net, at, footprint=fp, in_bom=False,
                fields={"JLC_Assemble": "no", "Note": "bare test pad, nothing to place"})
    c(t, "1", net)
    return t


# =========================================================== A. battery input, fuse, reverse FET, rail switch
sch.text("A. Battery plug J1 (BP-03 pack, red = pin 1), reverse-polarity FET Q2, fuse F1, cell voltage divider", (25.4, 22.86), size=2.0)
J1 = sch.add("Connector_Generic:Conn_01x02", "J1", "BATTERY 3.81mm", (30.48, 50.8),
             footprint="e1_head:PhoenixMC_3.81_2P_H_Hole1.5",
             fields=part("C8387", "WJ15EDGRC-3.81-02P-14-00A", "Ningbo Kangnex Elec", "extended", ST_WEB2,
                         Note="2-way right-angle pluggable header, 3.81 mm, 8 A, 300 V (Phoenix MC 1,5/2-G-3.81 "
                         "pattern, holes 1.5 mm); its plug WJ15EDGK-3.81-02P-14-00A (C8466) is BP-38, bought with "
                         "the boards; second choice MAX MX15EDGRC-3.81-02P-GN01-Cu-A (C5188157)"))
c(J1, "1", "BAT_RAW_P")
c(J1, "2", "BAT_RAW_N")
F1 = sch.add("Device:Fuse", "F1", "5A", (55.88, 40.64), footprint="Fuse:Fuse_1206_3216Metric", rot=90,
             fields=part("C57525", "0466005.NRHF", "Littelfuse", "extended", ST_WEB2,
                         Note="1206 very fast thin-film fuse 5 A 32 V, 50 A breaking; second choice TLC F12F5 (C2924993)"))
c(F1, "1", "BAT_RAW_P")
c(F1, "2", "BAT_P")
Q2 = sch.add("Transistor_FET:CSD17581Q3A", "Q2", "CSD17581Q3AT", (60.96, 76.2),
             footprint="Package_SON:VSON-8_3.3x3.3mm_P0.65mm_NexFET",
             fields=part("C2866708", "CSD17581Q3AT", "Texas Instruments", "extended", ST_WEB,
                         Note="reverse-polarity switch in the negative lead"))
c(Q2, "5", "BAT_RAW_N")      # drain to the pack's negative wire
c(Q2, "1", "GND", flag=True)  # source (pins 1-3) to board ground
c(Q2, "4", "Q2_GATE")
R("10k", (78.74, 66.04), "BAT_RAW_P", "Q2_GATE", ref="R1")
R("1M", (88.9, 66.04), "Q2_GATE", "GND", ref="R2")
C("10uF", (101.6, 40.64), "BAT_P", "GND", ref="C1")
R("100k", (124.46, 40.64), "BAT_P", "BATSENSE", ref="R3")
R("100k", (124.46, 60.96), "BATSENSE", "GND", ref="R4")
C("100nF", (134.62, 60.96), "BATSENSE", "GND", ref="C3")

sch.text("Battery-rail switch Q1 (on only while FAN_EN is high; 0.8 ms soft start)", (25.4, 96.52), size=2.0)
Q1 = sch.add("e1_head:CSD25402Q3A_PadDrain", "Q1", "CSD25402Q3A", (55.88, 121.92),
             footprint="Package_SON:VSON-8_3.3x3.3mm_P0.65mm_NexFET",
             fields=part("C111356", "CSD25402Q3A", "Texas Instruments", "extended", ST_WEB,
                         Note="pin-out S S S G / drain on pad: confirm on TI's datasheet (DESIGN.md 3.4)"))
c(Q1, "1", "BAT_P")          # source pins 1-3
c(Q1, "5", "VBAT_SW")        # drain = pad
c(Q1, "4", "Q1_GATE")
R("100k", (73.66, 111.76), "BAT_P", "Q1_GATE", ref="R5")
C("47nF", (83.82, 111.76), "Q1_GATE", "VBAT_SW", ref="C4")
R("10k", (93.98, 111.76), "Q1_GATE", "Q1_DRV", ref="R6")
NFET((106.68, 127.0), "Q1_DRV", "FAN_EN", "GND", "Q8")
R("10k", (121.92, 111.76), "VBAT_SW", "GND", ref="R7")
C("10uF", (132.08, 111.76), "VBAT_SW", "GND", ref="C5")

# =========================================================== B. USB-C, protection, charger
sch.text("B. USB-C J4 (charge and flash), TVS, ESD array, BQ24075 charger with power path", (162.56, 22.86), size=2.0)
J4 = sch.add("Connector:USB_C_Receptacle_USB2.0_16P", "J4", "TYPE-C-31-M-12", (180.34, 66.04),
             footprint="panhalo_p1:USB_C_Receptacle_HRO_TYPE-C-31-M-12",
             fields=part("C165948", "TYPE-C-31-M-12", "HRO (Korean Hroparts)", "extended", ST_REC))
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
R("5.1k", (208.28, 83.82), "CC1", "GND", ref="R8")
R("5.1k", (218.44, 83.82), "CC2", "GND", ref="R9")
D20 = sch.add("Device:D_Zener", "D20", "SMAJ22A", (231.14, 45.72), footprint="Diode_SMD:D_SMA", rot=90,
              fields=part("C353464", "SMAJ22A", "Shandong Jingdao Microelectronics", "extended", ST_WEB2,
                          Note="unidirectional TVS, 22 V stand-off, 400 W, SMA; cathode band to VBUS; second "
                          "choice JSCJ SMAJ22A (C5294341) or Littelfuse SMAJ22A (C148220)"))
c(D20, "1", "VBUS")          # cathode
c(D20, "2", "GND")           # anode
U5 = sch.add("Power_Protection:USBLC6-2SC6", "U5", "USBLC6-2SC6", (246.38, 86.36),
             fields=part("C7519", "USBLC6-2SC6", "STMicroelectronics", "extended", ST_REC,
                         Note="VBUS reference pin on +3V3, not on VBUS (20 V fault)"))
c(U5, "1", "USB_DN")
c(U5, "6", "USB_DN")
c(U5, "3", "USB_DP")
c(U5, "4", "USB_DP")
c(U5, "2", "GND")
c(U5, "5", "+3V3")
# USB-present veto on FAN_EN
R("10k", (271.78, 45.72), "VBUS", "USB_GATE", ref="R10")
R("22k", (271.78, 66.04), "USB_GATE", "GND", ref="R11")
NFET((287.02, 55.88), "FAN_EN", "USB_GATE", "GND", "Q5", value="2N7002", lib="Transistor_FET:2N7002", lc="C8545",
     mpn="2N7002", maker="Changjiang Electronics", status=ST_REC)
# Bench jumper (lead ruling 8.15): a shunt on JP1 holds Q5's gate low, so the fan can run with USB plugged in
# (debug build, charging held off by the firmware). Bench only: the shunt is stored off the board.
JP1 = sch.add("Connector_Generic:Conn_01x02", "JP1", "BENCH ONLY", (299.72, 78.74),
              footprint="Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical",
              fields=part("C124375", "B-2100S02P-A110", "Ckmtw (Shenzhen Cankemeng)", "extended", ST_WEB2,
                          Note="2-pin 2.54 mm male header, bottom side; a standard 2.54 mm shunt (bought) bridges it "
                          "for bench runs with USB in. Never fitted for cooking"))
c(JP1, "1", "USB_GATE")
c(JP1, "2", "GND")

U2 = sch.add("Battery_Management:BQ24075RGT", "U2", "BQ24075RGTR", (200.66, 147.32),
             footprint="e1_head:VQFN-16_3x3_BQ24075_Vias",
             fields=part("C15464", "BQ24075RGTR", "Texas Instruments", "extended",
                         "unverified: number seen on lcsc.com in the earlier P03 web research; stock not checked"))
c(U2, "13", "VBUS")          # IN
c(U2, "10", "VSYS")          # OUT (10 and 11 stacked)
c(U2, "2", "BAT_P")          # BAT (2 and 3 stacked)
c(U2, "8", "GND")            # VSS (and the exposed pad 17)
c(U2, "1", "TS_NTC")
c(U2, "4", "CHG_CE")         # CE, active low
c(U2, "5", "ILIM_HI")        # EN2
c(U2, "6", "CHG_EN1")        # EN1
c(U2, "7", "PGOOD_N")
c(U2, "9", "CHG_N")
c(U2, "12", "ILIM_R")
c(U2, "14", "TMR_R")
c(U2, "15", "GND")           # SYSOFF: no ship mode in P1 (internal pull-up, so tied low)
c(U2, "16", "ISET_R")
C("1uF/50V", (160.02, 129.54), "VBUS", "GND", ref="C6")
C("10uF", (170.18, 129.54), "VSYS", "GND", ref="C7")
C("10uF", (233.68, 124.46), "BAT_P", "GND", ref="C8")
TH1 = sch.add("Device:Thermistor_NTC", "TH1", "10k B3950", (162.56, 172.72), footprint=FP_R,
              fields=part("C47118797", "CMFA103F3950HANT", "FH (Guangdong Fenghua Advanced Tech)", "extended", ST_WEB2,
                          Note="0603 NTC 10 kOhm 1 %, B25/50 = 3950 K, -40 to 125 C; faces the pack through a 1.5 mm "
                          "gap pad; second choice TDK NTCG163JF103FT1 class (0603, 10 k, 1 %, B 3380-3435: window "
                          "0.5-51 C, then the firmware's 5-43 C window governs)"))
c(TH1, "1", "TS_NTC")
c(TH1, "2", "GND")
# rev B2: one fixed ISET resistor (0.89 A). The half-rate charge (cell above 36-38 C, or a computer's port) now
# comes from the input limit: USB500 (ILIM_HI low, the default) leaves about 0.4 A for the cell. The switched
# second ISET resistor (R13, Q9, R14, port P1_4) is gone: it could not be placed next to the charger's pins.
R("1k", (238.76, 160.02), "ISET_R", "GND", ref="R12", note="ISET: 890 A.ohm / 1.0 kohm = 0.89 A fast charge (est.)")
R("1.2k", (238.76, 180.34), "ILIM_R", "GND", ref="R15")
R("68k", (248.92, 195.58), "TMR_R", "GND", ref="R16", note="safety timer: fast charge 9.1 h, precharge 54 min (est.)")
R("100k", (175.26, 190.5), "CHG_CE", "GND", ref="R17")
R("100k", (185.42, 190.5), "ILIM_HI", "GND", ref="R18")
R("100k", (195.58, 190.5), "+3V3", "CHG_EN1", ref="R19")
NFET((210.82, 200.66), "CHG_EN1", "ILIM_HI", "GND", "Q10")
R("100k", (226.06, 190.5), "+3V3", "PGOOD_N", ref="R20")
R("100k", (226.06, 210.82), "+3V3", "CHG_N", ref="R21")

# =========================================================== C. 3.3 V buck-boost
sch.text("C. 3.3 V supply: TPS63001 buck-boost (1.8-5.5 V in), fixed 3.3 V", (320.04, 22.86), size=2.0)
U3 = sch.add("Regulator_Switching:TPS63001", "U3", "TPS63001DRCR", (355.6, 63.5),
             footprint="e1_head:Texas_DRC0010J_Vias0.3",
             fields=part("C28060", "TPS63001DRCR", "Texas Instruments", "extended", ST_WEB))
c(U3, "5", "VSYS")           # VIN
c(U3, "6", "VSYS")           # EN: always on
c(U3, "7", "VSYS")           # PS/SYNC high: power save at light load
c(U3, "8", "BB_VINA")
c(U3, "4", "BB_L1")
c(U3, "2", "BB_L2")
c(U3, "1", "+3V3")
c(U3, "10", "BB_FB")
c(U3, "3", "GND")
c(U3, "9", "GND")
L1 = sch.add("Device:L", "L1", "2.2uH", (355.6, 33.02), footprint="Inductor_SMD:L_Sunlord_SWPA4030S", rot=90,
             fields=part("C279948", "SWPA4030S2R2NT", "Sunlord", "extended", ST_WEB2,
                         Note="2.2 uH shielded 4 x 4 x 3 mm, 2.95 A rated, about 30 mOhm (listing); second choice "
                         "SWPA4030S2R2MT (C36409)"))
c(L1, "1", "BB_L1")
c(L1, "2", "BB_L2")
C("10uF", (325.12, 88.9), "VSYS", "GND", ref="C9")
R("10", (335.28, 88.9), "VSYS", "BB_VINA", ref="R22", flag2=True)
C("100nF", (345.44, 88.9), "BB_VINA", "GND", ref="C10")
C("22uF", (391.16, 88.9), "+3V3", "GND", ref="C11")
C("22uF", (401.32, 88.9), "+3V3", "GND", ref="C12")
R("0", (378.46, 88.9), "BB_FB", "+3V3", ref="R23", note="TPS63001: 0 ohm. If a TPS63000 (C24966) is fitted instead: 1 MOhm here and 180 k in R24 (3.28 V)")
R("180k", (368.3, 88.9), "BB_FB", "GND", ref="R24", dnp=True, note="Not fitted with the TPS63001 (second-source option only)")

# =========================================================== D. ESP32-C3 module and buttons
sch.text("D. ESP32-C3-WROOM-02-N4 (underside), buttons, probe dividers", (25.4, 233.68), size=2.0)
U1 = sch.add("RF_Module:ESP32-C3-WROOM-02", "U1", "ESP32-C3-WROOM-02-N4", (76.2, 294.64),
             footprint="e1_head:ESP32-C3-WROOM-02_Vias0.3",
             fields=part("C2934560", "ESP32-C3-WROOM-02-N4", "Espressif Systems", "extended", ST_WEB2,
                         Note="-40 to 85 C; the -H4 variant (105 C, same pads) is the choice if the gas study puts the head above 70 C"))
c(U1, "1", "+3V3")
c(U1, "9", "GND")            # and the exposed pad 19 (stacked)
c(U1, "2", "ESP_EN")
c(U1, "18", "NTC_EXH")       # IO0
c(U1, "17", "NTC_CELL")      # IO1
c(U1, "16", "SCL")           # IO2 (strapping: pulled up)
c(U1, "15", "BATSENSE")      # IO3
c(U1, "3", "BTN_IN")         # IO4
c(U1, "4", "PGOOD_N")        # IO5
c(U1, "5", "CHG_CE")         # IO6
c(U1, "6", "TACH_IN")        # IO7
c(U1, "7", "SDA")            # IO8 (strapping: pulled up)
c(U1, "8", "BOOT_N")         # IO9 (strapping: BOOT button)
c(U1, "10", "FAN_EN_MCU")    # IO10
c(U1, "13", "USB_DN")        # IO18
c(U1, "14", "USB_DP")        # IO19
c(U1, "11", "CART_IN")       # IO20 / U0RXD
c(U1, "12", "PWM_OUT")       # IO21 / U0TXD (boot messages toggle it: harmless on PWM)
C("10uF", (25.4, 340.36), "+3V3", "GND", ref="C13")
C("100nF", (35.56, 340.36), "+3V3", "GND", ref="C14")
R("10k", (121.92, 251.46), "+3V3", "ESP_EN", ref="R25")
C("1uF", (132.08, 251.46), "ESP_EN", "GND", ref="C15")
SW3 = sch.add("Switch:SW_Push", "SW3", "RESET", (147.32, 254.0), footprint="panhalo_p1:SW_Push_1P1T_XKB_TS-1187A",
              fields=part("C318884", "TS-1187A-B-A-B", "XKB Connection", "basic", ST_REC))
c(SW3, "1", "ESP_EN")
c(SW3, "2", "GND")
R("10k", (121.92, 279.4), "+3V3", "BOOT_N", ref="R26")
SW2 = sch.add("Switch:SW_Push", "SW2", "BOOT", (147.32, 281.94), footprint="panhalo_p1:SW_Push_1P1T_XKB_TS-1187A",
              fields=part("C318884", "TS-1187A-B-A-B", "XKB Connection", "basic", ST_REC))
c(SW2, "1", "BOOT_N")
c(SW2, "2", "GND")
R("10k", (121.92, 307.34), "+3V3", "BTN_SW", ref="R27")
C("100nF", (132.08, 307.34), "BTN_SW", "GND", ref="C16")
R("1k", (142.24, 307.34), "BTN_SW", "BTN_IN", ref="R28")
SW1 = sch.add("Switch:SW_Push", "SW1", "USER BUTTON", (160.02, 309.88), footprint="panhalo_p1:SW_Push_1P1T_XKB_TS-1187A",
              fields=part("C318884", "TS-1187A-B-A-B", "XKB Connection", "basic", ST_REC))
c(SW1, "1", "BTN_SW")
c(SW1, "2", "GND")
# probe dividers (ADC1 channels)
R("47k", (121.92, 335.28), "+3V3", "NTC_EXH", ref="R29")
C("100nF", (132.08, 335.28), "NTC_EXH", "GND", ref="C17")
R("100k", (142.24, 335.28), "+3V3", "NTC_CELL", ref="R30")
C("100nF", (152.4, 335.28), "NTC_CELL", "GND", ref="C18")
J3 = sch.add("Connector_Generic:Conn_01x02", "J3", "CELL PROBE XH2", (170.18, 337.82),
             footprint="Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical",
             fields=part("C158012", "B2B-XH-A(LF)(SN)", "JST", "extended", ST_REC))
c(J3, "1", "NTC_CELL")
c(J3, "2", "GND")
# I2C pull-ups, controller side (also hold the strapping pins GPIO2 and GPIO8 high at reset)
R("4.7k", (25.4, 370.84), "+3V3", "SDA", ref="R31")
R("4.7k", (35.56, 370.84), "+3V3", "SCL", ref="R32")

# =========================================================== E. FAN_EN, cable header, +3V3_SW, I2C isolator
sch.text("E. FAN_EN net with four hardware vetoes; 12-way cable J2 to the power board; switched +3V3_SW; I2C isolator", (198.12, 233.68), size=2.0)
R("1k", (205.74, 256.54), "FAN_EN_MCU", "FAN_EN", ref="R33")
R("100k", (215.9, 256.54), "FAN_EN", "GND", ref="R34")
# cartridge veto
R("100k", (231.14, 256.54), "+3V3", "CART", ref="R35")
C("10nF", (241.3, 256.54), "CART", "GND", ref="C19")
R("1k", (251.46, 256.54), "CART", "CART_IN", ref="R36")
NFET((266.7, 266.7), "FAN_EN", "CART", "GND", "Q3")
# +3V3_SW off veto (Q7 senses the rail, Q6 holds FAN_EN low while it is down)
R("100k", (281.94, 256.54), "+3V3", "SW3V3_DOWN", ref="R37")
NFET((297.18, 266.7), "SW3V3_DOWN", "+3V3_SW", "GND", "Q7")
NFET((312.42, 266.7), "FAN_EN", "SW3V3_DOWN", "GND", "Q6")
# fan PWM and tach
R("470", (205.74, 289.56), "PWM_OUT", "FAN_PWM", ref="R38")
R("1k", (215.9, 289.56), "FAN_TACH", "TACH_IN", ref="R39")
C("1nF", (226.06, 289.56), "TACH_IN", "GND", ref="C20")
# switched +3V3_SW
Q4 = sch.add("Transistor_FET:AO3401A", "Q4", "AO3401A", (251.46, 302.26), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=part("C15127", "AO3401A", "Alpha & Omega Semiconductor", "basic", ST_REC))
c(Q4, "2", "+3V3")           # source
c(Q4, "3", "+3V3_SW")        # drain
c(Q4, "1", "Q4_GATE")
R("100k", (238.76, 289.56), "+3V3", "Q4_GATE", ref="R40")
C("47nF", (269.24, 289.56), "Q4_GATE", "+3V3_SW", ref="C21")
R("10k", (279.4, 289.56), "Q4_GATE", "Q4_DRV", ref="R41")
NFET((294.64, 302.26), "Q4_DRV", "V3SW_EN", "GND", "Q11")
R("100k", (307.34, 289.56), "V3SW_EN", "GND", ref="R42")
C("1uF", (317.5, 289.56), "+3V3_SW", "GND", ref="C22")
R("100k", (327.66, 289.56), "+3V3_SW", "GND", ref="R43")
# I2C isolator: drains on the controller side, sources on the cable side, gates on +3V3_SW
for ref, a, b in (("Q12", "SDA", "SDA_C"), ("Q13", "SCL", "SCL_C")):
    NFET((228.6 if ref == "Q12" else 248.92, 337.82), a, "+3V3_SW", b, ref, value="2N7002", lib="Transistor_FET:2N7002",
         lc="C8545", mpn="2N7002", maker="Changjiang Electronics", status=ST_REC, tier="basic")
R("4.7k", (264.16, 325.12), "+3V3_SW", "SDA_C", ref="R44")
R("4.7k", (274.32, 325.12), "+3V3_SW", "SCL_C", ref="R45")
# 12-way cable header (pin order of the architecture's cable table 5.3)
J2 = sch.add("Connector_Generic:Conn_01x12", "J2", "CABLE XH12", (304.8, 350.52),
             footprint="Connector_JST:JST_XH_B12B-XH-A_1x12_P2.50mm_Vertical",
             fields=part("C158027", "B12B-XH-A(LF)(SN)", "JST", "extended", ST_WEB2,
                         Note="12-pin JST XH vertical through-hole header, 2.5 mm; mates XHP-12 (BP-35)"))
for pin, net in ((1, "VBAT_SW"), (2, "VBAT_SW"), (3, "GND"), (4, "GND"), (5, "FAN_EN"), (6, "FAN_PWM"),
                 (7, "FAN_TACH"), (8, "NTC_EXH"), (9, "CART"), (10, "SDA_C"), (11, "SCL_C"), (12, "+3V3_SW")):
    c(J2, str(pin), net)

# =========================================================== F. LED driver and light ring
sch.text("F. AW9523B LED driver (0x58) and the light ring: 18 LEDs, three segments F (front), R (right), L (left)", (360.68, 233.68), size=2.0)
U4 = sch.add("Interface_Expansion:AW9523B", "U4", "AW9523BTQR", (393.7, 289.56),
             footprint="Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm",
             fields=part("C148077", "AW9523BTQR", "AWINIC (Shanghai Awinic Tech)", "extended", ST_WEB))
c(U4, "21", "+3V3")
c(U4, "9", "GND")
# U4 pin 25 (exposed pad) is stacked on pin 9
c(U4, "18", "GND")           # AD0
c(U4, "24", "GND")           # AD1: address 0x58
c(U4, "19", "SCL")
c(U4, "20", "SDA")
c(U4, "23", "AW_RST_N")
sch.no_connect(U4, "22")     # INTN not used (no GPIO left)
PORTS = {"5": "LED_W_F", "6": "LED_W_R", "7": "LED_W_L", "8": "LED_A_F", "10": "LED_A_R", "11": "LED_A_L",
         "12": "CHG_N", "1": "LED_R_F", "2": "LED_R_R", "3": "LED_R_L", "4": "V3SW_EN",
         "15": "ILIM_HI"}
for pin, net in PORTS.items():
    c(U4, pin, net)
for pin in ("13", "14", "16", "17"):    # P0_7, P1_4, P1_6, P1_7 spare
    sch.no_connect(U4, pin)
R("10k", (434.34, 254.0), "+3V3", "AW_RST_N", ref="R46")
C("1uF", (444.5, 254.0), "+3V3", "GND", ref="C23")
C("100nF", (454.66, 254.0), "+3V3", "GND", ref="C24")

# LEDs: ring order counter-clockwise from the right segment's clockwise end (DESIGN.md 3.8)
SEGS = [("R", 30.0), ("L", 150.0), ("F", 270.0)]
OFFS = [(-49, "W"), (-41, "A"), (-17, "W"), (17, "W"), (41, "R"), (49, "W")]
LEDPART = {"W": ("C2290", "KT-0603W", "Hubei KENTO Elec", "white", "33"),
           "A": ("C72038", "19-217/Y5C-AM1N2B/3T", "Everlight Elec", "amber 591 nm", "68"),
           "R": ("C2286", "KT-0603R", "Hubei KENTO Elec", "red", "68")}
LED_TABLE = []
n = 0
x0, y0 = 360.68, 345.44
for si, (seg, centre) in enumerate(SEGS):
    for oi, (off, col) in enumerate(OFFS):
        n += 1
        ang = (centre + off) % 360
        lc, mpn, maker, desc, rb = LEDPART[col]
        x = x0 + (n - 1) % 9 * 22.86
        y = y0 + (n - 1) // 9 * 40.64
        d = sch.add("Device:LED", f"D{n}", desc.split()[0].upper() if col != "A" else "AMBER", (x, y + 12.7),
                    footprint="LED_SMD:LED_0603_1608Metric", rot=90,
                    fields=part(lc, mpn, maker, "basic", ST_REC, Ring_angle_deg=f"{ang:g}", Segment=seg))
        c(d, "2", "+3V3")                               # anode up
        c(d, "1", f"LEDK_{seg}{oi + 1}")                # cathode to its ballast resistor
        R(rb, (x, y + 27.94), f"LEDK_{seg}{oi + 1}", f"LED_{col}_{seg}", ref=f"R{100 + n}")
        LED_TABLE.append((f"D{n}", seg, col, ang, f"R{100 + n}"))

# =========================================================== G. test points, mounting holes, power flags
sch.text("G. Test pads (top side, not placed parts) and M3 mounting holes", (25.4, 398.78), size=2.0)
# rev B2: 11 pads (every rail and the charger's signals). The I2C, USB, reset, cell-voltage and enable pads of
# rev B are gone: each was a long extra branch on a board that the router could not finish; those signals are
# probed at the cable header's pins (SDA_C, SCL_C, +3V3_SW), at the RESET and BOOT switch pads, or read by the
# firmware (DESIGN.md 3.10).
TPS = [("GND", "TP1"), ("GND", "TP2"), ("BAT_P", "TP3"), ("VSYS", "TP4"), ("+3V3", "TP5"), ("VBUS", "TP6"),
       ("CHG_CE", "TP11"), ("PGOOD_N", "TP12"), ("CHG_N", "TP13"), ("TS_NTC", "TP14"), ("GND", "TP20")]
# The cable, battery and probe headers are through-hole: their pins show on the top side, labelled on the
# silkscreen, and serve as the test points for VBAT_SW, +3V3_SW, FAN_EN, FAN_PWM, FAN_TACH, NTC_EXH, CART,
# the I2C cable side, BAT_RAW_P/N and NTC_CELL.
for i, (net, ref) in enumerate(TPS):
    fp = "TestPoint:TestPoint_Pad_D1.0mm" if net.startswith("USB_") else "TestPoint:TestPoint_Pad_D1.5mm"
    TP(net, (30.48 + (i % 11) * 22.86, 411.48 + (i // 11) * 15.24), ref, fp=fp)
for i in range(4):
    sch.add("Mechanical:MountingHole", f"H{i + 1}", "M3", (304.8 + i * 15.24, 414.02),
            footprint="MountingHole:MountingHole_3.2mm_M3", in_bom=False)

sch.text("Q1 symbol: e1_head:CSD25402Q3A_PadDrain (source pins 1-3, drain on the pad); KiCad's own CSD25402Q3A "
         "symbol swaps D and S. Confirm on TI's datasheet before ordering.", (25.4, 223.52))

left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
sch.save(OUT)
print("wrote", OUT)
with open(os.path.join(HERE, "reports", "led_table.csv"), "w") as f:
    f.write("ref,segment,colour,ring_angle_deg,ballast\n")
    for row in LED_TABLE:
        f.write(",".join(str(x) for x in row) + "\n")
nets = sorted(sch.nets.items())
print(f"{len(sch.symbols)} symbols, {len(nets)} nets")
with open(os.path.join(HERE, "reports", "schematic_nets.txt"), "w") as f:
    for name, nodes in nets:
        f.write(f"{name:14s} {' '.join(r + '.' + p for r, p in nodes)}\n")
