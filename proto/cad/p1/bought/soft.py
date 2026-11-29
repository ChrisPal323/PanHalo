"""Soft and fill parts: silicone sheet rings and gaskets as cut, tubes and cord, sponge, aerogel, thermal pad, carbon,
pleat pack and mesh. All are drawn at the size they have IN PLACE (squeezed where the definition says so), so that the
interference check sees no overlap with the parts that squeeze them.

LOCAL FRAME: revolved about the z axis (r, z in the CAD frame directly) unless stated.

Sources: lid definition 2.2 (S1 to S7, G1, G2, G6 to G8), 2.3 (BP-05 to BP-46), 4; architecture r2 2.4 (BP-30, BP-42,
BP-56, BP-57), 3.2 (fresh-air seal), 3.5 (pilaster pads), 3.6 (head floor layers); R9 4 (sheet tolerances).
"""
import cadquery as cq
from cadquery import Vector as V

from . import dim

dim("BP-07 silicone sheet 2.0 (S1)", "thickness", 2.0, "+-0.3", "datasheet class", "lid 7.4")
dim("BP-08 silicone sheet 1.6 (S2, G1)", "thickness", 1.6, "+-0.28", "datasheet (Motion)", "R9 4.1")
dim("BP-45 silicone sheet 0.8 (G2, G6, G7, G8)", "thickness", 0.8, "+-0.18 McMaster; 0/+0.41 Zoro", "datasheet", "R9 4.1")
dim("BP-43 silicone tube 4 x 6 (S3)", "OD / ID", "6.0 / 4.0", "-", "datasheet", "lid 2.3")
dim("BP-44 silicone tube 2 x 3 (S4, S7)", "OD / ID", "3.0 / 2.0", "OD 3.0 +-0.15 (measure)", "UNCONFIRMED (no-name listing)", "R9 4.1")
dim("BP-46 silicone cord 2.0 red (S5)", "dia", 2.0, "+-0.1", "datasheet class", "lid 7.5")
dim("BP-42 silicone sponge 2.4 / 3.2 / 4.0", "sheets", "fresh-air seal, pilaster pads, plugs", "-", "datasheet class", "arch 2.4")
dim("BP-56 aerogel 1.0", "disc", "53 x 1.0", "-", "datasheet class", "arch 2.4")
dim("BP-30 thermal gap pad 0.5", "squeezed", 0.35, "16-44 %", "est.", "arch 3.4 [FIT-07]")
dim("BP-06 carbon honeycomb", "plug", "dia 66 x 19.5 (trimmed)", "dia +-0.5 (hole-saw kerf, est.)", "est.", "lid 2.3, 10")
dim("BP-05 pleat pack", "pack", "dia 138 x 10, 46 pleats at 3.0, media 0.45", "-", "est.", "lid 4.7; R5")
dim("BP-28 40-mesh 304 cloth", "two layers", "about 1.0 thick in all (wire 0.25)", "-", "est.", "lid 4.8")


def ring(r0, r1, z0, z1):
    """Flat ring r0..r1, z0..z1 (a silicone sheet ring as cut and squeezed)."""
    o = cq.Solid.makeCylinder(r1, z1 - z0, V(0, 0, z0), V(0, 0, 1))
    return o.cut(cq.Solid.makeCylinder(r0, z1 - z0 + 2, V(0, 0, z0 - 1), V(0, 0, 1))) if r0 > 0 else o


def torus_ring(r_centre, od, z_centre, squeeze=0.0, idd=None):
    """A tube or cord laid as a ring (revolved circle, or a squeezed ellipse-like rounded rectangle). squeeze in mm across z.
    Source: lid 2.2 (S3 edge tube, S5 cord, S7 spring ring)."""
    h = od - squeeze
    w = od + 0.5 * squeeze                      # it spreads sideways about half the squeeze (est.)
    if squeeze <= 0:
        prof = cq.Workplane("XZ").moveTo(r_centre, z_centre).circle(od / 2)
    else:
        prof = cq.Workplane("XZ").moveTo(r_centre, z_centre).rect(w, h)
    s = prof.revolve(360.0, (0, 0, 0), (0, 1, 0)).val()
    if idd and squeeze <= 0:
        s = s.cut(cq.Workplane("XZ").moveTo(r_centre, z_centre).circle(idd / 2).revolve(360.0, (0, 0, 0), (0, 1, 0)).val())
    return s


def pads(n, length, od, r, z0, angle0=0.0, squeeze=0.0):
    """n short pieces of tube lying tangentially on a ledge at z0 (bottom), squeezed by squeeze. Source: lid 2.2 S4, 4.6."""
    out = []
    h = od - squeeze
    for i in range(n):
        b = cq.Solid.makeBox(od, length, h, V(r - od / 2, -length / 2, z0))
        out.append(b.rotate(V(0, 0, 0), V(0, 0, 1), angle0 + 360.0 * i / n))
    return cq.Compound.makeCompound(out)


def carbon_plug(r=33.0, z0=-13.75, z1=5.75):
    """Carbon honeycomb plug, cored dia 66 and trimmed to 19.5. Source: lid 2.3 BP-06, 10 (top z 5.75)."""
    return cq.Solid.makeCylinder(r, z1 - z0, V(0, 0, z0), V(0, 0, 1))


def pleat_pack(r=69.0, z0=-31.0, z1=-21.0):
    """Pleat pack envelope (the folded media is not drawn pleat by pleat). Source: lid 4.7; lidN pack_r, pack_z."""
    return cq.Solid.makeCylinder(r, z1 - z0, V(0, 0, z0), V(0, 0, 1))
