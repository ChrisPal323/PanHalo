"""PanHalo P1 - release revision of every part's files (STEP, drawing PDF, DXF).

Release r2 (28 Nov 2026, simplified design, brief 10.12) and release r3 (29 Nov 2026, the appearance corrections of brief 10.14
and the two audits). A part's files carry '_r3' when the part CHANGED or is NEW in r3, and keep '_r2' when the part is the same
solid as in r2 (so an unchanged part keeps its file name and nobody re-orders it by mistake).

How the table was found (integration job, 29 Nov 2026): review/integ_r3/find_changes.py compares every part of the model with the
part of the same number and name in the released out/P1_assembly_r2.step (volume, surface area, centre of mass and matrix of
inertia; 0.01 %, 0.005 mm, 0.05 %); the assembly aids, which r2's assembly does not hold, were compared with their r2 STEP files in
proto/order/. Result in review/integ_r3/changes.json: 17 changed, 5 new, 3 replaced, 46 unchanged in the lid; 2 aids changed.

    python3 revision.py       prints the table
"""
import re

R3_CHANGED = {   # pn:name -> what changed (PARTS_LID.md / PARTS_PUCK.md 'Revision of 29 November')
    # ---- lower lid
    "M-D02:seat-ring": "outer wall r 150.8-152.0 closes the rim band; 12 posts replaced by 12 hidden pockets with breather slots; root R2, brim edge R1.0/R0.7, V-joint",
    "M-D05:top-ring": "outside dia 304.00 flush with the band; lower outer edge 0.3 x 45 (half of the V), upper R0.3",
    "M-H01:hub": "ribs run into the R3 mouth; window corners R1.5; rib underside z -5.8",
    "M-H02:clamp-nut": "L-slots as the keyseat cutter leaves them; spokes end on the ring's flat top; round-ended sight notches",
    "M-C01:cap": "LOCK and arrow as single 0.5 cutter strokes reading the right way; turned relief; key underside = groove top; root radii",
    "M-C02:nozzle-ring": "rib ends on the crest radius r 75.5",
    "M-C04:filter-frame": "bars under the wall; comb slots 1.0 x 1.0; last tooth 0.8",
    "M-X03C:template-C": "no pin holes (the 4.0 ring left 0.4 webs)",
    "M-X02c:press-holding-comb": "one body (was loose pieces)",
    # ---- upper lid
    "M-FW01:lower-drum": "seam lip R0.3; three snap hooks rebuilt with a lead-in",
    "M-FW02:wheel": "blades trimmed at r 40, no slivers; blade nose clear of the lip",
    "M-FW03:hub-cup": "recess dia 9 x 0.3 reaches the bore (no 0.01 collar); black anodise",
    "M-FW05:clamp-ring": "bore 28.4; black anodise",
    "M-T01:drum-top": "collar as one ring with two smooth lobes; nuts slide in from the neck bore past two bumps; LOCK engraved, reads from the cook's side; foot R2",
    "M-T02:hat": "post holes flat-bottomed 4.2 deep with 3.7 of thread",
    "M-G03:button-cap": "legs kept inside r 23.6; 0.5 shadow line to the cap",
    "M-G05:spreader-plate": "a strip between the pack ribs, no web under 0.5",
    "BP-57:head-silicone-ring": "cut as two pieces to the strip plate's outline",
    "BP-18:collar-nuts": "the same M3 nuts, now in the collar's slots entered from the neck bore (position only)",
}
R3_NEW = {
    "M-G01:head-base": "replaces the head shell M-G01 (head-shell): floor, pack pocket, posts, low lip, USB surround (hidden)",
    "M-G02:head-cap": "replaces the polycarbonate top ring M-G02 (top-ring): one black printed cup, 18 light slits, USB stadium",
    "M-G06:light-arcs": "three translucent diffuser arcs under the slits (new)",
    "M-G07:usb-cover": "tethered TPU cover of the USB-C port (new)",
    "M-G07:usb-cover-open": "the same cover drawn open (a picture and fit-check variant, not a second part)",
    "BP-59:cap-screws": "4 x M2 x 8 countersunk, BLACK, replace the 4 top-ring screws",
}
REPLACED = {     # r2 parts that r3 no longer has (their files are removed from out/ and from the order tree)
    "M-G01:head-shell": "replaced by M-G01 head base + M-G02 head cap",
    "M-G02:top-ring": "the pale polycarbonate top ring, replaced by the black printed head cap M-G02",
    "BP-59:top-ring-screws": "replaced by the black cap screws BP-59 cap-screws",
}


def rev(pn, name):
    k = "%s:%s" % (pn, name)
    return "r3" if k in R3_CHANGED or k in R3_NEW else "r2"


def rev_of_pn(pn):
    """The newest revision among the parts of one number (drawings and order sheets are per number)."""
    keys = [k for k in list(R3_CHANGED) + list(R3_NEW) if k.split(":")[0] == pn]
    return "r3" if keys else "r2"


def step_name(pn, name, variant=None):
    v = ("_" + variant) if variant and variant != "nominal" else ""
    return "P1_%s_%s%s_%s.step" % (pn.replace("/", "-"), name.replace("/", "-"), v, rev(pn, name))


def drawing_name(pn, name, ext="pdf"):
    return "P1_%s_%s_%s.%s" % (pn, name, rev(pn, name), ext)


_FILE = re.compile(r"P1_(?P<pn>[A-Z0-9][A-Za-z0-9()\-]*?)_(?P<name>[A-Za-z0-9][A-Za-z0-9\-.]*?)(?P<var>_[a-z0-9\-.]+)?_r[23]\.(?P<ext>step|pdf|dxf)")


def fix_names(text):
    """Every 'P1_<pn>_<name>[_<variant>]_r2|r3.<ext>' in a text gets the revision of its part (order sheets, notes)."""
    def sub(m):
        pn, name, var, ext = m.group("pn"), m.group("name"), m.group("var") or "", m.group("ext")
        return "P1_%s_%s%s_%s.%s" % (pn, name, var, rev(pn, name), ext)
    return _FILE.sub(sub, text)


if __name__ == "__main__":
    for k, v in list(R3_CHANGED.items()) + list(R3_NEW.items()):
        print("r3  %-28s %s" % (k, v))
    for k, v in REPLACED.items():
        print("--  %-28s %s" % (k, v))
    for t in ("out/step/P1_M-G07_usb-cover-open_open_r2.step", "drawings/P1_M-D02_seat-ring_r2.pdf", "P1_M-F01_inlet-guard_r2.dxf",
              "P1_BP-50(lid)_lock-screw_r2.step", "P1_S2b_seat-shim-0.8_shim_r2.step", "P1_M-X03C_template-C_r2.dxf"):
        print(t, "->", fix_names(t))
