"""Fan board M-E02: shared geometry (board frame, mm; +y = back of the lid; angles CCW from +x seen from above).
Every number here is cited in DESIGN.md section 2. Used by layout_study.py, make_board.py and check_layout.py."""
import math
from shapely.geometry import Point, Polygon, box
from shapely import affinity

R_BOARD = 25.0
R_BORE = 26.0                      # neck bore dia 52 [arch 3.5]
SLOT = box(8.0, -2.4, 17.0, 2.8)   # motor + thermostat leads [arch 5.3]
HOLES = {a: (21.0 * math.cos(math.radians(a)), 21.0 * math.sin(math.radians(a))) for a in (15, 135, 255)}
HOLE_D = 3.4
HEAD_R = 3.5                       # M3 button head + washer dia 7 [arch 5.3]
PILASTERS = [(26.0, 42.0), (155.0, 171.0), (201.4, 217.4), (340.5, 356.5)]   # [arch 3.5], r 24.2-26.0 under the rim
TSTAT_SECTOR = (44.0, 106.0)       # thermostat can on the hat flange, under the board [arch 5.3]
KIDNEY_Y_IN = 21.25                # head-floor kidney slots: inner edge |y| 21.25 for |x|<6, 21.75 beyond, |x| <= 14 [CAD B6]
TOP_MAX = 4.5                      # parts on top [arch 5.3]
BOT_MAX = 3.4                      # parts under, only r 15.5..24.3 [arch 5.3]

WAGO_DEPTH, WAGO_PITCH = 13.1, 4.0
PB_PITCH = 1.25
PLUG = dict(extra_w=3.75, h=3.6, L=7.6, insert=3.2)   # CAD bought/connectors.py estimate (UNCONFIRMED)
WIRE28 = dict(od=0.8, R=2.0)


def rot(g, ang, origin=(0, 0)):
    return affinity.rotate(g, ang, origin=origin)


def wago(poles, cx, cy, ang):
    """WAGO 2060-45x in its local frame: depth along +x, wire entry at +x (x = +6.55), poles along y.
    Returns (body, pads, entry_point). ang rotates local -> board about the centre."""
    w = poles * 4.0 - 0.1
    body = box(-6.55, -w / 2, 6.55, w / 2)
    pads = []
    for i in range(poles):
        y = (i - (poles - 1) / 2) * 4.0
        pads.append(box(1.0, y - 1.0, 7.0, y + 1.0))
        pads.append(box(-7.0, y - 1.0, -3.5, y + 1.0))
    tr = lambda g: affinity.translate(rot(g, ang, (0, 0)), cx, cy)
    return tr(body), [tr(p) for p in pads]


def picoblade(n, cx, cy, ang):
    """Molex 53261-0n71 (KiCad footprint frame: mouth at local +y = +2.6, signal pads at y -2.4).
    Returns body (incl. nails), pads, plug (mated, in front of the mouth), mouth centre and unit mating dir (pointing out of the mouth)."""
    mp = 3.175 + (n - 2) * 0.625
    half = max(mp + 1.05, (n - 1) * 0.625 + 0.4)
    body = box(-mp - 0.66, -1.6, mp + 0.66, 2.6) if True else None
    pads = [box((i - (n - 1) / 2) * 1.25 - 0.4, -3.2, (i - (n - 1) / 2) * 1.25 + 0.4, -1.6) for i in range(n)]
    pads += [box(-mp - 1.05, -1.0, -mp + 1.05, 2.0), box(mp - 1.05, -1.0, mp + 1.05, 2.0)]
    pw = (n - 1) * 1.25 + PLUG["extra_w"]
    out = PLUG["L"] - PLUG["insert"]
    plug = box(-pw / 2, 2.6, pw / 2, 2.6 + out)
    tr = lambda g: affinity.translate(rot(g, ang, (0, 0)), cx, cy)
    a = math.radians(ang)
    d = (-math.sin(a), math.cos(a))          # local +y rotated
    mouth = (cx + 2.6 * d[0], cy + 2.6 * d[1])
    return dict(body=tr(body), pads=[tr(p) for p in pads], plug=tr(plug), mouth=mouth, dir=d, pw=pw, out=out)


def wire_bend_zone(pb, extra=None):
    """Zone behind the plug where its wires turn 90 deg (up or down): plug width x (R + od) beyond the plug's rear."""
    R = WIRE28["R"] + WIRE28["od"] / 2 if extra is None else extra
    mx, my = pb["mouth"]; dx, dy = pb["dir"]; out = pb["out"]; pw = pb["pw"]
    c0 = (mx + dx * out, my + dy * out)
    nx, ny = -dy, dx
    pts = [(c0[0] + nx * pw / 2, c0[1] + ny * pw / 2), (c0[0] - nx * pw / 2, c0[1] - ny * pw / 2),
           (c0[0] - nx * pw / 2 + dx * R, c0[1] - ny * pw / 2 + dy * R), (c0[0] + nx * pw / 2 + dx * R, c0[1] + ny * pw / 2 + dy * R)]
    return Polygon(pts)


def riser_zone(pb):
    """Strip where the wires run vertically after the 90 deg bend (R - od/2 .. R + od/2 behind the plug's rear)."""
    R, od = WIRE28["R"], WIRE28["od"]
    mx, my = pb["mouth"]; dx, dy = pb["dir"]; out = pb["out"]; pw = pb["pw"]
    nx, ny = -dy, dx
    a, b = out + R - od / 2, out + R + od / 2
    pts = [(mx + dx * t + nx * s, my + dy * t + ny * s) for t, s in ((a, pw / 2), (a, -pw / 2), (b, -pw / 2), (b, pw / 2))]
    return Polygon(pts)


def disc(r):
    return Point(0, 0).buffer(r, 256)


def kidney_front():
    """Front kidney slot of the head floor (plan): |x| <= 14, y from the inner edge to the bore."""
    inner = box(-6, -R_BORE, 6, -KIDNEY_Y_IN).union(box(-14, -R_BORE, 14, -21.75))
    return inner.intersection(disc(R_BORE))


def angle_of(x, y):
    return math.degrees(math.atan2(y, x)) % 360
