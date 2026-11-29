"""K09 script 6: fan flow needed to hold an exhaust-temperature limit; gas-hob scenarios."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s2_dome_balance as m

def need(limit, Tp, **kw):
    lo, hi = 0.5, 60.0
    if m.solve(Tp, hi, **kw)['Tg'] > limit:
        return float('inf')
    for _ in range(50):
        q = 0.5*(lo+hi)
        if m.solve(Tp, q, **kw)['Tg'] > limit:
            lo = q
        else:
            hi = q
    return q

cases = [
 ("electric/induction, bare cast iron, inlet 25", dict()),
 ("electric/induction, bare cast iron, inlet 33 (boundary-layer preheat)", dict(T_in_c=33)),
 ("electric/induction, searing 40% food 0.25 g/s, inlet 33", dict(T_in_c=33, f_food=0.4, mw_gs=0.25)),
 ("stainless eps .45 bare, inlet 33", dict(T_in_c=33, eps_pan=0.45)),
 ("gas tight: inlet 40, 3% leak @250, out 50", dict(T_in_c=40, f_leak=0.03, T_flue_c=250, T_out_env_c=50, dT_wall=20)),
 ("gas typical: inlet 45, 8% leak @250, out 60", dict(T_in_c=45, f_leak=0.08, T_flue_c=250, T_out_env_c=60, dT_wall=20)),
 ("gas poor: inlet 45, 20% leak @250, out 60", dict(T_in_c=45, f_leak=0.20, T_flue_c=250, T_out_env_c=60, dT_wall=20)),
]
for lim in (70, 85, 100):
    print(f"\nFlow (L/s at fan) needed to hold exhaust <= {lim} C")
    for name, kw in cases:
        print(f"  {name:66s} " + " | ".join(f"Tp={Tp}: {need(lim, Tp, **kw):5.1f}" for Tp in (230, 260, 290)))

print("\nExhaust temperature table for the gas 'typical' case and searing-with-food cases")
for name, kw in cases:
    print(" ", name)
    for Tp in (230, 260, 290):
        print("    Tp=%d: " % Tp + " | ".join(f"Q={q}: Tex {m.solve(Tp,q,**kw)['Tg']:4.0f} Tgl {m.solve(Tp,q,**kw)['Tgl']:4.0f}" for q in (3,5,7.5,10)))

# heat balance of the pan top side: open vs dome
import math
SIG=5.670374e-8
Tp=260+273.15
open_rad = 0.93*SIG*(Tp**4-298.15**4)*m.A_O
open_conv = 10*(m.A_F)*(260-25) + 7*m.A_W*(210-25)
r = m.solve(260,5)
dome_conv = 10*m.A_F*(260-r['Tg']) + 7*m.A_W*(210-r['Tg'])
print(f"\nPan top-side loss at 260 C: open pan rad {open_rad:.0f} W + conv {open_conv:.0f} W = {open_rad+open_conv:.0f} W ; "
      f"under dome (5 L/s): rad to glass {r['Q_rad_gl']:.0f} W + conv {dome_conv:.0f} W = {r['Q_rad_gl']+dome_conv:.0f} W")
