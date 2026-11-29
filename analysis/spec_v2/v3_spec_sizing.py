"""PanHalo V2 design-spec sizing script, revision D3 (supports docs/V2_design_spec.md, revision D3).

Copied from v2_spec_sizing.py (D1 geometry; D2 used it with overrides) and set to the D3 geometry of
docs/V2_lead_decisions.md sections 8 and 9.  Run:  python3 v3_spec_sizing.py
It prints every table used in the spec and writes v3_spec_results.json next to this file.

D3 geometry (z = 0 at the glass top surface at the hole edge, r 46; z up; mm):
- Glass 280 x 3.0 mm, spherical R 172 (underside = concentric R 169), 92 mm hole (lead 8.2).
- Make-up path unchanged from D2 up to the slot: shadow gap at the puck foot r 61.5 (6.5 mm effective),
  under-deck channel 5.8 mm, hub annulus r 36.5-42 (13.2 cm2 net of 6 ribs).
- Air-wash slot (lead 9.2): floor = cartridge cap cone from (r 42, z -13.5) to (r 74, z -17.5); roof = hub
  sleeve end z -7.0 to r 44.75, clamp-nut underside straight to z -9.0 at r 56 and on to the nut lip at r 65.7,
  then the glass underside.  Vertical gap 6.5 mm at r 42, 6.1 mm at the six posts (r 58), 3.7 mm at the exit
  r 74 (lead: "about 4 mm").  No check-skirt (removed from the baseline, lead 9.2).
- Basket 148 mm, 0.35 mm 304; perforated band z -22.5 to -34 (11.5 mm), 40 % open, 3 mm holes, two-layer
  40-mesh sleeve inside the band; tray underside z -36 (lead 9.2).
- Cartridge (lead 9.2): flat round mini-pleat pack, straight parallel pleats, field 132 mm in a 140 mm frame,
  pleat depth 10 mm (z -21 to -31), pitch 2.5 mm, F9/E10-low glass laminate 0.55 mm; up-flow.
  Path: band -> annular down-gap between basket wall and frame (3.6 mm to the basket wall, 2.9 mm clear of the
  sleeve) -> 90-degree turn under the frame into the dirty plenum (z -31 to -35, 4 mm) -> up through the
  media -> wedge-shaped clean plenum under the 1 mm cone cap -> under the chimney foot (z -15.5, 5.5 mm above
  the pack) -> carbon honeycomb 66 x 22 (z -15.5 to +6.5) -> guard -> fan.
- Puck unchanged: 80 mm backward-curved wheel, 5 mm exhaust reveal at r 61.5.

Changes in method from the D2 runs (each one closes a point raised by the 1-D model review,
analysis/model/README.md V2.9):
- Heat picked up by the air: power-law fit to the REVIEWED CFD runs (178 / 248 / 318 W at 3 / 5 / 7.5 L/s,
  analysis/cfd/results.json), as in analysis/model/v2_final.py.  D2's budgets used the pre-review fit.
- Steam (0.3 g/s, entering at 100 C) is in the energy balance and the dry-air / vapour bookkeeping is exact
  (D2's dew point was 1-1.4 K high).
- Make-up K-sum x C with C = 1.315, the CFD-derived factor of analysis/model/v2_final.makeup_calibration()
  (mean over the three reviewed runs, sharp 90-degree turn K 1.2); D2 used a fixed 1.25.  Band C 1.0-1.76.
- Rim seepage laminar: 0.10 L/s at 10 Pa (lead note 3f range 0.05-0.25 L/s).
- The pleat-channel factor is recomputed for a loaded media (it falls as the media resistance rises);
  D2 kept the clean factor at media x2.
- Loss coefficients of the new D3 elements follow analysis/model/data/v2_final.json (handbook values,
  Idelchik class; ASSUMED, no CFD of this cartridge exists): merging flow into the down-gap K 1.0, sharp
  90-degree turn into the dirty plenum K 1.2 (both on the down-gap velocity), plenum distribution K 0.5 on
  the plenum-entry velocity, converging radial flow + turn up into the chimney K 1.0 on the velocity under
  the chimney foot.  Laminar friction in the down-gap and both plenums is added (flow-weighted).
  Two geometric readings differ from that data file (both conservative, stated in the spec):
  the down-gap is taken clear of the flame-trap sleeve (2.9 mm, not 3.6 mm), and the section under the
  chimney foot is 5.5 mm (honeycomb face z -15.5 to pack top z -21), not 6.5 mm.
Flows Q are referred to room air (25 C, 50 % RH), as in the model.
"""
import math, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "model"))
import numpy as np
import panhalo_model as m

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
AMB = {"T_C": 25.0, "p_Pa": 101325.0, "RH": 0.5, "T_makeup_C": None}
RHO_ROOM = m.rho_ambient(AMB)
W_AMB = m.w_ambient(AMB)
CP_WV = m.CP_WV
EVAP = 0.3e-3            # kg/s water from the food (design state)
T_VAP = 100.0            # C, vapour enters at the boiling point
mm = 1e-3

# ---------------------------------------------------------------- heat pickup (reviewed CFD)
with open(os.path.join(ROOT, "analysis", "cfd", "results.json"), "r", encoding="utf-8") as fh:
    _cfd = json.load(fh)["cases"]
_Qc = np.array([_cfd[n]["Q_out_Ls"] for n in ("T_Q3", "T_Q5", "T_Q7p5")])
_Pc = np.array([_cfd[n]["H_net_out_W"] for n in ("T_Q3", "T_Q5", "T_Q7p5")])
HEAT_B, _lnA = np.polyfit(np.log(_Qc), np.log(_Pc), 1)
HEAT_A = math.exp(_lnA)
K_PAN = {180.0: _cfd["T_Q5_pan180"]["H_net_out_W"] / _cfd["T_Q5"]["H_net_out_W"], 230.0: 1.0,
         260.0: _cfd["T_Q5_pan260"]["H_net_out_W"] / _cfd["T_Q5"]["H_net_out_W"]}
K_SEALED = _cfd["T_Q5_gap0p25"]["H_net_out_W"] / _cfd["T_Q5"]["H_net_out_W"]


def heat_W(Q_Lps, pan=230.0, factor=1.0):
    k = float(np.interp(pan, sorted(K_PAN), [K_PAN[t] for t in sorted(K_PAN)]))
    return HEAT_A * Q_Lps ** HEAT_B * k * factor


def gas_state(Q_Lps, pan=230.0, factor=1.0, T_in=25.0, evap=EVAP, cold=False):
    """Mixed dome / exhaust gas state (= cartridge face and fan inlet) at room-air flow Q [L/s]."""
    m_air = RHO_ROOM * Q_Lps * 1e-3
    m_da = m_air / (1.0 + W_AMB)
    m_va = m_air - m_da
    if cold:
        T, P, ev = 25.0, 0.0, 0.0
    else:
        P, ev = heat_W(Q_Lps, pan, factor), evap
        T = T_in + 30.0
        for _ in range(8):
            C_air = m_da * m.cp_air(0.5 * (T_in + T)) + m_va * CP_WV
            T = (P + C_air * T_in + ev * CP_WV * T_VAP) / (C_air + ev * CP_WV)
    w = (m_va + ev) / m_da
    p_v = m.vapour_pressure(w, AMB["p_Pa"])
    rho = m.rho_air(T, AMB["p_Pa"], w)
    return dict(T=T, P=P, rho=rho, mu=m.mu_air(T), Qg=(m_air + ev) / rho, mdot=m_air + ev, w=w,
                dew=m.dew_point(p_v) if ev > 0 else float("nan"), RH=p_v / float(m.p_sat(T)))


def q(rho, V):
    return 0.5 * rho * V * V


# ---------------------------------------------------------------- geometry (m)
G = dict(
    # glass
    R_glass=0.172, t_glass=0.0030, r_hole=0.046,
    # make-up path (unchanged from D2)
    r_inlet=0.0615, h_inlet=0.0065,
    r_chan_in=0.042, r_chan_out=0.0615, h_chan=0.0058,
    r_ann_o=0.0420, r_ann_i=0.0365, ribs=6, rib_t=0.0012, L_ann=0.0107,
    # slot (lead 9.2)
    r_slot_in=0.042, r_slot_out=0.074, sleeve_r=0.04475, sleeve_z=-0.0070, nut_r=0.056, nut_z=-0.0090,
    nut_lip_r=0.0657, cone_z0=-0.0135, cone_z1=-0.0175, posts=6, post_d=0.003, r_posts=0.058,
    K_turn=0.7, K_posts=0.3, K_exit=1.0, C_makeup=1.315, rim_Lps_at_10Pa=0.10,
    # basket and flame trap (lead 9.2)
    r_basket=0.074, t_basket=0.00035, band_z0=-0.034, band_z1=-0.0225, band_open=0.40, band_hole=0.003,
    mesh_layers=2, mesh_mpi=40.0, mesh_wire=0.00018, sleeve_t=0.00072,
    # cartridge (lead 9.2)
    field_d=0.132, frame_d=0.140, pleat_depth=0.010, pitch=0.0025, t_media=0.00055, usable=0.90,
    tip_min=0.0002, media="MERV15_glass", z_pack_top=-0.021, z_pack_bot=-0.031, z_plenum_floor=-0.035,
    t_cap=0.0010, r_chimney_in=0.0335, r_chimney_out=0.035, z_hc_bot=-0.0155,
    K_into_gap=1.0, K_turn_plenum=1.2, K_plenum=0.5, K_clean=1.0, distributed_friction=True,
    # carbon honeycomb in the chimney
    hc_d=0.066, hc_L=0.022, hc_cpsi=200.0, hc_wall=0.00030, hc_fRe=28.45, hc_K=1.0, hc_rho=0.35,
    # puck (unchanged)
    guard_d=0.074, guard_open=0.63, guard_hole=0.004, guard_t=0.0005, eye_d=0.052,
    D2=0.080, b2=0.0085, blades_proto=7, blades_prod=11,
    slot_ex_r=0.0615, slot_ex_h=0.0050, strut_block=0.10,
)
G["plenum_h"] = G["z_pack_bot"] - G["z_plenum_floor"]            # 4.0 mm
G["gap_wall"] = G["r_basket"] - G["t_basket"] - G["frame_d"] / 2  # 3.65 mm basket wall to frame
G["gap_clear"] = G["gap_wall"] - G["sleeve_t"]                    # 2.93 mm clear of the sleeve
G["h_lip"] = G["z_hc_bot"] - G["z_pack_top"]                      # 5.5 mm under the chimney foot
G["r_mesh"] = G["r_basket"] - G["t_basket"] - 0.5 * G["sleeve_t"]


def glass_z_top(r):
    R, rh = G["R_glass"], G["r_hole"]
    return math.sqrt(R * R - r * r) - math.sqrt(R * R - rh * rh)


def glass_z_under(r):
    R, rh, t = G["R_glass"], G["r_hole"], G["t_glass"]
    return -math.sqrt(R * R - rh * rh) + math.sqrt((R - t) ** 2 - r * r)


def slot_roof(r):
    if r <= G["sleeve_r"]:
        return G["sleeve_z"]
    if r <= G["nut_lip_r"]:
        k = (G["nut_z"] - G["sleeve_z"]) / (G["nut_r"] - G["sleeve_r"])
        return G["sleeve_z"] + k * (r - G["sleeve_r"])
    return glass_z_under(r)


def cap_top(r):
    """Cartridge cap top surface (slot floor): flat z -13.5 inside r 42, cone to z -17.5 at r 74."""
    if r <= G["r_slot_in"]:
        return G["cone_z0"]
    return G["cone_z0"] + (G["cone_z1"] - G["cone_z0"]) * (r - G["r_slot_in"]) / (G["r_slot_out"] - G["r_slot_in"])


def slot_h(r):
    return slot_roof(r) - cap_top(r)


def wedge_h(r):
    """Clean plenum height between the pack top and the cap underside (cap 1 mm thick)."""
    return cap_top(r) - G["t_cap"] - G["z_pack_top"]


# ---------------------------------------------------------------- areas
band_h = G["band_z1"] - G["band_z0"]
r_f = G["frame_d"] / 2
cart = {"type": "disc", "diameter_m": G["field_d"], "frame_margin_m": 0.0, "pleat_depth_m": G["pleat_depth"],
        "pleat_pitch_m": G["pitch"], "usable_frac": G["usable"], "tip_width_m": G["tip_min"]}
geo = m.pleat_geometry(cart, G["t_media"])
pitch_hc = 0.0254 / math.sqrt(G["hc_cpsi"])
ch = pitch_hc - G["hc_wall"]
OFA = (ch / pitch_hc) ** 2


def build_areas():
    A = {}
    A["fresh-air inlet gap, r 61.5"] = 2 * math.pi * G["r_inlet"] * G["h_inlet"]
    A["under-deck channel at r 42"] = 2 * math.pi * G["r_chan_in"] * G["h_chan"]
    A["annulus, net of ribs"] = math.pi * (G["r_ann_o"] ** 2 - G["r_ann_i"] ** 2) - G["ribs"] * G["rib_t"] * (G["r_ann_o"] - G["r_ann_i"])
    A["slot inlet r 42"] = 2 * math.pi * G["r_slot_in"] * slot_h(G["r_slot_in"])
    A["slot at posts r 58, net"] = (2 * math.pi * G["r_posts"] - G["posts"] * G["post_d"]) * slot_h(G["r_posts"])
    A["slot exit r 74 = wall jet"] = 2 * math.pi * G["r_slot_out"] * slot_h(G["r_slot_out"])
    A["basket band, gross"] = 2 * math.pi * G["r_basket"] * band_h
    A["basket band, open"] = A["basket band, gross"] * G["band_open"]
    A["flame-trap mesh face"] = 2 * math.pi * G["r_mesh"] * band_h
    A["down-gap, clear of the sleeve"] = math.pi * ((r_f + G["gap_clear"]) ** 2 - r_f ** 2)
    A["dirty plenum entry, r 70"] = 2 * math.pi * r_f * G["plenum_h"]
    A["pack face (132 mm field)"] = geo["A_face"]
    A["media, gross"] = geo["A_media_gross"]
    A["media, net"] = geo["A_media"]
    A["under the chimney foot, r 33.5"] = 2 * math.pi * G["r_chimney_in"] * G["h_lip"]
    A["honeycomb face"] = math.pi * (G["hc_d"] / 2) ** 2
    A["honeycomb open"] = A["honeycomb face"] * OFA
    A["inlet guard face"] = math.pi * (G["guard_d"] / 2) ** 2
    A["fan eye"] = math.pi * (G["eye_d"] / 2) ** 2
    A["wheel exit (pi D2 b2)"] = math.pi * G["D2"] * G["b2"]
    A["clean-air outlet (reveal, net of struts)"] = 2 * math.pi * G["slot_ex_r"] * G["slot_ex_h"] * (1 - G["strut_block"])
    return A


A = build_areas()


def variant(**kw):
    """Context: run budgets with some G values changed (areas rebuilt), then restore."""
    class _V:
        def __enter__(self):
            self.old = {k: G[k] for k in kw}
            G.update(kw)
            A.clear(); A.update(build_areas())
        def __exit__(self, *a):
            G.update(self.old)
            A.clear(); A.update(build_areas())
    return _V()


media_db = m.load_media()
med = media_db["media"][G["media"]]
meta = media_db["_meta"]
mu_ref = m.mu_air(meta["T_ref_C"])


def pleat_factor(load_mult=1.0):
    return m.pleat_factor(cart, geo, med, meta, extra_dp_ref=(load_mult - 1.0) * med["dp_ref_Pa"])


# ---------------------------------------------------------------- distributed friction helpers
def _grad(Qr, r, h, rho, mu):
    """Local pressure gradient [Pa/m] of radial flow Qr between plates of gap h at radius r."""
    lam = 6.0 * mu * Qr / (math.pi * r * h ** 3)
    V = Qr / (2 * math.pi * r * h)
    Re = max(rho * V * 2 * h / mu, 1e-9)
    turb = 0.316 * Re ** -0.25 / (2 * h) * 0.5 * rho * V * V
    return max(lam, turb)


def slot_friction(Q, rho, mu, n=600):
    r = np.linspace(G["r_slot_in"], G["r_slot_out"], n + 1)
    g = [_grad(Q, x, slot_h(x), rho, mu) for x in r]
    return float(np.trapezoid(g, r))


def dirty_plenum_friction(Q, rho, mu, n=400):
    """Flow-weighted mean friction from the plenum entry (r 70) to where the flow turns up into the pack.
    Uniform withdrawal over the 132 mm field: Q(r) = Q r^2 / R^2 inside R = 66 mm, Q outside."""
    R, h = G["field_d"] / 2, G["plenum_h"]
    r = np.linspace(1e-4, r_f, n + 1)
    Qr = np.where(r < R, Q * r ** 2 / R ** 2, Q)
    g = np.array([_grad(Qr[i], r[i], h, rho, mu) for i in range(len(r))])
    # pressure drop from r_f inward to r
    dp = np.array([np.trapezoid(g[i:], r[i:]) for i in range(len(r))])
    w = np.where(r < R, 2 * r / R ** 2, 0.0)        # dQ/Q per unit radius
    return float(np.trapezoid(dp * w, r))


def clean_plenum_friction(Q, rho, mu, n=400):
    """Flow-weighted mean friction in the wedge from where the flow leaves the pack (r) to the chimney foot."""
    R, r0 = G["field_d"] / 2, G["r_chimney_out"]
    r = np.linspace(r0, R, n + 1)
    Qr = Q * (R ** 2 - r ** 2) / R ** 2
    g = np.array([_grad(max(Qr[i], 1e-12), r[i], wedge_h(r[i]), rho, mu) for i in range(len(r))])
    dp = np.array([np.trapezoid(g[:i + 1], r[:i + 1]) for i in range(len(r))])
    w = 2 * r / R ** 2
    return float(np.trapezoid(dp * w, r))


def gap_friction(Q_gap, rho, mu):
    """Down-gap: flow enters uniformly along the band height above the pack bottom; flow-weighted mean drop
    4 mu Q L / (W g^3) for laminar flow (Blasius check at the bottom)."""
    L = G["band_z1"] - G["z_pack_bot"]
    g = G["gap_clear"]
    W = 2 * math.pi * (r_f + 0.5 * g)
    lam = 4.0 * mu * Q_gap * L / (W * g ** 3)
    V = Q_gap / (W * g)
    Re = rho * V * 2 * g / mu
    turb = 0.316 * max(Re, 1e-9) ** -0.25 / (2 * g) * 0.5 * rho * V * V * L / 2.0
    return max(lam, turb)


# ---------------------------------------------------------------- system budget
def makeup_parts(Q_mk, rho_a, mu_a):
    V_in = Q_mk / A["fresh-air inlet gap, r 61.5"]
    V_ch = Q_mk / A["under-deck channel at r 42"]
    V_an = Q_mk / A["annulus, net of ribs"]
    V_si = Q_mk / A["slot inlet r 42"]
    V_po = Q_mk / A["slot at posts r 58, net"]
    V_so = Q_mk / A["slot exit r 74 = wall jet"]
    Dh = 2 * (G["r_ann_o"] - G["r_ann_i"])
    f = m.duct_friction_factor(rho_a * V_an * Dh / mu_a, 96.0)
    mk = {
        "fresh-air inlet gap K0.5": 0.5 * q(rho_a, V_in),
        "under-deck channel friction": m.radial_slot_friction(Q_mk, G["h_chan"], G["r_chan_in"], G["r_chan_out"], rho_a, mu_a),
        "annulus: radiused entry K0.5 + friction": 0.5 * q(rho_a, max(V_ch, V_an)) + f * G["L_ann"] / Dh * q(rho_a, V_an),
        "turn into the slot K0.7 (R4)": G["K_turn"] * q(rho_a, V_si),
        "slot friction r 42-74": slot_friction(Q_mk, rho_a, mu_a),
        "posts K0.3 (r 58)": G["K_posts"] * q(rho_a, V_po),
        "slot exit K1.0 (r 74)": G["K_exit"] * q(rho_a, V_so),
    }
    vel = dict(inlet_gap=V_in, channel=V_ch, annulus=V_an, slot_in=V_si, slot_posts=V_po, slot_exit=V_so)
    return mk, vel


def budget(Q_Lps, pan=230.0, factor=1.0, T_in=25.0, load_mult=1.0, cold=False, C=None):
    C = G["C_makeup"] if C is None else C
    st = gas_state(Q_Lps, pan, factor, T_in, cold=cold)
    T_mk = 25.0 if cold else T_in
    rho_a, mu_a = m.rho_at(AMB, T_mk), m.mu_air(T_mk)
    Q = Q_Lps * 1e-3
    Q_rim = G["rim_Lps_at_10Pa"] * 1e-3 * 1.0
    for _ in range(4):                                  # laminar rim seepage in parallel with the make-up path
        mk, vel_mk = makeup_parts(Q - Q_rim, rho_a, mu_a)
        dome = C * sum(mk.values())
        Q_rim = G["rim_Lps_at_10Pa"] * 1e-3 * dome / 10.0
    d = {"make-up path (= dome under-pressure)": dome}
    rho, mu, Qg = st["rho"], st["mu"], st["Qg"]
    # basket band (perforated) and flame-trap sleeve
    Vb = Qg / A["basket band, gross"]
    Kb = m.K_perforated(G["band_open"], G["t_basket"] / G["band_hole"])
    d["basket band"] = Kb * q(rho, Vb)
    fm = m.screen_open_fraction(G["mesh_wire"], G["mesh_mpi"])
    Vm = Qg / A["flame-trap mesh face"]
    Rew = rho * (Vm / fm) * G["mesh_wire"] / mu
    d["flame-trap mesh (2 x 40-mesh)"] = G["mesh_layers"] * m.K_screen(fm, Rew) * q(rho, Vm)
    # down-gap and U-turn into the dirty plenum
    f_gap = (G["band_z1"] - G["z_pack_bot"]) / (G["band_z1"] - G["band_z0"])
    V_gap = f_gap * Qg / A["down-gap, clear of the sleeve"]
    V_pl = Qg / A["dirty plenum entry, r 70"]
    d["down-gap + U-turn into the dirty plenum"] = ((G["K_into_gap"] + G["K_turn_plenum"]) * q(rho, V_gap)
                                                    + G["K_plenum"] * q(rho, V_pl)
                                                    + (gap_friction(f_gap * Qg, rho, mu)
                                                       + dirty_plenum_friction(Qg, rho, mu) if G["distributed_friction"] else 0.0))
    # particulate media and pleat channels
    v_med = Qg / A["media, net"]
    lin = (v_med / meta["v_ref_mps"]) * (mu / mu_ref)
    d["particulate media (F9/E10-low glass)"] = med["dp_ref_Pa"] * lin * load_mult
    pf = pleat_factor(load_mult)
    sig = max(geo["open_frac"], 0.05)
    U_mouth = Qg / A["pack face (132 mm field)"] / sig
    K_ce = 0.5 * (1.0 - sig) ** 0.75 + (1.0 - sig) ** 2
    d["pleat channels (10 mm mini-pleat)"] = (pf - 1.0) * d["particulate media (F9/E10-low glass)"] + K_ce * q(rho, U_mouth)
    # clean plenum (wedge) and the turn up into the chimney
    f_out = 1.0 - (G["r_chimney_in"] / (G["field_d"] / 2)) ** 2
    V_lip = f_out * Qg / A["under the chimney foot, r 33.5"]
    d["clean plenum + turn into the chimney"] = (G["K_clean"] * q(rho, V_lip)
                                                 + (clean_plenum_friction(Qg, rho, mu) if G["distributed_friction"] else 0.0))
    # carbon honeycomb (laminar square channels)
    u_ch = Qg / A["honeycomb open"]
    d["carbon honeycomb"] = G["hc_fRe"] * mu * G["hc_L"] * u_ch / ch ** 2 + G["hc_K"] * q(rho, u_ch)
    # guard, bellmouth eye, collector + outlet
    Vg = Qg / A["inlet guard face"]
    d["inlet guard (63 % open)"] = m.K_perforated(G["guard_open"], G["guard_t"] / G["guard_hole"]) * q(rho, Vg)
    d["bellmouth eye K0.15"] = 0.15 * q(rho, Qg / A["fan eye"])
    V_ex = Qg / A["clean-air outlet (reveal, net of struts)"]
    d["collector + clean-air outlet K1.2"] = 1.2 * q(rho, V_ex)
    tot = sum(d.values())
    D = 8e-6 * ((st["T"] + 273.15) / 298.15) ** 1.75
    NTU = 4 * 3.5 * D * G["hc_L"] / (ch ** 2 * u_ch)
    eta_mpps = m.media_efficiency(med["eta_mpps"], v_med, meta["v_ref_mps"], meta["efficiency_velocity_exponent"])
    vel = dict(vel_mk, band_approach=Vb, band_holes=Vb / G["band_open"], mesh_face=Vm, down_gap=V_gap,
               plenum_entry=V_pl, pleat_mouths=U_mouth, media_cm_s=v_med * 100, chimney_foot=V_lip,
               hc_face=Qg / A["honeycomb face"], hc_channel=u_ch, guard=Vg, eye=Qg / A["fan eye"],
               wheel_exit_radial=Qg / A["wheel exit (pi D2 b2)"], outlet=V_ex)
    stack = (RHO_ROOM - rho) * 9.81 * 0.072
    return dict(Q=Q_Lps, st=st, dp=d, mk={k: C * v for k, v in mk.items()}, total=tot, dome=dome, Q_rim=Q_rim * 1e3,
                vel=vel, pf=pf, NTU=NTU, eta_c=1 - math.exp(-NTU), eta_mpps=eta_mpps,
                ebct_ms=G["hc_L"] / (Qg / A["honeycomb face"]) * 1e3, res_ms=G["hc_L"] / u_ch * 1e3, stack=stack)


# ---------------------------------------------------------------- fan (unchanged from D2)
fan = m.Fan("custom_bc80_target")
Dr = G["D2"] / 0.082
RPM_MAX = 7400.0


def fan_dp(Qg, rpm, rho):
    s = rpm / 4500.0
    Qn = Qg / (s * Dr ** 3)
    dpn = float(np.interp(Qn, fan.Q, fan.dP, right=0.0))
    return s * s * Dr * Dr * (rho / 1.2) * dpn


def rpm_for(Qg, dp, rho):
    lo, hi = 300.0, 20000.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if fan_dp(Qg, mid, rho) < dp:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def duty_dBA(Qg, dp):      # K04 catalog scroll-blower fit, bare, free field, 1 m
    return 1.0 + 10 * math.log10(Qg * 1e3) + 20 * math.log10(dp)


cell = m.load_batteries()["cells"]["liion_18650_3000"]
NOISE_UNC_DB = 4.0          # lead 9.3: about 4 dB of uncertainty (model band for the target wheel +/-4 dB)


def mode(Q, label="", pan=230.0, factor=1.0, T_in=25.0, load_mult=1.0, eta_ww=0.24):
    b = budget(Q, pan, factor, T_in, load_mult)
    st = b["st"]
    rpm = rpm_for(st["Qg"], b["total"], st["rho"])
    u2 = math.pi * G["D2"] * rpm / 60
    psi = b["total"] / (st["rho"] * u2 ** 2)
    P_air = st["Qg"] * b["total"]
    P_el = P_air / eta_ww + 0.10
    L_fc = duty_dBA(st["Qg"], b["total"])
    L_bc = L_fc - 3.0
    L_law = 46.5 + 50 * math.log10(rpm / 4500.0) + 70 * math.log10(Dr)
    P_load = P_el + 0.12
    rt = m.battery_runtime(cell, P_load, 0.90, 0.85, 1.0, 15.0)
    return dict(label=label, Q=Q, b=b, rpm=rpm, u2=u2, psi=psi, P_air=P_air, P_el=P_el, P_load=P_load,
                L_bc=L_bc, L_law=L_law, bpf7=G["blades_proto"] * rpm / 60, bpf11=G["blades_prod"] * rpm / 60,
                I_cell=P_load / 0.90 / cell["V_nom"], rt=rt)


def flow_at_rpm(rpm, load_mult=1.0, lo=0.5, hi=9.0):
    """Room-air flow [L/s] the system passes at a fixed fan speed (bisection on rpm needed)."""
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        b = budget(mid, load_mult=load_mult)
        if rpm_for(b["st"]["Qg"], b["total"], b["st"]["rho"]) < rpm:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def medium_setpoint_for(target_dBA=45.0, lo=3.0, hi=4.0):
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if mode(mid)["L_bc"] < target_dBA:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------- mass
def mass_d3():
    """Complete-lid mass.  Source: cad/out_v3/mass_table.json (read only).  If that table already holds the
    D3 parts (flat mini-pleat pack with frame and potting, no check-skirt) its groups are used as they are;
    otherwise the D3 cartridge and basket are estimated here and the check-skirt is removed.  The independent
    estimate of the D3 cartridge and basket is always computed as a cross-check."""
    path = os.path.join(ROOT, "cad", "out_v3", "mass_table.json")
    with open(path, "r", encoding="utf-8") as fh:
        mt = json.load(fh)
    stamp = os.path.getmtime(path)
    parts = {p["name"]: p["mass_g"] for p in mt["parts"] if p["group"] != "context"}
    grp = {}
    for p in mt["parts"]:
        if p["group"] != "context":
            grp[p["group"]] = grp.get(p["group"], 0.0) + p["mass_g"]
    cad_is_d3 = ("cart_frame" in parts) and ("check_skirt" not in parts)
    pi = math.pi
    # independent D3 estimate: cap 1.0 mm cone r 35-74 + 1.2 mm skirt + features, PP-GF30 1.12 g/cm3
    slope = math.sqrt(1 + ((G["cone_z1"] - G["cone_z0"]) / (G["r_slot_out"] - G["r_slot_in"])) ** 2)
    cap_cm3 = (pi * ((74 ** 2 - 42 ** 2) * slope + (42 ** 2 - 35 ** 2)) * 1.0
               + 2 * pi * 73.4 * 3.5 * 1.2 + 1000.0) / 1000.0
    frame_cm3 = (2 * pi * 69.4 * 1.2 * 10 + 4 * 132 * 1.5 * 2.0) / 1000.0
    potting_cm3 = (2 * pi * 67.8 * 2.0 * 10) / 1000.0
    est_cart = {"cap (cone + skirt), PP-GF30": cap_cm3 * 1.12, "chimney + bayonet ears": parts["cart_chimney"],
                "carbon honeycomb 66 x 22": parts["cart_honeycomb"], "frame + combs, PP-GF30": frame_cm3 * 1.12,
                "perimeter potting, PU or silicone": potting_cm3 * 1.15,
                "mini-pleat media 0.110 m2 gross at about 120 g/m2": A["media, gross"] * 120.0, "seals G4/G5 + magnet": 2.0}
    rb = 73.65
    cup_cm3 = (pi * rb ** 2 * 0.35 + 2 * pi * 73.8 * 16.5 * 0.35 - 0.4 * 2 * pi * 73.8 * 11.5 * 0.35 + 300.0) / 1000.0
    est_basket = {"cup 148 mm, 0.35 mm 304": cup_cm3 * 7.9, "flame-trap sleeve 2 x 40-mesh": 9.55 * (G["r_mesh"] * band_h) / (0.0718 * 0.015)}
    if cad_is_d3:
        out = {"Glass 3.0 mm + frit": grp["glass"], "Rim, silicone, 4 seats": parts["rim"],
               "Rim trim band, 304 0.3 mm": parts["rim_trim"], "Hub + nut + gaskets G1/G2": grp["hub"],
               "Basket + flame-trap sleeve": grp["basket"], "Cartridge": grp["cartridge"],
               "Puck (incl. 8 g not modelled)": grp["puck"], "Grip head + neck": grp["head"]}
        basis = "CAD v3 (D3 parts)"
        cart_parts = {p["label"]: p["mass_g"] for p in mt["parts"] if p["group"] == "cartridge"}
    else:
        out = {"Glass 3.0 mm + frit": grp["glass"], "Rim, silicone, 4 seats": parts["rim"],
               "Rim trim band, 304 0.3 mm": parts["rim_trim"], "Hub + nut + gaskets G1/G2": grp["hub"] - parts.get("check_skirt", 0.0),
               "Basket + flame-trap sleeve": sum(est_basket.values()), "Cartridge": sum(est_cart.values()),
               "Puck (incl. 8 g not modelled)": grp["puck"], "Grip head + neck": grp["head"]}
        basis = "CAD v3 section-8 parts + D3 estimates for the cartridge and basket"
        cart_parts = est_cart
    total = sum(out.values())
    dome = out["Glass 3.0 mm + frit"] + out["Rim, silicone, 4 seats"] + out["Rim trim band, 304 0.3 mm"] + out["Hub + nut + gaskets G1/G2"]
    return dict(basis=basis, cad_mtime=stamp, groups=out, cartridge_parts=cart_parts, est_cartridge=est_cart,
                est_basket=est_basket, total=total, dome_assembly=dome, power_puck=grp["puck"] + grp["head"],
                all_silicone=total - out["Rim trim band, 304 0.3 mm"], glass_3p2=total + grp["glass"] * (3.2 / 3.0 - 1.0),
                glass_3p2_all_silicone=total + grp["glass"] * (3.2 / 3.0 - 1.0) - out["Rim trim band, 304 0.3 mm"],
                cad_total=mt["totals"]["complete_lid_g"],
                gasket_allowance=(parts["gasket_top"] + parts["gasket_bottom"]) * (np.array([1.5, 2.0]) / 1.2 - 1.0))


# ---------------------------------------------------------------- report
def _r(x, n=2):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), n)


if __name__ == "__main__":
    R = {"_note": "Generated by analysis/spec_v2/v3_spec_sizing.py for docs/V2_design_spec.md revision D3. "
                  "All values are estimates (nothing measured)."}
    print("=== D3 geometry checks (mm) ===")
    for r in (42, 44.75, 50, 56, 58, 62, 65.7, 70, 74):
        print(f"  r {r:6.2f}: slot roof {slot_roof(r*mm)/mm:7.2f}  floor {cap_top(r*mm)/mm:7.2f}  gap {slot_h(r*mm)/mm:5.2f}")
    print(f"  glass underside at r 74: {glass_z_under(0.074)/mm:.2f}; top {glass_z_top(0.074)/mm:.2f}")
    print(f"  wedge height r 35 / 42 / 50 / 58 / 66: " + " / ".join(f"{wedge_h(x*mm)/mm:.2f}" for x in (35, 42, 50, 58, 66)))
    print(f"  down-gap basket wall to frame {G['gap_wall']/mm:.2f}, clear of the sleeve {G['gap_clear']/mm:.2f}; "
          f"dirty plenum {G['plenum_h']/mm:.1f}; under the chimney foot {G['h_lip']/mm:.1f}")
    print(f"  slot-exit floor to top of perforations: {(cap_top(0.074) - G['band_z1'])/mm:.1f} mm")
    for rr in (74, 80, 90, 98, 100):
        print(f"  10 in seat (z -66): glass underside / top above the plane at r {rr}: "
              f"{glass_z_under(rr*mm)/mm + 66:.1f} / {glass_z_top(rr*mm)/mm + 66:.1f}")
    R["geometry"] = dict(slot_gap_mm={str(r): _r(slot_h(r * mm) / mm) for r in (42, 58, 65.7, 70, 74)},
                         wedge_mm={str(r): _r(wedge_h(r * mm) / mm) for r in (35, 42, 50, 58, 66)},
                         gap_wall_mm=_r(G["gap_wall"] / mm), gap_clear_mm=_r(G["gap_clear"] / mm),
                         plenum_mm=_r(G["plenum_h"] / mm), chimney_foot_mm=_r(G["h_lip"] / mm),
                         exit_floor_to_perforations_mm=_r((cap_top(0.074) - G["band_z1"]) / mm),
                         glass_above_10in={str(r): [_r(glass_z_under(r * mm) / mm + 66, 1), _r(glass_z_top(r * mm) / mm + 66, 1)]
                                           for r in (74, 80, 90, 98, 100)})
    print("\n=== areas (cm2) ===")
    for k, v in A.items():
        print(f"  {k:42s} {v*1e4:9.2f}")
    print(f"  pleats: {geo['n_pleats']:.1f} across the field, flank {geo['flank_m']*1e3:.2f} mm, mouth {geo['w_open_m']*1e3:.2f} mm, "
          f"open {geo['open_frac']*100:.0f} %, media {geo['A_media_gross']:.4f} m2 gross / {geo['A_media']:.4f} m2 net; "
          f"channel factor clean {pleat_factor(1.0):.3f}, x1.6 {pleat_factor(1.6):.3f}, x2 {pleat_factor(2.0):.3f}")
    print(f"  honeycomb pitch {pitch_hc*1e3:.3f} mm, channel {ch*1e3:.3f} mm, OFA {OFA:.3f}")
    print(f"  heat fit (reviewed CFD): P = {HEAT_A:.2f} Q^{HEAT_B:.3f} W; 180 / 260 C pan x{K_PAN[180.0]:.3f} / x{K_PAN[260.0]:.3f}; "
          f"near-sealed rim x{K_SEALED:.3f}")
    R["areas_cm2"] = {k: _r(v * 1e4) for k, v in A.items()}
    R["pack"] = dict(gross_m2=_r(geo["A_media_gross"], 4), net_m2=_r(geo["A_media"], 4), mouth_mm=_r(geo["w_open_m"] * 1e3),
                     pf_clean=_r(pleat_factor(1.0), 3), pf_x1p6=_r(pleat_factor(1.6), 3), pf_x2=_r(pleat_factor(2.0), 3))
    R["heat_fit"] = dict(a=_r(HEAT_A, 3), b=_r(HEAT_B, 4), k180=_r(K_PAN[180.0], 3), k260=_r(K_PAN[260.0], 3), k_sealed=_r(K_SEALED, 3))

    # Medium set-point for 45 dBA
    Q45 = medium_setpoint_for(45.0)
    Qset = math.floor(Q45 * 20) / 20.0          # highest 0.05 L/s step at or below 45.0 dBA
    flows = [3.0, Qset, 4.0, 6.0]
    print(f"\nMedium set-point for 45.0 dBA (duty law, BC): {Q45:.3f} L/s -> firmware set-point {Qset:.2f} L/s")
    R["medium_setpoint_45dBA_Lps"] = _r(Q45, 3)
    R["medium_setpoint_Lps"] = Qset

    print("\n=== velocities (m/s; media cm/s); hot side at the local gas state ===")
    res = {Q: budget(Q) for Q in flows}
    keys = list(res[4.0]["vel"].keys())
    print("  " + "".ljust(20) + "".join(f"{Q:>8}" for Q in flows))
    for k in keys:
        print("  " + k.ljust(20) + "".join(f"{res[Q]['vel'][k]:8.2f}" for Q in flows))
    R["velocities"] = {str(Q): {k: _r(v) for k, v in res[Q]["vel"].items()} for Q in flows}

    print("\n=== pressure budget (Pa), clean cartridge, 230 C pan, 0.3 g/s ===")
    for k in res[4.0]["dp"]:
        print("  " + k.ljust(44) + "".join(f"{res[Q]['dp'][k]:8.1f}" for Q in flows))
    print("  " + "TOTAL".ljust(44) + "".join(f"{res[Q]['total']:8.1f}" for Q in flows))
    print("  make-up parts at Medium 4.0 (x C):", {k: round(v, 2) for k, v in res[4.0]["mk"].items()})
    R["dp"] = {str(Q): {k: _r(v) for k, v in res[Q]["dp"].items()} | {"TOTAL": _r(res[Q]["total"])} for Q in flows}
    R["makeup_parts_medium"] = {k: _r(v) for k, v in res[4.0]["mk"].items()}
    for lm in (1.6, 2.0):
        R[f"dp_total_media_x{lm}"] = {str(Q): _r(budget(Q, load_mult=lm)["total"]) for Q in flows}
        print(f"  media x{lm} at full flow: " + ", ".join(f"{Q}: {budget(Q, load_mult=lm)['total']:.1f}" for Q in flows))
    R["dp_total_cold"] = {str(Q): _r(budget(Q, cold=True)["total"]) for Q in flows}
    print("  cold bench (25 C, no heat): " + ", ".join(f"{Q}: {budget(Q, cold=True)['total']:.1f}" for Q in flows))
    print(f"  cold media + channels at 4.0 L/s: {budget(4.0, cold=True)['dp']['particulate media (F9/E10-low glass)'] + budget(4.0, cold=True)['dp']['pleat channels (10 mm mini-pleat)']:.1f} Pa")
    R["cold_media_channels_4"] = _r(budget(4.0, cold=True)["dp"]["particulate media (F9/E10-low glass)"]
                                    + budget(4.0, cold=True)["dp"]["pleat channels (10 mm mini-pleat)"], 1)
    for Cx in (1.0, 1.76):
        print(f"  dome at Medium with C = {Cx}: {budget(4.0, C=Cx)['dome']:.1f} Pa; at Low {budget(3.0, C=Cx)['dome']:.1f}")
    R["dome_band_medium"] = [_r(budget(4.0, C=1.0)["dome"], 1), _r(budget(4.0, C=1.76)["dome"], 1)]
    R["dome_band_low"] = [_r(budget(3.0, C=1.0)["dome"], 1), _r(budget(3.0, C=1.76)["dome"], 1)]

    print("\n=== state, filtration, carbon ===")
    R["state"] = {}
    for Q in flows:
        b = res[Q]; st = b["st"]
        print(f"  Q {Q}: exhaust {st['T']:.1f} C, heat {st['P']:.0f} W, hot flow {st['Qg']*1e3:.2f} L/s, dew {st['dew']:.1f} C, "
              f"RH {st['RH']*100:.0f} %, dome {b['dome']:.1f} Pa (rim seepage {b['Q_rim']:.2f} L/s), stack {b['stack']:.2f} Pa, "
              f"air changes {st['Qg']*1e3/5.0:.2f}/s (5 L), {st['Qg']*1e3/3.48:.2f}/s (3.5 L, 10 in), "
              f"MPPS {b['eta_mpps']*100:.0f} %, carbon NTU {b['NTU']:.2f} eta {b['eta_c']*100:.0f} %, EBCT {b['ebct_ms']:.1f} ms, residence {b['res_ms']:.1f} ms")
        R["state"][str(Q)] = dict(T=_r(st["T"], 1), heat_W=_r(st["P"], 0), Qhot=_r(st["Qg"] * 1e3), dew=_r(st["dew"], 1),
                                  RH=_r(st["RH"] * 100, 0), dome=_r(b["dome"], 1), rim_Lps=_r(b["Q_rim"]), stack=_r(b["stack"]),
                                  ach_5L=_r(st["Qg"] * 1e3 / 5.0), ach_10in=_r(st["Qg"] * 1e3 / 3.48), mpps=_r(b["eta_mpps"] * 100, 0),
                                  ntu=_r(b["NTU"]), carbon=_r(b["eta_c"] * 100, 0), ebct=_r(b["ebct_ms"], 1), res=_r(b["res_ms"], 1))
    # temperature cases
    tcases = {"Medium dry (CFD basis, no steam)": gas_state(4.0, evap=0.0)["T"],
              "Medium, near-sealed-rim heat (+6 %)": gas_state(4.0, factor=K_SEALED)["T"],
              "Medium, 180 C pan": gas_state(4.0, pan=180.0)["T"],
              "Medium, 260 C pan": gas_state(4.0, pan=260.0)["T"],
              "Medium set-point, 230 C pan": gas_state(Qset)["T"],
              "Medium, gas (45 C make-up, heat x1.3)": gas_state(4.0, factor=1.3, T_in=45.0)["T"],
              "High, gas (45 C make-up, heat x1.3)": gas_state(6.0, factor=1.3, T_in=45.0)["T"],
              "Low dry": gas_state(3.0, evap=0.0)["T"], "High dry": gas_state(6.0, evap=0.0)["T"],
              "Low, sealed": gas_state(3.0, factor=K_SEALED)["T"], "High, sealed": gas_state(6.0, factor=K_SEALED)["T"]}
    for k, v in tcases.items():
        print(f"  exhaust, {k}: {v:.1f} C")
    R["exhaust_cases_C"] = {k: _r(v, 1) for k, v in tcases.items()}

    print("\n=== fan modes (80 mm BC wheel, K04 target scaled; wire-to-air 24 %) ===")
    cases = [(3.0, "Low", {}), (Qset, "Medium set-point", {}), (4.0, "Medium 4.0", {}), (6.0, "High", {}),
             (3.0, "Low, media x1.6", {"load_mult": 1.6}), (4.0, "Medium 4.0, media x1.6", {"load_mult": 1.6}),
             (Qset, "Medium set-point, media x1.6", {"load_mult": 1.6}), (6.0, "High, media x1.6", {"load_mult": 1.6}),
             (3.0, "Low, filter due (media x2)", {"load_mult": 2.0}), (Qset, "Medium set-point, filter due (media x2)", {"load_mult": 2.0}),
             (4.0, "Medium 4.0, filter due (media x2)", {"load_mult": 2.0}), (6.0, "High, filter due (media x2)", {"load_mult": 2.0}),
             (4.0, "Medium 4.0, 260 C pan", {"pan": 260.0}),
             (4.0, "Medium 4.0, gas (45 C make-up, heat x1.3)", {"factor": 1.3, "T_in": 45.0}),
             (6.0, "High, gas", {"factor": 1.3, "T_in": 45.0}),
             (6.0, "High, gas, media x1.6", {"factor": 1.3, "T_in": 45.0, "load_mult": 1.6})]
    R["modes"] = {}
    for Q, lab, kw in cases:
        r = mode(Q, lab, **kw)
        st = r["b"]["st"]
        print(f"  {lab:44s} Q {Q:.2f} hot {st['Qg']*1e3:.2f} T {st['T']:.0f} dp {r['b']['total']:6.1f} dome {r['b']['dome']:5.1f} "
              f"rpm {r['rpm']:5.0f} u2 {r['u2']:.1f} psi {r['psi']:.2f} Pair {r['P_air']:.2f} Pel {r['P_el']:.2f} "
              f"dBA BC {r['L_bc']:.1f} law {r['L_law']:.1f} BPF {r['bpf11']:.0f}/{r['bpf7']:.0f} Hz I {r['I_cell']:.2f} A")
        R["modes"][lab] = dict(Q=_r(Q), Qhot=_r(st["Qg"] * 1e3), T=_r(st["T"], 1), dp=_r(r["b"]["total"], 1),
                               dome=_r(r["b"]["dome"], 1), rpm=_r(r["rpm"], 0), u2=_r(r["u2"], 1), psi=_r(r["psi"]),
                               P_air=_r(r["P_air"]), P_el=_r(r["P_el"]), P_load=_r(r["P_load"]), dBA=_r(r["L_bc"], 1),
                               dBA_fanlaw=_r(r["L_law"], 1), bpf11=_r(r["bpf11"], 0), bpf7=_r(r["bpf7"], 0), I_cell=_r(r["I_cell"]))
    # speed cap and filter due: flow held to the cap; cap set so that media x2 gives 90 % of the set-point
    caps = {}
    for Q, lab in ((Qset, "Medium set-point"), (4.0, "Medium 4.0")):
        b2 = budget(0.9 * Q, load_mult=2.0)
        cap = rpm_for(b2["st"]["Qg"], b2["total"], b2["st"]["rho"])
        Q16 = flow_at_rpm(cap, 1.6)
        mcap = mode(0.9 * Q, lab + " at the cap, media x2", load_mult=2.0)
        caps[lab] = dict(cap_rpm=_r(cap, 0), Q_at_x2=_r(0.9 * Q), dp_at_x2=_r(b2["total"], 1), dome_at_x2=_r(b2["dome"], 1),
                         dBA_at_cap=_r(mcap["L_bc"], 1), dBA_fanlaw_at_cap=_r(mcap["L_law"], 1), P_el_at_cap=_r(mcap["P_el"]),
                         Q_at_cap_x1p6=_r(Q16), held_to_mult=None)
        # media multiple at which the cap is reached at full flow
        lo, hi = 1.0, 2.0
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            bb = budget(Q, load_mult=mid)
            if rpm_for(bb["st"]["Qg"], bb["total"], bb["st"]["rho"]) < cap:
                lo = mid
            else:
                hi = mid
        caps[lab]["held_to_mult"] = _r(0.5 * (lo + hi), 2)
        print(f"  {lab}: speed cap {cap:.0f} rpm (90 % flow at media x2: {0.9*Q:.2f} L/s, {b2['total']:.0f} Pa, dome {b2['dome']:.1f} Pa, "
              f"{mcap['L_bc']:.1f} dBA, {mcap['P_el']:.2f} W); flow held to media x{0.5*(lo+hi):.2f}")
    R["speed_caps"] = caps

    # RFQ acceptance points (hot density about 1.0)
    m4, mh16, mg16 = mode(4.0), mode(6.0, load_mult=1.6), mode(6.0, factor=1.3, T_in=45.0, load_mult=1.6)
    rfq = [dict(Qhot=_r(x["b"]["st"]["Qg"] * 1e3, 1), dp=_r(x["b"]["total"], 0), rho=_r(x["b"]["st"]["rho"]),
                rpm_max=_r(x["rpm"] * f, -1), P_max=_r(x["P_el"] * 1.13, 1), rpm=_r(x["rpm"], 0))
           for x, f in ((m4, 1.06), (mh16, 1.06), (mg16, 1.03))]
    print("  RFQ points:", rfq)
    R["rfq"] = rfq

    print("\n=== energy (spec convention: 85 % usable, 15 % protected reserve) ===")
    E = cell["V_nom"] * cell["capacity_Ah"]
    usable, reserve = 0.85 * E, 0.15 * E
    vis = usable - reserve
    def Pc(lab):
        return R["modes"][lab]["P_load"] / 0.90
    en = {}
    for medlab in ("Medium set-point", "Medium 4.0"):
        cook = (Pc(medlab) * 10 + Pc("High") * 2 + Pc("Low") * 5) / 60
        hard = (Pc(medlab + ", media x1.6") * 8 + Pc("High, media x1.6") * 4 + Pc("Low") * 5) / 60
        en[medlab] = dict(cook_Wh=_r(cook, 3), cooks=_r(vis / cook, 1), cooks_eol=_r((usable * 0.8 - reserve) / cook, 1),
                          hard_Wh=_r(hard, 3), cooks_hard=_r(vis / hard, 1), cont_medium_h=_r(vis / Pc(medlab), 2),
                          I_medium=_r(R["modes"][medlab]["I_cell"]))
    en["common"] = dict(E_Wh=_r(E, 1), usable_Wh=_r(usable), reserve_Wh=_r(reserve), visible_Wh=_r(vis),
                        cont_low_h=_r(vis / Pc("Low"), 2), cont_high_h=_r(vis / Pc("High"), 2),
                        reserve_low_min=_r(reserve / Pc("Low") * 60, 0),
                        I_high=_r(R["modes"]["High"]["I_cell"]), I_high_x1p6=_r(R["modes"]["High, media x1.6"]["I_cell"]),
                        I_high_gas_x1p6_3V=_r(R["modes"]["High, gas, media x1.6"]["P_load"] / 0.88 / 3.0),
                        I_derated_8W_3p5V=_r(8.0 / 0.88 / 3.5))
    for k, v in en.items():
        print(f"  {k}: {v}")
    R["energy"] = en

    print("\n=== life ===")
    A_net = geo["A_media"]
    life = dict(hold_g=[_r(15 * A_net), _r(30 * A_net)], cooks=[_r(15 * A_net / 0.08, 0), _r(30 * A_net / 0.08, 0)],
                carbon_g=_r(A["honeycomb face"] * G["hc_L"] * 1e6 * G["hc_rho"] * 0.8, 0))
    print(f"  particulate holding 15-30 g/m2 x {A_net:.3f} m2 = {15*A_net:.2f}-{30*A_net:.2f} g; area-scaled from K06 (15-30 cooks at "
          f"0.08 m2): {15*A_net/0.08:.0f}-{30*A_net/0.08:.0f} cooks")
    R["life"] = life

    print("\n=== sensitivity of the Medium 4.0 L/s budget to D3 details ===")
    base = budget(4.0)
    sens = {}
    runs = [("1-D model data reading: down-gap 3.6 mm, 6.5 mm at the chimney foot (r 33), no distributed friction",
             dict(gap_clear=0.0036, h_lip=0.0065, r_chimney_in=0.033, distributed_friction=False)),
            ("CAD v3 dirty plenum 4.65 mm (tray top) instead of 4.0", dict(plenum_h=0.00465)),
            ("Frame bottom edge rounded R2 (turn K 1.2 -> 0.6)", dict(K_turn_plenum=0.6)),
            ("Chimney foot flared (K 1.0 -> 0.5)", dict(K_clean=0.5)),
            ("All three detail fixes (4.65 mm plenum, rounded frame edge, flared chimney foot)",
             dict(plenum_h=0.00465, K_turn_plenum=0.6, K_clean=0.5)),
            ("Exhaust reveal 4.0 mm as drawn in CAD v3 (decision record: 5 mm)", dict(slot_ex_h=0.0040)),
            ("Slot exit 4.0 mm instead of 3.7 mm (cone end at z -17.8)", dict(cone_z1=-0.0178))]
    for lab, kw in runs:
        with variant(**kw):
            r = mode(4.0)
            rs = mode(Qset)
            sens[lab] = dict(dp=_r(r["b"]["total"], 1), d_dp=_r(r["b"]["total"] - base["total"], 1), dome=_r(r["b"]["dome"], 1),
                             dBA=_r(r["L_bc"], 1), rpm=_r(r["rpm"], 0), P_el=_r(r["P_el"]), dBA_set=_r(rs["L_bc"], 1),
                             Q45=_r(medium_setpoint_for(45.0), 3))
        print(f"  {lab}: {sens[lab]}")
    R["sensitivity_medium"] = sens

    print("\n=== mass (g) ===")
    M = mass_d3()
    import time
    print(f"  basis: {M['basis']} (mass_table.json of {time.strftime('%Y-%m-%d %H:%M', time.gmtime(M['cad_mtime']))} UTC)")
    for k, v in M["groups"].items():
        print(f"  {k:40s} {v:7.1f}")
    print(f"  {'COMPLETE LID':40s} {M['total']:7.1f}   (CAD total {M['cad_total']:.1f}; hard limit 1,100)")
    print(f"  dome assembly {M['dome_assembly']:.1f}; power puck {M['power_puck']:.1f}; all-silicone {M['all_silicone']:.1f}; "
          f"3.2 mm glass with trim {M['glass_3p2']:.1f}; 3.2 mm all-silicone {M['glass_3p2_all_silicone']:.1f}; "
          f"glass gaskets 1.5-2 mm add {M['gasket_allowance'][0]:.1f}-{M['gasket_allowance'][1]:.1f}")
    print("  cartridge parts:", {k: round(v, 1) for k, v in M["cartridge_parts"].items()})
    print(f"  independent estimate: cartridge {sum(M['est_cartridge'].values()):.1f}, basket + sleeve {sum(M['est_basket'].values()):.1f}")
    R["mass"] = dict(basis=M["basis"], cad_mass_table_utc=time.strftime('%Y-%m-%d %H:%M', time.gmtime(M['cad_mtime'])),
                     groups={k: _r(v, 1) for k, v in M["groups"].items()}, total=_r(M["total"], 1),
                     cartridge_parts={k: _r(v, 1) for k, v in M["cartridge_parts"].items()},
                     est_cartridge=_r(sum(M["est_cartridge"].values()), 1), est_basket=_r(sum(M["est_basket"].values()), 1),
                     dome_assembly=_r(M["dome_assembly"], 1), power_puck=_r(M["power_puck"], 1), all_silicone=_r(M["all_silicone"], 1),
                     glass_3p2_trim=_r(M["glass_3p2"], 1), glass_3p2_all_silicone=_r(M["glass_3p2_all_silicone"], 1),
                     gasket_allowance=[_r(x, 1) for x in M["gasket_allowance"]],
                     dishwasher_load=_r(M["dome_assembly"] + M["groups"]["Basket + flame-trap sleeve"], 1),
                     weight_N=_r(M["total"] * 9.81e-3, 1))
    with open(os.path.join(HERE, "v3_spec_results.json"), "w", encoding="utf-8") as fh:
        json.dump(R, fh, indent=1)
    print("\nwrote", os.path.join(HERE, "v3_spec_results.json"))
