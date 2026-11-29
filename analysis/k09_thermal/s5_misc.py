"""K09 script 5: rim-leak / air-wash pressure numbers and small hand calcs."""
import math

RHO_A = 1.184


def rho(Tc):
    return 101325 / (287.05 * (Tc + 273.15))


print("Rim-leak inflow vs dome under-pressure (Cd=0.65).  perimeter 0.88 m")
print("  dp Pa | gap 0.1 mm | gap 0.3 mm | gap 0.75 mm | 2 cast-iron pour spouts (120 mm2) |   air-wash slot jet (Cd 0.8) m/s")
for dp in (1, 2, 3, 5, 8, 10, 15):
    row = f"  {dp:4d}  |"
    for gap in (0.1e-3, 0.3e-3, 0.75e-3):
        A = 0.88 * gap
        q = 0.65 * A * math.sqrt(2 * dp / RHO_A)
        row += f"  {q*1e3:5.2f} L/s  |"
    q = 0.65 * 120e-6 * math.sqrt(2 * dp / RHO_A)
    row += f"        {q*1e3:5.2f} L/s                 |    {0.8*math.sqrt(2*dp/RHO_A):4.1f}"
    print(row)

print("\nSame leak when the gas outside the rim is 250 C flue gas (rho %.3f): volume and MASS fraction of a 5 L/s (60 C) exhaust" % rho(250))
m_ex = 5e-3 * rho(60)
for dp in (2, 5, 10, 15):
    for gap in (0.1e-3, 0.3e-3, 0.75e-3):
        A = 0.88 * gap + 0.0
        q = 0.65 * A * math.sqrt(2 * dp / rho(250))
        mfl = q * rho(250)
        print(f"  dp={dp:2d} Pa gap={gap*1e3:4.2f} mm: {q*1e3:5.2f} L/s hot = {mfl*1e3:5.2f} g/s = {100*mfl/m_ex:4.0f}% of exhaust mass; "
              f"adds {mfl*1100*(250-25):5.0f} W -> +{mfl*1100*(250-25)/(m_ex*1006):4.0f} K on exhaust")

print("\nStack (buoyancy) pressure of hot dome gas: (rho_amb-rho_hot)*g*h")
for Tg in (60, 100, 150, 200):
    for h in (0.06, 0.11):
        print(f"  gas {Tg} C, height {h*1e3:.0f} mm: {(RHO_A-rho(Tg))*9.81*h:5.2f} Pa")

# closed-lid reflux condensation rate
print("\nClosed ordinary lid: heat loss of a 100 C glass lid to a 25 C room and the condensate it returns")
SIG = 5.670374e-8
A = 0.0732
for Tg in (90, 100):
    dT = Tg - 25
    q = 2.6 * dT ** 0.25 * A * dT + 0.88 * SIG * A * ((Tg + 273.15) ** 4 - 298.15 ** 4)
    print(f"  lid {Tg} C: loses {q:4.0f} W -> condenses {q/2257:5.3f} g/s = {q/2257*60:4.1f} g/min = {q/2257*480:4.0f} g in 8 min")

# mount conductances
print("\nMount conductance examples")
G_naive = 0.2 * (0.33 * 0.008) / 0.0015
G_lugs = 3 * 0.35 * (6e-3 * 4e-3) / 5e-3
G_lip = 0.2 * (0.33 * 0.0015) / 0.004
G_air = 0.03 * 0.003 / 0.003
G_rad = 0.2 * 4 * SIG * 380 ** 3 * 0.003
print(f"  flat silicone gasket 8 mm wide x 1.5 mm thick on full ring: {G_naive:.2f} W/K")
print(f"  3 PPS lugs 6x4 mm x 5 mm long: {G_lugs:.4f} ; silicone lip seal 1.5 mm contact, 4 mm path: {G_lip:.3f} ; 3 mm air gap over 30 cm2: {G_air:.3f} ; radiation: {G_rad:.4f}"
      f" ; total {G_lugs+G_lip+G_air+G_rad:.3f} W/K")
G_neck_pl = 0.3 * (2 * math.pi * 0.0275 * 0.002) / 0.010
G_wires = 2 * 0.33e-6 * 390 / 0.03
print(f"  knob neck: plastic wall {G_neck_pl:.4f} W/K ; two 22 AWG copper wires 30 mm: {G_wires:.4f} W/K")

# differential expansion
print("\nDifferential thermal expansion on the 105 mm glass hole, 20 -> 150 C")
for name, a in (("304 stainless collar", 17.3e-6), ("430 stainless collar", 10.4e-6), ("PPS-GF40 (avg)", 30e-6), ("silicone", 270e-6)):
    print(f"  {name:22s}: {(a-9.0e-6)*105*130:6.3f} mm on diameter")
print(f"  silicone rim on 300 mm glass edge, +100 K: {(270e-6-9e-6)*300*100:.1f} mm on diameter -> needs >= {(270e-6-9e-6)*100*100:.1f}% pre-stretch")

# deep draw blank
d, h = 92.0, 35.0
D = math.sqrt(d * d + 4 * d * h)
print(f"\nBasket cup dia {d} x {h} deep: blank {D:.0f} mm, draw ratio {D/d:.2f} (single draw OK below ~2.0)")

# equivalent open area of 5 L/s at buoyant velocities
for v in (0.3, 0.5):
    print(f"5 L/s at {v} m/s = {5e-3/v*1e4:.0f} cm2 of free opening")

# thermal stress in glass for restrained gradient
print("\nThermal stress per kelvin (E*alpha/(1-nu)): soda-lime %.2f MPa/K ; borosilicate %.2f MPa/K" %
      (72e3 * 9e-6 / (1 - 0.22), 64e3 * 3.3e-6 / (1 - 0.2)))

# tray drip capacity
print("\nTray (dia 90 mm) liquid capacity with a 5 mm lip: %.0f mL" % (math.pi * 45 ** 2 * 5 / 1000))

# glass time constant
for t, C in ((3.2, 492), (4.0, 615)):
    print(f"glass {t} mm: C={C} J/K ; with ~2.0 W/K total loss -> tau {C/2.0/60:.1f} min")

# run-on energy
for P, tmin in ((1.0, 5), (1.5, 10), (1.5, 20)):
    print(f"run-on {P} W for {tmin} min = {P*tmin/60:.2f} Wh = {100*P*tmin/60/10:.1f}% of a 10 Wh cell")
