"""Module B: seam arc, seam width and how evenly the arc is fed (no distributing plenum).

Run: python3 seam_study.py        (no CadQuery needed)

Model (estimates, a 1-D network, not CFD):
- The blower's outlet blows into the outlet lobe: the space between the blower's flat outlet side
  and the drum wall, between the two corners of that side (90 degrees of arc).
- The seam portions inside that lobe are fed directly; the portions beyond the two corners are fed
  through the corner gaps between the blower's corners and the drum wall.
- Loss coefficients (on the local velocity): seam K_s = 1.2 (CAD V4 "collector + seam" 8.87 Pa at
  13.43 cm2, Medium hot flow 5.10 L/s, 1-D model), corner gap K_g = 1.5 (sudden contraction, turn
  and re-expansion; est.).
- The blower's jet (dynamic pressure about 22 Pa at the outlet) is NOT in this model: it adds
  unevenness inside the lobe whatever the arc. The spreader arc M-FB03 (order 1, fitted if test A7
  shows a weak side) is the remedy.
"""
from math import cos, pi, radians, sqrt

RHO = 1.025            # kg/m3 at 72 C
Q = 5.10e-3            # m3/s, Medium hot flow at the fan
A_NET = 13.0e-4        # m2, ruling: 13 cm2 or more
R_FACE, R_IN = 61.5, 55.2          # mm: drum face, passage inner end (blower corner 54.03 + 1.0 + 0.17)
R_M = 0.5 * (R_FACE + R_IN)
W_STRUT = 1.5
K_S, K_G = 1.2, 1.5
BODY = 75.7 + 2 * 0.5              # blower body with its tolerance (UNCONFIRMED +-0.5)
R_CORNER = BODY / sqrt(2)          # body centred on the drum axis (located by its body)
R_WALL_IN = 60.0
GAP_H = 43.5 - 11.7                # deck top to the drum-top skin underside
A_GAP = (R_WALL_IN - R_CORNER) * GAP_H * 1e-6     # m2, one corner gap


def study(arc_deg, n_struts):
    arc_len = 2 * pi * R_M * arc_deg / 360.0
    w_n = A_NET * 1e6 / (arc_len - n_struts * W_STRUT)          # mm, normal width for 13.0 cm2 net
    face_h = w_n / cos(radians(30))
    L_pass = (R_FACE - R_IN) / cos(radians(30))
    side = max(0.0, (arc_deg - 90.0) / 2.0)                     # degrees beyond each corner
    A_side = A_NET * side / arc_deg                             # m2 per side
    if A_side > 0:
        r = A_side / A_GAP
        k_side = K_S + K_G * r * r
        ratio = sqrt(K_S / k_side)                              # v_side / v_centre
    else:
        ratio = 1.0
    # flow split and the seam loss at the centre
    A_c = A_NET - 2 * A_side
    v_c = Q / (A_c + 2 * A_side * ratio)
    dp = K_S * 0.5 * RHO * v_c ** 2
    return dict(arc=arc_deg, w_n=w_n, face_h=face_h, L=L_pass, LW=L_pass / w_n, side=side, ratio=ratio, v_c=v_c, dp=dp)


if __name__ == '__main__':
    print('blower corner radius with tolerance: %.2f mm; corner gap %.2f x %.1f mm = %.2f cm2 each' % (
        R_CORNER, R_WALL_IN - R_CORNER, GAP_H, A_GAP * 1e4))
    print('passage: inner end r %.1f, face r %.1f, length along the flow %.2f mm' % (R_IN, R_FACE, (R_FACE - R_IN) / cos(radians(30))))
    print('arc  struts  normal w  face h  L/w   beyond each corner  v_side/v_centre  v_centre  seam dp (Pa)')
    for arc, ns in ((90, 2), (120, 2), (135, 3), (150, 3), (180, 3)):
        s = study(arc, ns)
        print('%4d  %d     %5.2f    %5.2f   %4.2f   %5.1f deg           %4.2f            %4.2f m/s  %4.1f' % (
            arc, ns, s['w_n'], s['face_h'], s['LW'], s['side'], s['ratio'], s['v_c'], s['dp']))
