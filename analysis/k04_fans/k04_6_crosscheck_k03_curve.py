# Cross-check of K04 fan candidates against the system curve published in K03 (section 3.10),
# "optimised" layout, 70 Pa cartridge: actual flow at fan 3.9 / 6.0 / 8.7 L/s,
# clean 49 / 92 / 162 Pa, loaded 79 / 137 / 227 Pa, "as drawn" clean 59 / 117 / 215 Pa.
import numpy as np
from math import log10, pi, sqrt
from scipy.optimize import brentq
FC = np.array([[0,1.00],[0.15,0.90],[0.30,0.80],[0.45,0.68],[0.60,0.52],[0.75,0.34],[0.90,0.14],[1.0,0.0]])
BC = np.array([[0,1.00],[0.20,0.93],[0.40,0.80],[0.50,0.71],[0.60,0.60],[0.80,0.33],[1.0,0.0]])
y=lambda s,x: np.interp(x,s[:,0],s[:,1])
def fit2(p1,p2):
    A=np.array([[p1[0],p1[0]**2],[p2[0],p2[0]**2]]); return np.linalg.solve(A,np.array([p1[1],p2[1]]))
curves={'K03 optimised clean':fit2((3.9,49),(6.0,92)),'K03 optimised loaded':fit2((3.9,79),(6.0,137)),'K03 as drawn clean':fit2((3.9,59),(6.0,117))}
for k,(a,b) in curves.items(): print("%-22s dp = %.2f Q + %.3f Q^2 ; at 8.7 L/s -> %.0f Pa" % (k,a,b,a*8.7+b*8.7**2))
fans=[("7530 H",FC,5.83,152,3400,43.5),("7530 HH",FC,7.38,250,4300,49.5),("9733 H",FC,15.05,189,3600,51.0),("9733 VH",FC,17.5,257,4200,54.5),
      ("Custom BC80 narrow (row 12) @4500",BC,10.0,211,4500,None)]
# wider wheel matched to K03 normal clean: BEP x=0.55 at (6.0, 92)
x0=0.55; Qmax=6.0/x0; Pso=92/y(BC,x0); u=sqrt(Pso/0.99/0.6); n0=u/(pi*0.080)*60
print("wide wheel: Qmax=%.1f L/s Pso=%.0f Pa u=%.1f m/s n0=%.0f rpm phi_max=%.3f b2~%.1f mm" % (Qmax,Pso,u,n0,Qmax*1e-3/(pi/4*0.08**2*u), 8.0*(Qmax*1e-3/(pi/4*0.08**2*u))/0.106))
fans.append(("Custom BC80 wide @%d"%round(n0),BC,Qmax,Pso,n0,None))
for cname,(a,b) in curves.items():
    print("\n==",cname)
    sysdp=lambda Q: a*Q+b*Q*Q
    for name,s,Qm,Ps,rpm,dba in fans:
        q=brentq(lambda Q: y(s,Q/Qm)*Ps-sysdp(Q),1e-6,Qm)
        out="%-36s at rated: %.2f L/s @ %.0f Pa (x=%.2f)" % (name,q,sysdp(q),q/Qm)
        for Q in (3.9,6.0,8.7):
            dp=sysdp(Q)
            try:
                r=brentq(lambda r: y(s,min(Q/(Qm*r),1.0))*Ps*r*r-dp,0.05,6)
                out+=" | %.1f L/s: %5.0f rpm x=%.2f" % (Q,rpm*r,Q/(Qm*r))
                if dba: out+=" %.0f dBA" % (dba+50*log10(r))
            except Exception: out+=" | n/a"
        print(out)
# duty-law levels and power
print()
for lab,pts in (("K03 optimised clean",((3.9,49),(6.0,92),(8.7,162))),("K03 optimised loaded",((3.9,79),(6.0,137),(8.7,227))),("K03 as drawn clean",((3.9,59),(6.0,117),(8.7,215))),("K04 provisional clean",((3,80),(5,150),(7.5,256.3)))):
    for Q,dp in pts:
        cat=1+10*log10(Q)+20*log10(dp)           # catalog FC, free-air rating, spherical
        bc_bare_sph=cat-3-3                      # BEP (-3 central) and BC (-3)
        inst=bc_bare_sph+3-6                     # hemisphere +3, containment+liner -6 central
        Pa=Q*1e-3*dp
        print("%-22s Q=%.1f dp=%3.0f: catalog-law %.1f | BC bare sph %.1f | installed central %.1f dBA | air %.2f W, elec @26%% %.1f W" % (lab,Q,dp,cat,bc_bare_sph,inst,Pa,Pa/0.26))
