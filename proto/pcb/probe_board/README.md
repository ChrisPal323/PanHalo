# Probe board M-E04 (revision 1): what it is and how to order it

## What it does

An air-temperature probe on a small board (22 mm long): one temperature sensor (RT1, a thermistor: a resistor that
changes with temperature) at the tip of a thin neck, and a socket (J1) for a ready-made cable at the other end. The
neck carries almost no copper, so the sensor reads the air around the tip rather than the board. The same board is
used five ways:

| Use | Where it goes | Cable and socket |
|---|---|---|
| Exhaust probe | In the two rails under the drum top's skin, parts facing down | PicoBlade 2-way, 150 mm, to the fan board E2-J6 |
| Intake probe | In the two rails under the deck, parts facing up | PicoBlade 2-way, 50 mm, to the Hall board E3-J2 |
| Dummy-pack probe | In the dummy pack's recess, sensor down on a dot of thermal paste | needs a socket the fan board no longer has (see `DESIGN.md` 9) |
| Spares | Test probes taped where a reading is wanted; replacements after gas tests | |

The design note with the calculations is `DESIGN.md`.

## What plugs in where

![Probe board, labelled](reports/probe_board_labelled.png)

J1 has two contacts: 1 sensor signal (T), 2 return (R). The probe is a bare resistor between its two wires, so a cable
wired either way works.

## How to order it from JLCPCB (assembled)

At 22 x 8 mm the board is below JLCPCB's smallest assembled board, so you order a **panel of four probes in a frame**
(36 x 52 mm). Upload the files from `panel/fab/`:

| Step | What to do |
|---|---|
| 1 | jlcpcb.com, "Order now", upload `panel/fab/P1_M-E04_probe-board_panel_gerbers.zip` |
| 2 | Base material **FR-4**; layers **2**; dimensions read from the file (36 x 52 mm) |
| 3 | PCB qty **5** (each is a panel of 4) |
| 4 | Delivery format **"Panel by Customer"**; different designs in the panel: **1** |
| 5 | PCB thickness **0.8 mm**; colour: any; surface finish **ENIG**; outer copper **1 oz** |
| 6 | Material **TG155** (or TG170) if offered for 2 layers (UNCONFIRMED); otherwise the standard board |
| 7 | Via covering: **Tented** |
| 8 | Remove order number: **"Specify a location"** (JLCJLCJLCJLC on the frame) |
| 9 | Tick **PCB Assembly**: **Economic**, side **Top**, PCBA qty **2** (two panels = eight probes), tooling holes **added by customer**, confirm parts placement **yes** |
| 10 | Upload `panel/fab/P1_M-E04_probe-board_panel_bom_jlc.csv` and `panel/fab/P1_M-E04_probe-board_panel_cpl_jlc.csv` |
| 11 | Check the parts (below) and the placement preview (next section), then pay. If the socket is out of stock, order it through JLCPCB's parts sourcing under the same Molex number |

| Ref | Part | LCSC |
|---|---|---|
| RT1 | Murata NCU15XH103F6SRC thermistor 10 k 1 %, B 3380, 0402, rated 150 C | C333993 |
| J1 | Molex PicoBlade 53261-0271, 2 contacts, side entry | C177225 |

Both numbers come from web searches: open each on jlcpcb.com/parts and check the part, package and stock before paying.
Cost (estimate, not quoted): about USD 20 to 30 for five bare panels with ENIG, and about USD 20 to 30 for assembling two.

**How many and why:** eight assembled probes: exhaust, intake, the dummy pack, and five spares (test probes, and
replacements: the exhaust probe is the part most likely to be cooked on gas). The twelve bare boards come with the
minimum order.

## What to check in JLCPCB's placement preview

- **J1:** its open mouth flush with the body's free end (the end away from the neck), its two contacts toward the neck.
- **RT1:** at the very tip of the neck, lying along the neck. It has no polarity.
- If the preview shows J1 shifted about 0.95 mm toward its mouth, that is a known difference between KiCad's and LCSC's footprint origin for this socket (`DESIGN.md` checks): ask JLCPCB to move it onto its pads.

## When the boards arrive

Break each probe out of the frame at its four small perforated tabs on the body's long edges (never bend the neck);
file any rough spot flush so the board slides into its rails. The neck is thin: hold the probe by its body.

## Checks before fitting

- Meter on ohms between TP1 (T) and TP2 (R): about **10 k at 25 C** (8.3 k at 30 C, 12.1 k at 20 C). Warm the tip
  between your fingers: the reading falls.
- Plugged into the fan board (J6) or the Hall board (J2) with the 3.3 V on, the voltage between TP1 and TP2 is 2.36 V at
  30 C to 2.59 V at 20 C (2.48 V at 25 C), and the firmware's `temps` command shows room temperature.

## Files

| File | What |
|---|---|
| `DESIGN.md` | Design note |
| `panel/fab/` | **The files to order**; `panel/reports/panel_report.md` their checks |
| `fab/` | The single board's files (STEP, plots) |
| `reports/fab_report.md`, `reports/footprint_review.md`, `reports/calcs.txt`, `reports/height_check.txt` | Checks |
| `make_schematic.py`, `make_board.py`, `check_netlist.py`, `calcs.py` | The scripts |
