"""PanHalo P1 - fit allowances and design rules by JLC process, and the M3 fastener library.

Sources: proto/research/R1_jlc_processes.md section 6 (rules by process), architecture 2.2 (fit classes),
R2 5.6 (the one screw family), bought_parts.csv BP-16 to BP-19 and BP-29. "(est.)" = chosen here.

Use:
    from fits import PROCESS, FIT, clearance, M3
    gap = FIT["M"].per_side                     # 0.6 mm per side, moving fit in MJF
    hole = M3.clear_hole("MJF")                 # 3.5 mm
    cutter = M3.nut_pocket(depth_extra=0.3)     # CadQuery solid to cut a captive-nut pocket
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Process:
    key: str
    name: str
    min_wall: float          # mm
    min_hole: float          # mm (smallest hole the process holds open)
    hole_tol: float          # +- mm on a hole
    tol: str                 # general tolerance statement
    static_gap: float        # per side, mating parts that do not move
    moving_gap: float        # per side, mating parts that move
    min_gap: float           # smallest gap between two features of one part
    sharpest_edge: float     # smallest outside edge radius it makes
    envelope: tuple          # max part size (x, y, z) mm
    escape_hole: float       # powder / resin escape hole, mm (0 = none needed)
    notes: str
    source: str


PROCESS = {
    "MJF": Process("MJF", "JLC3DP MJF PA12 (black PA12S-HP, or PA12-HP dyed)", 1.0, 1.0, 0.3,
                   "+-0.3 up to 100 mm, +-0.3 % above; flat faces over 100 mm may bow 0.3-0.8",
                   0.3, 0.6, 0.5, 0.4, (370.0, 276.0, 360.0), 4.0,
                   "housing walls 1.5-2.0 preferred; no threads under M8; M3 clearance 3.5; captive nut pocket 5.8 AF x nut + 0.3; "
                   "snap strain <= 3 %; no closed cavities; metal spacers under screws in parts above about 90 C",
                   "R1 6.1 [web R1; K12; est.]"),
    "SLA_TEMP": Process("SLA_TEMP", "JLC3DP SLA JLC Temp Resin", 0.8, 1.0, 0.2, "about +-0.2", 0.2, 0.5, 0.4, 0.2,
                        (0.0, 0.0, 0.0), 2.5, "HDT 101 C at 0.45 MPa: below 90 C unloaded; brittle: no snaps, no loaded threads",
                        "R1 6.2"),
    "CNC_PLASTIC": Process("CNC_PLASTIC", "JLCCNC machining, plastic (PC, PMMA, POM)", 1.5, 1.0, 0.1,
                           "ISO 2768-m; callouts +-0.05 routine, +-0.02 best", 0.1, 0.2, 1.0, 0.0, (950.0, 560.0, 120.0), 0.0,
                           "inside corners R >= 0.5 (1.0 preferred); pockets <= 4-6 x their width deep; thermal growth: POM 0.55, PC/PMMA 0.35 mm per 100 mm per 50 K",
                           "R1 6.3 [web R1; memory]"),
    "CNC_METAL": Process("CNC_METAL", "JLCCNC machining, aluminium 6061-T6 / stainless", 0.8, 1.0, 0.05,
                         "ISO 2768-m; callouts +-0.05 routine, +-0.02 best", 0.1, 0.2, 1.0, 0.0, (950.0, 560.0, 120.0), 0.0,
                         "inside corners R >= the cutter radius; tapped holes M2.5-M6 on the drawing; aluminium grows 0.12 mm per 100 mm per 50 K",
                         "R1 6.3"),
    "SHEET": Process("SHEET", "JLCCNC laser-cut sheet, 5052 or 304, 0.5-6.0 mm", 0.5, 1.0, 0.15,
                     "laser profile +-0.1 to 0.2 (memory)", 0.2, 0.3, 1.0, 0.0, (800.0, 800.0, 6.0), 0.0,
                     "holes >= 1 mm and >= half the sheet; use >= the sheet; M3 hole 3.4; flat parts only unless JLC confirms forming",
                     "R1 6.4"),
    "SLM": Process("SLM", "JLC3DP SLM 316L", 1.5, 1.0, 0.3, "best +-0.2; holes +-0.3; internal empty features -0.5", 0.2, 0.4, 0.5, 0.3,
                   (0.0, 0.0, 0.0), 2.5, "overhangs under 45 deg need supports: put them on non-food faces", "R1 6.5"),
    "PCB": Process("PCB", "JLCPCB FR-4 1.6 mm", 0.0, 0.3, 0.1, "board 1.6 +-10 %, outline +-0.2 (recalled)", 0.2, 0.3, 0.0, 0.0,
                   (0.0, 0.0, 0.0), 0.0, "the STEP board body is the 1.51 mm dielectric only (TOOLING 11.6): fit to 1.76", "TOOLING.md 11"),
    "BOUGHT": Process("BOUGHT", "bought part", 0.0, 0.0, 0.0, "per datasheet", 0.0, 0.0, 0.0, 0.0, (0.0, 0.0, 0.0), 0.0, "", "R2"),
    "CUT": Process("CUT", "cut by hand from bought sheet with a JLC template", 0.0, 3.5, 0.5, "+-0.5 (knife and punch)", 0.0, 0.0, 0.0, 0.0,
                   (0.0, 0.0, 0.0), 0.0, "silicone: holes with a leather punch", "arch 6.3"),
}


@dataclass(frozen=True)
class Fit:
    cls: str
    meaning: str
    per_side: float
    source: str


FIT = {   # architecture section 2.2 (classes) with R1 section 6 values
    "S": Fit("S", "static fit, MJF to MJF or MJF to a bought part", 0.3, "R1 6.1: 0.2-0.4"),
    "M": Fit("M", "moving fit in MJF (bayonets, button, slides)", 0.6, "R1 6.1"),
    "T": Fit("T", "printed coarse thread MJF to MJF: pitch 3.0, depth 1.2, rounded crest", 0.35, "R1 6.1"),
    "L": Fit("L", "located fit on a machined part", 0.15, "R1 6.3: 0.1-0.2, toleranced on the drawing"),
    "C": Fit("C", "critical machined dimension (+-0.05 on the drawing)", 0.05, "R1 6.3"),
    "P": Fit("P", "press fit into MJF with three crush ribs", -0.3, "est."),
    "G": Fit("G", "gasket squeeze set by a hard stop: 20-30 % of the silicone", 0.0, "est."),
    "K": Fit("K", "clearance round a bought part whose drawing is not confirmed, taken up by pads", 1.5, "R2 1.5"),
    "B": Fit("B", "board in a printed housing: outline to wall", 0.5, "est.: board +-0.2 plus MJF +-0.3"),
}

# thermal expansion (per K) for fits that must work from 20 to 100 C [R1 6.3, memory]
ALPHA = {"POM": 110e-6, "PC": 68e-6, "PMMA": 70e-6, "PA12": 100e-6, "AL": 23e-6, "SS316": 16e-6, "FR4": 15e-6}


def growth(material_a, material_b, radius, dT):
    """Radial growth of a over b at a radius over dT (mm). Positive = a grows more."""
    return (ALPHA[material_a] - ALPHA[material_b]) * dT * radius


def clearance(process, moving=False):
    p = PROCESS[process]
    return p.moving_gap if moving else p.static_gap


# =========================================================================================== M3 fastener family
@dataclass(frozen=True)
class M3Family:
    """One screw family for the whole lid: M3 A2 stainless (R2 5.6, BP-16 to BP-19, BP-29). Standard values."""
    d: float = 3.0
    pitch: float = 0.5
    shcs_head: tuple = (5.5, 3.0)          # ISO 4762 head dia, height; 2.5 mm key
    csk_head: tuple = (6.7, 1.9)           # ISO 10642 head dia, height (90 deg); 2.0 mm key
    nut: tuple = (5.5, 2.4)                # ISO 4032 across flats, height
    nylock: tuple = (5.5, 4.0)             # ISO 10511 across flats, height
    washer: tuple = (7.0, 3.2, 0.5)        # ISO 7089 OD, ID, thickness
    spacer: tuple = (6.0, 3.2)             # BP-29 round spacer OD, ID (lengths 5.0, 1.5)
    lengths: tuple = (4, 5, 6, 8, 10, 12, 16, 20)   # stocked (5 and 4 added for the plate and boards)
    tap_drill: float = 2.5
    thread_forming_pilot: float = 2.6      # R1 6.1: 2.5-2.7 in MJF
    key_clear_d: float = 6.0               # straight path a 2.5 mm ball-end key needs round the screw axis (est.)

    def clear_hole(self, process):
        """Clearance hole dia for an M3 shank by process (R1 6.1 / 6.4; machined: 3.4 H12-ish)."""
        return {"MJF": 3.5, "SLA_TEMP": 3.4, "SHEET": 3.4, "CNC_METAL": 3.4, "CNC_PLASTIC": 3.4, "PCB": 3.2, "CUT": 3.5}[process]

    def nut_pocket_af(self, process="MJF"):
        return self.nut[0] + (0.3 if process == "MJF" else 0.15)        # R1 6.1: AF + 0.3

    def nut_pocket_depth(self, nylock=False, process="MJF"):
        return (self.nylock[1] if nylock else self.nut[1]) + (0.3 if process == "MJF" else 0.15)

    def counterbore(self, process="MJF"):
        """Counterbore for an SHCS head: dia, extra depth."""
        return (self.shcs_head[0] + 2 * (0.5 if process == "MJF" else 0.25), 0.3)

    def min_boss_od(self, process="MJF"):
        """Boss round a captive nut or a thread-forming screw: >= 2.5 x the screw (R1 6.1) and the nut pocket + 2 walls."""
        return max(2.5 * self.d, self.nut_pocket_af(process) * 1.155 + 2 * PROCESS[process].min_wall * 1.5)

    # ---- CadQuery cutters (imported lazily so this file can be read without CadQuery)
    def hole_cutter(self, process, length, x=0.0, y=0.0, z0=0.0):
        import cadquery as cq
        return cq.Solid.makeCylinder(self.clear_hole(process) / 2, length, cq.Vector(x, y, z0), cq.Vector(0, 0, 1))

    def nut_pocket_cutter(self, x, y, z0, nylock=False, process="MJF", angle=0.0):
        """Hexagonal pocket (flats + clearance) from z0 upward, axis vertical."""
        import cadquery as cq
        af = self.nut_pocket_af(process)
        h = self.nut_pocket_depth(nylock, process)
        s = cq.Workplane("XY").workplane(offset=z0).center(x, y).polygon(6, af / cos30()).extrude(h).val()
        return s.rotate(cq.Vector(x, y, 0), cq.Vector(x, y, 1), angle) if angle else s

    def shcs(self, length, x=0.0, y=0.0, z_head_bottom=0.0, down=True):
        """Socket head cap screw solid (head + plain shank at the nominal dia), axis vertical.
        down=True: the head sits on z_head_bottom and the shank points down; else the head is under z_head_bottom... see code."""
        import cadquery as cq
        hd, hh = self.shcs_head
        if down:
            head = cq.Solid.makeCylinder(hd / 2, hh, cq.Vector(x, y, z_head_bottom), cq.Vector(0, 0, 1))
            shank = cq.Solid.makeCylinder(self.d / 2, length, cq.Vector(x, y, z_head_bottom - length), cq.Vector(0, 0, 1))
        else:   # head below, shank pointing up; z_head_bottom = underside of the head's bearing face (top of the head)
            head = cq.Solid.makeCylinder(hd / 2, hh, cq.Vector(x, y, z_head_bottom - hh), cq.Vector(0, 0, 1))
            shank = cq.Solid.makeCylinder(self.d / 2, length, cq.Vector(x, y, z_head_bottom), cq.Vector(0, 0, 1))
        return head.fuse(shank).clean()

    def nut_solid(self, x, y, z0, nylock=False):
        import cadquery as cq
        af, h = self.nylock if nylock else self.nut
        body = cq.Workplane("XY").workplane(offset=z0).center(x, y).polygon(6, af / cos30()).extrude(h).val()
        return body.cut(cq.Solid.makeCylinder(self.d / 2, h + 1, cq.Vector(x, y, z0 - 0.5), cq.Vector(0, 0, 1)))

    def washer_solid(self, x, y, z0, n=1, height=None):
        import cadquery as cq
        od, idd, t = self.washer
        h = t * n if height is None else height
        w = cq.Solid.makeCylinder(od / 2, h, cq.Vector(x, y, z0), cq.Vector(0, 0, 1))
        return w.cut(cq.Solid.makeCylinder(idd / 2, h + 1, cq.Vector(x, y, z0 - 0.5), cq.Vector(0, 0, 1)))

    def csk(self, length, x, y, z_top_of_head):
        """ISO 10642 countersunk screw pointing UP, its flat head face at z_top_of_head - head height... (head below):
        the conical head occupies z_face .. z_face + 1.9 with its flat face at z_face = z_top_of_head - 1.9."""
        import cadquery as cq
        hd, hh = self.csk_head
        zf = z_top_of_head - hh
        cone = cq.Solid.makeCone(hd / 2, self.d / 2, hh, cq.Vector(x, y, zf), cq.Vector(0, 0, 1))
        shank = cq.Solid.makeCylinder(self.d / 2, length - hh, cq.Vector(x, y, zf + hh), cq.Vector(0, 0, 1))
        return cone.fuse(shank).clean()

    def spacer_solid(self, x, y, z0, length):
        import cadquery as cq
        od, idd = self.spacer
        s = cq.Solid.makeCylinder(od / 2, length, cq.Vector(x, y, z0), cq.Vector(0, 0, 1))
        return s.cut(cq.Solid.makeCylinder(idd / 2, length + 1, cq.Vector(x, y, z0 - 0.5), cq.Vector(0, 0, 1)))

    def mass(self, item, length=0.0):
        """Mass in g of one item (A2 7.93 g/cm3, aluminium spacer 2.7): standard geometry, est."""
        from math import pi
        rho = 7.93e-3
        if item == "shcs":
            hd, hh = self.shcs_head
            return rho * (pi / 4 * hd ** 2 * hh * 0.85 + pi / 4 * 2.6 ** 2 * length)
        if item == "nut":
            return rho * (0.866 * self.nut[0] ** 2 - pi / 4 * self.d ** 2) * self.nut[1]
        if item == "nylock":
            return rho * (0.866 * self.nylock[0] ** 2 - pi / 4 * self.d ** 2) * self.nylock[1] * 0.75
        if item == "washer":
            od, idd, t = self.washer
            return rho * pi / 4 * (od ** 2 - idd ** 2) * t
        if item == "spacer":
            od, idd = self.spacer
            return 2.7e-3 * pi / 4 * (od ** 2 - idd ** 2) * length
        raise KeyError(item)


def cos30():
    return 0.8660254037844386


M3 = M3Family()


if __name__ == "__main__":
    print("Processes (R1 section 6):")
    for k, p in PROCESS.items():
        print("  %-12s wall >= %.1f, hole >= %.1f (+-%.2f), gaps static %.2f / moving %.2f  [%s]" % (
            k, p.min_wall, p.min_hole, p.hole_tol, p.static_gap, p.moving_gap, p.source))
    print("Fit classes:", ", ".join("%s %.2f" % (k, f.per_side) for k, f in FIT.items()))
    print("M3: clearance MJF %.1f / sheet %.1f; nut pocket %.1f AF x %.1f (nylock %.1f); boss OD >= %.1f" % (
        M3.clear_hole("MJF"), M3.clear_hole("SHEET"), M3.nut_pocket_af(), M3.nut_pocket_depth(), M3.nut_pocket_depth(True), M3.min_boss_od()))
    print("masses (g): SHCS M3x10 %.2f, M3x16 %.2f, nut %.2f, nylock %.2f, washer %.3f, spacer x5 %.2f" % (
        M3.mass("shcs", 10), M3.mass("shcs", 16), M3.mass("nut"), M3.mass("nylock"), M3.mass("washer"), M3.mass("spacer", 5)))
    print("POM over 6061 at r 73, +80 K: %.2f mm" % growth("POM", "AL", 73.0, 80.0))
