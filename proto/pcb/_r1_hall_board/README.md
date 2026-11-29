# Hall board M-E03 (cartridge sensor): what it is and how to order it

Revision C, 28 November 2026. Design note: `DESIGN.md`. Release report: `reports/fab_report.md`.

## What it does

A 24 x 12 mm strip that lies flat on the drum's deck over one of the cartridge chimney's magnets. With the
cartridge in and locked, its magnetic switch tells the head board "cartridge present"; take the cartridge out or
turn it to unlock and the fan is blocked in hardware. If its cable is unplugged or broken, it also reads "no
cartridge" (safe).

![Hall board, labelled](reports/hall_board_labelled.png)

| Where | What plugs in |
|---|---|
| J1, at the tab's outer end | The 3-wire cable to the power board's J4 (JST PH, 3-way, pin 1 to pin 1): 1 = 3.3 V, 2 = ground, 3 = output |
| The round hole | A printed peg in the deck locates the tab (no screw) |

The cable is made from two JST PHR-3 housings and three double-ended pre-crimped PH wires about 120 mm long (push
each crimped end into the housing until it clicks; no tools). Check pin 1 to pin 1 with a meter before plugging.

## How to order it at JLCPCB (with assembly)

1. Go to jlcpcb.com, "Order now", and upload `fab/hall_board_gerbers.zip`. JLC reads 2 layers and 24 x 12 mm.
2. Board options:
   - Base material FR-4; layers 2; **PCB thickness 0.8 mm** (the tab lies in a 0.5 mm pocket: not 1.6 mm);
   - quantity 5 (the minimum); colour green or black; surface finish ENIG (or lead-free HASL);
   - **"Remove order number": choose the option that leaves it off** (there is no room for it; small fee, recalled);
   - everything else as offered.
3. Turn on **PCB Assembly**: Economic, **top side**, quantity 2 (or 5).
4. Upload `fab/hall_board_bom_jlc.csv` (BOM) and `fab/hall_board_cpl_jlc.csv` (placement).
5. On the parts page, check each of the three parts: the part behind the number, its package, its stock:
   - U1 **C5220594** TMAG5231C1DQDMRR (X2SON-4, 1.1 x 1.4 mm): stock was low (about 150) when looked up;
   - C1 **C1525** 100 nF 0402 X7R;
   - J1 **C157929** JST S3B-PH-SM4-TB (number recalled with low confidence: if it shows another part, search
     "S3B-PH-SM4-TB" and take the JST part; put the right number into the schematic field and re-run the release).
6. **In JLC's placement preview, check:**
   - **U1:** its pin-1 dot must sit at the corner shown by the silkscreen's pin-1 mark near the "M-E03" side of the
     part (KiCad rotation 180 degrees). The part is tiny: zoom in. If JLC shows it turned, correct it with the
     `JLC_Rotation` field in `make_schematic.py`, re-run, re-upload; never edit the CSV by hand.
   - **J1:** the connector's opening (where the plug goes) must face the board's end (to the right in the picture),
     its two large fixing pads on the outer side. KiCad rotation 90 degrees.
   - C1 has no polarity.
7. Pay. Keep the files you uploaded (their SHA-256 are in `reports/fab_report.md`).

## What it costs (estimate, not a quote)

5 bare tabs with 2 assembled (estimated from recalled JLC prices; shipping not included): boards about $2-5,
Economic assembly set-up about $8 [R1], 2 extended parts at about $3 each, parts about $1 per tab: **about $20-25 for
the order, about $10-12 per assembled tab.** JLC's price after the BOM upload is the one that counts.

## First checks when it arrives (with the power board on a bench supply)

| Check | How | Expect |
|---|---|---|
| Supply | Meter between J1 pins 1 and 2 with the cable plugged into a powered power board | about 3.3 V |
| No cartridge | Meter on J1 pin 3 (or the power board's TP9 "CART") | about 3.3 V (high) |
| Magnet | Hold a magnet from the kit (or the cartridge) under the tab's left end, 4 mm away | J1 pin 3 drops to about 0 V within 0.1 s; the head shows "cartridge present" |
| Magnet away | Remove the magnet | back to 3.3 V |
| Unplugged cable | Unplug J1 | "no cartridge" (fan blocked) |

If the output never goes low, check U1's orientation first (the most likely assembly error on a part this small).

## What is not confirmed

See `DESIGN.md` section 10: the switch's stock and pin-1 marking, the connector's number and height, and the tab's
place under Module W's wheel (the CAD for it is not drawn yet).
