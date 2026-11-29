"""Power board M-E02 (PanHalo P1), revision C: write power_board.kicad_sch.

Run inside the KiCad chroot:   kpython make_schematic.py
Design note: DESIGN.md (every value below is explained there; numbers from calcs.py, output in reports/calcs.txt).

LCSC numbers are 'unverified' everywhere. Those seen in a web search (24 or 27 Nov 2026) say so; the rest are
recalled. The founder checks every one on jlcpcb.com/parts on the day of ordering (TOOLING section 9 C2).

Revision B (27 Nov 2026) against revision A: connectors re-chosen for proto/cad/p1/INTERFACES.md B1-B3 and the
brief's "plug-in connections only" (section 9.3); ADS1115 added (exhaust probe read on this board); tach clamp
replaced by a MOSFET buffer; LM75 OS taken off FAN_EN; boost first choice is the automotive grade-1 part.

Revision C (28 Nov 2026, lead's note of 27 Nov): the motor driver TI MCF8316A (U6) on this board with its 3-way
plug-in motor terminal J7; the Module W port J6 removed; the blower connection J2 kept as a bench spare (2.54 mm
4-pin header); the ESC fall-back header J8; the tach path rebuilt as a non-inverting level shifter so that FG and
the spare blower's tach share FAN_TACH; the MCF8316A's I2C behind its own isolator; DRVOFF driven from FAN_EN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from kicadgen.kisch import Schematic, SymbolLibs  # noqa: E402

WEB = "unverified (seen in a web search 2026-11-24/27/28; check jlcpcb.com/parts before ordering)"
REC = "unverified (recalled; check jlcpcb.com/parts before ordering)"
LOW = "unverified (recalled, LOW confidence: search the MPN on jlcpcb.com/parts and correct this field)"


def F(lcsc, mpn, maker, tier, status, temp, **kw):
    f = {"LCSC": lcsc, "MPN": mpn, "Manufacturer": maker, "JLC_Tier": tier, "LCSC_Status": status,
         "Temp_Rating": temp}
    f.update({k: str(v) for k, v in kw.items()})
    return f


R0402 = "Resistor_SMD:R_0402_1005Metric"
R0603 = "Resistor_SMD:R_0603_1608Metric"
C0402 = "Capacitor_SMD:C_0402_1005Metric"
C0603 = "Capacitor_SMD:C_0603_1608Metric"
C1206 = "Capacitor_SMD:C_1206_3216Metric"
UR = "UNI-ROYAL"
RT = "-55..155 C (thick film); power derated to 37 % at 120 C, every part here under 2 % of its rating"
CT = "-55..125 C (X7R)"
RES = {  # value: (LCSC, MPN, status, footprint)
    "100k": ("C25741", "0402WGF1003TCE", REC, R0402), "10k": ("C25744", "0402WGF1002TCE", REC, R0402),
    "1k": ("C11702", "0402WGF1001TCE", REC, R0402), "22k": ("C25768", "0402WGF2202TCE", REC, R0402),
    "100": ("C22775", "0603WAF1000T5E", REC, R0603),
    "200k": ("C25764", "0402WGF2003TCE", LOW, R0402), "1.2k": ("C22765", "0603WAF1201T5E", REC, R0603),
    "150k": ("C25755", "0402WGF1503TCE", LOW, R0402), "300k": ("C25771", "0402WGF3003TCE", LOW, R0402),
    "4.7k": ("C25900", "0402WGF4701TCE", REC, R0402), "470": ("C25117", "0402WGF4700TCE", REC, R0402),
}
CAP = {  # value: (LCSC, MPN, maker, status, footprint, tier)
    "100nF 16V": ("C1525", "CL05B104KO5NNNC", "Samsung Electro-Mechanics", REC, C0402, "basic"),
    "100nF 50V": ("C14663", "CL10B104KB8NNNC", "Samsung Electro-Mechanics", REC, C0603, "basic"),
    "10nF 50V": ("C15195", "CL05B103KB5NNNC", "Samsung Electro-Mechanics", REC, C0402, "basic"),
    "22nF 50V": ("C1532", "CL05B223KB5NNNC", "Samsung Electro-Mechanics", LOW, C0402, "basic"),
    "1nF 50V": ("C1523", "CL05B102KB5NNNC", "Samsung Electro-Mechanics", REC, C0402, "basic"),
    "100pF 50V": ("C1546", "CL05C101JB5NNNC", "Samsung Electro-Mechanics", REC, C0402, "basic"),
    "1uF 50V": ("C28323", "CL21B105KBFNNNE", "Samsung Electro-Mechanics", REC, "Capacitor_SMD:C_0805_2012Metric",
                "basic"),
    "100nF 25V": ("C307331", "CL05B104KA5NNNC", "Samsung Electro-Mechanics", LOW, C0402, "extended"),
    "47nF 50V": ("C1622", "CL10B473KB8NNNC", "Samsung Electro-Mechanics", REC, C0603, "basic"),
    "2.2uF 10V": ("C100082", "CL10B225KP8NNNC", "Samsung Electro-Mechanics", WEB, C0603, "extended"),
    "10uF 25V": ("C14860", "CL31B106KAHNNNE", "Samsung Electro-Mechanics", WEB, C1206, "extended"),
}

sch = Schematic("power_board", "PanHalo P1 power board M-E02", rev="C", date="2026-11-28", company="PanHalo",
                paper="A1",
                comments=["12 V boost (TPS61088-Q1), 8 W hold (TPS2596 eFuse), fire thermostat loop, fan power (INA219)",
                          "fan motor driver MCF8316A (sensorless FOC, I2C), motor terminal, ESC fall-back, spare blower",
                          "exhaust probe read here (ADS1115), board temperature (LM75B), Hall. Design note: DESIGN.md",
                          "LCSC numbers UNVERIFIED. Plate 80-110 C, up to 125 C on gas: see DESIGN.md section 7"],
                libs=SymbolLibs({"lib_power": os.path.join(HERE, "..", "lib_power", "pwr.kicad_sym")}))
c = sch.connect
nc = sch.no_connect


def R(ref, val, at, n1, n2, rot=0, fp=None, fields=None, flags=()):
    if fields is None:
        lc, mpn, st, fpd = RES[val]
        fields = F(lc, mpn, UR, "basic", st, RT)
        fp = fp or fpd
    s = sch.add("Device:R", ref, val, at, footprint=fp or R0603, rot=rot, fields=fields)
    c(s, "1", n1, flag="1" in flags)
    c(s, "2", n2, flag="2" in flags)
    return s


def C(ref, val, at, n1, n2, rot=0, flags=()):
    lc, mpn, maker, st, fp, tier = CAP[val]
    s = sch.add("Device:C", ref, val.split()[0], at, footprint=fp, rot=rot,
                fields=F(lc, mpn, maker, tier, st, "-55..125 C (C0G)" if "pF" in val else CT, Voltage=val.split()[1]))
    c(s, "1", n1, flag="1" in flags)
    c(s, "2", n2, flag="2" in flags)
    return s


def TP(ref, net, at):
    s = sch.add("Connector:TestPoint", ref, net, at, footprint="TestPoint:TestPoint_Pad_D1.0mm", in_bom=False,
                fields={"JLC_Assemble": "no (bare copper pad)"})
    c(s, "1", net)
    return s


# ============================================================================ J1: the 12-way cable
sch.text("CABLE TO THE HEAD BOARD (12-way JST XH, pin 1 to pin 1; architecture 5.3)", (20.32, 22.86), size=1.8)
J1 = sch.add("Connector_Generic:Conn_01x12", "J1", "B12B-XH-A (to head E1-J2)", (38.1, 60.96),
             footprint="lib_power:PWR_JST_XH_B12B-XH-A_withHousing",
             fields=F("C158027", "B12B-XH-A(LF)(SN)", "JST", "extended", WEB,
                      "-25..85 C incl. self-heating [R2, rec]: EXCEEDED at the board end (80-110 C), DESIGN.md 9"))
c(J1, "1", "VBAT_SW", flag=True)
c(J1, "2", "VBAT_SW")
c(J1, "3", "GND")
c(J1, "4", "GND")
c(J1, "5", "FAN_EN")
c(J1, "6", "FAN_PWM")
c(J1, "7", "FAN_TACH")
c(J1, "8", "NTC_EXH")
c(J1, "9", "CART")
c(J1, "10", "SDA")
c(J1, "11", "SCL")
c(J1, "12", "+3V3_SW")
R("R1", "100k", (60.96, 45.72), "FAN_EN", "GND", flags=("2",))
C("C16", "1uF 50V", (71.12, 45.72), "+3V3_SW", "GND", flags=("1",))
sch.text("R1: FAN_EN pull-down (fan off if the cable or MCU is missing). C16: +3V3_SW bulk.", (20.32, 96.52))

# ============================================================================ U1: 12 V boost
sch.text("12 V BOOST: TPS61088-Q1, 500 kHz, 3.3 uH, peak limit 5.0-7.4 A, soft start 5.3 ms", (96.52, 22.86), size=1.8)
U1 = sch.add("lib_power:TPS61088RHL", "U1", "TPS61088QRHLRQ1", (134.62, 63.5),
             fields=F("C1850341", "TPS61088QRHLRQ1", "Texas Instruments", "extended", WEB,
                      "AEC-Q100 grade 1: TA -40..125 C, TJ to 150 C [WEB]; est. TJ 123 C in a 120 C hot wake",
                      Second_Choice="TPS61088RHLR, LCSC C87357 [WEB]: same pins and footprint, TJ -40..125 C "
                                    "(2 K margin in a 120 C hot wake); use only if C1850341 is out of stock"))
c(U1, "9", "VBAT_SW")
c(U1, "2", "FAN_EN")
c(U1, "13", "GND")
c(U1, "10", "BOOST_SS")
c(U1, "19", "BOOST_ILIM")
c(U1, "18", "BOOST_COMP")
c(U1, "4", "SW_BOOST")
c(U1, "8", "BOOST_BOOT")
c(U1, "3", "BOOST_FSW")
c(U1, "14", "+12V_BOOST")
c(U1, "17", "BOOST_FB")
c(U1, "1", "BOOST_VCC")
c(U1, "20", "GND")
c(U1, "21", "GND")
nc(U1, "11")
nc(U1, "12")
L1 = sch.add("Device:L", "L1", "3.3uH", (99.06, 106.68), footprint="Inductor_SMD:L_Sunlord_MWSA0603S",
             fields=F("C408446", "MWSA0603S-3R3MT", "Sunlord", "extended", WEB,
                      "-55..125 C incl. self-heating; Isat 9.5 A, DCR 22 mOhm max [WEB]"))
c(L1, "1", "VBAT_SW")
c(L1, "2", "SW_BOOST")
C("C1", "10uF 25V", (111.76, 106.68), "VBAT_SW", "GND")
C("C2", "10uF 25V", (121.92, 106.68), "VBAT_SW", "GND")
C("C4", "100nF 16V", (132.08, 106.68), "VBAT_SW", "GND")
C("C5", "100nF 16V", (172.72, 38.1), "BOOST_BOOT", "SW_BOOST")
C("C6", "2.2uF 10V", (182.88, 38.1), "BOOST_VCC", "GND")
R("R2", "300k", (193.04, 38.1), "BOOST_FSW", "SW_BOOST")
R("R3", "150k", (99.06, 38.1), "BOOST_ILIM", "GND")
C("C7", "22nF 50V", (88.9, 38.1), "BOOST_SS", "GND")
R("R4", "10k", (109.22, 38.1), "BOOST_COMP", "BOOST_COMP_RC")
C("C8", "22nF 50V", (119.38, 38.1), "BOOST_COMP_RC", "GND")
C("C9", "100pF 50V", (129.54, 38.1), "BOOST_COMP", "GND")
R("R5", "200k", (203.2, 38.1), "+12V_BOOST", "BOOST_FB")
R("R6", "22k", (213.36, 38.1), "BOOST_FB", "GND")
C("C3", "100nF 50V", (152.4, 106.68), "+12V_BOOST", "GND")
C("C10", "10uF 25V", (162.56, 106.68), "+12V_BOOST", "GND")
C("C11", "10uF 25V", (172.72, 106.68), "+12V_BOOST", "GND")
C("C12", "10uF 25V", (182.88, 106.68), "+12V_BOOST", "GND")
C("C13", "10uF 25V", (193.04, 106.68), "+12V_BOOST", "GND")
sch.text("R5/R6 set 12.15 V (VREF 1.204 V). R2 sets about 500 kHz. R3: peak limit 1.19e6/R - 1.6 A (forced PWM, MODE = GND).",
         (96.52, 124.46))
sch.text("R4/C8/C9: type II compensation, crossover 4-6.5 kHz. C7: soft start 5.3 ms. Pins 11, 12: NC.", (96.52, 129.54))

# ============================================================================ U2: eFuse (8 W hold)
sch.text("8 W HOLD: TPS259621 eFuse, 0.69-0.85 A (8.4-10.3 W at 12.15 V), auto-retry", (238.76, 22.86), size=1.8)
U2 = sch.add("lib_power:TPS259621DDA", "U2", "TPS259621DDAR", (264.16, 60.96), footprint="lib_power:PWR_TPS2596_DDA-8",
             fields=F("C2155774", "TPS259621DDAR", "Texas Instruments", "extended", WEB, "TJ -40..125 C [WEB]",
                      Second_Choice="TPS259620DDAR, LCSC C2155773 [WEB] (latch-off instead of auto-retry)"))
c(U2, "4", "+12V_BOOST")
c(U2, "3", "FAN_EN")
nc(U2, "2")
c(U2, "5", "TSTAT_A")
c(U2, "6", "EFUSE_FLT")
c(U2, "7", "EFUSE_ILM")
nc(U2, "8")
c(U2, "1", "GND")
c(U2, "9", "GND")
R("R7", "1.2k", (294.64, 83.82), "EFUSE_ILM", "GND")
R("R8", "100k", (304.8, 83.82), "+3V3_SW", "EFUSE_FLT")
C("C15", "100nF 50V", (314.96, 83.82), "TSTAT_A", "GND")
sch.text("dVdT open: fastest ramp (the boost's soft start shapes it). OVCSEL open: 13.7 V clamp.", (238.76, 96.52))
sch.text("R7 1.2 k: limit 903.8/R + 0.015 A = 0.77 A +-10.4 % (fit to TI table points).", (238.76, 101.6))

# ============================================================================ J3 thermostat, shunt, INA219
sch.text("FIRE THERMOSTAT LOOP (KSD9700 150 C in the exhaust) AND FAN POWER MONITOR", (238.76, 116.84), size=1.8)
J3 = sch.add("Connector_Generic:Conn_01x02", "J3", "TSTAT (KSD9700)", (251.46, 142.24),
             footprint="lib_power:PWR_Pluggable_MC-G-3.5-2P_Horizontal_withPlug",
             fields=F("C5160225", "15EDGRC-3.5-02P-14-00A(H)", "DEGSON", "extended", WEB,
                      "-40..105 C [WEB]; plug 15EDGK-3.5-02P-14-00A(H) bought separately (BP-38)"))
c(J3, "1", "TSTAT_A")
c(J3, "2", "TSTAT_B")
R("R14", "20mR", (279.4, 142.24), "TSTAT_B", "+12V_FAN", fp="Resistor_SMD:R_1206_3216Metric",
  fields=F("C163047", "RLS12FTCR020", "TA-I Tech", "extended", WEB, "-55..155 C (rec); 1 %, 9 mW at 8 W"))
U3 = sch.add("Sensor_Energy:INA219AxDCN", "U3", "INA219AIDCNR", (320.04, 147.32),
             fields=F("C87469", "INA219AIDCNR", "Texas Instruments", "extended", WEB, "-40..125 C (rec)"))
c(U3, "1", "SENSE_P")
c(U3, "2", "SENSE_N")
for ref, a, b_, at in (("NT1", "TSTAT_B", "SENSE_P", (284.48, 167.64)), ("NT2", "+12V_FAN", "SENSE_N", (340.36, 160.02))):
    nt = sch.add("Device:NetTie_2", ref, "NetTie", at, footprint="NetTie:NetTie-2_SMD_Pad0.5mm", in_bom=False,
                 fields={"JLC_Assemble": "no (copper only: the Kelvin point of the shunt)"})
    c(nt, "1", a)
    c(nt, "2", b_)
c(U3, "3", "GND")
c(U3, "4", "+3V3_SW")
c(U3, "5", "SCL")
c(U3, "6", "SDA")
c(U3, "7", "GND")
c(U3, "8", "GND")
C("C17", "100nF 16V", (345.44, 139.7), "+3V3_SW", "GND")
sch.text("NT1/NT2: Kelvin points on R14's pads (the sense lines carry no fan current). INA219 0x40: CAL 0xA000.",
         (238.76, 177.8))

# ============================================================================ J2 spare blower, PWM, tach
sch.text("SPARE BLOWER (bench only, 2.54 mm header): PWM open drain (inverted); FAN_TACH shared with the MCF8316A's FG",
         (20.32, 142.24), size=1.8)
J2 = sch.add("Connector_Generic:Conn_01x04", "J2", "SPARE BLOWER (bench)", (30.48, 170.18),
             footprint="Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical",
             fields=F("C124378", "B-2100S04P-A110", "Ckmtw (Shenzhen Cankemeng)", "extended", LOW,
                      "-40..105 C (rec); bench use only, nothing plugged in the lid"))
c(J2, "1", "+12V_FAN")
c(J2, "2", "GND")
c(J2, "3", "TACH_RAW")
c(J2, "4", "FAN_PWM_OD")
Q1 = sch.add("Transistor_FET:2N7002", "Q1", "2N7002", (66.04, 193.04), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=F("C8545", "2N7002", "Changjiang (CJ)", "basic", REC, "TJ -55..150 C (rec)"))
c(Q1, "1", "PWM_GATE")
c(Q1, "2", "GND")
c(Q1, "3", "FAN_PWM_OD")
R("R9", "100", (50.8, 210.82), "FAN_PWM", "PWM_GATE")
R("R10", "100k", (60.96, 210.82), "PWM_GATE", "GND")
R("R11", "10k", (86.36, 160.02), "+3V3_SW", "TACH_RAW")
C("C18", "1nF 50V", (96.52, 160.02), "TACH_RAW", "GND")
Q2 = sch.add("Transistor_FET:2N7002", "Q2", "2N7002", (111.76, 193.04), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=F("C8545", "2N7002", "Changjiang (CJ)", "basic", REC, "TJ -55..150 C (rec)"))
c(Q2, "1", "+3V3_SW")
c(Q2, "2", "FAN_TACH")
c(Q2, "3", "TACH_RAW")
R("R23", "10k", (127.0, 160.02), "+3V3_SW", "FAN_TACH")
sch.text("FAN_PWM high = blower PWM wire low = 0 % (bench profile). Q2 is a level shifter: gate +3V3_SW, source FAN_TACH,",
         (20.32, 228.6))
sch.text("drain TACH_RAW. Absent blower = released line; 12 V on TACH_RAW by mistake: Q2 off, FAN_TACH safe.",
         (20.32, 233.68))
sch.text("FG of the MCF8316A joins FAN_TACH through R33 (470 Ohm): both open drain, wired-OR, non-inverting.",
         (20.32, 238.76))

# ============================================================================ J8 ESC fall-back
sch.text("ESC FALL-BACK (bought model-aircraft speed controller): servo signal from FAN_PWM; ESC power from J2 pins 1-2",
         (20.32, 340.36), size=1.8)
J8 = sch.add("Connector_Generic:Conn_01x03", "J8", "ESC SIG / NC / GND", (30.48, 360.68),
             footprint="Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical",
             fields=F("C124377", "B-2100S03P-A110", "Ckmtw (Shenzhen Cankemeng)", "extended", LOW,
                      "-40..105 C (rec); bench / fall-back use only"))
c(J8, "1", "ESC_SIG")
nc(J8, "2")
c(J8, "3", "GND")
R("R41", "1k", (55.88, 360.68), "FAN_PWM", "ESC_SIG")
sch.text("Pin 2 (a servo plug's red wire = the ESC's own 5 V output) is NOT connected: 12 V there would back-feed it.",
         (20.32, 375.92))

# ============================================================================ U4 LM75B
sch.text("BOARD TEMPERATURE (LM75B at 0x48; OS not used)", (182.88, 142.24), size=1.8)
U4 = sch.add("Sensor_Temperature:LM75C", "U4", "LM75BDP", (200.66, 177.8), footprint="Package_SO:TSSOP-8_3x3mm_P0.65mm",
             fields=F("C33099", "LM75BDP,118", "NXP", "extended", WEB, "-55..125 C [WEB]",
                      Second_Choice="LM75BD,118 SOIC-8, LCSC C34565 [WEB] (footprint change)"))
c(U4, "1", "SDA")
c(U4, "2", "SCL")
nc(U4, "3")
c(U4, "4", "GND")
c(U4, "5", "GND")
c(U4, "6", "GND")
c(U4, "7", "GND")
c(U4, "8", "+3V3_SW")
C("C21", "100nF 16V", (220.98, 165.1), "+3V3_SW", "GND")
sch.text("OS is NOT on FAN_EN: its 80 C power-up limit would stop the fan in a hot wake. Firmware reads the", (182.88, 203.2))
sch.text("temperature over I2C.", (182.88, 205.74))

# ============================================================================ U5 ADS1115
sch.text("EXHAUST PROBE READ HERE (ADS1115 at 0x49, ratiometric to +3V3_SW, local ground)", (20.32, 254.0), size=1.8)
U5 = sch.add("Analog_ADC:ADS1115IDGS", "U5", "ADS1115IDGSR", (60.96, 287.02), footprint="Package_SO:VSSOP-10_3x3mm_P0.5mm",
             fields=F("C37593", "ADS1115IDGSR", "Texas Instruments", "extended", REC, "-40..125 C (rec)",
                      Second_Choice="ADS1015IDGSR (12-bit, same pins and address)"))
c(U5, "1", "+3V3_SW")
nc(U5, "2")
c(U5, "3", "GND")
c(U5, "4", "ADC_NTC")
c(U5, "5", "ADC_3V3")
c(U5, "6", "ADC_TSTAT")
c(U5, "7", "ADC_VBAT")
c(U5, "8", "+3V3_SW")
c(U5, "9", "SDA")
c(U5, "10", "SCL")
C("C22", "100nF 16V", (91.44, 271.78), "+3V3_SW", "GND")
R("R17", "1k", (106.68, 271.78), "NTC_EXH", "ADC_NTC")
C("C23", "100nF 16V", (116.84, 271.78), "ADC_NTC", "GND")
R("R18", "1k", (127.0, 271.78), "+3V3_SW", "ADC_3V3")
C("C24", "10nF 50V", (137.16, 271.78), "ADC_3V3", "GND")
R("R19", "100k", (106.68, 297.18), "TSTAT_A", "ADC_TSTAT")
R("R20", "22k", (116.84, 297.18), "ADC_TSTAT", "GND")
C("C25", "10nF 50V", (127.0, 297.18), "ADC_TSTAT", "GND")
R("R21", "100k", (142.24, 297.18), "VBAT_SW", "ADC_VBAT")
R("R22", "100k", (152.4, 297.18), "ADC_VBAT", "GND")
C("C26", "10nF 50V", (162.56, 297.18), "ADC_VBAT", "GND")
sch.text("ADDR to VDD: 0x49 (0x48 is the LM75B). AIN0/AIN1 = probe ratio, so the cable's ground offset cancels.",
         (20.32, 314.96))
sch.text("AIN2 = eFuse output x 0.180 (thermostat open vs eFuse off); AIN3 = VBAT_SW / 2 (drop along cable and head).",
         (20.32, 320.04))

# ============================================================================ J4 Hall (and RIG plug), J5 probe
sch.text("CARTRIDGE HALL BOARD (AND RIG PLUG), EXHAUST PROBE", (238.76, 193.04), size=1.8)
J4 = sch.add("Connector_Generic:Conn_01x03", "J4", "HALL (to E3-J1)", (248.92, 223.52),
             footprint="lib_power:PWR_JST_PH_B3B-PH-K_withHousing",
             fields=F("C131338", "B3B-PH-K-S(LF)(SN)", "JST", "extended", LOW,
                      "-25..85 C incl. self-heating (rec); micro-amps only, no self-heating"))
c(J4, "1", "HALL_VCC")
c(J4, "2", "GND")
c(J4, "3", "CART_IN")
R("R13", "100", (274.32, 210.82), "+3V3_SW", "HALL_VCC")
R("R15", "1k", (284.48, 210.82), "CART_IN", "CART")
J5 = sch.add("Connector_Generic:Conn_01x02", "J5", "EXH PROBE (100K)", (330.2, 226.06),
             footprint="lib_power:PWR_JST_XH_B2B-XH-A_withHousing",
             fields=F("C158012", "B2B-XH-A(LF)(SN)", "JST", "extended", WEB,
                      "-25..85 C incl. self-heating (rec); micro-amps only"))
c(J5, "1", "NTC_EXH")
c(J5, "2", "GND")
sch.text("CART: no capacitor or clamp (a shorted part would read 'present'). R13 limits a cable short to 33 mA.",
         (238.76, 248.92))
sch.text("RIG ONLY plug (bought PH housing + one pre-crimped wire, pins 2-3) goes into J4 in place of the Hall cable:", (238.76, 254.0))
sch.text("CART_IN to GND = cartridge present, for flow-rig runs only (replaces the JP1 jumper of revision A).", (238.76, 256.54))
# ============================================================================ U6 MCF8316A fan motor driver, J7 motor
sch.text("FAN MOTOR DRIVER: TI MCF8316A sensorless FOC, VM = +12V_FAN (after eFuse, thermostat and shunt); motor J7",
         (238.76, 279.4), size=1.8)
U6 = sch.add("lib_power:MCF8316A_RGF", "U6", "MCF8316A1VRGFR", (299.72, 330.2),
             fields=F("C3681167", "MCF8316A1VRGFR", "Texas Instruments", "extended",
                      "unverified (number and stock about 1,021 seen in a web search 27 Nov 2026 [R3]; check jlcpcb.com/parts)",
                      "TA -40..125 C, TJ -40..150 C [WEB]; est. TJ 128-142 C at a 110-125 C plate (1.0 W)",
                      Second_Choice="none drop-in. DRV10987 (C701770) needs a different board (R3 3.3)"))
for pn in ("9",):
    c(U6, pn, "+12V_FAN")
c(U6, "8", "MOT_CP")
c(U6, "7", "MOT_CPH")
c(U6, "6", "MOT_CPL")
c(U6, "5", "MOT_SW_BK")
c(U6, "3", "MOT_FB_BK")
c(U6, "27", "MOT_AVDD")
c(U6, "1", "MOT_DVDD")
c(U6, "28", "MOT_SPEED")
c(U6, "21", "MOT_DRVOFF")
# rev C (routing): the unused logic inputs are tied straight to ground (they were 10 k pull-downs R35-R38; the four
# resistors and their vias did not fit between the chip's top pin row and the cable header). BRAKE low = no brake,
# DIR low = the default direction (the wheel's direction is set by the order of the motor leads or by a register),
# EXT_WD and EXT_CLK unused.
c(U6, "35", "GND")
c(U6, "34", "GND")
c(U6, "32", "GND")
c(U6, "33", "GND")
c(U6, "13", "MOT_U")
c(U6, "16", "MOT_V")
c(U6, "19", "MOT_W")
c(U6, "40", "MOT_NFAULT")
c(U6, "29", "MOT_FG")
c(U6, "30", "MOT_SDA")
c(U6, "31", "MOT_SCL")
nc(U6, "38")
for pn in ("22", "23", "24", "25", "36", "37", "39"):
    nc(U6, pn)
c(U6, "12", "GND")
c(U6, "4", "GND")
c(U6, "2", "GND")
c(U6, "26", "GND")
c(U6, "41", "GND")
C("C30", "10uF 25V", (241.3, 309.88), "+12V_FAN", "GND", flags=("1",))
C("C31", "10uF 25V", (251.46, 309.88), "+12V_FAN", "GND")
C("C32", "10uF 25V", (261.62, 309.88), "+12V_FAN", "GND")
C("C33", "100nF 25V", (241.3, 327.66), "+12V_FAN", "GND")
C("C34", "100nF 50V", (251.46, 327.66), "+12V_FAN", "GND")
C("C35", "1uF 50V", (261.62, 327.66), "MOT_CP", "+12V_FAN")
C("C36", "47nF 50V", (241.3, 345.44), "MOT_CPH", "MOT_CPL")
L2 = sch.add("Device:L", "L2", "22uH", (251.46, 345.44), footprint="Inductor_SMD:L_Sunlord_SWPA4030S",
             fields=F("C38117", "SWPA4030S220MT", "Sunlord", "basic", LOW,
                      "-40..125 C incl. self-heating (rec); about 20 mA, negligible self-heating",
                      Second_Choice="any 22 uH 4 x 4 mm shielded, Isat >= 0.6 A, 125 C"))
c(L2, "1", "MOT_SW_BK")
c(L2, "2", "MOT_FB_BK")
C("C39", "10uF 25V", (261.62, 345.44), "MOT_FB_BK", "GND")
C("C40", "10uF 25V", (271.78, 345.44), "MOT_FB_BK", "GND")
C("C37", "1uF 50V", (241.3, 363.22), "MOT_AVDD", "GND")
C("C38", "1uF 50V", (251.46, 363.22), "MOT_DVDD", "GND")
# control pins
R("R30", "10k", (340.36, 297.18), "MOT_AVDD", "MOT_DRVOFF")
Q3 = sch.add("Transistor_FET:2N7002", "Q3", "2N7002", (355.6, 304.8), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=F("C8545", "2N7002", "Changjiang (CJ)", "basic", REC, "TJ -55..150 C (rec)"))
c(Q3, "1", "FAN_EN")
c(Q3, "2", "GND")
c(Q3, "3", "MOT_DRVOFF")
R("R31", "10k", (340.36, 320.04), "FAN_PWM", "MOT_SPEED")
R("R32", "100k", (350.52, 320.04), "MOT_SPEED", "GND")
R("R33", "470", (340.36, 355.6), "MOT_FG", "FAN_TACH")
R("R34", "10k", (350.52, 355.6), "MOT_AVDD", "MOT_NFAULT")
# I2C isolator
R("R39", "4.7k", (340.36, 373.38), "MOT_AVDD", "MOT_SDA")
R("R40", "4.7k", (350.52, 373.38), "MOT_AVDD", "MOT_SCL")
Q4 = sch.add("Transistor_FET:2N7002", "Q4", "2N7002", (365.76, 381.0), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=F("C8545", "2N7002", "Changjiang (CJ)", "basic", REC, "TJ -55..150 C (rec)"))
c(Q4, "1", "MOT_AVDD")
c(Q4, "2", "MOT_SDA")
c(Q4, "3", "SDA")
Q5 = sch.add("Transistor_FET:2N7002", "Q5", "2N7002", (381.0, 381.0), footprint="Package_TO_SOT_SMD:SOT-23",
             fields=F("C8545", "2N7002", "Changjiang (CJ)", "basic", REC, "TJ -55..150 C (rec)"))
c(Q5, "1", "MOT_AVDD")
c(Q5, "2", "MOT_SCL")
c(Q5, "3", "SCL")
# motor terminal
J7 = sch.add("Connector_Generic:Conn_01x03", "J7", "MOTOR U V W", (391.16, 322.58),
             footprint="lib_power:PWR_Pluggable_MC-G-3.5-3P_Horizontal_withPlug",
             fields=F("C5160226", "15EDGRC-3.5-03P-14-00A(H)", "DEGSON", "extended", WEB,
                      "-40..105 C [WEB]; 8 A class (rec); plug 15EDGK-3.5-03P-14-00A(H) bought separately (BP-38)"))
c(J7, "1", "MOT_U")
c(J7, "2", "MOT_V")
c(J7, "3", "MOT_W")
sch.text("C30-C34 VM bulk + one 100 nF per VM pin group; C35 CP-VM 1 uF; C36 CPH-CPL 47 nF (>= 2 x VM); L2/C39/C40 buck",
         (238.76, 386.08))
sch.text("(22 uH, populated as TI requires even unused); C37 AVDD, C38 DVDD 1 uF. EP and all grounds to GND.",
         (238.76, 388.62))
sch.text("DRVOFF: 10 k up to AVDD, Q3 pulls it low while FAN_EN is high (FAN_EN low or Q3 open = bridge off).",
         (238.76, 393.7))
sch.text("SPEED/WAKE from FAN_PWM through 10 k (100 k down). BRAKE (active high), DIR, EXT_WD, EXT_CLK: 10 k to GND.",
         (238.76, 396.24))
sch.text("I2C via Q4/Q5 (gates on AVDD): an unpowered chip cannot load the bus. Default address 0x01 [WEB]. nFAULT:",
         (238.76, 398.78))
sch.text("open drain, 10 k to AVDD, test pad only (no free cable pin; faults also read over I2C). Pins 22-25, 36, 37, 39 NC;",
         (238.76, 401.32))
sch.text("38 SOX unused. PIN NUMBERS FROM WEB SEARCH SUMMARIES: CHECK AGAINST TI SLLSFI0 BEFORE ORDERING.",
         (238.76, 403.86))

# ============================================================================ test pads, holes
sch.text("TEST PADS (1.0 mm bare copper) AND THREE MOUNTING HOLES",
         (182.88, 411.48), size=1.8)
tps = [("TP1", "VBAT_SW"), ("TP2", "+12V_BOOST"), ("TP3", "TSTAT_A"), ("TP4", "+12V_FAN"), ("TP5", "FAN_EN"),
       ("TP6", "EFUSE_FLT"), ("TP7", "+3V3_SW"), ("TP8", "FAN_TACH"), ("TP9", "CART"), ("TP10", "NTC_EXH"),
       ("TP11", "MOT_AVDD"), ("TP12", "MOT_NFAULT"), ("TP13", "GND"), ("TP14", "GND"), ("TP15", "FAN_PWM")]
for i, (ref, net) in enumerate(tps):
    TP(ref, net, (187.96 + (i % 4) * 12.7, 419.1 + (i // 4) * 12.7))
for i in range(3):
    sch.add("Mechanical:MountingHole", f"H{i+1}", "M3", (292.1 + i * 10.16, 431.8),
            footprint="MountingHole:MountingHole_3.2mm_M3", in_bom=False)

left = sch.unconnected_pins()
if left:
    raise SystemExit(f"unconnected pins: {left}")
out = os.path.join(HERE, "power_board.kicad_sch")
sch.save(out)
print("wrote", out)
for n, nodes in sorted(sch.nets.items()):
    print(f"  {n:14s} {' '.join(r + '.' + p for r, p in nodes)}")
