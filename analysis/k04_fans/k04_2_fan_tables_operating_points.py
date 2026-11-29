import numpy as np
from math import pi, sqrt, log10
from scipy.optimize import brentq

rho=1.2
a,b = 21.667, 1.6667
def sys_dp(Q,k=1.0): return k*(a*Q+b*Q*Q)

# normalized curve shapes (x=Q/Qmax, y=dp/Pso)
FC = np.array([[0,1.00],[0.15,0.90],[0.30,0.80],[0.45,0.68],[0.60,0.52],[0.75,0.34],[0.90,0.14],[1.0,0.0]])
BC = np.array([[0,1.00],[0.20,0.93],[0.40,0.80],[0.50,0.71],[0.60,0.60],[0.80,0.33],[1.0,0.0]])
AX = np.array([[0,1.00],[0.15,0.80],[0.30,0.62],[0.40,0.58],[0.50,0.56],[0.60,0.50],[0.80,0.28],[1.0,0.0]])
def ycurve(shape,x):
    return np.interp(x, shape[:,0], shape[:,1])

# name, type, Qmax L/s, Pso Pa, rpm, dBA rated (free air, 1 m), W rated (free air), note
fans = [
 ("5015 FC blower 12V 'HH' (Delta BFB0512HH class)", FC, 2.48, 188, 6000, 44.5, 3.8, "50x50x15"),
 ("6025 FC blower 12V (class typical)",              FC, 4.0, 170, 4800, 43.0, 3.0, "60x60x25"),
 ("7515 FC blower 12V (class typical)",              FC, 4.2, 110, 3300, 40.0, 2.4, "75x75x15"),
 ("7530 FC 'H' (Delta BFB0712H)",                    FC, 5.83, 152, 3400, 43.5, 4.3, "75x75x30"),
 ("7530 FC 'HH' (Delta BFB0712HH)",                  FC, 7.38, 250, 4300, 49.5, 7.4, "75x75x30"),
 ("V1 blower as advertised (9733-class generic)",    FC, 8.73, 121, 3300, 48.0, 3.0, "97x94x33?"),
 ("9733 FC 'H' (Delta BFB1012H)",                    FC, 15.05, 189, 3600, 51.0, 10.8, "97x94x33"),
 ("9733 FC 'VH' (Delta BFB1012VH)",                  FC, 17.5, 257, 4200, 54.5, 17.0, "97x94x33"),
 ("9733 FC 'EH' (Delta BFB1012EH)",                  FC, 21.3, 379, 5100, 58.6, 30.0, "97x94x33"),
 ("12032 FC 'H' (Delta BFB1212H class)",             FC, 22.0, 260, 2900, 52.0, 14.0, "120x120x32"),
 ("BC plug fan d100x25 COTS (ebm RER/China BC100 class) @3000", BC, 25.0, 155, 3000, 46.0, 5.0, "d100x25"),
 ("Custom BC d80 b2=8 (design target) @4500",        BC, 10.0, 211, 4500, None, 2.9, "d80x~21"),
 ("Axial 40x28 server fan (class) @13000",           AX, 11.6, 366, 13000, 55.5, 9.7, "40x40x28"),
]

def flow_at(shape,Qmax,Pso,dp):
    if dp>=Pso: return 0.0
    f=lambda Q: ycurve(shape,Q/Qmax)*Pso-dp
    return brentq(f,0,Qmax)
def op_point(shape,Qmax,Pso,k=1.0,r=1.0):
    f=lambda Q: ycurve(shape,Q/(Qmax*r))*Pso*r*r - sys_dp(Q,k)
    return brentq(f,1e-6,Qmax*r)
def speed_ratio_for(shape,Qmax,Pso,Q,dp):
    f=lambda r: ycurve(shape,min(Q/(Qmax*r),1.0))*Pso*r*r - dp
    return brentq(f,0.05,6.0)

print("=== P-Q tables at rated speed (approx) ===")
for name,shape,Qmax,Pso,rpm,dba,W,size in fans:
    xs = shape[:,0]
    pts = ", ".join("(%.2f, %.0f)" % (x*Qmax, y*Pso) for x,y in shape)
    print("%-62s %s" % (name, pts))
print()
print("=== flow at 100/150/200 Pa at rated speed; op point on V2 system (clean, loaded x1.35) ===")
for name,shape,Qmax,Pso,rpm,dba,W,size in fans:
    q100,q150,q200 = [flow_at(shape,Qmax,Pso,p) for p in (100,150,200)]
    qc = op_point(shape,Qmax,Pso,1.0); ql = op_point(shape,Qmax,Pso,1.35)
    print("%-62s Q100=%.1f Q150=%.1f Q200=%.1f | op clean %.2f L/s @ %.0f Pa (x=%.2f) | loaded %.2f L/s @ %.0f Pa" % (name,q100,q150,q200,qc,sys_dp(qc),qc/Qmax,ql,sys_dp(ql,1.35)))
print()
print("=== speed ratio needed for each duty; rpm; dBA (50 log n); x=Q/Qmax at duty ===")
for name,shape,Qmax,Pso,rpm,dba,W,size in fans:
    out=[]
    for nm,(Q,dp) in {'low':(3,80),'normal':(5,150),'boost':(7.5,256.3)}.items():
        try:
            r = speed_ratio_for(shape,Qmax,Pso,Q,dp)
            x = Q/(Qmax*r)
            d = (dba+50*log10(r)) if dba else float('nan')
            out.append("%s r=%.2f rpm=%5.0f x=%.2f dBA~%.1f" % (nm,r,rpm*r,x,d))
        except Exception as e:
            out.append("%s n/a"%nm)
    print("%-62s %s" % (name," | ".join(out)))
