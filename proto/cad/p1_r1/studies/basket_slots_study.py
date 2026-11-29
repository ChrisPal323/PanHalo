"""Basket cone: how much open area 1.5 mm radial slots can give in the CAD V4 cone band.

Run: python3 basket_slots_study.py        (no CadQuery needed)

Geometry (CAD frame, mm): CAD V4 cone outer (food-side) line from A (r 41.0, z -43.0) to
B (r 50.0, z -36.0), 38 deg from horizontal; V4 sheet 0.35. P1: machined 6061, wall t.
Rules kept from V4 (checks.txt): lowest opening edge >= 1.0 above the dish floor (inner surface,
vertical); highest opening edge >= 0.9 below the cone/flange corner (along the cone, inner surface).
Food room: dish underside stays at z -43.0 (30.0 mm above the seat plane).

Open area: each slot is cut by a 1.5 mm end mill with its axis vertical ("milled from above").
  face area   = slot area on the cone's inner surface
  normal area = what a flow crossing the wall along its normal sees: face area less a band of
                t*sin38/cos38 along the slant (the two faces' cut-outs are offset by the wall)
  plan area   = the slot's horizontal section (what a vertical flow sees)
The comparison with V4's 12.67 cm2 (thin sheet, holes normal to the sheet) uses the normal area.
Every number is a calculation on the drawing, not a measurement.
"""
from math import atan2, cos, degrees, pi, radians, sin, sqrt, tan

A0, B0 = (41.0, -43.0), (50.0, -36.0)          # V4 outer line of the cone
ANG = atan2(B0[1] - A0[1], B0[0] - A0[0])       # 37.87 deg
D_SLOT = 1.5


def band(t, dish_under=-43.0, keep='outer', clear_dish=1.0, clear_bend=0.9):
    """Return (s_lo, s_hi, r_lo, r_hi, L_band) along the INNER surface of the cone.
    keep='outer': food-side surface of the cone stays as V4 (wall grows inward / upward).
    The flange top (inside) is kept as V4 (V4 underside -36.0 at r 50 + 0.35); the flange grows downward.
    The dish keeps its underside at dish_under and grows upward."""
    d = (cos(ANG), sin(ANG))
    n_in = (-sin(ANG), cos(ANG))
    if keep == 'outer':
        Ai = (A0[0] + t * n_in[0], A0[1] + t * n_in[1])       # inner line passes through Ai, direction d
    else:  # keep the V4 inner surface
        Ai = (A0[0] + 0.35 * n_in[0], A0[1] + 0.35 * n_in[1])
    z_floor = dish_under + t                                   # dish inner floor
    z_flange_top = B0[1] + 0.35                                # V4 flange top at the corner (kept)
    # inner line: P(s) = Ai + s d
    s_floor = (z_floor - Ai[1]) / d[1]                         # where the inner line meets the dish floor
    s_corner = (z_flange_top - Ai[1]) / d[1]                   # where it meets the flange top (the "bend")
    s_lo = (z_floor + clear_dish - Ai[1]) / d[1]
    s_hi = s_corner - clear_bend
    r = lambda s: Ai[0] + s * d[0]                             # noqa: E731
    return dict(s_floor=s_floor, s_corner=s_corner, s_lo=s_lo, s_hi=s_hi, r_lo=r(s_lo), r_hi=r(s_hi),
                L=s_hi - s_lo, slant=s_corner - s_floor)


def slots(t, web_min, b, width_out=None):
    """Radial slots across the whole band; N limited by the web at the inner end.
    width_out: slot width at the outer end (None = constant 1.5)."""
    r_in = b['r_lo'] + D_SLOT / 2 * cos(ANG)                   # slot centre radius at its inner end (rounded end)
    N = int(2 * pi * b['r_lo'] / (D_SLOT + web_min))
    L = b['L']                                                 # slot length on the inner surface, ends included
    w_mean = D_SLOT if width_out is None else 0.5 * (D_SLOT + width_out)
    face = N * (w_mean * L - (D_SLOT ** 2) * (1 - pi / 4))
    loss = N * w_mean * t * tan(ANG)                           # offset of the two faces along the slant
    plan = face * cos(ANG)
    return dict(N=N, face=face, normal=face - loss, plan=plan,
                web_in=2 * pi * b['r_lo'] / N - D_SLOT, web_out=2 * pi * b['r_hi'] / N - (width_out or D_SLOT))


if __name__ == '__main__':
    print('cone angle %.2f deg' % degrees(ANG))
    print('\nBand on the inner surface (keep the V4 food-side surface of the cone; dish underside -43.0)')
    for t in (0.35, 0.8, 1.0, 1.2):
        b = band(t)
        print('  t %.2f: floor z %.2f, band s %.2f..%.2f = %.2f mm along the cone (r %.2f..%.2f)' % (
            t, -43.0 + t, b['s_lo'], b['s_hi'], b['L'], b['r_lo'], b['r_hi']))
    print('\nRadial slots 1.5 wide, cut vertically (normal area = V4-comparable)')
    print('  t    dish   webs  N    face   normal  plan   web in/out')
    for t in (1.0, 1.2):
        for du, tag in ((-43.0, 'V4 '), (-43.0 - (t - 0.35), 'low')):
            b = band(t, dish_under=du)
            for wm in (1.0, 0.8):
                s = slots(t, wm, b)
                print('  %.1f  %s  %.1f  %3d  %5.2f  %5.2f   %5.2f  %.2f/%.2f' % (
                    t, tag, wm, s['N'], s['face'] / 100, s['normal'] / 100, s['plan'] / 100, s['web_in'], s['web_out']))
    print('\nTapered slots (1.5 at the inner end, constant web along the slot), t 1.0, dish underside -43.0')
    b = band(1.0)
    for wm in (1.0, 0.8):
        N = int(2 * pi * b['r_lo'] / (D_SLOT + wm))
        wo = 2 * pi * b['r_hi'] / N - wm
        s = slots(1.0, wm, b, width_out=wo)
        print('  web %.1f: N %d, outer width %.2f, normal area %.2f cm2' % (wm, N, wo, s['normal'] / 100))
