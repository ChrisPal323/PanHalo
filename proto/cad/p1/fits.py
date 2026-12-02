"""PanHalo P1 - fit allowances and design rules by process, and the fastener library (M3 and M2, A2 stainless).

Sources: proto/research/R1_jlc_processes.md section 6 (rules by process); R9 sections 1-3 and brief 10.8 item 4 (what a machining shop
really does and needs on a drawing; the supplier is named in the order sheets only, brief 10.50); architecture r2 section 2.2 (fit classes S M L R C K N X); lid definition 2.1 and 4.
Standard screw sizes are ISO values (A2 stainless); "(est.)" = chosen here.

Use:
    from fits import PROCESS, FIT, M3, M2, THREAD_AL
    hole = M3.clear_hole("MJF")              # 3.5
    pocket = M3.nut_pocket_cutter(x, y, z0)  # hexagonal captive-nut pocket (class N)
    tap = THREAD_AL["M2"].tap_drill          # tapped holes are MODELLED at tap-drill size [brief 10.8 item 4]
"""
from dataclasses import dataclass
from math import pi, radians, tan


@dataclass(frozen=True)
class Process:
    key: str
    name: str
    min_wall: float          # mm
    min_hole: float          # mm
    hole_tol: float          # +- mm on a hole
    tol: str
    static_gap: float        # per side
    moving_gap: float        # per side
    min_gap: float           # smallest slot or gap inside one part
    envelope: tuple          # largest part (x, y, z) mm; (0,0,0) = not checked
    notes: str
    source: str


PROCESS = {
    "MJF": Process("MJF", "MJF PA12 (black, dyed; printing supplier)", 1.0, 1.0, 0.3,
                   "+-0.3 up to 100 mm, +-0.3 % above; flats over 100 mm may bow 0.3-0.8", 0.3, 0.6, 0.5, (370.0, 276.0, 360.0),
                   "walls 1.5-2.0 on housings; M3 clearance 3.5, M2 2.4; captive nut pocket AF + 0.3, depth nut + 0.3 (class N); no threads "
                   "under M8; snap strain <= 3 %; no closed cavities (escape holes >= 2.5, use 4); steel spacers under screws loaded hot; "
                   "machined parts in printed holes: 0.3 per side + 3 crush ribs (class R)", "R1 6.1; arch 2.2"),
    "CNC_AL": Process("CNC_AL", "CNC machining (machining shop), aluminium 6061-T6 / T651, Type II anodise 8-15 um, NO bead blasting", 0.8, 1.0, 0.05,
                      "ISO 2768-m untoleranced; +-0.05 routine on the drawing, +-0.02 best", 0.1, 0.2, 1.0, (950.0, 560.0, 120.0),
                      "inside corners >= R0.5; tapped holes modelled at tap-drill size and stated on a 2D drawing; M2 is below the M2.5-M6 "
                      "range the first machining shop's pages gave (R9): ask in the quote, fall-back dia 2.4 through + M2 nut (arch 9.2 U-12); threads and H7 bores "
                      "masked before anodising; write 'Type II, 8 to 12 um wanted (the shop's standard film is accepted), NO bead blasting' (the first machining shop blasted by default; ask)",
                      "R1 6.3; R9 1; brief 10.8 item 4; arch 2.2"),
    "CNC_PLASTIC": Process("CNC_PLASTIC", "machined plastic: polycarbonate, POM-C acetal (machining shop), PEEK (a specialist shop)",
                           1.5, 1.0, 0.1, "ISO 2768-m; +-0.05 on the drawing", 0.1, 0.2, 1.0, (950.0, 560.0, 120.0),
                           "inside corners >= R0.5; growth per 100 mm per 50 K: POM 0.55, PC 0.35, PEEK about 0.24 (est.); no PEEK and no "
                           "PTFE at the first machining shop (R9); PC crazes with alcohol under stress", "R1 6.3; R9 1; brief 10.8 item 4, 10.9"),
    "CNC_STEEL": Process("CNC_STEEL", "CNC turning (machining shop), stainless steel SUS304, no finish (as machined, deburred)", 0.8, 1.0, 0.05,
                         "ISO 2768-m untoleranced; +-0.05 on the drawing", 0.1, 0.2, 1.0, (950.0, 560.0, 120.0),
                         "small turned sleeves; length toleranced on the drawing; break sharp edges", "brief 10.11 item 1"),
    "SHEET": Process("SHEET", "laser-cut sheet (sheet-metal shop), 5052 or 304, 0.5-6.0 mm", 0.5, 1.0, 0.1, "cut +-0.1; bends +-0.3", 0.2, 0.3, 1.0,
                     (800.0, 800.0, 6.0), "holes >= 1 mm and >= half the thickness; no countersink relied on; flat or one simple bend",
                     "R1 6.4; R9 2"),
    "PCB": Process("PCB", "FR-4 boards, 1.0 mm (head and fan boards) or 0.8 mm (sensor boards)", 0.0, 0.3, 0.1,
                   "outline +-0.2 (recalled); thickness +-10 %", 0.2, 0.3, 0.0, (0.0, 0.0, 0.0), "boards are envelopes until pcb/for_cad/ holds the STEP",
                   "arch 5; pcb/TOOLING.md"),
    "GLASS": Process("GLASS", "tempered soda-lime glass from a pan-lid factory", 2.8, 0.0, 0.5, "lid 3 drawing", 0.0, 0.0, 0.0, (0.0, 0.0, 0.0),
                     "", "lid 3; R4"),
    "BOUGHT": Process("BOUGHT", "bought part", 0.0, 0.0, 0.0, "datasheet; worst case modelled", 0.0, 0.0, 0.0, (0.0, 0.0, 0.0), "", "R2, R6-R9"),
    "CUT": Process("CUT", "cut by hand from bought sheet, tube or cord with a made template", 0.0, 3.5, 0.5, "+-0.5 (knife, punch)", 0.0, 0.0,
                   0.0, (0.0, 0.0, 0.0), "measure every sheet before cutting", "lid 2.2; arch 2.4"),
    # release r4 (integration, 1 Dec 2026): the home-printing processes that parts already name (brief 10.39 item 6, 10.40 item 5;
    # audits CG-7, HG-13). All numbers (est.) for a 0.4 mm nozzle on the founder's printer; bed 220 x 220 x 250 (est.).
    "FDM": Process("FDM", "home print, FDM, 0.4 mm nozzle, PLA or PETG (tools and templates)", 0.8, 1.0, 0.2,
                   "+-0.2 (est.)", 0.2, 0.3, 0.5, (220.0, 220.0, 250.0),
                   "tools only (M-X01, M-X08, M-X09): wall 0.8, slot 0.5, hole 1.0 (est.)", "brief 10.39 item 6; LEAD_NOTES_release 1"),
    "FDM_PETG": Process("FDM_PETG", "home print, FDM, 0.4 mm nozzle, white PETG (light tray M-G06, window segments M-G08)", 0.8, 1.0, 0.2,
                        "+-0.2 (est.)", 0.2, 0.3, 0.5, (220.0, 220.0, 250.0),
                        "wall 0.8, slot 0.5, hole 1.0 (est.); the 0.4 floor sheet of the tray is one layer pair on the bed (brief 10.38 item 2)",
                        "brief 10.40 item 5; LEAD_NOTES_release 1"),
    "FDM_TPU": Process("FDM_TPU", "home print, FDM, 0.4 mm nozzle, black TPU 95A (button M-G03, USB cover M-G07)", 0.6, 1.0, 0.2,
                       "+-0.2 (est.)", 0.2, 0.3, 0.5, (220.0, 220.0, 250.0),
                       "wall 0.6, slot 0.5, hole 1.0 (est.)", "brief 10.40 item 5; LEAD_NOTES_release 1"),
    # brief 10.54 item 2 (1 Dec 2026): everything on the product is outsourced; the home-print keys above stay for the jigs.
    "SLS_PA12": Process("SLS_PA12", "laser-sintered nylon 12 (PA 2200), natural white, as sintered, no dye, no coating (light tray M-G06, window segments M-G08)",
                        0.8, 1.5, 0.3, "+-0.3 % with +-0.3 mm at the least (supplier's guidance, read in search results); drawn to +-0.25 (est.) where a fit needs it",
                        0.3, 0.3, 0.5, (330.0, 330.0, 550.0),
                        "brief 10.54 rule: no wall, rib, web or sheet under 0.8; holes 1.0 or more by the brief, 1.5 by the supplier's guidance; gaps 0.5 or more. "
                        "Supplier's guidance (search results): wall 0.7 (PA 12), 0.6 if supported; smallest feature 0.5, 0.75 recommended; build envelope (est.)",
                        "brief 10.54 item 2; proto/docs/r4/HANDOVER_small_parts.md (sources)"),
    "MJF_TPU": Process("MJF_TPU", "Multi Jet Fusion TPU 88A, dyed black (button M-G03, USB cover M-G07); not 95A (brief 10.58 item 4)",
                       0.8, 1.0, 0.3, "+-0.3 % with +-0.3 mm at the least (R15 X3-5)", 0.3, 0.3, 0.5, (356.0, 279.0, 330.0),
                       "brief 10.54 rule: walls 0.8 or more; a small lip or bead 0.6 or more; tolerance +-0.3. Smallest feature 0.51, 1.02 recommended (R15 X3-6). "
                       "TPU 88A tensile modulus 85 MPa (BASF Ultrasint TPU01 data sheet, typical)", "brief 10.54 item 2; R15 X3-2, X3-5, X3-6, X3-10"),
}


@dataclass(frozen=True)
class Fit:
    cls: str
    meaning: str
    per_side: float
    source: str


FIT = {   # architecture section 2.2 (the classes both halves use)
    "S": Fit("S", "static fit, printed to printed or printed to bought", 0.3, "arch 2.2; R1 6.1"),
    "M": Fit("M", "moving fit in printed nylon (bayonet, button cap)", 0.6, "arch 2.2; R1 6.1"),
    "L": Fit("L", "located fit between two machined parts (toleranced on the drawing)", 0.15, "arch 2.2: 0.1 to 0.2"),
    "R": Fit("R", "machined part in a printed hole: 0.3 per side and three crush ribs 0.4 proud, 1.0 wide", 0.3, "arch 2.2 [FIT-16]"),
    "C": Fit("C", "critical machined dimension, +-0.05 on the PDF drawing", 0.05, "arch 2.2"),
    "K": Fit("K", "clearance round a bought part whose size is not confirmed, taken up by foam", 0.5, "arch 2.2"),
    "N": Fit("N", "captive hex nut pocket in nylon: AF + 0.3, depth nut + 0.3, 0.3 snap bump", 0.15, "arch 2.2"),
    "X": Fit("X", "clearance hole: M3 3.5 in nylon, 3.2-3.4 in sheet and boards; M2 2.4", 0.0, "arch 2.2; R1 6.1, 6.4"),
}
CRUSH_RIB = (3, 0.4, 1.0)     # [arch 2.2 class R] count, proud, width

# thermal expansion per K [R1 6.3; lid 4.6 for PEEK and acetal]
ALPHA = {"POM": 110e-6, "PC": 68e-6, "PA12": 100e-6, "AL": 23e-6, "SS": 16e-6, "FR4": 15e-6, "PEEK": 47e-6, "GLASS": 9e-6}


def growth(a, b, radius, dT):
    """Radial growth of material a over b at radius over dT (mm). Positive = a grows more."""
    return (ALPHA[a] - ALPHA[b]) * dT * radius


# =========================================================================================== threads cut in aluminium
@dataclass(frozen=True)
class Thread:
    name: str
    pitch: float
    tap_drill: float        # the hole is MODELLED at this size [brief 10.8 item 4; R9 1]
    min_engage: float       # length of thread for a full-strength A2 screw in 6061 (about 1.5 x d, est.)
    note: str


THREAD_AL = {
    "M3": Thread("M3", 0.5, 2.5, 4.5, "M3-6H; state on the 2D drawing; to gauge after coating"),
    "M2": Thread("M2", 0.4, 1.6, 3.0, "M2-6H; below the M2.5-M6 range the first machining shop's pages gave (R9): ask the machining shop (arch 9.2 U-12)"),
    "M87.6x1.5": Thread("M87.6x1.5", 1.5, 86.0, 4.0, "custom: see params thread (lid 4.3, 4.4); thread milling, please confirm"),
}


# =========================================================================================== screw families
@dataclass(frozen=True)
class ScrewFamily:
    """One metric size, A2 stainless. Head sizes are the ISO maxima (worst case for clearance), lengths stocked."""
    d: float
    pitch: float
    clear: dict             # clearance hole by process
    shcs_head: tuple        # ISO 4762 (dia, height, key)
    button_head: tuple      # ISO 7380-1 (dia, height, key)
    csk_head: tuple         # ISO 10642 (largest REAL head dia, height, key): M3 5.81 (theoretical sharp edge 6.72, R9 1); M2 4.0 (listing, arch BP-59)
    nut: tuple              # ISO 4032 (AF, height)
    washer: tuple           # ISO 7089 (od, id, t)
    lengths: tuple
    source: str

    def clear_hole(self, process):
        return self.clear[process]

    def nut_pocket_af(self, process="MJF"):
        return self.nut[0] + (0.3 if process == "MJF" else 0.15)          # class N

    def nut_pocket_depth(self, process="MJF"):
        return self.nut[1] + (0.3 if process == "MJF" else 0.15)

    def csk_seat(self, flush_below=0.0):
        """90 deg countersink dia at the face so that a THEORETICAL head sits flush_below under the face."""
        return self.csk_head[0] + 2 * flush_below * tan(radians(45))

    # ---- CadQuery solids, axis vertical (imported lazily)
    def _cyl(self, r, h, x, y, z0):
        import cadquery as cq
        return cq.Solid.makeCylinder(r, h, cq.Vector(x, y, z0), cq.Vector(0, 0, 1))

    def hole_cutter(self, process, z0, z1, x=0.0, y=0.0):
        return self._cyl(self.clear_hole(process) / 2, z1 - z0, x, y, z0)

    def tap_cutter(self, z0, z1, x=0.0, y=0.0):
        """Tapped hole at its tap-drill size (the drawing states the thread)."""
        return self._cyl(THREAD_AL["M%g" % self.d].tap_drill / 2, z1 - z0, x, y, z0)

    def nut_pocket_cutter(self, x, y, z0, process="MJF", angle=0.0, open_to=None):
        """Hexagonal pocket from z0 upward. open_to = (dx, dy, length): extend it sideways into a slot (nut slid in)."""
        import cadquery as cq
        af, h = self.nut_pocket_af(process), self.nut_pocket_depth(process)
        s = cq.Workplane("XY").workplane(offset=z0).center(x, y).polygon(6, af / 0.8660254).extrude(h).val()
        if angle:
            s = s.rotate(cq.Vector(x, y, 0), cq.Vector(x, y, 1), angle)
        if open_to:
            dx, dy, L = open_to
            b = cq.Workplane("XY").workplane(offset=z0).center(x + dx * L / 2, y + dy * L / 2).rect(
                abs(dx) * L + abs(dy) * af if dx else af, abs(dy) * L + abs(dx) * af if dy else af).extrude(h).val()
            s = s.fuse(b)
        return s

    def nut_solid(self, x, y, z0):
        import cadquery as cq
        af, h = self.nut
        body = cq.Workplane("XY").workplane(offset=z0).center(x, y).polygon(6, af / 0.8660254).extrude(h).val()
        return body.cut(self._cyl(self.d / 2, h + 1, x, y, z0 - 0.5))

    def washer_solid(self, x, y, z0, t=None):
        od, idd, tt = self.washer
        t = tt if t is None else t
        return self._cyl(od / 2, t, x, y, z0).cut(self._cyl(idd / 2, t + 1, x, y, z0 - 0.5))

    def screw_solid(self, kind, length, x, y, z_face, up=True):
        """Screw with its bearing face at z_face. up=True: shank points up (head below the face). kind 'shcs', 'button', 'csk'.
        For 'csk' z_face is the flat top of the head (the countersunk face) and the cone is inside the part."""
        import cadquery as cq
        s = 1.0 if up else -1.0
        if kind == "csk":
            hd, hh, _ = self.csk_head
            cone_h = (hd - self.d) / 2.0                     # 90 deg head; the rest of the head height is the band at its top
            band = max(hh - cone_h, 0.0)
            z_band_end = z_face + s * band
            parts_ = []
            if band > 1e-3:
                parts_.append(self._cyl(hd / 2, band, x, y, min(z_face, z_band_end)))
            cone = cq.Solid.makeCone(hd / 2, self.d / 2, cone_h, cq.Vector(x, y, z_band_end), cq.Vector(0, 0, s))
            z_cone_end = z_band_end + s * cone_h
            shank = self._cyl(self.d / 2, length - hh, x, y, min(z_cone_end, z_cone_end + s * (length - hh)))
            out = cone.fuse(shank)
            for b in parts_:
                out = out.fuse(b)
            return out.clean()
        hd, hh, _ = self.shcs_head if kind == "shcs" else self.button_head
        head = self._cyl(hd / 2, hh, x, y, z_face - hh if up else z_face)
        shank = self._cyl(self.d / 2, length, x, y, z_face if up else z_face - length)
        return head.fuse(shank).clean()

    def key_path(self, x, y, z_from, z_to, key_d):
        """Straight path a hex key (ball end) needs along the screw axis: a cylinder of the key's across-corners plus 1 mm."""
        return self._cyl(key_d * 1.155 / 2 + 0.5, abs(z_to - z_from), x, y, min(z_from, z_to))

    def mass(self, kind, length=0.0):
        """g, A2 7.93 g/cm3, standard geometry (est.)."""
        rho = 7.93e-3
        sh = pi / 4 * (self.d * 0.9) ** 2 * length
        if kind in ("shcs", "button", "csk"):
            hd, hh, _ = {"shcs": self.shcs_head, "button": self.button_head, "csk": self.csk_head}[kind]
            return rho * (pi / 4 * hd ** 2 * hh * (0.8 if kind == "shcs" else 0.5) + sh)
        if kind == "nut":
            return rho * (0.866 * self.nut[0] ** 2 - pi / 4 * self.d ** 2) * self.nut[1]
        if kind == "washer":
            od, idd, t = self.washer
            return rho * pi / 4 * (od ** 2 - idd ** 2) * t
        raise KeyError(kind)


M3 = ScrewFamily(3.0, 0.5, {"MJF": 3.5, "SHEET": 3.4, "CNC_AL": 3.4, "CNC_PLASTIC": 3.4, "PCB": 3.4, "CUT": 3.5},
                 (5.5, 3.0, 2.5), (5.7, 1.65, 2.0), (5.81, 1.86, 2.0), (5.5, 2.4), (7.0, 3.2, 0.5),
                 (5, 6, 8, 10, 12), "ISO 4762, 7380-1, 10642, 4032, 7089; R2 5.6; R9 1 (10642 head 6.72 theoretical, 5.54-5.81 real)")
M2 = ScrewFamily(2.0, 0.4, {"MJF": 2.4, "SHEET": 2.4, "CNC_AL": 2.2, "CNC_PLASTIC": 2.4, "PCB": 2.4, "CUT": 2.4},
                 (3.8, 2.0, 1.5), (3.5, 1.1, 1.3), (4.0, 1.2, 1.3), (4.0, 1.6), (5.0, 2.2, 0.3),
                 (3, 4, 5, 8), "ISO 4762, 4032, 7089; M2 countersunk hex socket head 4.0 x 1.2 per the listing to check (arch 2.4 BP-59, FIT-35)")
SPACERS = {   # turned SUS304 made parts [brief 10.11 item 1]: OD, bore, length (M-S02 head floor, M-S01 column sleeve)
    "head_floor": (5.0, 3.2, 2.95), "column_sleeve": (5.0, 3.2, 9.0)}
SHIMS = {"M2": (0.1, 0.2, 0.3)}        # DIN 988 shim washers under the motor's screws [brief 10.12 item 4]
DOG_POINT_M3x6 = dict(d=3.0, L=6.0, dog_d=(1.75, 2.0), dog_L=(1.5, 1.75), key=1.5)   # [lid 2.3 BP-50(lid)] ISO 4028


if __name__ == "__main__":
    print("Processes:")
    for k, p in PROCESS.items():
        print("  %-11s wall >= %.1f  hole >= %.1f (+-%.2f)  gaps %.2f / %.2f  [%s]" % (k, p.min_wall, p.min_hole, p.hole_tol, p.static_gap, p.moving_gap, p.source))
    print("Fit classes:", ", ".join("%s %.2f" % (k, f.per_side) for k, f in FIT.items()))
    for f in (M3, M2):
        print("M%g: clear MJF %.1f / Al %.1f; nut pocket %.2f AF x %.2f; csk flush seat %.2f; tap drill %.1f" % (
            f.d, f.clear_hole("MJF"), f.clear_hole("CNC_AL"), f.nut_pocket_af(), f.nut_pocket_depth(), f.csk_seat(), THREAD_AL["M%g" % f.d].tap_drill))
    print("PEEK over 6061 at r 69, +44 K: %.3f mm; acetal: %.3f mm" % (growth("PEEK", "AL", 69.0, 44.0), growth("POM", "AL", 69.0, 44.0)))
