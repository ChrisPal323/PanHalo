import numpy as np
from math import pi, sqrt, log10
FC = np.array([[0,1.00],[0.15,0.90],[0.30,0.80],[0.45,0.68],[0.60,0.52],[0.75,0.34],[0.90,0.14],[1.0,0.0]])
BC = np.array([[0,1.00],[0.20,0.93],[0.40,0.80],[0.50,0.71],[0.60,0.60],[0.80,0.33],[1.0,0.0]])
AX = np.array([[0,1.00],[0.15,0.80],[0.30,0.62],[0.40,0.58],[0.50,0.56],[0.60,0.50],[0.80,0.28],[1.0,0.0]])
def fit(shape,deg=3):
    x=shape[:,0]; y=shape[:,1]
    # y = 1 + c1 x + c2 x^2 + c3 x^3 with y(1)=0 -> c3 = -1-c1-c2
    A=np.column_stack([x - x**3, x**2 - x**3]); b=y-1+x**3
    c1,c2=np.linalg.lstsq(A,b,rcond=None)[0]; c3=-1-c1-c2
    yf=1+c1*x+c2*x**2+c3*x**3
    return c1,c2,c3,np.max(np.abs(yf-y))
for nm,s in (("FC",FC),("BC",BC)):
    print(nm,"y = 1 %+.3f x %+.3f x^2 %+.3f x^3 ; max err %.3f" % fit(s))
# efficiency peak location and x of max air power
for nm,s in (("FC",FC),("BC",BC),("AX",AX)):
    xs=np.linspace(0,1,1001); y=np.interp(xs,s[:,0],s[:,1]); p=xs*y; i=p.argmax(); print(nm,"max x*y=%.3f at x=%.2f y=%.2f"%(p[i],xs[i],y[i]))
# custom BC design numbers
rho=1.2
D2=0.080; 
for nm,rpm,Q in (("low",3150,3e-3),("normal",4500,5e-3),("boost",6130,7.5e-3)):
    w=rpm*2*pi/60; u=w*D2/2
    print(nm,"rpm",rpm,"u2=%.1f m/s  rho u^2/2=%.0f Pa  Ma=%.3f  Re_D=%.2e  phi(piD^2/4 u)=%.3f" % (u,0.5*rho*u*u,u/343,u*D2/1.5e-5,Q/(pi/4*D2**2*u)))
# psi values
u=4500*2*pi/60*0.04
print("psi_s BEP=%.2f psi_so=%.2f phi_max=%.3f" % (150/(0.5*rho*u*u), 211/(0.5*rho*u*u), 0.010/(pi/4*D2**2*u)))
# velocity triangles D2=82 b2=7.5 D1=46 b1=10, Z=7 beta2=40
from math import tan, radians, sin, cos, atan, degrees
D2=0.082;b2=0.0075;D1=0.046;b1=0.010
for Z in (7,9,11):
  for rpm,Q in ((4500,5e-3),(6130,7.5e-3)):
    w=rpm*2*pi/60;u2=w*D2/2;u1=w*D1/2
    cm1=Q/(pi*D1*b1);cm2=Q/(pi*D2*b2)
    beta2=radians(40)
    slip=(pi/Z)*sin(beta2)
    cu2=u2*(1-slip)-cm2/tan(beta2)
    dpt_th=rho*u2*cu2
    dyn=0.5*rho*(cu2**2+cm2**2)
    print("Z=%d rpm=%d u2=%.1f u1=%.1f cm1=%.2f cm2=%.2f beta1_flow=%.1f deg cu2/u2=%.3f dpt_th=%.0f Pa exit dyn=%.0f Pa -> static at wheel exit (eta_h .70)=%.0f, +30%% diffuser recovery=%.0f Pa; w1=%.1f Re_chord(28mm)=%.0f" % (
        Z,rpm,u2,u1,cm1,cm2,degrees(atan(cm1/u1)),cu2/u2,dpt_th,dyn,0.70*dpt_th-dyn,0.70*dpt_th-dyn+0.3*dyn,sqrt(u1**2+cm1**2),sqrt(u1**2+cm1**2)*0.028/1.5e-5))
# blade arc radius
r1=D1/2;r2=D2/2;b1a=radians(23);b2a=radians(40)
Rb=(r2**2-r1**2)/(2*(r2*cos(b2a)-r1*cos(b1a)))
print("blade arc radius %.1f mm"%(Rb*1e3))
# power table
for nm,Q,dp,ea,em in (("low",3e-3,80,0.38,0.55),("normal",5e-3,150,0.40,0.65),("boost",7.5e-3,256.3,0.40,0.70),("normal loaded",5e-3,202.5,0.40,0.67),("boost loaded",7.5e-3,346,0.40,0.72)):
    Pa=Q*dp; Ps=Pa/ea; Pe=Ps/em
    print("%-14s air %.2f W shaft %.2f W elec %.2f W overall eff %.0f%%" % (nm,Pa,Ps,Pe,100*Pa/Pe))
# FC comparison power at overall 12 %
for nm,Q,dp in (("low",3e-3,80),("normal",5e-3,150),("boost",7.5e-3,256.3)):
    print("FC scroll overall 10-14%%: %s %.1f-%.1f W" % (nm,Q*dp/0.14,Q*dp/0.10))
# torque
for nm,Ps,rpm in (("normal",1.875,4500),("boost",4.81,6130),("boost loaded",6.5,6600)):
    print(nm,"torque %.1f mN.m"%(Ps/(rpm*2*pi/60)*1e3))
# runtime on 10 Wh with 88% boost + 0.25 W electronics
for nm,Pe in (("low",1.15),("normal",2.9),("boost",6.9),("normal loaded",3.8)):
    print(nm,"runtime %.1f h"%(10*0.9/(Pe/0.88+0.25)))
# 7530HH power at op point and efficiencies
print("BFB0712HH at op: air power %.2f W of ~6 W -> %.0f%%"%(4.45e-3*129,100*4.45e-3*129/6.0))
# AirHood tip speed
print("AirHood 110 mm @3100: u=%.1f m/s"%(pi*0.11*3100/60))
# purifier duty checks
for nm,Q,dp,act in (("Levoit Core 300 high",66,80,50),("Coway AP-1512HH high",110,80,53.8)):
    print(nm,"duty law (K=+1): %.1f vs claimed %.1f -> %.1f dB below"%(1+10*log10(Q)+20*log10(dp),act,1+10*log10(Q)+20*log10(dp)-act))
