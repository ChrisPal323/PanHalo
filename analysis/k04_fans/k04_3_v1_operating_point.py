import numpy as np
from math import pi, sqrt, log10
from scipy.optimize import brentq
rho=1.2; mu=1.81e-5
FC = np.array([[0,1.00],[0.15,0.90],[0.30,0.80],[0.45,0.68],[0.60,0.52],[0.75,0.34],[0.90,0.14],[1.0,0.0]])
y=lambda x: np.interp(x,FC[:,0],FC[:,1])
Qmax=8.73e-3; Pso=121.0

def davies(alpha, df, L):   # Pa per (m/s)
    return mu*L*64*alpha**1.5*(1+56*alpha**3)/df**2

def v1_system(Q, Cd=0.70, Aholes=16*pi/4*0.005**2, pad=(0.10,25e-6), carbon_a=40.0, Afilt=0.8*pi/4*0.095**2, leak_area=0.0):
    # Q m3/s through filter; holes+leak in parallel upstream
    Ain = Cd*Aholes + 0.62*leak_area
    dp_in = 0.5*rho*(Q/Ain)**2
    v = Q/Afilt
    dp_screen = 2.5*0.5*rho*v**2
    dp_foam = (mu/7e-8*0.004)*v + rho*400*0.004*v**2
    dp_pad = davies(pad[0],pad[1],0.003)*v
    dp_carbon = carbon_a*v
    Aslots = 20*0.003*0.018
    dp_out = 0.5*rho*(Q/(0.62*Aslots))**2
    # inlet eye turning loss ~1 dyn head at eye
    dp_eye = 1.0*0.5*rho*(Q/(pi/4*0.06**2))**2
    return dict(inlet=dp_in, screen=dp_screen, foam=dp_foam, pad=dp_pad, carbon=dp_carbon, slots=dp_out, eye=dp_eye)

def solve(**kw):
    f=lambda Q: y(Q/Qmax)*Pso - sum(v1_system(Q,**kw).values())
    Q=brentq(f,1e-6,Qmax)
    return Q, v1_system(Q,**kw)

print("hole area mm2:", 16*pi/4*5**2, " filter eff area cm2: %.1f"%(0.8*pi/4*9.5**2))
for label,kw in [("central", {}),
                 ("optimistic (open pad, Cd .8)", dict(Cd=0.80, pad=(0.07,30e-6), carbon_a=20.0)),
                 ("pessimistic (dense pad, Cd .62)", dict(Cd=0.62, pad=(0.15,20e-6), carbon_a=60.0)),
                 ("central + rim leak = hole area", dict(leak_area=16*pi/4*0.005**2))]:
    Q,parts = solve(**kw)
    tot=sum(parts.values())
    print("%-34s Q=%.2f L/s (%.1f CFM) = %.0f%% of free air; dp=%.0f Pa; parts: %s; air power %.2f W; hole velocity %.1f m/s" % (
        label, Q*1e3, Q*1e3*2.119, 100*Q/Qmax, tot, {k: round(v,1) for k,v in parts.items()}, Q*tot, Q/(16*pi/4*0.005**2)))
# what would it take to push 5 L/s through V1 stack
Q=5e-3; p=v1_system(Q); print("V1 path at 5 L/s:", {k: round(v,1) for k,v in p.items()}, "total", round(sum(p.values())), "Pa, air power %.2f W"%(Q*sum(p.values())))
Q=3e-3; p=v1_system(Q); print("V1 path at 3 L/s:", {k: round(v,1) for k,v in p.items()}, "total", round(sum(p.values())), "Pa")
# max air power of V1 blower
xs=np.linspace(0,1,1001); pw=xs*Qmax*y(xs)*Pso; i=pw.argmax(); print("V1 max air power %.3f W at x=%.2f Q=%.2f L/s dp=%.0f Pa -> eff vs 3 W = %.1f%%"%(pw[i],xs[i],xs[i]*Qmax*1e3,y(xs[i])*Pso,100*pw[i]/3))
# back-calc wheel diameter from 121 Pa @ 3300 rpm
for psi in (1.2,1.34,1.5,1.76,2.0):
    u=sqrt(121/(0.5*rho*psi)); D=u/(pi*3300/60); print("psi_so=%.2f -> u=%.1f m/s D=%.0f mm"%(psi,u,D*1e3))
# Delta psi check
for nm,D,rpm,P in [("BFB1012H D71",0.071,3600,189),("BFB1012H D76",0.076,3600,189),("BFB0712H D60",0.060,3400,152),("BFB0712H D64",0.064,3400,152),("BFB0512HH D42",0.042,6000,188)]:
    u=pi*D*rpm/60; print(nm,"u=%.1f psi_so=%.2f"%(u,P/(0.5*rho*u*u)))
