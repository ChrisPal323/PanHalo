"""PanHalo V2 design-spec sizing script (supports docs/V2_design_spec_draft.md).

Final geometry: slot 6.5 mm at r42 -> 5.5 mm at the posts (r58) -> 4.5 mm exit at r66; make-up K-sum x1.25 (CFD T_Q5 calibration);
F9/E10-low glass radial pack OD124/ID62 x 26 mm net (77 pleats); 200 cpsi honeycomb Ø66 x 22 mm; 5 mm exhaust reveal at r61.

Reuses the element functions of analysis/model/panhalo_model.py with the V2 spec geometry:
- Ø280 x 3.2 mm tempered dome, R210, Ø92 hole
- PPS hub (outer sleeve + well) + PPS clamp nut with 6 slot posts
- make-up: puck base shadow gap -> under-deck channel -> annulus r36.5-42 -> 4 mm radial slot -> exit r66
- consumable: radial pleated E10 glass cylinder OD124/ID62 x 25 mm net + honeycomb carbon plug Ø66 x 20
- 304 basket cup Ø128 with perforated band + 2 x 40-mesh flame-trap sleeve, solid tray
- puck: Ø80 scroll-less backward-curved wheel, 12 mm vaneless gap, felt-lined 360° collector,
  4.5 mm exhaust reveal at r 61
z = 0 at glass top surface at hole edge.  Flows Q are referred to room air (25 C) like the model.
"""
import math, sys, json
sys.path.insert(0, "/home/user/panhalo/analysis/model")
import numpy as np
import panhalo_model as m

R_AIR_ROOM = m.rho_air(25.0)
CP = 1007.0

# ---------------------------------------------------------------- heat pickup
# CFD (analysis/cfd/results.json): heat into air 190 / 271 / 344 W at 3 / 5 / 7.5 L/s,
# empty 230 C pan, electric/induction, 0.3 g/s water.  Quadratic fit in Q.
Qc = np.array([3.0, 5.0, 7.5]); Pc = np.array([190.0, 271.0, 344.0])
coef = np.polyfit(Qc, Pc, 2)
def heat_W(Q_Lps, scale=1.0):
    return scale * float(np.polyval(coef, Q_Lps))

def gas_state(Q_Lps, scale=1.0, T_in=25.0):
    mdot = R_AIR_ROOM * Q_Lps * 1e-3
    T = T_in + heat_W(Q_Lps, scale) / (mdot * CP)
    # humidity from 0.3 g/s evaporation
    ms = m.moist_state(Q_Lps * 1e-3, 0.3e-3, T, {"T_C": 25.0, "p_Pa": 101325.0, "RH": 0.5, "T_makeup_C": None})
    rho = m.rho_air(T, 101325.0, ms["w"])
    mu = m.mu_air(T)
    Qg = (mdot + 0.3e-3) / rho      # hot volume flow incl. vapour
    return dict(T=T, rho=rho, mu=mu, Qg=Qg, mdot=mdot, dew=ms["T_dew_C"], RH=ms["RH"], P=heat_W(Q_Lps, scale))

def q(rho, V):
    return 0.5 * rho * V * V

# ---------------------------------------------------------------- geometry (m)
G = dict(
    # make-up path
    r_inlet=0.0615, h_inlet=0.0065,        # puck-base shadow gap (effective, between skirt lip and hub flange edge)
    r_chan_in=0.042, h_chan=0.0065,         # under-deck channel at the annulus entry
    r_ann_o=0.0420, r_ann_i=0.0365, ribs=6, rib_t=0.0012, L_ann=0.011,
    slot_h=0.0045, r_slot_in=0.0420, r_slot_out=0.066, posts=6, post_d=0.003,
    # fume path below glass
    r_basket=0.0640, band_h=0.025, band_open=0.40, band_hole=0.003, band_t=0.0004,
    r_mesh=0.0633, mesh_layers=2, mesh_mpi=40.0, mesh_wire=0.00018,
    cyl_od=0.124, cyl_id=0.062, cyl_H=0.026, pitch_id=0.0025, t_media=0.00055,
    media="MERV15_glass",
    # carbon honeycomb in the chimney
    hc_d=0.066, hc_L=0.022, hc_cpsi=200.0, hc_wall=0.00030,
    # puck
    guard_d=0.074, guard_open=0.63, guard_hole=0.004, guard_t=0.0005,
    eye_d=0.052, plenum_gap=0.0040,
    D2=0.080, b2=0.0085, blades=7,
    r_collector=0.058, slot_ex_r=0.061, slot_ex_h=0.0050, strut_block=0.10,
)

# ---------------------------------------------------------------- areas
A = {}
A["inlet gap (puck base, r61.5)"] = 2*math.pi*G["r_inlet"]*G["h_inlet"]
A["under-deck channel at r42"] = 2*math.pi*G["r_chan_in"]*G["h_chan"]
A["annulus (net of ribs)"] = math.pi*(G["r_ann_o"]**2-G["r_ann_i"]**2) - G["ribs"]*G["rib_t"]*(G["r_ann_o"]-G["r_ann_i"])
A["slot inlet r42"] = 2*math.pi*G["r_slot_in"]*0.0065
A["slot at posts r58 (net)"] = 2*math.pi*0.058*0.0055 - G["posts"]*G["post_d"]*0.0055
A["slot exit r66"] = 2*math.pi*G["r_slot_out"]*0.0045
A["basket band gross"] = 2*math.pi*G["r_basket"]*G["band_h"]
A["basket band open"] = A["basket band gross"]*G["band_open"]
A["mesh sleeve face"] = 2*math.pi*G["r_mesh"]*G["band_h"]
A["cartridge outer face"] = math.pi*G["cyl_od"]*G["cyl_H"]
A["core (ID62)"] = math.pi*(G["cyl_id"]/2)**2
# honeycomb
pitch_hc = 0.0254/math.sqrt(G["hc_cpsi"])
ch = pitch_hc - G["hc_wall"]
OFA = (ch/pitch_hc)**2
A["honeycomb face"] = math.pi*(G["hc_d"]/2)**2
A["honeycomb open"] = A["honeycomb face"]*OFA
A["guard face (Ø74)"] = math.pi*(G["guard_d"]/2)**2
A["fan eye (Ø52)"] = math.pi*(G["eye_d"]/2)**2
A["wheel exit (π D2 b2)"] = math.pi*G["D2"]*G["b2"]
A["exhaust reveal (net of struts)"] = 2*math.pi*G["slot_ex_r"]*G["slot_ex_h"]*(1-G["strut_block"])

# pleat geometry (model cylinder convention: pitch defined at the inner tips)
cart = {"type": "cylinder", "cyl_od_m": G["cyl_od"], "cyl_height_m": G["cyl_H"],
        "pleat_depth_m": (G["cyl_od"]-G["cyl_id"])/2, "pleat_pitch_m": G["pitch_id"],
        "usable_frac": 0.95, "tip_width_m": 0.0002, "diameter_m": 0.0, "frame_margin_m": 0.0}
geo = m.pleat_geometry(cart, G["t_media"])
A["media (net)"] = geo["A_media"]

media_db = m.load_media()
med = media_db["media"][G["media"]]
meta = media_db["_meta"]
mu_ref = m.mu_air(meta["T_ref_C"])

# pleat channel factor for a radial pack: dirty channels open at OD (wide), clean at ID (narrow)
n = 160
x = np.linspace(0, 1, n+1)
w_od = math.pi*G["cyl_od"]/geo["n_pleats"] - 2*G["t_media"]   # dirty-channel mouth at OD
w_id = math.pi*G["cyl_id"]/geo["n_pleats"] - 2*G["t_media"]   # clean-channel mouth at ID
w_up = np.maximum(w_od*(1-x), 0.0002)
w_dn = np.maximum(w_id*x, 0.0002)
R_over_mu = med["dp_ref_Pa"]/meta["v_ref_mps"]/mu_ref
pf = m.pleat_channel_factor(cart["pleat_depth_m"], geo["flank_m"], w_up, w_dn, R_over_mu)

def budget(Q_Lps, scale=1.0, T_in=25.0, load_mult=1.0, cold=False):
    st = gas_state(Q_Lps, scale, T_in)
    if cold:
        st = dict(T=25.0, rho=R_AIR_ROOM, mu=m.mu_air(25.0), Qg=Q_Lps*1e-3, mdot=R_AIR_ROOM*Q_Lps*1e-3,
                  dew=float("nan"), RH=float("nan"), P=0.0)
    rho_a, mu_a = m.rho_air(T_in), m.mu_air(T_in)
    Qrim = 0.10e-3 if Q_Lps >= 3 else 0.07e-3     # laminar rim seepage (lead note 3f: 0.05-0.25 L/s)
    Qa = Q_Lps*1e-3 - 0.3e-3*(0 if cold else 1)/rho_a*0 - Qrim   # make-up through the air-wash (vapour ignored on the cold side)
    d = {}
    # ---- make-up path (cold room air)
    V_in = Qa/A["inlet gap (puck base, r61.5)"]
    V_ch = Qa/A["under-deck channel at r42"]
    V_an = Qa/A["annulus (net of ribs)"]
    V_si = Qa/A["slot inlet r42"]
    V_so = Qa/A["slot exit r66"]
    mk = {}
    mk["inlet gap K0.5"] = 0.5*q(rho_a, V_in)
    mk["radiused entry into annulus K0.5"] = 0.5*q(rho_a, max(V_ch, V_an))
    Dh = 2*(G["r_ann_o"]-G["r_ann_i"])
    f = m.duct_friction_factor(rho_a*V_an*Dh/mu_a, 96.0)
    mk["annulus friction"] = f*G["L_ann"]/Dh*q(rho_a, V_an)
    mk["turn into slot K0.7 (R4)"] = 0.7*q(rho_a, V_si)
    mk["slot friction r42-66"] = m.radial_slot_friction(Qa, G["slot_h"], G["r_slot_in"], G["r_slot_out"], rho_a, mu_a)
    mk["posts K0.3"] = 0.3*q(rho_a, Qa/A["slot at posts r58 (net)"])
    mk["slot exit K1.0"] = 1.0*q(rho_a, V_so)
    mk["check-skirt opening 1.5 Pa"] = 1.5 if Q_Lps > 0.5 else 0.0
    d["make-up path (= dome under-pressure)"] = 1.25*sum(mk.values())   # x1.25 calibration to CFD T_Q5 (K-sum 8.6 vs CFD 11 Pa)
    rho, mu, Qg = st["rho"], st["mu"], st["Qg"]
    # ---- basket band + turn
    Vb = Qg/A["basket band gross"]
    Kb = m.K_perforated(G["band_open"], G["band_t"]/G["band_hole"])
    d["basket band + turn"] = (Kb + 0.5)*q(rho, Vb)
    # ---- mesh sleeve (flame trap)
    fm = m.screen_open_fraction(G["mesh_wire"], G["mesh_mpi"])
    Vm = Qg/A["mesh sleeve face"]
    Rew = rho*(Vm/fm)*G["mesh_wire"]/mu
    d["flame-trap mesh (2 x 40-mesh)"] = G["mesh_layers"]*m.K_screen(fm, Rew)*q(rho, Vm)
    # ---- particulate media
    v_med = Qg/A["media (net)"]
    lin = (v_med/meta["v_ref_mps"])*(mu/mu_ref)
    d["particulate media (F9/E10-low glass)"] = med["dp_ref_Pa"]*lin*load_mult
    d["pleat channels"] = (pf-1.0)*med["dp_ref_Pa"]*lin*load_mult + 0.3*q(rho, Qg/A["cartridge outer face"])
    # ---- core turn + diffuser into honeycomb
    d["core turn + diffuser"] = 0.6*q(rho, Qg/A["core (ID62)"])
    # ---- honeycomb carbon (laminar square channels, f.Re = 57 -> 28.4 coefficient as K06)
    u_ch = Qg/A["honeycomb open"]
    d["carbon honeycomb"] = 28.4*mu*G["hc_L"]*u_ch/ch**2 + 1.0*q(rho, u_ch)
    # ---- guard + bellmouth eye + curtain
    Vg = Qg/A["guard face (Ø74)"]
    d["inlet guard (perforated, 63 %)"] = m.K_perforated(G["guard_open"], G["guard_t"]/G["guard_hole"])*q(rho, Vg)
    d["bellmouth eye K0.15"] = 0.15*q(rho, Qg/A["fan eye (Ø52)"])
    # ---- exhaust: collector (felt-lined, 2 gentle turns) + reveal exit
    V_ex = Qg/A["exhaust reveal (net of struts)"]
    d["collector + reveal exit K1.2"] = 1.2*q(rho, V_ex)
    tot = sum(d.values())
    # honeycomb NTU (laminar, Sh 3.5 developing), odorant D 8e-6 at 25 C
    D = 8e-6*((st["T"]+273.15)/298.15)**1.75
    NTU = 4*3.5*D*G["hc_L"]/(ch**2*u_ch)
    eta_c = 1-math.exp(-NTU)
    eta_mpps = m.media_efficiency(med["eta_mpps"], v_med, meta["v_ref_mps"], meta["efficiency_velocity_exponent"])
    vel = dict(inlet_gap=V_in, channel=V_ch, annulus=V_an, slot_in=V_si, slot_exit=V_so,
               band_approach=Vb, band_holes=Vb/G["band_open"], mesh_face=Vm,
               cart_face=Qg/A["cartridge outer face"], media_cm_s=v_med*100,
               core=Qg/A["core (ID62)"], hc_face=Qg/A["honeycomb face"], hc_channel=u_ch,
               guard=Vg, eye=Qg/A["fan eye (Ø52)"], wheel_exit_radial=Qg/A["wheel exit (π D2 b2)"],
               reveal=V_ex)
    return dict(Q=Q_Lps, st=st, dp=d, mk=mk, total=tot, dome=d["make-up path (= dome under-pressure)"],
                vel=vel, NTU=NTU, eta_c=eta_c, eta_mpps=eta_mpps, ebct_ms=G["hc_L"]/(Qg/A["honeycomb face"])*1e3,
                res_ms=G["hc_L"]/u_ch*1e3)

# ---------------------------------------------------------------- fan
# 80 mm BC wheel: K04 design-target curve (82 mm, 4500 rpm) scaled to D2 = 80 mm by fan laws.
fan = m.Fan("custom_bc80_target")
Dr = G["D2"]/0.082
def fan_dp(Qg, rpm, rho):
    s = rpm/4500.0
    # scale: Q ~ s D^3, dp ~ s^2 D^2 rho
    Qn = Qg/(s*Dr**3)
    dpn = float(np.interp(Qn, fan.Q, fan.dP, right=0.0))
    return s*s*Dr*Dr*(rho/1.2)*dpn
def rpm_for(Qg, dp, rho):
    lo, hi = 300.0, 20000.0
    for _ in range(80):
        mid = 0.5*(lo+hi)
        if fan_dp(Qg, mid, rho) < dp: lo = mid
        else: hi = mid
    return 0.5*(lo+hi)

def duty_dBA(Qg, dp):      # K04 catalog scroll-blower fit, bare, free field, 1 m
    return 1.0 + 10*math.log10(Qg*1e3) + 20*math.log10(dp)

cell = m.load_batteries()["cells"]["liion_18650_3000"]

def mode(Q, label, scale=1.0, T_in=25.0, load_mult=1.0, eta_ww=0.24):
    b = budget(Q, scale, T_in, load_mult)
    st = b["st"]
    rpm = rpm_for(st["Qg"], b["total"], st["rho"])
    u2 = math.pi*G["D2"]*rpm/60
    psi = b["total"]/(st["rho"]*u2**2)
    P_air = st["Qg"]*b["total"]
    P_el = P_air/eta_ww + 0.10     # wheel+motor+driver wire-to-air incl. 0.1 W fixed
    L_fc = duty_dBA(st["Qg"], b["total"])
    L_bc = L_fc - 3.0
    L_law = 46.5 + 50*math.log10(rpm/4500.0) + 70*math.log10(Dr)    # fan-law from K04 target rating
    P_load = P_el + 0.12            # MCU, LEDs, sensing
    rt = m.battery_runtime(cell, P_load, 0.90, 0.85, 1.0, 15.0)
    return dict(label=label, b=b, rpm=rpm, u2=u2, psi=psi, P_air=P_air, P_el=P_el, P_load=P_load,
                L_fc=L_fc, L_bc=L_bc, L_law=L_law, bpf=G["blades"]*rpm/60, rt=rt)

if __name__ == "__main__":
    out = {}
    print("=== areas (cm2) ===")
    for k, v in A.items():
        print(f"{k:38s} {v*1e4:8.2f}")
    print(f"pleats: n={geo['n_pleats']}, flank={geo['flank_m']*1e3:.1f} mm, media net {geo['A_media']:.4f} m2, "
          f"pitch OD {math.pi*G['cyl_od']/geo['n_pleats']*1e3:.2f} mm, w_od {w_od*1e3:.2f} w_id {w_id*1e3:.2f} mm, channel factor {pf:.3f}")
    print(f"honeycomb: pitch {pitch_hc*1e3:.3f} mm, channel {ch*1e3:.3f} mm, OFA {OFA:.3f}, volume {A['honeycomb face']*G['hc_L']*1e6:.1f} cm3, "
          f"block mass @0.45 g/cm3 {A['honeycomb face']*G['hc_L']*1e6*0.45:.1f} g")
    print()
    for Q in [2.5, 3.0, 4.0, 5.0, 6.0, 7.5]:
        b = budget(Q)
        st = b["st"]
        print(f"--- Q = {Q} L/s: T_exh {st['T']:.1f} C, heat {st['P']:.0f} W, Qhot {st['Qg']*1e3:.2f} L/s, dew {st['dew']:.1f} C, RH {st['RH']*100:.0f}%")
        for k, v in b["dp"].items():
            print(f"   {k:42s} {v:7.1f}")
        print(f"   {'TOTAL clean':42s} {b['total']:7.1f}   dome {b['dome']:.1f} Pa")
        print("   make-up parts:", {k: round(v, 2) for k, v in b["mk"].items()})
        print("   velocities:", {k: round(v, 2) for k, v in b["vel"].items()})
        print(f"   eta_MPPS(E10, mech) {b['eta_mpps']*100:.0f}%  honeycomb NTU {b['NTU']:.2f} eta {b['eta_c']*100:.0f}%  EBCT {b['ebct_ms']:.1f} ms  channel residence {b['res_ms']:.1f} ms")
    print()
    print("=== cold bench (25 C, no heat) ===")
    for Q in [3.0, 4.0, 6.0]:
        b = budget(Q, cold=True)
        print(f"Q {Q}: total {b['total']:.1f} Pa, dome {b['dome']:.1f}, media {b['dp']['particulate media (F9/E10-low glass)']:.1f}, carbon {b['dp']['carbon honeycomb']:.1f}")
    print()
    print("=== fan modes (80 mm BC wheel, K04 target scaled; wire-to-air 24 %) ===")
    for Q, lab, sc, Tin, lm in [(3.0, "Quiet", 1.0, 25, 1.0), (4.0, "Normal", 1.0, 25, 1.0), (6.0, "Boost", 1.0, 25, 1.0),
                                (4.0, "Normal, loaded (media x1.6)", 1.0, 25, 1.6), (6.0, "Boost, loaded", 1.0, 25, 1.6),
                                (4.0, "Normal, 260 C pan (heat x1.2)", 1.2, 25, 1.0),
                                (4.0, "Normal, gas (make-up 45 C, heat x1.3)", 1.3, 45, 1.0),
                                (6.0, "Boost, gas (make-up 45 C, heat x1.3)", 1.3, 45, 1.0),
                                (2.5, "Simmer floor", 1.0, 25, 1.0)]:
        r = mode(Q, lab, sc, Tin, lm)
        st = r["b"]["st"]
        rt = r["rt"]
        print(f"{lab:38s} Q {Q} L/s hot {st['Qg']*1e3:.2f} T {st['T']:.0f} C  dp {r['b']['total']:.0f} Pa  dome {r['b']['dome']:.1f}  rpm {r['rpm']:.0f} "
              f"u2 {r['u2']:.1f}  psi {r['psi']:.2f}  Pair {r['P_air']:.2f} W  Pel {r['P_el']:.2f} W  "
              f"dBA FC {r['L_fc']:.1f} BC {r['L_bc']:.1f} law {r['L_law']:.1f}  BPF {r['bpf']:.0f} Hz  "
              f"I_cell {rt['I_A']:.2f} A  runtime {rt['runtime_min']:.0f} min")
