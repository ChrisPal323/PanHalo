"""PanHalo P1 - release revision of every part's files (STEP, drawing PDF, DXF). Release r4 (1 Dec 2026): see R4_CHANGED below.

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


# ================================================================================================ release r4 (1 Dec 2026)
# Round r4 (founder's notes of 29 Nov; brief 10.15 to 10.40). A part's files carry '_r4' when the part CHANGED or is NEW in r4;
# an unchanged part keeps its r3 or r2 tag. Source: the packages' hand-over notes (proto/docs/r4/HANDOVER_*.md, "changes needed
# in shared files"), checked part by part against the released r3 assembly STEP by review/integ_r4/find_changes.py (volume, area,
# centre of mass, inertia; result in review/integ_r4/changes.json). A part the comparison finds changed but no hand-over names is
# listed in proto/docs/r4/INTEGRATION_findings.md.
R4_CHANGED = {
    # ---- lower lid: rim [HANDOVER_rim 7; brief 10.18 item 2, 10.30]
    "M-D02:seat-ring": "no threads; 12 holes dia 3.4 on dia 296.30 countersunk dia 6.8 from below; 12 pads 1.25, 12 bays (top edges 0.5 x 45), 12 stop webs 2.5; pocket ends moved",
    "M-D05:top-ring": "top face unbroken; 12 stadium bosses 4.8 x 7.0 x 7.0 (root R0.5) with blind M3-6H; no countersinks",
    "BP-17:rim-screws": "12 x McMaster 92125A128 M3 x 8 flat head 18-8 from below (was 12 x M3 x 10 ISO 10642 from above)",
    "S1:pan-silicone": "opaque red (two sheets bought), bonded last over the screw heads [brief 10.30 item 1]",
    # ---- lower lid: hub, joint [HANDOVER_joint 5, 9.3; brief 10.28, 10.32, 10.37]
    "M-H01:hub": "three solid lock blocks with 3.0 lugs, stop faces, bevelled base ring, detent flanks for the plungers; relieved flange; no flakes or slits",
    "G1:hub-gasket": "black silicone sheet 1.6, out to r 53.7 [brief 10.32 item 4]",
    "M-X06a:hub-spanner": "stepped notches; rests on the relieved flange (3 seats)",
    # ---- lower lid: cartridge [HANDOVER_cart 7; brief 10.29, 10.34, 10.39]
    "M-C01:cap": "chimney top outer edge lead-in 1.0 x 30 deg (brief 10.32 item 7); neck and roof 0.8 from the outside (CG-1)",
    "M-K01:basket": "turned hook band 2.0 x 0.65, 3.0 under the cap's shoulder (brief 10.34 item 3)",
    "BP-05:pleat-pack": "dia 134, 45 pleats, potted, four pitch beads (glass-free media, brief 10.24)",
    "M-X01:disc-guide": "home print (FDM), notches for the r4 cartridge",
    "M-X02c:press-holding-comb": "comb notches only across whole bars; for the r4 pack",
    # ---- upper lid: drum and columns [HANDOVER_joint]
    "M-FW01:lower-drum": "three closed claws with 3.0 feet, stop webs, ring beam; plunger holes; crush ribs on the sleeve holes; deeper column pockets",
    "M-T01:drum-top": "closed round columns with M3 inserts; skin 1.8: outside raised 0.55 from r 31.5 to 36 (brief 10.36, 10.42); neck foot R3.5; collar lobes to z 30.8 with M3 inserts; index mark",
    "M-S01:column-sleeve": "flanged 3.70 long, flange 0.8 (was plain 5 x 9)",
    "BP-16:column-screws": "4 x McMaster 92855A309 M3 x 8 low socket head 18-8 into inserts, under black caps M-F05 (brief 10.42; was M3 x 12 button into nuts)",
    # ---- upper lid: head [HANDOVER_head 5; brief 10.31, 10.35, 10.38, 10.40]
    "M-G01:head-base": "foot of full diameter, four keys, bolt guide, USB shroud to z 50.80 with back fins, crush ribs, black skirt; ordered 2",
    "M-G02:head-cap": "one cup with lit 45 deg chamfer slots for the window segments, pinhole dia 2.0 for the release, grip ribs, USB stadium",
    "M-G05:spreader-plate": "notch for the r4 head",
    "M-G07:usb-cover": "tongue and anchor flange, strap 0.6 bent to the cap's radius",
    "M-G07:usb-cover-open": "the same cover drawn open, one body",
    "BP-16:collar-screws": "M3 screws with washers into the collar's M3 inserts (was into nuts)",
    "BP-16:fan-board-screws": "3 x McMaster 92095A177 M3 x 5 button head 18-8 with washers 93475A210 (brief 10.45 item 2; final check F12: the file tag follows)",
    "BP-57:head-silicone-ring": "cut to the r4 base's outline",
    # ---- boards and wiring [HANDOVER_boards; brief 10.20, 10.26, 10.27, 10.31 item 7]
    "M-E01:head-board": "true-colour model, white solder mask (order option), gold pads, every placed part drawn; unplaced parts removed",
    "M-E02:fan-board": "true-colour model, green mask, gold pads and bare ring, every placed part drawn; unplaced parts removed",
}
R4_NEW = {
    "M-C10:cartridge-frame": "replacement filter cartridge frame (MJF PA12 natural grey), ring, spokes, cup, two finger tabs",
    "M-C11:cartridge-top-grid": "cartridge top grid (MJF PA12 natural grey), bonded",
    "G11:cartridge-lip": "bending silicone lip seal of the cartridge",
    "BP-06:carbon-honeycomb": "honeycomb carbon disc dia 64.0 x 15.5 (replaces the carbon plug)",
    "BP-06:carbon-cloth-discs": "two stainless cloth discs that close the carbon's faces",
    "M-X08:lip-template": "home-printed template for cutting the lip G11",
    "M-X09:potting-stand": "home-printed stand for potting the cartridge",
    "M-F02:pilot-sleeve": "turned aluminium pilot sleeve on the hub's well rim (replaces the printed inlet sleeve)",
    "M-F04:plunger-plugs": "three plugs with crush ribs over the plungers",
    "M-F05:screw-caps": "black MJF caps dia 6.6 x 1.0 with crush ribs in the column pockets' mouths, 4 fitted, 8 ordered (brief 10.37 item 10, 10.42)",
    "BP-70:column-inserts": "4 x McMaster 94459A130 M3 heat-set inserts in the drum top's columns",
    "BP-70:collar-inserts": "4 x McMaster 94459A130 M3 heat-set inserts in the collar's lobes",
    "BP-71:post-inserts": "4 x McMaster 94459A120 M2 heat-set inserts in the head base's posts",
    "BP-72:ball-plungers": "3 x McMaster 85015A46 ball-nose spring plungers (detent and set-once down-stop)",
    "M-X10:practice-block": "practice block for the inserts and the plunger thread (ordered 2)",
    "M-G03:button": "sealed black TPU button insert with its own retaining bead (replaces the button cap)",
    "M-G06:light-tray": "white PETG light tray: baffles, perforated floor sheet 0.4 with pads (replaces the light arcs)",
    "M-G08:window-segments": "three white PETG window segments forming the lit chamfer",
    "M-G09:latch-bolt": "sliding bolt that holds the cap, released through the pinhole",
    "BP-59:tray-screws": "4 x McMaster 92125A052 M2 x 6 flat head through the tray and the board into the post inserts",
    "BP-56:sponge-disc": "closed-cell silicone sponge disc under the head floor (replaces the aerogel disc, brief 10.16 item 1)",
}
R4_DELETED = {   # parts the r4 model no longer holds: their files are removed from out/ and from the order tree
    "M-C04:filter-frame": "replaced by the printed cartridge frame M-C10 [brief 10.29]",
    "G7:frame-band": "replaced by the lip G11 [brief 10.29]",
    "G8:carbon-wrap": "deleted with the carbon plug [brief 10.29]",
    "BP-06:carbon-plug": "replaced by the honeycomb disc BP-06 carbon-honeycomb [brief 10.34 item 5]",
    "M-X04a:coring-base": "carbon coring jig of r3, deleted (the honeycomb comes cut to size) [HANDOVER_cart 7]",
    "M-X04b:coring-guide": "carbon coring jig of r3, deleted [HANDOVER_cart 7]",
    "M-F02:inlet-sleeve": "replaced by the turned pilot sleeve M-F02 pilot-sleeve [brief 10.32 item 5]",
    "BP-42:seal-ring": "the sponge seal of the inlet sleeve, deleted with it [HANDOVER_joint 5]",
    "BP-18:column-nuts": "nuts replaced by heat-set inserts BP-70 [brief 10.18 item 3]",
    "BP-18:collar-nuts": "nuts replaced by heat-set inserts BP-70 [brief 10.18 item 3]",
    "M-G03:button-cap": "replaced by the TPU button M-G03 button [brief 10.31 item 3]",
    "M-G06:light-arcs": "replaced by the light tray M-G06 and the window segments M-G08 [brief 10.31 item 8]",
    "BP-59:cap-screws": "the cap is held by its twist-lock and bolt: no screws [brief 10.19 item 1]",
    "BP-59:post-nuts": "nuts replaced by the M2 inserts BP-71 [brief 10.18 item 3]",
    "BP-56:aerogel-disc": "no aerogel near food [brief 10.16 item 1]",
}


def rev(pn, name):
    k = "%s:%s" % (pn, name)
    if k in R4_CHANGED or k in R4_NEW:
        return "r4"
    return "r3" if k in R3_CHANGED or k in R3_NEW else "r2"


def rev_of_pn(pn):
    """The newest revision among the parts of one number (drawings and order sheets are per number)."""
    if any(k.split(":")[0] == pn for k in list(R4_CHANGED) + list(R4_NEW)):
        return "r4"
    keys = [k for k in list(R3_CHANGED) + list(R3_NEW) if k.split(":")[0] == pn]
    return "r3" if keys else "r2"


def step_name(pn, name, variant=None):
    v = ("_" + variant) if variant and variant != "nominal" else ""
    return "P1_%s_%s%s_%s.step" % (pn.replace("/", "-"), name.replace("/", "-"), v, rev(pn, name))


def drawing_name(pn, name, ext="pdf"):
    return "P1_%s_%s_%s.%s" % (pn, name, rev(pn, name), ext)


_FILE = re.compile(r"P1_(?P<pn>[A-Z0-9][A-Za-z0-9()\-]*?)_(?P<name>[A-Za-z0-9][A-Za-z0-9\-.]*?)(?P<var>_[a-z0-9\-.]+)?_r[234]\.(?P<ext>step|pdf|dxf)")


def fix_names(text):
    """Every 'P1_<pn>_<name>[_<variant>]_r2|r3|r4.<ext>' in a text gets the revision of its part (order sheets, notes)."""
    def sub(m):
        pn, name, var, ext = m.group("pn"), m.group("name"), m.group("var") or "", m.group("ext")
        return "P1_%s_%s%s_%s.%s" % (pn, name, var, rev(pn, name), ext)
    return _FILE.sub(sub, text)


REPLACED_ALL = dict(REPLACED, **R4_DELETED)       # every part whose files must not be in out/ any more

if __name__ == "__main__":
    for k, v in list(R3_CHANGED.items()) + list(R3_NEW.items()):
        print("r3  %-28s %s" % (k, v))
    for k, v in REPLACED.items():
        print("--  %-28s %s" % (k, v))
    for k, v in R4_CHANGED.items():
        print("r4  changed %-28s %s" % (k, v))
    for k, v in R4_NEW.items():
        print("r4  new     %-28s %s" % (k, v))
    for k, v in R4_DELETED.items():
        print("r4  deleted %-28s %s" % (k, v))
    for t in ("out/step/P1_M-G07_usb-cover-open_open_r2.step", "drawings/P1_M-D02_seat-ring_r2.pdf", "P1_M-F01_inlet-guard_r2.dxf",
              "P1_BP-50(lid)_lock-screw_r2.step", "P1_S2b_seat-shim-0.8_shim_r2.step", "P1_M-X03C_template-C_r2.dxf"):
        print(t, "->", fix_names(t))
