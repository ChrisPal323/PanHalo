"""PanHalo V2 bottom-up cost model (K12), v2. All USD. Inputs = expert estimates; see report for confidence tags."""
import math
import numpy as np

rng = np.random.default_rng(12)
N = 60000
VOLS = [50, 300, 1000, 5000]

ITEMS = [
    ("Glass dome, 300 mm, 4 mm tempered, polished centre hole", {50: (13, 19, 30), 300: (5.5, 9.0, 14), 1000: (2.6, 3.5, 5.0), 5000: (1.9, 2.6, 3.7)}),
    ("Silicone stepped rim (180-220 g, food grade)", {50: (5, 8, 14), 300: (3.0, 4.2, 6.5), 1000: (2.0, 2.7, 3.8), 5000: (1.7, 2.2, 3.1)}),
    ("Stainless collar + clamp ring (2 pcs 304)", {50: (9, 18, 40), 300: (6, 10, 18), 1000: (1.8, 2.6, 3.8), 5000: (1.3, 1.8, 2.7)}),
    ("Stainless basket, solid tray + slotted band", {50: (8, 15, 30), 300: (5, 8, 14), 1000: (2.0, 2.9, 4.3), 5000: (1.4, 2.0, 3.1)}),
    ("Grease mesh pad (304 knit/woven)", {50: (1.5, 2.5, 5), 300: (0.8, 1.4, 2.5), 1000: (0.45, 0.7, 1.2), 5000: (0.3, 0.5, 0.9)}),
    ("Filter cartridge x2 (installed + spare)", {50: (8, 12, 20), 300: (4.4, 7.0, 12), 1000: (2.4, 3.6, 5.6), 5000: (1.8, 2.8, 4.4)}),
    ("Plastic parts set (6 pcs)", {50: (12, 35, 75), 300: (20, 32, 50), 1000: (3.1, 4.6, 7.5), 5000: (2.4, 3.4, 5.5)}),
    ("Centrifugal fan, 75-85 mm BLDC, PWM + tach", {50: (8, 11, 20), 300: (4.5, 8, 15), 1000: (2.8, 4.0, 6.0), 5000: (2.2, 3.3, 5.0)}),
    ("18650 cell + contacts/tabs + thermal cut-off", {50: (3.5, 5.5, 9), 300: (3.0, 4.2, 6.5), 1000: (1.7, 2.7, 4.3), 5000: (1.4, 2.3, 3.9)}),
    ("PCBA, coated, programmed, tested", {50: (6, 9, 14), 300: (3.5, 5.2, 8), 1000: (2.6, 3.6, 5.5), 5000: (2.1, 3.0, 4.6)}),
    ("Silicone gasket set (4-5 pcs)", {50: (2, 4, 8), 300: (1.2, 2.2, 4), 1000: (0.6, 1.0, 1.8), 5000: (0.45, 0.75, 1.3)}),
    ("Hardware, wiring, NTC leads, labels", {50: (2, 3.5, 6), 300: (1.2, 2.0, 3.5), 1000: (0.6, 0.95, 1.6), 5000: (0.45, 0.75, 1.3)}),
    ("USB-C cable, 1 m", {50: (1, 1.5, 3), 300: (0.7, 1.1, 2.0), 1000: (0.4, 0.65, 1.1), 5000: (0.35, 0.55, 0.95)}),
    ("Packaging set", {50: (5, 8, 14), 300: (3, 4.8, 8), 1000: (2.0, 2.9, 4.5), 5000: (1.5, 2.2, 3.5)}),
]
SCRAP = {50: (0.04, 0.08, 0.12), 300: (0.03, 0.05, 0.08), 1000: (0.02, 0.035, 0.06), 5000: (0.015, 0.025, 0.045)}
LABOR = {50: (0.0, 12.0, 25.0), 300: (4.0, 8.0, 14.0), 1000: (2.5, 3.6, 5.5), 5000: (1.8, 2.6, 4.0)}
CMM = {50: (0, 0, 0), 300: (0, 0, 0), 1000: (0.10, 0.15, 0.22), 5000: (0.08, 0.12, 0.18)}
QC = {50: (0, 0, 0), 300: (0, 0, 0), 1000: (0.3, 0.5, 0.9), 5000: (0.10, 0.18, 0.35)}
CHINA_SHARE = {50: 0.48, 300: 0.90}
FREIGHT_SEA = {1000: (2.7, 4.0, 6.0), 5000: (1.1, 1.6, 2.6)}
BROKER = {1000: (0.35, 0.55, 0.9), 5000: (0.10, 0.18, 0.30)}
TARIFF = {"Low": 0.10, "Mid": 0.35, "High": 0.55}
MPF_HMF = 0.003464 + 0.00125
ASSIST = 40000.0 / 10000.0      # dutiable tooling "assist" (moulds, dies) apportioned over 10,000 units -> $/unit added to customs value
SYS = (0.88, 1.00, 1.20)        # common-mode estimator bias on all material lines


def tri(lo, md, hi, n=N):
    if hi <= lo:
        return np.full(n, md, dtype=float)
    return rng.triangular(lo, md, hi, n)


def p3(x):
    return tuple(np.percentile(x, [10, 50, 90]))


res = {}
for v in VOLS:
    mats = [d_[v] for _, d_ in ITEMS]
    m_nom = sum(x[1] for x in mats)
    s, l, c, q = SCRAP[v], LABOR[v], CMM[v], QC[v]
    t_nom = (m_nom * (1 + s[1]) + l[1]) * (1 + c[1]) + q[1]
    M = sum(tri(*x) for x in mats) * tri(*SYS)
    T = (M * (1 + tri(*s)) + tri(*l)) * (1 + tri(*c)) + tri(*q)
    res[v] = dict(m_nom=m_nom, t_nom=t_nom, M=M, T=T)

print("### UNIT COST BEFORE FREIGHT AND DUTY")
print("| Volume | Materials nominal | Materials P10/P50/P90 | Unit cost nominal | Unit cost P10 / P50 / P90 |")
print("|---|---|---|---|---|")
for v in VOLS:
    r = res[v]
    print("| %d | %.1f | %.1f / %.1f / %.1f | %.1f | %.1f / **%.1f** / %.1f |" % (v, r["m_nom"], *p3(r["M"]), r["t_nom"], *p3(r["T"])))

print("\n### LANDED COST (P50 = plan, P90 = stress)")
landed = {}
print("| Volume | Tariff scenario | Nominal | P10 | **P50 (plan)** | P90 |")
print("|---|---|---|---|---|---|")
for v in VOLS:
    r = res[v]
    for sc, rate in TARIFF.items():
        if v in (50, 300):
            Ld = r["T"] + r["M"] * CHINA_SHARE[v] * rate
            nom = r["t_nom"] + r["m_nom"] * CHINA_SHARE[v] * rate
        else:
            F = tri(*FREIGHT_SEA[v]); B = tri(*BROKER[v])
            Ld = r["T"] + F + B + (r["T"] * 1.01 + ASSIST) * (rate + MPF_HMF)
            nom = r["t_nom"] + FREIGHT_SEA[v][1] + BROKER[v][1] + (r["t_nom"] * 1.01 + ASSIST) * (rate + MPF_HMF)
        landed[(v, sc)] = dict(nom=nom, p=p3(Ld))
        print("| %d | %s (%d%%) | %.1f | %.1f | **%.1f** | %.1f |" % (v, sc, rate * 100, nom, *p3(Ld)))

# plan-basis scaling: ratio P50/nominal of ex-works at 1k and 5k
k1 = np.percentile(res[1000]["T"], 50); k5 = np.percentile(res[5000]["T"], 50)
expn = math.log(k5 / k1) / math.log(5)
f1 = FREIGHT_SEA[1000][1] + BROKER[1000][1]; f5 = FREIGHT_SEA[5000][1] + BROKER[5000][1]
fex = math.log(f5 / f1) / math.log(5)
def exw(n):
    return k1 * (n / 1000.0) ** expn
def frt(n):
    return f1 * (n / 1000.0) ** fex
def land(e, n, rate):
    return e + frt(n) + (e * 1.01 + ASSIST) * (rate + MPF_HMF)
print("\nplan (P50) ex-works: 1k %.1f, 5k %.1f, exponent %.3f (x%.2f per doubling)" % (k1, k5, expn, 2 ** expn))
print("\n### PLAN-BASIS (P50) COST VS VOLUME, base V2 configuration")
print("| Units | Ex-works | Freight+broker | Landed Low | Landed Mid | Landed High |")
print("|---|---|---|---|---|---|")
for n in (1000, 2000, 3000, 5000, 10000, 20000):
    e = exw(n)
    print("| %d | %.1f | %.2f | %.1f | %.1f | %.1f |" % (n, e, frt(n), *[land(e, n, r) for r in TARIFF.values()]))

# configurations
ratio5 = k5 / res[5000]["t_nom"]
m5 = res[5000]["m_nom"]
def exw_cfg(mat, lab=2.6, cm=0.12, qc=0.18, sc=0.025):
    return ((mat * (1 + sc) + lab) * (1 + cm) + qc) * ratio5
LEVERS = [
    ("Ship 1 cartridge in the box; sell spares as a 3-pack", 1.40),
    ("Merge collar + clamp ring into one bayonet collar with silicone grommet; basket hangs from it", 1.20),
    ("Plastic parts 6 -> 4 (battery door into twist cap, flexure button)", 0.70),
    ("Fin-lip silicone rim, about 200 g -> 130 g", 0.60),
    ("1S-native fan motor, delete 12 V boost stage", 0.50),
    ("Kraft E-flute box, one colour + sleeve", 0.60),
]
save = sum(x[1] for x in LEVERS)
base5 = k5
lean5 = exw_cfg(m5 - save, lab=2.4, cm=0.10)
lite5 = exw_cfg(m5 - save - 3.3, lab=2.2, cm=0.10)
print("\n### CONFIGURATIONS (plan basis, 5,000 units, sea freight)")
print("| Configuration | Ex-works | Landed Low | Landed Mid | Landed High |")
print("|---|---|---|---|---|")
cfgs = (("Base V2 as briefed", base5, 5000), ("V2-Lean (six levers below)", lean5, 5000), ("V2-Lite corded (Lean minus cell, charger, door)", lite5, 5000),
        ("V2-Lean at 20,000 units/yr", lean5 * (4) ** expn, 20000), ("V2-Lite at 20,000 units/yr", lite5 * (4) ** expn, 20000))
for nm, e, n in cfgs:
    print("| %s | %.1f | %.1f | %.1f | %.1f |" % (nm, e, *[land(e, n, r) for r in TARIFF.values()]))
print("lean levers total %.2f in materials" % save)
def lean_exw(n):
    return lean5 * (n / 5000.0) ** expn

# ---------------- channel contribution
def ks(P, Lc, mkt, ship_charged=12.0, ship_cost=13.5):
    rev = P + ship_charged
    return rev - (0.095 * rev + 0.20) - 0.01 * P - 0.04 * (Lc + ship_cost) - mkt * P - ship_cost - Lc
def dtc(P, Lc, cac, ship_cost=13.5):
    return P - (0.029 * P + 0.30) - 0.06 * P - cac - ship_cost - Lc
def amz(P, Lc, tacos=0.15, fba=8.3, misc=2.0):
    return P * (1 - 0.15 - tacos - 0.05) - fba - misc - Lc
def whl(P, Lc):
    return 0.47 * P - 1.5 - Lc

PR = (49, 69, 79, 89, 99, 109, 129, 149)
for Lc in (34, 44, 54, 62):
    print("\n#### Contribution per unit at landed cost $%d" % Lc)
    print("| Price | Kickstarter, organic-led (10% mkt) | Kickstarter, ad-driven (27% mkt) | DTC, free shipping, CAC $15 | DTC, free shipping, CAC $40 | Amazon FBA, TACoS 15% | Wholesale at 50% of MSRP |")
    print("|---|---|---|---|---|---|---|")
    for P in PR:
        print("| $%d | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f |" % (P, ks(P, Lc, 0.10), ks(P, Lc, 0.27), dtc(P, Lc, 15), dtc(P, Lc, 40), amz(P, Lc), whl(P, Lc)))

# minimum price for target contribution
print("\n### Minimum price for a target contribution")
def solve(fn, target):
    lo, hi = 20.0, 400.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if fn(mid) > target:
            hi = mid
        else:
            lo = mid
    return hi
print("| Landed cost | KS organic, contribution >= $20 | KS ad-driven, >= $20 | DTC CAC $15, >= 20% of price | DTC CAC $40, >= 15% of price | Amazon, >= 15% of price | Wholesale, >= 10% of MSRP |")
print("|---|---|---|---|---|---|---|")
for Lc in (30, 34, 38, 44, 50, 54, 62):
    a = solve(lambda P: ks(P, Lc, 0.10), 20)
    b = solve(lambda P: ks(P, Lc, 0.27), 20)
    c = solve(lambda P: dtc(P, Lc, 15) - 0.20 * P, 0)
    d = solve(lambda P: dtc(P, Lc, 40) - 0.15 * P, 0)
    e = solve(lambda P: amz(P, Lc) - 0.15 * P, 0)
    f = solve(lambda P: whl(P, Lc) - 0.10 * P, 0)
    print("| $%d | $%.0f | $%.0f | $%.0f | $%.0f | $%.0f | $%.0f |" % (Lc, a, b, c, d, e, f))

# ---------------- campaign P&L
NRE = {"lean": 42000, "nominal": 72000, "high": 138000}
FIX = 12000
print("\n### CAMPAIGN P&L (plan-basis cost, sea freight)")
print("| Config / tariff | Backers | Price | Marketing | Landed per unit | Contribution per unit | Surplus after NRE lean 42k + 12k | Surplus after NRE nominal 72k + 12k |")
print("|---|---|---|---|---|---|---|---|")
for cfg, fn in (("Base", exw), ("Lean", lean_exw)):
    for sc in ("Low", "Mid"):
        for n in (1000, 2000, 3000, 5000):
            for P in (79, 99, 109, 129):
                for mk in (0.10, 0.27):
                    e = fn(n)
                    Lc = land(e, n, TARIFF[sc])
                    c = ks(P, Lc, mk)
                    print("| %s / %s | %d | $%d | %d%% | %.1f | %.1f | %+.0fk | %+.0fk |" % (cfg, sc, n, P, mk * 100, Lc, c, (c * n - NRE["lean"] - FIX) / 1000, (c * n - NRE["nominal"] - FIX) / 1000))

print("\n### BREAK-EVEN BACKERS (plan basis; volume-dependent cost solved iteratively)")
def breakeven(fn, rate, P, mk, fixed):
    for n in range(300, 60001, 25):
        e = fn(max(n, 500)); Lc = land(e, max(n, 500), rate)
        if ks(P, Lc, mk) * n >= fixed:
            return n
    return None
print("| Config | Tariff | Price | Marketing | BE backers, fixed 54k (lean NRE) | BE backers, fixed 84k (nominal NRE) | BE backers, fixed 150k (high NRE) |")
print("|---|---|---|---|---|---|---|")
for cfg, fn in (("Base", exw), ("Lean", lean_exw)):
    for sc in ("Low", "Mid", "High"):
        for P in (79, 89, 99, 109, 129):
            for mk in (0.10, 0.27):
                out = []
                for fixed in (54000, 84000, 150000):
                    b = breakeven(fn, TARIFF[sc], P, mk, fixed)
                    out.append("%d" % b if b else ">60,000")
                print("| %s | %s | $%d | %d%% | %s | %s | %s |" % (cfg, sc, P, mk * 100, *out))

# ---------------- tornado at 5k, plan basis, mid tariff
print("\n### SENSITIVITY of landed cost (base: 5,000 units, mid tariff, plan basis = %.1f)" % land(k5, 5000, 0.35))
b0 = land(k5, 5000, 0.35)
rows = [
    ("Tariff 10% <-> 55%", land(k5, 5000, 0.10), land(k5, 5000, 0.55)),
    ("Volume 20,000 <-> 2,000 units", land(exw(20000), 20000, 0.35), land(exw(2000), 2000, 0.35)),
    ("Lean configuration <-> base", land(lean5, 5000, 0.35), b0),
    ("Estimate error P10 <-> P90 (ex-works)", land(np.percentile(res[5000]["T"], 10), 5000, 0.35), land(np.percentile(res[5000]["T"], 90), 5000, 0.35)),
    ("Sea <-> air freight", b0, b0 + 10.4),
    ("CM margin 8% <-> 18% (on about $33)", b0 - 0.04 * 33 * 1.36, b0 + 0.06 * 33 * 1.36),
]
for nm, lo_, hi_ in rows:
    print("| %s | %.1f | %.1f | %.1f |" % (nm, lo_, hi_, hi_ - lo_))

# ---------------- 300-unit route B (CM-built with production tooling)
e300 = exw(300) * 1.05
print("\n300-unit CM route: ex-works %.1f; landed sea(LCL 6.5) low/mid/high: %s; air (+14): mid %.1f" % (
    e300, ", ".join("%.1f" % (e300 + 6.5 + (e300 * 1.01 + ASSIST) * (r + MPF_HMF)) for r in TARIFF.values()), e300 + 14 + (e300 * 1.01 + ASSIST) * (0.35 + MPF_HMF)))
print("300-unit US MJF route plan (P50) low/mid/high: %s" % ", ".join("%.1f" % landed[(300, s)]["p"][1] for s in TARIFF))
print("50-unit pilot plan (P50) low/mid/high: %s ; P90 mid %.1f" % (", ".join("%.1f" % landed[(50, s)]["p"][1] for s in TARIFF), landed[(50, "Mid")]["p"][2]))
lean50 = sum(d_[50][0] for _, d_ in ITEMS)
print("lean 50 pilot: materials (lows) %.0f; +8%% scrap +10%% tariff on 48%% = %.0f ; at mid tariff %.0f" % (lean50, lean50 * 1.08 + lean50 * 0.48 * 0.10, lean50 * 1.08 + lean50 * 0.48 * 0.35))

# consumables
print("\n### Cartridge economics (cartridge OEM cost 1.4, landed at mid tariff ~ x1.45)")
for price in (19.99, 24.99, 29.99):
    cogs = 3 * 1.4 * 1.45 + 0.6
    d_ = price - (0.029 * price + 0.3) - cogs - 3.0 - 5.0
    a_ = price - 0.15 * price - cogs - 3.9 - 0.10 * price
    print("3-pack at $%.2f: landed COGS %.2f; DTC contribution %.2f; Amazon contribution %.2f" % (price, cogs, d_, a_))
print("annual per active user at 5 cartridges/yr (1.67 packs): %.1f to %.1f" % (1.67 * 4.4, 1.67 * 9.3))

# working capital for a campaign-funded run
print("\n### Cash need to deliver N units (plan basis, mid tariff, nominal NRE 72k)")
for n in (1000, 2000, 3000, 5000):
    e = exw(n); Lc = land(e, n, 0.35)
    prod = e * n; logi = (Lc - e) * n; ful = 13.5 * n
    print("| %d | ex-works %.0fk | freight+duty %.0fk | fulfilment %.0fk | NRE 72k | total %.0fk | per backer %.0f |" % (n, prod / 1000, logi / 1000, ful / 1000, (prod + logi + ful + 72000) / 1000, (prod + logi + ful + 72000) / n))
