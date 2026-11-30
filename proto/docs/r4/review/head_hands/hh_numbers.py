"""Lens review of the head (founder's eye, user's hands): the hand numbers of R4_head_review_hands.md.
Every input is a number of R4_head.md / R4_head_light_port.md / cad/PARAMS_v4.md; estimates are marked (est.)."""
from math import sqrt, radians, degrees, atan, cos, pi

k = 1 / sqrt(2)
print("1. LIGHT BAND AGAINST THE V2 REVIEW")
v2_slant = 3.5 / k                                    # V2 halo_w 3.5 = horizontal width of a 45 deg chamfer
print("   V2 halo: chamfer 3.5 x 45 deg on dia 74 -> slant %.2f mm, seen from above 3.50 mm, 3 gaps of 4 deg -> %.0f %% of the ring" % (v2_slant, 100 * (360 - 12) / 360))
print("   r4 band: 2.0 on a 2.2 x 45 chamfer (slant %.2f) -> seen from above %.2f mm; 3 x 70 deg -> %.0f %% of the ring" % (2.2 / k, 2.0 * k, 100 * 210 / 360))
print("   r4 width / V2 width (slant): %.2f; with the black lines (whole chamfer) %.2f" % (2.0 / v2_slant, (2.2 / k) / v2_slant))
for d in (1.0, 3.0, 5.0):
    print("   seen from %.0f m: band 2.0 mm = %.1f arcmin; amber dash 3.2 mm = %.1f arcmin (eye resolves about 1)" % (d, 2.0 / (d * 1000) * 180 / pi * 60, 3.2 / (d * 1000) * 180 / pi * 60))
# daylight contrast (definition A4: lit 200 cd/m2 at 2.5 mA, 400 at 5 mA; unlit white 60 to 80 at 500 lux, scales with lux)
for lux in (300, 500, 1000, 5000):
    unlit = 70 * lux / 500.0
    print("   %4d lux: unlit band %.0f cd/m2; lit/unlit at hold %.1f, at show level %.1f; amber dash (125) over unlit %.1f" % (lux, unlit, (200 + unlit) / unlit, (400 + unlit) / unlit, (125 + unlit) / unlit))

print("2. BUTTON IN A DRAWER: how far a convex object dips into the dish (opening radius a = 11.85 at the top)")
a = 11.85
for name, R in (("10 mm ball", 5.0), ("back of a teaspoon bowl, R 15", 15.0), ("back of a tablespoon / ladle, R 30", 30.0), ("R 60 (large ladle)", 60.0)):
    dip = R if R <= a else R - sqrt(R * R - a * a)
    print("   %-36s dips %.2f mm (face 0.50, ring 0.35 under the top): %s" % (name, dip, "PRESSES" if dip > 0.5 else ("touches ring" if dip > 0.35 else "stays off")))
for a2 in (4.0, 6.0):
    print("   with an opening of radius %.1f a R 30 spoon dips %.2f" % (a2, 30 - sqrt(900 - a2 * a2)))
print("   a straight handle or a flat utensil of any width rests on the rim: dips 0")

print("3. BUTTON FEEL: tilt of the 12 mm face under an off-centre press (est.)")
kt = 4.2                                # N/mm, translational stiffness of the TPU ring (R4_head.md section 5)
ri, ro = 6.0, 11.5
for fac in (1.0, 2.0):
    krot = fac * kt * ri ** 2 / 2       # N mm / rad: ring acting at the face's edge, cos-distributed (factor 1 to 2 for the extra bending of the tilt mode)
    for e in (2.0, 4.0):
        F = 3.2                         # N at the click (definition 3.1 to 3.3)
        th = F * e / krot               # face pivots on the switch's plunger
        print("   k_rot %.0f N mm/rad, press %.0f mm off centre, 3.2 N: tilt %.1f deg, face edge (r 6) moves +-%.2f mm (face sits 0.50 under the top)" % (krot, e, degrees(th), th * 6.0))

print("4. LATCH: nail groove 8 wide x 1.3 deep x 1.5 high; tab travel 2.1 mm")
print("   the nail must reach 1.5 mm up and push 2.1 mm in: a nail free edge of about 1 to 2 mm (est.) gives %.1f to %.1f mm of push before the fingertip meets the cap's 1.0 skin" % (1.0 + 1.3 - 0.0, 2.0 + 1.3))

print("5. WATER: capillary rise in the 0.3 mm ring gap between the cap's bore and the base's floor rim (1.5 mm tall)")
for th in (70, 80, 90):
    h = 2 * 0.072 * cos(radians(th)) / (1000 * 9.81 * 0.0003) * 1000
    print("   contact angle %d deg: rise %.1f mm %s" % (th, h, "(gap is 1.5 tall: water passes)" if h > 1.5 else ""))

print("6. USB PLUG: plug face must reach y 38.5 (bore); opening 13.2 x 7.3 starts at y 40.0")
print("   a plug whose overmould is larger than the opening stops 1.5 mm short of seated (est. contact is lost beyond about 1 mm)")

print("7. WIRE PINCH: free space between the board's edge r 37.3 / base rim r 38.2 and the cap's pads r 37.7 / bore r 38.5")
print("   nothing holds the folded slack inside r 37.4 between z 38.5 and 50.9 (r3 lip r 37.1-38.2 deleted); wire dia about 1.2 to 1.6 (22-26 AWG with insulation, est.)")
print("   a loop that bulges past r 37.7 is caught by a pad's lower edge (0.3 clear to the floor rim) when the cap is lowered or turned 12 deg")
