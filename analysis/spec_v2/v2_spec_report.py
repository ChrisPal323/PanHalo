"""Prints the tables used in docs/V2_design_spec_draft.md (areas, velocities, pressure budget, fan modes, energy)."""
import math, json
import v2_spec_sizing as S
import panhalo_model as m

modes = [2.5, 3.0, 4.0, 5.0, 6.0, 7.5]
res = {Q: S.budget(Q) for Q in modes}
print("AREAS cm2")
for k, v in S.A.items(): print(f"  {k}: {v*1e4:.1f}")
print(f"  pleat n {S.geo['n_pleats']}, media {S.geo['A_media']:.4f} m2, factor {S.pf:.3f}")
print("\nVELOCITIES m/s (hot side at local gas state)")
keys = list(res[4.0]['vel'].keys())
print("  " + "key".ljust(20) + "".join(f"{Q:>7}" for Q in modes))
for k in keys:
    print("  " + k.ljust(20) + "".join(f"{res[Q]['vel'][k]:7.2f}" for Q in modes))
print("\nPRESSURE Pa")
for k in res[4.0]['dp']:
    print("  " + k.ljust(44) + "".join(f"{res[Q]['dp'][k]:7.1f}" for Q in modes))
print("  TOTAL".ljust(46) + "".join(f"{res[Q]['total']:7.1f}" for Q in modes))
print("\nSTATE")
for Q in modes:
    st = res[Q]['st']; b = res[Q]
    print(f"  Q {Q}: T {st['T']:.1f} heat {st['P']:.0f} W Qhot {st['Qg']*1e3:.2f} dew {st['dew']:.1f} RH {st['RH']*100:.0f}% dome {b['dome']:.1f} etaMPPS {b['eta_mpps']*100:.0f} hcNTU {b['NTU']:.2f} hc_eta {b['eta_c']*100:.0f} EBCT {b['ebct_ms']:.1f} ms")
print("\nLOADED (media x1.6 = 'filter due') and x2.0")
for lm in [1.6, 2.0]:
    print("  ", lm, [round(S.budget(Q, load_mult=lm)['total'],1) for Q in [3.0, 4.0, 6.0]])
print("\nCOLD bench totals", [round(S.budget(Q, cold=True)['total'],1) for Q in [3.0,4.0,5.0,6.0]])
print("\nFAN MODES")
out = {}
for Q, lab, sc, Tin, lm in [(2.5,"Simmer floor",1,25,1),(3.0,"Quiet",1,25,1),(4.0,"Normal",1,25,1),(6.0,"Boost",1,25,1),
                            (4.0,"Normal loaded x1.6",1,25,1.6),(6.0,"Boost loaded x1.6",1,25,1.6),
                            (4.0,"Normal 260C pan",1.2,25,1),(4.0,"Normal gas 45C make-up",1.3,45,1),(6.0,"Boost gas",1.3,45,1),
                            (6.0, "Boost gas loaded", 1.3, 45, 1.6)]:
    r = S.mode(Q, lab, sc, Tin, lm)
    st = r['b']['st']
    print(f"  {lab:24s} Q{Q} hot {st['Qg']*1e3:.2f} T{st['T']:.0f} dp {r['b']['total']:.0f} dome {r['b']['dome']:.1f} rpm {r['rpm']:.0f} u2 {r['u2']:.1f} psi {r['psi']:.2f} "
          f"Pair {r['P_air']:.2f} Pel {r['P_el']:.2f} Pload {r['P_load']:.2f} FC {r['L_fc']:.1f} BC {r['L_bc']:.1f} law {r['L_law']:.1f} BPF7 {r['bpf']:.0f} BPF11 {11*r['rpm']/60:.0f} Icell {r['rt']['I_A']:.2f}")
    out[lab] = r
# energy per cook: 12 min Auto (10 min normal + 2 min boost) + 5 min run-on at quiet
cell = S.cell
E_cell = cell['V_nom']*cell['capacity_Ah']      # 10.8 Wh
usable = E_cell*0.85
reserve = 0.15*E_cell
def wh(lab, minutes): return out[lab]['P_load']/0.90*minutes/60
cook = wh("Normal",10)+wh("Boost",2)+wh("Quiet",5)
cook_hard = wh("Normal loaded x1.6",8)+wh("Boost loaded x1.6",4)+wh("Quiet",5)
print(f"\nENERGY: cell {E_cell:.1f} Wh, usable {usable:.2f}, user-visible after 15% reserve {usable-reserve:.2f} Wh")
print(f"  typical cook {cook:.3f} Wh -> {(usable-reserve)/cook:.1f} cooks; end-of-life cell (x0.8): {(usable*0.8-reserve)/cook:.1f}")
print(f"  hard cook (loaded filter, 4 min boost) {cook_hard:.3f} Wh -> {(usable-reserve)/cook_hard:.1f} cooks")
print(f"  continuous normal {(usable-reserve)/(out['Normal']['P_load']/0.9):.2f} h, quiet {(usable-reserve)/(out['Quiet']['P_load']/0.9):.2f} h, boost {(usable-reserve)/(out['Boost']['P_load']/0.9):.2f} h")
print(f"  reserve {reserve:.2f} Wh runs quiet for {reserve/(out['Quiet']['P_load']/0.9)*60:.0f} min")
# cell current worst case: boost loaded at 3.0 V, 88% eff
for lab in ["Boost loaded x1.6", "Boost gas loaded"]:
    P = out[lab]['P_load']
    print(f"  {lab}: P_load {P:.2f} W, cell current at 3.0 V/88% = {P/0.88/3.0:.2f} A, at 3.6 V = {P/0.88/3.6:.2f} A")
