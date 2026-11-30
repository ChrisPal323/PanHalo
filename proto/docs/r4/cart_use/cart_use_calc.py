"""D-cart making and use: the numbers of R4_cartridge_use.md. python3 cart_use_calc.py  (prints; no model needed).
Every input is named with its source; (est.) where it is an estimate."""
import math
P = print
# ---------- 1. Media strip and the cutting plan of one 16x25x1 filter ----------
pitch, depth, n = 3.0, 10.0, 46                      # baseline: 46 pleats at 3.0 pitch, 10 deep
slant = math.hypot(depth, pitch / 2)
L = n * 2 * slant
P("1. strip length: 46 x 2 x %.2f = %.0f mm; with 10 mm for the ends: %.0f -> cut 940; width 150 (disc 138 + 12)" % (slant, L, L + 10))
face = (15.69 * 25.4, 24.69 * 25.4)                  # actual size of a nominal 16x25x1 (R12_products.csv)
frame_lip = 15.0                                     # cardboard frame's inner lip (est.)
usable = (face[0] - 2 * frame_lip, face[1] - 2 * frame_lip)
for k in (2.0, 2.3, 2.6):                            # media length / face length (R12: 2.3; est. range)
    # A: fold lines along the 16 in side; B: fold lines along the 25 in side
    A = (usable[0], usable[1] * k)                   # (length along old folds, length across old folds)
    B = (usable[1], usable[0] * k)
    def strips(sheet):
        along, across = sheet                         # strip 940 must lie across the old folds (only that side is long enough)
        a = int(along // 152) * int(across // 942)
        b = int(across // 152) * int(along // 942)
        return max(a, b), a, b
    P("   k %.1f: A (old folds along 16 in): sheet %.0f x %.0f -> %d strips;  B (old folds along 25 in): sheet %.0f x %.0f -> %d strips"
      % (k, A[0], A[1], strips(A)[0], B[0], B[1], strips(B)[0]))
P("   strip area %.3f m2; one cartridge's pack media in the disc about 0.09 m2 (baseline)" % (0.150 * 0.940))
# ---------- 2. Sealant for potting the edge ----------
r_wall = 69.2; band = 3.0; h = 10.0                   # pot a 3 mm band at the wall, full pack depth (est. of what fills)
media_frac = 0.45 / 1.5                              # 0.45 media in each 1.5 half pitch (BP-05 as modelled)
vol_band = 2 * math.pi * (r_wall - band / 2) * band * h * (1 - media_frac) / 1000
fillet = 2 * math.pi * r_wall * 0.5 * 2.5 * 2.5 / 1000 * 2      # two 2.5 mm triangular fillets (top and bottom face, est.)
P("2. sealant: pot band %.1f ml + fillets %.1f ml = %.1f ml per cartridge (calc); x3 = %.0f ml; tube 90 ml"
  % (vol_band, fillet, vol_band + fillet, 3 * (vol_band + fillet)))
# ---------- 3. Carbon discs ----------
cup_id = 66.7 - 2 * 1.2
area = math.pi * (64.0 / 2) ** 2 / 1e6
pad_gsm = 104.0 / (16 * 48 * 0.0254 ** 2)             # GreenR3 16x48 in, 104 g (R12_products.csv)
P("3. cup inside dia %.1f; disc dia 64: %.1f cm2. GreenR3 pad %.0f g/m2 (with carrier), 3.2 mm thick" % (cup_id, area * 1e4, pad_gsm))
for t, nlay in ((3.2, 6), (10.0, 2)):
    m = nlay * pad_gsm * area if t == 3.2 else float('nan')
    P("   pad %.1f mm x %d layers = %.1f mm stack; pad mass %.1f g (carbon about half: %.1f g, est.)" % (t, nlay, t * nlay, m, m / 2))
discs_per_sheet = int(406 // 66) * int(1219 // 66)
P("   discs dia 64 on a 66 grid from one 16x48 in sheet: %d (3 cartridges x 6 = 18)" % discs_per_sheet)
# ---------- 4. Face velocity at the carbon and the loss of the closing meshes ----------
rho = 0.96                                            # air at 95 C, kg/m3
for name, q in (("Low", 4.0), ("Medium", 5.1), ("High", 7.2)):
    v = q / 1000 / area
    # woven screen 40 mesh, wire 0.25: open fraction a; loss coefficient K = (1-a)/a^2 * 0.8 (est., Idelchik-type, Re ~ 20)
    a = (25.4 / 40 - 0.254) ** 2 / (25.4 / 40) ** 2
    K = 1.3 * (1 - a) / a ** 2
    dp = K * 0.5 * rho * v ** 2
    P("4. %-6s %.1f L/s: carbon face %.2f m/s; contact time in 20 mm %.0f ms; one 40-mesh disc (open %.0f %%) %.1f Pa (est.); "
      "a disc of Filtrete media there would cost about %.0f Pa (15 Pa at 0.053 m/s, linear)" % (name, q, v, 20 / v, a * 100, dp, 15 * v / 0.053))
# ---------- 5. Life ----------
P("5. carbon life (R12 3.1 method): held = carbon g x 2..4 %; captured smell 0.2..1 mg/min of frying (est.)")
for cname, g in (("pad stack (first build)", 3.0), ("honeycomb 15 g", 15.0), ("honeycomb 25 g", 25.0)):
    lo = g * 0.02 / 1.0e-3 / 60; hi = g * 0.04 / 0.2e-3 / 60; mid = g * 0.03 / 0.5e-3 / 60
    P("   %-24s %.1f to %.0f h, central %.1f h" % (cname, lo, hi, mid))
P("   pack grease load: fine smoke reaching the pack 1..5 mg/min of frying (est.), caught 30..60 %% (discharged media, est.)")
for hrs in (10, 20, 40):
    lo = 1 * 0.3 * 60 * hrs / 1000; hi = 5 * 0.6 * 60 * hrs / 1000
    P("   %2d h: %.1f to %.1f g on 0.09 m2 = %.0f to %.0f g/m2 (Pleatex dust-holding 63 g/m2 for test dust, R12_products.csv)"
      % (hrs, lo, hi, lo / 0.09, hi / 0.09))
# ---------- 6. Counter weighting ----------
q = {"Low": 4.0, "Medium": 5.1, "High": 7.2}
for s, f in q.items():
    w = f / 5.1
    P("6. %-6s weight %.2f (flow / Medium flow); 20 h-at-Medium lasts %.1f h at %s only" % (s, w, 20 / w, s))
P("   integer form: count seconds x (4, 5, 7) for Low, Medium, High; due at 20 h x 3600 x 5 = %d units; 32-bit counter" % (20 * 3600 * 5))
# ---------- 7. Product cartridge cost (R12 section 5 lines, with this file's choices) and the cook's running cost ----------
lines = {  # item: (1,000 low, high, 10,000 low, high), USD per cartridge (est.): R12 section 5's four lines plus this file's changes
    "media 0.1 m2 incl. waste (R12)": (0.20, 0.40, 0.10, 0.30),
    "honeycomb carbon disc 20-30 g, cut (R12)": (0.40, 0.80, 0.20, 0.40),
    "frame about 15 g without mould share (R12 PP line) + unfilled PBT instead of PP (+0.03, est.)": (1.03, 1.53, 0.23, 0.33),
    "potting, scrims, lip, assembly, test, bag (R12)": (0.80, 1.30, 0.40, 0.60),
    "change: two-part silicone potting instead of PU (+0.10 to 0.20, est.)": (0.10, 0.20, 0.10, 0.20),
    "change: separate moulded silicone ring instead of a moulded-on lip (+0.05 to 0.10, est.)": (0.05, 0.10, 0.05, 0.10),
}
lo1 = sum(v[0] for v in lines.values()); hi1 = sum(v[1] for v in lines.values())
lo2 = sum(v[2] for v in lines.values()); hi2 = sum(v[3] for v in lines.values())
for k, v in lines.items():
    P("7. %-100s %.2f-%.2f | %.2f-%.2f" % (k, *v))
P("7. total per cartridge: 1,000 units USD %.2f to %.2f; 10,000 units USD %.2f to %.2f (est.)" % (lo1, hi1, lo2, hi2))
moulds = (8000 + 3000, 15000 + 5000)        # frame mould (R12) + silicone ring mould (est.)
P("   moulds USD %d to %d: paid over 1,000 = %.0f to %.0f per cartridge; over 10,000 = %.1f to %.1f" % (moulds[0], moulds[1], moulds[0] / 1000, moulds[1] / 1000, moulds[0] / 1e4, moulds[1] / 1e4))
P("   3-pack factory cost at 10,000: USD %.1f to %.1f (+ mould share %.1f to %.1f); retail USD 27 = %.1f to %.1f times factory cost" %
  (3 * lo2, 3 * hi2, 3 * moulds[0] / 1e4, 3 * moulds[1] / 1e4, 27 / (3 * hi2 + 3 * moulds[1] / 1e4), 27 / (3 * lo2)))
for hw in (2, 4, 7):
    yr = hw * 52; n = yr / 20.0
    P("   cook running the fan %d h a week: %d h a year = %.1f cartridges = USD %.0f a year at USD 27 per 3-pack (life 20 h); USD %.0f at 40 h" % (hw, yr, n, n / 3 * 27, n / 6 * 27))
