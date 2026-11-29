import math
MPF_HMF = 0.003464 + 0.00125
def ks(P, Lc, mkt, ship_charged=12.0, ship_cost=13.5):
    rev = P + ship_charged
    return rev - (0.095 * rev + 0.20) - 0.01 * P - 0.04 * (Lc + ship_cost) - mkt * P - ship_cost - Lc
def dtc(P, Lc, cac, ship_cost=13.5):
    return P - (0.029 * P + 0.30) - 0.06 * P - cac - ship_cost - Lc
def amz(P, Lc, tacos=0.15, fba=8.3, misc=2.0):
    return P * (1 - 0.15 - tacos - 0.05) - fba - misc - Lc
def whl(P, Lc):
    return 0.47 * P - 1.5 - Lc
def solve(fn, target=0.0):
    lo, hi = 20.0, 600.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if fn(mid) > target: hi = mid
        else: lo = mid
    return hi
rows = [("Base V2, 5k, Low", 45.8), ("Base V2, 5k, Mid", 56.8), ("Base V2, 5k, High", 65.5), ("Base V2, 3k, Mid", 62.7), ("Base V2, 2k, Mid", 67.9),
        ("Lean, 5k, Low", 37.8), ("Lean, 5k, Mid", 47.0), ("Lean, 5k, High", 54.3), ("Lean, 3k, Mid", 51.9), ("Lean, 2k, Mid", 56.3), ("Lean, 3k, Low", 42.0),
        ("Lite corded, 5k, Low", 33.0), ("Lite corded, 5k, Mid", 41.0), ("Lean, 20k, Low", 28.8), ("Lean, 20k, Mid", 36.1), ("Lite, 20k, Low", 25.0), ("Lite, 20k, Mid", 31.5)]
print("| Scenario | Landed (plan) | KS floor organic (>= $20/unit) | KS floor ad-driven (>= $20/unit) | MSRP floor DTC, CAC $15, 20% margin | MSRP floor DTC, CAC $40, 15% | MSRP floor Amazon, 15% | MSRP floor wholesale, 10% | Landed as % of $79 | of $99 | of $129 |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for nm, L in rows:
    a = solve(lambda P: ks(P, L, 0.10), 20); b = solve(lambda P: ks(P, L, 0.27), 20)
    c = solve(lambda P: dtc(P, L, 15) - 0.20 * P); d = solve(lambda P: dtc(P, L, 40) - 0.15 * P)
    e = solve(lambda P: amz(P, L) - 0.15 * P); f = solve(lambda P: whl(P, L) - 0.10 * P)
    print("| %s | $%.0f | $%.0f | $%.0f | $%.0f | $%.0f | $%.0f | $%.0f | %.0f%% | %.0f%% | %.0f%% |" % (nm, L, a, b, c, d, e, f, L/79*100, L/99*100, L/129*100))

# BOM dollar multiplier
for rate in (0.10, 0.35, 0.55):
    exw = 1.0 * 1.025 * 1.12
    print("tariff %.0f%%: $1 materials -> ex-works %.2f -> landed %.2f -> MSRP at 3x %.2f" % (rate*100, exw, exw * (1 + 1.01 * (rate + MPF_HMF)), 3 * exw * (1 + 1.01 * (rate + MPF_HMF))))

# all-in cost per backer delivered (plan basis) for base and lean, low & mid, NRE lean and nominal
k1, k5 = 53.1, 39.4
expn = math.log(k5 / k1) / math.log(5)
f1, f5 = 4.55, 1.78
fex = math.log(f5 / f1) / math.log(5)
ASSIST = 4.0
lean5 = 32.2
def exw_b(n): return k1 * (n / 1000.0) ** expn
def exw_l(n): return lean5 * (n / 5000.0) ** expn
def land(e, n, rate): return e + f1 * (n / 1000.0) ** fex + (e * 1.01 + ASSIST) * (rate + MPF_HMF)
print("\n| Backers | Base/Mid, NRE 72k | Base/Low, NRE 72k | Lean/Mid, NRE 42k | Lean/Low, NRE 42k |  (all-in cost per backer delivered incl. $13.5 fulfilment, 4% replacements, $12k campaign fixed)")
for n in (1000, 2000, 3000, 5000):
    out = []
    for fn, rate, nre in ((exw_b, 0.35, 72000), (exw_b, 0.10, 72000), (exw_l, 0.35, 42000), (exw_l, 0.10, 42000)):
        L = land(fn(n), n, rate)
        out.append(L * 1.04 + 13.5 * 1.04 + (nre + 12000) / n)
    print("| %d | " % n + " | ".join("$%.0f" % x for x in out) + " |")
print("net revenue per backer after fees (9.5%%+0.2, 1%% PM) incl. $12 shipping: " + ", ".join("$%d->%.1f (organic 10%%: %.1f; ads 27%%: %.1f)" % (P, (P + 12) - (0.095 * (P + 12) + 0.2) - 0.01 * P, (P + 12) - (0.095 * (P + 12) + 0.2) - 0.01 * P - 0.10 * P, (P + 12) - (0.095 * (P + 12) + 0.2) - 0.01 * P - 0.27 * P) for P in (49, 69, 79, 89, 99, 109, 129)))

# levers on plan basis
ratio5 = 39.4 / 35.4
print()
for nm, s in (("1 cartridge", 1.40), ("merge collar/clamp", 1.20), ("6->4 plastics", 0.70), ("rim mass", 0.60), ("1S fan", 0.50), ("kraft pack", 0.60), ("corded lite", 3.30), ("tier-2 cell", 1.00), ("PCB BOM", 0.65), ("windows+mesh band", 0.55), ("conformal coat", 0.20)):
    e = s * 1.025 * 1.12 * ratio5
    print("%-22s materials %.2f -> ex-works %.2f -> landed low %.2f / mid %.2f / high %.2f" % (nm, s, e, e * 1.106, e * 1.358, e * 1.56))
# freight details
for n, units_cbm in ((300, 0.0159), (1000, 0.0159), (5000, 0.0159)):
    print(n, "units ->", round(n * units_cbm, 1), "CBM; gross kg", n * 1.95)
print("40HQ capacity units at 68 CBM:", int(68 / 0.0159), " nested box:", int(68 / (0.0103 * 1.12)))
print("air chargeable per unit kg (6000 divisor, 12% carton overhead):", round(14.157 / 6 * 1.12, 2), "nested:", round(10.3 / 6 * 1.12, 2))
import math
MPF_HMF = 0.003464 + 0.00125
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
for nm, Lc in (("A. Lean, 5k, Low tariff", 38), ("B. Base, 5k, Low tariff", 46), ("C. Lean, 3k, Mid tariff", 52), ("D. Base, 5k, Mid tariff", 57), ("E. Base, 3k, Mid tariff", 63)):
    print("\n**%s: landed $%d**\n" % (nm, Lc))
    print("| Price | Kickstarter, organic-led | Kickstarter, ad-driven | DTC, CAC $15 | DTC, CAC $40 | Amazon FBA | Wholesale |")
    print("|---|---|---|---|---|---|---|")
    for P in PR:
        print("| $%d | %+.0f | %+.0f | %+.0f | %+.0f | %+.0f | %+.0f |" % (P, ks(P, Lc, 0.10), ks(P, Lc, 0.27), dtc(P, Lc, 15), dtc(P, Lc, 40), amz(P, Lc), whl(P, Lc)))

k1, k5 = 53.1, 39.4
expn = math.log(k5 / k1) / math.log(5)
f1, f5 = 4.55, 1.78
fex = math.log(f5 / f1) / math.log(5)
ASSIST = 4.0
lean5 = 32.2
def exw_b(n): return k1 * (n / 1000.0) ** expn
def exw_l(n): return lean5 * (n / 5000.0) ** expn
def land(e, n, rate): return e + f1 * (n / 1000.0) ** fex + (e * 1.01 + ASSIST) * (rate + MPF_HMF)
print("\n| Backers | Price | Base / Mid tariff / NRE 72k | Lean / Mid tariff / NRE 42k | Lean / Low tariff / NRE 42k | Base / Low tariff / NRE 72k |")
print("|---|---|---|---|---|---|")
for n in (1000, 2000, 3000, 5000):
    for P in (79, 89, 99, 109, 129):
        out = []
        for fn, rate, nre in ((exw_b, 0.35, 72000), (exw_l, 0.35, 42000), (exw_l, 0.10, 42000), (exw_b, 0.10, 72000)):
            L = land(fn(n), n, rate)
            c10 = ks(P, L, 0.10) * n - nre - 12000
            c27 = ks(P, L, 0.27) * n - nre - 12000
            out.append("%+.0fk / %+.0fk" % (c10 / 1000, c27 / 1000))
        print("| %d | $%d | %s |" % (n, P, " | ".join(out)))
for n in (1000, 2000, 3000, 5000):
    print(n, "base mid %.1f low %.1f high %.1f | lean mid %.1f low %.1f high %.1f | exw base %.1f lean %.1f" % (land(exw_b(n), n, .35), land(exw_b(n), n, .10), land(exw_b(n), n, .55), land(exw_l(n), n, .35), land(exw_l(n), n, .10), land(exw_l(n), n, .55), exw_b(n), exw_l(n)))
# steady state at MSRP options
print()
for nm, Lc in (("Lean 5k Low", 38), ("Lean 5k Mid", 47), ("Base 5k Low", 46), ("Base 5k Mid", 57), ("Lean 20k Low", 29), ("Lean 20k Mid", 36)):
    print(nm, " | ".join("$%d: DTC15 %+.0f (%.0f%%) DTC40 %+.0f AMZ %+.0f (%.0f%%) WHL %+.0f" % (P, dtc(P, Lc, 15), dtc(P, Lc, 15) / P * 100, dtc(P, Lc, 40), amz(P, Lc), amz(P, Lc) / P * 100, whl(P, Lc)) for P in (79, 99, 129)))
