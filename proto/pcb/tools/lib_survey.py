#!/usr/bin/env python3
"""Survey the installed KiCad libraries for the parts P1's boards are likely to use.

    python3 lib_survey.py            (host or chroot; plain Python 3)

For each part role: which symbols match, each symbol's default footprint, which footprints
match, and whether each footprint's 3D model file is really shipped (KiCad 9.0.7 names some
models it does not ship). Writes proto/pcb/lib/library_survey.json and prints a Markdown table
for TOOLING.md. Nothing here says a part is right for P1: it says what is drawn already.
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SHARE = "/usr/share/kicad" if os.path.isdir("/usr/share/kicad/symbols") else "/opt/kicad9-root/usr/share/kicad"
PROJECT_PRETTY = os.path.join(HERE, "..", "lib", "panhalo_p1.pretty")

# role, symbol name patterns (regex on "Lib:Name"), footprint patterns (regex on "Lib:Name"), note
ROLES = [
    ("MCU module ESP32-C3-MINI-1 (and -1U)", [r"ESP32-C3-MINI"], [r"ESP32-C3-MINI"],
     "first choice in the brief; smaller than WROOM-02"),
    ("MCU module ESP32-C3-WROOM-02 (and -02U)", [r"^RF_Module:ESP32-C3-WROOM-02"], [r"^RF_Module:ESP32-C3-WROOM-02"], ""),
    ("MCU chip ESP32-C3 (bare, for reference)", [r"^MCU_Espressif:ESP32-C3$"], [r"QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm$"], ""),
    ("USB-C 16-pin receptacle", [r"^Connector:USB_C_Receptacle_USB2.0_16P$"],
     [r"^Connector_USB:USB_C_Receptacle_(HRO_TYPE-C-31-M-12|GCT_USB4105.*16P.*|G-Switch_GT-USB-7010ASV|XKB_U262-16XN-4BVC11|Palconn_UTC16-G|JAE_DX07S016JA1R1500|Amphenol_12401610E4-2A)$"], ""),
    ("Single-cell charger, power path (BQ24075 family)", [r"^Battery_Management:BQ2407[2-9]RGT$"], [r"^Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.6x1.6mm$"], ""),
    ("Single-cell charger, simple linear (TP4056, MCP73831)", [r"^Battery_Management:(TP4056-42-ESOP8|MCP73831-2-OT)$"], [], ""),
    ("Cell protection IC (DW01A, BQ297xx)", [r"^Battery_Management:(DW01A|BQ297xy)$"], [], ""),
    ("Protection dual N-MOSFET (FS8205A, TSSOP-8)", [r"FS8205", r"^Transistor_FET:Q_Dual_NMOS_S1G1D2S2G2D1$"],
     [r"^Package_SO:TSSOP-8_4.4x3mm_P0.65mm$"], "generic dual-FET symbols do not have the FS8205A's common-drain pinout"),
    ("Protection single chip with FET (XB8089D)", [r"XB8089"], [], ""),
    ("3.3 V buck-boost (TPS6300x, TPS6303x, TPS6306x)", [r"^Regulator_Switching:TPS630(0[0-2]|3[01]DSK|6[01])$"], [], ""),
    ("3.3 V buck-boost TPS63020 / TPS63802", [r"TPS6302", r"TPS6380"], [], ""),
    ("12 V boost, 1 A out (TPS61088 / TPS61089)", [r"^Regulator_Switching:TPS6108[89]1?$", r"TPS61088"], [], ""),
    ("5 V boost TPS61022 (V2 production part)", [r"^Converter_DCDC:TPS61022$"], [], ""),
    ("Small boost MT3608 (too weak for 12 V 1 A)", [r"^Regulator_Switching:MT3608$"], [], ""),
    ("4-pin fan header (PWM + tach)", [r"^Motor:Fan_4pin$", r"^Motor:Fan_CPU_4pin$"],
     [r"^Connector:FanPinHeader_1x04_P2.54mm_Vertical$", r"^Connector_Molex:Molex_KK-254_AE-6410-04A_1x04_P2.54mm_Vertical$"], ""),
    ("Pluggable screw terminal header, 5.08 mm (Phoenix MSTBA class)", [r"^Connector:Screw_Terminal_01x02$", r"^Connector_Generic:Conn_01x02$"],
     [r"^Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_[24]-G-5,08_1x0[24]_P5.08mm_Horizontal$",
      r"^Connector_Phoenix_MSTB:PhoenixContact_MSTBVA_2,5_[24]-G-5,08_1x0[24]_P5.08mm_Vertical$"], ""),
    ("Pluggable screw terminal header, 3.81 mm (Phoenix MC 1,5 class)", [],
     [r"^Connector_Phoenix_MC:PhoenixContact_MC_1,5_[24]-G-3.81_1x0[24]_P3.81mm_Horizontal$",
      r"^Connector_Phoenix_MC:PhoenixContact_MCV_1,5_[24]-G-3.81_1x0[24]_P3.81mm_Vertical$"], ""),
    ("JST PH (2.0 mm)", [], [r"^Connector_JST:JST_PH_(B2B-PH-K|S2B-PH-K|B2B-PH-SM4-TB|S2B-PH-SM4-TB|B3B-PH-K|S3B-PH-K)_.*$"], ""),
    ("JST XH (2.5 mm): probes, board-to-board cable", [],
     [r"^Connector_JST:JST_XH_(B2B-XH-A|S2B-XH-A|B4B-XH-A|B10B-XH-A|S10B-XH-A)_.*$"], ""),
    ("Tactile switch", [r"^Switch:SW_Push$"],
     [r"^Button_Switch_SMD:(SW_Push_1P1T_XKB_TS-1187A|SW_SPST_TL3342|SW_SPST_PTS645|SW_Push_1P1T_NO_CK_KMR2|SW_SPST_B3U-1000P|SW_SPST_EVQP0)$",
      r"^Button_Switch_THT:SW_PUSH_6mm$"], ""),
    ("Addressable LED (WS2812B, SK6812, 2020 sizes)", [r"^LED:(WS2812B|WS2812B-2020|SK6812|SK6812MINI)$"],
     [r"^LED_SMD:LED_(WS2812B_PLCC4_5.0x5.0mm_P3.2mm|WS2812B-2020_PLCC4_2.0x2.0mm|SK6812MINI_PLCC4_3.5x3.5mm_P1.75mm|SK6812_PLCC4_5.0x5.0mm_P3.2mm)$"], ""),
    ("Plain LED, SMD (0603, 0805, side view)", [r"^Device:LED$"],
     [r"^LED_SMD:LED_(0603_1608Metric|0805_2012Metric)$", r"^LED_SMD:LED_.*(Side|SideView|_Horizontal).*$"], ""),
    ("NTC thermistor (on-board) and NTC probe input", [r"^Device:Thermistor_NTC$"], [r"^Resistor_SMD:R_0603_1608Metric$"], ""),
    ("Reverse-polarity / load-switch P-MOSFET", [r"^Transistor_FET:(AO3401A|DMP3013SFV|DMP3099L)$"], [], ""),
    ("USB ESD protection", [r"^Power_Protection:(USBLC6-2SC6|USBLC6-2P6)$"], [], ""),
    ("Hall switch (cartridge-presence fallback)", [r"^Sensor_Magnetic:(DRV5033AJxDBZ|AH1806-W)$"], [], ""),
    ("Reed switch input", [r"^Switch:SW_Reed$"], [], "the reed sensor is off-board; it lands in a screw terminal"),
    ("Power inductors for the boosts", [r"^Device:L$"],
     [r"^Inductor_SMD:L_(Bourns_SRP1038C|Bourns_SRP7028A|Bourns_SRP6060FA|Sunlord_MWSA0518_5.4x5.2mm|Wuerth_HCI-1050|Wuerth_HCI-7040|Bourns-SRN6045)$"], ""),
    ("Fuse, SMD", [r"^Device:Fuse$"], [r"^Fuse:Fuse_(1206_3216Metric|1812_4532Metric)$"], ""),
    ("LDO 3.3 V (fallback, not over the whole cell range)", [r"^Regulator_Linear:(ME6211C33M5|AP2112K-3.3|XC6206PxxxMR|RT9080-33GJ5)$"], [], ""),
]


def load_symbols():
    syms = {}
    for f in glob.glob(os.path.join(SHARE, "symbols", "*.kicad_sym")):
        lib = os.path.basename(f)[:-10]
        text = open(f, encoding="utf-8").read()
        # top-level symbols are one tab in; their Footprint property follows
        for m in re.finditer(r'^\t\(symbol "([^"]+)"(.*?)^\t\)', text, re.S | re.M):
            name, body = m.group(1), m.group(2)
            fp = re.search(r'\(property "Footprint" "([^"]*)"', body)
            ext = re.search(r'\(extends "([^"]+)"', body)
            syms[f"{lib}:{name}"] = {"footprint": fp.group(1) if fp else "", "extends": ext.group(1) if ext else ""}
    return syms


def load_footprints():
    fps = {}
    for d in glob.glob(os.path.join(SHARE, "footprints", "*.pretty")):
        lib = os.path.basename(d)[:-7]
        for f in os.listdir(d):
            if f.endswith(".kicad_mod"):
                fps[f"{lib}:{f[:-10]}"] = os.path.join(d, f)
    for f in glob.glob(os.path.join(PROJECT_PRETTY, "*.kicad_mod")):
        fps["panhalo_p1:" + os.path.basename(f)[:-10]] = f
    return fps


def model_state(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r'\(model "([^"]+)"', text)
    if not m:
        return "no model named"
    p = m.group(1).replace("${KICAD9_3DMODEL_DIR}", os.path.join(SHARE, "3dmodels"))
    p = p.replace("${KIPRJMOD}", os.path.join(HERE, "..", "_flow_test"))
    if os.path.isfile(p):
        return "model shipped"
    alt = os.path.splitext(p)[0] + ".wrl"
    return "only a .wrl model (no STEP)" if os.path.isfile(alt) else "model named but NOT shipped"


def main():
    syms, fps = load_symbols(), load_footprints()
    out = []
    for role, spats, fpats, note in ROLES:
        found_s = []
        for k, v in sorted(syms.items()):
            if any(re.search(p, k) for p in spats):
                fpn = v["footprint"] or (syms.get(k.split(":")[0] + ":" + v["extends"], {}).get("footprint", "") if v["extends"] else "")
                found_s.append({"symbol": k, "default_footprint": fpn,
                                "footprint_exists": bool(fpn) and fpn in fps,
                                "model": model_state(fps[fpn]) if fpn in fps else ""})
        found_f = [{"footprint": k, "model": model_state(p)} for k, p in sorted(fps.items())
                   if any(re.search(x, k) for x in fpats)]
        out.append({"role": role, "symbols": found_s, "footprints": found_f, "note": note})
    dst = os.path.join(HERE, "..", "lib", "library_survey.json")
    json.dump({"kicad_share": SHARE, "symbols_indexed": len(syms), "footprints_indexed": len(fps), "roles": out},
              open(dst, "w"), indent=1)
    print(f"{len(syms)} symbols and {len(fps)} footprints indexed -> {os.path.abspath(dst)}\n")
    print("| Part role | Symbols found (default footprint; 3D model) | Other footprints found (3D model) |")
    print("|---|---|---|")
    for r in out:
        s = "; ".join(f"{x['symbol']} ({x['default_footprint'] or 'no default footprint'}"
                      f"{'; ' + x['model'] if x['model'] else ''})" for x in r["symbols"]) or "**none**"
        f = "; ".join(f"{x['footprint']} ({x['model']})" for x in r["footprints"]) or ("**none**" if r["footprints"] == [] else "")
        print(f"| {r['role']} | {s} | {f} |")


if __name__ == "__main__":
    main()
