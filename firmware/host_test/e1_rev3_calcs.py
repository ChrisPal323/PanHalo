#!/usr/bin/env python3
"""Reproducible numbers for docs/electronics.md revision 3 (firmware 0.4, lead decisions 12.1).

1. NTC test-plug resistors for the cell step-up thresholds (52 C on, 48 C off) and
   for the charge-window checks, on a 10 k / B3950 NTC (the curve the firmware's
   default calibration and the desktop harness use), rounded to E96 (1 %) values.
2. Head and deck-board dissipation at each B7 operating point for the revised split
   (lead 12.1 item 5: boost, switch and driver out of the head; head at most 0.3 W at
   Medium, filter due included, and 0.6 W at High), with the first split for comparison.
3. Head (cell) steady states in still air, and the S1 dummy-cell test as restated
   (0.3 W heater, step-up by hand at 52 C).
4. Flex (or wire) for the battery rail: copper, voltage drop, loss, heat conducted
   into the head.
5. Charge time from a cool and from a warm start with the 38/36 C fold-back.

Run: python3 firmware/host_test/e1_rev3_calcs.py   (standard library only)
Every number is an estimate; the inputs are stated below with their tags.
"""
import math

R0, T0, B = 10000.0, 298.15, 3950.0


def r_of_t(t_c):
    """NTC resistance (ohm) at t_c on the plain B3950 curve."""
    return R0 * math.exp(B * (1.0 / (t_c + 273.15) - 1.0 / T0))


def t_of_r(r):
    """Temperature (C) that the firmware reads for a fixed resistor r."""
    return 1.0 / (1.0 / T0 + math.log(r / R0) / B) - 273.15


E96 = [100, 102, 105, 107, 110, 113, 115, 118, 121, 124, 127, 130, 133, 137, 140, 143, 147, 150,
       154, 158, 162, 165, 169, 174, 178, 182, 187, 191, 196, 200, 205, 210, 215, 221, 226, 232,
       237, 243, 249, 255, 261, 267, 274, 280, 287, 294, 301, 309, 316, 324, 332, 340, 348, 357,
       365, 374, 383, 392, 402, 412, 422, 432, 442, 453, 464, 475, 487, 499, 511, 523, 536, 549,
       562, 576, 590, 604, 619, 634, 649, 665, 681, 698, 715, 732, 750, 768, 787, 806, 825, 845,
       866, 887, 909, 931, 953, 976]


def e96_neighbours(r):
    dec = 10 ** math.floor(math.log10(r) - 2)
    vals = sorted(v * dec * m for v in E96 for m in (1, 10))
    lo = max(v for v in vals if v <= r)
    hi = min(v for v in vals if v >= r)
    return lo, hi


def e96_nearest(r):
    lo, hi = e96_neighbours(r)
    return lo if (r - lo) <= (hi - r) else hi


def ntc_section():
    print("== 1. NTC test plug, 10 k B3950 (firmware default curve) ==")
    print("Exact thresholds (demonstration only: a plug AT a threshold may go either way):")
    for t in (52.0, 48.0, 43.0, 5.0):
        r = r_of_t(t)
        lo, hi = e96_neighbours(r)
        n = e96_nearest(r)
        print(f"  {t:5.1f} C -> {r:8.0f} ohm; E96 neighbours {lo:.0f} ({t_of_r(lo):.2f} C) / "
              f"{hi:.0f} ({t_of_r(hi):.2f} C); nearest {n:.0f} ohm = {t_of_r(n):.2f} C")
    print("Pass/fail plugs (about 1.5 K or more from each threshold they test):")
    picks = [(3160.0, "J5: above 52 C step-up, below 55 C abort"),
             (4120.0, "J5: below 48 C release (and above the 43 C charge limit)"),
             (3900.0, "existing plug: charge window hot side (above 43 C, below 48 C)"),
             (33000.0, "existing plug: charge window cold side (below 5 C)"),
             (2200.0, "existing plug: 63.5 C (35E profile: CELL_HOT, not a charge-window check)"),
             (5230.0, "J5 on USB: fold-back on (above 38 C, below the 41 C restart / 43 C stop)"),
             (5900.0, "J5 on USB: inside the 36-38 C fold-back hysteresis band")]
    for r, why in picks:
        print(f"  {r:8.0f} ohm -> {t_of_r(r):6.2f} C   {why}")
    # Sensitivity: 1 % plug + 1 % pull-up ~ 2 % ratio error -> kelvin at 52 C
    t = 52.0
    dlnr_dt = -B / (t + 273.15) ** 2
    print(f"  sensitivity at 52 C: {100 * dlnr_dt:.2f} %/K, so a 2 % resistor ratio error = "
          f"{0.02 / abs(dlnr_dt):.2f} K")



# ---- 2. Head and deck dissipation (est.) ------------------------------------------------------
# B7 rows (docs/electronics.md B7, from analysis/spec_v2/v3_spec_sizing.py, D3 basis):
#   name, fan W (at the driver input, 5 V), load W (= fan + 0.12 W aux), cell W (= load / 0.90)
B7 = [("LOW 3.0 L/s", 1.45, 1.57, 1.74),
      ("MEDIUM 3.65 L/s (set-point)", 2.10, 2.22, 2.47),
      ("MEDIUM 4.0 L/s", 2.50, 2.62, 2.91),
      ("HIGH 6.0 L/s", 5.85, 5.97, 6.63),
      ("MEDIUM 3.65, filter due", 3.02, 3.14, 3.49),
      ("MEDIUM 4.0, filter due", 3.58, 3.70, 4.11),
      ("HIGH, filter due (8 W limit)", 8.00, 8.12, 9.02)]
V_CELL = 3.6          # B7 basis
AUX_W = 0.12          # MCU, LEDs, sensing: in the head (B7 allowance; generous)
R_PACK = 0.055        # ohm: 30Q DC resistance about 0.035 [recalled] + protection FETs 0.010 +
                      # fuse 0.005 + pack connector 0.005 [recalled / unverified]
R_HEADSW = 0.008      # ohm: battery-rail P-MOSFET switch in the head (proposed), at -2.5 V gate [unverified]
R_CONN = 0.010        # ohm per net at the flex's head end: 2 contacts in parallel of about 20 mOhm [recalled]
R_LOADSW_5V = 0.05    # ohm: first split only, load switch on the 5 V rail in the head [unverified]
DRIVER_LOSS = 0.12    # driver loss as a share of fan input power [unverified]
HEAD_FLEX_SHARE = 1.0 / 3.0   # share of the flex length inside the head (side channel past the cell)


def flex_r(width_mm=3.0, oz=1.0, length_mm=60.0, t_c=60.0):
    """One conductor's resistance (ohm)."""
    rho = 1.72e-8 * (1 + 0.0039 * (t_c - 20.0))
    return rho * (length_mm * 1e-3) / (width_mm * 1e-3 * 35e-6 * oz)


R_FLEX_LOOP = 2 * flex_r()    # battery rail + return


def split(fan_w, load_w, cell_w):
    i = cell_w / V_CELL
    conduction = i ** 2 * (R_PACK + R_HEADSW + 2 * R_CONN + R_FLEX_LOOP)
    path_total = cell_w - load_w              # B7's 90 % covers boost and path together
    boost = max(path_total - conduction, 0.0)
    boost = max(boost, 0.06 * load_w)         # a 5 V boost is not better than about 94 % [recalled]
    head = AUX_W + i ** 2 * (R_PACK + R_HEADSW + 2 * R_CONN + R_FLEX_LOOP * HEAD_FLEX_SHARE)
    deck = boost + fan_w * DRIVER_LOSS + i ** 2 * R_FLEX_LOOP * (1 - HEAD_FLEX_SHARE)
    first_split = path_total + AUX_W + i ** 2 * R_PACK + (fan_w / 5.0) ** 2 * R_LOADSW_5V  # rev 3 first table
    return i, head, deck, first_split


def head_section():
    print("\n== 2. Head and deck-board dissipation (est.), revised split (lead 12.1 item 5) ==")
    print(f"  head = aux {AUX_W} W + I^2 x (pack {R_PACK * 1e3:.0f} + head switch {R_HEADSW * 1e3:.0f} + "
          f"connector 2 x {R_CONN * 1e3:.0f} + 1/3 of flex loop {R_FLEX_LOOP * 1e3:.1f} mOhm)")
    print("  deck = boost loss + driver loss (12 % of fan W) + 2/3 of the flex loss;"
          " limits: head 0.3 W at Medium (filter due included), 0.6 W at High")
    print(f"  {'mode':32s} {'cell A':>6s} {'head W':>7s} {'deck W':>7s} {'first split head W':>19s}")
    out = {}
    for name, fan_w, load_w, cell_w in B7:
        i, head, deck, first = split(fan_w, load_w, cell_w)
        out[name] = head
        print(f"  {name:32s} {i:6.2f} {head:7.2f} {deck:7.2f} {first:19.2f}")
    return out


# ---- 3. Cell / dummy-cell temperature, first-order (est.) ------------------------------------
# Knob (head) with cell: heat capacity 110 J/K; knob to air 0.09 W/K (research/K09, transient
# model s3, fan-off natural convection). With the pocket air moving at up to 0.8 m/s
# (exterior_results.md) the conductance is likely higher; 0.18 W/K is shown as a bracket.
# Pocket air round the head, still air, 25 C room (lead 12.1): LOW 54, MEDIUM 47, HIGH 40 C.
C_HEAD = 110.0
POCKET = {"LOW": 54.0, "MEDIUM": 47.0, "HIGH": 40.0}
G_SET = (0.09, 0.18)
UP = {"LOW": "MEDIUM", "MEDIUM": "HIGH", "HIGH": "HIGH"}


def simulate(speed, heat_w_of, g, minutes, t0=25.0, stepup=True, on=52.0, off=48.0, dt=1.0):
    """Lumped head, pocket reached at once. Returns (final T, max T, minute of first step-up or None)."""
    t, run, tmax, first = t0, speed, t0, None
    stepped = False
    for k in range(int(minutes * 60 / dt)):
        if stepup:
            if not stepped and t > on:
                stepped, run = True, UP[speed]
                if first is None:
                    first = k * dt / 60.0
            elif stepped and t < off:
                stepped, run = False, speed
        q = heat_w_of(run)
        t += dt * (g * (POCKET[run] - t) + q) / C_HEAD
        tmax = max(tmax, t)
    return t, tmax, first


def cell_section(head_w):
    hw = {"LOW": head_w["LOW 3.0 L/s"], "MEDIUM": head_w["MEDIUM 3.65 L/s (set-point)"],
          "HIGH": head_w["HIGH 6.0 L/s"]}
    print("\n== 3a. Production head steady state, still air = pocket + head W / G (revised split, clean) ==")
    for g in G_SET:
        row = ", ".join(f"{sp} {POCKET[sp] + hw[sp] / g:.1f}" for sp in ("LOW", "MEDIUM", "HIGH"))
        row2 = ", ".join(f"{sp} {POCKET[sp] + (0.3 if sp != 'HIGH' else 0.6) / g:.1f}" for sp in ("LOW", "MEDIUM", "HIGH"))
        print(f"  G {g:.2f} W/K: estimated head W -> {row}")
        print(f"             at the limits (0.3 W, High 0.6 W) -> {row2}")
    print("  head W used:", {k: round(v, 2) for k, v in hw.items()})
    print("\n== 3b. S1 as restated: dummy cell + 0.3 W heater, still air, from 25 C ==")
    heater = lambda sp: 0.30
    for g in G_SET:
        t20, _, _ = simulate("MEDIUM", heater, g, 20, stepup=False)
        print(f"  G {g:.2f} W/K: 20 min MEDIUM {t20:.1f} C (limit 48, margin {48 - t20:.1f} K)")
        for sp in ("LOW", "MEDIUM", "HIGH"):
            t60, tmax, first = simulate(sp, heater, g, 60, stepup=True)
            t60n, _, _ = simulate(sp, heater, g, 60, stepup=False)
            fs = f"step-up at {first:.0f} min" if first is not None else "no step-up"
            print(f"     60 min {sp:6s} with step-up: end {t60:.1f}, max {tmax:.1f} C ({fs}; limit 55, margin {55 - tmax:.1f} K)"
                  f" | without step-up: {t60n:.1f} C")
    print("  (a hand reaction of up to 1 min adds about 0.1-0.3 K; the heater is 0.3 W at every speed)")


def heater_section():
    print("\n== 3c. S1 heater resistor ==")
    for v in (5.0, 4.95):
        for r in (82.0, 82.5, 83.3):
            print(f"  {r:5.1f} ohm at {v:.2f} V: {v * v / r:.3f} W, {1000 * v / r:.1f} mA")


# ---- 4. Battery rail through the neck ----------------------------------------------------------
def flex_section():
    print("\n== 4. Battery rail through the neck: 60 mm, 2.6 A worst case, conductor at 60 C ==")
    k_cu = 390.0
    for label, area_mm2, r1 in [
            ("flex 1 oz, 3.0 mm traces", 3.0 * 0.035, flex_r(3.0, 1.0)),
            ("flex 2 oz, 1.5 mm traces", 1.5 * 0.070, flex_r(1.5, 2.0)),
            ("flex 1 oz, 1.5 mm traces", 1.5 * 0.035, flex_r(1.5, 1.0)),
            ("22 AWG wire pair", 0.326, 0.0529 * 0.060 * (1 + 0.0039 * 40)),
            ("24 AWG wire pair", 0.205, 0.0842 * 0.060 * (1 + 0.0039 * 40))]:
        loop = 2 * r1
        g = k_cu * 2 * area_mm2 * 1e-6 / 0.060
        print(f"  {label:26s} loop {loop * 1e3:5.1f} mOhm, drop {2.6 * loop * 1e3:4.0f} mV / loss {2.6 ** 2 * loop:.3f} W "
              f"at 2.6 A, {0.69 ** 2 * loop * 1e3:.1f} mW at Medium; copper G {g * 1e3:.1f} mW/K "
              f"-> {g * 30:.3f} W into the head per 30 K deck-to-head difference")
    # IPC-2221 width for 2.6 A, 10 K rise (internal-layer constant as a flex proxy, and external)
    for k, lab in ((0.024, "internal-layer rule (flex proxy)"), (0.048, "external-layer rule")):
        a_mil2 = (2.6 / (k * 10 ** 0.44)) ** (1 / 0.725)
        print(f"  IPC-2221 {lab}: {a_mil2:.0f} mil2 -> {a_mil2 / 1.37 * 0.0254:.2f} mm at 1 oz for 10 K rise at 2.6 A")
    print("  neck conductance (K09): 25 mW/K")


# ---- 5. Charge time with the fold-back (est.) --------------------------------------------------
def charge_sim(t0, g, i_full=1.0, i_fold=0.5, ah=3.0, room=25.0, vin=5.0, fold=True):
    """Lid off the pan, fan off, still room air. Linear charger heat (vin - vbat) * I plus pack I2R
    plus 0.05 W idle, all in the head. Empty to full: CC to 85 % of 3.0 Ah, then a CV tail of
    0.75 h, which gives B7's 3.3 h at 1.0 A; the fold-back and the window act on the CC part
    only (est.)."""
    t, q, time_s, fold_on, wait = t0, 0.0, 0.0, False, t0 > 43.0
    t_wait_end, tmax_ch = None, 0.0
    while q < 0.85 * ah:
        if wait and 7.0 <= t <= 41.0:
            wait, t_wait_end = False, time_s
        if not wait and (t > 43.0 or t < 5.0):
            wait = True
        if fold:
            fold_on = (t >= 36.0) if fold_on else (t > 38.0)
        i = 0.0 if wait else (i_fold if fold_on else i_full)
        vbat = 3.6 + 0.5 * q / ah
        heat = (vin - vbat) * i + i * i * R_PACK + 0.05
        t += 10.0 * (g * (room - t) + heat) / C_HEAD
        q += i * 10.0 / 3600.0
        time_s += 10.0
        if i > 0:
            tmax_ch = max(tmax_ch, t)
    return (time_s / 3600.0 + 0.75, (t_wait_end or 0.0) / 60.0, tmax_ch)


def charge_section():
    print("\n== 5. Charge time, empty to full, 1.0 A, fold-back 0.5 A above 38 C (release 36 C) ==")
    for g, room in ((0.09, 25.0), (0.18, 25.0), (0.09, 30.0)):
        print(f"  G {g:.2f} W/K, fan off, still room air {room:.0f} C: steady head at 1.0 A about "
              f"{room + ((5.0 - 3.8) * 1.0 + 0.055 + 0.05) / g:.1f} C, at 0.5 A about {room + ((5.0 - 3.8) * 0.5 + 0.014 + 0.05) / g:.1f} C")
        for t0, lab in ((25.0, "cool start 25 C"), (50.0, "warm start 50 C (after cooking)")):
            h, wait, tm = charge_sim(t0, g, room=room)
            h0, w0, tm0 = charge_sim(t0, g, room=room, fold=False)
            print(f"    {lab:32s}: {h:.1f} h (waiting {wait:.0f} min), max cell while charging {tm:.1f} C"
                  f" | without fold-back {h0:.1f} h, max {tm0:.1f} C")
    print("  (without fold-back a cell that passes 43 C while charging stops and waits again: the hysteresis cycle)")



# ==============================================================================================
# REVISION 4: fan board at the foot of the neck (CAD study C1/C2), new fan powers (1-D model
# v2_fix: fan 1.60 / 2.77 / 6.58 W, cell 1.91 / 3.21 / 7.44 W at Low / Medium / High;
# 8 W limit), and a head heat balance that includes the drum roof (lead request, rev 4).
# ==============================================================================================
SPEEDS4 = ["LOW", "MEDIUM", "HIGH", "LIMIT8W"]
FAN4 = {"LOW": 1.60, "MEDIUM": 2.77, "HIGH": 6.58, "LIMIT8W": 8.00}       # W at the driver input
CELLW4 = {"LOW": 1.91, "MEDIUM": 3.21, "HIGH": 7.44, "LIMIT8W": 9.02}     # W from the cell (1-D model; 8 W: B7 basis)
VCELL4 = {"LOW": 3.6, "MEDIUM": 3.6, "HIGH": 3.6, "LIMIT8W": 3.5}
EXH4 = {"LOW": 80.0, "MEDIUM": 72.0, "HIGH": 62.5, "LIMIT8W": 62.5}       # exhaust C, 1-D model (8 W: High)
BOOST_ETA = {"LOW": 0.93, "MEDIUM": 0.93, "HIGH": 0.91, "LIMIT8W": 0.89}  # TPS61022 class, 3.5-3.6 V in, 5 V out [recalled]
DRV_SHARE = (0.06, 0.10, 0.12)     # driver loss as a share of fan input power: low / central / high [unverified]
MOTOR_SHARE = (0.20, 0.27, 0.35)   # motor (copper + iron) loss share of the motor's input [unverified]
R_SHUNT = 0.020


def board4(sp, k=1):
    fan = FAN4[sp]
    boost = fan * (1.0 / BOOST_ETA[sp] - 1.0)
    drv = fan * DRV_SHARE[k]
    shunt = (fan / 5.0) ** 2 * R_SHUNT
    motor = (fan - drv) * MOTOR_SHARE[k]
    return boost, drv, shunt, boost + drv + shunt, motor


def head_q4(sp, r_pack=0.055, r_sw=0.008, r_joint=0.002, r_flex_half=0.0053, aux=0.12):
    i = CELLW4[sp] / VCELL4[sp]
    return i, aux + i * i * (r_pack + r_sw + r_joint + r_flex_half), i * i * 0.035


# --- the air and surfaces round the head -------------------------------------------------------
# Exterior CFD (analysis/cfd/fix, cases fix_a30_*): drum, neck and head adiabatic, no radiation.
# Adiabatic-wall air next to the head top / side / underside (C) at its exhaust temperature:
CFD_ADIA = {"LOW": (75.0, 52.3, 54.3, 54.5), "MEDIUM": (70.0, 46.2, 47.3, 47.4), "HIGH": (63.0, 40.2, 40.7, 40.7)}
# Warm-cap runs (drum top, cap band and neck held warm): Medium at 60 C -> 46.4 / 53.2 / 57.7;
# Low at 65 C -> 52.6 / 59.5 / 63.2. Slope of each air temperature per kelvin of wall above the
# adiabatic underside air: top 0.02-0.03, side 0.47-0.50, underside 0.82-0.83.
SLOPE = (0.025, 0.48, 0.82)


def air4(sp, f_wall):
    """Air at the head top / side / underside and the drum-top skin temperature (C).
    f_wall: share of (exhaust - underside air) lost across the skin (0.10 hot ... 0.43 cool)."""
    key = "HIGH" if sp == "LIMIT8W" else sp
    t_cfd, top, side, under = CFD_ADIA[key]
    scale = (EXH4[sp] - 25.0) / (t_cfd - 25.0)
    top0, side0, under0 = (25 + (x - 25) * scale for x in (top, side, under))
    t_wall = EXH4[sp] - f_wall * (EXH4[sp] - under0)
    dw = t_wall - under0
    return (top0 + SLOPE[0] * dw, side0 + SLOPE[1] * dw, under0 + SLOPE[2] * dw, t_wall, (top0, side0, under0))


# --- conductances (W/K), each with low / central / high ----------------------------------------
A_TOP, A_SIDE, A_UNDER, A_BORE, A_PLATE = 4.30e-3, 5.35e-3, 2.34e-3, 1.735e-3, 1.257e-3
H_R = 6.1            # W/m2K, black body-ish radiation coefficient near 50-60 C, eps 0.9 (est.)
G4 = {
    "h_conv_ts": (8.0, 6.0, 4.0),      # head top + side convection, W/m2K (pocket air 0.2-0.8 m/s) [est.]
    "f_room": (0.9 * A_TOP + 0.6 * A_SIDE,) * 3,   # head area that sees the room (25 C) by radiation
    "f_side_drum": (0.3 * A_SIDE,) * 3,             # head side area that sees the drum top
    "h_conv_under": (4.0, 3.0, 2.0),   # underside to the recess air (nearly still) [est.]
    "F_under_drum": (0.85,) * 3,       # view factor head underside -> drum top
    "g_wall": (0.004, 0.005, 0.007),   # neck wall, PBT 1.5 mm, 11.5 mm high (k 0.2-0.3)
    "g_air_bore": (0.0038, 0.0042, 0.0046),  # still air in the Ø47 bore, 11.5 mm (Ra ~200: conduction)
    "g_int": (0.25, 0.16, 0.10),       # head interior (cell, board) to shell: air gaps, holder [est.]
    "h_gap": (60.0, 41.0, 31.0),       # plate underside to the rotating back plate across 1.1-1.2 mm:
                                       # laminar rotor-stator gap, Nu_gap 1-2 (k/gap 26) + radiation 5 [est.]
    "g_stator_rotor": (0.10, 0.07, 0.05),   # stator to the rotor cup and exhaust [est.]
    "g_boss": (0.01, 0.02, 0.03),      # stator stem through the PBT boss to the skin / plate [est.]
}
C_N, C_S = 60.0, 50.0                 # J/K: cell + head board; head shell (K09 total 110 J/K)


def bore_rad(case):
    """Radiation up the neck bore (W/K) from the neck-foot surface to the head interior."""
    eps_eff_black = 1.0 / (1 / 0.9 + 1 / 0.9 - 1)                 # 0.82
    g_black = H_R / 0.9 * eps_eff_black * 0.85 * A_BORE            # bore walls re-radiate: F about 0.85
    if case in ("c", "c+"):
        # one aluminised polyimide shield, eps 0.05 both sides, across the bore: two gaps in series
        e = 1.0 / (1 / 0.9 + 1 / 0.05 - 1)
        return H_R / 0.9 * (e / 2) * A_BORE
    return g_black


def flex_g(case):
    k = 390.0
    if case == "a":
        return 0.0
    if case == "b":          # rev 3 flex: 2 x 3.0 mm x 35 um power + 10 x 0.2 mm signals, 19 mm straight
        return k * (2 * 3.0 * 0.035 + 10 * 0.2 * 0.035) * 1e-6 / 0.019
    return k * (2 * 2.0 * 0.035 + 10 * 0.2 * 0.035) * 1e-6 / 0.030   # 2 mm traces, 30 mm with an S-fold


def solve4(sp, case, k=1, f_wall=0.25, q_head=None, q_board=None, plate_mount="boss", c1=False,
           t_minutes=(20, 60), heater=None):
    """Two-node head (N interior, S shell) with a quasi-steady neck-foot node (F skin in case a,
    P plate+board in b/c). Returns dict of steady and transient values."""
    g = {key: v[k] for key, v in G4.items()}
    top, side, under, t_wall, adia = air4(sp, f_wall)
    t_ch = EXH4[sp]
    boost, drv, shunt, qb, motor = board4(sp, k)
    i, qh, qcell = head_q4(sp)
    if q_head is not None:
        qh = q_head
    if heater is not None:
        qh = heater
    if q_board is not None:
        qb = q_board
    if case == "a":
        qb = 0.0
    t_st = t_ch + motor / g["g_stator_rotor"]                       # stator (motor) temperature
    g_bore = g["g_air_bore"] + bore_rad(case)
    g_fx = flex_g(case)
    h_down = g["h_gap"]
    if case == "a":
        g_down = A_BORE / (1 / h_down + 0.0054)                     # skin top inside the bore, 1.5 mm PBT
    else:
        g_down = A_PLATE / (1 / h_down + (0.0054 if c1 else 0.0))   # plate underside (C2) or on the skin (C1)
    g_stem = g["g_boss"] if plate_mount == "boss" else 1.0         # metal stator mount ties it to the plate
    g_ts = g["h_conv_ts"] * (A_TOP + A_SIDE)
    g_room = H_R * g["f_room"]
    under_foil = case == "c+"
    g_sd = H_R * g["f_side_drum"]
    g_uc = g["h_conv_under"] * A_UNDER
    e_u = 1.0 / (1 / 0.9 + 1 / (0.05 if under_foil else 0.9) - 1)
    g_ur = H_R / 0.9 * e_u * g["F_under_drum"] * A_UNDER
    # area-weighted top/side air
    t_ts = (top * A_TOP + side * A_SIDE) / (A_TOP + A_SIDE)

    def foot(tn):
        # quasi-steady neck-foot node
        num = qb + g_down * t_ch + g_stem * t_st + (g_bore + g_fx) * tn
        den = g_down + g_stem + g_bore + g_fx
        return num / den

    def deriv(tn, ts):
        tf = foot(tn)
        dn = qh + (g_bore + g_fx) * (tf - tn) + g["g_int"] * (ts - tn)
        ds = (g["g_int"] * (tn - ts) + g_ts * (t_ts - ts) + g_room * (25.0 - ts) + g_sd * (t_wall - ts)
              + g_uc * (under - ts) + g_ur * (t_wall - ts) + g["g_wall"] * (t_wall - ts))
        return dn, ds, tf

    tn = ts = 25.0
    out = {}
    dt = 2.0
    for step in range(int(max(t_minutes) * 60 / dt) + 1):
        tmin = step * dt / 60.0
        for tm in t_minutes:
            if abs(tmin - tm) < 1e-9:
                out[f"N{tm}"] = tn
        dn, ds, tf = deriv(tn, ts)
        tn += dt * dn / C_N
        ts += dt * ds / C_S
    # steady state by long integration
    for _ in range(40000):
        dn, ds, tf = deriv(tn, ts)
        tn += 5.0 * dn / C_N
        ts += 5.0 * ds / C_S
    dn, ds, tf = deriv(tn, ts)
    gtot_env = g_ts + g_room + g_sd + g_uc + g_ur + g["g_wall"]
    # heat entering the head from below (drum top + neck foot), at steady state
    q_from_roof = (g_bore + g_fx) * (tf - tn) + (g_sd + g_ur) * (t_wall - ts) + g_uc * (under - ts) + g["g_wall"] * (t_wall - ts)
    out.update(dict(N=tn, S=ts, F=tf, cell=tn + qcell * 5.0, air=(top, side, under), t_wall=t_wall, adia=adia, t_st=t_st,
                    qb=qb, qh=qh, boost=boost, drv=drv, motor=motor, g_down=g_down, g_bore=g_bore, g_fx=g_fx,
                    q_roof=q_from_roof, i=i, gtot_env=gtot_env))
    return out


def rev4_section():
    print("\n================ REVISION 4 ================")
    print("== R4-1. Fan board losses (W) with the 1-D model's fan powers; motor loss (stays in the hub) ==")
    print(f"  {'speed':8s} {'fan W':>6s} {'boost':>6s} {'driver':>12s} {'board total':>16s} {'motor':>12s}")
    for sp in SPEEDS4:
        lo, ce, hi = (board4(sp, k) for k in (0, 1, 2))
        print(f"  {sp:8s} {FAN4[sp]:6.2f} {ce[0]:6.2f} {lo[1]:.2f}-{hi[1]:.2f} ({ce[1]:.2f}) "
              f"{lo[3]:.2f}-{hi[3]:.2f} ({ce[3]:.2f}) {lo[4]:.2f}-{hi[4]:.2f}")
    print("\n== R4-2. Heat released in the head (W): aux 0.12 + I^2 x (pack 55 + switch 8 + joint 2 + half flex 5.3 mOhm) ==")
    for sp in SPEEDS4:
        i, qh, qc = head_q4(sp)
        print(f"  {sp:8s} cell {i:.2f} A, head {qh:.2f} W (of which cell I2R {qc:.3f} W at 35 mOhm)")
    print("\n== R4-3. Air round the head (C) with the drum top warmed by the exhaust inside it ==")
    for sp in ("LOW", "MEDIUM", "HIGH"):
        for f in (0.10, 0.25, 0.43):
            top, side, under, tw, adia = air4(sp, f)
            print(f"  {sp:6s} f_wall {f:.2f}: drum-top skin {tw:5.1f}; air top/side/under {top:5.1f}/{side:5.1f}/{under:5.1f}"
                  f"  (adiabatic {adia[0]:.1f}/{adia[1]:.1f}/{adia[2]:.1f})")
    print("\n== R4-4. Head interior (cell) temperature, still air, from 25 C; pocket and drum at once (conservative) ==")
    print("  cases: a = CAD today, no fan board, no break; b = fan board on the C2 plate, rev-3 flex, no break;")
    print("         c = b + radiation shield in the neck + 2 mm traces with an S-fold; c+ = c + low-emissivity foil under the head")
    hdr = f"  {'speed':6s} {'case':4s} {'20 min':>7s} {'60 min':>7s} {'steady':>7s} {'range':>13s} {'shell':>6s} {'foot':>6s} {'Q from roof W':>13s}"
    print(hdr)
    res = {}
    for sp in ("LOW", "MEDIUM", "HIGH"):
        for case in ("a", "b", "c", "c+"):
            cen = solve4(sp, case, 1, 0.25)
            hot = solve4(sp, case, 2, 0.10)
            cool = solve4(sp, case, 0, 0.43)
            res[(sp, case)] = (cen, hot, cool)
            print(f"  {sp:6s} {case:4s} {cen['N20']:7.1f} {cen['N60']:7.1f} {cen['N']:7.1f} {cool['N']:6.1f}-{hot['N']:5.1f}"
                  f" {cen['S']:6.1f} {cen['F']:6.1f} {cen['q_roof']:13.2f}")
    print("  (cell = interior + its own I2R x 5 K/W: +0.0 to +0.8 K; shown in R4-6)")
    print("\n== R4-5. Old B7 basis for comparison: pocket air only, no roof paths ==")
    for sp, pk in (("LOW", 56.5), ("MEDIUM", 47.9), ("HIGH", 40.3)):
        i, qh, qc = head_q4(sp)
        print(f"  {sp:6s} adiabatic pocket {pk:.1f} C + {qh:.2f} W / 0.09-0.18 W/K = {pk + qh / 0.18:.1f}-{pk + qh / 0.09:.1f} C")
    print("\n== R4-6. Fan board plate and hottest parts (C), case c; exhaust in the fan chamber; C2 vs C1; stator mount ==")
    for sp in SPEEDS4:
        for k, lab in ((1, "central"), (2, "hot")):
            r2 = solve4(sp, "c", k, 0.25 if k == 1 else 0.10)
            r1 = solve4(sp, "c", k, 0.25 if k == 1 else 0.10, c1=True)
            rm = solve4(sp, "c", k, 0.25 if k == 1 else 0.10, plate_mount="metal")
            boost, drv = r2["boost"], r2["drv"]
            # junction to plate, K/W: exposed pad soldered to a via array through the 0.8 mm board, 0.2 mm
            # insulating gap pad to the anodised plate: about 25 K/W design target, 35 K/W hot bracket [est.]
            rjb, rjd = (25.0, 25.0) if k == 1 else (35.0, 35.0)
            print(f"  {sp:8s} {lab:7s} plate C2 {r2['F']:5.1f} (C1 {r1['F']:5.1f}; stator on the plate {rm['F']:5.1f}), "
                  f"stator {r2['t_st']:5.1f}; boost junction {r2['F'] + boost * rjb:5.1f}, driver junction {r2['F'] + drv * rjd:5.1f}, "
                  f"inductor {r2['F'] + 12:5.1f}")
    print("  hot wake: plate starts at the soaked deck temperature (K09: fan deck 83-108 C) and the fan runs Low:")
    for t0 in (100.0, 108.0, 120.0):
        b = board4("LOW", 2)
        print(f"    deck {t0:.0f} C: boost junction about {t0 + b[0] * 35:.0f} C, driver about {t0 + b[1] * 35:.0f} C at switch-on")
    return res


def s1_rev4():
    print("\n== R4-7. S1 expected with the corrected balance: dummy cell + 0.3 W head heater; Rev B (no fan board, as case a)")
    print("   and with a fan-board stand-in at the neck foot (as case c) ==")
    for case, lab in (("a", "no fan board (Rev A/B as built)"), ("c", "fan-board stand-in + shield")):
        for sp in ("LOW", "MEDIUM", "HIGH"):
            for k, f in ((1, 0.25), (2, 0.10), (0, 0.43)):
                pass
            cen = solve4(sp, case, 1, 0.25, heater=0.30)
            hot = solve4(sp, case, 2, 0.10, heater=0.30)
            cool = solve4(sp, case, 0, 0.43, heater=0.30)
            print(f"  {lab:32s} {sp:6s}: 20 min {cen['N20']:.1f} ({cool['N20']:.1f}-{hot['N20']:.1f}), 60 min {cen['N60']:.1f} "
                  f"({cool['N60']:.1f}-{hot['N60']:.1f}), steady {cen['N']:.1f} ({cool['N']:.1f}-{hot['N']:.1f})")
    # with the hand step-up at 52 C, Low then Medium (piecewise, case c+ and case a)
    for case in ("a", "c", "c+"):
        for k, f, lab in ((1, 0.25, "central"), (2, 0.10, "hot")):
            low = solve4("LOW", case, k, f, heater=0.30)
            med = solve4("MEDIUM", case, k, f, heater=0.30)
            print(f"  step-up check {case:3s} {lab:7s}: steady Low {low['N']:.1f} -> Medium {med['N']:.1f} "
                  f"(High {solve4('HIGH', case, k, f, heater=0.30)['N']:.1f})")



def run_with_stepup(start, case, k=1, f_wall=0.25, heater=None, minutes=60, on=52.0, off=48.0, auto=True,
                    stand_in=False, cap_medium=True):
    """Transient from 25 C with the cell step-up (one speed, 52 C on, 48 C off). Uses solve4's steady
    sub-models by re-solving the two-node head with the boundary of the speed now running.
    stand_in: a fan-board stand-in heater at the neck foot equal to the central board loss."""
    order = ["LOW", "MEDIUM", "HIGH"]
    # lead 12.6 item 5: the cell step-up lifts LOW to MEDIUM and no further
    up = {"LOW": "MEDIUM", "MEDIUM": "MEDIUM" if cap_medium else "HIGH", "HIGH": "HIGH"}
    tn = ts = 25.0
    run, stepped, first, tmax = start, False, None, 25.0
    dt = 2.0
    cache = {}

    def model(sp):
        if sp not in cache:
            qb = board4(sp, 1)[3] if (case != "a" or stand_in) else None
            cs = "c" if (stand_in and case == "a") else case
            # rebuild the derivative closure from solve4's pieces
            g = {key: v[k] for key, v in G4.items()}
            top, side, under, t_wall, adia = air4(sp, f_wall)
            t_ch = EXH4[sp]
            boost, drv, shunt, qbb, motor = board4(sp, k)
            i, qh, qcell = head_q4(sp)
            if heater is not None:
                qh = heater
            qbx = (qbb if qb is None else qb) if cs != "a" else 0.0
            t_st = t_ch + motor / g["g_stator_rotor"]
            g_bore = g["g_air_bore"] + bore_rad(cs)
            g_fx = flex_g(cs)
            g_down = (A_BORE / (1 / g["h_gap"] + 0.0054)) if cs == "a" else A_PLATE * g["h_gap"]
            g_stem = g["g_boss"]
            g_ts = g["h_conv_ts"] * (A_TOP + A_SIDE)
            g_room = H_R * g["f_room"]
            g_sd = H_R * g["f_side_drum"]
            g_uc = g["h_conv_under"] * A_UNDER
            e_u = 1.0 / (1 / 0.9 + 1 / (0.05 if cs == "c+" else 0.9) - 1)
            g_ur = H_R / 0.9 * e_u * g["F_under_drum"] * A_UNDER
            t_ts = (top * A_TOP + side * A_SIDE) / (A_TOP + A_SIDE)

            def deriv(tn, ts):
                tf = (qbx + g_down * t_ch + g_stem * t_st + (g_bore + g_fx) * tn) / (g_down + g_stem + g_bore + g_fx)
                dn = qh + (g_bore + g_fx) * (tf - tn) + g["g_int"] * (ts - tn)
                ds = (g["g_int"] * (tn - ts) + g_ts * (t_ts - ts) + g_room * (25.0 - ts) + g_sd * (t_wall - ts)
                      + g_uc * (under - ts) + g_ur * (t_wall - ts) + g["g_wall"] * (t_wall - ts))
                return dn, ds
            cache[sp] = deriv
        return cache[sp]

    t20 = None
    for step in range(int(minutes * 60 / dt)):
        if auto:
            if not stepped and tn > on:
                stepped, run = True, up[start]
                first = first if first is not None else step * dt / 60
            elif stepped and tn < off:
                stepped, run = False, start
        dn, ds = model(run)(tn, ts)
        tn += dt * dn / C_N
        ts += dt * ds / C_S
        tmax = max(tmax, tn)
        if abs(step * dt - 1200) < 1e-9:
            t20 = tn
    return dict(end=tn, max=tmax, first=first, t20=t20, final_speed=run)


def s1_piecewise():
    print("\n== R4-8. 60-minute runs with the cell step-up capped at MEDIUM (lead 12.6 item 5: Low -> Medium above")
    print("   52 C, back below 48 C; Medium and High unchanged); central (hot bracket) ==")
    rows = [("S1 Rev B as built: dummy + 0.3 W, no fan board, no shield or foil", "a", 0.30, False),
            ("S1 with a fan-board stand-in, shield and underside foil (= production c+)", "c+", 0.30, True),
            ("Production cell, case c+ (head W from the cell current)", "c+", None, False),
            ("Production cell, case b (fan board, no break, no foil)", "b", None, False)]
    for lab, case, heater, stand in rows:
        print(f"  {lab}")
        for sp in ("LOW", "MEDIUM", "HIGH"):
            for auto in (True, False):
                c = run_with_stepup(sp, case, 1, 0.25, heater=heater, auto=auto, stand_in=stand)
                h = run_with_stepup(sp, case, 2, 0.10, heater=heater, auto=auto, stand_in=stand)
                fs = f"step at {c['first']:.0f} min" if c["first"] is not None else "no step"
                fh = f"{h['first']:.0f} min" if h["first"] is not None else "no step"
                tag = "with step-up   " if auto else "without step-up"
                print(f"    {sp:6s} {tag}: 20 min {c['t20']:.1f} ({h['t20']:.1f}), max {c['max']:.1f} ({h['max']:.1f}), "
                      f"end {c['end']:.1f} ({h['end']:.1f}); {fs} (hot: {fh}); ends at {c['final_speed']} ({h['final_speed']})")



# ---- R4-9. Fire thermostat on the fan-board plate (lead 12.6 item 8, revised 18:00) -------------
# Step of the fan-chamber gas from its running value to T_fire at t = 0, fan still running.
# Chain: gas -> wheel back plate (first order, tau_bp) -> plate across the 1.1-1.2 mm gap (G_down)
# -> thermostat body clamped on the plate (first order, tau_th). The plate also loses a little up the
# neck (shield fitted), to the stator through the PBT boss (the stator heats slowly) and sideways into
# the skin. All est.
PLATE_SETS = {  # optimistic / central / pessimistic
    "C_plate": (7.0, 8.0, 10.0),        # J/K: Al plate 4.6 + board and parts 2.2 + thermostat and paste ~1
    "G_down": (0.075, 0.052, 0.039),    # W/K, plate to the back plate / chamber gas (B6)
    "G_up": (0.0076, 0.0076, 0.0076),   # W/K, neck bore with shield (air 0.0042 + radiation 0.0004) + flex 0.003
    "G_skin": (0.005, 0.003, 0.002),    # W/K, sideways into the PBT skin (assumed to follow the gas slowly)
    "G_boss": (0.01, 0.02, 0.03),       # W/K, stem through the PBT boss to the stator
    "tau_bp": (10.0, 20.0, 30.0),       # s, wheel back plate (about 6 g of moulded plastic washed by the gas)
    "tau_st": (90.0, 130.0, 180.0),     # s, stator in its closed cup
    "tau_skin": (60.0, 120.0, 200.0),   # s, skin round the plate
    "tau_th": (10.0, 15.0, 25.0),       # s, strip bimetal clamped on the plate with paste [est.]
}


def plate_step(t0_plate, t_gas0, t_fire, k=1, q_board=0.49, t_head=50.0, trip=150.0, t_max=900.0):
    g = {key: v[k] for key, v in PLATE_SETS.items()}
    tp = tth = t0_plate
    tbp, tst, tsk = t_gas0, t_gas0 + 10.0, t_gas0 - 5.0
    dt = 0.25
    for n in range(int(t_max / dt)):
        tbp += dt * (t_fire - tbp) / g["tau_bp"]
        tst += dt * (t_fire - tst) / g["tau_st"]
        tsk += dt * (t_fire - tsk) / g["tau_skin"]
        q = (q_board + g["G_down"] * (tbp - tp) + g["G_up"] * (t_head - tp) + g["G_skin"] * (tsk - tp)
             + g["G_boss"] * (tst - tp))
        tp += dt * q / g["C_plate"]
        tth += dt * (tp - tth) / g["tau_th"]
        if tth >= trip:
            return (n + 1) * dt, tp
    return None, tp


def plate_tau(k=1):
    g = {key: v[k] for key, v in PLATE_SETS.items()}
    return g["C_plate"] / (g["G_down"] + g["G_up"] + g["G_skin"] + g["G_boss"])


def thermostat_section():
    print("\n== R4-9. Fire thermostat on the fan-board plate: response to an exhaust step, fan running ==")
    for k, lab in ((0, "optimistic"), (1, "central"), (2, "pessimistic")):
        print(f"  plate time constant ({lab}): {plate_tau(k):.0f} s; back plate {PLATE_SETS['tau_bp'][k]:.0f} s; thermostat {PLATE_SETS['tau_th'][k]:.0f} s")
    # running starting points: plate steady state from solve4 (case c), gas = exhaust
    starts = []
    for sp, gas in (("LOW", 80.0), ("MEDIUM", 72.0), ("HIGH", 62.5)):
        for k in (1, 2):
            r = solve4(sp, "c", k, 0.25 if k == 1 else 0.10)
            starts.append((sp, k, gas, r["F"], board4(sp, k)[3]))
    for trip in (140.0, 150.0, 160.0):
        print(f"  trip {trip:.0f} C: seconds to open (central / pessimistic) after the gas steps to 180 / 250 / 350 C")
        for sp in ("LOW", "MEDIUM", "HIGH"):
            cells = []
            for t_fire in (180.0, 250.0, 350.0):
                out = []
                for k in (1, 2):
                    st = [x for x in starts if x[0] == sp and x[1] == k][0]
                    t, tp = plate_step(st[3], st[2], t_fire, k, st[4], trip=trip)
                    out.append("never" if t is None else f"{t:.0f}")
                cells.append("/".join(out))
            print(f"    from {sp:6s}: 180 C {cells[0]:>11s} s   250 C {cells[1]:>9s} s   350 C {cells[2]:>9s} s")
    # what the plate reaches if the gas stays at 180 C (pessimistic)
    for k in (1, 2):
        t, tp = plate_step(84.0, 72.0, 180.0, k, 0.49, trip=999.0, t_max=1800.0)
        print(f"  plate after 30 min of 180 C gas ({'central' if k == 1 else 'pessimistic'}): {tp:.0f} C")
    print("  plate in use (B6, case c): 79-92 C central, 97 C High and 108 C at the 8 W limit pessimistic; hot soak 100-120 C")
    print("  across the Ø40 x 1.5 aluminium plate the spreading resistance is about 1 K/W: under 2 K of gradient at 2 W")


if __name__ == "__main__":
    ntc_section()
    hw = head_section()
    cell_section(hw)
    heater_section()
    flex_section()
    charge_section()
    rev4_section()
    s1_rev4()
    s1_piecewise()
    thermostat_section()
