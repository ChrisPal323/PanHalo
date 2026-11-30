"""Lens review of the cartridge (founder's eye, user's hands): the hand numbers. Every input is from R4_cartridge.md
(sections 2, 3, 4, 8, 10.2) unless marked (est.). Run: python3 ch_numbers.py > ch_numbers.out"""
from math import pi, atan, degrees, sqrt

print("1. Pulling the cartridge out by ONE tab: does the cup wedge in the chimney (the drawer effect)?")
L_full = 4.95 - (-13.75)          # cup engaged in the chimney bore, cap locked: z -13.75 to 4.95
gap_d = 67.5 - 66.5               # diametral clearance cup / bore
e_tab = (67.5 + 69.5) / 2         # tab's distance from the axis
for mu, what in ((0.3, "dry nylon on anodised Al (est.)"), (0.15, "greasy (est.)")):
    for L in (L_full, 10.0, 5.0):
        e_jam = L / (2 * mu)
        print("   mu %.2f %-32s engaged %4.1f mm: wedges if the pull is off the axis by more than %5.1f mm; one tab is at %.1f -> %s"
              % (mu, what, L, e_jam, e_tab, "WEDGES" if e_tab > e_jam else "slides"))
print("   free tilt before the cup touches at both ends: %.1f deg fully in (%.1f mm rise of one tab over the other, 137 mm apart)"
      % (degrees(atan(gap_d / L_full)), 137 * gap_d / L_full))
print("   the lip leaves the bore after about 3 mm (R4_cartridge 3): one tab lifted 3 mm = %.1f deg tilt; the cup touches at %.1f deg"
      % (degrees(atan(3 / 137)), degrees(atan(gap_d / L_full))))

print("\n2. Spoke stress when a hand presses the middle (R4_cartridge 8.1: 12.9 MPa at the web end for 10 N on the cup)")
for F, what in ((10, "a light press"), (20, "a thumb push on the pack's centre (est.)"), (30, "a firm thumb push / a cocked cup forced (est.)"),
                (74, "the basket pushed on over a cocked cup (top of its 36-74 N)")):
    s = 12.9 * F / 10
    print("   %3d N %-50s %5.1f MPa at the web end  (limit 12 shock; PA12 breaks at about 48 cold, about 25 at 100 C, est.)" % (F, what, s))
# a wider spoke: stress scales with 1/width at the same height
for w in (3.0, 4.0):
    print("   spoke %.1f wide at the web end instead of 5.0? (no: the web end is already 5.0; the cup end 2.0 -> %.1f: 9.8 x 2/%.1f = %.1f MPa at 10 N)"
          % (w, w, w, 9.8 * 2 / w))

print("\n3. Pinching a tab with greasy fingers (tab 14 x 4.3 proud x 2.0 thick)")
for pull in (4, 12, 24):
    per_tab = pull / 2
    for mu in (0.15, 0.3, 0.5):
        pinch = per_tab / (2 * mu)
        print("   pull %2d N (two tabs, %4.1f each), skin friction %.2f: pinch force per tab %5.1f N%s" % (
            pull, per_tab, mu, pinch, "  (one-hand fingertip pinch is about 40 to 70 N for an adult, est.)" if pull == 24 and mu == 0.15 else ""))
print("   fingertip pad depth needed to hold a 4.3 mm tab without the nail touching the base: about 4 to 6 mm (est.) -> the inner finger")
print("   rests on the pack's dirty face (r < 67.5) and the outer one on the flange; one grip ridge is all that is above the pad's centre")

print("\n4. Dropping it in: the cup has to find the chimney before the lip touches anything")
print("   cup top enters the chimney mouth (z -13.75) when the cartridge is %.1f mm out; the lip meets the skirt's end (z -27.0) at about %.1f mm out"
      % (4.95 + 13.75, -23.5 + 27.0))
print("   so the cup is guided by nothing for the first %.1f mm: it must be centred within +-%.2f mm by eye (no chamfer on the cup top or the bore mouth)"
      % (18.7 - 3.5, gap_d / 2))
print("   what the eye can use: flange dia 145.0 against the skirt's outside dia 146.0 (0.5 mm a side): the hand can centre to about +-1 mm (est.)")

print("\n5. Cutting the lip G11 by hand: squeeze budget (R4_cartridge 4.1: 0.95 nominal)")
for cut in (0.3, 0.5):
    worst = 0.95 - 0.21 - cut - 0.4
    rss = 0.95 - sqrt(0.21 ** 2 + cut ** 2 + 0.4 ** 2)
    print("   knife cut +-%.1f: worst stack %.2f mm (%s), root-sum-square %.2f mm" % (cut, worst, "touches" if worst > 0 else "NO CONTACT at the narrow side", rss))

print("\n6. Founder's making time per batch of three (use 3.10) and the parts per cartridge")
r3 = ["M-C04 machined frame", "G7 band (2 pieces)", "BP-05 pack", "BP-06 carbon (2 discs)", "G8 wrap", "3 dabs"]
r4 = ["M-C10 printed frame", "M-C11 top grid", "G11 lip", "BP-05 pack (3 web notches)", "BP-06 carbon (5 discs)", "2 mesh discs", "3 dabs (grid)", "2 pitch beads"]
print("   r3 items per cartridge: %d (%s)" % (len(r3), ", ".join(r3)))
print("   r4 items per cartridge: %d (%s)" % (len(r4), ", ".join(r4)))
print("   new tools: M-X07 lip template; changed: M-X01 disc guide 138 -> 134, M-X02c holding comb (flange side), basket notch (one milling step)")

print("\n7. How much of the tell-tale's grey band (flange rim r 72.5, z -31.0 to -27.5) shows through the notch (bore r 73.65,")
print("   outside r 74.65, notch z -22.5 to -31.0; skirt r 73.0 down to z -27.0), lid upside down, by the angle of the look")
from math import tan, radians as _r
for th in (0, 15, 30, 45, 55, 60):
    t = tan(_r(th))
    lo = -31.0
    hi = min(-22.5, -27.5 - 2.15 * t, -27.0 - 0.65 * t)
    print("   look %2d deg below level (toward the cap): grey band seen over %.2f mm of the notch's height" % (th, max(0.0, hi - lo)))
