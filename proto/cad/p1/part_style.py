"""PanHalo P1 - how each part is shown in the assembly STEP and in the pictures: its TRUE colour as ordered or bought, a plain
unique name, and its group. One table for export.py, renders_simple.py and the review picture scripts.

Why (audits of 29 Nov: looks L-7, L-8, L-9, L-13; geometry G-22, G-23; brief 10.14 item 5): the exported assembly coloured parts
by which half they belong to, showed three parts see-through and named parts '<pn>_<name>_<list index>'.

Rules
  * ONLY the glass dome M-D01 is see-through. Every other part is opaque, also translucent silicone and a light diffuser: a
    viewer must show them as parts.
  * A part's colour: its row in STYLE ('pn:name', then 'pn'), else the words of its material (finish first), else grey.
    'glass' is never matched inside another word (glass-fibre media is white paper).
  * A part's name in the STEP: '<pn> <plain name>', no list index, no '/', different for every part.
  * Groups: 'Lower lid', 'Upper lid', 'Boards and wiring'.

Colours are sRGB 0..1 (est. from the finish or the listing). A translucent silicone is drawn opaque in the tone it will show:
light on bright metal (seat gasket, edge tube), dark where it lies on a black part (nut gasket, hub gasket, pads). Silicone colours come from the listings named on the purchase
list (web search of 29 Nov 2026, pages not opened: UNCONFIRMED until the goods arrive): the 1.6 mm sheet is 'semi-clear', the
0.8 mm sheet 'translucent', the 4 x 6 tube 'clear', the 2 mm cord and the 2.0 mm pan sheet red. To change what is bought
(for example the white 2.0 mm sheet instead of the red one), change the one row here.

Adding a part: nothing to do if its material names its finish ('black anodise', 'PA12', 'stainless', ...); add a row to
STYLE for a special colour or a better plain name.
"""
import re

GLASS = (0.80, 0.90, 0.95, 0.35)          # the only see-through colour
AL_CLEAR = (0.80, 0.81, 0.83, 1.0)        # 6061, clear anodised (satin)
AL_BLACK = (0.12, 0.12, 0.13, 1.0)        # 6061, black anodised
AL_BRIGHT = (0.85, 0.86, 0.88, 1.0)       # 5052 sheet, bright
POM_BLACK = (0.10, 0.10, 0.10, 1.0)       # black acetal
PA12_BLACK = (0.16, 0.16, 0.17, 1.0)      # black MJF nylon
TPU_BLACK = (0.14, 0.14, 0.15, 1.0)       # black flexible filament
STEEL = (0.62, 0.63, 0.65, 1.0)           # stainless 304 / A2
STEEL_BLACK = (0.10, 0.10, 0.11, 1.0)     # black-oxide or black-coated screws
MESH = (0.55, 0.56, 0.58, 1.0)            # stainless woven mesh
SIL_CLEAR = (0.88, 0.86, 0.82, 1.0)       # translucent / semi-clear silicone on bright metal, shown opaque
SIL_ON_BLACK = (0.34, 0.34, 0.33, 1.0)    # the same translucent silicone lying on a black part: the black shows through it (est.)
SIL_RED = (0.70, 0.20, 0.15, 1.0)         # red high-temperature silicone
MEDIA = (0.95, 0.95, 0.92, 1.0)           # filter media, aerogel (white)
CARBON = (0.10, 0.10, 0.10, 1.0)          # activated carbon
DIFFUSER = (0.92, 0.92, 0.90, 1.0)        # translucent light diffuser, frosted polycarbonate: shown opaque
PCB_BLACK = (0.08, 0.08, 0.08, 1.0)       # black solder mask
PCB_GREEN = (0.10, 0.40, 0.20, 1.0)       # green solder mask
MOTOR = (0.15, 0.15, 0.16, 1.0)           # motor bell and base
PACK = (0.55, 0.60, 0.75, 1.0)            # battery pack wrap (UNCONFIRMED: as its listing)
PLUG = (0.92, 0.92, 0.88, 1.0)            # connector housings, thin cable
WIRE_RED = (0.80, 0.10, 0.10, 1.0)
WIRE_BLACK = (0.10, 0.10, 0.10, 1.0)
PAD = (0.55, 0.55, 0.60, 1.0)             # thermal gap pad
GREY = (0.60, 0.60, 0.60, 1.0)            # no rule matched

# 'pn:name' or 'pn' -> (plain name, colour). Lower lid: decided by the lid engineer (listings above). Upper lid and boards: the
# colours of the audit's table (review/AUDIT_geometry.md section 5); their owner may change them.
STYLE = {
    # ---- lower lid
    "M-D01:glass-dome": ("glass dome", GLASS),
    "M-D02:seat-ring": ("rim seat ring", AL_CLEAR),
    "M-D05:top-ring": ("rim top ring", AL_CLEAR),
    "BP-17:rim-screws": ("rim screws M3 x 10 countersunk (12)", STEEL),
    "S1:pan-silicone": ("pan silicone ring", SIL_RED),            # Zoro BULK-RS-S50FDA-436 red (purchase line 12); the alternate RS PRO 205-543 is white
    "S2:seat-gasket": ("glass seat gasket", SIL_CLEAR),            # Zoro BULK-RS-S60CLRFDA-9 'semi-clear'
    "S3:edge-tube": ("glass edge tube", SIL_CLEAR),                # Zoro ZUSA-HT-3667 'clear'
    "M-H01:hub": ("hub", AL_BLACK),
    "M-H02:clamp-nut": ("clamp nut", AL_BLACK),
    "G1:hub-gasket": ("hub gasket", SIL_ON_BLACK),                    # 1.6 sheet, semi-clear
    "S7:hub-spring-ring": ("hub spring ring", SIL_ON_BLACK),          # 2 x 3 tube: buy the translucent one
    "G2:nut-gasket": ("nut gasket", SIL_ON_BLACK),                    # McMaster 86465K21 'translucent' (NOT the red alternate: it shows through the glass)
    "G6:centring-band": ("nut centring band", SIL_ON_BLACK),
    "BP-50(lid):lock-screw": ("nut lock screw M3 x 6 dog point", STEEL),
    "M-C01:cap": ("cartridge cap", AL_BLACK),
    "M-C02:nozzle-ring": ("nozzle ring", POM_BLACK),
    "S4:ring-pads": ("nozzle ring pads (6)", SIL_ON_BLACK),
    "BP-06:carbon-plug": ("carbon plug", CARBON),
    "G8:carbon-wrap": ("carbon wrap", SIL_ON_BLACK),
    "M-C04:filter-frame": ("filter frame", AL_CLEAR),
    "BP-05:pleat-pack": ("pleat pack", MEDIA),
    "G7:frame-band": ("filter frame band", SIL_CLEAR),
    "S5:basket-cord": ("basket cord", SIL_RED),                    # Zoro ZUSA-RC-330 red (the blue grade is only 177 C); hidden under the cap's flange
    "M-K01:basket": ("basket", AL_CLEAR),
    "BP-28:mesh-sleeve": ("flame-trap mesh", MESH),
    # ---- upper lid and boards (colour only where the material's words do not say it)
    "M-F01": (None, STEEL), "M-S01": (None, STEEL), "M-S02": (None, STEEL), "M-G05": (None, AL_BRIGHT),
    "BP-50:motor": ("fan motor", MOTOR), "BP-50:motor-leads": ("motor leads", WIRE_BLACK),
    "BP-52:pack": ("battery pack", PACK), "BP-52:pack-wires": ("battery wires", WIRE_RED),
    "BP-54": (None, PLUG), "BP-55": (None, WIRE_RED), "BP-30": (None, PAD), "BP-56": (None, MEDIA),
    "BP-42": (None, SIL_RED),                                      # closed-cell silicone sponge, red listing (purchase line 13)
    "BP-57": (None, SIL_CLEAR),                                    # 0.5 sheet, clear listing (purchase line 9)
    "M-E01": ("head board", PCB_BLACK), "M-E02": ("fan board", PCB_GREEN),
    # release r3 (integration, 29 Nov 2026): plain names of the new head parts
    "M-G07:usb-cover": ("USB-C cover", TPU_BLACK), "M-G06:light-arcs": ("light arcs (3 diffusers)", DIFFUSER),
    "BP-59:cap-screws": ("head cap screws M2 x 8 countersunk black (4)", STEEL_BLACK),
}
GROUPS = {"lid": "Lower lid", "puck": "Upper lid", "board": "Boards and wiring", "context": "Context"}
ASSEMBLY_NAME = "PanHalo P1 lid"


def _by_material(material, process="", pn=""):
    m = (material or "").lower()
    if process == "PCB":
        return PCB_BLACK if "black" in m else PCB_GREEN
    if process == "GLASS" or m.startswith("tempered"):
        return GLASS if pn == "M-D01" else (0.80, 0.90, 0.95, 1.0)
    if "black anodis" in m:
        return AL_BLACK
    if "anodis" in m:
        return AL_CLEAR
    if "awg" in m or "wire" in m and "cloth" not in m and "mesh" not in m:
        return WIRE_BLACK if "black" in m else WIRE_RED
    if re.search(r"\b(pa12|pa 12|nylon|mjf)\b", m):
        return PA12_BLACK
    if re.search(r"\b(tpu|tpe)\b", m) or "flexible filament" in m:
        return TPU_BLACK
    if re.search(r"\b(pom|pom-c|acetal)\b", m):
        return POM_BLACK
    if "polycarbonate" in m or "pmma" in m or "acrylic" in m or "diffus" in m:
        return DIFFUSER
    if "glass-fibre" in m or "glass fibre" in m or "filter media" in m or "aerogel" in m:
        return MEDIA
    if "carbon" in m:
        return CARBON
    if "sponge" in m:
        return SIL_RED
    if "silicone" in m:
        return SIL_RED if re.search(r"\bred\b", m) else SIL_CLEAR
    if "mesh" in m or "wire cloth" in m:
        return MESH
    if "5052" in m:
        return AL_BRIGHT
    if "stainless" in m or "sus304" in m or re.search(r"\b(a2|304|steel)\b", m):
        return STEEL_BLACK if "black" in m else STEEL
    if "aluminium" in m or "aluminum" in m or "6061" in m:
        return AL_CLEAR
    if "gap pad" in m or "thermal" in m:
        return PAD
    if "molex" in m or "housing" in m:
        return PLUG
    return GREY


def _row(pn, name):
    return STYLE.get("%s:%s" % (pn, name)) or STYLE.get(pn)


def colour_of(part):
    """rgba of a lib.Part."""
    r = _row(part.pn, part.name)
    if r and r[1] is not None:
        c = r[1]
    else:
        c = _by_material(part.material, part.process, part.pn)
    if part.pn != "M-D01" and c[3] < 1.0:
        c = (c[0], c[1], c[2], 1.0)
    return c


def colour_of_pn(pn):
    """rgba by part number alone (picture scripts): the first row of that part number."""
    for k, (_, c) in STYLE.items():
        if (k == pn or k.split(":")[0] == pn) and c is not None:
            return c
    return GREY


def label_of(part):
    """Name of the part in the STEP file: '<pn> <plain name>'."""
    r = _row(part.pn, part.name)
    plain = r[0] if r and r[0] else part.name.replace("-", " ").replace("_", " ")
    return ("%s %s" % (part.pn, plain)).replace("/", "-")


def group_of(part):
    return GROUPS.get(part.group, "Other")


def check(parts):
    """Every label different, only the glass see-through. Returns the list of (pn:name, label, rgba, group)."""
    rows, seen = [], {}
    for p in parts:
        lab, col = label_of(p), colour_of(p)
        assert lab not in seen, "two parts would be named '%s' in the STEP: %s:%s and %s" % (lab, p.pn, p.name, seen[lab])
        seen[lab] = "%s:%s" % (p.pn, p.name)
        assert (col[3] < 1.0) == (p.pn == "M-D01"), "%s: only the glass may be see-through" % lab
        assert not re.search(r"_\d+$", lab) and "/" not in lab
        rows.append(("%s:%s" % (p.pn, p.name), lab, col, group_of(p)))
    return rows


if __name__ == "__main__":
    import json
    import os
    here = os.path.dirname(os.path.abspath(__file__))

    class _P:                                             # the last export's part list is enough to print the table
        def __init__(self, r):
            self.pn, self.name, self.material, self.process, self.group = r["pn"], r["name"], r["material"], r["process"], r["half"]
    rows = [_P(r) for r in json.load(open(os.path.join(here, "out", "parts.json"))) if r["in_assembly"]]
    for key, lab, col, grp in check(rows):
        print("%-28s %-44s %-18s %s" % (key, lab, grp, "%.2f %.2f %.2f%s" % (col[0], col[1], col[2], "  alpha %.2f" % col[3] if col[3] < 1 else "")))
