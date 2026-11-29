# Work log: P1 r2 lower-lid design definition (kept current; the machine can restart)

Job: write `P1_r2_lid_group.md`, `P1_r2_lid_checks.py`, `fig/*.svg`, `P1_glass_dome_RFQ.md` (+ dome drawing).
If you are resuming: read this log, then the files named above if they exist, and continue from the last line.

## Inputs read (28 Nov, 01:35 to 02:00)
PROTO_BRIEF (all, section 10 wins), P1_architecture 1, 2, 3.4, 3.5, 3.7, 4, 5.7, 6, 7; R1 (0-3, 5, 6); R2 (3-5) + bought_parts.csv;
R4 (all); R5 (0-4, 6-8) + R5_parts.csv; PARAMS_v4.md; out_v4/checks.txt; panhalo_v4.py (glass, rim, hub, nut, cap, cartridge,
basket, deck, hooks, magnets, flow checks); V2_lead_decisions 12.2-12.6; cad/p1/DESIGN_NOTES (all), studies, lid_basket.py,
params.py (lid part), lid_hub_cart.py; pcb/hall_board/DESIGN.md; gas_exterior.md (plain words, 3, 6).
NOT present: analysis/cfd/gas/gas_interior.md, proto/docs/P1_gas_thermal.md -> interior temperatures on gas are ASSUMED (say so).

## Key facts found
- Real ground edge of a slumped lid is square to the glass (cone face), not the vertical cut of CAD V4: a 280 mm glass has its
  lowest point (inner corner) at z -67.56, not -71.07. So the stack 2.0 + 1.0 + gasket fits with almost no change of diameter.
- With the outer sphere as the factory's datum, thicker glass moves the INNER surface: cap ribs at r 74 drop 1.11 mm (4.0) / 1.34 (4.2).
- Hall board M-E03 exists (24 x 12, TMAG5231C1, element r 33.25, 4.3 mm above the magnet face; magnet N42SH 3.18 x 1.59).

## Design decisions so far (reasons in the main document)
1. Rim: ONE machined 6061 seat ring (web 1.0, wall + 12 tapped bosses) + ONE slim top ring with 12 flush M3 countersunk screws from
   above; glass edge sits on a flat gasket S2 and is held down and centred by a bought silicone tube 6 x 4 in a triangular gland;
   pan silicone S1 (2.0) bonded with RTV under the ring. Fallback: all-sheet stack with spacers (wide double ring).
2. Glass: OD 281.0 +-1.0 (V4 280.0), outer R 172, edge ground SQUARE to the glass (as cut flat), inner corner z -68.25 at 3.0 mm.
   Stack from the seat plane: S1 2.0 (-73.0..-71.0), seat-ring web 1.2 (-71.0..-69.8), S2 1.6 sheet squeezed to 1.55 (..-68.25).
3. Check script is written in pieces (P1_r2_lid_checks.py): params -> glass/rim -> hub/nut -> cartridge -> basket -> flow -> mass.
4. HUB/NUT (decided after a long search for spring room): hub M-H01 = flange + sleeve + short well (to z -7.5) + 6 ribs + 3 drum lugs
   (drum interface exactly V4). NUT M-H02 = nut + collar that rises INTO the glass hole (thread M87.2 x 1.5 on the sleeve, 3.5 to 4.3
   turns) + 6 posts (also the spanner drive) + 3 spokes + a BAYONET RING under the hub well (r 35.5-37.4, z -12..-8) with the 3 L-slots.
   Reason: the nut sits on the INNER glass surface, like the cap's ribs, so the cartridge-to-bayonet distance does not change with
   glass thickness (hub-to-cartridge would move 1.34 mm; there is no room for a spring with that travel near the chimney).
5. CARTRIDGE: cap + chimney ONE 6061 part (M-C01); ears = 3 stainless dowel pins dia 2 x 3 in the chimney wall (no Al on Al);
   NOZZLE RING M-C02 (PEEK first, POM second) carries the lip and the 12 ribs, floats on 3 pads of silicone tube 2 x 4 mm
   (the bought spring), held by 3 M3 screws; frame M-C04 (6061) pushes into the skirt on a silicone band; carbon wrapped in a band.
6. BASKET: DESIGN_NOTES section 2 kept; hangs on a 2 mm silicone cord in the skirt + bead + 3 keys; rim top lowered to z -21.5.
7. G1 1.6 mm (r 46.3-54), G2 0.8 mm (r 46.3-62), centring band 0.8 x 4 round the collar. Spanner M-X06 (2 pieces) laser cut.
8. (02:55) P1_r2_lid_checks.py is COMPLETE for sections 1-10 and passes (python3 P1_r2_lid_checks.py --json writes
   P1_r2_lid_numbers.json). Key results: tube squeeze 19-44 %; thread M87.6 x 1.5, 3.4-4.3 turns; float +-0.84 worst / +-0.31 rss
   on a 1.0 mm nominal pad squeeze; nozzle 9.13 cm2; annulus 13.01; lower lid 1,174 / 1,209 / 1,346 g (3.0 / 3.2 / 4.0 glass);
   tallest glass uses 3.4 mm (4.1 with stack tolerances) of the 5 mm height margin; food room 27.3-32.1 without shims.
NEXT: figure script (fig/), glass drawing (SVG + PDF), then the two documents.
9. (03:30) P1_r2_lid_figs.py writes fig/P1_r2_lid_section.svg, P1_r2_rim_detail.svg, P1_r2_hub_nozzle_detail.svg and the dome drawing
   fig/P1_M-D01_glass_dome.svg + .pdf. Nozzle-ring spring changed to 6 pads of silicone tube 2 x 3 mm in a cap flange over the basket rim.
NEXT: write P1_r2_lid_group.md (in pieces) and P1_glass_dome_RFQ.md.
10. (04:30) DONE: P1_r2_lid_group.md (13 sections), P1_glass_dome_RFQ.md, P1_r2_lid_checks.py (all checks pass, exit 0),
    P1_r2_lid_figs.py, fig/ (3 section sketches as SVG, dome drawing as SVG + PDF), P1_r2_lid_numbers.json.
    Not done (optional): DXF / STEP of the dome for the factory; a re-read of the interior gas study when it reports.
STEP 1 DONE
STEP 2 DONE (P1_r2_lid_checks.py r3 passes; P1_r2_lid_numbers.json written). A-04 cure chosen: wall moved out to r 144.3, S2 widened to the wall, tube lies on S2 beside the glass edge under the top ring. Nozzle spring: full 3x2 ring fails 40 N (53-79 N locked) -> six pads on an open ledge.
STEP 3 text assembled (A+B+C+D+E+F chunks -> P1_r2_lid_group.md, revision 3). Script patched after step 2: float 1.10/0.32, acetal bore as PEEK, one lock screw + sight notches, brim x2 check; still passes.
STEP 3 DONE (P1_r2_lid_group.md revision 3: sections 2, 3, 4, 10, 11, 12.3 released; 14 = revision record)
STEP 4 DONE (closing check, 28 Nov): figures regenerated and inspected; see P1_r2_lid_close_WORKLOG.md for the closing check.
