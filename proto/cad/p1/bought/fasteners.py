"""PanHalo P1, round r4 - the exact bought fasteners and threaded inserts, keyed by McMaster-Carr part number (brief 10.18:
"every fastener in the STEP is the exact part that is bought"; the founder: "model the exact bolt you use").

Data: proto/research/R13_fasteners_inserts.md (30 Nov 2026). No McMaster page could be opened from the build machine, so each
entry says how its numbers were confirmed (CONF_*). Before ordering, open https://www.mcmaster.com/<part number>/ and compare
the page's dimensions with DIMS below; McMaster offers a STEP file of every part.

What a solid shows: the true head form (socket cap, low socket cap, button, 90 degree flat), head diameter and height, the hex
socket at its key size and depth, the length, the thread as a plain cylinder at the nominal diameter with a chamfered end
(threads are not cut into the model: they would make the STEP ten times larger and show nothing).

Use
    from bought import fasteners as F
    s = F.solid("92125A128", x, y, z_face, up=True)     # same convention as fits.ScrewFamily.screw_solid:
                                                        #   z_face = the bearing face under the head; up=True: shank points +z
                                                        #   flat heads: z_face = the flat top of the head, cone inside the part
    s = F.local("91292A112")                            # axis +z, bearing face (flat heads: head top) at z 0, shank towards +z
    i = F.insert_solid("94459A130", x, y, z_top, up=False)   # insert with its open end flush at z_top, body going down (up=False)
    hole_d, hole_depth, boss_d = F.insert_hole("94459A130")  # the hole to model in nylon, and the smallest boss
    F.title("92125A128", 12)                            # '12 x M3 x 8 flat head screw, 18-8 stainless (McMaster-Carr 92125A128)'
    F.mass("92125A128")                                 # g each, from the solid
    F.csk_seat("92125A128", under_flush=0.1)            # countersink diameter at the face for a head 0.1 under flush

A part number that is not in CATALOG must not be used in the model: add it here first, with its source.
"""
from dataclasses import dataclass
from math import radians, tan

CONF_TABLE = "McMaster table row read in a search result (page not opened)"
CONF_RESELLER = "reseller listing of the McMaster number (page not opened)"
CONF_DRAWING = "copy of McMaster's drawing"
CONF_ISO = "part number from a reseller cross-reference; dimensions are the ISO values for the size (page not opened)"

RHO = {"18-8 stainless steel": 7.93, "black-oxide alloy steel": 7.85, "brass": 8.5}


@dataclass(frozen=True)
class Screw:
    pn: str
    kind: str          # 'shcs' ISO 4762 | 'low' DIN 7984 | 'button' ISO 7380 | 'flat' ISO 10642 (90 degrees) | 'dog' ISO 4028 set screw
    d: float           # nominal thread diameter
    pitch: float
    length: float      # under the head; flat heads and set screws: overall
    head_d: float
    head_h: float
    key: float         # hex key across flats
    socket_depth: float
    material: str
    pack: int
    confirmed: str
    price: str = ""    # USD per pack as seen, or ''

    @property
    def size(self):
        return "M%g x %g" % (self.d, self.length)

    @property
    def what(self):
        return {"shcs": "socket head cap screw", "low": "low-profile socket head screw", "button": "button head screw",
                "flat": "flat head screw", "dog": "dog-point set screw"}[self.kind]


@dataclass(frozen=True)
class Insert:
    pn: str
    d: float           # thread
    pitch: float
    length: float      # installed length
    od: float          # largest outside diameter (over the knurl)
    hole_d: float      # the hole McMaster states for it
    hole_depth: float  # smallest hole depth to model (length + 0.7, est.)
    boss_d: float      # smallest boss: 1.5 mm of nylon round the knurl (est.)
    material: str
    pack: int
    confirmed: str
    price: str = ""

    @property
    def size(self):
        return "M%g x %g" % (self.d, self.length)


def _s(pn, kind, d, L, head, key, depth, mat, pack, conf, price=""):
    return Screw(pn, kind, d, {2.0: 0.4, 3.0: 0.5}[d], L, head[0], head[1], key, depth, mat, pack, conf, price)


SS, BLK = "18-8 stainless steel", "black-oxide alloy steel"
H_SHCS3, H_LOW3, H_BTN3, H_FLAT3 = (5.5, 3.0), (5.5, 2.0), (5.7, 1.65), (6.0, 1.7)
H_SHCS2, H_FLAT2 = (3.8, 2.0), (4.0, 1.2)

CATALOG = {s.pn: s for s in [
    # ---- M3 socket head cap, ISO 4762 (head 5.5 x 3.0, key 2.5) [R13 2.1]
    _s("91292A111", "shcs", 3.0, 6.0, H_SHCS3, 2.5, 1.3, SS, 100, CONF_RESELLER),
    _s("91292A112", "shcs", 3.0, 8.0, H_SHCS3, 2.5, 1.3, SS, 100, "McMaster printout + reseller", "5.92 (old)"),
    _s("91292A113", "shcs", 3.0, 10.0, H_SHCS3, 2.5, 1.3, SS, 100, CONF_RESELLER),
    _s("91292A114", "shcs", 3.0, 12.0, H_SHCS3, 2.5, 1.3, SS, 100, "one listing only: UNCONFIRMED"),
    _s("91290A111", "shcs", 3.0, 6.0, H_SHCS3, 2.5, 1.3, BLK, 100, CONF_RESELLER),
    _s("91290A113", "shcs", 3.0, 8.0, H_SHCS3, 2.5, 1.3, BLK, 100, "McMaster product title + reseller"),
    _s("91290A115", "shcs", 3.0, 10.0, H_SHCS3, 2.5, 1.3, BLK, 100, "McMaster product page text in a search result"),
    # ---- M3 low-profile socket head, DIN 7984 (head 5.5 x 2.0, key 2.0) [R13 2.2]
    _s("92855A307", "low", 3.0, 6.0, H_LOW3, 2.0, 1.1, SS, 50, "McMaster product title + reseller"),
    _s("92855A309", "low", 3.0, 8.0, H_LOW3, 2.0, 1.1, SS, 50, "McMaster product title + reseller"),
    # ---- M3 flat head, ISO 10642, 90 degrees (head 6.0 x 1.7 per McMaster's table, key 2.0); length is overall [R13 2.3]
    _s("92125A126", "flat", 3.0, 6.0, H_FLAT3, 2.0, 1.1, SS, 100, CONF_TABLE),
    _s("92125A128", "flat", 3.0, 8.0, H_FLAT3, 2.0, 1.1, SS, 100, CONF_TABLE),
    _s("92125A130", "flat", 3.0, 10.0, H_FLAT3, 2.0, 1.1, SS, 100, CONF_RESELLER),
    _s("92125A132", "flat", 3.0, 12.0, H_FLAT3, 2.0, 1.1, SS, 100, "McMaster table + reseller", "3.10"),
    _s("91294A128", "flat", 3.0, 8.0, H_FLAT3, 2.0, 1.1, BLK, 100, CONF_RESELLER),
    _s("91294A130", "flat", 3.0, 10.0, H_FLAT3, 2.0, 1.1, BLK, 100, CONF_RESELLER),
    # ---- M3 button head, ISO 7380 (head 5.7 x 1.65, key 2.0) [R13 2.4]
    _s("92095A177", "button", 3.0, 5.0, H_BTN3, 2.0, 1.04, SS, 100, CONF_TABLE),
    _s("92095A179", "button", 3.0, 6.0, H_BTN3, 2.0, 1.04, SS, 100, "McMaster title + resellers"),
    _s("92095A181", "button", 3.0, 8.0, H_BTN3, 2.0, 1.04, SS, 100, CONF_RESELLER),
    _s("92095A182", "button", 3.0, 10.0, H_BTN3, 2.0, 1.04, SS, 100, CONF_TABLE),
    # ---- M2 [R13 2.5]
    _s("92125A052", "flat", 2.0, 6.0, H_FLAT2, 1.3, 0.7, SS, 100, CONF_ISO),
    _s("91292A831", "shcs", 2.0, 6.0, H_SHCS2, 1.5, 1.0, SS, 100, CONF_ISO),
    _s("91292A832", "shcs", 2.0, 8.0, H_SHCS2, 1.5, 1.0, SS, 100, "one cross-reference only: UNCONFIRMED"),
    _s("91292A833", "shcs", 2.0, 10.0, H_SHCS2, 1.5, 1.0, SS, 100, CONF_ISO),
]}

INSERTS = {i.pn: i for i in [
    # straight ("standard") brass heat-set inserts for plastic, for a straight hole [R13 1.1, 1.2; re-checked by the lead 30 Nov:
    # McMaster's table row reads M3 x 0.5, 4.3 mm installed length, 4 mm hole, pack of 50, 94459A130]
    Insert("94459A130", 3.0, 0.5, 4.3, 4.7, 4.0, 5.0, 7.0, "brass", 50, CONF_TABLE + "; OD 4.7 is an estimate for a 4.0 hole", "10.91"),
    Insert("94459A140", 3.0, 0.5, 5.7, 4.7, 4.0, 6.4, 7.0, "brass", 50, CONF_TABLE + "; OD est."),
    Insert("94459A120", 2.0, 0.4, 4.0, 3.7, 3.3, 4.7, 5.6, "brass", 50, "McMaster order summary + reseller (4 mm long, 3.3 hole); OD est.; pack size UNCONFIRMED"),
    # tapered brass heat-set inserts (the hole's top half is tapered): only where a boss of 8.5 or more is free
    Insert("94180A331", 3.0, 0.5, 3.8, 5.56, 5.05, 4.57, 8.5, "brass", 100, CONF_DRAWING + " (5.56 / 5.16 OD, 3.80 long, hole 0.199 in, smallest material 4.57)"),
    Insert("94180A307", 2.0, 0.4, 2.9, 3.6, 3.0, 3.6, 5.6, "brass", 100, "McMaster table + reseller (2.9 long); OD and hole are estimates: UNCONFIRMED", "39.19 (reseller)"),
]}

# dog-point set screw for the clamp nut's lock (lower lid): the McMaster number could not be read [R13 2.6]: kept as the
# ISO 4028 part of r3 (Accu SSD-M3-6-A2) until its McMaster number is confirmed
DOG_M3x6 = Screw("ISO4028-M3x6", "dog", 3.0, 0.5, 6.0, 3.0, 0.0, 1.5, 1.5, SS, 10, "ISO 4028 values; McMaster number UNCONFIRMED (R13 2.6)")

WASHERS = {   # pn: (id, od, t, material, pack, confirmed) [R13 2.7]
    "93475A210": (3.2, 7.0, 0.5, SS, 100, CONF_TABLE + "; thickness 0.4 to 0.6"),
    "98689A110": (2.2, 4.5, 0.3, SS, 100, "McMaster text in a search result; thickness est."),
}


def get(pn):
    if pn in CATALOG:
        return CATALOG[pn]
    if pn in INSERTS:
        return INSERTS[pn]
    if pn == DOG_M3x6.pn:
        return DOG_M3x6
    raise KeyError("fastener %s is not in bought/fasteners.py: add it with its source (proto/research/R13_fasteners_inserts.md) first" % pn)


def title(pn, qty=1):
    if pn in WASHERS:
        i, o, t, mat, _, _ = WASHERS[pn]
        return "%d x washer %g x %g x %g, %s (McMaster-Carr %s)" % (qty, i, o, t, mat, pn)
    f = get(pn)
    if isinstance(f, Insert):
        return "%d x %s heat-set insert for plastic, brass (McMaster-Carr %s)" % (qty, f.size, pn)
    src = "McMaster-Carr %s" % pn if not pn.startswith("ISO") else "ISO 4028, A2"
    return "%d x %s %s, %s (%s)" % (qty, f.size, f.what, f.material, src)


def material(pn):
    return WASHERS[pn][3] if pn in WASHERS else get(pn).material


def packs(pn, qty, spare=0.25):
    """Number of packs to buy for qty used in one lid plus spares."""
    import math
    pack = WASHERS[pn][4] if pn in WASHERS else get(pn).pack
    return max(1, math.ceil(qty * (1 + spare) / pack))


def head_band(pn):
    """Height of the cylindrical band at the top of a flat head (head height less the 90 degree cone): M3 0.2, M2 0.2."""
    f = get(pn)
    assert f.kind == "flat", pn
    return max(f.head_h - (f.head_d - f.d) / 2.0, 0.0)


def csk_seat(pn, under_flush=0.0):
    """Diameter at the face of a 90 degree countersink that lets this flat head sit under_flush below the face.
    The head's full diameter runs down its band, so the cone must be wide enough at the band's LOWER edge:
    head_d + 2 x (under_flush + band). [corrected 30 Nov after the rim's closing review: the band was left out]"""
    f = get(pn)
    assert f.kind == "flat", pn
    return f.head_d + 2.0 * (under_flush + head_band(pn)) * tan(radians(45.0))


def insert_hole(pn):
    i = INSERTS[pn]
    return i.hole_d, i.hole_depth, i.boss_d


# ------------------------------------------------------------------------------------------------ solids
def _hex(key, depth, z0):
    """Hex socket cutter of the key's across-flats size, from z0 downward by depth... returned spanning z0-depth .. z0+0.05."""
    import cadquery as cq
    return cq.Workplane("XY").workplane(offset=z0 - depth).polygon(6, key / 0.8660254).extrude(depth + 0.05).val()


def local(pn):
    """The fastener on the z axis. Screws: bearing face under the head at z 0, shank towards +z, head towards -z
    (flat heads: the head's flat top at z 0, cone and shank towards +z). Set screw: socket end at z 0, dog towards +z."""
    import cadquery as cq
    from cadquery import Vector as V
    f = get(pn)
    assert isinstance(f, Screw), pn
    r, c = f.d / 2.0, min(0.25, f.pitch * 0.6)
    Z = V(0, 0, 1)

    def shank(z0, L):                                   # plain cylinder with a chamfered end
        body = cq.Solid.makeCylinder(r, L - c, V(0, 0, z0), Z)
        tip = cq.Solid.makeCone(r, r - c, c, V(0, 0, z0 + L - c), Z)
        return body.fuse(tip)

    if f.kind == "flat":
        cone_h = (f.head_d - f.d) / 2.0
        band = max(f.head_h - cone_h, 0.0)
        out = cq.Solid.makeCone(f.head_d / 2.0, r, cone_h, V(0, 0, band), Z)
        if band > 1e-3:
            out = out.fuse(cq.Solid.makeCylinder(f.head_d / 2.0, band, V(0, 0, 0), Z))
        out = out.fuse(shank(band + cone_h - 1e-3, f.length - band - cone_h + 1e-3))
        sock = cq.Workplane("XY").polygon(6, f.key / 0.8660254).extrude(f.socket_depth).val().translate(V(0, 0, -0.02))
        return out.cut(sock).clean()
    if f.kind == "dog":
        dl, dd = 1.75, 2.0                              # ISO 4028 long dog, largest size (worst case for the notch)
        out = cq.Solid.makeCylinder(r, f.length - dl, V(0, 0, 0), Z).fuse(cq.Solid.makeCylinder(dd / 2.0, dl + 1e-3, V(0, 0, f.length - dl - 1e-3), Z))
        sock = cq.Workplane("XY").polygon(6, f.key / 0.8660254).extrude(f.socket_depth).val().translate(V(0, 0, -0.02))
        return out.cut(sock).clean()
    hd, hh = f.head_d, f.head_h
    if f.kind == "button":                              # ISO 7380: low dome; drawn as a spherical cap on a 0.3 rim
        rim = 0.3
        cap = hh - rim
        R = ((hd / 2.0) ** 2 + cap ** 2) / (2.0 * cap)
        sph = cq.Solid.makeSphere(R, V(0, 0, -rim - cap + R), Z, -90, 90, 360)
        keep = cq.Solid.makeCylinder(hd / 2.0, cap + 1e-3, V(0, 0, -hh), Z)
        head = sph.intersect(keep).fuse(cq.Solid.makeCylinder(hd / 2.0, rim + 1e-3, V(0, 0, -rim - 1e-3), Z))
    else:                                               # socket head cap and low head: cylinder with a 0.2 chamfer on top
        ch = 0.2
        head = cq.Solid.makeCylinder(hd / 2.0, hh - ch, V(0, 0, -hh + ch), Z).fuse(
            cq.Solid.makeCone(hd / 2.0 - ch, hd / 2.0, ch + 1e-3, V(0, 0, -hh), Z))
    out = head.fuse(shank(-1e-3, f.length + 1e-3))
    sock = _hex(f.key, f.socket_depth, -hh + f.socket_depth).translate(V(0, 0, -0.02))
    return out.cut(sock).clean()


def solid(pn, x=0.0, y=0.0, z_face=0.0, up=True):
    """Vertical fastener in place (the convention of fits.ScrewFamily.screw_solid)."""
    from cadquery import Vector as V
    s = local(pn)
    if not up:
        s = s.mirror("XY")
    return s.translate(V(x, y, z_face))


def insert_local(pn):
    """Heat-set insert on the z axis: its open (screw entry) end at z 0, body towards +z. Two shallow grooves stand for the
    knurl bands; the bore is drawn at the thread's minor diameter."""
    import cadquery as cq
    from cadquery import Vector as V
    i = INSERTS[pn]
    Z = V(0, 0, 1)
    body = cq.Solid.makeCylinder(i.od / 2.0, i.length, V(0, 0, 0), Z)
    g = min(0.5, i.length / 8.0)
    for zc in (i.length * 0.36, i.length * 0.68):
        ring = cq.Solid.makeCylinder(i.od / 2.0 + 0.1, g, V(0, 0, zc - g / 2.0), Z).cut(cq.Solid.makeCylinder(i.od / 2.0 - 0.25, g + 0.2, V(0, 0, zc - g / 2.0 - 0.1), Z))
        body = body.cut(ring)
    body = body.cut(cq.Solid.makeCylinder((i.d - 1.0825 * i.pitch) / 2.0, i.length + 0.2, V(0, 0, -0.1), Z))
    return body.clean()


def insert_solid(pn, x=0.0, y=0.0, z_open=0.0, up=True):
    """Insert in place: its open end at z_open; up=True: the body goes up from there (screw enters from below)."""
    from cadquery import Vector as V
    s = insert_local(pn)
    if not up:
        s = s.mirror("XY")
    return s.translate(V(x, y, z_open))


def insert_hole_cutter(pn, x=0.0, y=0.0, z_open=0.0, up=True, extra_depth=0.0):
    """The straight hole for an insert, from the face at z_open (depth = the catalogue's hole depth + extra_depth)."""
    import cadquery as cq
    from cadquery import Vector as V
    d, depth, _ = insert_hole(pn)
    depth += extra_depth
    return cq.Solid.makeCylinder(d / 2.0, depth, V(x, y, z_open if up else z_open - depth), V(0, 0, 1))


def washer_solid(pn, x=0.0, y=0.0, z0=0.0):
    import cadquery as cq
    from cadquery import Vector as V
    i, o, t, _, _, _ = WASHERS[pn]
    return cq.Solid.makeCylinder(o / 2.0, t, V(x, y, z0), V(0, 0, 1)).cut(cq.Solid.makeCylinder(i / 2.0, t + 0.2, V(x, y, z0 - 0.1), V(0, 0, 1)))


def mass(pn):
    """g each, from the solid."""
    if pn in WASHERS:
        return washer_solid(pn).Volume() / 1000.0 * RHO[WASHERS[pn][3]]
    if pn in INSERTS:
        return insert_local(pn).Volume() / 1000.0 * RHO["brass"]
    return local(pn).Volume() / 1000.0 * RHO[get(pn).material]


if __name__ == "__main__":
    for pn in list(CATALOG) + [DOG_M3x6.pn]:
        s = local(pn)
        bb = s.BoundingBox()
        print("%-13s %-58s valid %s  z %.2f..%.2f  dia %.2f  %.3f g  [%s]" % (pn, title(pn)[4:62], s.isValid(), bb.zmin, bb.zmax, bb.xmax - bb.xmin, mass(pn), get(pn).confirmed[:40]))
    for pn in INSERTS:
        s = insert_local(pn)
        print("%-13s %-58s valid %s  hole %.2f x %.2f, boss %.1f  %.3f g" % (pn, title(pn)[4:62], s.isValid(), *insert_hole(pn), mass(pn)))
    for pn in WASHERS:
        print("%-13s %-58s valid %s  %.3f g" % (pn, title(pn)[4:62], washer_solid(pn).isValid(), mass(pn)))
