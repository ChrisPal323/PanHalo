#!/usr/bin/env python3
"""Same-scale pictures of the five r5 concepts from the outlines in judge_the_geom.py (bodies of revolution plus vanes), ray traced.
Shape only: colours as each concept declares them for the prototype; no USB opening, no seams of the prints. Writes judge_the_views.png"""
import sys
import numpy as np
from math import pi, cos, sin, radians, tan
from multiprocessing import Pool
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from judge_the_geom import C, HERE
BLK, GRA, STEEL, SIL = (.075,.08,.09), (.17,.185,.2), (.62,.64,.66), (.10,.105,.11)
COL = dict(A=dict(body=BLK, base=BLK, topcap=(.93,.92,.88), light=(.93,.92,.88), cap=GRA, vane=BLK, rim=SIL, button=(.93,.92,.88)),
           B=dict(body=GRA, base=GRA, topcap=GRA, light=(1.,.80,.38), cap=GRA, vane=GRA, rim=(.17,.18,.19), button=(.85,.78,.62)),
           C=dict(body=BLK, base=BLK, topcap=(.27,.28,.30), light=(1.,.93,.75), cap=GRA, vane=BLK, rim=SIL, button=(.95,.92,.82)),
           D=dict(body=BLK, base=BLK, topcap=BLK, light=(1.,.82,.45), cap=GRA, vane=BLK, rim=SIL, button=(.85,.78,.62)),
           E=dict(body=BLK, base=BLK, topcap=BLK, light=(1.,.84,.42), cap=GRA, vane=BLK, rim=SIL, button=BLK))

def segs(k):
    c = C[k]; col = COL[k]; S = []
    def add(p, colour, close=True, glow=0.):
        if not p: return
        q = list(p) + ([p[0]] if close else [])
        for a, b in zip(q[:-1], q[1:]):
            if abs(a[0]-b[0]) + abs(a[1]-b[1]) > 1e-6: S.append((a, b, colour, glow))
    add(c['body'], col['body']); add(c['base'], col['base']); add(c.get('base2'), col['base'])
    add(c['topcap'], col['topcap']); add(c.get('light'), col['light'], glow=.8); add(c.get('button'), col['button'], False)
    add(c['rim'], col['rim']); add(c['cap'], col['cap'], False); add(c['basket'], STEEL, False); add(c['gasket'], SIL, False)
    add([(40,c['wheel'][0]),(40,c['wheel'][1])], (.30,.31,.33), False)
    z = c['seat']; add([(149,z-1),(149.8,z),(151.5,z),(146,z-22),(120,z-50),(0,z-50)], (.42,.43,.45), False); add([(120,z-49.9),(0,z-49.9)], (.20,.19,.18), False)
    return S

def frusta(S, O, D, tmin=1e-3):
    n = len(O); T = np.full(n, np.inf); I = np.full(n, -1)
    dx, dy, dz = D.T; ox, oy, oz = O.T; A0 = dx*dx+dy*dy; B0 = ox*dx+oy*dy; C0 = ox*ox+oy*oy
    for i, ((r1,z1),(r2,z2),_,_) in enumerate(S):
        if abs(z2-z1) < 1e-9:
            with np.errstate(all='ignore'): t = (z1-oz)/dz
            r = np.hypot(ox+t*dx, oy+t*dy); ok = (t > tmin) & (t < T) & (r >= min(r1,r2)) & (r <= max(r1,r2))
            T[ok] = t[ok]; I[ok] = i; continue
        m = (r2-r1)/(z2-z1); q = r1+(oz-z1)*m
        a = A0-(m*dz)**2; b = B0-q*m*dz; c = C0-q*q; dsc = b*b-a*c
        with np.errstate(all='ignore'):
            sq = np.sqrt(np.maximum(dsc, 0))
            for s in (-1, 1):
                t = np.where(np.abs(a) > 1e-12, (-b+s*sq)/a, -c/(2*b)); z = oz+t*dz
                ok = (dsc >= 0) & (t > tmin) & (t < T) & (z >= min(z1,z2)-1e-9) & (z <= max(z1,z2)+1e-9)
                T[ok] = t[ok]; I[ok] = i
    return T, I

def vanes(v, O, D, T, I, idx):
    N = {}
    if not v: return T, I
    P = Path(v['z']); k = tan(radians(v['slant'])); zm = np.mean([z for r, z in v['z']]); rf = max(r for r, z in v['z'])
    for j in range(v['n']):
        a = 2*pi*(j+.5)/v['n']; ca, sa = cos(a), sin(a); h = v['t']/2
        if 'wide' in v and j % v['wide'][0] == 0: h = v['wide'][1]/2
        ou = O[:,0]*ca+O[:,1]*sa; ow = -O[:,0]*sa+O[:,1]*ca-k*(O[:,2]-zm); du = D[:,0]*ca+D[:,1]*sa; dw = -D[:,0]*sa+D[:,1]*ca-k*D[:,2]
        with np.errstate(all='ignore'):
            for s in (-h, h):
                t = (s-ow)/dw; u = ou+t*du; z = O[:,2]+t*D[:,2]; ok = (t > 1e-3) & (t < T) & (u > 50) & (u < 62)
                if ok.any():
                    w = np.where(ok)[0]; w = w[P.contains_points(np.c_[u[w], z[w]])]; T[w] = t[w]; I[w] = idx+2*j+(s > 0)
            t = (rf-ou)/du; w_ = ow+t*dw; z = O[:,2]+t*D[:,2]; zs = [z_ for r, z_ in v['z'] if r > rf-.05]
            ok = (t > 1e-3) & (t < T) & (np.abs(w_) <= h) & (z >= min(zs)) & (z <= max(zs)); T[ok] = t[ok]; I[ok] = idx+1000+j
    return T, I

def normal(S, v, P, I, D):
    N = np.zeros_like(P); r = np.hypot(P[:,0], P[:,1])+1e-9
    for i in np.unique(I):
        w = I == i
        if i < 0: continue
        if i < len(S):
            (r1,z1),(r2,z2),_,_ = S[i]; L = np.hypot(r2-r1, z2-z1); nr, nz = (z2-z1)/L, -(r2-r1)/L
            N[w] = np.c_[nr*P[w,0]/r[w], nr*P[w,1]/r[w], np.full(w.sum(), nz)]
        else:
            j = i-len(S)
            a = 2*pi*((j-1000 if j >= 1000 else j//2)+.5)/v['n']; N[w] = (cos(a), sin(a), 0) if j >= 1000 else (-sin(a), cos(a), 0)
    f = np.sum(N*D, 1) > 0; N[f] *= -1
    return N

def render(job):
    k, el, W, H, half, zc = job
    c = C[k]; S = segs(k); v = c['vanes']; e = radians(el); fwd = np.array([0, cos(e), -sin(e)]); up = np.array([0, sin(e), cos(e)]); right = np.array([1., 0, 0])
    ys, xs = np.mgrid[0:H, 0:W]; px = (xs.ravel()+.5-W/2)*2*half/W; py = -(ys.ravel()+.5-H/2)*2*half/W
    ctr = np.array([0, 0, zc]); O = ctr+px[:,None]*right+py[:,None]*up-600*fwd; D = np.tile(fwd, (len(O),1))
    T, I = frusta(S, O, D); T, I = vanes(v, O, D, T, I, len(S)); hit = I >= 0
    img = np.tile(np.array([.93,.93,.92]), (len(O),1)); Pt = O[hit]+T[hit,None]*D[hit]; Ih = I[hit]; N = normal(S, v, Pt, Ih, D[hit])
    base = np.array([S[i][2] if i < len(S) else COL[k]['vane'] for i in range(len(S))]+[COL[k]['vane']]); gl = np.array([s[3] for s in S]+[0.])
    ii = np.minimum(Ih, len(S)); col = base[ii]; g = gl[ii]
    rng = np.random.default_rng(1); vis = np.zeros(len(Pt)); wt = np.zeros(len(Pt)); Q = Pt+N*.05
    for j in range(9):                                       # sky light (ambient occlusion)
        u1, u2 = (j+.5)/9, (j*.618) % 1; ph = 2*pi*u2; ct = np.sqrt(1-u1*.95); st = np.sqrt(1-ct*ct); d = np.array([st*cos(ph), st*sin(ph), ct])
        n = N@d; Dd = np.tile(d, (len(Q),1)); t, i_ = frusta(S, Q, Dd); w = np.maximum(n, 0); wt += w; vis += w*(~np.isfinite(t))
    ao = vis/9
    L = np.array([-.55,-.55,.63]); L /= np.linalg.norm(L); t, i_ = frusta(S, Q, np.tile(L,(len(Q),1))); key = np.maximum(N@L, 0)*(~np.isfinite(t))
    Hv = L-fwd; Hv /= np.linalg.norm(Hv); spec = np.maximum(N@Hv, 0)**28*(~np.isfinite(t))
    img[hit] = np.clip(col*(.06+.75*ao[:,None]*1.2+.62*key[:,None])+.10*spec[:,None]*(1-g[:,None]), 0, 1)*(1-g[:,None])+np.clip(col, 0, 1)*g[:,None]
    G = [(a, b, None, 0) for a, b in zip(c['glass'][:-1], c['glass'][1:])]; Tg, Ig = frusta(G, O, D); w = Tg < T
    Pg = O[w]+Tg[w,None]*D[w]; Ng = normal(G, None, Pg, Ig[w], D[w]); cosv = np.abs(np.sum(Ng*D[w],1)); al = .10+.55*(1-cosv)**3; sg = np.maximum(Ng@Hv, 0)**90
    img[w] = np.clip(img[w]*(1-al[:,None])+np.array([.80,.90,.94])*al[:,None]+.6*sg[:,None], 0, 1)
    return k, el, (np.clip(img, 0, 1)**(1/1.75)).reshape(H, W, 3)

if __name__ == '__main__':
    jobs = [(k, 35, 760, 560, 178, -36 if k != 'E' else -16) for k in 'ABCDE']+[(k, 15, 760, 440, 70, 27 if k != 'E' else 31) for k in 'ABCDE']+[(k, 50, 760, 620, 70, 10 if k != 'E' else 14) for k in 'ABCDE']
    with Pool() as p: R = p.map(render, jobs, chunksize=1)
    fig, ax = plt.subplots(3, 5, figsize=(25, 11.4), gridspec_kw=dict(height_ratios=[560,440,620]))
    name = dict(A='A, fewest parts', B='B, four lines', C='C, proven air path', D='D, power module', E='E, plug lid')
    for (k, el, im), a in zip(R, ax.ravel()): a.imshow(im); a.axis('off')
    for i, k in enumerate('ABCDE'): ax[0][i].set_title(f"{name[k]}: {C[k]['top']-C[k]['seat']:.1f} above the pan rim", fontsize=17)
    for i, s in enumerate(('whole lid on a 12 in pan', 'fan unit, seen from across the room (15 deg)', "fan unit, cook's eye (50 deg)")): ax[i][0].text(0, 30, s, fontsize=13, transform=ax[i][0].transData)
    plt.subplots_adjust(0, 0, 1, .95, .01, .01); plt.savefig(HERE+'/judge_the_views.png', dpi=90)
