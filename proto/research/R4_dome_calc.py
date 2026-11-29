"""R4: numbers behind the dome-source report (run with python3).

Every input is tagged: [V4] cad/PARAMS_v4.md, [P1] proto/docs/P1_architecture.md 3.4,
[K09]/[K10] earlier knowledge reports (recalled values), [S#] search number in
R4_search_log.txt, (est.) an assumption made here.
"""
import math

R_OUT = 172.0          # [V4] outer sphere radius
HOLE_V4 = 46.0         # [V4] hole radius (dia 92)
HOLE_P1 = 49.5         # [P1] PC dome hole radius (dia 99)
EDGE_V4 = 140.0        # [V4] glass edge radius (dia 280)
Z0 = math.sqrt(R_OUT**2 - HOLE_V4**2)   # sphere centre is Z0 below z = 0 at r 46

def z_outer(r, R=R_OUT):
    return math.sqrt(R**2 - r**2) - Z0

def zone_area(r1, r2, R):
    """area of a spherical zone between radii r1 < r2 on a sphere of radius R"""
    h = math.sqrt(R**2 - r1**2) - math.sqrt(R**2 - r2**2)
    return 2 * math.pi * R * h

print("=== 1. The dome as drawn (V4 sphere) ===")
rise = z_outer(HOLE_V4) - z_outer(EDGE_V4)
sag280 = R_OUT - math.sqrt(R_OUT**2 - EDGE_V4**2)
print(f"rise of outer surface, hole edge r46 to rim r140: {rise:.1f} mm")
print(f"full-cap sagitta over 280 mm (no hole): {sag280:.1f} mm")
for r in (46, 49.5, 100, 140):
    slope = math.degrees(math.asin(r / R_OUT))
    print(f"  slope below horizontal at r {r}: {slope:.1f} deg")
r_in = R_OUT - 3.0
print(f"inside height at r 100 below the outer top at the hole (3 mm wall): "
      f"{math.sqrt(r_in**2-100**2)-Z0:.1f} mm")

print("\n=== 2. Glass and plastic masses for the 280 mm dome (hole 92 or 99) ===")
mats = [("tempered soda-lime", 2.50, (3.0, 3.2, 4.0)),
        ("borosilicate 3.3", 2.23, (3.3, 5.0)),
        ("polycarbonate", 1.20, (3.0,)),
        ("PSU", 1.24, (3.0,)), ("PPSU", 1.29, (3.0,)), ("PEI", 1.27, (3.0,))]
for hole_r in (HOLE_V4, HOLE_P1):
    A = zone_area(hole_r, EDGE_V4, R_OUT - 1.5)   # mid-surface, 3 mm wall approx
    print(f" hole dia {2*hole_r:.0f}: mid-surface area {A/100:.0f} cm2 = {A/1e6:.4f} m2 (no flange)")
    for name, rho, ts in mats:
        for t in ts:
            m = A * t * rho / 1000.0
            print(f"   {name:20s} {t:.1f} mm: {m:5.0f} g")

print("\n=== 3. Hole size against the one-third rule [P04: Viracon] ===")
for od in (274.0, 276.0, 280.0, 300.0):
    print(f" OD {od:.0f}: max hole by 1/3 rule {od/3:.1f} mm; "
          f"92 mm = {92/od*100:.1f} %, 99 mm = {99/od*100:.1f} %")
lig = (276 - 92) / 2
print(f" ligament (hole edge to glass edge) at OD 276 / hole 92: {lig:.0f} mm "
      f"= {lig/4:.0f} x a 4 mm thickness (rule: at least 2 t) [P04]")

print("\n=== 4. Thermal stress, first order [K10: sigma = E a dT/(1-nu)] ===")
glasses = {"soda-lime": (70e3, 9.0e-6, 0.22), "borosilicate 3.3": (64e3, 3.3e-6, 0.20)}
for name, (E, a, nu) in glasses.items():
    k = E * a / (1 - nu)
    row = ", ".join(f"dT {dT} K: {k*dT:5.0f} MPa (hole edge ~{0.5*k*dT:4.0f})"
                    for dT in (60, 100, 140))
    print(f" {name:17s} {k:.2f} MPa/K -> {row}")
print(" Allowable (recalled, [K10]/[K09]): annealed soda-lime edge ~30-50 MPa short term;"
      " tempered soda-lime adds 90-120 MPa surface compression (ASTM C1048 min 69);"
      " annealed borosilicate long-term design ~7-10 MPa, short-term ~20-40 MPa (est.).")

print("\n=== 5. Machining a high-heat clear plastic dome from a block ===")
blk_mm3 = 310 * 310 * 80
blk_in3 = blk_mm3 / 16387.064
psu_rate = (316.99 / (12 * 3 * 3), 161.19 / (0.375 * 12 * 12))   # [S8] $/in3
print(f" block 310 x 310 x 80 mm = {blk_mm3/1e6:.2f} L = {blk_in3:.0f} in3")
print(f" PSU retail $/in3 from [S8]: {psu_rate[0]:.2f} (Zoro block), {psu_rate[1]:.2f} (Interstate sheet)")
psu_cost = [blk_in3 * r for r in psu_rate]
print(f" PSU block stock alone: ${min(psu_cost):.0f}-{max(psu_cost):.0f}")
# resin price ratios from K09 (per kg): PSU 9-14, PPSU 18-28, PEI 17-25
for name, ratio in (("PEI", (17/14, 25/9)), ("PPSU", (18/14, 28/9))):
    print(f" {name} block by K09 resin-price ratio {ratio[0]:.1f}-{ratio[1]:.1f}x PSU: "
          f"${min(psu_cost)*ratio[0]:.0f}-{max(psu_cost)*ratio[1]:.0f} (very rough)")
sheet_in3 = 16 * 16 * 0.125
print(f" thermoforming sheet instead: 16 x 16 x 1/8 in PSU = {sheet_in3:.0f} in3 -> "
      f"${sheet_in3*min(psu_rate):.0f}-{sheet_in3*max(psu_rate):.0f} of sheet")

print("\n=== 6. Faceted and windowed domes: how far flat glass is from the sphere ===")
R_IN = R_OUT - 3.0
def chord_sag(R, c):
    return R - math.sqrt(R**2 - (c / 2)**2)
for c in (60, 80, 100):
    print(f" flat pane spanning {c} mm of the R{R_IN:.0f} inside surface: "
          f"mid-span gap {chord_sag(R_IN, c):.1f} mm")
# single-tier cone from the hole edge to the rim along the meridian
th1 = math.asin(49.5 / R_IN); th2 = math.asin(140 / R_IN)
dth = th2 - th1
chord = 2 * R_IN * math.sin(dth / 2)
print(f" one-tier cone hub->rim: meridian chord {chord:.0f} mm, sphere bulges "
      f"{R_IN*(1-math.cos(dth/2)):.1f} mm above it; cone slope "
      f"{math.degrees((th1+th2)/2):.0f} deg vs sphere {math.degrees(th1):.0f}-{math.degrees(th2):.0f} deg")
print(f" two-tier: bulge {R_IN*(1-math.cos(dth/4)):.1f} mm, kink between tiers "
      f"{math.degrees(dth/2):.0f} deg")
for N in (8, 12, 16, 24):
    dev = 140 * (1 - math.cos(math.pi / N))
    top_w = 2 * 49.5 * math.tan(math.pi / N); bot_w = 2 * 140 * math.tan(math.pi / N)
    print(f" N = {N:2d} facets: polygon flat {dev:.1f} mm inside the circle at r 140; "
          f"pane width {top_w:.0f} mm at the hub, {bot_w:.0f} mm at the rim")

print("\n=== 7. DN 250 desiccator lid as a stand-in (dimensions [S6]; wall and knob est.) ===")
a = 274 / 2
for knob, wall, fl_t in ((30, 5, 10), (40, 6, 12)):
    h = 122 - knob - fl_t           # dome rise above the flange top (est.)
    R = (a**2 + h**2) / (2 * h)
    A = 2 * math.pi * R * h
    m_dome = A * wall * 2.23 / 1000
    m_fl = math.pi * (160**2 - 137**2) * fl_t * 2.23 / 1000
    m_hole = math.pi * 47.5**2 * wall * 2.23 / 1000
    print(f" knob {knob}, wall {wall}, flange {fl_t} mm: rise {h} mm on 274 mm (R {R:.0f}), "
          f"mass about {m_dome + m_fl - m_hole:.0f} g after a 95 mm hole")

print("\n=== 8. Existing-mould check: slope at the hole edge for other radii ===")
for R in (150, 172, 200, 240):
    s = 280**2 / 4
    print(f" R {R}: slope at r 46 {math.degrees(math.asin(46/R)):.1f} deg, "
          f"full-cap sag over 280 mm {R - math.sqrt(R**2 - s):.0f} mm")

print("\n=== 9. Taped-shut hole ring (ruling 8.9) on a tempered dome: hole rules [P04] ===")
n, d, r_ring = 12, 10.0, 118.0
for r_edge in (137.0, 138.0, 140.0):
    print(f" glass edge r {r_edge:.0f}: hole edge to glass edge {r_edge - (r_ring + d/2):.0f} mm "
          f"(rule: >= 2 t = 8 mm at 4 mm)")
pitch = 2 * math.pi * r_ring / n
print(f" pitch {pitch:.1f} mm, clear gap between holes {pitch - d:.1f} mm (rule: >= 2 t); "
      f"hole {d:.0f} mm >= thickness")
print(f" hole areas: 92 mm hole {math.pi*4.6**2:.1f} cm2; 8 mm knob hole {math.pi*0.4**2:.2f} cm2; "
      f"10 mm {math.pi*0.5**2:.2f} cm2")
