#!/usr/bin/env python3
"""K10 calculations: dome geometry/mass, hole rules, forming strain, glass stress,
polycarbonate forming, cutting speeds, instrument sizing, printed-part volumes, bayonet lugs.
Pure python (math only).  Run:  python3 k10_calc.py
"""
import math
pi = math.pi
SIG = 5.670374e-8


def hdr(s):
    print("\n" + "=" * 100 + "\n" + s + "\n" + "=" * 100)


# ---------------------------------------------------------------------------------------------
hdr("1. DOME GEOMETRY AND MASS")


def cap_from_edge_drop(a, rh, drop):
    """sphere radius R such that z(rh)-z(a) = drop (outer surface)."""
    lo, hi = a * 1.0001, 5.0
    for _ in range(200):
        R = 0.5 * (lo + hi)
        d = math.sqrt(R * R - rh * rh) - math.sqrt(R * R - a * a)
        if d > drop:
            lo = R
        else:
            hi = R
    return R


cases = {
    "A  brief/K09: glass 300, hole 110, hole edge 55 above rim plane": (0.150, 0.055, 0.055),
    "A' brief    : glass 300, hole 104, hole edge 55 above rim plane": (0.150, 0.052, 0.055),
    "B  CAD v2   : glass 250, hole 112, edge drop 40": (0.125, 0.056, 0.040),
}
geo = {}
for name, (a, rh, drop) in cases.items():
    R = cap_from_edge_drop(a, rh, drop)
    H = R - math.sqrt(R * R - a * a)                 # virtual apex sag above rim plane
    A_zone = 2 * pi * R * drop                       # sphere zone area (outer surface)
    A_capfull = pi * (a * a + H * H)
    area_ratio = A_capfull / (pi * a * a)
    s_arc = R * math.asin(a / R)                     # meridian arc length axis -> edge
    slope_edge = math.degrees(math.asin(a / R))
    slope_hole = math.degrees(math.asin(rh / R))
    V_cap = pi * H * (3 * a * a + H * H) / 6
    geo[name] = dict(a=a, rh=rh, R=R, H=H, A=A_zone, slope_hole=slope_hole)
    print(f"\n{name}")
    print(f"   sphere R = {R*1e3:6.1f} mm   virtual apex sag H = {H*1e3:5.1f} mm   H/D = {H/(2*a):.3f}")
    print(f"   glass area (zone) = {A_zone:.4f} m2   slope at hole edge {slope_hole:4.1f} deg, at glass edge {slope_edge:4.1f} deg")
    print(f"   full-cap/flat area ratio = {area_ratio:.3f} (+{(area_ratio-1)*100:.1f} % area)   meridian arc {s_arc*1e3:.1f} mm vs chord radius {a*1e3:.0f} "
          f"(+{(s_arc/a-1)*100:.1f} %)   hoop strain at edge if arc is inextensible {(a/s_arc-1)*100:.1f} %")
    print(f"   enclosed cap volume = {V_cap*1e3:.2f} L")
    for mat, rho, t in (("tempered soda-lime 3.2", 2500, 3.2), ("tempered soda-lime 4.0", 2500, 4.0),
                        ("borosilicate 3.3 float 3.3", 2230, 3.3), ("borosilicate pressed 5.0", 2230, 5.0),
                        ("PC 3.0", 1200, 3.0), ("PC 2.0", 1200, 2.0), ("cast acrylic 3.0", 1190, 3.0),
                        ("PPSU 2.5", 1290, 2.5), ("PMP 2.5", 833, 2.5),
                        ("304 stainless 0.6", 7900, 0.6), ("aluminium 1.0", 2700, 1.0)):
        print(f"      {mat:28s} {A_zone*t*1e-3*rho*1e3:7.0f} g")

print("\nReference standard lid: 280 mm, rise 32 mm ->", f"area ratio {1+(32/140)**2:.3f}")
print("High-dome wok lid: 320 mm, rise 75 mm ->", f"area ratio {1+(75/160)**2:.3f}")

print("\nFlat discs (area = pi (a^2 - rh^2)):")
for a, rh in ((0.150, 0.055), (0.150, 0.054), (0.125, 0.056), (0.1525, 0.054)):
    A = pi * (a * a - rh * rh)
    row = "   ".join(f"{t:.1f} mm: {A*t*1e-3*2500*1e3:5.0f} g" for t in (3.2, 4.0, 5.0, 6.0))
    print(f"   OD {a*2e3:5.0f} / hole {rh*2e3:4.0f}: area {A:.4f} m2   soda-lime {row}   boro 3.3 mm: {A*3.3e-3*2230*1e3:4.0f} g   PC 3 mm: {A*3e-3*1200*1e3:4.0f} g")

# ---------------------------------------------------------------------------------------------
hdr("2. HOLE RULES (ASTM C1048-type) APPLIED TO THE TWO GEOMETRIES")
for name, D, dh, t in (("A brief 300/104", 300, 104, 4.0), ("A brief 300/110", 300, 110, 4.0), ("A brief 300/110", 300, 110, 3.2),
                       ("B CAD 250/112", 250, 112, 3.2), ("B CAD 250/112", 250, 112, 4.0)):
    lig = (D - dh) / 2
    print(f"{name:18s} t={t:.1f}: hole/D = {dh/D:.3f} (guide <= 0.333 -> max hole {D/3:.0f} mm)   ring width {lig:.0f} mm = {lig/t:.1f} t "
          f"(min edge distance = max(6, 2t) = {max(6, 2*t):.1f} mm)   min hole dia = max(6.4, t) = {max(6.4, t):.1f} mm")

# ---------------------------------------------------------------------------------------------
hdr("3. GLASS STRESS CHECKS")
g = 9.81
# 3a membrane stress from lifting the whole lid by the knob (load enters at hole edge)
for name, W_kg, rh, slope, t in (("B CAD (dome assy 0.84 kg hangs from the hole edge)", 0.84, 0.056, 17.6, 3.2e-3),
                                 ("A brief (0.95 kg)", 0.95, 0.055, 15.0, 4.0e-3)):
    for dyn in (1, 4, 10):
        W = W_kg * g * dyn
        N = W / (2 * pi * rh * math.sin(math.radians(slope)))
        print(f"{name:52s} dyn x{dyn:<2d}: N_phi = {N:7.0f} N/m  -> sigma = {N/t/1e6:6.3f} MPa")
# 3b thermal stress at a free hole edge that is colder (or hotter) than the bulk by dT:  sigma = E alpha dT
mats = {"soda-lime": (72e9, 9.0e-6, 0.22), "borosilicate 3.3": (64e9, 3.25e-6, 0.20), "polycarbonate": (2.35e9, 68e-6, 0.38)}
print("\nEdge stress E*alpha per kelvin and full-restraint surface stress E*alpha/(1-nu) per kelvin:")
for m, (E, al, nu) in mats.items():
    print(f"   {m:18s} edge {E*al/1e6:5.3f} MPa/K    restrained surface {E*al/(1-nu)/1e6:5.3f} MPa/K")
print("\nHole-edge tension for a colder edge (dT = bulk - edge):")
for dT in (30, 45, 60, 100):
    print(f"   dT = {dT:3d} K : " + "   ".join(f"{m}: {E*al*dT/1e6:5.1f} MPa" for m, (E, al, nu) in mats.items()))
print("\nAllowable thermal dT implied by a design edge stress (sigma_allow / (E alpha)):")
for m, sig in (("annealed soda-lime, ground edge, design 22-27 MPa", (22e6, 27e6)),):
    E, al, nu = mats["soda-lime"]
    print(f"   {m}: {sig[0]/(E*al):.0f} to {sig[1]/(E*al):.0f} K")
E, al, nu = mats["borosilicate 3.3"]
print(f"   annealed borosilicate 3.3, design 25 MPa: {25e6/(E*al):.0f} K (Schott quotes RTG about 90-110 K, RTS 175 K <= 3.8 mm)")
E, al, nu = mats["soda-lime"]
print(f"   tempered soda-lime, edge compression 67 MPa + 40 MPa base strength: {(67e6+40e6)/(E*al):.0f} K (industry figure about 200 K)")

# ---------------------------------------------------------------------------------------------
hdr("4. THERMAL LOOK-ALIKE OF MULE DOME MATERIALS")
rows = (("soda-lime glass 4.0 mm", 1.0, 2500, 840, 4.0e-3, 0.90),
        ("soda-lime glass 3.2 mm", 1.0, 2500, 840, 3.2e-3, 0.90),
        ("304 stainless 0.6 mm", 16.2, 7900, 500, 0.6e-3, 0.20),
        ("304 stainless 0.8 mm", 16.2, 7900, 500, 0.8e-3, 0.20),
        ("aluminium 1.0 mm", 200.0, 2700, 900, 1.0e-3, 0.10),
        ("polycarbonate 3.0 mm", 0.20, 1200, 1250, 3.0e-3, 0.90))
Tm = (273.15 + 95 + 298.15) / 2
print(f"{'material':26s} {'k*t W/K':>9s} {'rel.':>6s} {'rho*c*t J/m2K':>14s} {'rel.':>6s} {'eps':>5s} {'h_rad W/m2K (95C wall, 25C room)':>34s}")
kt0, c0 = 1.0 * 4.0e-3, 2500 * 840 * 4.0e-3
for n, k, rho, c, t, eps in rows:
    hr = 4 * eps * SIG * Tm ** 3
    print(f"{n:26s} {k*t:9.4f} {k*t/kt0:6.1f} {rho*c*t:14.0f} {rho*c*t/c0:6.2f} {eps:5.2f} {hr:20.1f}   (painted black eps 0.9: {4*0.9*SIG*Tm**3:.1f})")

# ---------------------------------------------------------------------------------------------
hdr("5. POLYCARBONATE THERMOFORMING NUMBERS")
rho, cp, k = 1200.0, 1250.0, 0.20
for t in (1.5e-3, 2.0e-3, 3.0e-3):
    print(f"\nsheet {t*1e3:.1f} mm")
    for h in (12.0, 25.0, 40.0):
        tau = rho * cp * t / (2 * h)
        Bi = h * (t / 2) / k
        for (T0, Toven, Tform) in ((25, 205, 185), (110, 205, 185)):
            tt = -tau * math.log((Toven - Tform) / (Toven - T0))
            print(f"   h={h:4.0f} W/m2K both sides: tau={tau:5.0f} s  Bi={Bi:4.2f}   {T0:3d}C -> {Tform}C in a {Toven}C oven: {tt/60:4.1f} min")
    # cooling to 120 C in 25 C air, free convection + radiation h ~ 15 both sides (dome off the buck)
    tau = rho * cp * t / (2 * 15.0)
    print(f"   cooling 185 -> 120 C in room air (h 15 both sides): {-tau*math.log((120-25)/(185-25))/60:4.1f} min")
    print(f"   heat released per m2 cooling 190 -> 100 C: {rho*cp*t*90/1e3:5.0f} kJ/m2")

print("\nFree-formed (blown or vacuum-drawn) cap: thickness after forming, uniform-thinning estimate")
for name, a, H in (("A 300 mm aperture, apex sag 61.6 mm", 0.150, None), ("B 250 mm aperture, apex sag 48.7 mm", 0.125, None)):
    key = [k_ for k_ in geo if k_.startswith(name[0] + " ")][0]
    H = geo[key]["H"]
    lam = 1 + (H / a) ** 2
    for t0 in (3.0, 2.0):
        print(f"   {name}: t0 {t0:.1f} -> mean {t0/lam:.2f} mm, apex {t0/lam**2:.2f} mm (h/a = {H/a:.3f})")
    R = geo[key]["R"]
    for sig in (0.3e6, 0.5e6, 1.0e6):
        p = 2 * sig * 3.0e-3 / R
        print(f"      forming pressure p = 2 sigma t / R with sigma = {sig/1e6:.1f} MPa, t = 3 mm, R = {R*1e3:.0f} mm: {p/1e3:5.1f} kPa ({p/6895:.1f} psi)")

# ---------------------------------------------------------------------------------------------
hdr("6. HOLE-SAW SPEEDS  n = v / (pi D)")
for D in (0.105, 0.108, 0.111):
    for mat, v in (("stainless, bi-metal saw", (10, 20)), ("stainless, carbide (TCT) cutter", (30, 60)),
                   ("aluminium, bi-metal saw", (50, 90)), ("polycarbonate, bi-metal saw", (60, 120)),
                   ("glass, electroplated diamond core", (100, 200))):
        print(f"   D={D*1e3:.0f} mm  {mat:36s} v = {v[0]}-{v[1]} m/min -> {v[0]/(pi*D):4.0f}-{v[1]/(pi*D):4.0f} rpm")
    print()

# ---------------------------------------------------------------------------------------------
hdr("7. INSTRUMENT SIZING")
rho_a, nu_a = 1.184, 1.55e-5
print("Inlet nozzle (Cd 0.97): dp = rho/2 * (Q/(Cd A))^2")
for d in (0.025, 0.030, 0.035):
    A = pi * d * d / 4
    print(f"   throat {d*1e3:.0f} mm: " + "   ".join(f"{Q} L/s: v={Q*1e-3/A:4.1f} m/s dp={0.5*rho_a*(Q*1e-3/(0.97*A))**2:5.1f} Pa" for Q in (3, 5, 7.5)))
print("Collector tube for a hot-wire traverse (mean velocity, Reynolds number):")
for d in (0.040, 0.050, 0.060, 0.075):
    A = pi * d * d / 4
    print(f"   tube {d*1e3:.0f} mm: " + "   ".join(f"{Q} L/s: {Q*1e-3/A:4.2f} m/s Re={Q*1e-3/A*d/nu_a:5.0f}" for Q in (3, 5, 7.5)))
print("Bag-fill method: time to fill a bag")
for V in (49, 113, 170):
    print(f"   {V} L bag: " + "   ".join(f"{Q} L/s: {V/Q:5.1f} s" for Q in (3, 5, 7.5)))
print("Inclined water manometer: 1 mm H2O = 9.81 Pa; at slope 1:10, 1 mm along the tube = 0.98 Pa")
print("Orifice/leak check: Q = Cd A sqrt(2 dp / rho):")
for A_cm2, dp in ((2.0, 9.0), (1.0, 5.0), (5.0, 3.0)):
    print(f"   {A_cm2} cm2 at {dp} Pa: {0.65*A_cm2*1e-4*math.sqrt(2*dp/rho_a)*1e3:.2f} L/s")

print("\nThermocouple radiation error inside the dome (bead sees pan and glass):")
Tpan, Tglass, Tgas, F = 533.0, 370.0, 335.0, 0.5
k_air, nu_g, Pr = 0.029, 1.95e-5, 0.70
for label, d, eps, shape in (("36 AWG bare bead 0.3 mm", 0.3e-3, 0.5, "sphere"), ("30 AWG bare bead 0.6 mm", 0.6e-3, 0.5, "sphere"),
                             ("1.5 mm sheathed probe", 1.5e-3, 0.5, "cyl"), ("3 mm sheathed probe", 3.0e-3, 0.5, "cyl")):
    for U in (0.2, 0.5, 1.0):
        Re = U * d / nu_g
        if shape == "sphere":
            Nu = 2 + 0.6 * Re ** 0.5 * Pr ** (1 / 3)
        else:
            Nu = 0.3 + 0.62 * Re ** 0.5 * Pr ** (1 / 3) / (1 + (0.4 / Pr) ** (2 / 3)) ** 0.25 * (1 + (Re / 282000) ** (5 / 8)) ** 0.8
        h = Nu * k_air / d
        # solve bead temperature
        Tb = Tgas
        for _ in range(200):
            q = eps * SIG * (F * Tpan ** 4 + (1 - F) * Tglass ** 4 - Tb ** 4)
            Tb = Tgas + q / h
        print(f"   {label:26s} U={U:3.1f} m/s  Re={Re:5.1f}  h={h:6.0f} W/m2K  reads high by {Tb-Tgas:5.1f} K")

# ---------------------------------------------------------------------------------------------
hdr("8. PRINTED-PART VOLUMES (from /home/user/panhalo/cad/out_v2/mass_table.json) AND PRICE MODEL")
parts = {"shell_cap": 27.41, "fan_deck": 21.82, "top_plate": 20.34, "handle_housing": 14.45, "impeller": 16.76,
         "shell_lower": 6.04, "struts": 0.94, "halo_ring": 0.61, "button": 0.23}
vol = sum(parts.values())
print(f"puck printed volume: {vol:.1f} cm3 in {len(parts)} parts; PA12 mass at 1.01 g/cm3: {vol*1.01:.0f} g")
six = ["shell_cap", "fan_deck", "top_plate", "handle_housing", "impeller", "shell_lower"]
v6 = sum(parts[p] for p in six)
print(f"six main parts: {v6:.1f} cm3")
for label, per_cm3, per_part, ship in (("CN bureau MJF PA12 dyed, low", 0.15, 1.5, 20), ("CN bureau MJF PA12 dyed, high", 0.40, 4.0, 40),
                                       ("US bureau MJF PA12 dyed, low", 0.70, 12.0, 0), ("US bureau MJF PA12 dyed, high", 1.60, 30.0, 15)):
    cost = v6 * per_cm3 + 6 * per_part
    print(f"   {label:32s}: parts ${cost:6.0f} + shipping ${ship:3d} = ${cost+ship:6.0f} per set (qty 1)")
print("Largest shell as a simple model: dia 120 x 35 mm, 2 mm wall, one closed end:",
      f"{(pi*120*35*2 + pi/4*120**2*2)/1e3:.0f} cm3 before ribs")

# ---------------------------------------------------------------------------------------------
hdr("9. SILICONE RIM (cast prototype) AND STRETCH FIT")
V_rim = 246.9  # cm3 from CAD
for sg in (1.12, 1.18, 1.24):
    print(f"   rim volume {V_rim:.0f} cm3 at s.g. {sg}: {V_rim*sg:.0f} g")
Rm = 0.5 * (118 + 165) / 1e3
A_cs = V_rim * 1e-6 / (2 * pi * Rm)
print(f"   mean section area = {A_cs*1e6:.0f} mm2 at mean radius {Rm*1e3:.1f} mm")
for E in (2.0e6, 3.0e6, 4.5e6):
    for eps in (0.03, 0.05):
        T = E * A_cs * eps
        print(f"   E={E/1e6:.1f} MPa, pre-stretch {eps*100:.0f} %: hoop tension {T:5.1f} N, radial line load on a 125 mm glass edge {T/0.125:5.0f} N/m")
da = (270e-6 - 9e-6)
print(f"   differential expansion silicone-glass: {da*1e6:.0f} ppm/K -> {da*100*100:.2f} % per 100 K; a 250 mm edge 'grows' {da*100*250:.1f} mm in diameter-equivalent per 100 K")
# cantilever of the silicone band between glass edge and pan rim
for L, tt in ((0.020, 0.006), (0.040, 0.006), (0.020, 0.008)):
    P = 0.9 * g / (2 * pi * (0.125 + L))
    Eps = 3.0e6 / (1 - 0.48 ** 2)
    I = tt ** 3 / 12
    print(f"   silicone band as cantilever L={L*1e3:.0f} mm, t={tt*1e3:.0f} mm, load {P:.1f} N/m: tip deflection {P*L**3/(3*Eps*I)*1e3:.2f} mm")

# ---------------------------------------------------------------------------------------------
hdr("10. BAYONET LUG (printed or stainless)")
W_lid = 1.19 - 0.22
F_design = 4 * W_lid * g
print(f"hanging mass below the bayonet {W_lid:.2f} kg -> static {W_lid*g:.1f} N; design load (x4 dynamic) {F_design:.0f} N; assume 2 of 3 lugs carry: {F_design/2:.0f} N each")
F = F_design / 2
for label, w, L, t, allow in (("PA12 MJF lug 16 x 2.5 x 3.0 mm at 100 C", 16e-3, 2.5e-3, 3.0e-3, 8e6),
                              ("PPS-CF FDM lug 16 x 2.5 x 3.0 mm at 150 C", 16e-3, 2.5e-3, 3.0e-3, 15e6),
                              ("304 foot 0.8 mm (CAD hook_foot_t), 16 x 2.5 mm", 16e-3, 2.5e-3, 0.8e-3, 140e6)):
    sig = 6 * F * L / (w * t * t)
    tau = 1.5 * F / (w * t)
    print(f"   {label:48s}: bending {sig/1e6:6.1f} MPa, shear {tau/1e6:5.2f} MPa, allowable {allow/1e6:.0f} MPa -> SF {allow/sig:5.1f}")
for mu in (0.5, 1.0):
    for Fseal in (10, 20, 40):
        print(f"   twist torque with seal force {Fseal} N at r 55 mm, mu {mu}: {mu*Fseal*0.055:.2f} N.m")

# ---------------------------------------------------------------------------------------------
hdr("11. INJECTION-MOULDED DOME: CLAMP FORCE AND RESIN")
for D in (0.300, 0.330):
    Ap = pi * D * D / 4 * 1e4
    print(f"   projected area dia {D*1e3:.0f} mm: {Ap:.0f} cm2 -> clamp at 0.35-0.55 t/cm2: {Ap*0.35:.0f}-{Ap*0.55:.0f} t")
A = geo[[k_ for k_ in geo if k_.startswith('A ')][0]]["A"]
for mat, rho_, price in (("PPSU 2.5 mm", 1290, (18, 28)), ("PMP 2.5 mm", 833, (9, 15)), ("PC 3.0 mm", 1200, (2.5, 3.5))):
    t = 2.5e-3 if "2.5" in mat else 3.0e-3
    m = A * t * rho_
    print(f"   {mat}: {m*1e3:.0f} g, resin ${m*price[0]:.2f}-{m*price[1]:.2f}")

# ---------------------------------------------------------------------------------------------
hdr("12. FREIGHT ARITHMETIC FOR GLASS SAMPLES")
for n in (5, 20, 50):
    box = 0.34 * 0.34 * 0.11
    dim = box * 1e6 / 5000
    actual = 0.75 + 0.35
    bill = max(dim, actual) * n
    print(f"   {n:2d} domes, each boxed 34x34x11 cm: DIM weight {dim:.2f} kg vs actual {actual:.2f} kg -> billable {bill:.0f} kg -> express at $7-11/kg: ${bill*7:.0f}-{bill*11:.0f}")

# ---------------------------------------------------------------------------------------------
hdr("13. OPEN AREA OF STOCK PERFORATED SHEET AND WIRE CLOTH")
for d, p in (("1/16", "3/32"), ("3/32", "5/32"), ("1/8", "3/16"), ("5/32", "3/16"), ("5/32", "7/32"), ("3/16", "1/4"), ("1/4", "3/8")):
    dd = eval(d) * 25.4
    pp = eval(p) * 25.4
    print(f"   round holes {d:>5s} in ({dd:4.2f} mm) on {p:>5s} in staggered centres: open area {90.69*(dd/pp)**2:4.1f} %")
for mesh, wire in ((12, 0.023), (16, 0.018), (20, 0.016), (30, 0.012), (40, 0.010), (60, 0.0075)):
    op = 1 / mesh - wire
    print(f"   {mesh:2d} mesh, wire {wire:.4f} in: opening {op*25.4:4.2f} mm, open area {(op*mesh)**2*100:4.1f} %")
band_d, band_h = 0.092, 0.024
print(f"   band dia 92 x 24 mm tall: gross {pi*band_d*band_h*1e4:.1f} cm2; at 40 % open {pi*band_d*band_h*1e4*0.4:.1f} cm2 -> 5 L/s hole velocity {5e-3/(pi*band_d*band_h*0.4):.2f} m/s; at 51 %: {5e-3/(pi*band_d*band_h*0.51):.2f} m/s")

# ---------------------------------------------------------------------------------------------
hdr("14. BUILD-PLAN COST ROLL-UPS (USD, low / high; recalled prices, see report for confidence tags)")


def roll(title, items):
    lo = sum(i[1] for i in items)
    hi = sum(i[2] for i in items)
    print(f"\n{title}")
    for n, a, b in items:
        print(f"   {n:78s} {a:6.0f} {b:6.0f}")
    print(f"   {'TOTAL':78s} {lo:6.0f} {hi:6.0f}")
    return lo, hi


mule = [
    ("12 in aluminium domed fry-pan cover or 13 in aluminium wok lid (flow mule)", 10, 20),
    ("12 in stainless basting cover (gas / thermal mule)", 13, 25),
    ("hole saw 4-1/4 or 4-3/8 in bi-metal + arbor (or carbide sheet-metal cutter)", 25, 45),
    ("4 in tri-clamp weld ferrule 304 + 2 silicone gaskets + mesh screen gasket", 18, 35),
    ("basket stand-in: stainless cup + perforated tart rings or perforated 304 sheet", 15, 45),
    ("304 wire cloth 20 mesh, 12 x 12 in", 10, 25),
    ("rim: donor universal lid (also the baseline lid) + food-grade silicone tubing", 23, 37),
    ("food-grade RTV, aluminium foil tape, polyimide tape", 26, 35),
    ("fan: reuse V1 blower, or two 75 x 30 / 97 x 33 mm 12 V blowers + PWM controller", 0, 38),
    ("trial filter media (carbon cabin filter) or V1 stack", 0, 20),
    ("printed adapters in ASA / PETG from stock filament", 5, 10),
    ("high-temperature flat black paint (thermal mule only)", 8, 12),
    ("borosilicate sight-glass disc 75-100 mm (optional window)", 0, 15),
]
m_lo, m_hi = roll("(i) WEEKEND FLOW MULE - hardware", mule)

inst = [
    ("SDP810-125Pa + SDP810-500Pa differential sensors, Pico, tubing", 80, 105),
    ("4-channel type K logger + five fine-gauge thermocouples", 80, 180),
    ("infrared thermometer with adjustable emissivity", 15, 30),
    ("hot-wire anemometer (optional if the nozzle method is used)", 0, 130),
    ("two optical particle sensors (PMS5003 / SPS30 class) + logger", 40, 110),
    ("NDIR CO2 sensor 0-10,000+ ppm + CO2 source and rotameter (K03 Test 4)", 80, 160),
    ("smoke pencil / incense / small fog machine + green line laser", 20, 75),
    ("scales: 5 kg x 1 g and 500 g x 0.01 g", 25, 40),
    ("USB measurement microphone or Class 2 sound level meter", 80, 150),
    ("portable induction hob 1.8 kW (if not owned)", 0, 120),
    ("thermal camera phone module (optional)", 0, 300),
]
i_lo, i_hi = roll("INSTRUMENT KIT - one-time, shared by all three builds", inst)

alpha = [
    ("clear dome A: polycarbonate sheet 3 mm, two 24 x 24 in blanks + forming rig materials", 95, 170),
    ("clear dome B: flat tempered glass disc 300 mm with ground 108-112 mm hole (US glass shop)", 60, 150),
    ("stainless laser-cut parts, two sets (flange, clamp ring, deflector, band, tray, hook ring)", 90, 220),
    ("MJF PA12 dyed black, two puck sets, Chinese bureau incl. express shipping and duty", 90, 215),
    ("hot ring / fan deck: PPS-CF or PAHT-CF filament, or bureau high-temperature SLA", 60, 150),
    ("impeller variants (SLA or MJF) or a catalogue blower", 20, 90),
    ("motor / fan hardware (K04)", 15, 40),
    ("battery, charger, boost, MCU, LEDs, NTCs (K08 stage A/B)", 60, 120),
    ("platinum silicone kit, pigment, mould filament; silicone sheet 1.5 + 3 mm; O-ring cord", 95, 150),
    ("three hand-built cartridges (media, carbon, frames)", 30, 60),
    ("fasteners, heat-set inserts, ball plungers, springs", 25, 45),
    ("finishing supplies: abrasives, citric acid, clear coat", 20, 30),
]
a_lo, a_hi = roll("(ii) ALPHA PROTOTYPE - one working unit plus spares", alpha)

cos_once = [
    ("glass: sample / bending-tool fee", 150, 800),
    ("glass: 20 domes at $6-15", 120, 300),
    ("glass: express freight for 20 boxed domes (51 kg billable)", 356, 560),
    ("import duty and brokerage on the glass shipment (10-55 % of goods + fee)", 30, 250),
    ("stainless: spinning mandrel or weld fixture; passivation / electropolish lot charge", 250, 1050),
    ("silicone rim: segmented printed mould + kit, or factory sample rims", 60, 200),
]
c1_lo, c1_hi = roll("(iii) COSMETIC UNITS - one-time costs", cos_once)
cos_unit = [
    ("puck shells MJF PA12 dyed + vapour-smoothed (US bureau at qty 5) or Chinese bureau + finishing", 60, 260),
    ("hot ring / bayonet parts in PPS-CF or machined PPS", 40, 150),
    ("stainless collar, clamp ring, deflector, basket, tray, mesh (spun or laser-cut and welded)", 60, 160),
    ("fan, cell, PCBA, LEDs, wiring", 90, 180),
    ("silicone rim material, gaskets, light ring", 25, 50),
    ("two cartridges", 20, 40),
    ("fasteners, inserts, labels, finishing", 15, 35),
]
c2_lo, c2_hi = roll("(iii) COSMETIC UNITS - per unit", cos_unit)
for n in (3, 5):
    print(f"   {n} cosmetic units: ${c1_lo + n*c2_lo:.0f} to ${c1_hi + n*c2_hi:.0f}  (per unit ${(c1_lo + n*c2_lo)/n:.0f} to ${(c1_hi + n*c2_hi)/n:.0f})")
print(f"\nPROGRAMME TOTAL (mule + instruments + alpha + 5 cosmetic units): ${m_lo+i_lo+a_lo+c1_lo+5*c2_lo:.0f} to ${m_hi+i_hi+a_hi+c1_hi+5*c2_hi:.0f}")
