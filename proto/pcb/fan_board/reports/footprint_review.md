# Fan board M-E02: footprint and symbol review (brief 10.8 item 4)

Every symbol and footprint that is not from the installed KiCad 9.0.7 library, checked against two independent sources
pad by pad. Scripts: `check_footprints.py` (MCF8316A), `make_lib.py` (sources in its header). The placement preview at
JLCPCB must still be checked for the pin-1 mark of every chip (README, ordering step 6).

## Footprints

| Footprint | Used for | Source 1 | Source 2 | Result |
|---|---|---|---|---|
| fb:TI_RGF0040E_MCF8316A (new) | U1 MCF8316A1VRGFR | TI datasheet SLLSFI0C rev C: pin figure 5-1, table 5-1, RGF0040E land pattern and stencil (drawing 4224999/B), read from the datasheet copy (SHA-256 eed08c89...2fa2c) | Ultra Librarian RGF0040E-MFG (KiCad export found by R10 in a public GitHub repository) | 40 of 40 lands at TI's positions and sizes (0.6 x 0.25, rows 4.8 / 6.8, pitch 0.5); thermal land 3.7 x 5.7; 16 vias at TI's positions (drill 0.30 instead of 0.20). UL: 40 of 40 pad centres equal, largest offset 0.000 mm, same orientation and numbering (pin 1 at the top of the left LONG side). Paste: 12 windows on TI's grid, trimmed to 0.95 x 1.05 (57 %) to stay off the 0.30 via holes |
| fb:WAGO_2060-452_998-404 | J2, J3 | Head board's footprint (three agreeing GitHub footprints: dvisser, fgervais, a WAGO-sourced one): pads 6.0 x 2.0 at the wire-entry end + 3.5 x 2.0 at the rear, centres 9.25 apart, pitch 4.0 | WAGO STEP model (orientation: long tab at the wire entry) | Equal (copied); courtyard re-drawn tight (body and pads + 0.1) |
| fb:WAGO_2060-453_998-404 (3 poles) | J1 | Same land per pole at 4.0 mm pitch | Four GitHub 2060-453 footprints fetched here: fgervais (6x2 at -4 / 3.5x2 at +5.25), 0x007E/cba (same), SamacSys 2060-453/998-404-3 (6x2 at -3.725 / 3.5x2 at +5.525), EasyEDA/LCSC CONN-SMD_2060-453 (6x2 at -4.63 / 3.5x2 at +4.63) | All four: the same pads (6.0 x 2.0 and 3.5 x 2.0, 9.25 to 9.26 apart, pitch 4.0, pin 1 at -4); ours equal. Body 11.9 wide (R8 est.: UNCONFIRMED; check the WAGO drawing) |
| fb:Molex_PicoBlade_53261-0n71_TightCrtYd (n = 2, 5, 6) | J4, J5, J6 | KiCad 9.0.7 Connector_Molex footprints (library parts) | - | Pads, fab, silk and 3D model unchanged from KiCad's; only the courtyard redrawn round the real body, nails and pads (+0.25) |
| fb:TPS61088_RHL-20 | U2 | KiCad 9.0.7 Package_DFN_QFN:Texas_VQFN-RHL-20 (library part, copied by the first revision) | - | Pads unchanged; envelope 3D model added |
| fb:TPS2596_DDA-8 | U3 | KiCad 9.0.7 Package_SO:TI_SO-PowerPAD-8 (TI DDA0008B) (library part) | - | Pads unchanged (no vias); envelope 3D model |
| fb:Pad_2x3mm, fb:MountingHole_3.4mm_Pad6.2 | P1-P6, H1-H3 | drawn here (plain pads) | - | No part is soldered to them by JLCPCB |
| The first revision's PWR_TI_RGF0040_... | - | - | - | **Not used** (mis-numbered, R10 2.3) |

## Symbols

| Symbol | Source 1 | Source 2 | Result |
|---|---|---|---|
| fb:MCF8316A_RGF (copied from lib_power) | Datasheet table 5-1 and figure 5-1, read here | R10's sources (Ultra Librarian, SamacSys, two hand-drawn symbols: 3 to 5 agree on every pin) | 41 of 41 pin numbers and names equal (script comparison in this job; ~{FAULT} = nFAULT, EP = pad) |
| fb:TPS61088RHL | R10 section 7: three independent symbols | First revision's web pin table | Equal: 1 VCC, 2 EN, 3 FSW, 4-7 SW, 8 BOOT, 9 VIN, 10 SS, 11-12 NC, 13 MODE, 14-16 VOUT, 17 FB, 18 COMP, 19 ILIM, 20 AGND, 21 PGND |
| fb:TPS259621DDA | R10 section 7: KiCad's newer TPS2596xx symbol and a second open symbol | First revision's web pin table | Equal: 1 GND, 2 dVdT, 3 EN/UVLO, 4 IN, 5 OUT, 6 FLT, 7 ILM, 8 OVCSEL, 9 pad |
| INA219AxDCN, ADS1115IDGS, 2N7002, generic connectors, R, C, NTC | KiCad 9.0.7 library | - | Library parts |

## Placement-preview checks at the order (JLCPCB)

| Ref | What to look for |
|---|---|
| U1 MCF8316A | The pin-1 dot of the chip picture on the pad at the top of the left long side of the footprint as drawn (TI orientation); the board has the chip turned 180 deg, so pin 1 is at the bottom-right corner of the chip as the board lies (towards the lead slot, low side) |
| U2 TPS61088 | Pin-1 dot at the corner next to pin 1 (VCC) |
| U3 TPS259621 | Pin-1 dot at pin 1 (GND) |
| U4 INA219 (underside), U5, U6 ADS1115 (underside) | Pin-1 dot on pin 1 |
| Q1-Q3 2N7002 | Gate pin 1 |
| J1-J3 WAGO | Wire entries towards the arrows on the fabrication drawing (J1: towards the lead slot; J2: towards the back edge; J3: towards the board's centre line) |
| J4-J6 PicoBlade | Mouth towards the board edge (J4, J5: front; J6: left) |
| RT1 | (no polarity) |
