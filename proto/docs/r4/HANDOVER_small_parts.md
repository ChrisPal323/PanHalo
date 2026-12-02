# Round r4, brief 10.54 item 2: the four small head parts outsourced (job "M-small outsourced head parts", 1 December 2026, evening)

The light tray M-G06 and the three window segments M-G08 are now laser-sintered nylon 12, natural white, as sintered (process key
`SLS_PA12`). The button M-G03 and the USB cover M-G07 are now Multi Jet Fusion TPU, dyed black, drawn for 88A, the softer grade
(process key `MJF_TPU`). Their thin features were redrawn so that the supplier's process can make them. Every function is kept.

- Values: `proto/cad/p1/params_r4_head.py`, block `R4["out"]` (each line says what it replaces).
- Code: `proto/cad/p1/puck_head.py`: `tray_group`, `sheet_and_pads`, the new `sheet_polygon` and `sheet_solid`, `build_tray`,
  `build_segment`, `build_button`, `usb_cuts` (cap), `cover_parts`.
- Check rows: `r4_checks_head.py`, new rows HEAD-S1 to HEAD-S8, plus changed rows.
- Pictures: `proto/cad/p1/review/r4_png/small_*.png`.

## 1. Process rules: what the supplier states

Every figure below was read in search results only. The supplier's own pages could not be opened from this machine.

| Item | Laser sintering, nylon 12 (SLS) | Multi Jet Fusion TPU (MJF) |
|---|---|---|
| Smallest wall | 0.7 mm for PA 12 (0.6 if supported) [S1, S2] | 0.6 supported / 0.7 unsupported, European page (R15 X3-6) |
| Smallest feature | 0.5 mm, 0.75 recommended [S3, S4] | 0.51 mm, 1.02 recommended (R15 X3-6) |
| Smallest hole | 1.5 mm dia [S1] | NOT FOUND (R15 X3-8) |
| Tolerance | +-0.3 % with +-0.3 mm at the least [S4]; the US page gives +-0.015 in (0.38 mm) or +-0.002 in/in, whichever is greater [S5] | +-0.3 % with +-0.3 mm at the least (R15 X3-5) |
| Material | Nylon 12 "PA 2200", naturally white (R15 X3-9) | TPU 88A; 95A added later; dyed black offered (R15 X3-2, X3-10) |
| Stiffness used here | - | TPU 88A tensile modulus 85 MPa, typical (BASF Ultrasint TPU01 data sheet) [S6, S7] |

Sources (search results):
[S1] https://xometry.eu/en/?p=1593 ;
[S2] https://www.xometry.com/blog/tips-for-designing-custom-parts-with-sls-3d-printing ;
[S3] https://xometry.pro/en/?p=2501 ;
[S4] https://xometry.pro/en/articles/3d-printing-tolerances/ ;
[S5] https://www.xometry.com/capabilities/3d-printing-service/selective-laser-sintering/ ;
[S6] https://info.sculpteo.com/hubfs/BASF%20Materials/Extended%20TDS%20Ultrasint%20TPU%2001.pdf ;
[S7] https://www.protolabs.com/media/1022889/ultrasint-tpu01-datasheet.pdf .
Other design guides seen in the same search (other suppliers): a 0.76 mm wall for SLS PA 12 (https://www.protolabs.com/resources/design-tips/how-to-design-for-nylon-3d-printing/)
and a 0.8 mm external wall (https://stratasys.com/uk/stratasysdirect/resources/articles/ls-design-tips-wall-thickness).

**The rule drawn to (brief 10.54 item 2):** no wall, rib, web or sheet under 0.8 mm (0.6 at the least for a small lip or bead).
Gaps 0.5 mm or more. The brief allows holes of 1.0 mm. The supplier's guidance asks for 1.5 mm. The tray's only holes are the screw
holes, 2.3 mm. The brief estimated the SLS tolerance at +-0.25. The supplier states +-0.3. **Every fit below is stated with +-0.3
on each part.** `fits.PROCESS` has the two new keys with these figures. The home-print keys FDM, FDM_PETG and FDM_TPU stay for the jigs.

## 2. What changed, part by part (measured on the solids)

| Part | Was | Now | Row |
|---|---|---|---|
| M-G06 floor sheet | 0.4 thick; webs between windows down to 0.02 (scan) | 0.8 thick. In plan, the sheet is "opened" by 0.8: shrunk by 0.4, then grown by 0.4. This removes every web, peninsula or wedge under 0.8. Largest piece a second opening would remove: 0.008 mm2 (corner rounding) | HEAD-FF6c, HEAD-S3 |
| M-G06 pads | tops 0.20 under the plate | tops **0.30** under the plate (z 53.30); 112 pads, largest gap 5.19 | HEAD-M15 0.30, LP-22 |
| M-G06 walls and baffles | top z 53.4 (0.2 under the plate) | top z **53.30**, level with the pads, so they never become the stop. The cut under the cap's inner corner round is now 0.30 | HEAD-M15 |
| M-G06 baffles | 0.6 (r 36.9-37.5) | 0.8, r 36.81-37.61 in this hand-over; **changed by the lead to 0.70, r 36.70-37.40 (brief 10.58 item 1)**: the cap's pads (r 37.70) passed the 0.8 baffles with 0.09 on the way down; now 0.30 to the pads, 0.20 to the LED bodies, 0.51 to the segments | HEAD-S2, HEAD-M05, LP-02b |
| M-G06 floor strips, lug arms | 0.4 / 0.6 | 0.8 / 0.8 | HEAD-S1 |
| M-G06 end walls | 1.2 deg = 0.72 at r 34.5 | 1.35 deg (35.65-37.0) = 0.81 | HEAD-S1 |
| M-G06 hoop between chambers | 0.57 tall | 0.8 tall (z 52.73) | HEAD-S1 |
| M-G06 lugs | M2 flat heads 0.05 under flush | **unchanged** (screws 92125A052; thread in the insert 3.7, row HEAD-M19) | HEAD-M19 |
| M-G08 segments | inner face r 37.8; end ribs 0.47 across, 0.1 crush | inner face **r 37.91** (bar 0.81 wide or more across); **ribs deleted**; **0.35 short of each slot end**; fixed with adhesive (section 3) | HEAD-FF6b, HEAD-S4, LP-10 |
| M-G03 button | ring 0.45 (95A) | centre r 0-6.0 **0.55**; **ring 0.8** r 6.0-10.8 (top 54.45, underside 53.65); skirt 0.8 (r 10.8-11.6); **bead 0.4 proud, 0.6 tall at its root** (z 53.0-53.6); no bead over Q4, Q5, Q7 | HEAD-HG7, HEAD-F6, HEAD-M16 0.15, HEAD-M17 0.30, HEAD-M18 0.50 |
| M-G07 cover | flange 0.45, strap 0.6, scallop left 0.57 | **flange 0.64**, **strap 0.8**, scallop 0.55 deep (0.82 of TPU behind it), stopper 0.05 a side in the opening, **bead 0.6 proud** at both ends and along the bottom, sitting behind the opening's 0.8 outer lip | HEAD-HG8, HEAD-S6 |
| M-G02 cap (seat for the cover) | anchor recess 0.5 deep | **anchor recess 0.7 deep** (wall behind 0.8); **new counterbore** round the opening from the bore r 38.5 out to r 39.2, 0.7 a side at both ends and at the bottom, none at the top (outer lip 0.8). Nothing else of the cap changed: its outside and the 13.2 x 7.3 opening as seen from outside are as before | HEAD-S7 0.80 / 0.80, LP-11 0.40 |
| Base M-G01 | - | not changed | - |

Masses: tray 2.65 g, three segments 0.25 g, button 0.47 g, cover 0.17 g, cap 9.49 g. Densities: PA 2200 0.93 (recalled), TPU 1.2.

## 3. The segments' hold (lead to rule)

A crush fit cannot hold over these tolerances. With +-0.3 on the segment's length and +-0.3 on the slot's length, the press at each
end varies by 0.6. Nylon ribs would need 0.05 to 0.65 of crush a end: loose at one end of the tolerance, and too hard to press in at
the other. A hold "between the cap's lips and the tray" does not work either:
- the segments turn 12 deg with the cap, and the tray does not;
- the board ends at r 37.3, so nothing of the tray can stand under a segment (r 37.91 to 38.72);
- with the cap off, nothing would keep the segments in the cap.

What is drawn:
- each segment is 0.35 short of each slot end, so it never binds. At the large end of the tolerance 0.05 is left a end; at the small
  end, 0.65.
- it rests on the slot's lower lip (0.02 measured).
- at assembly, each segment is fixed with **two dots of clear silicone adhesive** from inside the cap, one at each end. The dots also
  fill the end gaps. This is a new assembly step and a small bought item (est.).

Rows: HEAD-S4 (0.350 / 0.050 / 0.650 / 0.021) and LP-10 (no overlap with the cap).

**For the lead:** rule the adhesive, or another hold.

## 4. The button (TPU 88A)

- **The centre stays 0.55, under the 0.8 rule.** The face must stay 0.5 under the cap's top (z 54.1). Its underside must stay 0.15
  over the switch (53.4). That leaves 0.55. 0.55 is above the supplier's 0.51 smallest feature. **Lead to rule**, or move the face
  or the switch.
- **Bead:** 0.4 proud, 0.6 tall at its root. It is cut away over Q4, Q5 and Q7: the skirt ends at z 53.3 there (0.30 over their
  1.1 mm largest height), so a bead there would be only 0.3. The button holds on the other 290 deg. With +-0.15 a side on each
  part, the bead still overlaps the hole's edge by 0.1 or more (est.).
- **Clearances:** 0.15 over the switch (HEAD-M16); 0.30 to every other part at its largest height (HEAD-M17); face 0.50 under the
  top (HEAD-M18).
- **Click force (est., row HEAD-S5):**
  - The ring is taken as a plate clamped at the skirt, carrying a stiff centre.
  - Spring rate 26 N/mm. Assumed: E 85 MPa (TPU 88A data sheet [S6]), Poisson 0.45 (est.).
  - Travel 0.40: the 0.15 gap plus 0.25 of switch travel (est., UNCONFIRMED).
  - Force: 1.6 N (switch) + 10.5 N (ring) = **about 12 N**. The old 0.45 ring gave about 2.3 N.
  - **For the lead:** 12 N is a firm press. A 0.6 ring would give about 6 N, but it is under the 0.8 rule.
  - If 95A is ordered, the ring is stiffer still (its modulus was not looked up).

## 5. The USB cover (TPU 88A)

- **Bead:** the stopper carries a bead 0.6 proud, 0.64 deep (r 38.53-39.17). It sits in the cap's new counterbore, behind the 0.8
  outer lip, along both ends and the bottom. At the top there is no bead: the nail scallop is there, and the cover is peeled out
  from the top.
- **Squeeze over the tolerance** (+-0.15 a side on each part, row HEAD-S6):
  - stopper body: from 0.25 squeezed to 0.35 clear (nominal 0.05 clear);
  - bead behind the lip: 0.65 nominal, **0.35 or more** at the worst;
  - bead in its counterbore: from 0.25 squeezed to 0.35 clear.
- **Pull-out:** it is pulled out with a fingernail in the scallop. The pull-out force was not estimated.
- **Flange:** 0.64. 0.8 cannot fit there: the wall is 1.5, the recess 0.7 and the wall behind 0.8. This is the "0.6 at the least"
  case of the brief.
- **Strap:** 0.8.
- Nothing of the cover is inside r 38.5 (LP-12). The cover does not touch the cap: 0.030 (HEAD-F11c).

## 6. The cap plate's sag (HEAD-M14): FAILS by 0.07 with the 0.30 pads (lead to rule)

- **Result:** with the pads 0.30 under the plate, the clearance over Q10 is 0.30. The plate's sag under a 30 N point load is 0.27
  (est., unchanged). The margin after the 0.1 of 10.31 item 5 is **-0.067**. Without that 0.1, 0.03 is left: no contact at nominal
  sizes. In the crowded strip y 24-30: +0.065.
- **Why it cannot be fixed here:** no pad can stand nearer Q10. The floor sheet is cut by part windows there.
- **For the lead, choose one:** accept 0.03; the reserve aluminium disc (10.31 item 5); a 1.2 plate (a cap change); or pads 0.25
  under the plate.

## 7. Found, not changed (for the lead)

1. **Tray lugs: thin rim on the trim side.** Beside each countersink, on the trim side (r 37.4), the rim is about **0.46**. The lug
   is cut back to r 37.4 so the cap's pads pass. The M2 flat head needs a seat about 4 across. Neither can move without changing the
   screws or the cap. On the order sheet as "please confirm you can print it".
2. **Wedge notches in the floor sheet.** Where a window's straight side meets the hoop's round face, the sheet has notches that
   narrow to 0.005 (gap scan). They fuse shut in sintering. They lie outside the parts' 0.4 clearance, so they are harmless (est.).
3. **The light tuning is now a supplier order.** Brief 10.35 planned to tune the evenness on ten-minute home prints. With an
   outsourced tray and segments, each tuning step is a supplier order.

## 8. The light (est.)

The light estimate was run again on a scratch copy of `proto/docs/r4/head/light_mc_six_white.py`. The file in the repository was not
changed. Cases:
- W1 as ruled in 10.35;
- W1s: baffles 0.8 (r 36.8-37.6 in the light model), walls to 53.3, transmission 0.19 (est.: 0.289 scaled for 0.8 by Beer-Lambert);
- W1t: as W1s with transmission 0.29.

The segments' inner face 0.11 further out was not modelled. The floor sheet lies inside the inner wall, outside the chambers, so it
does not enter the model.

Results (100 000 rays a LED, est.; the "out" figure is the share of the LEDs' light that leaves the window):

| Case | Out | Brightest / darkest | Lost in the gaps |
|---|---|---|---|
| W1 (as 10.35) | 6.4 % | 1.99 | 8 % |
| W1s (0.8 baffles, T 0.19) | 5.4 % | 1.98 | 15 % |
| W1t (0.8 baffles, T 0.29) | 6.4 % | 2.48 | 15 % |

**In two sentences:** with 0.8 baffles and walls 0.1 lower, about a sixth less light leaves the window (est.), and the evenness stays
about 2.0 to 1 if 0.8 of sintered nylon passes about 0.19 of the light. If the nylon passes as much as the old PETG did, the band
becomes less even, about 2.5 to 1 (est.).

White sintered nylon's own light figures (how much light it lets through, how much it reflects, its colour) are UNCONFIRMED. The
bench test of brief 10.31 item 8 stays the gate.

## 9. Check runs (this job)

- `python3 r4_checks_head.py --follow-up` (final model): **102 rows, 1 FAILED: HEAD-M14** (section 6, lead).
  - `--follow-up` now also runs LP-01 (0.3008), LP-02a (1.40), HEAD-OV2 (0) and HEAD-OV3 (0), because the tray and the segments
    changed.
  - Not run: the ray test LP-16 and HEAD-F3. The port opening is unchanged from outside. The counterbore only removes cap material
    at r 38.5-39.2.
  - Results: `proto/cad/p1/out/r4_checks_head.txt`.
- **`python3 r4_checks_head.py --sweep`** is a new switch that runs only HEAD-M04 and HEAD-M05. Result: section 10.
- `python3 review/r4_tools.py roundtrip puck_head`: **16 parts, 0 FAILED** (tray 2852.09 mm3, three segments 266.89, button
  388.43, cover 141.19, cap 9399.46).
- `python3 params.py`: passes. `python3 fits.py` lists SLS_PA12 and MJF_TPU.
- **Wall scan:** `review/geom_tools.analyse_solid` on each part, 6 x 6 points a face.
  - Near-parallel faces (row HEAD-S1): tray 0.800, segment 1.57, button outside the centre 0.800, button centre 0.550, cover 0.640
    (flange and bead), cover in the opening 0.800.
  - With faces up to 45 deg apart, the scan also reads the tray lugs' rim, 0.46 (section 7).
- **Pictures** (each opened and looked at), all in `proto/cad/p1/review/r4_png/`:
  - `small_tray_top.png`, `small_tray_below.png`, `small_tray_baffles.png`: the tray from above and below;
  - `small_sec_led_baffle.png`: section through an LED and its baffle;
  - `small_segment.png`: one segment alone;
  - `small_btn_section.png`, `small_btn_section_relief.png`: the button over the switch, and over Q7;
  - `small_cover_closed.png`, `small_cover_open.png`, `small_cover_section.png`: the cover closed, open and in section;
  - `small_head_top.png`: the head from above.
- **Not re-run:** the full `checks.py`, `export.py`, `order.py`, the drawings.

## 10. For the integration engineer (shared files) and the lead

Shared files:
- `checks.py` ALLOWED: the pair M-G02 / M-G08 no longer overlaps by design (the crush ribs are gone; 0 mm3).
- Re-export the head. Then `python3 order.py` (rows edited here; `HOME_PRINT` is now empty), `part_list.py` and `PART_LIST.md`.
- `part_style.py`: the tray and segments are white nylon, the button and cover black TPU.
- `revision.py`: M-G03, M-G06, M-G07, M-G08 and M-G02 changed.
- BUILD.md: custom-parts table (SLS white PA 2200 for M-G06 and M-G08; MJF TPU 88A dyed black for M-G03 and M-G07). Assembly step:
  two dots of clear silicone per window segment, if the lead rules it.

The lead must rule on:
1. **HEAD-M14** fails by 0.067 with the pads 0.30 under the plate (section 6).
2. **Segments:** held by adhesive (section 3).
3. **Button:** the centre 0.55 is under the 0.8 rule; the click force is about 12 N (est.) (section 4).
4. **Tray:** the lugs' rim is 0.46 (section 7).
5. **Light tuning:** it is now done with supplier orders, not home prints (section 7).

Sweep result (HEAD-M04 / M05): see the line added below when the run ends.

## The lead's rulings on this note (brief 10.56, added 23:58 UTC)

`proto/PROTO_BRIEF.md` section **10.56**: (1) the button's click force of about 12 N is NOT accepted: the flexing zone is made wider (membrane 0.8, 0.6 at the least) until the estimate is 2.5 to 4 N; the engineer who checks and exports makes this one change before the export; (2) segments: two dots of clear silicone each: accepted; (3) HEAD-M14: accepted at nominal sizes, pads stay 0.30 under, the row's limit becomes 0 or more; (4) button centre 0.55 and tray lug rim 0.46: accepted with a question to the supplier; (5) light tuning by a second order.
