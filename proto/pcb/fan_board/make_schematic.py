"""Fan board M-E02 (PanHalo P1, revision 1 of this design): write P1_M-E02_fan-board.kicad_sch.

Run inside the KiCad chroot:   kpython make_schematic.py
Design note: DESIGN.md (every value is explained there; numbers from calcs.py -> reports/calcs.txt).
Every LCSC number is UNVERIFIED until it is opened on jlcpcb.com/parts on the day of the order (gate G4). The status
field says where each number came from.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

NAME = "P1_M-E02_fan-board"
WEB = "unverified: number seen in a web search result (28 Nov 2026 or the research reports); stock and price not checked"
R8S = "unverified: number from research R8 / R10 (web snapshot); stock and price not checked"
R1S = "unverified: number from the first revision's notes (seen on the web there)"
REC = "unverified: number recalled; check the part behind it on jlcpcb.com/parts (search the MPN if it differs)"
LOW = "unverified, LOW confidence: search the MPN on jlcpcb.com/parts and correct this field"
RT = "-55..155 C (thick film)"
CT = "-55..125 C (X7R)"


def F(lcsc, mpn, maker, tier, status, temp, **kw):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status, "Temp_Rating": temp}
    f.update({k: str(v) for k, v in kw.items()})
    return f


R0603 = "Resistor_SMD:R_0603_1608Metric"
C0603 = "Capacitor_SMD:C_0603_1608Metric"
C0805 = "Capacitor_SMD:C_0805_2012Metric"
C1206 = "Capacitor_SMD:C_1206_3216Metric"
SOT23 = "Package_TO_SOT_SMD:SOT-23"
RES = {  # value: (LCSC, MPN, status) UNI-ROYAL 0603 thick film, 1 %
    "1k": ("C21190", "0603WAF1001T5E", REC), "3.3k": ("C22978", "0603WAF3301T5E", REC),
    "4.7k": ("C23162", "0603WAF4701T5E", REC), "10k": ("C25804", "0603WAF1002T5E", REC),
    "22k": ("C31850", "0603WAF2202T5E", REC), "30.9k": ("C22949", "0603WAF3092T5E", LOW),
    "33k": ("C4216", "0603WAF3302T5E", LOW), "90.9k": ("C23061", "0603WAF9092T5E", LOW),
    "100k": ("C25803", "0603WAF1003T5E", REC), "200k": ("C25811", "0603WAF2003T5E", REC),
    "301k": ("C23020", "0603WAF3013T5E", LOW), "1.00k": ("C21190", "0603WAF1001T5E", REC),
}
R0402 = "Resistor_SMD:R_0402_1005Metric"
C0402 = "Capacitor_SMD:C_0402_1005Metric"
RES4 = {  # value: (LCSC, MPN, status) UNI-ROYAL 0402 thick film, 1 %
    "1k": ("C11702", "0402WGF1001TCE", REC), "3.3k": ("C25890", "0402WGF3301TCE", LOW), "4.7k": ("C25900", "0402WGF4701TCE", REC),
    "10k": ("C25744", "0402WGF1002TCE", REC), "22k": ("C25768", "0402WGF2202TCE", REC), "33k": ("C25779", "0402WGF3302TCE", LOW),
    "100k": ("C25741", "0402WGF1003TCE", REC), "200k": ("C25764", "0402WGF2003TCE", LOW), "30.9k": ("C25771", "0402WGF3092TCE", LOW),
    "301k": ("C25772", "0402WGF3013TCE", LOW), "1.00k": ("C11702", "0402WGF1001TCE", REC), "90.9k": ("C25785", "0402WGF9092TCE", LOW),
}
CAP4 = {"100nF": ("C1525", "CL05B104KO5NNNC", "Samsung Electro-Mechanics", REC, C0402, "basic", CT, "16V"),
        "10nF": ("C15195", "CL05B103KB5NNNC", "Samsung Electro-Mechanics", REC, C0402, "basic", CT, "50V"),
        "22nF": ("C1532", "CL05B223KO5NNNC", "Samsung Electro-Mechanics", LOW, C0402, "basic", CT, "16V")}
SMALL = set()   # refs drawn in 0402 (3.3 V parts and dividers): filled below
CAP = {  # value: (LCSC, MPN, maker, status, footprint, tier, temp)
    "100nF": ("C14663", "CC0603KRX7R9BB104", "YAGEO", REC, C0603, "basic", CT),
    "10nF": ("C57112", "CL10B103KB8NNNC", "Samsung Electro-Mechanics", REC, C0603, "basic", CT),
    "22nF": ("C21122", "CL10B223KB8NNNC", "Samsung Electro-Mechanics", REC, C0603, "basic", CT),
    "47nF": ("C1622", "CL10B473KB8NNNC", "Samsung Electro-Mechanics", REC, C0603, "basic", CT),
    "100pF": ("C14858", "CL10C101JB8NNNC", "Samsung Electro-Mechanics", REC, C0603, "basic", "-55..125 C (C0G)"),
    "1uF": ("C28323", "CL21B105KBFNNNE", "Samsung Electro-Mechanics", REC, C0805, "basic", CT),
    "2.2uF": ("C100082", "CL10B225KP8NNNC", "Samsung Electro-Mechanics", R1S, C0603, "extended", CT),
    "10uF": ("C14860", "CL31B106KAHNNNE", "Samsung Electro-Mechanics", R1S, C1206, "extended", CT),
}
VOLT = {"100nF": "50V", "10nF": "50V", "22nF": "50V", "47nF": "50V", "100pF": "50V", "1uF": "50V", "2.2uF": "10V", "10uF": "25V"}

# 0402 for parts on 3.3 V or with under 10 V across them and negligible power (space; DESIGN.md 11)
SMALL4 = {"R1", "R2", "R3", "R4", "R5", "R6", "R8", "R9", "R10", "R11", "R14", "R15", "R16", "R17", "R18", "R19", "R20",
          "R21", "R22", "R23", "R24", "R25", "R26", "R27", "R28", "R29", "R30", "R31",
          "C26", "C27", "C28", "C29", "C30", "C31", "C32", "C33", "C34", "C14",
          "C3", "C6"}   # C3 (VIN, 4.2 V max) and C6 (soft start, about 1 V): 0402 to fit above U2 (run 3)
libs = SymbolLibs({"fb": os.path.join(HERE, "lib", "fb.kicad_sym")})
sch = Schematic(NAME, "PanHalo P1 fan board M-E02", rev="1", date="2026-11-28", company="PanHalo", paper="A1", libs=libs,
                comments=["Fan board on the motor's hat: 9.0 V step-up (TPS61088-Q1), eFuse (TPS259621), INA219, MCF8316A motor driver,",
                          "push-in terminals (motor, thermostat, supply), PicoBlade sockets (head, drum, exhaust), 2 x ADS1115, Hall interlock",
                          "Design note: DESIGN.md. Every LCSC number UNCONFIRMED until opened on jlcpcb.com/parts (gate G4)",
                          "4 layers 1.0 mm TG170 ENIG, JLC Standard assembly both sides; every part rated 105 C or more"])
c = sch.connect
nc = sch.no_connect


def cc(sym, pins, net, flag=False):
    first = True
    for p in pins:
        if p in sym.used:
            continue
        c(sym, p, net, flag=flag and first)
        first = False


def R(ref, val, at, n1, n2, rot=0, fields=None, fp=None, flags=()):
    if fields is None and ref in SMALL4:
        lc, mpn, st = RES4[val]
        fields = F(lc, mpn, "UNI-ROYAL", "basic", st, RT)
        fp = fp or R0402
    if fields is None:
        lc, mpn, st = RES[val]
        fields = F(lc, mpn, "UNI-ROYAL", "basic", st, RT)
    s = sch.add("Device:R", ref, val, at, footprint=fp or R0603, rot=rot, fields=fields)
    c(s, "1", n1, flag="1" in flags)
    c(s, "2", n2, flag="2" in flags)
    return s


# run 3 (U1's periphery re-placed after TI's layout example, DS figure 10-1): small capacitors at the pins in 0402.
# LCSC numbers below were seen on lcsc.com / jlcpcb.com in a web search on 28 Nov 2026 (still UNCONFIRMED until opened).
WEBS = "unverified: number seen in a web search 28 Nov 2026 (lcsc.com/jlcpcb.com listing); check stock and part on the day"
OVR = {  # ref: (LCSC, MPN, maker, status, footprint, tier, temp, voltage)
    "C15": ("C307331", "CL05B104KB54PNC", "Samsung Electro-Mechanics", WEBS, C0402, "extended", CT, "50V"),
    "C22": ("C307339", "CL05B473KB5VPNC", "Samsung Electro-Mechanics", WEBS, C0402, "extended", CT, "50V"),
    # run 5: the step-up's compensation on the underside below its left-hand pins, in 0402
    "C7": ("C1532", "CL05B223KO5NNNC", "Samsung Electro-Mechanics", LOW, C0402, "basic", CT, "16V"),
    "C8": ("C1546", "CL05C101JB5NNNC", "Samsung Electro-Mechanics", LOW, C0402, "basic", "-55..125 C (C0G)", "50V"),
    "C19": ("C88945", "GRM155R70J105KA12D", "Murata", WEBS, C0402, "extended", CT, "6.3V"),
    "C24": ("C88945", "GRM155R70J105KA12D", "Murata", WEBS, C0402, "extended", CT, "6.3V"),
}


def C(ref, val, at, n1, n2, rot=0, flags=()):
    if ref in OVR:
        lc, mpn, mk, st, fp, tier, t, v = OVR[ref]
    elif ref in SMALL4 and val in CAP4:
        lc, mpn, mk, st, fp, tier, t, v = CAP4[val]
    else:
        lc, mpn, mk, st, fp, tier, t = CAP[val]
        v = VOLT[val]
    s = sch.add("Device:C", ref, val, at, footprint=fp, rot=rot, fields=F(lc, mpn, mk, tier, st, t, Voltage=v))
    c(s, "1", n1, flag="1" in flags)
    c(s, "2", n2, flag="2" in flags)
    return s


def NFET(ref, at, d, g, s_, note=""):
    q = sch.add("Transistor_FET:2N7002", ref, "2N7002", at, footprint=SOT23,
                fields=F("C8545", "2N7002", "Changjiang (CJ)", "basic", REC, "TJ -55..150 C", Note=note))
    c(q, "1", g)
    c(q, "2", s_)
    c(q, "3", d)
    return q


def TP(ref, net, at):
    s = sch.add("Connector:TestPoint", ref, net, at, footprint="TestPoint:TestPoint_Pad_D1.5mm", in_bom=False,
                fields={"JLC_Assemble": "no (bare copper pad)"})
    c(s, "1", net)


# ======================================================================= A. step-up 9.0 V
X, Y = 25.4, 30.48
sch.text("A. STEP-UP TO 9.0 V: TPS61088-Q1 (U2), forced PWM, about 500 kHz, 3.3 uH, peak limit 4.4 A typ (R2), soft start 5.3 ms", (X, Y - 7.62), size=1.8)
U2 = sch.add("fb:TPS61088RHL", "U2", "TPS61088QRHLRQ1", (X + 50.8, Y + 30.48),
             fields=F("C1850341", "TPS61088QRHLRQ1", "Texas Instruments", "extended", R1S,
                      "AEC-Q100 grade 1: TA -40..125 C, TJ to 150 C",
                      Second_Choice="TPS61088RHLR (C87357): same pins and land, TJ 125 C; then R2 MUST be 196 k (see R2)"))
c(U2, "9", "VBAT_SW", flag=True)
c(U2, "2", "STEPUP_EN")
c(U2, "3", "STEPUP_FSW")
cc(U2, ("4", "5", "6", "7"), "SW_STEPUP")
c(U2, "8", "STEPUP_BOOT")
c(U2, "10", "STEPUP_SS")
nc(U2, "11"); nc(U2, "12")
c(U2, "13", "GND")
cc(U2, ("14", "15", "16"), "+9V")
c(U2, "17", "STEPUP_FB")
c(U2, "18", "STEPUP_COMP")
c(U2, "19", "STEPUP_ILIM")
c(U2, "20", "GND")
c(U2, "21", "GND")
c(U2, "1", "STEPUP_VCC")
L1 = sch.add("Device:L", "L1", "3.3uH", (X, Y + 63.5), footprint="Inductor_SMD:L_Sunlord_MWSA0603S",
             fields=F("C408446", "MWSA0603S-3R3MT", "Sunlord", "extended", R1S, "-55..125 C incl. self-heating; Isat 9.5 A, DCR 22 mOhm max"))
c(L1, "1", "VBAT_SW")
c(L1, "2", "SW_STEPUP")
C("C1", "10uF", (X + 10.16, Y + 63.5), "VBAT_SW", "GND")
C("C2", "10uF", (X + 20.32, Y + 63.5), "VBAT_SW", "GND")
C("C3", "100nF", (X + 30.48, Y + 63.5), "VBAT_SW", "GND")
C("C4", "2.2uF", (X + 40.64, Y + 63.5), "STEPUP_VCC", "GND")
C("C5", "100nF", (X + 50.8, Y + 63.5), "STEPUP_BOOT", "SW_STEPUP")
C("C6", "22nF", (X + 60.96, Y + 63.5), "STEPUP_SS", "GND")
R("R1", "301k", (X + 71.12, Y + 63.5), "STEPUP_FSW", "SW_STEPUP")
R("R2", "90.9k", (X + 81.28, Y + 63.5), "STEPUP_ILIM", "GND", fp=R0402,
  fields=F("C25785", "0402WGF9092TCE", "UNI-ROYAL", "basic", LOW, RT,
           Note="FOR TPS61088-Q1 ONLY (549k/R - 1.6 A). If U2 is the commercial TPS61088RHLR: 196 k (0402WGF1963TCE)"))
R("R3", "200k", (X + 91.44, Y + 63.5), "+9V", "STEPUP_FB")
R("R4", "30.9k", (X + 101.6, Y + 63.5), "STEPUP_FB", "GND")
R("R5", "10k", (X + 111.76, Y + 63.5), "STEPUP_COMP", "STEPUP_COMP_RC")
C("C7", "22nF", (X + 121.92, Y + 63.5), "STEPUP_COMP_RC", "GND")
C("C8", "100pF", (X + 132.08, Y + 63.5), "STEPUP_COMP", "GND")
R("R6", "100k", (X + 142.24, Y + 63.5), "VBAT_SW", "STEPUP_EN")
C("C9", "10uF", (X + 10.16, Y + 81.28), "+9V", "GND")
C("C10", "10uF", (X + 20.32, Y + 81.28), "+9V", "GND")
C("C11", "10uF", (X + 30.48, Y + 81.28), "+9V", "GND")
C("C12", "100nF", (X + 40.64, Y + 81.28), "+9V", "GND")
sch.text("VOUT = 1.204 V x (1 + 200k/30.9k) = 9.00 V. MODE to GND = forced PWM. R1 FSW to SW about 500 kHz. R5/C7/C8 type II loop.", (X, Y + 93.98))
sch.text("R2 sets the peak switch current: Q1 grade 549k/R - 1.6 A = 4.44 A typ (min 2.94 A). COMMERCIAL GRADE NEEDS 196 k.", (X, Y + 97.79))
sch.text("EN pulled to VBAT_SW: the head board switches this supply (FAN_EN and its three hardware vetoes are on the head board).", (X, Y + 101.6))

# ======================================================================= J2 supply terminal
J2 = sch.add("Connector_Generic:Conn_01x02", "J2", "SUPPLY IN (+ / -)", (X + 7.62, Y + 25.4), footprint="fb:WAGO_2060-452_998-404",
             fields=F("C2765055", "2060-452/998-404", "WAGO", "extended", R8S, "-60..105 C [R8]",
                      Note="two 22 AWG silicone wires from E1-J3, 140 mm: RED pole 1 (+), BLACK pole 2 (-)"))
c(J2, "1", "VBAT_SW")
c(J2, "2", "GND")

# ======================================================================= B. eFuse, Hall veto, C. shunt and INA219
X2, Y2 = 228.6, 30.48
sch.text("B. eFUSE TPS259621 (U3): limit 0.91 A (+-10 %), auto-retry, OVCSEL OPEN (13.7 V clamp: NEVER ground it), EN held low by the Hall veto", (X2, Y2 - 7.62), size=1.8)
U3 = sch.add("fb:TPS259621DDA", "U3", "TPS259621DDAR", (X2 + 25.4, Y2 + 25.4),
             fields=F("C2155774", "TPS259621DDAR", "Texas Instruments", "extended", R8S, "TJ -40..125 C",
                      Second_Choice="TPS259620DDAR (C2155773): latch-off instead of retry"))
c(U3, "4", "+9V")
c(U3, "5", "9V_FUSED")
c(U3, "1", "GND")
c(U3, "9", "GND")
c(U3, "3", "EFUSE_EN")
c(U3, "7", "EFUSE_ILM")
c(U3, "6", "EFUSE_FLT")
nc(U3, "2")
nc(U3, "8")
R("R7", "1.00k", (X2, Y2 + 50.8), "EFUSE_ILM", "GND")
R("R8", "100k", (X2 + 10.16, Y2 + 50.8), "+9V", "EFUSE_EN")
R("R9", "22k", (X2 + 20.32, Y2 + 50.8), "EFUSE_EN", "GND")
R("R10", "100k", (X2 + 30.48, Y2 + 50.8), "+3V3_SW", "EFUSE_FLT")
C("C13", "100nF", (X2 + 40.64, Y2 + 50.8), "9V_FUSED", "GND")
NFET("Q3", (X2 + 55.88, Y2 + 50.8), "EFUSE_EN", "HALL", "GND", note="Hall veto: HALL high (no cartridge / Hall board unplugged) -> eFuse off")
R("R11", "10k", (X2 + 66.04, Y2 + 50.8), "+3V3_SW", "HALL")
sch.text("dVdT open (fastest ramp). OVCSEL open = 13.7 V clamp (GND would clamp at 3.8 V and kill the 9 V rail).", (X2, Y2 + 66.04))
sch.text("R8/R9: on above about 6.6 V. Q3: HALL high -> EN low. R11: HALL pulled high when the drum cable is out.", (X2, Y2 + 69.85))
sch.text("C. FAN SUPPLY MONITOR: shunt R12 20 mOhm, INA219 (U4) at 0x40, Kelvin points NT1/NT2", (X2, Y2 + 81.28), size=1.8)
R("R12", "20mR", (X2, Y2 + 96.52), "9V_FUSED", "TSTAT_OUT", fp="Resistor_SMD:R_1206_3216Metric",
  fields=F("C163047", "RLS12FTCR020", "TA-I Tech", "extended", R1S, "-55..155 C; 1 %, 1/2 W"))
for ref, a, b, at in (("NT1", "9V_FUSED", "SHUNT_P", (X2 + 12.7, Y2 + 106.68)), ("NT2", "TSTAT_OUT", "SHUNT_N", (X2 + 25.4, Y2 + 106.68))):
    nt = sch.add("Device:NetTie_2", ref, "NetTie", at, footprint="NetTie:NetTie-2_SMD_Pad0.5mm", in_bom=False,
                 fields={"JLC_Assemble": "no (copper only: Kelvin point at the shunt pad)"})
    c(nt, "1", a)
    c(nt, "2", b)
U4 = sch.add("Sensor_Energy:INA219AxDCN", "U4", "INA219AIDCNR", (X2 + 55.88, Y2 + 101.6),
             fields=F("C87469", "INA219AIDCNR", "Texas Instruments", "extended", R8S, "-40..125 C"))
c(U4, "1", "SHUNT_P"); c(U4, "2", "SHUNT_N"); c(U4, "3", "GND"); c(U4, "4", "+3V3_SW")
c(U4, "5", "SCL"); c(U4, "6", "SDA"); c(U4, "7", "GND"); c(U4, "8", "GND")
C("C14", "100nF", (X2 + 76.2, Y2 + 96.52), "+3V3_SW", "GND")

# ======================================================================= D. thermostat terminal, VM
X3, Y3 = 228.6, 165.1
sch.text("D. FIRE THERMOSTAT (KSD9700 130 C, normally closed, on the hat) IN SERIES, THEN VM", (X3, Y3 - 7.62), size=1.8)
J3 = sch.add("Connector_Generic:Conn_01x02", "J3", "THERMOSTAT", (X3 + 5.08, Y3 + 10.16), footprint="fb:WAGO_2060-452_998-404",
             fields=F("C2765055", "2060-452/998-404", "WAGO", "extended", R8S, "-60..105 C [R8]", Note="either lead in either pole"))
c(J3, "1", "TSTAT_OUT")
c(J3, "2", "VM")
C("C15", "100nF", (X3 + 20.32, Y3 + 10.16), "VM", "GND")
C("C16", "10uF", (X3 + 30.48, Y3 + 10.16), "VM", "GND", flags=("1", "2"))
C("C17", "10uF", (X3 + 40.64, Y3 + 10.16), "VM", "GND")

# ======================================================================= E. motor driver
X4, Y4 = 25.4, 190.5
sch.text("E. MOTOR DRIVER MCF8316A1VRGFR (U1): pins from datasheet SLLSFI0C table 5-1 (checked pin by pin); circuit R10 section 3", (X4, Y4 - 7.62), size=1.8)
U1 = sch.add("fb:MCF8316A_RGF", "U1", "MCF8316A1VRGFR", (X4 + 76.2, Y4 + 38.1),
             fields=F("C3681167", "MCF8316A1VRGFR", "Texas Instruments", "extended", R8S,
                      "TA -40..125 C, TJ -40..150 C [DS]", Second_Choice="none. NEVER MCF8316C or MCF8316D (other registers)"))
c(U1, "1", "DRV_DVDD"); c(U1, "2", "GND"); c(U1, "3", "DRV_BUCK"); c(U1, "4", "GND"); c(U1, "5", "DRV_BUCK_SW")
c(U1, "6", "DRV_CPL"); c(U1, "7", "DRV_CPH"); c(U1, "8", "DRV_CP")
cc(U1, ("9", "10", "11"), "VM")
cc(U1, ("12", "15", "18"), "GND")
cc(U1, ("13", "14"), "MOT_U"); cc(U1, ("16", "17"), "MOT_V"); cc(U1, ("19", "20"), "MOT_W")
c(U1, "21", "DRVOFF")
for pn in ("22", "23", "24", "25", "36", "37", "39"):
    nc(U1, pn)
c(U1, "26", "GND"); c(U1, "27", "DRV_AVDD"); c(U1, "28", "DRV_SPEED"); c(U1, "29", "FG_NFAULT")
c(U1, "30", "DRV_SDA"); c(U1, "31", "DRV_SCL"); c(U1, "32", "GND"); c(U1, "33", "GND")
c(U1, "34", "DRV_DIR"); c(U1, "35", "DRV_BRAKE"); c(U1, "38", "DRV_SOX"); c(U1, "40", "FG_NFAULT"); c(U1, "41", "GND")
C("C19", "1uF", (X4, Y4 + 76.2), "DRV_DVDD", "GND")
C("C20", "10uF", (X4 + 10.16, Y4 + 76.2), "DRV_BUCK", "GND")
C("C21", "10uF", (X4 + 20.32, Y4 + 76.2), "DRV_BUCK", "GND")
R("R13", "22", (X4 + 30.48, Y4 + 76.2), "DRV_BUCK_SW", "DRV_BUCK", fp="Resistor_SMD:R_1206_3216Metric",
  fields=F("C844025", "CRCW120622R0FKEAHP", "Vishay", "extended", WEB, "-55..155 C; high-power 1206 (0.5-0.75 W)",
           Note="buck in resistor mode (TI EVM fitting); about 0.11 W"))
C("C22", "47nF", (X4 + 50.8, Y4 + 76.2), "DRV_CPH", "DRV_CPL")
C("C23", "1uF", (X4 + 60.96, Y4 + 76.2), "DRV_CP", "VM")
C("C24", "1uF", (X4 + 71.12, Y4 + 76.2), "DRV_AVDD", "GND")
R("R14", "10k", (X4 + 81.28, Y4 + 76.2), "+3V3_SW", "DRVOFF")
R("R15", "1k", (X4 + 91.44, Y4 + 76.2), "HALL", "DRVOFF")
R("R16", "10k", (X4 + 101.6, Y4 + 76.2), "DRV_AVDD", "DRV_DIR")
R("R17", "10k", (X4 + 111.76, Y4 + 76.2), "DRV_BRAKE", "GND")
R("R18", "10k", (X4 + 121.92, Y4 + 76.2), "SPEED", "DRV_SPEED")
R("R19", "100k", (X4 + 132.08, Y4 + 76.2), "DRV_SPEED", "GND")
JP1 = sch.add("Jumper:SolderJumper_2_Open", "JP1", "ESC ONLY", (X4 + 142.24, Y4 + 76.2),
              footprint="Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm", in_bom=False,
              fields={"JLC_Assemble": "no (copper only; bridged by hand ONLY when the fall-back speed controller is fitted)"})
c(JP1, "1", "DRV_SPEED")
c(JP1, "2", "GND")
R("R20", "10k", (X4 + 152.4, Y4 + 76.2), "+3V3_SW", "FG_NFAULT")
R("R21", "4.7k", (X4 + 162.56, Y4 + 76.2), "DRV_AVDD", "DRV_SDA")
R("R22", "4.7k", (X4 + 172.72, Y4 + 76.2), "DRV_AVDD", "DRV_SCL")
NFET("Q1", (X4 + 152.4, Y4 + 99.06), "SDA", "DRV_AVDD", "DRV_SDA", note="bus isolator: the driver's side is cut off when its AVDD is off")
NFET("Q2", (X4 + 167.64, Y4 + 99.06), "SCL", "DRV_AVDD", "DRV_SCL", note="bus isolator")
sch.text("DRVOFF high = all six switches off. R14 to +3V3_SW (not AVDD: no back-feed into an unpowered driver); R15 from HALL: cartridge in -> 0.3 V.", (X4, Y4 + 111.76))
sch.text("FG and nFAULT joined (both open drain), one 10 k pull-up R20 to +3V3_SW: low steady = fault, pulses = speed. DIR 10 k to AVDD, BRAKE 10 k to GND.", (X4, Y4 + 115.57))
sch.text("Buck: R13 22 Ohm high-power 1206 + C20/C21 (factory setting 5.0 V, left as delivered). Pins 22-25, 36, 37, 39 open.", (X4, Y4 + 119.38))
sch.text("JP1 (ESC ONLY): bridge it only if a bought speed controller is soldered to P1-P6: it holds SPEED/WAKE low so the driver never drives.", (X4, Y4 + 123.19))

# motor terminal, head cable, sockets
J1 = sch.add("Connector_Generic:Conn_01x03", "J1", "MOTOR U V W", (X4 + 193.04, Y4 + 25.4), footprint="fb:WAGO_2060-453_998-404",
             fields=F("C2765056", "2060-453/998-404", "WAGO", "extended", R8S, "-60..105 C [R8]", Note="motor leads in any order; swapping two reverses"))
cc(J1, ("1",), "MOT_U"); cc(J1, ("2",), "MOT_V"); cc(J1, ("3",), "MOT_W")
J4 = sch.add("Connector_Generic:Conn_01x06", "J4", "HEAD CABLE", (X4 + 193.04, Y4 + 63.5),
             footprint="fb:Molex_PicoBlade_53261-0671_TightCrtYd",
             fields=F("C17393620", "53261-0671", "Molex", "extended", WEB, "-40..105 C (Molex sheet, R8)",
                      Note="PicoBlade 6 to E1-J5; pin order valid for a cable wired pin 1 to pin 1 (check at G4)"))
for pin, net in ((1, "+3V3_SW"), (2, "GND"), (3, "SDA"), (4, "SCL"), (5, "SPEED"), (6, "FG_NFAULT")):
    c(J4, str(pin), net)
C("C25", "1uF", (X4 + 213.36, Y4 + 63.5), "+3V3_SW", "GND", flags=("1",))

# ======================================================================= F. sensors
X5, Y5 = 228.6, 228.6
sch.text("F. SENSOR SOCKETS AND TWO ADS1115 (U5 0x48: probes; U6 0x49: board, Hall level, VM, reference). NTC dividers 3.3 k to +3V3_SW", (X5, Y5 - 7.62), size=1.8)
J5 = sch.add("Connector_Generic:Conn_01x05", "J5", "DRUM CABLE", (X5 + 5.08, Y5 + 12.7),
             footprint="fb:Molex_PicoBlade_53261-0571_TightCrtYd",
             fields=F("C392176", "53261-0571", "Molex", "extended", WEB, "-40..105 C", Note="to the Hall board E3-J1"))
for pin, net in ((1, "+3V3_SW"), (2, "GND"), (3, "HALL"), (4, "T_INTAKE"), (5, "T_DECK")):
    c(J5, str(pin), net)
J6 = sch.add("Connector_Generic:Conn_01x02", "J6", "EXHAUST PROBE", (X5 + 5.08, Y5 + 33.02),
             footprint="fb:Molex_PicoBlade_53261-0271_TightCrtYd",
             fields=F("C177225", "53261-0271", "Molex", "extended", WEB, "-40..105 C"))
c(J6, "1", "T_EXH"); c(J6, "2", "GND")
U5 = sch.add("Analog_ADC:ADS1115IDGS", "U5", "ADS1115IDGSR", (X5 + 50.8, Y5 + 22.86), footprint="Package_SO:VSSOP-10_3x3mm_P0.5mm",
             fields=F("C37593", "ADS1115IDGSR", "Texas Instruments", "extended", R8S, "-40..125 C"))
c(U5, "1", "GND"); nc(U5, "2"); c(U5, "3", "GND"); c(U5, "4", "T_EXH"); c(U5, "5", "T_INTAKE"); c(U5, "6", "T_DECK")
c(U5, "7", "T_TEST"); c(U5, "8", "+3V3_SW"); c(U5, "9", "SDA"); c(U5, "10", "SCL")
C("C26", "100nF", (X5 + 71.12, Y5 + 12.7), "+3V3_SW", "GND")
for i, net in enumerate(("T_EXH", "T_INTAKE", "T_DECK", "T_TEST")):
    R(f"R{23+i}", "3.3k", (X5 + 25.4 + 10.16 * i, Y5 + 58.42), "+3V3_SW", net)
    C(f"C{27+i}", "100nF", (X5 + 25.4 + 10.16 * i, Y5 + 76.2), net, "GND")
U6 = sch.add("Analog_ADC:ADS1115IDGS", "U6", "ADS1115IDGSR", (X5 + 116.84, Y5 + 22.86), footprint="Package_SO:VSSOP-10_3x3mm_P0.5mm",
             fields=F("C37593", "ADS1115IDGSR", "Texas Instruments", "extended", R8S, "-40..125 C"))
c(U6, "1", "+3V3_SW"); nc(U6, "2"); c(U6, "3", "GND"); c(U6, "4", "T_BOARD"); c(U6, "5", "HALL"); c(U6, "6", "VM_SENSE")
c(U6, "7", "REF_SENSE"); c(U6, "8", "+3V3_SW"); c(U6, "9", "SDA"); c(U6, "10", "SCL")
C("C31", "100nF", (X5 + 137.16, Y5 + 12.7), "+3V3_SW", "GND")
RT1 = sch.add("Device:Thermistor_NTC", "RT1", "10k B3380", (X5 + 96.52, Y5 + 58.42), footprint="Resistor_SMD:R_0402_1005Metric",
              fields=F("C77131", "NCP15XH103F03RC", "Murata", "extended", REC, "-40..125 C (NCU15XH103F6SRC, 150 C, preferred if stocked)",
                       Note="fan-board temperature, on a copper island tied to the hat pad"))
c(RT1, "1", "T_BOARD"); c(RT1, "2", "GND")
R("R27", "3.3k", (X5 + 106.68, Y5 + 58.42), "+3V3_SW", "T_BOARD")
C("C32", "100nF", (X5 + 116.84, Y5 + 58.42), "T_BOARD", "GND")
R("R28", "100k", (X5 + 127.0, Y5 + 58.42), "VM", "VM_SENSE")
R("R29", "33k", (X5 + 137.16, Y5 + 58.42), "VM_SENSE", "GND")
C("C33", "10nF", (X5 + 147.32, Y5 + 58.42), "VM_SENSE", "GND")
R("R30", "10k", (X5 + 127.0, Y5 + 76.2), "+3V3_SW", "REF_SENSE")
R("R31", "10k", (X5 + 137.16, Y5 + 76.2), "REF_SENSE", "GND")
C("C34", "10nF", (X5 + 147.32, Y5 + 76.2), "REF_SENSE", "GND")
sch.text("Probes: NTC from the socket's pin 1 to ground on the probe board; 3.3 k 1 % pull-up here; ADS1115 FSR 4.096 V; ratiometric with REF_SENSE.", (X5, Y5 + 91.44))

# ======================================================================= G. fall-back pads, test pads, holes
X6, Y6 = 25.4, 345.44
sch.text("G. FALL-BACK PADS FOR A BOUGHT SPEED CONTROLLER (solder, 2 x 3 mm; not used in the normal build), TEST PADS, HOLES", (X6, Y6 - 7.62), size=1.8)
for i, net in enumerate(("MOT_U", "MOT_V", "MOT_W", "VM", "GND", "SPEED")):
    s = sch.add("Connector:TestPoint", f"P{i+1}", f"ESC {net}", (X6 + 10.16 * i, Y6 + 5.08), footprint="fb:Pad_2x3mm", in_bom=False,
                fields={"JLC_Assemble": "no (bare copper pad)"})
    c(s, "1", net)
tps = ["VBAT_SW", "+9V", "9V_FUSED", "VM", "GND", "GND", "+3V3_SW", "DRV_AVDD", "SDA", "SCL", "FG_NFAULT", "SPEED",
       "DRVOFF", "DRV_SOX", "EFUSE_EN", "HALL", "DRV_BUCK", "T_TEST"]
for i, net in enumerate(tps):
    TP(f"TP{i+1}", net, (X6 + 76.2 + 10.16 * (i % 9), Y6 + 5.08 + 12.7 * (i // 9)))
for i in range(3):
    h = sch.add("Mechanical:MountingHole_Pad", f"H{i+1}", "M3", (X6 + 182.88 + 10.16 * i, Y6 + 5.08),
                footprint="fb:MountingHole_3.4mm_Pad6.2", in_bom=False, fields={"JLC_Assemble": "no"})
    c(h, "1", "GND")
sch.text("Pads P1-P6: motor U, V, W, VM (9 V after the eFuse and the thermostat: cut by the Hall veto), GND, SPEED (servo pulse in fall-back mode).", (X6, Y6 + 30.48))

# ======================================================================= SIMPLIFIED BUILD (brief 10.12, 28 Nov 2026)
# Copper unchanged. Parts that only served a removed function are left unplaced at assembly (JLC_Assemble = no):
# they stay in the schematic and on the board (bare pads), and the release script drops them from the JLC BOM and CPL.
# Tie-offs (pcb/SIMPLIFIED_BUILD.md section 4): J5 stays placed for a 2-3 link plug (HALL to GND = cartridge "in");
# J3 stays placed for a wire link pole 1 to pole 2 (TSTAT_OUT to VM = thermostat "closed").
SIMPLIFIED_NOT_PLACED = {
    "U5": "ADS1115 for the removed probes", "C26": "decoupling of U5", "J6": "exhaust probe socket (probe removed)",
    "R23": "probe pull-up (removed)", "R24": "probe pull-up (removed)", "R25": "probe pull-up (removed)",
    "R26": "test input pull-up (removed)", "C27": "probe filter (removed)", "C28": "probe filter (removed)",
    "C29": "probe filter (removed)", "C30": "test input filter (removed)",
    "U6": "ADS1115 for board temperature, Hall level and voltage readings (removed)", "C31": "decoupling of U6",
    "RT1": "fan-board thermistor (temperature sensing removed)", "R27": "pull-up of RT1", "C32": "filter of RT1",
    "R28": "VM divider for U6", "R29": "VM divider for U6", "C33": "filter for U6",
    "R30": "3.3 V divider for U6", "R31": "3.3 V divider for U6", "C34": "filter for U6",
}
for s in sch.symbols:
    if s.ref in SIMPLIFIED_NOT_PLACED:
        s.fields["JLC_Assemble"] = "no"
        s.fields["Build_Note"] = "simplified build: not placed, " + SIMPLIFIED_NOT_PLACED[s.ref]
    elif s.ref == "J5":
        s.fields["Build_Note"] = "simplified build: placed for the 2-3 link plug (HALL to GND = cartridge in)"
    elif s.ref == "J3":
        s.fields["Build_Note"] = "simplified build: placed for the wire link pole 1 to pole 2 (thermostat removed)"

left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
out = os.environ.get("PANHALO_E2_SCH_OUT", os.path.join(HERE, NAME + ".kicad_sch"))
sch.save(out)
print("wrote", out)
with open(os.path.join(HERE, "reports", "schematic_nets.txt"), "w") as fh:
    for n, nodes in sorted(sch.nets.items()):
        fh.write(f"{n:14s} {' '.join(r + '.' + p for r, p in nodes)}\n")
