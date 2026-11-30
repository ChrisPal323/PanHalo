"""Hand numbers for the review 'joint, the founder's eye and the user's hands' (plain python, no CAD).
Run: python3 jh_numbers.py  -> jh_numbers.out beside this file. Every input is the definition's number (R4_joint.md,
joint/r4_joint_params.py) unless marked (est.)."""
import os, sys
from math import *
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "joint"))
from r4_joint_params import R4
L = []
def out(s=""): L.append(s); print(s)

# 1. Ball tip against the hub's flange top between the blocks (free turn), flush and "rigid" settings
track_z = 3.70; boss_z = R4["boss"][2]; rb = R4["track_r"]; Rb = R4["plunger"]["ball_d"] / 2; so = R4["plunger"]["travel"]
p0, p1 = (47.0, 3.70), (51.0, 1.23)                       # r3 flange top line kept by r4 (definition 2.1)
d = (p1[0] - p0[0], p1[1] - p0[1]); n = hypot(*d); t = (d[0] / n, d[1] / n); nn = (-t[1], t[0])   # nn points up/out of the metal
if nn[1] < 0: nn = (-nn[0], -nn[1])
out("1. Ball against the flange top between the blocks (slope %.1f deg), ball dia %.2f, stand-out %.2f" % (degrees(atan2(-d[1], d[0])), 2 * Rb, so))
for name, body_end in (("flush (definition)", boss_z), ("likely low print -0.20", boss_z - 0.20), ("worst low print -0.53", boss_z - 0.53),
                       ("'rigid': body 0.10 over the track", track_z + 0.10)):
    tip = body_end - so; cz = tip + Rb
    dist = (rb - p0[0]) * nn[0] + (cz - p0[1]) * nn[1]
    # flat hub top inside r 47 (z 3.70): the ball's lowest point over r <= 47 is the sphere at r 47
    out("   %-36s ball tip z %.2f; ramp edge z %.2f -> tip %.2f over it; clearance to the flange slope %+.2f mm%s" % (
        name, tip, track_z - R4["ramp_drop"], tip - (track_z - R4["ramp_drop"]), dist - Rb, "  <- ball rubs" if dist < Rb else ""))
out("   (the definition's own check J10 asks the free tip 0.4 or more over the ramp's edge)")

# 2. Riding heights when the upper lid is put down at a random angle and turned clockwise
ang = R4["lug_angles"]; wd = R4["lug_w_deg"]; slack = R4["open_slack"]
def zones():
    z = []
    for a, w in zip(ang, wd):
        h = w / 2
        z.append(("open", a - 30 - h - slack, a - 30 + h + slack)); z.append(("foot", a - 30 + h + slack, a + h)); z.append(("web", a + h, a + h + 5))
    return z
Z = zones()
def feat(theta):
    theta %= 360
    for k, a0, a1 in Z:
        for s in (0, 360, -360):
            if a0 + s <= theta < a1 + s: return k
    return "rail"
H = {"open": -0.4, "foot": 6.0, "web": 6.0, "rail": 2.6}   # drum height over its locked height when that feature rests on a lug top (definition 1.3)
out("\n2. Upper lid set down at angle phi (deg counter-clockwise of locked) and turned clockwise: support under each lug")
prev = None; events = []
for i in range(3600, -1, -5):
    phi = i / 10.0
    hs = []
    for a, w in zip(ang, wd):
        # lug spans a-w/2..a+w/2 on the hub; in the drum's frame it sits at angle - phi
        ks = [feat(x - phi) for x in [a - w / 2 + j * w / 20 for j in range(21)]]
        hs.append(max(H[k] for k in ks))
    sig = tuple(hs)
    if sig != prev: events.append((phi, sig)); prev = sig
for phi, sig in events:
    tilt = max(sig) - min(sig)
    out("   phi %6.1f  heights at the lugs 90/205/330: %5.1f %5.1f %5.1f   %s" % (phi, sig[0], sig[1], sig[2], "level" if tilt < 0.01 else "tilted %.1f mm across" % tilt))
out("   number of changes of support while turning one full turn: %d" % len(events))

# 3. Hands: twist, grip, reaction
out("\n3. Twist by hand")
for T in (0.74, 1.0, 1.04, 1.26, 1.3):
    for D, what in ((80.0, "head cup dia 80 (R4_head)"),):
        Ft = T / (D / 2000)
        out("   %.2f N m on the %s: %.0f N round the cup; with greasy fingers (mu 0.3, est.) %.0f N of squeeze; on the rim (r 150) %.1f N to hold" % (T, what, Ft, Ft / 0.3, T / 0.150))
out("   lid on a pan turns on the pan's rim at about 1.1 N m (definition 4.2): above that the rim must be held")

# 4. Carrying by the head at an angle; knocking the head
W = 1.40 * 9.81
for tilt, zc in ((30, 48.0), (45, 48.0), (90, 48.0)):   # CG of the lower lid (glass dome, rim) about 48 mm under the joint (est.)
    M = W * zc / 1000 * sin(radians(tilt))
    out("\n4. Lower lid hanging from the joint, lid tipped %d deg, centre of mass %.0f mm under the joint (est.): moment %.2f N m" % (tilt, zc, M)) if tilt == 30 else out("   tipped %d deg: %.2f N m" % (tilt, M))
for v, s in ((0.3, 1.0), (0.5, 1.0), (0.5, 0.5)):
    F = 1.40 * v * v / (2 * s / 1000)
    out("   head knocks a shelf edge carried at %.1f m/s, stopped in %.1f mm (est.): %.0f N at the head, %.1f N m about the joint (lever 45 mm)" % (v, s, F, F * 0.045))
open(os.path.join(HERE, "jh_numbers.out"), "w").write("\n".join(L) + "\n")
