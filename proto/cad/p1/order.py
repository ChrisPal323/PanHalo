"""PanHalo P1 - one order sheet per made part (order/<pn>_<name>.md) and the index order/README.md.

    python3 order.py

Each sheet: service, process, material, colour, finish, quantity with spares, the files to upload, the remarks text to
paste, and what to look at on arrival BY EYE AND RULER ONLY (brief 10.12 item 5: no calipers, gauges, feelers or scales;
a trial fit by hand is allowed). The quantities here are the ones on the drawings' title blocks.

Supplier of the made parts: PCBWay (founder's instruction of 1 Dec 2026; brief 10.50). Service, process, material, colour and finish are
written in the words PCBWay's own pages use (proto/research/R14_pcbway.md: read in search results, pages not opened; the order form
itself not seen, so the form's wording is UNCONFIRMED). Only the supplier changed: no process, material, number or tolerance of the design.
"""
import os

import revision

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "order")

REMARK_AL = ("Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: %s. "
             "Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at "
             "tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP.")
REMARK_MJF = ("MJF, HP-PA-12 (not SLS, not a glass-filled grade), colour black by DYEING (immersion dye). If you do not dye MJF parts: deliver them in natural grey "
              "and say so in the quote. Please do NOT spray-paint in any case: the fits, ribs and slits need bare nylon. "
              "Standard finish as printed (no polishing, no painting). "
              "Keep every hole and slot open as modelled; do not add drain holes; do not fill small gaps.")
REMARK_SHEET = "Laser cut to +-0.1 if you can hold it (+-0.2 is accepted), deburr all edges. Flat part, no countersinks, no bends%s. Material and thickness as listed."
REMARK_SS = ("Stainless steel 304 (SUS304), no finish (as machined, clean, deburred; no plating, no blasting). Untoleranced sizes ISO "
             "2768-m; length +-0.05 as drawn. Plain bore, no thread.")
GATE_MOTOR = ("Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal "
              "pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004.")
GATE_LIGHT = ("Order only after the phone-torch bench test with the home-printed light tray and window segments has passed "
              "(brief 10.31 item 8; docs/r4/R4_head_light_port.md A6).")
GATE_G3 = "Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before."

PRINT3D, CNC, SHEET, GLASS = "PCBWay 3D printing", "PCBWay CNC machining", "PCBWay sheet metal", "pan-lid glass factory (quote request)"
FIN_AL = "Anodized, Type II, NO bead blasting (not 'bead blast anodized')"
BLACK_PA12 = "black, dyed; if dyeing is not offered: natural grey (never spray paint)"
CONFIRM = {   # how the PCBWay words of a sheet were confirmed (proto/research/R14_pcbway.md)
    PRINT3D: "PCBWay's page words (MJF, HP-PA-12, FDM, TPU) read in search results, pages not opened; the order form not seen: UNCONFIRMED "
             "(proto/research/R14_pcbway.md). A dyed black for MJF was NOT seen on PCBWay's pages (only 'dark black (spray paint)'): "
             "`proto/order/ORDER_GUIDE.md` section 2 says what to do.",
    CNC: "PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search "
         "results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win "
         "over the drawing, so choose the finish and the threads on the form itself.",
    SHEET: "PCBWay's page words (Laser cutting, Bending, Aluminum 5052, Stainless steel 304) read in search results, pages not opened; "
           "the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md).",
}

# pn, name, title, service, process, material, colour, finish, qty (with spares), files, remarks, arrival, gate
PARTS = [
    ("M-D01", "glass-dome", "Glass dome dia 281, 3.0 mm tempered, centre hole 92.0", GLASS, "factory mould, tempered", "soda-lime glass, tempered",
     "clear", "edge ground, flat within 0.5", "per the quote request (samples first)", ["docs/P1_glass_dome_RFQ.md", "out/step/P1_M-D01_glass-dome_r2.step"],
     "Use the quote request text in proto/docs/P1_glass_dome_RFQ.md as it stands (section confirmed in writing before samples).",
     ["Look: no chips at the edge or at the hole; no scratches across the middle.", "Ruler: diameter 280 to 282 across the rim; hole about 92 across.",
      "Try: the hub's sleeve goes through the hole by hand."], ""),
    ("M-D02", "seat-ring", "Seat ring: web 1.2, gland wall and outer wall (one closed band dia 304), 12 pockets, 12 bays with pads and stop webs between them, 12 holes dia 3.4 countersunk from below (no thread)", CNC,
     "CNC milling, two set-ups", "Aluminum 6061-T651 (stock: plate 340 x 340 x 12)",
     "Clear", FIN_AL, 2, ["out/step/P1_M-D02_seat-ring_r2.step", "drawings/P1_M-D02_seat-ring_r2.pdf"],
     REMARK_AL % "clear" + " NO THREADS in this part (drawing issue C, R4_rim rev B). 12 x dia 3.4 +0.1/0 THRU on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, "
     "each within dia 0.05 of its true position, same set-up as the channel and the 12 bays; 12 x countersink 90 +-1 deg to dia 6.8 +0.1/0 from the "
     "underside, each concentric with its hole within 0.05 (pick the part up on the holes after turning it over). Channel faces dia 291.00 and "
     "dia 301.60, each +-0.05, concentric with the outside dia 304.00 within 0.05. 12 bays: floor (pad) 1.25 0/-0.10 above the web top, round end "
     "R2.65 centred 1.10 before each hole, TOP EDGES OF EACH BAY 0.5 x 45 +0.1/0; 12 stop webs 2.5 +-0.2, the bay face's top edge 0.7 x 45 +0.1/0 "
     "at its middle, running out to the bay's 0.5 at 80 deg either side. Deburr: break the pad steps and the hole mouths on the pads 0.1 to 0.2. "
     "This part and M-D05 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send "
     "the values with the parts); before shipping, M-D05 must drop into the channel with its 12 bosses and turn to the stop. Please add one "
     "anodised offcut about 40 x 40 from the same batch. Web 1.2 over dia 329: please confirm before machining. "
     "Underside flat within 0.3 when pressed down (ISO 10579-NR). Two walls 1.2 thick x 8.48 high with 12 pockets 5.3 wide between them "
     "(ends R2.65, cutter dia 5 or less): please confirm. The tops of both walls and of the 12 stop webs are ONE plane, 8.48 +-0.05 above the web. "
     "Band outside dia 304.00 +-0.05: it must be flush with the top ring M-D05. The 12 breather slots 3.0 x 0.3 across the outer wall's top are "
     "intended: please keep them (drawing issue C, round r4, 30 Nov 2026).",
     ["Look: bright satin anodise, not grey-blasted; web not bent or dished. The band is closed all round on the outside: no posts, no openings, "
      "only 12 small breather slots (3 mm wide) at its top edge. Root to the brim rounded, brim edge rounded.",
      "Ruler: outside about 329 across; the band about 304 across and 8.5 high above the brim.",
      "Try (dry fit, R4_rim 6.1 checks 4 to 8): top ring M-D05 face down on a towel, lower this ring onto it walls down, turn it clockwise until it "
      "stops; fit the twelve flat-head screws 92125A128 by hand: each runs in freely and ends in the middle of its countersink; a strip of printer "
      "paper does not enter the joint line; the long edge of a bank card laid over each head does not rock and shows no light."], GATE_G3),
    ("M-D05", "top-ring", "Rim top ring: bore dia 278.0, outside dia 304.00 flush with the seat ring's band, unbroken top face, 12 stadium bosses with blind M3-6H underneath", CNC, "CNC milling",
     "Aluminum 6061-T651 (stock: plate 320 x 320 x 10)", "Clear",
     FIN_AL, 2, ["out/step/P1_M-D05_top-ring_r2.step", "drawings/P1_M-D05_top-ring_r2.pdf"],
     REMARK_AL % "clear" + " TOP FACE IS THE SEEN FACE: no holes, no marks, no witness of the blind holes below; even finish Ra 1.6 (drawing issue C, "
     "R4_rim rev B). 12 bosses underneath, slot shape 4.80 0/-0.05 x 7.00 +-0.10, round ends R2.40, 7.00 0/-0.10 high, on dia 296.30 +-0.05 at "
     "15 deg + 12 x 30 deg, each within dia 0.05, ROOT RADIUS R0.5 +0.1/0 ALL ROUND, end chamfer 0.3 x 45. 12 x M3-6H blind at the centre of each "
     "boss: FULL THREAD 6.5 MIN; tap drill dia 2.5 118 deg, its full diameter 0.30 MAX past the plate's underside, or flat-bottomed dia 2.5 0.90 MAX; "
     "0.85 MIN of solid metal under the top face; thread mill or bottoming tap, TAPER AND PLUG TAPS NOT ACCEPTABLE; lead-in 0.4 x 45; please confirm "
     "the method in the quote, and that the least wall of 0.80 round the thread (boss 4.75, thread major dia 3.10) is fine. This part and M-D02 "
     "are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values). Rinse the blind holes after anodising; gauge the threads after anodising: an M3 x 8 flat-head screw runs in by hand "
     "until its head touches the boss end, at every boss. Outside dia 304.00 +-0.05: flush with the band of the seat ring M-D02; lower outer edge "
     "0.3 x 45. Rough both faces before finishing either.",
     ["Look: flat, no blasting; the top face has no hole, no mark, no dimple over the twelve bosses; a small even chamfer on the lower outer edge.",
      "Ruler: bore about 278, outside about 304; bosses about 7 high.",
      "Try: one rim screw 92125A128 (only this flat-head screw) runs by hand into each of the twelve bosses until its head touches the boss end; a gap "
      "under the head means a short thread: the part goes back. A stiff screw: run it in and out twice with a trace of grease BP-51; never force it. "
      "On the seat ring M-D02 its outside is level with the band's all round (fingernail across the joint)."], GATE_G3),
    ("M-H01", "hub", "Hub (r4): flange with 3 solid twist-lock blocks (lugs 3.0 thick, ball ramps, detent flanks), sleeve with the M87.6 x 1.5 thread, "
     "12 lock notches, well rim turned to dia 72.50 (pilot register)", CNC, "CNC turning and 3-axis milling (thread milled; dia 6 ball-nose for the R3.0 rounds)",
     "Aluminum 6061-T6 (stock: bar dia 120 x 17)", "Black", FIN_AL, 2, ["out/step/P1_M-H01_hub_r2.step", "drawings/P1_M-H01_hub_r2.pdf"],
     REMARK_AL % "black" + " THE STEP FILE IS THE ORDER FILE (r4): every edge and round as modelled. Custom thread M87.6 x 1.5 external 6g, pitch "
     "diameter reduced by 0.10 before anodising (see drawing); please confirm you can thread-mill it. Fitted pair with M-H02: the nut must run on by "
     "hand over the full thread after anodising. Critical: three lugs 3.00 +-0.05 thick, their undersides 1.60 +-0.05 above the hub top (z 3.70); "
     "register dia 72.50 0/-0.05 concentric with the thread within 0.05; ball track r 46.3-48.9 Ra 0.8; detent flank 15 +-1 deg. The R3.0 rounds at "
     "the blocks' feet are what a dia 6 ball-nose leaves; all other inside corners R0.5 or more; lug flank edges R0.3. The six windows between the "
     "ribs have corner radius R1.5 (cutter dia 3 or less, 10.7 deep). The spring groove under the flange is turned from below with a face-grooving "
     "tool. Please confirm in the quote that you can hold the lug thickness and the register.",
     ["Look: black anodise, thread clean and unbruised, 12 notches deburred; three solid blocks (one wider: the key at 90 deg), each with a lug, "
      "a sloping ramp and a small detent flank on its top; rounded feet; no burr on the lugs' edges.",
      "Ruler: lugs about 3 thick, about 117 across the lug ends.",
      "Try: the nut M-H02 runs on by hand over the whole thread; the pilot sleeve M-F02 slides over the turned well rim with no shake you can feel."], GATE_G3),
    ("M-H02", "clamp-nut", "Clamp nut: M87.6 x 1.5 internal, 3 L-slots, 3 lumps M3, 6 posts", CNC, "CNC turning, milling from below, keyseat cutter",
     "Aluminum 6061-T6 (stock: bar)", "Black", FIN_AL, 2, ["out/step/P1_M-H02_clamp-nut_r2.step", "drawings/P1_M-H02_clamp-nut_r2.pdf"],
     REMARK_AL % "black" + " Custom thread M87.6 x 1.5 internal 6H plus 0.10 (see drawing). The three L-slots are modelled as the cutters leave them: "
     "entry legs with an R1.1 end mill from below, horizontal legs and the dip with a dia 6 x 1.6 keyseat cutter through the entry legs (cutter axis "
     "on r 33.60; the passes are in the drawing's table; slot ends are the cutter's own R3): please confirm, and do not square the ends. "
     "3 x M3-6H in the lumps from below, to the depth drawn (drawing issue B, 29 Nov 2026).",
     ["Look: three L-slots open and deburred; six posts straight; three sight notches on the lip.",
      "Try: runs onto the hub by hand; the M3 x 6 set screw runs into each lump by hand."], GATE_G3),
    ("M-C01", "cap", "Cartridge cap with chimney (1.0 x 30 deg lead-in on its top outer edge), 3 ears, 3 plug stops, cord groove, 3 keys, engraved marks and LOCK", CNC,
     "CNC turning and milling, four set-ups", "Aluminum 6061-T6 (stock: bar dia 155 x 40, or plate)", "Black", FIN_AL, 2,
     ["out/step/P1_M-C01_cap_r2.step", "drawings/P1_M-C01_cap_r2.pdf"],
     REMARK_AL % "black" + " Engraving (3 lines, LOCK, arrow): single passes of a dia 0.5 cutter, 0.3 deep, before anodising; the cutter paths "
     "are in the STEP. Round r4 (drawing issue C, 30 Nov 2026): chimney top outer edge chamfer 1.0 along the axis x 30 deg to the axis; chimney "
     "bore dia 67.50 +0.10/0, turned in the same set-up as the chimney's outside dia 70.50 0/-0.05; body outer face under the flat dia 143.0 +-0.05 "
     "(R0.5 to the pad ledge). Thin ring, intended: the roof over the cartridge is 0.60 thick (between the flat z -20.4 and the roof z -21.0, r 68.55 "
     "to 69.2): please confirm you can turn it.",
     ["Look: three ears and three keys present; three engraved lines, and beside the line at 180 deg the word LOCK with an arrow, on the flat ring "
      "outside where the nut's lip will be. Fill the lines, the word and the arrow with a white paint marker or nail varnish and wipe the face: "
      "black on black they hardly show through the glass.", "Ruler: skirt about 146 across.",
      "Look (r4): a narrow bright-edged bevel all round the chimney's top outer edge (the drum's pilot sleeve finds it).",
      "Try: the chimney slides into the hub's well; in the bare nut the ears drop into the detent and the three lines meet the nut's three notches."], GATE_G3),
    ("M-C02", "nozzle-ring", "Nozzle ring 2.0 mm, acetal, 12 ribs", CNC, "CNC turning and milling (plastic)", "POM-C (acetal copolymer); plain 'POM' is accepted if the form has no POM-C",
     "black (or natural)", "as machined (no finish)", 2, ["out/step/P1_M-C02_nozzle-ring_r2.step", "drawings/P1_M-C02_nozzle-ring_r2.pdf"],
     "Material POM-C (acetal copolymer). Rib height above the lip crest 2.00 +-0.05 on all 12 ribs: please include it in an inspection report if "
     "you offer one. Thin section, intended: the lip's root is 1.13 mm thick (the nose tip thinner); the nose is the nozzle's exit edge: machine it as "
     "drawn, do not thicken it, confirm you can hold it. Untoleranced sizes ISO 2768-m.",
     ["Look: 12 ribs all the same, lip edge unbroken all round; read the inspection report's rib heights (2.00 +-0.05).",
      "Try: it snaps over the cap's land and turns freely."], GATE_G3),
    # M-C04 filter frame: DELETED in round r4 (R4_cartridge.md rev B; brief 10.29): replaced by the printed cartridge frame M-C10 below.
    ("M-K01", "basket", "Basket: cone with 116 slots, bead arcs, key notches, turned hook band on the rim (r4)", CNC, "CNC turning, slots milled from above", "Aluminum 6061-T6",
     "Clear", FIN_AL, 2, ["out/step/P1_M-K01_basket_r2.step", "drawings/P1_M-K01_basket_r2.pdf"],
     REMARK_AL % "clear" + " Round r4 (drawing issue C, 30 Nov 2026): a hook band on the rim's outside, dia 150.60 0/-0.1, 2.0 wide (z -25.2 to "
     "-27.2), turned in the same set-up as the rim; upper edge broken 0.1, lower edge 0.2. Nothing else changes.",
     ["Look: 116 slots all open and even; three bead arcs; three key notches; a narrow raised band round the outside of the rim, 3 mm under its top.",
      "Ruler: about 149 across (151 over the band).", "Try: a fingernail catches under the band's upper edge."], ""),
    ("M-C10", "cartridge-frame", "Replacement filter cartridge frame: ring with flange, lip ribs, three webs and spokes, cup with floor grid, two hook tabs",
     PRINT3D, "MJF", "HP-PA-12 (never the glass-filled 'HP PA12 40% GF')", "natural grey, UNDYED, not painted", "as printed", 4,
     ["out/step/P1_M-C10_cartridge-frame_r2.step"],
     "MJF HP-PA-12, natural grey, NOT dyed and NOT painted (it is near food; brief 10.29 item 10); standard finish as printed (no polishing, no painting, no coating). "
     "Keep every slot and opening open as modelled (cup floor grid, notches, the 0.9 lip groove); do not add drain holes. Tolerance +-0.3 as standard "
     "(round r4, R4_cartridge.md rev B, 30 Nov 2026). Quantity 4: three cartridges and one to practise on.",
     ["Look: one piece; three spokes and the cup whole; the two hook tabs whole, their edges rounded; the lip groove open all round.",
      "Try: it lies on the basket's ledge inside the basket without touching the wall; the cup enters the cap's chimney from below."], ""),
    ("M-C11", "cartridge-top-grid", "Cartridge top grid dia 64.0 x 1.2: rings, hub, three bars, three tabs (bonded on the cup when the cartridge is made)",
     PRINT3D, "MJF", "HP-PA-12 (never the glass-filled 'HP PA12 40% GF')", "natural grey, UNDYED, not painted", "as printed", 4, ["out/step/P1_M-C11_cartridge-top-grid_r2.step"],
     "MJF HP-PA-12, natural grey, NOT dyed and NOT painted; as printed. Small flat part 64 x 64 x 1.2: keep it flat (lay it flat in the build). Order together with "
     "M-C10 (round r4, 30 Nov 2026).",
     ["Look: flat (lies on the table without rocking); three tabs whole.", "Try: it drops into the top of M-C10's cup with its tabs in the three notches."], ""),
    ("M-X01", "disc-guide", "Filter-disc cutting guide (assembly aid): disc dia 134 x 3, three notches 9 x 3 with arc bottoms, two sight grooves",
     "home print (FDM): not ordered", "FDM, any 0.4 nozzle printer", "PLA or PETG", "any", "as printed", 1, ["out/step/P1_M-X01_disc-guide_r2.step"],
     "Not ordered: print it at home, flat on the bed, grooves up; 0.2 layers, 3 walls, 20 % infill (est.). Round r4: replaces the r3 laser-cut "
     "aluminium guide dia 138.", ["Ruler: 134 across; three notches 9 wide."], ""),
    ("M-X08", "lip-template", "Lip template (assembly aid): ring 134.0 / 140.5 x 3 for cutting the lip seal G11", "home print (FDM): not ordered",
     "FDM, any 0.4 nozzle printer", "PLA or PETG", "any", "as printed", 1, ["out/step/P1_M-X08_lip-template_r2.step"],
     "Not ordered: print it at home, flat; 0.2 layers, 3 walls (est.). The knife runs round both edges on the 0.8 silicone sheet.",
     ["Ruler: 140.5 outside, 134 inside."], ""),
    ("M-X09", "potting-stand", "Potting stand (assembly aid): tube r 67.3 to 68.3, 32 tall, on a base dia 160: carries the frame by its ring while the pack is potted",
     "home print (FDM): not ordered", "FDM, any 0.4 nozzle printer", "PLA or PETG", "any", "as printed", 1, ["out/step/P1_M-X09_potting-stand_r2.step"],
     "Not ordered: print it at home, base on the bed; 0.2 layers, 3 walls, 15 % infill (est.).",
     ["Try: the frame M-C10 stands on the tube upside down on its ring's top face; the cup and spokes are free inside."], ""),
    ("M-T02", "hat", "Hat: motor pocket, 3 posts M3 blind, lead slot (one file, published motor height)", CNC, "CNC turning and milling",
     "Aluminum 6061-T6 (stock: bar dia 55)", "Black", FIN_AL + "; seat, post tops and threads masked (drawing)", 2,
     ["out/step/P1_M-T02_hat_r2.step", "drawings/P1_M-T02_hat_r2.pdf"],
     REMARK_AL % "black" + " Mask before anodising: motor seat, post tops, all threads. 3 x M3-6H BLIND: tap drill 2.5 flat-bottomed 4.2 deep, full thread "
     "3.7 deep; 0.9 of metal must stay under the hole (do not drill through the flange) (drawing issue B, 29 Nov 2026).",
     ["Look: three posts with clean threads; motor seat bare (masked); lead slot open.", "Try: the motor sits in the pocket and the four M2 x 4 screws "
      "draw it up; an M3 x 5 runs into each post by hand."], GATE_MOTOR),
    ("M-FW03", "hub-cup", "Hub cup: bore 1.50 H7, flange with 3 x M2 through", CNC, "CNC turning and milling", "Aluminum 6061-T6 (stock: bar dia 40)", "Black",
     FIN_AL + "; bore and threads masked (drawing)", 2, ["out/step/P1_M-FW03_hub-cup_r2.step", "drawings/P1_M-FW03_hub-cup_r2.pdf"],
     REMARK_AL % "black" + " Black so that no bright metal shows through the exhaust seam (drawing issue B, 29 Nov 2026). The recess dia 9 x 0.3 in the "
     "floor's top reaches the bore (no thin collar): the H7 length is the 0.9 of floor under it. Webs of 0.65 between the bore and the two dia 2.2 "
     "holes are intended (motor maker's screw spacing 5.0 and shaft 1.5). Mask the dia 1.50 H7 bore and the M2 threads. M2 tapping is required: if PCBWay does not tap M2, do not order this part and tell the lead (an M2 nut does not fit under the flange: its flat meets the cup wall at r 15.0) [REVIEW R-6].",
     ["Look: bore clean and round; six vents open.", "Try: it slides onto the motor's shaft stub and sits flat on the bell face."], GATE_MOTOR),
    ("M-FW05", "clamp-ring", "Wheel clamp ring with 3 solid pins and 3 countersinks", CNC, "CNC milling", "Aluminum 6061-T6 (stock: plate 2 mm or bar)",
     "Black", FIN_AL, 2, ["out/step/P1_M-FW05_clamp-ring_r2.step", "drawings/P1_M-FW05_clamp-ring_r2.pdf"],
     REMARK_AL % "black" + " Bore dia 28.4. The countersinks leave a 0.3 land to the outside edge: intended, please do not change (drawing issue B, 29 Nov 2026).",
     ["Look: three pins under the ring, three countersinks on top; flat on the table.", "Try: the pins drop into the wheel's notches."], ""),
    ("M-S01", "column-sleeve", "Column sleeve (r4, flanged): barrel dia 5.00 0/-0.05 x 2.90, flange dia 6.6 x 0.80, bore 3.2, overall 3.70 +-0.03", CNC,
     "CNC turning", "Stainless steel 304 (SUS304, A2)", "none (bare metal)",
     "none (as machined)", 6, ["out/step/P1_M-S01_column-sleeve_r2.step", "drawings/P1_M-S01_column-sleeve_r2.pdf"], REMARK_SS +
     " Barrel dia 5.00 0/-0.05, flange 0.80 +-0.03 thick, overall length 3.70 +-0.03, both ends square to the bore. Six ordered, four used.",
     ["Look: a short flanged tube, ends square and free of burrs; six pieces the same.", "Ruler: about 3.7 long, about 5 across the barrel.",
      "Try: an M3 screw passes through the bore; pressed into the lower drum's column hole it is held by the three ribs (it does not drop out)."], ""),
    ("M-S02", "floor-spacer", "Head-floor spacer dia 5.0 x 2.95, bore 3.2", CNC, "CNC turning", "Stainless steel 304 (SUS304, A2)", "none (bare metal)",
     "none (as machined)", 6, ["out/step/P1_M-S02_floor-spacer_r2.step", "drawings/P1_M-S02_floor-spacer_r2.pdf"], REMARK_SS,
     ["Look: ends flat and free of burrs; six pieces the same.", "Ruler: about 3 long, about 5 across.",
      "Try: it drops into a head-floor boss and sits just below the boss top (run a fingernail across: you feel the boss edge, not the spacer)."], ""),
    ("M-FW01", "lower-drum", "Lower drum (r4): skirt, deck, bellmouth, ring beam, 3 claws (feet 3.0, stop blocks, thick walls), 3 plunger bosses, "
     "3 catches, guard recess, 4 column stubs with ribbed barrel holes", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12,
     "as printed", 2, ["out/step/P1_M-FW01_lower-drum_r2.step"], REMARK_MJF + " The three foot top faces (inside the skirt, under the claws) are "
     "functional: no support marks, no filler, please keep them flat. Holes dia 3.5 and dia 5.6 and the pockets dia 7.0 free of powder; the small "
     "ribs inside the dia 5.6 holes are intended (crush ribs): please do not remove or sand them.",
     ["Look: three claws inside the skirt, each with a flat foot, a solid stop block and a thick wall; three plunger bosses with their holes open; "
      "three small catches near the centre; four column holes with three thin ribs each; the lower seam lip rounded and unbroken all round.",
      "Ruler: about 123 across.", "Try: a column sleeve M-S01 pressed into each hole is held by the ribs."], ""),
    ("M-F02", "pilot-sleeve", "Pilot sleeve (r4, turned): bore dia 72.60 +0.05/0, flange with a 0.8 rim, 3 notches", CNC, "CNC turning and milling (three notches)",
     "Aluminum 6061-T6 (stock: bar)", "Black", FIN_AL, 2, ["out/step/P1_M-F02_pilot-sleeve_r2.step", "drawings/P1_M-F02_pilot-sleeve_r2.pdf"],
     REMARK_AL % "black" + " Bore dia 72.60 +0.05/0 Ra 1.6, dimensions after anodising, concentric with the flange within 0.05; walls 0.80 "
     "(skirt over the bore and the rim): please confirm you can hold them. Three notches 6.6 wide to r 38.0 with R1.0 inside corners. Two ordered.",
     ["Look: a thin black ring with a flange, a low rim on the flange and three notches; bore smooth.", "Ruler: about 79 across the flange.",
      "Try: it slides over the hub's turned well rim with no shake you can feel."], ""),
    ("M-F04", "plunger-plugs", "Plunger plugs (r4, new): pin dia 3.4 with 3 crush ribs to dia 4.2, head dia 5.2 x 1.0", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12,
     "as printed", 6, ["out/step/P1_M-F04_plunger-plugs_r2.step"], REMARK_MJF + " Small parts (six pieces): the three ribs on each pin are intended.",
     ["Look: six small black plugs, each a disc with a short ribbed pin.", "Try: one presses into a plunger hole of the lower drum and needs a pick to come out."], ""),
    ("M-F05", "screw-caps", "Screw caps (r4, new): disc dia 6.6 x 1.0 with three crush ribs to dia 7.4 and a chamfer groove for a knife tip; they close "
     "the four column screw pockets under the lower drum's deck (brief 10.37 item 10, 10.42 item 2)", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12, "as printed", 8,
     ["out/step/P1_M-F05_screw-caps_r2.step"], REMARK_MJF + " Small parts (eight pieces, one file holds one cap): the three ribs on the rim are "
     "intended (press fit): please do not remove or sand them. The flat face is the seen face (under the deck): no support marks on it.",
     ["Look: eight small black discs, each with three thin ribs on its rim and a small groove at its edge.",
      "Try (after the column screws are in): one presses into a column pocket of the lower drum with a thumb, sits flush with the deck's underside "
      "(a fingernail across it feels no step) and does not fall out when the drum is turned over; a knife tip in the groove lifts it out."], ""),
    ("M-X10", "practice-block", "Practice block (r4, new): 20 x 15 x 10 with 2 M3 and 2 M2 insert holes and a plunger hole", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12,
     "as printed", 2, ["out/step/P1_M-X10_practice-block_r2.step"], REMARK_MJF + " Print with the drum parts; holes free of powder.",
     ["Look: a small block with four blind holes on top and one through hole.", "Try: first M3 and M2 heat-set inserts set with the soldering iron; "
      "one ball plunger screwed into the through hole with a flat screwdriver."], ""),
    ("M-T01", "drum-top", "Drum top (r4) with one clean round neck dia 70.4 (hollow: a groove open at the top and 4 solid blocks with holes for M3 "
     "heat-set inserts), 4 round columns with insert holes, pilasters; engraved LOCK and arrow", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12,
     "as printed", 2, ["out/step/P1_M-T01_drum-top_r2.step"], REMARK_MJF + " Eight blind holes dia 4.0 x 5.0 (four in the column ends, four from the "
     "neck's top) for heat-set inserts: free of powder, please do not ream. The groove in the neck's top (5 wide, 9.4 deep) and the "
     "short tunnels under the four blocks are meant: please clear all powder from them. LOCK and the arrow are engraved 0.45 deep: please keep them.",
     ["Look: top skin smooth and unbroken; LOCK and the arrow engraved, reading the right way from the side opposite the USB port; no other "
      "mark; the neck one plain round cylinder, the same all round, with a groove in its top and four solid blocks round the four holes; "
      "no powder left in the groove or under the blocks; four round columns underneath, each with a clean hole in its end; "
      "three crush ribs in the opening.",
      "Try: a heat-set insert 94459A130 sits loosely on each of the eight holes before it is set (it must not drop in). If the paint marker is "
      "to hand, fill LOCK and the arrow and wipe the face."], ""),
    ("M-FW02", "wheel", "Fan wheel: 11 backward-curved blades with shroud", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12, "as printed (printed on its back plate)", 2,
     ["out/step/P1_M-FW02_wheel_r2.step"], REMARK_MJF + " Print standing on its back plate. Thin blades 1.2: please do not remove or thicken.",
     ["Look: 11 blades all whole; shroud lip round and unbroken; six notches in the hub ring.", "Ruler: about 80 across."], GATE_MOTOR),
    ("M-G01", "head-base", "Head base (hidden but for its foot): foot dia 80 x 2.0 with a 0.5 capillary groove, rim wall, four keys with coned undersides, "
     "four small crush lands behind the keys, the latch bolt's guide with its printed spring tongue, four posts with M2 insert holes, pack ribs and stops, the USB-C port's closed shroud", PRINT3D,
     "MJF", "HP-PA-12", BLACK_PA12, "as printed", "2 (1 used, 1 spare: brief 10.35 item 7)", ["out/step/P1_M-G01_head-base_r2.step"],
     REMARK_MJF + " The spring tongue (1.2 x 8 x 20) stands 0.6 from the guide block ON PURPOSE: please keep that slit open (no fused powder). "
     "The band over the USB-C socket is 0.75 thick (ruled, brief 10.31 item 9); the posts leave 0.82 of nylon beside their insert holes: please "
     "confirm you can print both. The four small lands (1.0 x 0.40) on the inner wall behind the keys press on the cap ON PURPOSE: please print "
     "them as drawn. Round r4 (R4_head rev B with the corrections of 30 Nov and 1 Dec 2026).",
     ["Look: one piece; the spring tongue moves when pushed with a toothpick and springs back; four posts with clean holes; four keys whole; "
      "the foot's groove even all round; the USB-C window clean, no fringe at its top edge; four small lands on the stepped inner wall, one after each key.",
      "Ruler: about 80 across the foot.",
      "Try: the latch bolt M-G09 drops into its guide from above and slides freely; pushed in with a finger, it springs back out to its stop."], ""),
    ("M-G09", "latch-bolt", "Latch bolt 5.0 wide x 9.5 high x 6.0 long with a stop lug under its inner end and a chamfered tip (the cap's hard stop)",
     PRINT3D, "MJF", "HP-PA-12", BLACK_PA12, "as printed", "2 (1 used, 1 spare)", ["out/step/P1_M-G09_latch-bolt_r2.step"],
     REMARK_MJF + " Small part (0.3 g): please keep its chamfers and the lug.",
     ["Look: a small block with a step under one end and a chamfer on the other.",
      "Try: it slides in the base's guide without play you can feel and without sticking (sand its two long sides on fine paper laid flat if it sticks)."], ""),
    ("M-G02", "head-cap", "Head cap: the whole visible head: top plate with the button's conical hole, 45 deg chamfer with three window slots, side wall "
     "with an even ring of raised grip ribs (0.40 proud x 0.80 wide, every 3 deg; brief 10.48 item 4), four pads with coned helical pockets, the latch pad with the bolt's slot and the dia 2.0 release pinhole, "
     "USB-C opening with strap notch and anchor recess", PRINT3D, "MJF", "HP-PA-12", BLACK_PA12, "as printed", 2, ["out/step/P1_M-G02_head-cap_r2.step"],
     REMARK_MJF + " The skin outside the four pockets and the bolt's slot is 0.8 thick ON PURPOSE (brief 10.31 item 1): please confirm you can "
     "print it. Keep the three window slots and the dia 2.0 pinhole open and the 113 grip ribs whole (0.40 mm proud, 0.80 wide: please confirm they come out crisp, not faint). The top face, the chamfer and the side wall are the "
     "product's face: please do not make them the down-skin. Round r4 (30 Nov 2026).",
     ["Look: one piece; three window slots open (light through each); the dia 2.0 pinhole in the side wall open (a paper clip passes); the four "
      "pockets inside the wall whole, none broken through to the outside; the grip ribs even all round, none broken, a plain disc round the pinhole; "
      "no button lips under the top (deleted).",
      "Ruler: about 80.8 across the ribs.",
      "Try (with the base, bolt, board and tray fitted): the cap drops on in one position only and turns 12 deg counter-clockwise, tightens "
      "in the last 2 deg (the crush lands) and the bolt clicks into its slot; locked, it does not rock sideways; the 1.3 mm hex key pushed into the pinhole lets it turn back."], GATE_LIGHT),
    ("M-G03", "button", "Button: sealed black TPU insert, face dia 12 (0.5 under the head's top), flexing ring 0.45, skirt with a retaining bead "
     "that snaps under the cap's hole", "home print (FDM), or PCBWay 3D printing (FDM, TPU 95A HF, black) if it gives an even matt face (brief 10.31 item 3)",
     "FDM TPU 95A", "TPU 95A flexible filament", "black", "as printed, the seen face smooth", "3 (one of each pad length, R4_head 5)",
     ["out/step/P1_M-G03_button_r2.step"],
     "Flexible TPU 95A, black, matt. The ring is 0.45 thick and the bead 0.4 proud ON PURPOSE: please do not thicken them.",
     ["Look: the face flat and smooth; the bead even all round under the rim.",
      "Try: pressed into the cap's hole from above it snaps in and sits 0.5 under the top (a ruler across the top does not touch it); it takes a "
      "deliberate pull with a fingernail to come out (est. 3 to 8 N); pressed, it clicks once."], ""),
    ("M-G06", "light-tray", "Light tray: white PETG on the head board: hoop, chamber walls, a baffle before each of the 18 LEDs, a perforated floor "
     "sheet 0.4 with 112 pads that stop the cap's plate, four countersunk lugs", "home print (FDM): not ordered", "FDM, any 0.4 nozzle printer",
     "PETG, white, opaque", "white", "as printed (floor sheet on the bed, no supports)", "1 (+1 spare)", ["out/step/P1_M-G06_light-tray_r2.step"],
     "Home print; see the printing notes below.",
     ["Look: one piece; every window in the floor sheet open; 112 small pads standing; the baffles whole.",
      "Try: it lies flat on the head board with nothing of the board touching it; the four M2 flat-head screws sit flush in its lugs."], ""),
    ("M-G08", "window-segments", "Three identical window segments: white PETG bars that form the lit 45 deg chamfer in the cap's three slots, with crush "
     "ribs on their ends", "home print (FDM): not ordered", "FDM, any 0.4 nozzle printer", "PETG, white, opaque", "white",
     "as printed", "6 (3 used, 3 spare)", ["out/step/P1_M-G08_window-segments_r2.step"],
     "Home print; see the printing notes below.",
     ["Look: three bars, each with two small ribs at each end.",
      "Try: each presses into a slot of the cap from inside, sits 0.1 under the chamfer's face and stays when the cap is turned over."], ""),
    ("M-G07", "usb-cover", "USB-C cover: a soft plug for the port, flush with the head's side, tethered by a strap to a flange behind the cap's wall",
     PRINT3D, "FDM (or print at home, below)", "TPU (95A HF grade), flexible", "black", "as printed", "3 (1 used, 2 spare)",
     ["out/step/P1_M-G07_usb-cover_r2.step"],
     "FDM TPU 95A, black. Print as the file lies (closed shape, the face that shows outward on the side away from the bed); no supports. "
     "Strap 0.6, flange 0.45 ON PURPOSE: please do not thicken them.",
     ["Look: stopper, tongue, strap and flange in one piece; the small scallop at the stopper's top edge.",
      "Try: pushed into the head's USB-C opening with a thumb it goes in flush and stays; a fingernail in the scallop pulls it out; it hangs below "
      "the port on its strap and a USB-C cable goes into the socket."], ""),
    ("M-F01", "inlet-guard", "Inlet guard dia 73.3 x 0.5 with 511 holes dia 2.4", SHEET, "Laser cutting", "Stainless steel 304, 0.5 mm", "none (bare metal)", "deburred (write it in the remarks)", 3,
     ["drawings/P1_M-F01_inlet-guard_r2.dxf", "drawings/P1_M-F01_inlet-guard_r2.pdf"], REMARK_SHEET % "",
     ["Look: every hole cut through, no slag; flat on the table.", "Ruler: about 73 across."], ""),
    ("M-G05", "spreader-plate", "Spreader plate: a strip 34.8 wide of a dia 72.4 disc, 0.5 thick, cut back to x -30.5 at the latch bolt's guide, "
     "with two end-stop notches", SHEET, "Laser cutting", "Aluminum 5052, 0.5 mm", "none (bare metal)", "deburred (write it in the remarks)", 2,
     ["drawings/P1_M-G05_spreader-plate_r2.dxf", "drawings/P1_M-G05_spreader-plate_r2.pdf"], REMARK_SHEET % "" + " Outside diameter 72.4 +0 / -0.2 (it must drop into a dia 72.8 pocket). Drawing issue C (round r4, 30 Nov 2026).",
     ["Look: flat; the notches clean, corners rounded; one end cut straight across where the bolt's guide stands.",
      "Try: it drops between the head base's pocket ribs, the notches round the end stops, the straight end clear of the bolt's guide."], ""),
]
HOME_PRINT = {   # brief 10.14 items 1 and 2: parts the founder may print on his own FDM printer (settings est.: a 0.4 nozzle printer)
    "M-G06": ["File: `proto/cad/p1/out/step/P1_M-G06_light-tray_r2.step` (as it prints: the floor sheet and the lugs on the bed).",
              "Material: white, opaque PETG (one spool, purchase line 30). Not PLA: the head reaches about 64 C under its rim [E-B7].",
              "Orientation: as the file lies; no supports (the walls, baffles and pads stand up from the sheet).",
              "Settings (est.): layer 0.1 mm (the sheet is 0.4: four layers); 2 walls; 100 % infill; nozzle 235-240 C, bed 80 C; slow (25 mm/s).",
              "Light: the baffles and the evenness are tuned on the first boards with this print (brief 10.35 item 3); the graded window is the first tuning print."],
    "M-G08": ["File: `proto/cad/p1/out/step/P1_M-G08_window-segments_r2.step` (one segment). Print 3, plus spares.",
              "Material: white, opaque PETG (the same spool as the tray).",
              "Orientation: lying on its long flat inner face; no supports.",
              "Settings (est.): layer 0.1 mm; 3 walls; 100 % infill; nozzle 235-240 C, bed 80 C; 25 mm/s.",
              "Fit: each segment presses into its slot from inside the cap; the two ribs at each end hold it (0.07 press). If it is loose, print at "
              "100.5 % along its length; if it will not go in, scrape the ribs with a knife. Do not glue."],
    "M-G07": ["File: `proto/cad/p1/out/step/P1_M-G07_usb-cover_r2.step` (the closed shape).",
              "Material: TPU 95A (or 85A-95A), black. A direct-drive extruder is best; a Bowden printer prints 95A slowly.",
              "Orientation: lying on its flange's flat back; no supports.",
              "Settings (est.): layer 0.15 mm; 3 walls; 100 % infill; nozzle 225-235 C, bed 50 C; 15-20 mm/s; retraction off or 0.5 mm; cooling 50 %.",
              "Fit: the stopper fills the opening by its own grip. If it falls out, print it at 101 % in x and y; if it will not go in, at 99 %.",
              "Fitting: before the head cap goes on, hold the cap upside down, lay the flange in its recess inside the wall under the USB-C opening and "
              "lead the stopper out through the opening; then put the cap on. Push the stopper in last."],
    "M-G03": ["File: `proto/cad/p1/out/step/P1_M-G03_button_r2.step` (pad bottom z 53.55; print the 53.40 and 53.70 lengths too, R4_head 5).",
              "Material: TPU 95A, black, matt.",
              "Orientation: face down on a smooth bed (the seen face is the smooth one); no supports.",
              "Settings (est.): layer 0.1 mm; 3 walls; 100 % infill; nozzle 225-235 C, bed 50 C; 15 mm/s.",
              "Fit: press it into the cap's hole from above until the bead snaps under the plate; a film of RTV108 in the seat at final assembly seals it "
              "(brief 10.40 item 2). Choose the pad length with which it clicks once and does not tick."],
}

TOOLS = [   # assembly aids of the lower lid (made, not bought; the brief puts no bought tools on the list)
    ("M-X03A", "template-A", "Template A (pan silicone S1)", SHEET, "Aluminum 5052, 1.5 mm", 1, "dxf"),
    ("M-X03B", "template-B", "Template B (seat gasket S2 and its shim ring)", SHEET, "Aluminum 5052, 1.5 mm", 1, "dxf"),
    ("M-X03C", "template-C", "Template C (hub gasket G1), a plain ring without pin holes", SHEET, "Aluminum 5052, 1.5 mm", 1, "dxf"),
    ("M-X03D", "template-D", "Template D (nut gasket G2)", SHEET, "Aluminum 5052, 1.5 mm", 1, "dxf"),
    ("M-X03E", "template-E", "Template E (mesh sleeve development)", SHEET, "Aluminum 5052, 1.5 mm", 1, "dxf"),
    ("M-X06a", "hub-spanner", "Hub spanner", SHEET, "Stainless steel 304, 2.0 mm", 1, "dxf"),
    ("M-X06b", "nut-key", "Nut key (one bend 50 deg)", SHEET, "Stainless steel 304, 2.0 mm", 1, "dxf+step"),
    ("M-X02a", "press-female", "Pleating press, female comb", PRINT3D, "HP-PA-12", 1, "step"),
    ("M-X02b", "press-male", "Pleating press, male comb", PRINT3D, "HP-PA-12", 1, "step"),
    ("M-X02c", "press-holding-comb", "Pleating press, holding comb for the cartridge frame M-C10 (r4: ring on the flange, cut-outs round the two tabs, two stencil slots)", PRINT3D, "HP-PA-12", 1, "step"),
    # M-X04a / M-X04b carbon coring jig: DELETED in round r4 (the honeycomb disc comes cut to dia 64.0 x 15.5 by its maker; brief 10.34 item 5 b).
    # M-X01 disc guide, M-X08 lip template, M-X09 potting stand: home prints, listed in PARTS above (round r4).
]


USED = {"M-S01": 4, "M-S02": 4, "M-C10": 3, "M-C11": 3, "M-F04": 3, "M-F05": 4, "M-X10": 0}   # pieces used in one lid where it is not 1
USED_TXT = {"M-C10": "3 cartridges + 1 to practise on", "M-C11": "3 cartridges + 1 to practise on", "M-X10": "practice blocks: both are used up in practice"}


def qty_text(pn, qty):
    """Quantity cell: the number with what is used and what is spare (brief 10.21, LEAD_NOTES_release item 5)."""
    if not isinstance(qty, int):
        return qty
    if pn in USED_TXT:
        return "%d (%s)" % (qty, USED_TXT[pn])
    u = USED.get(pn, 1)
    return "%d (%d used, %d spare)" % (qty, u, qty - u)


def _rev_text(pn, name):
    r = revision.rev(pn, name)
    k = "%s:%s" % (pn, name)
    if r == "r4":
        why = revision.R4_CHANGED.get(k) or revision.R4_NEW.get(k) or "changed in round r4"
        new = k in revision.R4_NEW
        return "**r4** (release of 1 Dec 2026, %s: %s)" % ("new part" if new else "changed", why)
    if r == "r3":
        why = revision.R3_CHANGED.get(k) or revision.R3_NEW.get(k)
        return "r3 (unchanged in r4; changed in release r3 of 29 Nov 2026: %s): the same r3 files" % why
    return "r2 (unchanged since release r2 of 28 Nov 2026: the same r2 files)"


def sheet(pn, name, title, service, process, material, colour, finish, qty, files, remarks, arrival, gate):
    files = [revision.fix_names(f) for f in files]
    L = ["# %s %s: order sheet" % (pn, name), "", title + ".", "",
         "| | |", "|---|---|", "| Revision | %s |" % _rev_text(pn, name),
         "| Service | %s |" % service, "| Process | %s |" % process, "| Material | %s |" % material, "| Colour | %s |" % colour,
         "| Finish | %s |" % finish, "| Quantity | %s |" % qty_text(pn, qty),
         "| Files to upload | %s |" % ", ".join("`proto/cad/p1/%s`" % f if not f.startswith("docs/") else "`proto/%s`" % f for f in files)]
    if gate:
        L.append("| Gate | %s |" % gate)
    if service in CONFIRM:
        L.append("| How these words were confirmed | %s |" % CONFIRM[service])
    L += ["", "## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)" if service in CONFIRM else "## Remarks to paste", "", "> " + remarks, "", "## On arrival (by eye and ruler only; trying parts together by hand is allowed)", ""]
    L += ["- " + a for a in arrival]
    if pn in HOME_PRINT:
        L += ["", "## Or print it at home (FDM)", ""] + ["- " + revision.fix_names(a) for a in HOME_PRINT[pn]]
    L += ["", "Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 "
          "(appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's "
          "instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`)."]
    return "\n".join(L) + "\n"


def tool_fields(pn, name, title, service, material, qty, kind):
    """The order-sheet fields of an assembly aid, in the order of a PARTS row."""
    if service == SHEET:
        files = ["drawings/P1_%s_%s_r2.dxf" % (pn, name), "drawings/P1_%s_%s_r2.pdf" % (pn, name)] + (["out/step/P1_%s_%s_r2.step" % (pn, name)] if "step" in kind else [])
        rem = REMARK_SHEET % (", except M-X06b: one bend of 50 deg at the disc's edge, inside radius 2.0 (please bend it: the assembly needs no vice)" if pn == "M-X06b" else "")
        proc, fin, col = "Laser cutting" + (" + Bending (one bend)" if pn == "M-X06b" else ""), "deburred (write it in the remarks)", "none (bare metal)"
        arr = ["Look: edges deburred, flat%s." % ("" if pn in ("M-X01", "M-X03C") else ", holes cut through"),
               "Ruler: the overall size matches the drawing's outline within about 1 mm."]
    else:
        files = ["out/step/P1_%s_%s_r2.step" % (pn, name)]
        rem, proc, fin, col = REMARK_MJF, "MJF", "as printed", BLACK_PA12
        arr = ["Look: every tooth, ridge or pin whole; no warp along the long edges (lay it on the table)."]
    return (pn, name, title + " (assembly aid)", service, proc, material, col, fin, qty, [revision.fix_names(f) for f in files], rem, arr, "")


def tool_sheet(pn, name, title, service, material, qty, kind):
    return sheet(*tool_fields(pn, name, title, service, material, qty, kind))


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith(".md"):
            os.remove(os.path.join(OUT, f))
    idx = ["# Order sheets: one per made part (release r4, 1 Dec 2026: round r4, brief 10.15 to 10.45, on the simplified design of brief 10.12)", "",
           "Rev r4 = the part changed or is new in release r4 (upload the _r4 files); r3 / r2 = unchanged since that release (its files keep their tag).", "",
           "Each sheet gives the service, process, material, colour, finish, quantity with spares, the files to upload, the remarks to paste and",
           "what to look at on arrival by eye and ruler only. Nothing is ordered before the gates of `proto/order/ORDER_GUIDE.md` are passed.",
           "Supplier of the made parts: PCBWay (founder's instruction of 1 Dec 2026, brief 10.50; it was JLC before): only the supplier changed, not the design.",
           "Boards (head board M-E01, fan board M-E02): the checked JLCPCB package (`proto/order/JLCPCB/`) or the PCBWay option (`proto/pcb/PCBWAY_ORDER.md`); you choose.", "",
           "| Part | Name | Rev | Service | Qty | Sheet |", "|---|---|---|---|---|---|"]
    n = {}
    for row in PARTS:
        fn = "%s_%s.md" % (row[0], row[1])
        open(os.path.join(OUT, fn), "w").write(sheet(*row))
        idx.append("| %s | %s | %s | %s | %s | `%s` |" % (row[0], row[1], revision.rev(row[0], row[1]), row[3], row[8], fn))
        n[row[3]] = n.get(row[3], 0) + 1
    for row in TOOLS:
        fn = "%s_%s.md" % (row[0], row[1])
        open(os.path.join(OUT, fn), "w").write(tool_sheet(*row))
        idx.append("| %s | %s (assembly aid) | %s | %s | %d | `%s` |" % (row[0], row[1], revision.rev(row[0], row[1]), row[3], row[5], fn))
        n[row[3]] = n.get(row[3], 0) + 1
    idx += ["", "Made parts by service: " + "; ".join("%s %d" % (k, v) for k, v in n.items()) + "."]
    open(os.path.join(OUT, "README.md"), "w").write("\n".join(idx) + "\n")
    print("order sheets:", sum(n.values()), n)
    return n


if __name__ == "__main__":
    main()
