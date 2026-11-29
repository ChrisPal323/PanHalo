import numpy as np
from math import pi, sqrt, log10, sin
c20=343.0; c70=331.3*sqrt(1+70/273.15)
print("c(70C)=%.0f m/s"%c70)
# ---- ASHRAE specific sound power (cfm, inH2O basis; per inlet or outlet) ----
bands=[63,125,250,500,1000,2000,4000,8000]
Aw=[-26.2,-16.1,-8.6,-3.2,0.0,1.2,1.0,-1.1]
Kw={'BC<0.9m':[45,45,43,39,34,28,24,19],'FC':[53,53,43,36,36,31,26,21]}
def ashrae(kind,Q_Ls,P_Pa,bpf=None,bfi=0):
    add=10*log10(Q_Ls/0.472)+20*log10(P_Pa/249.0)
    L=[k+add for k in Kw[kind]]
    if bpf:
        # add BFI to band containing bpf
        i=int(np.argmin([abs(log10(bpf/f)) for f in bands])); L[i]+=bfi
    LA=10*log10(sum(10**((l+a)/10) for l,a in zip(L,Aw)))
    Llin=10*log10(sum(10**(l/10) for l in L))
    return Llin,LA
for nm,(Q,P,rpm) in {'low':(3,96,3150),'normal':(5,180,4500),'boost':(7.5,300,6130)}.items():
    for kind,Z,bfi in (('BC<0.9m',9,3),('FC',40,2)):
        Llin,LA=ashrae(kind,Q,P,bpf=Z*rpm/60,bfi=bfi)
        print("ASHRAE %-7s %-6s Lw(lin, one side)=%.1f LwA(one side)=%.1f LwA(total)=%.1f -> Lp 1m sphere %.1f, hemisphere %.1f dBA" % (kind,nm,Llin,LA,LA+3,LA+3-11,LA+3-8))
# ---- VDI 2081 ----
def vdi(Q_m3s,dpt): return 37+10*log10(Q_m3s)+20*log10(dpt)
def pen(eta, eta_ref=0.70): return 10*log10(((1-eta)/eta)/((1-eta_ref)/eta_ref))
print()
for nm,(Q,P) in {'low':(3e-3,96),'normal':(5e-3,180),'boost':(7.5e-3,300)}.items():
    L=vdi(Q,P)
    for kind,eta in (('FC small (eta_aero .23)',0.23),('BC small (eta_aero .40)',0.40),('BC small (.45)',0.45),('BC small (.35)',0.35)):
        Lw=L+pen(eta); LwA=Lw-4.5
        print("VDI %-6s %-24s Lw_lin=%.1f (+%.1f) LwA~%.1f  Lp1m sphere %.1f  hemi %.1f" % (nm,kind,L,pen(eta),LwA,LwA-11,LwA-8))
# calibration check with Delta blowers at their BEP
print()
for nm,Qmax,Pso,dba in (("BFB0512HH",2.48,188,44.5),("BFB0712H",5.83,152,43.5),("BFB0712HH",7.38,250,49.5),("BFB1012H",15.05,189,51.0),("V1 generic",8.73,121,48.0)):
    Q=0.5*Qmax; P=0.6*Pso
    duty=10*log10(Q)+20*log10(P)
    L=vdi(Q*1e-3,P*1.15)+pen(0.23)-4.5-11
    print("%-10s BEP %.2f L/s %.0f Pa  duty-law sum=%.1f  catalog=%.1f  K=%.1f | VDI+eta pen ->%.1f dBA" % (nm,Q,P,duty,dba,dba-duty,L))
print("duty law K~+1: low %.1f normal %.1f boost %.1f"%tuple(1+10*log10(Q)+20*log10(P) for Q,P in ((3,80),(5,150),(7.5,256))))
# relative deltas
print("delta low/boost vs normal (duty law): %.1f / %.1f ; (50 log n, custom BC) %.1f / %.1f" % (10*log10(3/5)+20*log10(80/150), 10*log10(7.5/5)+20*log10(256.3/150), 50*log10(0.70), 50*log10(1.362)))
for dp in (200,150,120,100,75):
    print("normal Q=5 with dp=%d: delta dB = %.1f ; air power %.2f W" % (dp, 20*log10(dp/150), 5e-3*dp))
for Q in (5,4.5,4,3.5):
    dp=21.667*Q+1.6667*Q*Q
    print("on system curve Q=%.1f dp=%.0f: delta dB vs normal = %.1f" % (Q,dp,10*log10(Q/5)+20*log10(dp/150)))
# ---- BPF table ----
print()
for Z in (7,9,11,13):
    print("Z=%d BPF low/normal/boost = %.0f / %.0f / %.0f Hz ; 2xBPF %.0f/%.0f/%.0f" % (Z, Z*3150/60, Z*4500/60, Z*6130/60, 2*Z*3150/60, 2*Z*4500/60, 2*Z*6130/60))
print("1x rpm: %.0f / %.0f / %.0f Hz" % (3150/60,4500/60,6130/60))
# ---- cavity modes of dome+pan (cylinder D=0.30 (pan 0.28-0.30), H~0.10) ----
for c,lab in ((c20,'20C'),(c70,'70C'),(331.3*sqrt(1+120/273.15),'120C')):
    D=0.29
    print("dome/pan cavity modes at %s: (1,0)=%.0f (2,0)=%.0f (0,1)=%.0f (3,0)=%.0f Hz; axial H=0.10: %.0f Hz" % (lab,1.8412*c/(pi*D),3.0542*c/(pi*D),3.8317*c/(pi*D),4.2012*c/(pi*D),c/(2*0.10)))
# ---- Helmholtz ----
def fH(c,A,V,L): return c/(2*pi)*sqrt(A/(V*L))
print("Helmholtz dome+airwash annulus: V=6 L, A=19 cm2, L=50 mm: %.0f Hz (20C) %.0f Hz (70C)" % (fH(c20,1.9e-3,6e-3,0.05), fH(c70,1.9e-3,6e-3,0.05)))
for V in (4e-3,6e-3,8e-3):
    for A in (10e-4,19e-4,30e-4):
        print("   V=%.0f L A=%.0f cm2 L=40mm -> %.0f Hz" % (V*1e3,A*1e4,fH(c20,A,V,0.04)))
print("Helmholtz exhaust plenum: V=100 cm3, slot 360deg x 4.6 mm at r=57.5 -> A=%.1f cm2, Leff 6 mm: %.0f Hz; Leff 20 mm: %.0f Hz" % (2*pi*0.0575*0.0046*1e4, fH(c20,2*pi*0.0575*0.0046,1e-4,0.006), fH(c20,2*pi*0.0575*0.0046,1e-4,0.02)))
# annular plenum circumferential modes
for Dm in (0.095,0.105):
    print("annular plenum circumferential mode m=1 at mean D=%.0f mm: %.0f Hz (20C) %.0f (70C)" % (Dm*1e3, c20/(pi*Dm), c70/(pi*Dm)))
# ---- edge tones (Brown) U cm/s, h cm ----
def brown(U,h,j): return 0.466*j*(U*100-40)*(1/(h*100)-0.07)
for U in (3,4,5,8):
    for h in (0.005,0.010,0.020):
        print("edge tone U=%.0f m/s h=%.0f mm: stage I %.0f Hz, II %.0f Hz, III %.0f Hz" % (U,h*1e3,brown(U,h,1),brown(U,h,2.3),brown(U,h,3.8)))
# hole tone V1: St_t ~0.25-0.3
for U in (5.3,7.6,9.0):
    print("V1 hole (t=3 mm) U=%.1f: f(St=0.25..0.35)= %.0f..%.0f Hz ; n=2: %.0f..%.0f" % (U,0.25*U/0.003,0.35*U/0.003,0.55*U/0.003,0.75*U/0.003))
# strut shedding
for U,d in ((8,0.002),(11,0.002),(8,0.003),(5,0.0015)):
    print("strut shedding St=0.2 U=%.0f d=%.1f mm -> %.0f Hz (Re=%.0f)" % (U,d*1e3,0.2*U/d,U*d/1.5e-5))
# slot Reynolds numbers
for U,w in ((3,0.0046),(4.1,0.0054),(5,0.003)):
    print("slot U=%.1f w=%.1f mm Re=%.0f" % (U,w*1e3,U*w/1.5e-5))
# airwash gap sizing
for dp in (5,10,15):
    v=sqrt(2*dp/1.2); 
    for Q in (3e-3,5e-3,7.5e-3):
        A=Q/(0.65*v); print("airwash dp=%d Pa v=%.1f m/s Q=%.1f L/s -> area %.1f cm2 -> gap %.1f mm on d110" % (dp,v,Q*1e3,A*1e4,A/(pi*0.110)*1e3))
# ---- vibration isolation ----
g=9.81
for fn in (10,15,20,25,30):
    d=g/(2*pi*fn)**2
    T=[1/abs(1-(f/fn)**2) for f in (52.5,75,102)]
    print("mount fn=%d Hz static defl %.2f mm; transmissibility at 52.5/75/102 Hz: %.2f/%.2f/%.2f (%.0f/%.0f/%.0f dB)" % (fn,d*1e3,*T,*[20*log10(t) for t in T]))
for G in (6.3,2.5,1.0):
    for rpm in (4500,6130):
        w=rpm*2*pi/60; e=G*1e-3/w; m=0.030
        print("G%.1f at %d rpm: e=%.1f um; unbalance for 30 g rotor=%.2f g.mm; force=%.3f N" % (G,rpm,e*1e6,m*1e3*e*1e3,m*e*w*w))
# ---- expansion chamber TL ----
def TL(m,kL): return 10*log10(1+0.25*(m-1/m)**2*sin(kL)**2)
for m in (3,5,8):
    print("expansion chamber area ratio %d: max TL=%.1f dB (at L=lambda/4)" % (m,TL(m,pi/2)))
for L in (0.03,0.05,0.08):
    print("chamber length %.0f mm: lambda/4 frequency = %.0f Hz" % (L*1e3,c20/(4*L)))
# lined duct attenuation estimate (Sabine/Piening): dB ~ 1.05 * alpha^1.4 * P/S * L
def piening(alpha,P,S,L): return 1.05*alpha**1.4*P/S*L
# annular radial passage: height h=6 mm lined both sides (two lined faces), width w (circumference); P/S = 2/h
for h in (0.005,0.006,0.008):
    for L in (0.02,0.03,0.04):
        vals=[piening(al,2,h,L) for al in (0.10,0.25,0.55,0.85)]
        print("lined slot h=%.0f mm L=%.0f mm (both faces lined): att at alpha .10/.25/.55/.85 (~500/1k/2k/4k Hz for 6 mm melamine) = %.1f/%.1f/%.1f/%.1f dB" % (h*1e3,L*1e3,*vals))
# ---- hot air ----
for T in (20,50,70,85):
    rho=1.204*293.15/(273.15+T); mu=1.716e-5*((273.15+T)/273.15)**1.5*(273.15+110.4)/(273.15+T+110.4)
    print("T=%d C rho=%.3f (x%.2f) mu=%.3e (x%.2f)" % (T,rho,rho/1.204,mu,mu/1.813e-5))
# speed-up needed at 70C: system dp = a*mu_ratio*Q + b*rho_ratio*Q^2 ; fan dp = rho_ratio * f(Q,n)
a,b=21.667,1.6667
for T in (50,70,85):
    rr=293.15/(273.15+T); mu0=1.716e-5*((293.15)/273.15)**1.5*(273.15+110.4)/(293.15+110.4)
    mr=(1.716e-5*((273.15+T)/273.15)**1.5*(273.15+110.4)/(273.15+T+110.4))/mu0
    for Q in (3,5,7.5):
        dp_hot=a*mr*Q+b*rr*Q*Q
        # fan at same phi: dp_fan = rr * dp_cold_fan * r^2 ; need r
        dp_cold=a*Q+b*Q*Q
        r=sqrt(dp_hot/(rr*dp_cold))
        print("T=%d Q=%.1f: system dp hot=%.0f Pa (cold %.0f); fan needs speed x%.3f at same phi (approx); shaft power x%.2f" % (T,Q,dp_hot,dp_cold,r,rr*r**3))
# ---- room effect ----
for R in (8,15,30):
    for r in (0.6,1.0):
        Lrel=10*log10(2/(4*pi*r*r)+4/R)
        print("room const R=%d m2: Lp-Lw at r=%.1f m = %.1f dB (hemi free field %.1f)" % (R,r,Lrel,10*log10(2/(4*pi*r*r))))
# ---- AirHood scaling ----
print("AirHood: 50log from 42 CFM/60 dBA to 10.6 CFM: %.1f dBA" % (60+50*log10(10.6/42)))
print("sone approx: ", [(d, round(10**((d-28)/33.2),2)) for d in (35,40,45,50,55)])
# background correction
for dL in (3,4,6,8,10,15):
    print("bg correction dL=%d: K1=%.2f dB" % (dL,-10*log10(1-10**(-dL/10))))
