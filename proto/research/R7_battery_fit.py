#!/usr/bin/env python3
"""R7: flat battery pack for the low grip head - fit, space and runtime checks.

Run:  python3 R7_battery_fit.py      (prints the tables, writes R7_battery_candidates.csv)

All lengths in mm, capacities in mAh, power in W, time in h.
Tags in the data: [web] seen in a search result on 28 Nov 2026 (site named in R7_search_log.txt),
[report] from an earlier project report, [recalled] from general knowledge (UNCONFIRMED),
[est] worked out here.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- the head (PROTO_BRIEF 10.1, 10.3) -------------------------------------------------
HEAD_ID = 77.0            # inside diameter at 80 mm outside, 1.5 mm wall [report: brief 10.3]
R_IN = HEAD_ID / 2
SPARE = 1.0               # pack corners at least 1 mm from the inside wall [task]
R_OK = R_IN - SPARE       # 37.5
LEAD_ZONE_LEN = 5.0       # leads leave the PCM end and turn up within 5 mm [est: 26 AWG, bend r about 3-4 mm]
LEAD_ZONE_HALF = 8.0      # leads leave within +/-8 mm of the pack's centre line [est, UNCONFIRMED]
POCKET_CLEAR = 0.5        # clearance per side between pack (max size) and locating ribs [est]

# ---- the duty (task text; brief 10.2) ----------------------------------------------------
P_LOW, P_MED, P_HIGH = 2.2, 3.6, 6.5     # W from the battery (prototype estimates) [report: task / brief]
USABLE = 0.70                            # runtime on 70 % of capacity [task]
COOK_H = 0.25                            # one cook = 15 min at Medium [task]
V_NOM = 3.7

# ---- candidates --------------------------------------------------------------------------
# L, W, T: the largest size the source gives, as the CAD envelope. incl_pcm: does L include the PCM?
C = [
    dict(id="B7-1", verdict="FIRST CHOICE (conditional: confirm max continuous discharge; firmware stop 55 C)",
         product="USE-104060-3K-PCBJST, 3.7 V 3000 mAh LiPo, 104060, PCM, JST PH 2-pin",
         maker="US Electronics Inc. (sheet possibly from cell maker Shenzhen Hysincere, UNCONFIRMED)",
         seller="Zoro (G322842637); DigiKey 3544-USE-104060-3K-PCBJST-ND is a marketplace listing with USD 350 flat shipping",
         link="https://www.zoro.com/us-electronics-3000-mah-li-po-battery-use-104060-3k-pcbjst/i/G322842637/",
         datasheet="https://media.digikey.com/pdf/Data%20Sheets/US%20Electronics%20PDFs/USE-104060-3KPCBJST.pdf",
         cap_typ=3000, cap_min=2950, v_nom=3.7, v_chg="4.20 +/-0.03 V (not a 4.35 V type)",
         L=62.0, W=40.5, T=10.0, incl_pcm="UNCONFIRMED (sheet gives max 62.0 x 40.5 x 10.0)",
         dims_basis="maximum values on the maker's sheet [web: DigiKey-hosted sheet]; DigiKey listing 62.0 x 40.5 x 10.0 (2.44 x 1.59 x 0.39 in) [web]; Zoro text '100x40x60' is a misprint [web]",
         mass_g="about 55 [web: sheet]",
         pcm_and_leads="PCM 'G3J + 2 x 8205' [web: sheet]; position and lead exit not seen: usually on the tab end (a 40.5 mm edge) [recalled, UNCONFIRMED]",
         leads="red and black, 26 AWG, about 153 mm [web: sheet]",
         plug="JST PH 2-pin (JST-PH-2P) [web: sheet]",
         polarity="red = + per colour [web: sheet colours]; which PH pin is red NOT stated in what was seen: meter it",
         charge="standard 0.2C = 600 mA CC to 4.20 V, CV to 0.02C; fast 0.5C = 1500 mA [web: sheet]",
         discharge="standard 0.2C = 600 mA to 3.0 V [web]; max continuous: value not legible (one reading 0.5C = 1.5 A) UNCONFIRMED",
         max_cont_A=None,
         pcm_trip="over-charge 4.28 V (release 4.08); over-discharge 3.0 V (release 3.0); over-current detect 0.08 V, trip 2 A to 5 A, delay 9 ms; short-circuit delay 320 us [web: sheet]",
         t_charge="0 to 45 C [web: sheet]", t_dis="-10 to 55 C [web: sheet]",
         price="USD 26.85 Zoro; USD 14.95 (1) / 13.65 (100) at DigiKey + USD 350 flat shipping (marketplace, one order per 30 days); Shijiaic 14.20; Dasenic 29.90 [web, snapshots]",
         stock="DigiKey about 1,315 (snapshot); Dasenic 2,410; another distributor 466 [web]; stock on the day UNCONFIRMED",
         sources="S1, S2, S4, S16, S26, S27, S30 in R7_search_log.txt"),
    dict(id="B7-2", verdict="ALTERNATE 1 (same pocket, 2 mm thinner, 2,500 mAh; no data sheet seen)",
         product="804060 3.7 V 2500 mAh LiPo with PCM, 50 mm leads, PH2.0 plug",
         maker="YDL (Dongguan Yilink)", seller="ydlbattery.com (maker shop)",
         link="https://ydlbattery.com/products/804060-2500mah-lithium-polymer-battery",
         datasheet="not seen (ask the seller)",
         cap_typ=2500, cap_min=2500, v_nom=3.7, v_chg="4.2 V [recalled, UNCONFIRMED]",
         L=62.0, W=40.0, T=8.0, incl_pcm="yes [web: listing says 8 x 40 x 62 mm including the protection board]",
         dims_basis="seller listing, no tolerance [web]",
         mass_g="about 45 [est by volume from B7-1], UNCONFIRMED",
         pcm_and_leads="PCM on one 40 mm end (inside the 62 mm) [web]; lead exit position UNCONFIRMED",
         leads="50 mm [web]; gauge UNCONFIRMED; may be too short to reach a connector in a D-space",
         plug="PH2.0 (JST PH compatible) [web]",
         polarity="not stated in what was seen: meter it",
         charge="standard 0.2C, max 0.5C [web]",
         discharge="not seen UNCONFIRMED", max_cont_A=None,
         pcm_trip="not seen UNCONFIRMED",
         t_charge="not seen (typical LiPo 0-45 C [web: other makers' sheets])",
         t_dis="not seen (typical LiPo -20 to 60 C [web: other makers' sheets])",
         price="not seen UNCONFIRMED", stock="not seen UNCONFIRMED", sources="S15, S28"),
    dict(id="B7-3", verdict="ALTERNATE 2 (same pocket with a 9-10 mm end spacer; 2,500 mAh; frees about 10 mm for parts)",
         product="104050 3.7 V 2500 mAh LiPo with PCM, JST PH2.0",
         maker="various (OpenELAB; UNIT Electronics '104050 B1')",
         seller="openelab.com; uelectronics.com (Mexico)",
         link="https://openelab.com/products/openelab-104050-2500mah-polymer-lithium-battery",
         datasheet="not seen",
         cap_typ=2500, cap_min=2500, v_nom=3.7, v_chg="4.2 V [recalled, UNCONFIRMED]",
         L=54.0, W=40.5, T=10.2, incl_pcm="L = 50 cell + about 4 for the PCM [est, UNCONFIRMED]",
         dims_basis="cell 10 x 40 x 50 [web: UNIT Electronics]; PCM allowance and maxima [est]",
         mass_g="about 46 [est], UNCONFIRMED",
         pcm_and_leads="PCM on a 40 mm end [recalled, UNCONFIRMED]", leads="not seen",
         plug="PH2.0 compatible [web]", polarity="not stated: meter it",
         charge="not seen", discharge="not seen; cut-off 3.0 V [web: UNIT]", max_cont_A=None,
         pcm_trip="cuts out at about 3.0 V [web]; current trip not seen",
         t_charge="not seen", t_dis="not seen", price="not seen", stock="not seen", sources="S13"),
    dict(id="B7-4", verdict="POSSIBLE, NOT RECOMMENDED (fits the circle; 50 mm width shrinks both D-spaces to 12.7 mm)",
         product="105050 3.7 V 3000 mAh LiPo with PCM, JST PH 2-pin (or 3-pin with NTC)",
         maker="various (DTP; Liter; ecocell / 99tech, AU)", seller="marketplace (eBay, desertcart, AU shops)",
         link="https://www.ufinebattery.com/products/3-7-v-3000mah-lithium-ion-battery-105050/",
         datasheet="maker pages only",
         cap_typ=3000, cap_min=3000, v_nom=3.7, v_chg="4.2 V [web]",
         L=52.0, W=50.5, T=10.2, incl_pcm="UNCONFIRMED", dims_basis="DTP105050 max 10.2 x 50.5 x 52 [web]",
         mass_g="47-54 [web]", pcm_and_leads="UNCONFIRMED", leads="UNCONFIRMED", plug="JST PH 2-pin or 3-pin [web]",
         polarity="varies [web]", charge="UNCONFIRMED",
         discharge="spread: 0.4C recommended / 0.8C max (one), 0.5-1C (another) [web]", max_cont_A=None,
         pcm_trip="one: 4.28 V / 2.4 V [web]", t_charge="UNCONFIRMED", t_dis="UNCONFIRMED",
         price="UNCONFIRMED", stock="UNCONFIRMED", sources="S8"),
    dict(id="B7-R1", verdict="REJECTED: footprint (needs about 80-85 mm inside)",
         product="Adafruit 328, 3.7 V 2500 mAh LiPo, PCM, JST PH", maker="Adafruit (cell maker not stated)",
         seller="Adafruit; Mouser; Jameco", link="https://www.adafruit.com/product/328", datasheet="Verical copy",
         cap_typ=2500, cap_min=2500, v_nom=3.7, v_chg="4.2 V [web]",
         L=60.0, W=50.0, T=7.3, incl_pcm="UNCONFIRMED",
         dims_basis="Adafruit 50 x 60 x 7.3; Verical sheet 47 x 61 x 6.7; Abra 51 x 65 x 8 [web]",
         mass_g="50 (Adafruit) / 43 / 52 [web]", pcm_and_leads="UNCONFIRMED", leads="UNCONFIRMED",
         plug="genuine JST PH 2-pin [web]", polarity="Adafruit convention [web: forum]",
         charge="UNCONFIRMED", discharge="cuts out at about 2.8 V [web]", max_cont_A=None,
         pcm_trip="UNCONFIRMED", t_charge="UNCONFIRMED", t_dis="UNCONFIRMED",
         price="USD 14.95 Mouser, 19.75 Jameco [web]", stock="UNCONFIRMED", sources="S6"),
    dict(id="B7-R2", verdict="REJECTED: footprint", product="PiShop 755060 3.7 V 3000 mAh, JST-PH2.0, 24 AWG 100 mm, PCM",
         maker="not stated", seller="PiShop.us", link="https://www.pishop.us/product/lithium-ion-polymer-battery-3-7v-3000mah/",
         datasheet="not seen", cap_typ=3000, cap_min=3000, v_nom=3.7, v_chg="4.2 V [recalled]",
         L=60.0, W=50.0, T=7.5, incl_pcm="no (cell size) [est]", dims_basis="model number 755060 [web]",
         mass_g="UNCONFIRMED", pcm_and_leads="UNCONFIRMED", leads="24 AWG, 100 mm [web]", plug="JST-PH2.0 [web]",
         polarity="UNCONFIRMED", charge="UNCONFIRMED", discharge="UNCONFIRMED", max_cont_A=None,
         pcm_trip="UNCONFIRMED", t_charge="UNCONFIRMED", t_dis="UNCONFIRMED", price="UNCONFIRMED",
         stock="UNCONFIRMED", sources="S26, S27"),
    dict(id="B7-R3", verdict="REJECTED: capacity (1,920 mAh) and bare wires; the documented 60 C fall-back",
         product="Jauch LP103450JH+PCM+PTC+2 WIRES 70MM", maker="Jauch Quartz", seller="DigiKey (13540136 / 21725044)",
         link="https://www.digikey.co.uk/en/products/detail/jauch-quartz/LP103450JH-PCM-PTC-2-WIRES-70MM/21725044",
         datasheet="https://www.jauch.com/downloadfile/66cedf5839843f10180fc6f4cdf848212/matd_246520_lp103450jhpcm2ic2_wires_70mm.pdf",
         cap_typ=1920, cap_min=1920, v_nom=3.7, v_chg="4.2 V [recalled]",
         L=54.0, W=34.5, T=10.5, incl_pcm="UNCONFIRMED",
         dims_basis="103450 class about 10 x 34 x 50 [report: K08]; exact Jauch drawing not seen",
         mass_g="about 35 [web]", pcm_and_leads="PCM + PTC; 2 bare wires 70 mm [web: part name]", leads="70 mm, bare",
         plug="none (would go into a push-in terminal)", polarity="red + (usual) UNCONFIRMED",
         charge="UNCONFIRMED", discharge="UNCONFIRMED", max_cont_A=None, pcm_trip="UNCONFIRMED",
         t_charge="UNCONFIRMED", t_dis="-20 to 60 C; storage -20 to 25 C [web: Jauch sheet]",
         price="UNCONFIRMED", stock="UNCONFIRMED", sources="S5, S19, S25"),
    dict(id="B7-R4", verdict="REJECTED: capacity; bare cell (aluminium can, the safer construction)",
         product="Panasonic NCA103450 prismatic Li-ion, aluminium-alloy can", maker="Panasonic",
         seller="pack builder needed (e.g. BatterySpace custom, UNCONFIRMED)",
         link="https://energy.panasonic.com/eu/business/products/lithium-ion/models/NCA103450", datasheet="Panasonic page",
         cap_typ=2350, cap_min=2270, v_nom=3.6, v_chg="4.2 V [recalled]",
         L=52.75, W=33.8, T=10.5, incl_pcm="no: 48.75 cell + about 4 for a PCM [est]",
         dims_basis="10.5 x 33.8 x 48.75 max, without tube, with bottom lead plate [web: Panasonic]",
         mass_g="38-40 [report: K08 class figure]", pcm_and_leads="none fitted", leads="none", plug="none",
         polarity="n/a", charge="UNCONFIRMED", discharge="UNCONFIRMED", max_cont_A=None, pcm_trip="n/a",
         t_charge="not seen", t_dis="not seen", price="UNCONFIRMED", stock="UNCONFIRMED", sources="S18"),
]


def fit(c):
    L, W = c["L"], c["W"]
    r_corner = 0.5 * math.hypot(L, W)
    r_lead = math.hypot(L / 2 + LEAD_ZONE_LEN, LEAD_ZONE_HALF)
    wp = W + 2 * POCKET_CLEAR
    lp = L + 2 * POCKET_CLEAR
    d_sag = R_IN - wp / 2
    d_chord = 2 * math.sqrt(max(R_IN ** 2 - (wp / 2) ** 2, 0))
    end_sag = R_IN - lp / 2
    min_id = 2 * (r_corner + SPARE)
    return dict(diag=2 * r_corner, corner_to_wall=R_IN - r_corner, lead_to_wall=R_IN - r_lead,
                fits=(r_corner <= R_OK and r_lead <= R_IN - 0.5), min_id=min_id,
                d_sagitta=d_sag, d_chord=d_chord, end_sagitta=end_sag)


def runtime(cap_mah, v_nom):
    e = cap_mah / 1000 * v_nom * USABLE
    return dict(wh_usable=e, low=e / P_LOW, med=e / P_MED, high=e / P_HIGH, cooks=e / (P_MED * COOK_H))


def main():
    print("Head inside diameter %.1f mm; pack corners must stay within r %.1f (1 mm spare)" % (HEAD_ID, R_OK))
    print("Lead zone: %.0f mm beyond the PCM end, within +/-%.0f mm of the centre line\n" % (LEAD_ZONE_LEN, LEAD_ZONE_HALF))
    hdr = "%-6s %5s %5s %5s %6s %7s %7s %5s %7s %6s %6s" % (
        "id", "L", "W", "T", "diag", "corner", "lead", "fits", "min ID", "D sag", "D chd")
    print(hdr)
    rows = []
    for c in C:
        f = fit(c)
        r = runtime(c["cap_min"], c["v_nom"])
        print("%-6s %5.1f %5.1f %5.1f %6.1f %7.2f %7.2f %5s %7.1f %6.1f %6.1f" % (
            c["id"], c["L"], c["W"], c["T"], f["diag"], f["corner_to_wall"], f["lead_to_wall"],
            "yes" if f["fits"] else "NO", f["min_id"], f["d_sagitta"], f["d_chord"]))
        rows.append((c, f, r))

    print("\nRuntime on 70 %% of the MINIMUM rated capacity at nominal voltage (Low %.1f / Med %.1f / High %.1f W)" % (
        P_LOW, P_MED, P_HIGH))
    print("%-6s %6s %7s %6s %6s %6s %8s" % ("id", "mAh", "Wh use", "Low h", "Med h", "High h", "cooks15"))
    for c, f, r in rows:
        print("%-6s %6d %7.2f %6.2f %6.2f %6.2f %8.1f" % (
            c["id"], c["cap_min"], r["wh_usable"], r["low"], r["med"], r["high"], r["cooks"]))
    r_typ = runtime(3000, 3.7)
    print("B7-1 at its typical 3000 mAh: Low %.2f h, Med %.2f h, High %.2f h, %.1f cooks" % (
        r_typ["low"], r_typ["med"], r_typ["high"], r_typ["cooks"]))

    print("\nBattery current (A) = P / V")
    for name, p in (("Low", P_LOW), ("Medium", P_MED), ("High", P_HIGH)):
        print("  %-6s %.1f W: %.2f A at 3.7 V, %.2f A at 3.3 V, %.2f A at 3.0 V" % (name, p, p / 3.7, p / 3.3, p / 3.0))
    print("  2.0 A is %.2fC of 3000 mAh and %.2fC of 2500 mAh" % (2.0 / 3.0, 2.0 / 2.5))
    print("  If B7-1 is limited to 0.5C (1.5 A): High at most %.1f W at 3.7 V, %.1f W at 3.3 V" % (1.5 * 3.7, 1.5 * 3.3))

    print("\nCharging from the head board (BQ24075: 0.89 A on a wall charger, about 0.41 A from a computer port) [report: DESIGN.md]")
    for cap in (3000, 2500):
        print("  %d mAh: 0.89 A = %.2fC, about %.1f h; 0.41 A = %.2fC, about %.1f h (x1.15 for the CV tail, est)" % (
            cap, 0.89 / (cap / 1000), cap / 890 * 1.15, 0.41 / (cap / 1000), cap / 410 * 1.15))

    print("\nPocket that takes B7-1, B7-2 and B7-3: %.1f x %.1f mm between ribs; 12.0 mm floor top to board underside" % (
        62.0 + 2 * POCKET_CLEAR, 40.5 + 2 * POCKET_CLEAR))
    print("  growth room above a 10.0 mm pack on a 0.5 mm pad: %.1f mm = %.0f %% (Jauch: up to 15 %%)" % (
        12.0 - 0.5 - 10.0, (12.0 - 0.5 - 10.0) / 10.0 * 100))
    print("  head lowering possible with the 8.0 mm pack (0.5 pad + 8.0 + 15 %%): %.1f mm" % (12.0 - (0.5 + 8.0 * 1.15)))
    print("  26 AWG leads 2 x 153 mm: %.0f mOhm, %.0f mV and %.2f W at 2.0 A (26 AWG 133.9 mOhm/m [recalled])" % (
        2 * 0.153 * 133.9, 2 * 0.153 * 133.9 * 2.0, 2 * 0.153 * 0.1339 * 4.0))

    cols = ["id", "verdict", "product", "maker", "seller", "link", "datasheet", "cap_typ_mAh", "cap_min_mAh",
            "nominal_V", "charge_voltage", "L_mm", "W_mm", "T_mm", "L_includes_PCM", "dims_basis_and_tolerance",
            "diagonal_mm", "corner_to_77mm_wall_mm", "fits_77_ID_with_1mm", "min_head_ID_mm",
            "D_space_sagitta_mm", "mass_g", "PCM_position_and_lead_exit", "leads", "plug", "polarity",
            "charge_rating", "discharge_rating", "PCM_trip_values", "charge_temp", "discharge_temp",
            "price", "stock", "runtime_low_h", "runtime_med_h", "runtime_high_h", "cooks_15min_med", "sources"]
    with open(os.path.join(HERE, "R7_battery_candidates.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for c, f, r in rows:
            w.writerow([c["id"], c["verdict"], c["product"], c["maker"], c["seller"], c["link"], c["datasheet"],
                        c["cap_typ"], c["cap_min"], c["v_nom"], c["v_chg"], c["L"], c["W"], c["T"], c["incl_pcm"],
                        c["dims_basis"], "%.1f" % f["diag"], "%.2f" % f["corner_to_wall"],
                        "yes" if f["fits"] else "no", "%.1f" % f["min_id"], "%.1f" % f["d_sagitta"],
                        c["mass_g"], c["pcm_and_leads"], c["leads"], c["plug"], c["polarity"], c["charge"],
                        c["discharge"], c["pcm_trip"], c["t_charge"], c["t_dis"], c["price"], c["stock"],
                        "%.2f" % r["low"], "%.2f" % r["med"], "%.2f" % r["high"], "%.1f" % r["cooks"],
                        c["sources"] + " (R7_search_log.txt)"])
    print("\nwrote R7_battery_candidates.csv")


if __name__ == "__main__":
    main()
