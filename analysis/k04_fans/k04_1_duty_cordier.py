import numpy as np
from math import pi, sqrt, log10

rho = 1.20
# ---------- 1. duty points and system curve ----------
duty = {'low': (3.0, 80.0), 'normal': (5.0, 150.0), 'boost': (7.5, 250.0)}
# fit dp = a Q + b Q^2 through low & normal
A = np.array([[3.0, 9.0], [5.0, 25.0]]); bvec = np.array([80.0, 150.0])
a, b = np.linalg.solve(A, bvec)
print("system fit: a=%.3f Pa/(L/s), b=%.4f Pa/(L/s)^2; dp(7.5)=%.1f" % (a, b, a*7.5+b*7.5**2))
def sys_dp(Q, k=1.0):  # Q in L/s
    return k*(a*Q + b*Q*Q)
for nm,(Q,dp) in duty.items():
    print(nm, Q, dp, "air power W = %.3f" % (Q*1e-3*dp), " sys=%.1f"%sys_dp(Q))
print("loaded (x1.35):", [round(sys_dp(Q,1.35),1) for Q in (3,5,7.5)])

# ---------- 2. Cordier ----------
def cordier_Ns(Ds):
    return 9.0*Ds**-2.103 if Ds <= 2.84 else 3.25*Ds**-1.126
def cordier_eta(Ds):
    return 0.149+0.625*Ds-0.125*Ds**2 if Ds<=2.5 else 0.864+0.0531*Ds-0.0106*Ds**2
print("\nCordier (Wright fit), rho=1.2")
for nm,(Q,dps) in duty.items():
    dpt = dps*1.2   # total ~ static +20 %
    Y = dpt/rho; Qm = Q*1e-3
    for D in (0.075, 0.080, 0.085, 0.090, 0.100):
        Ds = D*Y**0.25/sqrt(Qm)
        Ns = cordier_Ns(Ds)
        om = Ns*Y**0.75/sqrt(Qm)
        rpm = om*60/(2*pi); u = om*D/2
        psi = 2*Y/u**2; phi = 4*Qm/(pi*D*D*u)
        print("%-6s D=%3.0f mm dpt=%5.0f Ds=%.2f Ns=%.3f rpm=%5.0f u=%.1f psi_t=%.2f phi=%.3f eta_cordier=%.2f" % (nm, D*1e3, dpt, Ds, Ns, rpm, u, psi, phi, cordier_eta(Ds)))
# axial / mixed alternatives at normal
Q=5e-3; Y=180/rho
for Ns in (0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0):
    # invert cordier
    Ds_c = (3.25/Ns)**(1/1.126)
    if Ds_c < 2.84: Ds_c = (9.0/Ns)**(1/2.103)
    om = Ns*Y**0.75/sqrt(Q); D = Ds_c*sqrt(Q)/Y**0.25
    print("Ns=%.1f  Ds=%.2f  D=%.0f mm  rpm=%.0f  u=%.1f m/s" % (Ns, Ds_c, D*1e3, om*60/2/pi, om*D/2))
