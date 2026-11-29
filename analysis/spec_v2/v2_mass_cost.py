"""PanHalo V2 spec draft: geometric glass mass, design-to mass allocation and BOM/cost roll-up (K12 formula)."""
import math
pi = math.pi
# glass: spherical zone R210 between r46 and r140
R = 210.0
z = lambda r: math.sqrt(R*R - r*r)
h = z(46) - z(140)
A_glass = 2*pi*R*h
print(f"glass zone rise {h:.2f} mm, area {A_glass:.0f} mm2; 3.0 mm {A_glass*3.0*2.5e-3:.0f} g; 3.2 mm {A_glass*3.2*2.5e-3:.0f} g")
for r in [46, 50, 56, 60, 62, 66, 70, 80, 100, 120, 128, 139, 140]:
    print(f"  r {r}: glass top z {z(r)-z(46):6.2f}, slope {math.degrees(math.asin(r/R)):.1f} deg")
# allocation (g) - design-to targets
parts = [
 ("Glass dome Ø280 x 3.0 mm (3.2 mm: +32 g)", "dome", A_glass*3.0*2.5e-3),
 ("Stepped silicone rim (section ≤0.75 cm2)", "dome", 0.75*2*pi*14.1*1.15),
 ("Hub, PPS-GF40", "dome", 32),
 ("Clamp nut + 6 posts, PPS-GF40", "dome", 16),
 ("Gaskets G1/G2 + check-skirt G6", "dome", 7),
 ("Basket cup 304 0.35 mm + flame-trap sleeve", "basket", 70),
 ("Cartridge (caps 28, pleat pack 19, honeycomb 26, seals/magnet 3)", "cartridge", 76),
 ("Puck: deck 30, wheel 10, motor 18, upper shell 25, felt 4, guard 6, misc 7", "puck", 100),
 ("Head + neck: cell pack 50, PCB 9, shells 25, light guide + cap 4", "knob", 88),
]
tot = 0
groups = {}
for n, g, m in parts:
    tot += m; groups[g] = groups.get(g, 0) + m
    print(f"{n:70s} {m:6.0f}")
print("total", round(tot), groups)
print("module (puck+knob)", groups['puck']+groups['knob'], " dishwasher load (dome+basket)", round(groups['dome']+groups['basket']))
# CG / lift
W = tot*9.81e-3
print(f"lid weight {W:.2f} N")
# rim mass check
print("rim", 0.75*2*pi*14.1*1.15)

# ---- BOM
bom = [
 ("Glass dome, Ø280, 3.0-3.2 mm, Ø92 polished hole, frit bands", 3.20, 2.40),
 ("Stepped rim, platinum silicone, warm grey", 1.90, 1.40),
 ("Hub, PPS-GF40", 1.10, 0.75),
 ("Clamp nut with posts, PPS-GF40", 0.70, 0.45),
 ("Gaskets G1, G2; check-skirt G6 (LSR)", 0.45, 0.30),
 ("Basket cup 304 drawn + pierced + bead-blast", 2.40, 1.70),
 ("Flame-trap sleeve 2 x 40-mesh 304, welded in", 0.70, 0.45),
 ("Cartridge, fitted (pleat pack, honeycomb, caps, seals, magnet)", 2.40, 1.70),
 ("Puck deck + skirt + bellmouth, PBT-GF30 V-0", 0.90, 0.60),
 ("Upper shell + struts + motor boss, PBT-GF20 V-0", 0.90, 0.60),
 ("Head shells (2), neck, battery door, PBT V-0", 1.20, 0.80),
 ("Halo light guide (opal PC) + floating cap", 0.50, 0.35),
 ("Inlet guard (perf. 304) + PET felt liner", 0.45, 0.30),
 ("Fan: Ø80 BC wheel + outer-rotor 5 V BLDC, balanced", 4.50, 3.20),
 ("Cell pack: 18650 3.0 Ah 75 C class, PCM, TCO, NTC, fuse", 3.80, 3.00),
 ("PCBA Ø68 4-layer, coated, programmed, tested", 6.80, 5.00),
 ("Harness/FPC, glass NTC, 150 C thermostat, Hall, grommets, screws", 1.00, 0.70),
 ("Packaging: kraft box, pulp insert, manual, 0.5 m USB-C cable", 2.80, 2.10),
]
m1 = sum(b[1] for b in bom); m10 = sum(b[2] for b in bom)
print(f"\nmaterials 1k {m1:.2f}  10k {m10:.2f}")
exw1 = (m1*1.035 + 3.00)*1.15 + 0.50
exw10 = (m10*1.025 + 2.20)*1.10 + 0.15
print(f"ex-works 1k {exw1:.2f}  10k {exw10:.2f}")
for lab, ex, fr, assist in [("1k", exw1, 4.55, 4.0), ("10k", exw10, 1.19, 0.8)]:
    for tname, t in [("Low 10%", 0.10), ("Mid 35%", 0.35)]:
        landed = ex + fr + (ex*1.01 + assist)*(t + 0.0047)
        print(f"  landed {lab} {tname}: {landed:.1f}")
# cost-down at 10k
cd = [("1S-wound motor + 2-5.5 V sine driver, delete 5 V boost", 0.90), ("CH32V003-class MCU", 0.85),
      ("glass 3.0 mm at volume, 2nd source", 0.30), ("PCBA consolidation (2-layer)", 0.60), ("honeycomb second source", 0.20)]
s = sum(c[1] for c in cd)
m10cd = m10 - s
exw10cd = (m10cd*1.025 + 2.0)*1.10 + 0.15
print(f"cost-down -{s:.2f} -> materials {m10cd:.2f}, ex-works 10k {exw10cd:.2f}")
# cartridge consumable cost
cart = [("media (glass F9 + 2 PET scrims) 0.124 m2", 0.30), ("honeycomb Ø66 x 22", 0.65), ("top cap + chimney (PP-GF30)", 0.35), ("bottom cap", 0.15),
        ("potting PA hot-melt", 0.15), ("lip seal + cup bead (TPE 2K or LSR)", 0.20), ("magnet N42SH", 0.05), ("assembly + test", 0.35), ("foil pouch", 0.08)]
print("cartridge 1k", round(sum(c[1] for c in cart), 2))
